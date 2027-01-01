Vega Strike Cockpit Creation – Technical Documentation (processed & integrated)
Vega Strike Cockpit Creation – Technical Documentation (processed & integrated)
1. Overview & Architecture
A cockpit in Vega Strike is a hybrid of 3D and 2D. It consists of three components:
Component
File Type
Function
3D Console
.bfxm
Physical dashboard (generic, static)
2D HUD Overlays
.png / .spr
Hull, shield arcs, holographic displays
Cockpit Manifest
.cpt (XML)
Loads models/sprites and defines their placement
Data flow:
text
Copy
Download
units.csv  →  my_cockpit.cpt  →  ┌─ console.bfxm (3D)
                                 ├─ hull.spr → hull.png + alpha
                                 ├─ shield_front.spr → shield_front.png + alpha
                                 ├─ shield_back.spr
                                 ├─ shield_right.spr
                                 └─ shield_left.spr

2. File Formats in Detail
2.1 .cpt – XML Manifest
The .cpt file is the core: it defines the 3D console and integrates the 2D sprites.
xml
Copy
Download
Run
<nav>
  <!-- 1. 3D Console (Base Dashboard) -->
  <console>
    <Meshfile file="console.bfxm"
              x_small=".12" x_large=".7"
              y_small=".15" y_large=".85"
              x_mesh_coord="-12.0" y_mesh_coord="0.0" z_mesh_coord="100.0"
              scale="1.4"/>
  </console>
  <!-- 2. 2D HUD Elements (Hull and Shields) -->
  <hull>
    <Meshfile file="hull.spr" />
  </hull>
  <shield_front>
    <Meshfile file="shield_front.spr" />
  </shield_front>
  <shield_back>
    <Meshfile file="shield_back.spr" />
  </shield_back>
  <shield_right>
    <Meshfile file="shield_right.spr" />
  </shield_right>
  <shield_left>
    <Meshfile file="shield_left.spr" />
  </shield_left>
</nav>
<console> attributes:
Attribute
Meaning
file
Path to the .bfxm file
x_small, x_large
Horizontal screen bounds (normalized 0–1)
y_small, y_large
Vertical screen bounds (normalized 0–1)
x_mesh_coord, y_mesh_coord, z_mesh_coord
3D position of the mesh
scale
Scaling factor of the 3D model
2.2 .spr – Sprite Descriptor
Exactly three lines:
text
Copy
Download
imagefile.png alphamask.png
scaleX scaleY
positionX positionY
Line
Content
Note
1
Image + alpha mask
Usually identical if PNG has alpha channel
2
Scaling relative to screen size
scaleX, scaleY
3
Position relative to screen center
positionX, positionY

3. Positioning Mathematics (Critical Part)
The engine assumes 4:3 (1.333). With modern aspect ratios, Y values must be adjusted.
3.1 Basic Formulas
text
Copy
Download
Base scaling (Hull):        scaleX = 0.400
Y scaling (Aspect Ratio):   scaleY = 0.400 × 1.333 = 0.533
Image aspect ratio:         scaleY = scaleY / imageRatio   (if ≠ 1:1)
Screen center:              (0, 0)
Ship center (disabled):     positionX = -0.765, positionY = -0.700
3.2 Shield Calculation (256×256 Master Image)
Front shield (180×71 px):
text
Copy
Download
scaleX    = 0.400 × (180/256) = 0.281
scaleY    = 0.533 × (71/256)  = 0.148
positionX = -0.765
positionY = -0.700 − ((128−35.5) × 0.533/256) = -0.892
Back shield (180×71 px):
text
Copy
Download
scaleX    = 0.281
scaleY    = 0.148
positionX = -0.765
positionY = -0.700 + ((128−35.5) × 0.533/256) = -0.508
Right shield (71×180 px):
text
Copy
Download
scaleX    = 0.400 × (71/256)  = 0.111
scaleY    = 0.533 × (180/256) = 0.375
positionX = -0.765 − ((128−35.5) × 0.400/256) = -0.910
positionY = -0.700
Left shield (71×180 px):
text
Copy
Download
scaleX    = 0.111
scaleY    = 0.375
positionX = -0.765 + ((128−35.5) × 0.400/256) = -0.620
positionY = -0.700
3.3 Complete Value Table
Shield
Pixels
scaleX
scaleY
positionX
positionY
Front
180×71
0.281
0.148
-0.765
-0.892
Back
180×71
0.281
0.148
-0.765
-0.508
Right
71×180
0.111
0.375
-0.910
-0.700
Left
71×180
0.111
0.375
-0.620
-0.700
3.4 Screen Ratio Adjustment
Ratio
Factor
scaleY Front
scaleY Right
4:3
1.333
0.148
0.375
5:4
1.25
0.139
0.352
16:10
1.6
0.178
0.450
16:9
1.778
0.197
0.500

