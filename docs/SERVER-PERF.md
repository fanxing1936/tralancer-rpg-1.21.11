# 服务器性能：6 GB 内存怎么跑得顺

2026-11-28 在测试服（原版 1.21.11 服务端，6 GB 堆，一名玩家）上实测之后整理。

## 卡在哪里

| 现象 | 原因 | 数据包这边做了什么 |
| --- | --- | --- |
| 隔一阵卡 2–3 秒（F3 里 2000 ms 的尖刺） | 旧版城镇和地标在玩家走近时才选址，选址要强制加载候选地的区块；这些区块要是还没生成，主线程要等地形生成完。实测强制加载 1 个新区块卡约 2 秒，49 个卡约 3.4 秒。 | 2026-12-06 起城镇、营地、地标都改成原版式世界生成：跟村庄一样，区块生成时就放好，不再选址、不再强制加载。 |
| 建镇那一下卡好几秒 | 旧版要削平町地（一座镇约 2 千万格），再放房子、铺土径。 | 不再削平：房子随地形放在地上。玩家走近时只补房基（每刻一段，最多 1.2 万格，实测 5–28 ms）、铺土径（每刻 300 格）、放镇民，整座镇几秒内完成。 |
| 内存吃紧 | 函数解析后的命令树常驻内存。其中削平和土径只在建镇时用一次，却占全部函数行数的 38%（约 29 万行）。 | 改成数据表加循环，城镇函数从约 29.7 万行降到约 2.4 万行。同一存档空载常驻内存从 2.37 GB 降到 1.92 GB。 |
| 在城镇里每刻开销变大 | 一座镇约 700 个实体（镇民模型由许多展示实体拼成）。实体多的时候，数据包函数占到一刻的四分之三，其中镇民模型每刻转身、播待机动画约占三分之一。 | 48 格内没有玩家的镇民、商人不再转身、不播动画（隐身照常补）。 |
| 平时每刻开销 | 一名玩家在野外时整个服务器每刻 3–8 ms，其中数据包函数约占四成。 | 不是瓶颈。 |

主世界地形本身很重：高度 1088 格，19 个群系，山体整块换岩层。生成新区块的 CPU 大部分花在这上面，玩家跑图时也一样。Paper 在后台线程生成，不卡主线程，但很吃 CPU 和内存。

## 建议做的事（按收益排序）

### 1. 预生成世界（可选）

城镇、营地、地标现在跟原版村庄一样在区块生成时放好，不需要预生成，也不再有 `rpg:town/admin/prebuild`。

主世界地形本身生成得慢。如果想让玩家跑图时更顺，可以在 Paper 上装 [Chunky](https://modrinth.com/plugin/chunky) 插件（请自己下载），在没人在线时预生成：

```
chunky world world
chunky center 0 0
chunky radius 3000
chunky start
```

- 半径按需要定，`chunky pause` / `chunky continue` 可以随时暂停和继续。
- 新世界第一次加载时，数据包会用 `/locate` 普查各城镇的位置（只查不加载区块）。约十几秒，期间偶尔一刻上百毫秒，之后不再做。进度用 `function rpg:town/w/sv/list` 查看。

### 2. server.properties

```
view-distance=8
simulation-distance=5
sync-chunk-writes=false
```

F3 显示现在的模拟距离是 10。模拟距离决定实体和方块在多大范围内运行，从 10 降到 5，要运行的区块从 441 个降到 121 个，对 CPU 的影响最大。视距 8 对这片大陆的观感已经够用。

### 3. Paper 配置（config/paper-global.yml）

```yaml
chunk-loading-basic:
  player-max-chunk-generate-rate: 40.0
  player-max-chunk-load-rate: 100.0
```

限制每名玩家每秒最多新生成多少区块。玩家飞着跑图时，不会一下把生成线程和内存挤满。

### 4. 启动参数（6 GB）

```
java -Xms6G -Xmx6G -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 -XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC -XX:+AlwaysPreTouch -XX:G1NewSizePercent=30 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=8M -XX:G1ReservePercent=20 -XX:G1HeapWastePercent=5 -XX:G1MixedGCCountTarget=4 -XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 -XX:G1RSetUpdatingPauseTimePercent=5 -XX:SurvivorRatio=32 -XX:+PerfDisableSharedMem -XX:MaxTenuringThreshold=1 -jar paper.jar --nogui
```

这是 Paper 社区常用的 Aikar 参数。`-Xms` 和 `-Xmx` 设成一样，避免堆来回伸缩。如果游戏客户端和服务器在同一台电脑上，两边加起来别超过物理内存的七成。

## 还卡的话怎么查

在 Paper 上用自带的 spark：`/spark profiler start`，卡顿出现后执行 `/spark profiler stop`，把生成的链接发过来。它能看出卡顿来自数据包函数、区块生成，还是内存回收。
