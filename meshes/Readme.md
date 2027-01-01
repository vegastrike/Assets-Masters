Vega Strike .xmesh Files – Technical Documentation & User Manual
1. What Are These Files?
The folder contains Vega Strike .xmesh files – Vega Strike's XML-based 3D mesh format. It is a plain-text format that can be opened and edited with any text editor. It is the predecessor of the binary .bfxm format and is still supported by the engine.

The files in your folder (console_screen.xmesh, console_body.xmesh, b_add.xmesh, etc.) are the source meshes for the navigation/console interface (nav computer). They were moved in 2011 by pyramid3d from the data folder into the masters folder – which is why you find them under Assets-Masters/meshes/nav/default/.

The .bfxm files (Binary Formatted XMesh) are the compiled, faster-loading versions of these .xmesh files. The BFXMMake folder contains the mapping of which .xmesh belongs to which .bfxm.

2. Technical Documentation for Developers
2.1 File Format .xmesh
.xmesh is an XML format with a <Mesh> root and child elements for vertices, normals, polygons, and materials.

Typical structure:

xml
<Mesh scale="1.000000" reverse="0" forcetexture="0" sharevert="0" 
      polygonoffset="0.000000" blend="ONE ZERO" 
      texture="mycoolship.png" 
      texture1="mycoolshipPPL.png" 
      texture2="mycoolshipDMG.png" 
      texture3="mycoolshipGLO.png">
  <Points>
    <Point x="..." y="..." z="..."/>
    ...
  </Points>
  <Normals>
    <Normal i="..." j="..." k="..."/>
    ...
  </Normals>
  <Polygons>
    <Tri .../>
    <Quad .../>
  </Polygons>
  <Material>
    ...
  </Material>
</Mesh>
Important attributes of the <Mesh> tag:

Attribute	Meaning
texture	Main texture (albedo/diffuse)
texture1	Specular map (gloss)
texture2	Damage map
texture3	Glow map (emission)
scale	Scaling factor
reverse	UV inversion
blend	Blend mode
polygonoffset	Polygon offset (against z-fighting)
2.2 Supported Geometry Elements
From mesh_xml.h, the following XML elements are supported:

Points: <Point x="..." y="..." z="..."/>

Normals: <Normal i="..." j="..." k="..."/>

Polygons: <Tri>, <Quad>, <Line>, <Linestrip>, <Tristrip>, <Trifan>, <Quadstrip>

LOD: <LOD size="..." meshfile="..."/> (level of detail)

Material: <Material> with <Ambient>, <Diffuse>, <Specular>, <Emissive>

2.3 Converting .xmesh ↔ .bfxm
The mesher tool (in the Vega Strike source under objconv/mesher) converts between the formats:

bash
# XMesh → BFXM (compile)
mesher console_screen.xmesh console_screen.bfxm xbc

# BFXM → XMesh (decompile, for editing)
mesher console_screen.bfxm console_screen.xmesh bxc
BFXMMake files document the mapping:

text
"console.bfxm":"console.xmesh"
"console_screen.bfxm":"console_screen.xmesh"
(Format: "target.bfxm":"source1.xmesh","source2.xmesh")

2.4 Engine Loading Logic
In mesh.cpp, when loading a mesh file, the engine checks whether it is XML (.xmesh) or binary (.bfxm). For XML, LoadXML() is called; for binary, LoadBinary().

2.5 Cockpit/Nav Meshes
The files in nav/default/ are cockpit navigation computer meshes. They are used for the 3D interface of the nav computer. The split into console_screen, console_body, console_console, console_tube, etc. corresponds to different console components. The b_* files (b_add, b_clear, b_dest, b_down, b_generic, b_navmis, b_sub, b_up) are button meshes for the navigation interface.

3. User Manual
3.1 What Can I Do with These Files?
View: .xmesh is text – you can open the file with any text editor (e.g. LibreOffice Writer, gedit, VS Code) and read the structure.

Edit: Small changes (texture paths, scaling, material properties) can be made directly in the text editor.

Convert: With the mesher tool you can convert .xmesh to .bfxm (faster loading) or vice versa.

Edit in 3D programs: There are Blender import/export scripts for .xmesh (e.g. blender_xmesh_import.py).

3.2 Important Notes
.xmesh is legacy but supported: The format is barely developed further in favor of .bfxm, but remains compatible.

Do not use directly in the game: The engine prefers .bfxm. If you change .xmesh, you must reconvert it to .bfxm with mesher for the changes to be visible in the game.

Cockpit meshes are pre-sorted: Cockpit meshes must be provided in a specific order (pre-sorted by distance), which can cause problems with manual editing.

3.3 Quick Reference
Question	Answer
What is .xmesh?	XML text format for 3D models in Vega Strike
What are the files in nav/default/ for?	3D meshes for the navigation computer/console
How do I edit them?	Text editor (small changes) or Blender with import script
How are they loaded into the game?	Via .bfxm – convert with mesher first
Are they still relevant?	Yes, but .bfxm is the preferred format
In Short
You have found the source meshes of the Vega Strike navigation computer – in the XML format .xmesh, which can be edited in a text editor. For changes to take effect in the game, you must convert them to .bfxm with the mesher tool. The .bfxm files are the compiled, faster-loading versions that the engine actually uses.