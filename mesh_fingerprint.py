"""Run inside Blender with -P mesh_fingerprint.py -- name. Compare reopened scenes."""
import hashlib
import json
from pathlib import Path
import sys

import bpy
import numpy as np


def fingerprint(ob):
    mesh = ob.data
    sha = hashlib.sha256()
    for collection, field, size, dtype in (
        (mesh.vertices,'co',3,np.float32), (mesh.loops,'vertex_index',1,np.int32),
        (mesh.polygons,'loop_total',1,np.int32), (mesh.polygons,'material_index',1,np.int32),
        (mesh.polygons,'use_smooth',1,np.bool_), (mesh.uv_layers.active.data,'uv',2,np.float32)
    ):
        buf = np.empty(len(collection)*size, dtype=dtype)
        collection.foreach_get(field,buf)
        if not np.isfinite(buf).all():
            raise ValueError((ob.name,field))
        sha.update(buf)
    return dict(tri=len(mesh.loops)-2*len(mesh.polygons), sha256=sha.hexdigest(),
                materials=[m.name for m in mesh.materials])


def inspect():
    scene = bpy.context.scene
    data = {}
    for ob in scene.objects:
        if ob.type not in ('MESH','CAMERA'):
            continue
        item = fingerprint(ob) if ob.type == 'MESH' else dict(lens=ob.data.lens, clip=ob.data.clip_end)
        item['matrix'] = [list(row) for row in ob.matrix_world]
        data[ob.name] = item
    return data


if __name__ == '__main__':
    tag, *inputs = sys.argv[sys.argv.index('--')+1:]
    dest = Path(__file__).parent/'Review/Opt'/f'{tag}.json'
    scene_data = {}
    if inputs:
        for path in sorted(Path(inputs[0]).glob('SM_*.fbx')):
            bpy.ops.wm.read_factory_settings(use_empty=True)
            if hasattr(bpy.ops.wm, 'fbx_import'):
                bpy.ops.wm.fbx_import(filepath=str(path.resolve()))
            else:
                bpy.ops.import_scene.fbx(filepath=str(path.resolve()))
            objects = inspect()
            if list(objects) != [path.stem]:
                raise ValueError((path.name, list(objects)))
            scene_data.update(objects)
        if not scene_data:
            raise ValueError('No exported meshes')
    else:
        scene_data = inspect()
    dest.write_text(json.dumps(scene_data,indent=2,sort_keys=True))
    print('Verified',len(scene_data),'objects,',sum(m.get('tri',0) for m in scene_data.values()),'triangles')
