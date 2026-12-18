"""Exercise real ZIP publication and failure recovery in a disposable scene."""
from pathlib import Path
import json
import tempfile
from unittest import TestCase, main
from unittest.mock import patch
from portable import NAME, package, inventory, digest


class PackageTests(TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir='tmp')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.review = self.root/'Review'
        self.review.mkdir()
        (self.root/'Windows').mkdir()
        (self.root/'Windows/Astral.exe').write_bytes(b'fixture')
        (self.root/'Windows/app.pdb').write_bytes(b'not shipped')
        (self.root/'README.md').write_text('Guide\n## 工程和证据\nexcluded',encoding='utf8')
        self.check = self.review/'check.json'
        self.expected = inventory(self.root,True)
        self.check.write_text(json.dumps(dict(passed=True,runtime_sha256=self.expected)))
        self.files = (self.root/NAME, self.review/'hashes.json', self.review/'archive.json')
        for f in self.files:
            f.write_bytes(b'previous')

    def unchanged(self):
        for file in self.files:
            self.assertEqual(file.read_bytes(),b'previous')

    def test_round_trip(self):
        result = package(self.root)
        extracted = self.root/result['extracted']
        self.assertEqual(json.loads(self.files[2].read_text()),result)
        self.assertEqual(digest(self.files[0]), result['sha256'])
        self.assertEqual(inventory(extracted,False),self.expected)
        self.assertEqual((extracted/'README.md').read_bytes(),b'Guide\n')
        self.assertEqual((extracted/'hashes.json').read_bytes(),self.files[1].read_bytes())

    def test_invalid_and_stale(self):
        (self.root/'Windows/Astral.exe').write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError,'inventory'):
            package(self.root)
        self.unchanged()
        self.check.write_text('{"passed": false}')
        with self.assertRaisesRegex(ValueError,'checks failed'):
            package(self.root)
        self.unchanged()

    def test_failure_before_publish(self):
        with patch('portable.ZipFile.extractall',side_effect=OSError),self.assertRaises(OSError):
            package(self.root)
        self.unchanged()

    def test_locked_zip_rolls_back_both_reports(self):
        replace = Path.replace
        def fail_zip(path, dest):
            if dest == self.files[0]:
                raise PermissionError('busy')
            return replace(path,dest)
        with patch.object(Path,'replace',fail_zip),self.assertRaisesRegex(PermissionError,'busy'):
            package(self.root)
        self.unchanged()
        self.assertFalse((self.root/'tmp/portable.lock').exists())

    def test_second_writer(self):
        (self.root/'tmp').mkdir()
        lock = self.root/'tmp/portable.lock'
        lock.write_bytes(b'busy')
        with self.assertRaises(FileExistsError):
            package(self.root)
        self.assertEqual(lock.read_bytes(),b'busy')
        self.unchanged()


if __name__ == '__main__':
    main()
