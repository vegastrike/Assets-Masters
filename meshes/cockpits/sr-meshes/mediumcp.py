# cockpit_generator_blender.py
# Erzeugt ein Low-Poly-3D-Cockpit für Vega Strike (oder Export nach XMESH/BFXM)
# 8 Monitore, Boeing-artiges Panorama, ~2/3 Sichtfläche, wenige Polygone
#
# Ausführen: Blender -> Scripting -> New -> Text einfügen -> Run Script
# Danach: Datei -> Exportieren -> XMesh (oder BFXM, je nach Add-on)

import bpy
import bmesh
import math
from mathutils import Vector, Matrix

# ============================================================================
# KONFIGURATION
# ============================================================================
COCKPIT_WIDTH  = 2.4      # Breite der Konsole (Meter)
COCKPIT_DEPTH  = 1.6      # Tiefe (nach vorne)
COCKPIT_HEIGHT = 1.0      # Höhe der Konsole
SCREEN_COUNT   = 8        # 8 Monitore
SCREEN_W       = 0.28     # Monitorbreite
SCREEN_H       = 0.18     # Monitorhöhe
SCREEN_DEPTH   = 0.015    # Dicke des Monitors

# Farben (RGBA)
COL_HULL       = (0.12, 0.13, 0.16, 1.0)
COL_HULL_DARK  = (0.06, 0.07, 0.09, 1.0)
COL_TRIM       = (0.35, 0.35, 0.40, 1.0)
COL_SCREEN     = (0.02, 0.10, 0.18, 1.0)
COL_SCREEN_EM  = (0.0, 0.6, 1.0, 1.0)   # Emission (für Blender-Material)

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
            # Blender 4.x: Emission Color + Emission Strength
            if "Emission Color" in bsdf.inputs:
                bsdf.inputs["Emission Color"].default_value = emission
                bsdf.inputs["Emission Strength"].default_value = 2.0
            elif "Emission" in bsdf.inputs:
                bsdf.inputs["Emission"].default_value = emission
    return mat

def add_box(name, size, location, rotation=(0,0,0), material=None):
    """Erzeugt eine Box mit minimalen Polygonen (12 Tris / 6 Quads)."""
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

def add_plane(name, size, location, rotation=(0,0,0), material=None):
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z = 0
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
    """
    Erzeugt die Cockpit-Konsole als Low-Poly-Halbkreis mit
    ~2/3 Sichtfläche (d. h. die Konsole bedeckt nur das untere Drittel).
    """
    objs = []

    # 1) Hauptkonsole: flacher Halbkreis (Bogen) aus 8 Segmenten
    segs = 8
    radius = COCKPIT_WIDTH / 2.0
    arch_depth = COCKPIT_DEPTH * 0.55

    bm = bmesh.new()
    # Untere Kante (gerade) + obere Kante (Bogen)
    bottom_verts = []
    top_verts = []
    for i in range(segs + 1):
        t = i / segs
        angle = math.pi * t  # 0..pi
        x = math.cos(angle) * radius
        y = math.sin(angle) * arch_depth
        bottom_verts.append(bm.verts.new((x, 0.0, 0.0)))
        top_verts.append(bm.verts.new((x, y, COCKPIT_HEIGHT)))

    # Seitenwände
    for i in range(segs):
        bm.faces.new((bottom_verts[i], bottom_verts[i+1], top_verts[i+1], top_verts[i]))

    # Vorderseite (Bogen) schließen
    bm.faces.new(top_verts)

    mesh = bpy.data.meshes.new("Cockpit_Hull")
    bm.to_mesh(mesh)
    bm.free()
    hull = bpy.data.objects.new("Cockpit_Hull", mesh)
    bpy.context.collection.objects.link(hull)
    hull.data.materials.append(mat_hull)
    objs.append(hull)

    # 2) Untere Abdeckung (Bodenplatte)
    floor = add_box("Cockpit_Floor",
                    (COCKPIT_WIDTH, COCKPIT_DEPTH, 0.05),
                    (0, COCKPIT_DEPTH * 0.3, -0.025),
                    material=mat_dark)
    objs.append(floor)

    # 3) Seitenholme (links/rechts) – schmale Streben
    for side in (-1, 1):
        x = side * (COCKPIT_WIDTH / 2.0 - 0.04)
        strut = add_box(f"Cockpit_Strut_{'L' if side < 0 else 'R'}",
                        (0.06, COCKPIT_DEPTH * 0.9, 0.10),
                        (x, COCKPIT_DEPTH * 0.35, COCKPIT_HEIGHT * 0.5),
                        material=mat_trim)
        objs.append(strut)

    # 4) Oberer Rahmen (schmale Leiste über den Monitoren)
    top_bar = add_box("Cockpit_TopBar",
                      (COCKPIT_WIDTH * 0.9, 0.05, 0.04),
                      (0, COCKPIT_DEPTH * 0.15, COCKPIT_HEIGHT + 0.02),
                      material=mat_trim)
    objs.append(top_bar)

    return objs

