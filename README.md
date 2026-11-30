# Dalamud 个人插件库

把多个第三方插件源里**我实际在用的插件**合并成一个 `pluginmaster.json`，不修改任何插件代码、不重新构建，只做条目聚合。

- 上游发版 → 上游 feed 的 `AssemblyVersion` / 下载链接变化 → 本仓库的 cron 任务拉到变化并提交 → Dalamud 刷新后看到更新。
- 不做汉化、不改源码、不 fork，因此不存在合并冲突，也没有维护成本。

## 使用

1. 在 GitHub 上确认仓库为 **public**（Dalamud 拉不到私有仓库的 raw 地址）。
2. Dalamud → `/xlplugins` → 设置 → 实验性 → **自定义插件仓库** → 添加：

   ```
   https://raw.githubusercontent.com/<你的账号>/dalamud-plugins/main/pluginmaster.json
   ```

3. 启用这个仓库，把其他第三方源关掉（官方源不能关，`Allagan Tools`、`Umbra XIV` 仍由官方源提供）。

## 组成

| 文件 | 作用 |
|---|---|
| `feed.config.json` | 源列表、要收录的 `InternalName`、每个插件的首选源、`pinned` 手工条目 |
| `scripts/build_feed.py` | 抓取全部源 → 按 `DalamudApiLevel` 过滤 → 按 `pick` 优先级选条目 → 写出 `pluginmaster.json` |
| `.github/workflows/update-feed.yml` | 每 6 小时 + 手动触发，有变化才提交 |
| `pluginmaster.json` | 生成物，Dalamud 实际读取的文件（汉化/CN 版为主） |
| `pluginmaster-en.json` | 生成物，同一批插件里**官方原版**条目；只有"原版与你的选择不同"时才出现 |

## 规则

- **只收录 `DalamudApiLevel == 15` 的条目。** 很多 CN 源同时挂 API 13/14/15 三个版本，不过滤会把旧版也塞进列表。
- **`pick` 决定同一个插件由哪个源提供。** 例如 `Artisan` 固定取 `qiong`（汉化分支 `4.0.5.27000`），而不是上游 `4.0.5.27`；去掉 `pick` 就按 `sources` 顺序取第一个命中的源。
- **`pinned` 用于上游已消失的插件。** 目前只有 `DCTravelerX`：它的源条目已从 AtmoOmen 仓库移除，只能钉住 `0.3.5.0` 的 release 资产。
- **版本号完全跟随上游**，脚本不会改 `AssemblyVersion`——改了反而会让 Dalamud 认为有更新。
- 脚本对 feed 的 BOM、末尾逗号、字符串型 `DalamudApiLevel` 做了兼容，因为这几种情况在 CN 源里都真实存在。

## 本地运行

```bash
export https_proxy=http://127.0.0.1:7897 http_proxy=http://127.0.0.1:7897
export no_proxy=127.0.0.1,localhost
python3 scripts/build_feed.py
```

输出会列出每个插件最终选中的版本和来源；有插件在所有源里都找不到时退出码为 1，但仍然写出文件。

## 汉化版 / 官方原版怎么切换

同一个插件在 Dalamud 里的身份是 `InternalName`，安装目录、配置、profile 都绑在它上面，所以**两个版本不能同时存在**，只能二选一。能"选"的实现方式是：把官方原版放进**另一个库文件**，两个库都启用后列表里会出现两行同名条目，装哪一行就算哪个。

- 主库：`.../main/pluginmaster.json`（CN / 汉化构建）
- 原版库：`.../main/pluginmaster-en.json`（官方构建）

切换不需要先卸载：点另一行的 Install 即可，插件配置保留（同 `InternalName`）。版本号大小不影响跨库安装，汉化版故意用了 `4.0.5.27000` 这种膨胀版本号也不会挡住原版。

目前原版库只能给出上游确实发布过的条目：`AntiAfkKick`、`Artisan`、`GatherBuddyReborn`、`TextAdvance`、`YesAlready`。`ICE`、`SkipCutscene`、`BOCCHI`、`天书概率助手` 的上游没有可用的插件源条目（后两者甚至连可下载 release 都没有），这些只能保持单一版本。

## 限制

- Dalamud 只在启动或手动检查更新时刷新源，raw.githubusercontent.com 还有几分钟 CDN 缓存，所以“上游发版”到“客户端可见”通常有几分钟到几小时延迟。
- 上游若把插件删了（`DCTravelerX`、`AutoFATE Grind` 的上游仓库已注销），这里不会自动消失，需要手动从 `include` 里去掉。
- 本仓库只分发链接，不托管插件二进制；插件的安全性和可用性由各自的源负责。
