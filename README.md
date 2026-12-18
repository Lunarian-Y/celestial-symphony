# 星空乐谱回廊

*Celestial Symphony · The Astral Staff* ｜ Unreal Engine 5.9 · Windows 自由飞行场景

从高音谱号下的拱门出发，沿着悬在星云间的五线谱绕过花园浮岛。尽头是一架展开琴盖的三角钢琴，黑白琴键铺成通往演奏厅的阶梯。

## 进入场景
1. 如使用压缩包，请先完整解压 `Celestial-Symphony-Win64.zip`，再双击 **`Windows/Astral.exe`**。
2. 点击窗口后，依次按 **1 → 2 → 9 → 3 → F5**，从全景切换到回廊、水晶花园、琴键阶梯和演奏厅。按 **H** 可隐藏操作条。
3. 想自己飞一遍，可按主键区 **4** 正对入口，按住 **W** 穿过拱门，再用鼠标向右转，沿五线谱飞行。迷路时按 **Home** 回到全景。

程序使用本地打包资源，无需打开 Unreal Editor。移动时请复制整个 `Windows` 文件夹，保留其中的 `Astral`、`Engine` 和依赖文件。

目标环境为支持 DX12 和 Shader Model 6 的 Windows 桌面系统。测试机使用 Windows 11 x64、i7-13620H、RTX 4060 Laptop 8 GB、驱动 610.88 和 15.71 GB 内存。未测定最低配置，也未在物理断网状态下测试。

## 操作
场景支持无碰撞飞行，可从任意方向查看琴盖、浮岛底面和拱廊。没有自动导览、步行或音乐演奏功能。

| 键位 | 用途 |
| --- | --- |
| W A S D | 沿视线前进、向左、后退、向右 |
| 鼠标 | 转向与俯仰 |
| Q / E | 降低 / 升高 |
| ← / →、I / K | 向左 / 向右、俯视 / 仰视 |
| Shift / 左 Ctrl | 按住加速 / 慢移，松开恢复标准速度 |
| 滚轮上 / 下 | 快档 / 慢档，分档设置 |
| 1 / 2 / 3 | 全景、回廊、钢琴阶梯 |
| Home | 回到全景，清零移动速度并恢复标准档，保留世界时间 |
| H / Esc | 隐藏或恢复操作条 / 退出 |

**更多预设视角**（数字键使用主键区）

| 区域 | 按键与视角 |
| --- | --- |
| 入口与花园 | `4` 谱号正面 · `5` 谱号背面 · `6` 起始花园 |
| 回廊与浮岛 | `7` 弯道 · `8` 谱线底面 · `9` 水晶花园 · `0` 浮岛底部 |
| 钢琴神殿 | `F1` 侧面 · `F2` 背面 · `F3` 琴盖上方 · `F4` 阶梯特写 |
| 演奏厅 | `F5` 大厅 · `F6` 星盘 · `F7` 悬浮乐器 · `F8` 回望起点 |

## 工程和证据

### 场景展示

以下画面均截自 Windows 实机程序，分辨率为 1920 × 1080。按图注中的键即可切换到对应视角。

![紫色星云中，金色五线谱从左下方的高音谱号绕过浮岛，通向右上方的钢琴神殿](Review/Screenshots/01.png)

**`1` · 星空全景**　从高处可以看清整条回廊的走向，远处掀起的琴盖勾勒出神殿的轮廓。

| `2` · 五线谱回廊 | `9` · 水晶花园 |
| :---: | :---: |
| ![金色与半透明的谱线在花园旁转弯，左前方是钢琴神殿](Review/Screenshots/02.png) | ![缀满粉紫色花朵的浮岛上立着一根白色水晶柱](Review/Screenshots/09.png) |
| **`3` · 琴键阶梯** | **`F5` · 演奏厅** |
| ![沿黑白琴键仰望金色拱门和琴盖下的星盘](Review/Screenshots/03.png) | ![提琴、圆号和竖琴悬在圆形演奏厅的星盘下方](Review/Screenshots/15.png) |

### 工程文件与验收记录

- Source/Unreal/Astral.uproject 使用 UE 5.9，关卡 /Game/Maps/L_Astral，正式角色 FlyFinal，界面 GuideFinal。编辑关卡中的材质覆盖可看到完整效果。模型以共享世界原点导入。
- Source/Blender/Symphony.blend 用 Blender 5.2.2 打开。内部保留几何、局部投影 UV、基础色和三个相机，完整动态与光照在 UE。不存在外部模型依赖。重叠 UV 不适于直接烘焙光照。
- Art/Symphony.json 和 ASSET_MANIFEST.json 可定位导出网格、相机与材质。Review/layout.png 和 Review/analysis.json 给出布局与测量。Review/ref*.png 为私人原图，勿随程序分发。
- Review/Screenshots/01.png 至 18.png 对应验收顺序。Compare1–3 左为原图，右为实机。Values 为灰度对照，Edges 青色为原图边缘、橙色为实机边缘。详细说明见 Review/验收报告.md。
- Review/Voyage/Flight.mp4 为 Development 连续漫游实录。Review/Performance 是采样汇总。Proof、TestA/B/C、Dev、Pilot、Development、Dress、Performance 和临时目录为测试包或工作数据，仅 Windows 及对应 ZIP 用于独立运行。

## 重建
在本目录用 PowerShell 运行 ./rebuild.ps1，把保存的关卡打成新目录，不覆盖 Windows。运行 ./rebuild.ps1 -Remodel 单独从建模脚本重建 Blender 与 FBX 到新目录，避免覆盖人工编辑。重建需要保留仓库内 .agents/skills/live-scene-ue5 及本机工具链。建模分支已实际执行。两个分支都会保留原 Windows 目录，重打包使用现有 UE5 工程。

手工编辑以 Source/Blender/Symphony.blend 为准。保持网格名与世界原点，单位米，FBX 导出使用 FBX_SCALE_UNITS、-Z forward、Y up、选中对象、三角化。按 ASSET_MANIFEST.json 的 ue 路径重导对应静态网格，检查默认材质槽顺序、关卡覆盖和无碰撞设置，保存后重开再打包。模型脚本 model.py 调用 layout.py、detail.py、palace.py、coda.py、filigree.py、palette.py。cosmos.py 制作原始星云，Art/Night.png 为缩至 4096×2048 的 UE 输入。level.py、shade.py、extra.py、bp.py 是初次制作脚本，会生成关卡或蓝图，已有工程请使用编辑器的局部重导或上面的重打包命令。

用于重建的 UE 资产路径以清单为准。正式材质在 /Game/Finish/LilyB，蓝图位于 /Game/Flight。早期资产和测试模式保留作为制作记录。脚本的初次建项与一次性修订步骤不应在成品工程上顺序重放。
