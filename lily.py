import os,sys
from pathlib import Path
R=Path(__file__).resolve().parent
for ver in ['Final','ConcertTour']:
 os.environ['VERSION']=ver
 exec((R/'bp.py').read_text(encoding='utf8'),{'__file__':__file__})
 (R/('tmp/mode'+ver)).write_text((R/'tmp/mode').read_text())
exec((R/'level.py').read_text(encoding='utf8'))
