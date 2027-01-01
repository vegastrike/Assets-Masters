Vega Strike Background Rendering Pipeline (POV-Ray → DDS Cubemap) – Technical Documentation & User Manual
1. Overview
The provided files document the Vega Strike background rendering pipeline: a toolchain that renders space backgrounds from POV-Ray sources (the Space3D project by Pyramid) and assembles them into compressed DDS cubemaps (.cube) that the engine loads.
1.1 Files
File
Type
Purpose
README.rst
Documentation
Overview, requirements, usage, pipeline description
render-backgrounds.sh
Bash script
Orchestrates rendering, frame-to-face mapping, compression, and assembly
dds_cubemap.py
Python script
Concatenates six single-face DDS files into a DDS cubemap
starfield_example.pov
POV-Ray scene
Example scene (Space3D v0.16) for starfield rendering
1.2 Data Flow
text
Copy
Download
textures/backgrounds/sources/<name>_source.zip
        │
        ▼  render-backgrounds.sh
  ┌─────────────────────────────────────────────┐
  │ 1. Unzip source + fixups/<name>/            │
  │ 2. POV-Ray renders 6 skybox frames (CAMERA=6)│
  │ 3. Map frames → DDS faces (+ rotations)     │
  │ 4. ImageMagick compresses each face to DXT1 │
  │ 5. dds_cubemap.py assembles 6 faces          │
  └─────────────────────────────────────────────┘
        │
        ▼
build/backgrounds/<name>_light.cube
        │
        ▼
Assets-Production/textures/backgrounds/<name>_light.cube  (engine)

2. User Manual
2.1 What Is This For?
    • Players/Modders: Re-render or customize space backgrounds at higher resolutions (e.g. 4096×4096 instead of the shipped 1024×1024).
    • Developers: Regenerate background cubemaps from source to fix issues or update art.
2.2 Requirements
Program
Purpose
Installation
POV-Ray 3.7
Renders the six skybox frames
Arch/Ubuntu/Debian: povray; macOS: brew install povray
ImageMagick (magick)
DXT1 compressor + mip chain
Standard package
Python 3
Runs dds_cubemap.py
Standard
Not required: nvidia-texture-tools (nvcompress, nvassemble, nvddsinfo) – no longer packaged on most distributions.
2.3 Quick Start
bash
Copy
Download
# Render all sourced backgrounds (RES=1024 default)
scripts/povray/render-backgrounds.sh

# Render one specific background
scripts/povray/render-backgrounds.sh red_galaxy1

# Render at higher resolution
RES=4096 scripts/povray/render-backgrounds.sh starfield
Output: build/backgrounds/<name>_light.cube (the build/ directory is gitignored).
2.4 Using a Rendered Cubemap in the Game
    1. Back up the shipped Assets-Production/textures/backgrounds/<name>_light.cube.
    2. Copy the rendered cubemap over it.
    3. If you rendered larger than 1024, raise graphics.max_cubemap_size in engine.json above 1024.
2.5 Available Backgrounds
Eight backgrounds have POV-Ray sources:
Name
Scene
Ships includes
Notes
starfield
34
starfield.inc
–
starfield2
36
starfield.inc
–
starfield3
37
starfield.inc
ini starts at frame 2
starfield4
39
starfield.inc
ini starts at frame 2
starfield5
41
both
heavy (~12 h at 4096)
plasma_galaxy
32
both
–
milkyway
33
starfield.inc
needs hipp8.tiff
red_galaxy1
31
neither (see fixups)
pre-0.17 API, needs port
The other backgrounds in textures/backgrounds/ are pre-rendered faces whose render source is not in this repository.
2.6 Special Cases
milkyway: Its scene uses image_map { tiff "hipp8.tiff" }, and the zip does not carry that image (third-party star catalogue, not redistributed). Put a copy in a directory and point POV_EXTRA at it:
bash
Copy
Download
POV_EXTRA=~/povray-extras scripts/povray/render-backgrounds.sh milkyway
red_galaxy1: Its zip ships no starfield.inc, and its scene is written against the pre-0.17 Space3D API. The script applies fixups/red_galaxy1/starfield_example.pov over the zip's copy. The port:
    • mCloudNebula(NEBULA_COLORS, rShape, rColor) → mNebulaSelect(1, n, 1, NEBULA_COLORS, 0, rShape, rColor) (cloud nebula variants 1 and 2)
    • O_StarCluster05 and P_StarField05 → O_StarCluster05(1, rPosition) and P_StarField05() (no-argument macro forms; O_StarCluster05 gained a distribution method and a seed at v0.18)
