# cockpit_generator_blender.py
# Low-Poly-3D-Cockpit für Vega Strike / Blender
# 8 Monitore, kompakt, untereinander, gerade zum Betrachter
# 1 Monitor am Schwenkarm links oben
#
# Ausführen: Blender -> Scripting -> New -> einfügen -> Alt+P
# Danach: Shift+F5 für 3D-Ansicht, Home zum Einpassen

import bpy
import bmesh
import math
from mathutils import Vector

# ============================================================================
# KONFIGURATION
# ============================================================================
COCKPIT_WIDTH  = 2.4
COCKPIT_DEPTH  = 1.6
COCKPIT_HEIGHT = 1.0

# Monitore – kompakt, untereinander
SCREEN_COUNT   = 8
SCREEN_W       = 0.30
SCREEN_H       = 0.20
SCREEN_DEPTH   = 0.02
SCREEN_GAP_X   = 0.03   # horizontaler Abstand
SCREEN_GAP_Y   = 0.03   # vertikaler Abstand

# Layout: 2 Reihen à 4 Monitore (untereinander, gerade zum Betrachter)
SCREEN_COLS    = 4
SCREEN_ROWS    = 2

# Farben
COL_HULL       = (0.12, 0.13, 0.16, 1.0)
COL_HULL_DARK  = (0.06, 0.07, 0.09, 1.0)
COL_TRIM       = (0.35, 0.35, 0.40, 1.0)
COL_SCREEN     = (0.02, 0.10, 0.18, 1.0)
COL_SCREEN_EM  = (0.0, 0.6, 1.0, 1.0)

# ============================================================================
# HILFSFUNKTIONEN
# ============================================================================
def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

def make_material(name, color, metallic=0.0, roughness=0.6, emission=None):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
        if emission is not None:
            if "Emission Color" in bsdf.inputs:
                bsdf.inputs["Emission Color"].default_value = emission
                bsdf.inputs["Emission Strength"].default_value = 2.0
            elif "Emission" in bsdf.inputs:
                bsdf.inputs["Emission"].default_value = emission
    return mat

def add_box(name, size, location, rotation=(0,0,0), material=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z *= size[2]
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    obj.rotation_euler = rotation
    bpy.context.collection.objects.link(obj)
    if material:
        obj.data.materials.append(material)
    return obj

def add_cylinder(name, radius, depth, location, rotation=(0,0,0), material=None, verts=12):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts,
                          radius1=radius, radius2=radius, depth=depth)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    obj.rotation_euler = rotation
    bpy.context.collection.objects.link(obj)
    if material:
        obj.data.materials.append(material)
    return obj

# ============================================================================
# COCKPIT-GEOMETRIE
# ============================================================================
def build_hull(mat_hull, mat_dark, mat_trim):
    objs = []

    # Hauptkonsole: flacher Bogen (8 Segmente)
    segs = 8
    radius = COCKPIT_WIDTH / 2.0
    arch_depth = COCKPIT_DEPTH * 0.55

    bm = bmesh.new()
    bottom_verts = []
    top_verts = []
    for i in range(segs + 1):
        t = i / segs
        angle = math.pi * t
        x = math.cos(angle) * radius
        y = math.sin(angle) * arch_depth
        bottom_verts.append(bm.verts.new((x, 0.0, 0.0)))
        top_verts.append(bm.verts.new((x, y, COCKPIT_HEIGHT)))
    for i in range(segs):
        bm.faces.new((bottom_verts[i], bottom_verts[i+1], top_verts[i+1], top_verts[i]))
    bm.faces.new(top_verts)

    mesh = bpy.data.meshes.new("Cockpit_Hull")
    bm.to_mesh(mesh)
    bm.free()
    hull = bpy.data.objects.new("Cockpit_Hull", mesh)
    bpy.context.collection.objects.link(hull)
    hull.data.materials.append(mat_hull)
    objs.append(hull)

    # Bodenplatte
    floor = add_box("Cockpit_Floor",
                    (COCKPIT_WIDTH, COCKPIT_DEPTH, 0.05),
                    (0, COCKPIT_DEPTH * 0.3, -0.025),
                    material=mat_dark)
    objs.append(floor)

    # Seitenholme
    for side in (-1, 1):
        x = side * (COCKPIT_WIDTH / 2.0 - 0.04)
        strut = add_box(f"Cockpit_Strut_{'L' if side < 0 else 'R'}",
                        (0.06, COCKPIT_DEPTH * 0.9, 0.10),
                        (x, COCKPIT_DEPTH * 0.35, COCKPIT_HEIGHT * 0.5),
                        material=mat_trim)
        objs.append(strut)

    # Oberer Rahmen
    top_bar = add_box("Cockpit_TopBar",
                      (COCKPIT_WIDTH * 0.9, 0.05, 0.04),
                      (0, COCKPIT_DEPTH * 0.15, COCKPIT_HEIGHT + 0.02),
                      material=mat_trim)
    objs.append(top_bar)

    return objs

