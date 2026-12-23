"""walkout_still.py - the walkout in real 3D (Blender via Python), one still frame.

    python walkout_still.py out.png [width] [height] [samples]

Cycles path tracing: real light from the doorway, volumetric rays, depth of field,
glossy floor reflections, 11 posed mannequins. ASCII only.
"""
import math
import sys

import bpy
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else "walkout.png"
RW = int(sys.argv[2]) if len(sys.argv) > 2 else 960
RH = int(sys.argv[3]) if len(sys.argv) > 3 else 540
SAMP = int(sys.argv[4]) if len(sys.argv) > 4 else 48

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMP
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.volume_bounces = 1
sc.cycles.volume_step_rate = 2.0
sc.render.resolution_x, sc.render.resolution_y = RW, RH
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Filmic" if "Filmic" in [v.identifier for v in bpy.types.ColorManagedViewSettings.bl_rna.properties["view_transform"].enum_items] else "AgX"


def mat(name, color, rough=0.5, emit=None, strength=0.0, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def put(obj, m):
    obj.data.materials.append(m)
    return obj


def box(name, loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    return put(o, m)


def sphere(loc, r, m, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=32, ring_count=16)
    o = bpy.context.object
    o.scale = scale
    bpy.ops.object.shade_smooth()
    return put(o, m)


def limb(p0, p1, r, m):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    L = float(np.linalg.norm(d))
    mid = (p0 + p1) / 2
    bpy.ops.mesh.primitive_cylinder_add(location=tuple(mid), radius=r, depth=L, vertices=20)
    o = bpy.context.object
    z = np.array([0, 0, 1.0])
    axis = np.cross(z, d / L)
    ang = math.acos(max(-1, min(1, float(np.dot(z, d / L)))))
    if np.linalg.norm(axis) > 1e-6:
        o.rotation_mode = "AXIS_ANGLE"
        o.rotation_axis_angle = (ang, *(axis / np.linalg.norm(axis)))
    bpy.ops.object.shade_smooth()
    return put(o, m)


# ---------------------------------------------------------------- materials
m_floor = mat("floor", (0.03, 0.04, 0.06), rough=0.12)
m_wall = mat("wall", (0.05, 0.07, 0.10), rough=0.8)
m_dark = mat("dark", (0.012, 0.014, 0.02), rough=0.55)
m_desk = mat("desk", (0.03, 0.035, 0.045), rough=0.4)
m_door = mat("door", (1, 0.9, 0.7), emit=(1.0, 0.82, 0.55), strength=60.0)
m_mon = mat("monitor", (0.1, 0.3, 0.5), emit=(0.2, 0.55, 0.9), strength=6.0)
m_strip = mat("strip", (0.2, 0.5, 0.8), emit=(0.25, 0.6, 1.0), strength=10.0)
m_orb = mat("orb", (1, 0.7, 0.3), emit=(1.0, 0.7, 0.3), strength=40.0)

# ---------------------------------------------------------------- room
box("floor", (0, 0, -0.05), (24, 14, 0.1), m_floor)
box("wall_back", (0, 5.5, 2.4), (24, 0.2, 5), m_wall)
box("wall_right", (7.6, 0, 2.4), (0.2, 14, 5), m_wall)
box("ceiling", (0, 0, 5.0), (24, 14, 0.1), m_dark)
box("doorway", (7.45, 0.5, 1.35), (0.05, 1.9, 2.7), m_door)
for z in (2.2, 3.1, 3.9):
    box("strip", (-2, 5.38, z), (14, 0.05, 0.05), m_strip)
# desks with monitors (background)
for i, x in enumerate(np.linspace(-6.5, 2.5, 5)):
    box("desk", (x, 3.6, 0.38), (1.9, 0.9, 0.08), m_desk)
    box("dl", (x - 0.8, 3.6, 0.18), (0.06, 0.8, 0.36), m_desk)
    box("dr", (x + 0.8, 3.6, 0.18), (0.06, 0.8, 0.36), m_desk)
    box("mon", (x, 3.85, 0.85), (0.8, 0.04, 0.5), m_mon)

# ---------------------------------------------------------------- people
def person(x, y, s, ph, orb=False):
    hip = np.array([x, y, 0.98 * s])
    sh = np.array([x + 0.03 * s, y, 1.62 * s])
    sw = math.sin(ph)
    for sgn in (-1, 1):
        a = sgn * sw * 0.48
        knee = hip + np.array([math.sin(a) * 0.5 * s, 0, -math.cos(a) * 0.5 * s])
        foot = knee + np.array([math.sin(a * 0.4) * 0.5 * s, 0, -math.cos(a * 0.4) * 0.5 * s])
        foot[2] = max(foot[2], 0.05)
        limb(hip + [0, sgn * 0.09 * s, 0], knee + [0, sgn * 0.09 * s, 0], 0.07 * s, m_dark)
        limb(knee + [0, sgn * 0.09 * s, 0], foot + [0, sgn * 0.09 * s, 0], 0.06 * s, m_dark)
        b = -sgn * sw * 0.42
        hand = sh + np.array([math.sin(b) * 0.62 * s, sgn * 0.27 * s, -math.cos(b) * 0.62 * s])
        limb(sh + [0, sgn * 0.23 * s, -0.04 * s], hand, 0.05 * s, m_dark)
    limb(hip + [0, 0, 0.05 * s], sh, 0.2 * s, m_dark)
    sphere(sh + [0, 0, 0.0], 0.24 * s, m_dark, (0.8, 1.15, 0.7))
    limb(sh, sh + [0.01, 0, 0.2 * s], 0.06 * s, m_dark)
    sphere(sh + [0.03 * s, 0, 0.34 * s], 0.13 * s, m_dark)
    if orb:
        sphere(hand + [0.05, 0, -0.02], 0.09, m_orb)
        bpy.ops.object.light_add(type="POINT", location=tuple(hand + [0.1, 0, 0]))
        l = bpy.context.object
        l.data.energy = 120
        l.data.color = (1.0, 0.7, 0.35)
        l.data.shadow_soft_size = 0.1


n = 11
for i in range(n):
    x = -5.8 + i * 0.95 + (0.25 if i % 3 == 0 else 0)
    y = [-0.2, 0.9, -0.9, 0.4, -0.5, 1.2, -1.2, 0.2, -0.3, 0.8, 0.0][i]
    s = 0.93 + 0.12 * ((i * 5) % 4) / 3
    person(x, y, s, i * 1.4 + 0.3, orb=(i == n - 1))

# ---------------------------------------------------------------- lights
bpy.ops.object.light_add(type="AREA", location=(7.2, 0.5, 1.4))
dl = bpy.context.object
dl.data.shape = "RECTANGLE"
dl.data.size, dl.data.size_y = 1.9, 2.7
dl.data.energy = 14000
dl.data.color = (1.0, 0.78, 0.5)
dl.rotation_euler = (0, math.radians(-90), 0)
bpy.ops.object.light_add(type="AREA", location=(-3, 5.0, 3.0))
fl = bpy.context.object
fl.data.size = 8
fl.data.energy = 600
fl.data.color = (0.35, 0.6, 1.0)
fl.rotation_euler = (math.radians(90), 0, 0)

# ---------------------------------------------------------------- volume (god rays)
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 2.4))
v = bpy.context.object
v.scale = (12, 7, 2.5)
vm = bpy.data.materials.new("fog")
vm.use_nodes = True
nt = vm.node_tree
for nd in list(nt.nodes):
    nt.nodes.remove(nd)
