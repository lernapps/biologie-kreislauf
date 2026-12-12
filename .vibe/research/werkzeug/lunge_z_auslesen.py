# Liest aus Z-Anatomy (Startup.blend) die Teile für lunge_z_bauen.py aus (pip-Paket bpy, Skripte der Datei bleiben aus).
# Aufruf: python3 -I lunge_z_auslesen.py <bpy-Ordner> <Startup.blend> <teile.npz>
import sys
sys.path.insert(0, sys.argv[1])
import bpy, numpy as np, re
bpy.ops.wm.open_mainfile(filepath=sys.argv[2], use_scripts=False, load_ui=False)
out = sys.argv[3]
for o in bpy.data.objects:
    if re.search(r"diaphragm|central tendon|crus", o.name, re.I): print("D", o.type, repr(o.name), len(o.data.polygons) if o.type=="MESH" else -1)
want = [o for o in bpy.data.objects if (o.type in ("MESH","CURVE") and any(c.name in ("Bronchi","Lungs") for c in o.users_collection)) or o.name in ("Trachea","Pleura") or re.fullmatch(r"(Diaphragm|.*[Dd]iaphragm.*)", o.name) and o.type=="MESH" and len(o.data.polygons)>0 and "node" not in o.name and "elvic" not in o.name]
dg = bpy.context.evaluated_depsgraph_get()
res = {}
for o in want:
    for m in o.modifiers: print("  mod", o.name, m.type, getattr(m,"levels",None), getattr(m,"render_levels",None), m.show_viewport)
    e = o.evaluated_get(dg)
    try: me = e.to_mesh()
    except Exception as x: print("ERR", o.name, x); continue
    me.calc_loop_triangles()
    n = len(me.vertices); t = len(me.loop_triangles)
    if not t: print("leer", o.type, o.name); continue
    v = np.empty(n*3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1,3)
    f = np.empty(t*3, np.int32); me.loop_triangles.foreach_get("vertices", f); f = f.reshape(-1,3)
    M = np.array(o.matrix_world)
    v = v @ M[:3,:3].T + M[:3,3]
    res[o.name+"|v"] = v; res[o.name+"|f"] = f
    print(o.type, repr(o.name), n, t, v.min(0).round(3), v.max(0).round(3), "hidden", o.hide_viewport, o.hide_get() if o.name in bpy.context.view_layer.objects else None, "parent", o.parent.name if o.parent else None)
    e.to_mesh_clear()
np.savez(out, **res)
