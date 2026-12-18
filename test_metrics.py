"""Regression checks on isolated copies of an actual Performance capture."""
import json
from pathlib import Path
from contextlib import chdir
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
import shutil

from metrics import read_run, COARSE
from report_fps import aggregate


class ProfileTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory(dir='tmp')
        cls.addClassCleanup(cls.tmp.cleanup)
        root = Path(cls.tmp.name).resolve()
        cls.review = root/'Review/Base01'
        shutil.copytree('Review/Base01', cls.review)
        cls.doc = json.loads((cls.review/'perf.json').read_text())
        src = Path(cls.doc['source'])
        cls.csv = root/src
        cls.csv.parent.mkdir(parents=True)
        shutil.copy2(src, cls.csv)
        cls.enterClassContext(chdir(root))

    def read(self):
        return read_run('Performance','Base01')[0]

    def test_raw_over_stale_cache(self):
        (self.review/'frames.csv').write_text('stale')
        (self.review/'perf.json').write_text('{}')
        self.assertEqual(self.read(), self.doc)
        self.assertEqual(aggregate('Performance',['Base01'],COARSE)['VSM1']['fps'], self.doc['steady']['fps'])

    def test_missing_shot_exit_resolution_and_debug(self):
        for name, old, new in [('input.txt','printwindow 08stairs','missing'),
                               ('input.txt','exit 777003 False','invalid'),
                               ('session.log','r.ScreenPercentage = "100"','r.ScreenPercentage = "75"'),
                               ('session.log','LogExit: Exiting.', 'Set new viewmode: Debug\nLogExit: Exiting.')]:
            path = self.review/name
            data = path.read_bytes()
            self.assertIn(old.encode(), data)
            with self.subTest(old=old), self.assertRaises(ValueError):
                try:
                    path.write_bytes(data.replace(old.encode(),new.encode()))
                    self.read()
                finally:
                    path.write_bytes(data)
                    shutil.copystat(Path(__file__).parent/'Review/Base01'/name,path)

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'duplicate'):
            aggregate('Performance',['Base01','Base01'],COARSE)

    def test_missing_image(self):
        with patch('metrics.Image.open',side_effect=FileNotFoundError), self.assertRaises(FileNotFoundError):
            self.read()

    def test_short_and_foreign_csv(self):
        import os
        data = self.csv.read_bytes()
        stat = self.csv.stat()
        for bad in (data.split(b'\n',2)[0]+b'\n'+data.split(b'\n',2)[2],
                    data.replace(b'Base01',b'Other1')):
            self.assertNotEqual(bad,data)
            with self.assertRaises(ValueError):
                try:
                    self.csv.write_bytes(bad)
                    os.utime(self.csv, ns=(stat.st_atime_ns, stat.st_mtime_ns))
                    self.read()
                finally:
                    self.csv.write_bytes(data)
                    os.utime(self.csv, ns=(stat.st_atime_ns, stat.st_mtime_ns))


if __name__ == '__main__':
    main()