The result is a red nebula in the right family but not pixel-identical to the shipped art (the v0.16 nebula objects are gone). Faithful reproduction would need the original v0.16 starfield.inc / spiral_galaxy.inc, which nobody has found locally.
2.7 Adding a New Background
    1. Add textures/backgrounds/sources/<name>_source.zip.
    2. If the scene needs patching, add fixups/<name>/ with the patched files.
    3. The script picks it up by name; nothing to register.
    4. Sources still authored against the old API should be ported the way red_galaxy1 was.

3. Technical Developer Documentation
3.1 render-backgrounds.sh
Header configuration:
bash
Copy
Download
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"

SOURCES="${SOURCES:-$ROOT/textures/backgrounds/sources}"
FIXUPS="${FIXUPS:-$HERE/fixups}"
WORK="${WORK:-$ROOT/build/povray}"
OUT="${OUT:-$ROOT/build/backgrounds}"

RES="${RES:-1024}"
DONOR="${DONOR:-starfield5}"
POV_EXTRA="${POV_EXTRA:-}"
Face mapping arrays:
bash
Copy
Download
FACE_NAME=(posx negx posy negy posz negz)
FACE_FRAME=(4 2 5 6 3 1)
FACE_ROT=(0 0 90 180 0 0)
Frame-to-face mapping (verified against shipped starfield_light.cube):
DDS face
POV frame
Rotation
+X
4
0°
-X
2
0°
+Y
5
90°
-Y
6
180°
+Z
3
0°
-Z
1
0°
Verification: The assembled file is byte-size identical to the shipped starfield_light.cube, and each face matches within RMSE ~0.02.
Environment variables:
Variable
Default
Purpose
SOURCES
$ROOT/textures/backgrounds/sources
Source zip directory
FIXUPS
$HERE/fixups
Patch directory
WORK
$ROOT/build/povray
Working directory
OUT
$ROOT/build/backgrounds
Output directory
RES
1024
Render resolution
DONOR
starfield5
Sibling source for missing includes
POV_EXTRA
(empty)
Extra directory for assets like hipp8.tiff
POV_STOCK_INC
auto-detected
POV-Ray stock include directory (rand.inc, consts.inc)
Auto-gap handling:
    • A zip missing starfield.inc or spiral_galaxy.inc borrows it from a sibling source (DONOR).
    • An ini that starts at frame 2 is overridden with +SF1 +EF6, so all six faces are rendered.
    • rand.inc / consts.inc come from a stock POV-Ray installation.
3.2 dds_cubemap.py
Purpose: Assemble a DXT1/3/5 DDS cubemap from six single-face DDS files.
Why a custom script: No tool on the system writes a compressed DDS cubemap:
    • cmft writes a cubemap but only uncompressed (rejected by the engine).
    • ImageMagick writes DXT1/DXT5 but only as a flat 2D image.
So: compress each face with ImageMagick first, then concatenate here.
Usage:
bash
Copy
Download
dds_cubemap.py out.cube posx.dds negx.dds posy.dds negy.dds posz.dds negz.dds
Constants:
python
Copy
Download
DDS_HEADER_SIZE = 128
DDS_CAPS_COMPLEX = 0x8
DDS_CAPS_TEXTURE = 0x1000
DDS_CAPS_MIPMAP = 0x400000
DDS_CUBEMAP_ALLFACES = 0xFE00  # DDS_CUBEMAP | the six per-face flags
Functions:
Function
Purpose
read_face(path)
Reads a DDS file, validates magic (DDS), header size (≥128), FourCC (DXT1/DXT3/DXT5)
build_header(face)
Copies the face header and sets caps (complex + texture + mipmap) and caps2 (DDS_CUBEMAP_ALLFACES) at offsets 108 and 112
main(argv)
Validates 8 args, reads 6 faces, checks equal size, writes header + concatenated face data
Error handling:
    • Not a DDS file → SystemExit
    • Truncated header → SystemExit
    • FourCC not DXT1/3/5 → SystemExit
    • Faces differ in size → SystemExit
DDS header layout (relevant offsets):
Offset
Field
Value set
84–88
dwFourCC
DXT1/DXT3/DXT5 (validated, not modified)
108
dwCaps
DDS_CAPS_COMPLEX | DDS_CAPS_TEXTURE | DDS_CAPS_MIPMAP
112
dwCaps2
DDS_CUBEMAP_ALLFACES (0xFE00)
3.3 Target Format
The engine loads textures/backgrounds/<name>_light.cube:
    • DXT1 (DDS), six faces, full mip chain.
    • engine/src/gfx/vsimage.cpp ReadDDS() accepts only DXT1/DXT3/DXT5 – an uncompressed DDS is rejected.
    • Face order in the file is the standard DDS cubemap order: +X, -X, +Y, -Y, +Z, -Z.
    • graphics.max_cubemap_size (default 1024) clamps the size at load time.
