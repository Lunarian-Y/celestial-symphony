"""Read-only prepublication scan of tracked source files; no matches are printed.

Run from this repository: python public_path_check.py --check-home-name
For compressed .blend files, use python-zstandard or the Zstandard library
bundled with Git for Windows. An unreadable file fails the check.
"""
from pathlib import Path
import argparse
import ctypes
import ctypes.util
import io
import json
import os
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
MAGIC = b"\x28\xb5\x2f\xfd"
USER_PREFIX = (
    re.compile(rb"[A-Z]:[\\/]+Users[\\/]+", re.I),
    re.compile(rb"[A-Z]\x00:\x00(?:[\\/]\x00)+U\x00s\x00e\x00r\x00s\x00(?:[\\/]\x00)+", re.I),
    re.compile(rb"\x00[A-Z]\x00:(?:\x00[\\/])+\x00U\x00s\x00e\x00r\x00s(?:\x00[\\/])+", re.I),
)

def decompress_blend(data):
    try:
        import zstandard
        with zstandard.ZstdDecompressor().stream_reader(io.BytesIO(data)) as reader:
            return reader.read()
    except ImportError:
        pass
    candidates = []
    git = shutil.which("git")
    if os.name == "nt" and git:
        base = Path(git).resolve().parent.parent
        candidates += [str(base / arch / "bin" / "libzstd.dll") for arch in ("ucrt64", "mingw64")]
    native = ctypes.util.find_library("zstd")
    if native:
        candidates.append(native)
    for candidate in candidates:
        try:
            handle = None
            if os.name == "nt" and Path(candidate).is_absolute():
                handle = os.add_dll_directory(str(Path(candidate).parent))
            z = ctypes.CDLL(candidate)
        except OSError:
            continue
        z.ZSTD_decompressBound.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
        z.ZSTD_decompressBound.restype = ctypes.c_ulonglong
        z.ZSTD_decompress.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_size_t]
        z.ZSTD_decompress.restype = ctypes.c_size_t
        z.ZSTD_isError.argtypes = [ctypes.c_size_t]
        z.ZSTD_isError.restype = ctypes.c_uint
        size = z.ZSTD_decompressBound(data, len(data))
        if not 0 < size <= 1024**3:
            raise ValueError("Unreasonable Zstandard decompression bound")
        buffer = ctypes.create_string_buffer(size)
        used = z.ZSTD_decompress(buffer, size, data, len(data))
        if z.ZSTD_isError(used):
            raise ValueError("Zstandard decompression failed")
        return buffer.raw[:used]
    raise RuntimeError("Zstandard support is required to inspect the compressed Blender file")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-home-name", action="store_true",
                        help="also check the current Windows account-folder name in common encodings")
    args = parser.parse_args()
    names = []
    if args.check_home_name:
        name = Path.home().name
        names = [name.encode(enc) for enc in ("utf-8", "utf-16le", "utf-16be")]
        names.append(json.dumps(name, ensure_ascii=True)[1:-1].encode())
    tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"]).split(b"\0")
    paths = [Path(os.fsdecode(p)) for p in tracked if p]
    failed = []
    for path in paths:
        data = (ROOT / path).read_bytes()
        if path.suffix.lower() == ".blend" and data.startswith(MAGIC):
            data = decompress_blend(data)
        if any(p.search(data) for p in USER_PREFIX) or any(n in data for n in names):
            failed.append(path.as_posix())
    print(f"Checked {len(paths)} tracked files; flagged {len(failed)}.")
    for path in failed:
        print("Review:", path)
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())

