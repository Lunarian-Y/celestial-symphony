from pathlib import Path
p=Path('README.md')
s=Path('tmp/ConcertBackup/README.md').read_text(encoding='utf-8-sig')
s=s.replace("双击 **Windows/Astral.exe**。","如使用压缩包，请先解压全部文件。双击 **Windows/Astral.exe**。")
s=s.replace("无需开放网络访问。","")
s=s.replace("| Q / E |","| 鼠标 | 转向与俯仰 |\n| Q / E |")
s=s[:s.index('蓝图另有鼠标')]+s[s.index('键盘可使用'):]
s=s.replace("键盘可使用主键区数字。","从全景开始可以直接飞到任意位置。按主键区 4 会正对入口，此时先飞入拱门，再向右转看见五线谱。")
s=s.replace("FlyB，界面 GuideB","FlyFinal，界面 GuideFinal")
s=s.replace("Proof、TestA/B/C、Dev、Pilot、Development 是不同阶段的测试包。只分发 Windows。","Review/Voyage/Flight.mp4 为 Development 连续漫游实录。Review/Performance 是采样汇总。Proof、TestA/B/C、Dev、Pilot、Development、Dress、Performance 和临时目录为测试包或工作数据，仅 Windows 及对应 ZIP 用于独立运行。")
s=s.replace("两个分支所用底层工具已用于制作，包装脚本未另做一次完整重建。","建模分支已实际执行。两个分支都会保留原 Windows 目录，重打包使用现有 UE5 工程。")
s=s.replace("palace.py、coda.py、palette.py","palace.py、coda.py、filigree.py、palette.py")
s=s.replace("按清单重导对应静态网格","按 ASSET_MANIFEST.json 的 ue 路径重导对应静态网格")
s+='\n用于重建的 UE 资产路径以清单为准。正式材质在 /Game/Finish/LilyB，蓝图位于 /Game/Flight。早期资产和测试模式保留作为制作记录。脚本的初次建项与一次性修订步骤不应在成品工程上顺序重放。\n'
p.write_text(s,encoding='utf8')
p=Path('manifest.py')
s=p.read_text().replace(" assert [s[3:]", " assert load('Review/readback.json')['paths'][a['name']].split('.')[0]==a['ue']\n assert [s[3:]")
p.write_text(s)