4. Creation Workflow
    1. Create graphics (2D):
        ◦ hull.png (e.g. 800×800) and shield parts (e.g. 180×71) with transparent background (RGBA).
        ◦ Shields must connect exactly to the hull edges.
    2. Write descriptors (.spr):
        ◦ Calculate values with the formulas above, write into .spr files.
    3. Create manifest (.cpt):
        ◦ Create XML file, integrate 3D console and .spr files.
    4. Integrate into the game:
        ◦ Place files in units/cockpits/.
        ◦ Enter cockpit name in units.csv: cockpit = my_cockpit.cpt.

5. Best Practices
    • Alpha channel is mandatory: All HUD elements (hull, shields) must have a transparent background, otherwise they obscure the 3D console.
    • 3D console is optional: Without a .bfxm model, <console> can be omitted – the cockpit then consists only of 2D sprites (common in many mods).
    • Test with different resolutions: Formulas are based on 4:3; check in 4:3 and 16:9 windows that shields remain correctly aligned.

6. Integration into the Space3D Shield Pipeline
The previous analysis (sprite format, SpriteParams macro, CAMERA = 9) connects directly to this cockpit workflow.
6.1 Supplemented .spr Files (from Space3D renders)
The PNGs rendered with CAMERA = 9 (180×71 or 71×180) are used as HUD sprites:
text
Copy
Download
; shield_front.spr
shield_front.png shield_front_alpha.png
0.281 0.148
-0.765 -0.892
text
Copy
Download
; shield_back.spr
shield_back.png shield_back_alpha.png
0.281 0.148
-0.765 -0.508
text
Copy
Download
; shield_right.spr
shield_right.png shield_right_alpha.png
0.111 0.375
-0.910 -0.700
text
Copy
Download
; shield_left.spr
shield_left.png shield_left_alpha.png
0.111 0.375
-0.620 -0.700
6.2 Supplemented .cpt Manifest
xml
Copy
Download
Run
<nav>
  <console>
    <Meshfile file="console.bfxm"
              x_small=".12" x_large=".7"
              y_small=".15" y_large=".85"
              x_mesh_coord="-12.0" y_mesh_coord="0.0" z_mesh_coord="100.0"
              scale="1.4"/>
  </console>
  <hull>
    <Meshfile file="hull.spr" />
  </hull>
  <shield_front><Meshfile file="shield_front.spr" /></shield_front>
  <shield_back> <Meshfile file="shield_back.spr"  /></shield_back>
  <shield_right><Meshfile file="shield_right.spr" /></shield_right>
  <shield_left> <Meshfile file="shield_left.spr"  /></shield_left>
</nav>
6.3 Render Command Lines for HUD Sprites
bash
Copy
Download
# Front/Back (180×71)
povray +Ishield_preview.pov +W180 +H71 +A0.3 +UA +FN +Oshield_front.png

# Right/Left (71×180)
povray +Ishield_preview.pov +W71 +H180 +A0.3 +UA +FN +Oshield_right.png
6.4 Space3D Scene → HUD Face Mapping
Space3D Scene
SPRITE_FACE
Output
.spr
28
"front"
180×71
shield_front.spr
28
"back"
180×71
shield_back.spr
29
"right"
71×180
shield_right.spr
29
"left"
71×180
shield_left.spr

7. Compact Reference – All Formulas
text
Copy
Download
# Scaling
scaleX = HUD_SCALE_X × faceWidth  / FULL_SIZE
scaleY = HUD_SCALE_Y × faceHeight / FULL_SIZE

# Offsets
offsetX = (FULL_SIZE/2 − faceWidth/2)  × HUD_SCALE_X / FULL_SIZE
offsetY = (FULL_SIZE/2 − faceHeight/2) × HUD_SCALE_Y / FULL_SIZE

# Positions
Front: positionY = HUD_CENTER_Y − offsetY
Back:  positionY = HUD_CENTER_Y + offsetY
Right: positionX = HUD_CENTER_X − offsetX
Left:  positionX = HUD_CENTER_X + offsetX