out = nt.nodes.new("ShaderNodeOutputMaterial")
pv = nt.nodes.new("ShaderNodeVolumePrincipled")
pv.inputs["Density"].default_value = 0.011
pv.inputs["Anisotropy"].default_value = 0.55
pv.inputs["Color"].default_value = (1, 0.9, 0.8, 1)
nt.links.new(pv.outputs["Volume"], out.inputs["Volume"])
v.data.materials.append(vm)

w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.015, 0.03, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.3

# ---------------------------------------------------------------- camera + DOF
bpy.ops.object.empty_add(location=(1.5, 0, 1.4))
focus = bpy.context.object
focus.location = (0.5, 0, 1.3)
bpy.ops.object.camera_add(location=(-10.5, -8.2, 1.0))
cam = bpy.context.object
cam.data.lens = 30
cam.data.dof.use_dof = True
cam.data.dof.focus_object = focus
cam.data.dof.aperture_fstop = 2.8
tc = cam.constraints.new("TRACK_TO")
tc.target = focus
tc.track_axis = "TRACK_NEGATIVE_Z"
tc.up_axis = "UP_Y"
sc.camera = cam

bpy.ops.render.render(write_still=False)
img = bpy.data.images["Render Result"]
tmp = OUT.replace(".png", "_raw.png")
img.save_render(tmp)
print("raw saved", tmp)
