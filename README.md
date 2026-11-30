# Dalamud 个人插件库

Dalamud → 设置 → 实验性 → 自定义插件仓库，添加两个地址：

**中文库**（汉化分支 + 中文原生插件，17 条）

```
https://raw.githubusercontent.com/theaseaturtle/dalamud-plugins/main/pluginmaster.json
```

**英文原版库**（上游官方构建，16 条）

```
https://raw.githubusercontent.com/theaseaturtle/dalamud-plugins/main/pluginmaster-en.json
```

两个库合计覆盖 26 个插件。条目名后的后缀说明来源：

| 后缀 | 含义 |
|---|---|
| （官方原版） | 上游作者的官方构建，均来自英文原版库 |
| （汉化版） | 第三方汉化 / 国服分支构建 |
| （官方中文版） | 上游本身只发布中文版本 |

两库同时启用时，有汉化分支的插件会显示两行，装哪个用哪个，插件配置保留、不需要先卸载。`ICE`、`SkipCutscene`、`天书概率助手` 的上游没有可下载的官方构建，因此只有中文库一行；`AutoDuty`、`AutoRetainer`、`Rotation Solver Reborn` 等 9 个插件没有汉化分支，只存在于英文原版库。

注意 `BossMod Reborn`、`LazyLoot`：CombatReborn / Puni 的官方构建是英文，中文版来自 NiGuangOwO、AtmoOmen 的重打包（版本号相同，字符串已汉化），所以两个库里各有一行，别把中文版当成官方原版。

## 收录的插件

| 插件 | 作用 | 官方库 | 汉化 / 国服库 |
|---|---|---|---|
| Artisan | 一体化制作插件，自动加工与制作成品 | https://github.com/PunishXIV/Artisan | https://github.com/QiongHHHZZZ/Artisan |
| Ice's Cosmic Exploration (ICE) | 月球（宇宙探索）助手：采集、制作、钓鱼、任务自动化 | https://github.com/LeontopodiumNivale14/Ices-Cosmic-Exploration | https://github.com/QiongHHHZZZ/Ices-Cosmic-Exploration |
| Better Occult Crescent & Chest Helper Interface (BOCCHI) | 新月岛助手：CE/FATE 提示、宝箱与自动寻路 | https://github.com/OhKannaDuh/BOCCHI | https://github.com/KanoNoUta/BOCCHI |
| GatherBuddy Reborn | 采集与钓鱼：按物品名查点、自动采集（需 vnavmesh） | https://github.com/FFXIV-CombatReborn/GatherBuddyReborn | https://github.com/AtmoOmen/GatherBuddyReborn |
| vnavmesh | 自动寻路与移动，避障 | https://github.com/awgil/ffxiv_navmesh | https://github.com/AtmoOmen/ffxiv_navmesh-cn |
| Lifestream | 以太水晶旅行、跨服跳转、一键传送 | https://github.com/NightmareXIV/Lifestream | https://github.com/NiGuangOwO/Lifestream |
| AutoRetainer | 雇员探险自动收取与派遣 | https://github.com/PunishXIV/AutoRetainer | https://github.com/endfish/AutoRetainer-CN |
| AutoDuty | 自动打副本（亲信、剧情辅助、小队、多变迷宫） | https://github.com/erdelf/AutoDuty | |
| DCTravelerX | 国服跨大区传送，选择角色界面右键即可超域旅行 | https://github.com/ottercorp/DcTraveler | https://github.com/Dalamud-DailyRoutines/DCTraveler（已归档） |
| BossMod Reborn | 副本机制提示与自动处理 | https://github.com/FFXIV-CombatReborn/BossmodReborn | |
| Rotation Solver Reborn | 实时分析战斗信息并给出/执行最优循环 | https://github.com/FFXIV-CombatReborn/RotationSolverReborn | https://github.com/Dragonw233/RotationSolverReborn |
| Questionable | 任务助手，按任务链自动跑主线与支线 | https://github.com/PunishXIV/Questionable | https://github.com/Dragonw233/Questionable |
| TextAdvance | 自动跳过对话与过场，速通任务 | https://github.com/NightmareXIV/TextAdvance | https://github.com/anmili2022/TextAdvance |
| LazyLoot | 一键 Roll 点 | https://github.com/PunishXIV/LazyLoot | https://github.com/NiGuangOwO/LazyLoot |
| YesAlready | 自动点击重复对话的「是」 | https://github.com/PunishXIV/YesAlready | |
| SkipCutscene | 跳过主线随机任务的过场动画 | https://github.com/a08381/Dalamud.SkipCutscene | https://github.com/MeowZWR/Dalamud.SkipCutscene |
| AntiAfkKick | 防止挂机被踢 | https://github.com/NightmareXIV/AntiAfkKick | https://github.com/MeowZWR/AntiAfkKick |
| Stylist | 装备管理：监视套装并一键升级 | https://github.com/NightmareXIV/Stylist | |
| Daily Routines | 日常自动化改动合集，减少重复操作 | https://github.com/Dalamud-DailyRoutines/DailyRoutines | |
| 自动狩猎跟车 | 监听车头 Flag 并自动导航到狩猎目标 | https://github.com/Whswa-river/River | |
| 强效跟随 | 基于 vnavmesh 的跟随队友，自动疾跑追赶 | https://github.com/wang3x/AutoFollow | |
| 天书概率助手 | 天书界面实时显示连线概率 | https://github.com/MidoriKami/EzWondrousTails | https://github.com/anmili2022/EzWondrousTails |
| 肝武助手 | 追踪幻武、深层迷宫武器、古武魂武等长期武器进度 | https://github.com/anmili2022/Phantom | |
| MissFisher | 钓鱼助手：鱼王、出海垂钓、空岛成就 | https://github.com/BlackCleaverLoli/MissFisher | |
| DalamudMCP | 通过 MCP 把 AI 助手接入游戏，读取状态与调试 | https://github.com/NiGuangOwO/DalamudMCP | |
| Auto FATE Grind | 自动刷 FATE：按区域传送、找 FATE、循环执行 | https://github.com/XeldarAlz/FFXIV-AutoFATEGrind（原仓库已注销） | |