# Constants (disabled-cockpit)
HUD_SCALE_X   = 0.400
HUD_SCALE_Y   = 0.533   (0.400 × 4/3)
HUD_CENTER_X  = -0.765
HUD_CENTER_Y  = -0.700
FULL_SIZE     = 256
faceWidth     = 180 (Front/Back) | 71 (Right/Left)
faceHeight    = 71  (Front/Back) | 180 (Right/Left)

8. Summary of File Changes
File
Content
Technical Documentation Creating Vega Strike.txt
Processed reference (this document)
shield.inc
SpriteParams macro, camera 9, HUD settings
shield_preview.pov
Scenes 28 (Front/Back), 29 (Right/Left)
shield_preview.ini
Render lines 180×71 and 71×180
shield_front.spr / _back / _right / _left
Sprite descriptors
my_cockpit.cpt
XML manifest with console + hull + 4 shields
Thus both documents – the original sprite format description and the cockpit technical documentation – are merged into a consistent, technically complete reference and directly linked to the Space3D shield pipeline.

Space3D Shield Generator – User and Developer Manual
1. Overview
The Space3D Shield System is a POV-Ray script collection for rendering spaceship shields and armor for space scenes. It was developed by Pyramid (2005–2008) and is published under the GNU General Public License.
Version: 0.08 (2008-05-28)
Scale: 1 POV unit = 1 km
POV-Ray version: 3.6 (required)
Files
File
Purpose
shield.inc
Core include file: defines media, objects, cameras, lights
shield_preview.pov
Scene collection with 27 predefined scenes (SCENE_NUMBER 1–27)
shield_preview.ini
Render and animation settings
shield_version_history.txt
Version history and to-do list

