"""Build a verified offline archive without publishing partial results."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from tempfile import TemporaryDirectory, mkdtemp
import hashlib
import json
import shutil

NAME = 'Celestial-Symphony-Win64.zip'


def digest(path):
    with path.open('rb') as src:
        return hashlib.file_digest(src, 'sha256').hexdigest()


def verify(condition, message):
    if not condition:
        raise ValueError(message)


def inventory(root, shipping):
    results = {}
    for file in (root/'Windows').rglob('*'):
        rel = file.relative_to(root)
        if shipping and ('Saved' in rel.parts or file.suffix.lower() == '.pdb'):
            continue
        if file.is_file():
            verify(file.resolve().is_relative_to(root/'Windows'), 'Unexpected external runtime file')
            results[rel.as_posix()] = digest(file)
    return results


def publish(stage, root):
    # Swap the ZIP last. Only the two small reports can need rollback.
    changed = []
    try:
        for name in ('hashes.json', 'archive.json'):
            dest = root/'Review'/name
            backup = stage/('old-'+name) if dest.exists() else None
            if backup:
                shutil.copy2(dest, backup)
            (stage/name).replace(dest)
            changed.append((dest, backup))
        (stage/NAME).replace(root/NAME)
    except BaseException:
        for dest, backup in reversed(changed):
            if backup:
                backup.replace(dest)
            else:
                dest.unlink(missing_ok=True)
        raise


def build(root, stage):
    checks = json.loads((root/'Review/check.json').read_text(encoding='utf-8-sig'))
    verify(checks.get('passed') is True, 'Delivery checks failed')
    expected = checks['runtime_sha256']
    verify('Windows/Astral.exe' in expected and expected == inventory(root, True),
           'Runtime inventory changed since verification')
    manual = (root/'README.md').read_text(encoding='utf-8-sig').split('## 工程和证据')[0]
    hashes = json.dumps(expected, indent=2).encode()
    (stage/'hashes.json').write_bytes(hashes)
    archive = stage/NAME
    with ZipFile(archive, 'x', ZIP_DEFLATED, compresslevel=2) as z:
        for key in expected:
            z.write(root/key, key)
        z.writestr('README.md', manual)
        z.writestr('hashes.json', hashes)
    unpacked = Path(mkdtemp(prefix='verify-',dir=root/'tmp'))
    with ZipFile(archive) as z:
        verify(sorted(z.namelist()) == sorted([*expected,'README.md','hashes.json']), 'ZIP entries changed')
        z.extractall(unpacked)
    verify((unpacked/'README.md').read_bytes() == manual.encode(), 'Manual mismatch')
    verify((unpacked/'hashes.json').read_bytes() == hashes, 'Hash list mismatch')
    verify(inventory(unpacked, False) == expected, 'Extracted runtime mismatch')
    record = dict(file=NAME, size=archive.stat().st_size, sha256=digest(archive),
                  extracted=str(unpacked.relative_to(root)), runtime_count=len(expected),
                  runtime_size=sum((unpacked/k).stat().st_size for k in expected), unpacked_equal=True)
    (stage/'archive.json').write_text(json.dumps(record,indent=2),encoding='utf8')
    publish(stage,root)
    return record


def package(root):
    root = root.resolve()
    tmp = root/'tmp'
    tmp.mkdir(exist_ok=True)
    lock = tmp/'portable.lock'
    with lock.open('x') as f:
        f.write('Archive build in progress')
    try:
        with TemporaryDirectory(prefix='pack-',dir=tmp) as folder:
            return build(root,Path(folder))
    finally:
        lock.unlink()


if __name__ == '__main__':
    print(package(Path(__file__).parent))