def build_screens(mat_screen, mat_screen_em):
    """
    8 Monitore: 2 Reihen à 4, kompakt, untereinander,
    gerade zum Betrachter ausgerichtet (keine Drehung um Z).
    """
    screens = []

    total_w = SCREEN_COLS * SCREEN_W + (SCREEN_COLS - 1) * SCREEN_GAP_X
    total_h = SCREEN_ROWS * SCREEN_H + (SCREEN_ROWS - 1) * SCREEN_GAP_Y

    # Mittelpunkt des Monitor-Blocks
    center_x = 0.0
    center_y = COCKPIT_DEPTH * 0.20
    center_z = COCKPIT_HEIGHT * 0.62

    start_x = center_x - total_w / 2.0 + SCREEN_W / 2.0
    start_z = center_z + total_h / 2.0 - SCREEN_H / 2.0

    idx = 0
    for row in range(SCREEN_ROWS):
        for col in range(SCREEN_COLS):
            x = start_x + col * (SCREEN_W + SCREEN_GAP_X)
            z = start_z - row * (SCREEN_H + SCREEN_GAP_Y)
            y = center_y

            # Rahmen
            frame = add_box(f"Screen_Frame_{idx}",
                            (SCREEN_W + 0.02, SCREEN_DEPTH, SCREEN_H + 0.02),
                            (x, y, z),
                            rotation=(0, 0, 0),
                            material=mat_screen)
            screens.append(frame)

            # Anzeigefläche (leicht nach vorne, zum Betrachter)
            panel = add_box(f"Screen_Panel_{idx}",
                            (SCREEN_W, 0.004, SCREEN_H),
                            (x, y - SCREEN_DEPTH * 0.5 - 0.002, z),
                            rotation=(0, 0, 0),
                            material=mat_screen_em)
            screens.append(panel)

            idx += 1

    return screens

def build_center_console(mat_dark, mat_trim):
    objs = []
    mid = add_box("Center_Console",
                  (0.9, 0.5, 0.25),
                  (0, COCKPIT_DEPTH * 0.55, COCKPIT_HEIGHT * 0.25),
                  rotation=(math.radians(-20), 0, 0),
                  material=mat_dark)
    objs.append(mid)

    trim = add_box("Center_Trim",
                   (0.8, 0.04, 0.03),
                   (0, COCKPIT_DEPTH * 0.70, COCKPIT_HEIGHT * 0.25 + 0.10),
                   rotation=(math.radians(-20), 0, 0),
                   material=mat_trim)
    objs.append(trim)
    return objs