2. User Guide
2.1 Quick Start
Render a single image (command line):
text
Copy
Download
povray +Ishield_preview.pov +A0.3 +W512 +H512 +P
Render via INI file:
text
Copy
Download
povray shield_preview.ini +Ishield_preview.pov
Transparent background (alpha channel):
text
Copy
Download
povray +Ishield_preview.pov +UA +FN +W512 +H512 +A0.3
2.2 Selecting a Scene
In shield_preview.pov, the scene is controlled by:
povray
Copy
Download
#declare SCENE_NUMBER = 27; // range 1–27
Each scene configures SHIELD_TYPE, SHIELD_FLATNESS, SHIELD_THICKNESS, SHIELD_COLOR, and CAMERA before #include "shield.inc".
2.3 Scene Overview (Excerpt)
SCENE_NUMBER
Description
SHIELD_TYPE
FLATNESS
Color
27
Medium cockpit shield
2
1.5
Light red
26
Heavy cockpit shield
2
1.5
Red
25
Bomber cockpit shield
2
1.5
Yellow
24
Rlaan cockpit shield
2
0.95
Violet
23
Light cockpit shield
2
1.5
Green
22
Disabled cockpit shield
2
1.5
Gray
21
Quad target shield
2
1.5
Violet
20
Rlaan cockpit armor (back)
3
0.9
Dark blue
19
Medium cockpit armor (front)
3
2
Dark red
18
Light cockpit armor (back)
3
10
Light red
17
Heavy cockpit armor (back)
3
1.2
Grass green
16
Bomber cockpit armor (back)
3
1
Green
15
Disabled cockpit armor (back)
3
3
Bright orange
14
Rlaan cockpit armor (front)
3
0.9
Dark blue
13
Rlaan cockpit shield (flat)
2
0.85
Violet
12
Bomber cockpit armor (front)
3
1
Green
11
Bomber cockpit shield (flat)
1
1
Blue
10
Heavy cockpit armor (front)
3
1.2
Grass green
9
Heavy cockpit shield (flat)
2
1.3
Yellow
8
Medium cockpit armor (front)
3
2
Dark red
7
Medium cockpit shield (flat)
2
2
Orange
6
Light cockpit armor (front)
3
10
Light red
5
Light cockpit shield (flat)
2
10
Viper green
4
Random color (test)
2
frame_number
Light blue
3
Disabled cockpit armor (front)
3
3
Bright orange
2
Disabled cockpit shield (flat)
2
3
Light blue
1
Completely round shield
1
–
Blue
2.4 Configuration Variables (User Settings)
All variables are declared in shield.inc with #ifndef fallback, so they can be overridden before the include:
Variable
Default
Meaning
SHIELD_RADIUS
1
Radius of the shield (POV units)
SHIELD_INTENSITY
1.1
Intensity/brightness (determines scaling)
SHIELD_COLOR
rgb <0.6, 0.8, 1.0>
Color of the shield
SHIELD_TRANSLATION
<0, 0, 0>
Object translation
SHIELD_TYPE
1
1=round, 2=flat with fade, 3=armor, 4=flat (mShield_03)
SHIELD_FLATNESS
1
Flattening factor (1=sphere, >1=flatter)
SHIELD_THICKNESS
0.4
Relative thickness (only relevant for type 3/4)
SHIELD_FACE_OCTET
false
Enable eight-face mode (octants)
RENDER_QUALITY
1
0=fast (10 intervals/samples), 1=full (50/50)
CAMERA
–
Camera number 1–8 (must be defined)
CAMERA_DISTANCE
–
Optional: manual camera distance
SeedA
seed(14735+frame_number)
Random seed
show_debug
false
Debug output
create_logfile
false
Write log file gallery/shield.log
2.5 Camera Modes
CAMERA
Description
1
Full distant view (angle 50°)
2
Quarter view (looking at 0.6R, 0.6R)
3
Close-up (0.8R, 0.5R, angle 10°)
4
Top view (0.1R, 0.8R, angle 10°)
5
Right close-up (angle 5°)
6
Single image half (for texture rendering, image_part 0/1)
7
Two shields (dual view)
8
Four shields (quad view)
2.6 Render Options (INI)
In shield_preview.ini:
ini
Copy
Download
Output_File_Type=N     ; N=png, C=compressed tga, S=bmp, T=uncompressed tga
Bits_Per_Color=16
+UA                    ; transparent background + alpha channel
Input_File_Name=shield_preview.pov
Output_File_Name=gallery/targetshieldf_medium.png
Final_Frame=2
Subset_End_Frame=1
Resolution presets (commented out in the INI):
Format
Resolution
4:3
1280×1024, 1280×960, 1024×768, 800×600, 640×480, 480×360, 320×240, 160×120
1:1
256×256, 512×512 (active), 1024×1024
Command-line parameters:
Parameter
Meaning
+I<file>
Input file
+O<file>
Output file
+W<n> / +H<n>
Width / height
+A<value>
Antialiasing (0.0–1.0)
+P
Pause after render
+UA
Alpha channel
+FN
PNG format
+Q<1-11>
Quality
+SR / +ER
Start/end row
+SC / +EC
Start/end column
2.7 Color Reference (commented examples in scene 4)
    • Light blue: rgb <0.6, 0.8, 1.0>
    • Blue: rgb <0.2, 0.2, 1.0>
    • Red: rgb <1.0, 0.2, 0.3>
    • Green: rgb <0.2, 1.0, 0.2>
    • Viper green: rgb <0.529, 0.831, 0.184>
    • Grass green: rgb <0.373, 0.872, 0.018>
    • Violet: rgb <0.400, 0.190, 0.859>
    • Rosy violet: rgb <0.327, 0.016, 0.935>
    • Dark rose: rgb <0.749, 0.036, 0.352>
    • Light red: rgb <0.593, 0.077, 0.186>
    • Orange: rgb <0.437, 0.118, 0.020>
    • Bright orange: rgb <0.692, 0.105, 0.027>
    • Yellow: rgb <0.820, 0.599, 0.031>
    • Light yellow: rgb <0.884, 0.845, 0.033>
    • Dark blue: rgb <0.004, 0.023, 0.360>
    • Aquamarine: rgb <0.079, 0.345, 0.605>

