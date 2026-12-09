# 月亮端复刻包 · 1.21.11 (Fabric)

用 37 个开源 Fabric 模组，把 Lunar Client(月亮端) 在 1.21.11 上的功能集复刻出来，可直接用 PCL2 启动；附一套全量中文汉化资源包。

> 这不是 Lunar Client 的源码移植。Lunar 闭源且代码混淆、深度绑定自家启动链，无法搬运；本项目是**功能等价复刻 + 界面汉化**。

## 仓库内容

```
release/月亮端复刻_1.21.11.mrpack   标准 Modrinth 整合包，PCL2 可直接导入
release/月亮端汉化包.zip             汉化资源包（22 个模组 / 4533 条）
source/lang/*.json                  全部译文的源文件，按模组 ID 分文件
source/modrinth.index.json          整合包索引（含每个模组的下载地址与校验值）
source/build_lang_pack.py           从 source/lang 重建资源包的脚本
docs/汉化覆盖清单.md                 逐模组条目统计与已知局限
mods.tsv                            模组清单（名称 / 版本 / 项目地址）
```

## 安装

1. PCL2 → 下载 → 游戏版本 → 选 **1.21.11** + **Fabric 0.20.1** → 安装
2. 版本设置 → 打开版本文件夹 → 把 `mods` 内 37 个 jar 放进 `mods/`
3. 把 `月亮端汉化包.zip` 放进 `resourcepacks/`
4. 进游戏：资源包把汉化包拖到最上层，语言切「简体中文（中国）」

或直接导入 `release/月亮端复刻_1.21.11.mrpack`，模组按索引自动下载。

## 功能覆盖

| Lunar 功能 | 替代模组 |
| --- | --- |
| 帧数优化 | Sodium、Lithium、FerriteCore、MoreCulling、EntityCulling、ImmediatelyFast、Dynamic FPS |
| HUD（FPS/CPS/按键/坐标） | EvergreenHUD |
| Freelook / Toggle Sprint | Freelook、Toggle Sprint |
| 防砍动画 | Swing Speed（10%）、OverflowAnimations |
| 状态效果倒计时 | Status Effect Bars |
| 小地图 / 路径点 | Xaero's Minimap + World Map |
| 回放 | ReplayMod |
| 缩放 | Zoomify |
| 动态光源 / 3D 音效 | LambDynamicLights、Sound Physics Remastered |

**做不到的**：Lunar 启动器界面、成就系统、披风皮肤库、好友与组队、Rewind 剪辑、Hypixel 专属 Noxesium 优化。这些依赖 Lunar 服务端，非模组可补。

## 授权与声明

- **不含任何模组 jar**。`.mrpack` 只记录官方下载地址与哈希，模组本体由启动器从 Modrinth 拉取，各自遵循其原始许可。
- 本仓库原创部分（译文、脚本、文档）以 **CC BY-SA 4.0** 释出；脚本代码部分可视为 **MIT**。
- 译文是对各模组 `en_us.json` 的衍生翻译，若原模组许可限制衍生作品，请以原许可为准；相关模组作者可要求移除对应文件。
- 与 Mojang、Microsoft、Moonsworth(Lunar Client)、Polyfrost 均无关联。

## 已知局限

- EvergreenHUD、ReplayMod 的文字硬编码在代码中，无语言文件，资源包无法汉化。
- 枚举值（`1.7`、`Auto` 等）保留原文。
- 布吉岛等仅允许网易官方启动器的服务器会把此类客户端判定为第三方客户端并封禁，勿在其上使用。
- **Sodium 必须锁在 `0.8.15-beta.2+mc1.21.11`**。Reese's Sodium Options 与 Sodium Extra 都写了 `=0.8.15-beta.2`，装 0.8.15 正式版会直接报 Incompatible mods 并中断启动；等这两个模组跟进正式版后再一起升级。