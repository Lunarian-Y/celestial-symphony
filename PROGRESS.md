# 星空乐谱回廊 · 制作进度

Mode A。仅 Windows。工作目录内的私有原图仅供校对。使用自制几何、程序化天空和本机字体栅格化的操作条。

## 2026-12-17 · 初版

1. 读取工程与验收规范，核查 UE 5.9、Blender 5.2.2、i7-13620H、RTX 4060 Laptop 8188 MiB、驱动 610.88、内存 15.71 GB、开工时 C 盘余 102.67 GB。工具链和插件见 env.json。MSVC 14.40.33807 受引擎版本限制，SDK 10.0.22621.0，使用蓝图工程。
2. 观察三幅 1672 × 941 原图，测量矩形、主色和亮度。结果在 Review/analysis.json、marks1.jpg 至 marks3.jpg。构图与实景关系见 Review/验收报告.md。
3. 搭建 Art/Draft.blend，校准块通过 tmp/DraftImport.txt 回读为 100 × 200 × 300 厘米。以米制起点、固定建筑坐标和一条样条为基准。首轮约 370 米的路线右弯偏窄，第二版拉开右弯与尾段。最终主线 395.75 米，优先保留两次回转的可读性。
4. 在 Art/Slice.blend 试制花园、金边水晶、琴键与星空。TestA、TestB、TestC 对应实体、透明和混合方案。选择 B。初版减少花园灯强度，修复琴键接缝、谱号共面结构、开花树变换继承偏移，补上侧后柱廊、乐器镶边、涟漪和水晶柱。
5. 首版 39 组资产已打包。复测时发现 Development 的 F4 和 F5 还会进入调试显示，排除 A1、B1、B2。改用正常飞行进入厅内，完成 A2、B3、B4、A3 同条件复测。保留默认虚拟阴影设置。

## 2026-12-18 · 精修和回归

1. 重新启动初版，前台鼠标和键盘实测见 Review/RealMouse。完成初版不间断录像 Review/Journey。TrackA、TrackB2、TrackC 的原型实验已取得完整帧数据。重复跑旧 A1 遭分析器拒绝，见 Review/rejected.txt。
2. 用投影地标校准 16:9 镜头。修正按 4:3 标称视场理解成水平 90° 的误差，Blender 使用 36 mm 横幅、13.5 mm 镜头。Review/Study 用于检查第一轮修改，然后向左转第二台机位收回钢琴轮廓，提高第三台机位仰角。
3. 星云增加带相机位置偏移的第二层，调整深蓝底光、暗红木质乐器、珠光琴键。加入琴盖与拱门镂饰、灯具花冠、指板和镶线、垂藤、铃兰、右侧金边音符旗。修正反向法线、花序根部重叠、花茎底端共面，琴身与附件联合检查。见 Review/SM_Filigree-final.txt、SM_Bowers-final.txt、SM_Inlay-retouch.txt。
4. 最终可编辑源文件为 Source/Blender/Symphony.blend，42 组网格共 2,100,792 个三角面。重开报告 Review/Blender.json。UV 为平铺投影，有重叠与越界，不适合直接光照烘焙。UE 使用世界坐标和方向着色。全部自由飞行区域采用 NoCollision。
5. 精修 Development 目录为 Performance，ConcertTour 控制器逐帧输出位置与朝向。预设和移动逻辑与正式控制器共用 bp.py。性能测试使用 perf.py 和 metrics.py。各轮以启动日志中指向的 CSV 为准。

6. 两次 1080p 开发包新采样覆盖 2598 个有效帧。平均 67.68 FPS、P95 20.18 ms、P99 23.28 ms。阶梯短窗低至约 51 FPS。虚拟阴影队列溢出警告保留，详见 [性能报告](Review/性能实测.md)。[漫游录像](Review/Voyage/Flight.mp4) 使用独立一次运行，按键连续穿过拱门、沿主路进入神殿，转身回望。
7. 正式模式替换为 AstralModeFinal，移除位姿输出。再开编辑器核查 42 项网格路径、336 个材质槽引用和控制器。左 Ctrl 单独作为精细移动键，修正降速时默认垂直轴叠加，证据见 Review/speeds.json 和 Review/Precision。再次制作 Shipping 包并采集 18 组画面。
8. 最新正式目录为 Windows。压缩包 Celestial-Symphony-Win64.zip 内仅含运行资源、用户说明、校验文件。打包记录 tmp/precisionCook.out。交付检查和边界见 [验收报告](Review/验收报告.md)。保留实验源文件、开发包和旧记录供本地追踪，切勿将整个工作目录作为玩家压缩包分发。

## 后续编辑

使用 [使用说明](README.md) 中的源文件与重建入口。对照 [资产清单](ASSET_MANIFEST.json) 定位实际使用的资源，避免混入早期灰盒。不要用旧临时包覆盖 Windows。已有工程中保留了各制作阶段的资产，未全面清理未引用资源。可复测的限制包括近景植物与乐器的简化、极区星空拉伸、无碰撞穿模、虚拟阴影负载及其他设备独立断网运行。

## 2026-12-18 深度优化

[优化报告](Review/Opt/优化报告.md)记录了采样验证、Blender 重建、UE5 回读、ZIP 发布与失败恢复。42 组正式网格与原始源文件一致，25 个运行文件哈希不变。复测未证明关闭阴影批处理有稳定收益，保留原画质和正式 Windows 包。OptFinalShip、OptBaseShip、OptNewModel2 和 tmp/OptZip 仅供验证。场景独立 Git 检查点为 opt-baseline、opt-profiles、opt-rebuild、opt-delivery。