3. Developer Guide
3.1 Architecture
text
Copy
Download
shield_preview.pov
   ├── defines scene (SCENE_NUMBER, variables)
   └── #include "shield.inc"
          ├── Global Settings (gamma, max_trace_level)
          ├── Include: rand.inc, math.inc
          ├── Macro: IRand(Min,Max,Stream)
          ├── User Settings (fallback declarations)
          ├── Camera block (#ifdef CAMERA → CAMERA 1–8)
          ├── Light (sun, sun_location)
          ├── Media definitions:
          │     mShield      (type 1, exponent -1.7, strength 20)
          │     mShield_02   (type 2, exponent -1.1, strength 20)
          │     mShield_03   (type 4, exponent -0.5, strength 9)
          │     mArmor       (type 3, exponent -0.1, strength 80)
          ├── Object definitions:
          │     oShieldSPhere (depending on SHIELD_TYPE)
          │     oShieldFilter (cylinder cutout)
          │     oShieldQuadrant1/2 (box cutouts, 135°/45°)
          │     oShieldOctant (box cutout, 90°)
          └── oShieldPart = difference { sphere − filter − quadrants [− octant] }
3.2 Media Density Function (Fade Formula)
All four media use a spherical density with a color_map generated in a loop (SHIELD_STEPS = 20):
povray
Copy
Download
#local POS = log(10*(I+1)/(SHIELD_STEPS+1));
#local VAL = SHIELD_STRENGTH - SHIELD_STRENGTH * pow(1-POS, exp(SHIELD_EXPONENT));
    • POS lies logarithmically between ~0 and ~1 (approaching the edge).
    • VAL rises from 0 (outside) to SHIELD_STRENGTH (inside).
    • The entry occurs at position (SHIELD_INTENSITY-1)*POS with color SHIELD_COLOR*VAL/SHIELD_RADIUS.
    • SHIELD_INTENSITY is modified before object scaling:
SHIELD_INTENSITY = 1 + (SHIELD_INTENSITY-1)/SHIELD_FLATNESS
This preserves optical density when flattening.
Media parameters compared:
Medium
Type
Exponent
Strength
Emission
Special feature
mShield
1
-1.7
20
0.30
filter 0 transmit 1 (outside)
mShield_02
2
-1.1
20
0.30
sin(I/STEPS) modulation, transmit 0
mShield_03
4
-0.5
9
0.30
Cutout at SHIELD_THICKNESS/2
mArmor
3
-0.1
80
0.30
Cutout at 0.4/SHIELD_FLATNESS
3.3 Object Construction
Base body: sphere { <0,0,0>, 1 } with hollow on, interior { media { ... } }, scaled by SHIELD_RADIUS * SHIELD_INTENSITY.
Cutouts (difference operations):
    • oShieldFilter: cylinder along Z, radius fFilterSize = (SHIELD_FLATNESS-SHIELD_THICKNESS)/SHIELD_FLATNESS - 0.11*SHIELD_THICKNESS → central cutout.
    • oShieldQuadrant1: box <0,-1.1,-1.1> to <1.1,1.1,1.1>, rotated by 134.999999° (135° with overlap against rounding artifacts).
    • oShieldQuadrant2: same box, rotated by 45.000001°.
    • oShieldOctant: box <0,0,-1.1> to <1.1,1.1,1.1>, rotated by 90° (only when SHIELD_FACE_OCTET = true).
Final object:
povray
Copy
Download
#declare fTranslateX = cos(radians(270+90*image_part))*(SHIELD_FLATNESS-1);
#declare fTranslateY = sin(radians(270+90*image_part))*(SHIELD_FLATNESS-1);

#declare oShieldPart = difference {
   object { oShieldSPhere scale SHIELD_FLATNESS translate <fTranslateX, fTranslateY, 0> }
   object { oShieldFilter scale <SHIELD_FLATNESS, SHIELD_FLATNESS, SHIELD_FLATNESS> translate <fTranslateX, fTranslateY, 0> }
   object { oShieldQuadrant1 scale SHIELD_FLATNESS rotate <0, 0, -180+90*image_part> }
   object { oShieldQuadrant2 scale SHIELD_FLATNESS rotate <0, 0, -180+90*image_part> }
   #if (SHIELD_FACE_OCTET)
      object { oShieldOctant scale SHIELD_FLATNESS rotate <0, 0, -90+90*image_part> }
   #end
}
Camera output:
    • CAMERA = 6: one oShieldPart (one image half)
    • CAMERA = 7: two instances, rotated by 0° and 180°
    • CAMERA = 8: four instances, rotated by 0°, 90°, 180°, 270°
3.4 Important Technical Details
    • image_part: set to mod(frame_number-1, 2) when CAMERA = 6 (0 or 1), to render the two halves of a texture image.
    • SHIELD_FLATNESS scales the sphere in X/Y (not Z) and shifts it by (SHIELD_FLATNESS-1) in the direction of the respective quadrant.
    • Overlaps (134.999999° instead of 135°, 45.000001° instead of 45°) prevent visible seams from floating-point rounding errors.
    • hollow on is necessary so the medium is rendered inside.
    • no_shadow on all cutout objects prevents shadow artifacts.
    • max_trace_level 10 in global_settings limits ray tracing depth.
    • assumed_gamma 1.0 (commented: 2.2) – adjust as needed.
3.5 Extension: Adding a New Shield Type
    1. Define a new medium mShield_XX in shield.inc (copy fade formula, adjust exponent/strength).
    2. Add a new #if (SHIELD_TYPE=5) block with oShieldSPhere definition, interior { media { mShield_XX } }.
    3. Optionally: adjust SHIELD_THICKNESS cutout in oShieldPart.
    4. Add a scene in shield_preview.pov with #if (SCENE_NUMBER = 28) and document the SCENE_NUMBER range.
