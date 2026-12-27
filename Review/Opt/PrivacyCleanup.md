# Public source metadata cleanup (2026-12-27)

The public checkout was repaired in an isolated workspace. The original delivered Windows package and historical performance evidence were not rebuilt, overwritten or rebenchmarked.

- Four verification JSON reports had previously been corrected to scene-relative paths, retaining all 25 original runtime hashes and original checks.
- 44 FBX source files: only the structured original application filename property was replaced with the repository-relative Blender source reference. A full parsed-FBX-tree comparison verified all other properties were unchanged. All 44 were independently reopened in Blender 5.2.2 and matched the recorded import fingerprints.
- Blender source: reopened after resaving with the saved file-browser directory sanitized. All 45 entries (meshes and cameras) matched the recorded scene fingerprints. The resulting compressed file was directly decompressed and checked.
- UE 5.9: 95 static mesh asset import records and two PNG texture import records were repaired, including the Interchange cached texture paths via reimport of the same source images. Source-data paths are relative; texture properties were compared. A separate editor process reopened all 97 assets and compared LOD vertex/triangle counts, bounds, materials, collision settings and texture dimensions/settings as applicable. The original level's 44 readback entries matched, including transform, mesh, material, collision, player start and game mode. No package or runtime performance regression claim is made.
- The asset manifest now records the 42 current formal FBX source SHA-256 values. Historical geometry fingerprints and runtime hashes remain unchanged.
- Prepublication check: run `python public_path_check.py --check-home-name` on the Windows authoring machine. It checks the tracked source files including compressed Blender data and common Windows path encodings, reporting only the affected repository-relative filenames. Do not publish generated editor logs, temporary caches, validation copies, or backup files. The current checkout passed this check.
- This is a normal follow-up commit. Historical commits may retain old metadata; no history rewrite or visibility change was made.

