from pathlib import Path
import json
doc=json.loads(Path('Review/archive.json').read_text())
exePath=Path(doc['extracted'])/'Windows/Astral.exe'
script=Path('openbuild.py').read_text().replace("Path('Windows/Astral.exe')","exePath").replace("Review/Launch","Review/Unpacked")
exec(script)