3.6 Extension: New Camera
    1. Insert #if (CAMERA = 9) block in shield.inc (analogous to CAMERA 6–8).
    2. Use CAMERA_DISTANCE fallback if needed.
    3. Add output section (#if (CAMERA = 9) object { ... } #end).
3.7 Debugging
    • #declare show_debug = true; enables debug blocks (currently commented out).
    • #declare create_logfile = true; writes gallery/shield.log with frame numbers.
    • Debug pigments in cutout objects (commented out): rgb<1,0,0> transmit 0.91 etc., to make cutout positions visible.
    • Debug objects at the end of shield.inc (commented out) show sphere, filter, and quadrants separately.
3.8 Known Limitations / To-Do
    • The to-do list in shield_version_history.txt is empty (heading only).
    • CAMERA must be defined before the include, otherwise no camera block is executed (standalone code is commented out).
    • SHIELD_INTENSITY is indirectly also used for size changes via scaling (scale SHIELD_RADIUS * SHIELD_INTENSITY).
    • With SHIELD_TYPE = 3 (Armor), SHIELD_THICKNESS only takes effect via the cutout parameter 0.4/SHIELD_FLATNESS.
    • math.inc is included but not directly used in visible code (reserved for future functions).
3.9 Version History (Summary)
Date
Version
Change
2008-05-28
0.08
Camera 7 for dual shields
2008-05-06
0.07
Option for 8 faces (octants)
2008-02-16
0.06
Edge artifact correction, configurable camera distance, new Vega Strike shields
2008-02-15
0.05
Camera adjusts distance to SHIELD_FLATNESS; tested with 1–10
2008-02-10
0.04
Separation of shield/armor; improvements to camera and transparency gradient
2008-02-08
0.03
Full view of flattened shield; color catalog
2008-02-08
0.02
Flattened shield, variable thickness, color randomizer
2008-02-07
0.01
Basic round shield icon
2008-02-07
0.00
Created

4. License
GNU General Public License. License text in doc/SPACE3D_LICENSE.txt.
Copyright (C) 2005–2008 Pyramid – Contact: pedrabella@sapo.pt – http://space3d.no.sapo.pt/
DeepThink
Search
AI-generated, for reference only
ok bitte eine benutzer und developer guide mit technischen daten und eingabebefehlen
ok was ist damit kannst du da sanalysieren und hinzufügen The sprite (spr) file has the following format: image alphaimage scaleX scaleY positionX positionY The helper image, hull.png, has dimensions of 800x800 pixels. Though this is of no importance, since it will be scaled relatively to the screen size where the complete screen is scale=2. We set the HUD dimensions for you own ship: * scaleX = 0.400 Now, you would think that scaleY should have the same value. However the game is written for the usual screen ratio (800:600 = 4:3 = 1.333) though actual ratios may vary (1024:800 = 1.28, 1280/1024 = 1.25, 1280/960 = 1.33). Therefore, you must multiply the scaleY value by the screen ratio (0.4*1.33) to obtain: * scaleY = 0.533 In addition if your helper image would have a ratio (e.g. 800:400 = 2), you'd need to divide scaleY by the image ratio (resulting in scaleY = 0.266) In the disabled-cockpit your own ship center on the HUD is located at: * positionX = -0.765 * positionY = -0.700 Now, to my shield. The full shield has 256x256 pixels. Front shield has dimensions of 180x71 pixels. This means: * scaleX = 0.400 * 180/256 = 0.281 * scaleY = 0.533 * 71/256 = 0.148 * positionX = -0.765 * positionY = -0.700 - (128-71/2)*0.533/256 = -0.892 Back shield: * positionY = -0.700 + (128-71/2)*0.533/256 = -0.508 Right shield has dimensions of 71x180 pixels. This means: * scaleX = 0.400 * 71/256 = 0.111 * scaleY = 0.533 * 180/256 = 0.375 * positionX = -0.765 - (128-71/2)*0.400/256 = -0.765 - 0.145 = -0.910 * positionY = -0.700 Left Shield * positionX = -0.765 + (128-71/2)*0.400/256 = -0.765 + 0.145 = -0.620
und das ebenfalls aufbereiten
also was hat es damit auf sich? bitte eine technische dokumentation für developer und ein benutzerhandbuch generieren
bitte in englisch




