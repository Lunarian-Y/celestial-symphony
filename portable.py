"""Package the current, verified Shipping files only. Never include reference art or project caches."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib,json,os,uuid
root=Path(__file__).resolve().parent
review=root/'Review'
os.chdir(root)
def digest(path):
 with path.open('rb') as src:return hashlib.file_digest(src,'sha256').hexdigest()
checks=json.loads((review/'check.json').read_text(encoding='utf-8-sig'))
assert checks['passed']
expected=checks['runtime_sha256']
assert expected and all(key.startswith('Windows/') for key in expected)
assert expected=={f.as_posix():digest(f) for f in Path('Windows').rglob('*') if f.is_file() and f.suffix.lower()!='.pdb' and 'Saved' not in f.parts}
hashfile=review/'hashes.json'
hashfile.write_text(json.dumps(expected,indent=2),encoding='utf8')
manual=Path('README.md').read_text(encoding='utf-8-sig').split('## 工程和证据')[0]
tmp=root/'tmp'
stage=tmp/('verify-'+uuid.uuid4().hex[:7])
stage.mkdir()
name='Celestial-Symphony-Win64.zip'
archive=stage.with_suffix('.zip')
with ZipFile(archive,'x',ZIP_DEFLATED,compresslevel=2) as z:
 for f in expected:z.write(f,f)
 z.writestr('README.md',manual)
 z.write(hashfile,'hashes.json')
with ZipFile(archive) as z:
 assert sorted(z.namelist())==sorted([*expected,'README.md','hashes.json'])
 z.extractall(stage)
assert (stage/'README.md').read_text(encoding='utf8')==manual
assert (stage/'hashes.json').read_bytes()==hashfile.read_bytes()
assert expected=={k:digest(stage/k) for k in expected}
assert expected=={f.relative_to(stage).as_posix():digest(f) for f in (stage/'Windows').rglob('*') if f.is_file()}
archive.replace(name)
record={'file':name,'size':Path(name).stat().st_size,'sha256':digest(Path(name)),'extracted':str(stage.relative_to(root)),'runtime_count':len(expected),'runtime_size':sum(Path(k).stat().st_size for k in expected),'unpacked_equal':True}
(review/'archive.json').write_text(json.dumps(record,indent=2))
print(record)


