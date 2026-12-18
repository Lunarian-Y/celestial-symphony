# 星空乐谱回廊
Celestial Symphony · The Astral Staff

## 进入场景
如使用压缩包，请先解压全部文件。双击 **Windows/Astral.exe**。保留同目录下的 Astral、Engine 和依赖文件，移动时一起复制 Windows 文件夹。程序使用本地打包资源，不需要打开 Unreal Editor。未在系统物理断网状态测试。

测试机为 Windows 11 x64、i7-13620H、RTX 4060 Laptop 8 GB、驱动 610.88、内存 15.71 GB。目标为支持 DX12 与 Shader Model 6 的 Windows 桌面环境。本机配置是已使用的环境，没有做最低配置测定。

## 操作
点击游戏窗口获得焦点。支持无碰撞飞行，可从任意方向检查琴盖、底面和拱廊，飞入结构或迷失时按 Home。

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

从全景开始可以直接飞到任意位置。按主键区 4 会正对入口，此时先飞入拱门，再向右转看见五线谱。4 至 0 依次为谱号正面、背面、花园、弯道、轨道底面、近景岛、浮岛底部。F1 至 F8 为神殿侧面、背面、顶部、阶梯特写、演奏厅、星盘、乐器、回望。无自动导览、步行或音乐演奏。

## 工程和证据
- Source/Unreal/Astral.uproject 使用 UE 5.9，关卡 /Game/Maps/L_Astral，正式角色 FlyFinal，界面 GuideFinal。编辑关卡中的材质覆盖可看到完整效果。模型以共享世界原点导入。
- Source/Blender/Symphony.blend 用 Blender 5.2.2 打开。内部保留几何、局部投影 UV、基础色和三个相机，完整动态与光照在 UE。不存在外部模型依赖。重叠 UV 不适于直接烘焙光照。
- Art/Symphony.json 和 ASSET_MANIFEST.json 可定位导出网格、相机与材质。Review/layout.png 和 Review/analysis.json 给出布局与测量。Review/ref*.png 为私人原图，勿随程序分发。
- Review/Screenshots/01.png 至 18.png 对应验收顺序。Compare1–3 左为原图，右为实机。Values 为灰度对照，Edges 青色为原图边缘、橙色为实机边缘。详细说明见 Review/验收报告.md。
- Review/Voyage/Flight.mp4 为 Development 连续漫游实录。Review/Performance 是采样汇总。Proof、TestA/B/C、Dev、Pilot、Development、Dress、Performance 和临时目录为测试包或工作数据，仅 Windows 及对应 ZIP 用于独立运行。

## 重建
在本目录用 PowerShell 运行 ./rebuild.ps1，把保存的关卡打成新目录，不覆盖 Windows。运行 ./rebuild.ps1 -Remodel 单独从建模脚本重建 Blender 与 FBX 到新目录，避免覆盖人工编辑。重建需要保留仓库内 .agents/skills/live-scene-ue5 及本机工具链。建模分支已实际执行。两个分支都会保留原 Windows 目录，重打包使用现有 UE5 工程。

手工编辑以 Source/Blender/Symphony.blend 为准。保持网格名与世界原点，单位米，FBX 导出使用 FBX_SCALE_UNITS、-Z forward、Y up、选中对象、三角化。按 ASSET_MANIFEST.json 的 ue 路径重导对应静态网格，检查默认材质槽顺序、关卡覆盖和无碰撞设置，保存后重开再打包。模型脚本 model.py 调用 layout.py、detail.py、palace.py、coda.py、filigree.py、palette.py。cosmos.py 制作原始星云，Art/Night.png 为缩至 4096×2048 的 UE 输入。level.py、shade.py、extra.py、bp.py 是初次制作脚本，会生成关卡或蓝图，已有工程请使用编辑器的局部重导或上面的重打包命令。

用于重建的 UE 资产路径以清单为准。正式材质在 /Game/Finish/LilyB，蓝图位于 /Game/Flight。早期资产和测试模式保留作为制作记录。脚本的初次建项与一次性修订步骤不应在成品工程上顺序重放。