def build_screens(mat_screen, mat_screen_em):
    """
    Erzeugt 8 Monitore in Boeing-artiger Panorama-Anordnung:
    - 3 links (leicht nach innen gedreht)
    - 2 mittig (gerade)
    - 3 rechts (leicht nach innen gedreht)
    """
    screens = []
    n = SCREEN_COUNT
    half = n // 2  # 4 links, 4 rechts (bei 8)
    arc_radius = COCKPIT_WIDTH * 0.55
    arc_center = Vector((0.0, COCKPIT_DEPTH * 0.15, COCKPIT_HEIGHT * 0.55))

    for i in range(n):
        # Winkel von -60° bis +60° (Panorama)
        t = i / (n - 1)
        angle = math.radians(-60 + 120 * t)
        x = math.sin(angle) * arc_radius
        y = math.cos(angle) * arc_radius * 0.45 + arc_center.y
        z = arc_center.z

        # Rotation: Monitor zeigt nach innen (zur Mitte)
        rot_z = -angle * 0.9
        rot_x = math.radians(8)  # leichte Neigung nach oben

        # Rahmen (dunkel)
        frame = add_box(f"Screen_Frame_{i}",
                        (SCREEN_W + 0.02, SCREEN_DEPTH, SCREEN_H + 0.02),
                        (x, y, z),
                        rotation=(rot_x, 0, rot_z),
                        material=mat_screen)
        screens.append(frame)

        # Anzeigefläche (emissiv, leicht vor dem Rahmen)
        # Position etwas nach vorne (in Blickrichtung)
        forward = Vector((math.sin(angle), math.cos(angle), 0.0)).normalized()
        panel_pos = Vector((x, y, z)) + forward * (SCREEN_DEPTH * 0.5 + 0.002)
        panel = add_box(f"Screen_Panel_{i}",
                        (SCREEN_W, 0.004, SCREEN_H),
                        panel_pos,
                        rotation=(rot_x, 0, rot_z),
                        material=mat_screen_em)
        screens.append(panel)

    return screens

def build_center_console(mat_dark, mat_trim):
    """Mittlere Konsole (Mittelkonsole) unter den Monitoren."""
    objs = []
    # Schräge Mittelkonsole
    mid = add_box("Center_Console",
                  (0.9, 0.5, 0.25),
                  (0, COCKPIT_DEPTH * 0.55, COCKPIT_HEIGHT * 0.25),
                  rotation=(math.radians(-20), 0, 0),
                  material=mat_dark)
    objs.append(mid)

    # Kleine Trim-Leiste
    trim = add_box("Center_Trim",
                   (0.8, 0.04, 0.03),
                   (0, COCKPIT_DEPTH * 0.70, COCKPIT_HEIGHT * 0.25 + 0.10),
                   rotation=(math.radians(-20), 0, 0),
                   material=mat_trim)
    objs.append(trim)
    return objs

# ============================================================================
# MAIN
# ============================================================================
def main():
    clear_scene()

    # Materialien
    mat_hull     = make_material("Cockpit_Hull", COL_HULL, metallic=0.2, roughness=0.7)
    mat_dark     = make_material("Cockpit_Dark", COL_HULL_DARK, metallic=0.1, roughness=0.8)
    mat_trim     = make_material("Cockpit_Trim", COL_TRIM, metallic=0.6, roughness=0.4)
    mat_screen   = make_material("Screen_Frame", COL_SCREEN, metallic=0.0, roughness=0.9)
    mat_screen_em= make_material("Screen_Panel", COL_SCREEN, emission=COL_SCREEN_EM)

    # Geometrie
    hull_objs    = build_hull(mat_hull, mat_dark, mat_trim)
    screen_objs  = build_screens(mat_screen, mat_screen_em)
    console_objs = build_center_console(mat_dark, mat_trim)

    # Alles in eine Collection packen
    coll = bpy.data.collections.new("Cockpit")
    bpy.context.scene.collection.children.link(coll)
    for obj in hull_objs + screen_objs + console_objs:
        # Aus Standard-Collection entfernen
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        coll.objects.link(obj)

    # Übersicht
    total_polys = sum(len(o.data.polygons) for o in hull_objs + screen_objs + console_objs)
    print(f"[Cockpit] Erzeugt: {len(hull_objs + screen_objs + console_objs)} Objekte")
    print(f"[Cockpit] Polygone gesamt: {total_polys}")
    print("[Cockpit] Fertig. Exportiere als XMesh/BFXM oder rendere zur Vorschau.")

if __name__ == "__main__":
    main()