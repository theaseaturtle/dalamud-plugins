#!/usr/bin/env python3
"""Aggregate selected plugins from several Dalamud plugin feeds into one pluginmaster.json.

No rebuild, no code changes: entries are copied verbatim from upstream feeds, so a plugin
update lands here as soon as the upstream feed changes its AssemblyVersion / download links.
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "feed.config.json"
OUTPUT = ROOT / "pluginmaster.json"
EN_OUTPUT = ROOT / "pluginmaster-en.json"

TRAILING_COMMA = re.compile(r",(\s*[}\]])")
REQUIRED = ("Name", "InternalName", "AssemblyVersion", "DalamudApiLevel",
            "DownloadLinkInstall", "DownloadLinkUpdate")
# Fields that upstream feeds bump continuously; keeping them would commit every run.
VOLATILE = ("DownloadCount",)


def clean(entry: dict) -> dict:
    return {k: v for k, v in entry.items() if k not in VOLATILE}


def fetch(url: str, attempts: int = 3) -> bytes | None:
    last = None
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "dalamud-feed-aggregator/1.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
            time.sleep(1.5 * (i + 1))
    print(f"  ! fetch failed: {url} ({last})", file=sys.stderr)
    return None


def parse(raw: bytes | None) -> list[dict]:
    if not raw:
        return []
    text = raw.decode("utf-8-sig", errors="replace")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        # several CN feeds ship trailing commas; Dalamud's parser tolerates them
        data = json.loads(TRAILING_COMMA.sub(r"\1", text))
    return [e for e in data if isinstance(e, dict)] if isinstance(data, list) else []


def api_level(entry: dict) -> int | None:
    try:
        return int(str(entry.get("DalamudApiLevel")).strip())
    except (TypeError, ValueError):
        return None


def main() -> int:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8-sig"))
    api_level_wanted = int(cfg["apiLevel"])
    sources: list[dict] = cfg["sources"]
    include: list[str] = cfg["include"]
    pick: dict[str, str] = cfg.get("pick", {})

    with ThreadPoolExecutor(max_workers=8) as pool:
        raw = list(pool.map(lambda s: fetch(s["url"]), sources))

    by_source: dict[str, list[dict]] = {}
    for source, blob in zip(sources, raw):
        by_source[source["name"]] = parse(blob)
    print(f"sources: {sum(1 for v in by_source.values() if v)}/{len(sources)} reachable, "
          f"{sum(len(v) for v in by_source.values())} entries total")

    order = [s["name"] for s in sources]
    chosen: dict[str, dict] = {
        e["InternalName"]: clean(e) for e in cfg.get("pinned", [])
        if api_level(e) == api_level_wanted
    }
    missing: list[str] = []
    report: list[str] = []

    for name in include:
        if name in chosen:
            report.append(f"  {name:22} {chosen[name]['AssemblyVersion']:>14}  <- pinned")
            continue
        candidates = [
            (src, entry)
            for src in order
            for entry in by_source.get(src, [])
            if (entry.get("InternalName") or "").lower() == name.lower()
            and api_level(entry) == api_level_wanted
        ]
        preferred = pick.get(name)
        candidates.sort(key=lambda pair: (pair[0] != preferred, order.index(pair[0])))
        if not candidates:
            missing.append(name)
            continue
        src, entry = candidates[0]
        bad = [k for k in REQUIRED if not entry.get(k)]
        if bad:
            missing.append(f"{name} (missing {','.join(bad)} in {src})")
            continue
        chosen[name] = clean(entry)
        report.append(f"  {name:22} {entry['AssemblyVersion']:>14}  <- {src}")

    out = sorted(chosen.values(), key=lambda e: (e.get("Name") or "").casefold())
    OUTPUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"wrote {OUTPUT.name}: {len(out)} plugins, DalamudApiLevel={api_level_wanted}")
    print("\n".join(report))

    if cfg.get("englishFeed"):
        upstream = {k.lower(): v.rstrip("/").lower() for k, v in cfg.get("upstream", {}).items()}
        english: list[dict] = []
        skipped: list[str] = []
        pinned = {e["InternalName"].lower(): e for e in cfg.get("pinnedEn", [])}
        for name, entry in chosen.items():
            want = upstream.get(name.lower())
            if not want:
                continue
            have = (entry.get("RepoUrl") or "").rstrip("/").lower()
            if have == want:
                continue  # already the official build
            if name.lower() in pinned:
                entry = clean(pinned[name.lower()])
                entry["Name"] = f'{entry["Name"]} (官方原版)'
                english.append(entry)
                continue
            candidates = [
                e
                for src in order
                for e in by_source.get(src, [])
                if (e.get("InternalName") or "").lower() == name.lower()
                and api_level(e) == api_level_wanted
                and (e.get("RepoUrl") or "").rstrip("/").lower() == want
            ]
            if not candidates:
                skipped.append(name)
                continue
            best = max(candidates, key=lambda e: tuple(int(x) for x in str(e["AssemblyVersion"]).split(".") if x.isdigit()))
            best = clean(best)
            best["Name"] = f'{best["Name"]} (官方原版)'
            english.append(best)
        english.sort(key=lambda e: (e.get("Name") or "").casefold())
        EN_OUTPUT.write_text(json.dumps(english, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {EN_OUTPUT.name}: {len(english)} official builds "
              f"({', '.join(e['InternalName'] for e in english)})")
        if skipped:
            print(f"  no official build in any configured source: {', '.join(skipped)}")
    if missing:
        print(f"\nMISSING ({len(missing)}): " + ", ".join(missing), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