def build_arm_monitor(mat_screen, mat_screen_em, mat_trim):
    """
    1 zusätzlicher Monitor links oben an einem Schwenkarm.
    """
    objs = []

    # Position links oben
    arm_base = Vector((-COCKPIT_WIDTH * 0.38, COCKPIT_DEPTH * 0.25, COCKPIT_HEIGHT * 1.02))
    arm_elbow = Vector((-COCKPIT_WIDTH * 0.48, COCKPIT_DEPTH * 0.10, COCKPIT_HEIGHT * 0.92))
    arm_end = Vector((-COCKPIT_WIDTH * 0.42, COCKPIT_DEPTH * 0.05, COCKPIT_HEIGHT * 0.80))

    # Basis (kleiner Zylinder)
    base = add_cylinder("Arm_Base", 0.035, 0.06, arm_base,
                        rotation=(0, 0, 0), material=mat_trim, verts=8)
    objs.append(base)

    # Arm-Segment 1 (Basis -> Ellbogen)
    seg1_vec = arm_elbow - arm_base
    seg1_len = seg1_vec.length
    seg1_mid = (arm_base + arm_elbow) / 2.0
    seg1_rot = seg1_vec.to_track_quat('Z', 'Y').to_euler()
    seg1 = add_cylinder("Arm_Seg1", 0.018, seg1_len, seg1_mid,
                        rotation=seg1_rot, material=mat_trim, verts=8)
    objs.append(seg1)

    # Arm-Segment 2 (Ellbogen -> Ende)
    seg2_vec = arm_end - arm_elbow
    seg2_len = seg2_vec.length
    seg2_mid = (arm_elbow + arm_end) / 2.0
    seg2_rot = seg2_vec.to_track_quat('Z', 'Y').to_euler()
    seg2 = add_cylinder("Arm_Seg2", 0.018, seg2_len, seg2_mid,
                        rotation=seg2_rot, material=mat_trim, verts=8)
    objs.append(seg2)

    # Monitor am Ende, leicht nach innen gedreht
    mon_rot_z = math.radians(15)
    mon_frame = add_box("Arm_Screen_Frame",
                        (SCREEN_W + 0.02, SCREEN_DEPTH, SCREEN_H + 0.02),
                        arm_end,
                        rotation=(0, 0, mon_rot_z),
                        material=mat_screen)
    objs.append(mon_frame)

    mon_panel = add_box("Arm_Screen_Panel",
                        (SCREEN_W, 0.004, SCREEN_H),
                        arm_end + Vector((0, -SCREEN_DEPTH * 0.5 - 0.002, 0)),
                        rotation=(0, 0, mon_rot_z),
                        material=mat_screen_em)
    objs.append(mon_panel)

    return objs

# ============================================================================
# MAIN
# ============================================================================
def main():
    clear_scene()

    mat_hull      = make_material("Cockpit_Hull", COL_HULL, metallic=0.2, roughness=0.7)
    mat_dark      = make_material("Cockpit_Dark", COL_HULL_DARK, metallic=0.1, roughness=0.8)
    mat_trim      = make_material("Cockpit_Trim", COL_TRIM, metallic=0.6, roughness=0.4)
    mat_screen    = make_material("Screen_Frame", COL_SCREEN, metallic=0.0, roughness=0.9)
    mat_screen_em = make_material("Screen_Panel", COL_SCREEN, emission=COL_SCREEN_EM)

    hull_objs    = build_hull(mat_hull, mat_dark, mat_trim)
    screen_objs  = build_screens(mat_screen, mat_screen_em)
    console_objs = build_center_console(mat_dark, mat_trim)
    arm_objs     = build_arm_monitor(mat_screen, mat_screen_em, mat_trim)

    all_objs = hull_objs + screen_objs + console_objs + arm_objs

    coll = bpy.data.collections.new("Cockpit")
    bpy.context.scene.collection.children.link(coll)
    for obj in all_objs:
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        coll.objects.link(obj)

    total_polys = sum(len(o.data.polygons) for o in all_objs)
    print(f"[Cockpit] Erzeugt: {len(all_objs)} Objekte")
    print(f"[Cockpit] Polygone gesamt: {total_polys}")
    print("[Cockpit] Fertig. Shift+F5 für 3D-Ansicht, Home zum Einpassen.")

if __name__ == "__main__":
    main()