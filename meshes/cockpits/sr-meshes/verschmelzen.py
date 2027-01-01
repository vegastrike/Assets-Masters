import bpy
import os

# ---------- 1. Alle Mesh-Objekte sammeln ----------
mesh_objs = [obj for obj in bpy.data.objects if obj.type == 'MESH']

if not mesh_objs:
    raise RuntimeError("Keine Mesh-Objekte in der Szene gefunden")

# ---------- 2. Transformationen anwenden (wichtig) ----------
bpy.ops.object.select_all(action='DESELECT')
for obj in mesh_objs:
    obj.select_set(True)
bpy.context.view_layer.objects.active = mesh_objs[0]
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# ---------- 3. Zusammenführen ----------
target = mesh_objs[0]
sources = mesh_objs[1:]

# Alle abwählen, dann Ziel- und Quellobjekte auswählen
for obj in bpy.data.objects:
    obj.select_set(False)
target.select_set(True)
for src in sources:
    src.select_set(True)
bpy.context.view_layer.objects.active = target

# Zusammenführen mit temp_override (kompatibler als herkömmliche Methode)
with bpy.context.temp_override(
    active_object=target,
    selected_objects=[target, *sources],
    selected_editable_objects=[target, *sources],
):
    bpy.ops.object.join()

joined = target
joined.name = "MergedMesh"

# ---------- 4. Textur galvan.png anwenden ----------
# Pfad anpassen: Wenn die Datei nicht im selben Verzeichnis wie das Skript liegt, absoluten Pfad verwenden
texture_path = os.path.join(os.path.dirname(bpy.data.filepath), "galvan.png")
# Falls die Datei nicht gefunden wird, versuchen Sie es mit dem absoluten Pfad:
# texture_path = "/absoluter/pfad/zu/galvan.png"

if not os.path.exists(texture_path):
    raise FileNotFoundError(f"Textur nicht gefunden: {texture_path}")

# Neues Material erstellen
mat = bpy.data.materials.new(name="GalvanMaterial")
mat.use_nodes = True
nodes = mat.node_tree.nodes
links = mat.node_tree.links

# Bild laden
img = bpy.data.images.load(texture_path, check_existing=True)
img.colorspace_settings.name = 'sRGB'

# Image-Textur-Knoten erstellen
tex_node = nodes.new("ShaderNodeTexImage")
tex_node.image = img
tex_node.location = (-300, 300)

# Mit Base Color des Principled BSDF verbinden
bsdf = nodes.get("Principled BSDF")
if bsdf is None:
    raise RuntimeError("Principled BSDF-Knoten nicht gefunden")

links.new(tex_node.outputs["Color"], bsdf.inputs["Base Color"])

# Material dem zusammengeführten Mesh zuweisen
joined.data.materials.clear()
joined.data.materials.append(mat)

print(f"Zusammengeführt abgeschlossen: {joined.name}, Textur angewendet: galvan.png")