3.4 starfield_example.pov (Space3D v0.16)
Header:
povray
Copy
Download
#version 3.6;
global_settings { assumed_gamma 2.2 }
#declare render_quality = 1; // 0=fast/less stars; 1=full/more stars
#declare STARFIELD_SCENE_NR = 31; // range 1-31
#declare STARFIELD_NR = frame_number;
#declare CAMERA = 6; //1=normal, 2=90degree, 6=texture/unwrap
Object numbering (USE_OBJECT_NUMBER):
Range
Meaning
1–x
Star fields
11–16
Star cluster objects
21–24
Star nebula pigment for skysphere
31–34
Cloud nebula pigment for skysphere
41–42
Dense cloud nebula objects
Macros:
povray
Copy
Download
#macro IRand(Min,Max,Stream) (int(rand(Stream)*(Max-Min+1)) + Min) #end
#macro vRand(s) (<rand(s),rand(s),rand(s)>*2-1) #end
#macro RandomStarColor(iColor,rColor) ... #end
Key globals read by starfield.inc:
Global
Meaning
starcluster_excentricity
Star spread eccentricity
starcluster_rotation
Angular extension (0–180)
starfield_star_intensity
Maximum intensity
starfield_star_color
Star color
starfield_star_aura
Star aura color
starfield_starsize_min / _max
Star size range
starfield_distribu_angle
Radius of a globular cluster
starfield_star_amount
Number of stars
STARFIELD_STAR_TYPE
1=tiny, 2=small, 3=medium, 4=big, 5=large
starfield_seed_no
Random seed
Scene 31 (red_galaxy1) in the example:
povray
Copy
Download
#if (STARFIELD_SCENE_NR = 31)
   #declare STARFIELD_NR = 13;
   #declare rPosition = seed (6741 + STARFIELD_NR);
   #declare rColor = seed (1825 + STARFIELD_NR);
   #declare NEBULA_COLORS = array[2];
   #declare NEBULA_COLORS[0] = color rgb <0.9235, 0.0754, 0.0375>;
   #declare NEBULA_COLORS[1] = color rgb <0.7243, 0.8491, 0.0180>;

   #declare USE_OBJECT_NUMBER = 41; #include "starfield.inc"
   object { mNebulaSelect(1,1,1,NEBULA_COLORS,0,rShape,rColor) ... }

   #declare USE_OBJECT_NUMBER = 42; #include "starfield.inc"
   object { mNebulaSelect(1,2,1,NEBULA_COLORS,0,rShape,rColor) ... }

   #declare USE_OBJECT_NUMBER = 15; #include "starfield.inc"
   object { O_StarCluster05(1,rPosition) ... }

   #declare USE_OBJECT_NUMBER = 5; #include "starfield.inc"
   sky_sphere { pigment { P_StarField05() } rotate V_Rotation }
#end
Scenes 1–30: Various starfield/nebula/cluster combinations (random starfield, globular cluster, spiral galaxy, dense/cloud/ring nebula, etc.).
3.5 API Migration (pre-0.17 → current)
Space3D v0.17 (2008-04-10) was "a complete rework of pigments and objects to macros":
Old API (pre-0.17)
New API (0.17+)
mCloudNebula(colors, shape, rng)
mNebulaSelect(1, n, 1, colors, 0, shape, rng)
O_StarCluster05
O_StarCluster05(1, rPosition)
P_StarField05
P_StarField05()
O_StarCluster05 gained a distribution method and a seed at v0.18.
3.6 Build/Repo Notes
    • Rendering writes only to build/ (gitignored); nothing is added to the repository.
    • Credits: POV-Ray scenes by Pyramid's Space3D; spiral galaxy macro by Tekno Frannansa; nebula object by Jaime Vives Piqueres.
    • License: GPL v2 or later (vsUTCS).

4. Summary
Aspect
Key Statement
Purpose
Render Vega Strike space backgrounds from POV-Ray sources into DDS cubemaps
Pipeline
Unzip → POV-Ray (6 frames) → ImageMagick DXT1 → dds_cubemap.py → .cube
Face mapping
+X=4, -X=2, +Y=5 (90°), -Y=6 (180°), +Z=3, -Z=1
Format
DXT1 DDS cubemap, full mip chain, face order +X,-X,+Y,-Y,+Z,-Z
Engine constraint
ReadDDS() accepts only DXT1/DXT3/DXT5; max_cubemap_size clamps load
Sources
8 zips from Pyramid's Space3D (2008), GPL
Special cases
milkyway needs hipp8.tiff (POV_EXTRA); red_galaxy1 needs API fixup
Tools
POV-Ray 3.7, ImageMagick (magick), Python 3; nvidia-texture-tools not required
