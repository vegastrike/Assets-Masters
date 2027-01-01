Technical Documentation: Creating Vega Strike Cockpits

1. Overview & Architecture

A cockpit in Vega Strike is a hybrid of 3D and 2D elements. It essentially consists of three components:

1. 3D Console (.bfxm): The physical dashboard that gives the player the feeling of sitting inside a ship. This model is usually generic and static.
2. 2D HUD Overlays (.png / .spr): The actual ship (hull), the shield arcs, and other holographic displays. These lie as flat layers (sprites) over the 3D console.
3. Cockpit Manifest (.cpt): An XML file that tells the engine which 3D models and 2D sprites to load and where to place them.

2. The File Formats in Detail

2.1 The .cpt File (XML Manifest)

The .cpt file is the core. It defines the 3D console and integrates the 2D sprites. It follows XML syntax.

```xml
<nav>
  <!-- 1. The 3D Console (Base Dashboard) -->
  <console>
    <Meshfile file="console.bfxm" x_small=".12" x_large=".7" y_small=".15" y_large=".85" x_mesh_coord="-12.0" y_mesh_coord="0.0" z_mesh_coord="100.0" scale="1.4"/>
  </console>

  <!-- 2. The 2D HUD Elements (Hull and Shields) -->
  <hull>
    <Meshfile file="hull.spr" />
  </hull>
  <shield_front>
    <Meshfile file="shield_front.spr" />
  </shield_front>
  <!-- ... (additional shields) ... -->
</nav>
```

2.2 The .spr File (Sprite Descriptor)

The .spr files tell the engine how the 2D images need to be scaled and positioned. They consist of exactly three lines:

1. Line: imagefile.png alphamask.png (usually identical if a transparent alpha channel is used).
2. Line: scaleX scaleY (scaling relative to the screen size).
3. Line: positionX positionY (position relative to the screen center).

3. The Mathematics of Positioning (The Critical Part)

The engine assumes a standard aspect ratio of 4:3 (1.333). Since modern screens are often 16:9, the Y-values must be adjusted.

· Base Scaling (Hull): scaleX = 0.400
· Y-Scaling (Aspect Ratio): scaleY = 0.400 * 1.333 = 0.533
· Image Aspect Ratio: If the image is not 1:1 (e.g., 2:1), scaleY must be divided by the image aspect ratio.
· Positioning: The screen center is (0,0). The ship's center in the "disabled-cockpit" is typically located at positionX = -0.765 and positionY = -0.700.

Calculation Example for a Shield (Based on a 256x256 Master Image):

· Front Shield (180x71 pixels):
  · scaleX = 0.400 * (180/256) = 0.281
  · scaleY = 0.533 * (71/256) = 0.148
  · positionX = -0.765 (Centered on the ship)
  · positionY = -0.700 - ((128-35.5) * 0.533 / 256) = -0.892 (Shifted upwards)

4. Creation Workflow

1. Graphics Creation (2D):
   · Create the hull.png (e.g., 800x800) and the shield parts (e.g., 180x71) with a transparent background (RGBA).
   · Ensure that the shields connect exactly to the edges of the hull.
2. Writing Descriptors (.spr):
   · Calculate the scale and position values using the formulas above and write them into the .spr files.
3. Creating the Manifest (.cpt):
   · Create the XML file and integrate the 3D console as well as your .spr files.
4. Integration into the Game:
   · Place the files in the units/cockpits/ folder.
   · In the units.csv, enter the name of your cockpit for your ship: cockpit = my_cockpit.cpt.

5. Important Best Practices

· Alpha Channel is Mandatory: All HUD elements (hull, shields) must have a transparent background, otherwise they will obscure the 3D console.
· The 3D Console is Optional: If you do not want to specify a .bfxm model, you can omit the <console> line. The cockpit will then consist only of the 2D sprites (which is common for many mods).
· Test with Different Resolutions: Because the formulas are based on the 4:3 ratio, test the cockpit in both a 4:3 and a 16:9 window to ensure the shields do not misalign.
