Vega Strike Master-Sprites (Assets-Masters/sprites/) – Technical Documentation & User Manual
1. Overview
The folder /home/albert/test-assets/Assets-Masters/sprites/ contains the master 2D sprites (PNG graphics) for the HUD, navigation, planet overlays, mouse cursors, and interfaces of Vega Strike.

The folder contains 43 items (4 subfolders + 39 files, approx. 10.5 MiB) that serve as 2D sprite sources for the HUD and UI rendering of the Vega Strike engine. In the cockpit and navigation system, they are integrated via .spr descriptors (scaling/position) or directly via XML/JSON manifests.

1.1 Folder Structure
Name	Type	Purpose / Content
bases/	Folder	Sprites for space stations/bases (HUD/docking symbols)
campaign/	Folder	Campaign/mission graphics
interfaces/	Folder	UI elements (menus, panels, buttons)
sources/	Folder	Source files / uncompressed raw assets (e.g. XCF/PSD)
base_locationmarker.png	Image	Glowing marker for base locations on the map
crosshairs.png	Image	Green crosshair for targeting
died.png	Image	"Destroyed" overlay (burning wreck)
jump-hud.png	Image	Jump drive/warp HUD indicator
mouse.png / mouseover.png	Image	Mouse cursor (normal / hover) in ship shape
pause.png	Image	Pause banner
planet-hud.png + 20 planet-specific HUD images	Image	Planet icons/types for the HUD and navigation map (see 1.2)
planets.json	JSON	Mapping/metadata of planet sprites
quit.png	Image	Quit button/symbol
selectbox.png	Image	Selection frame (e.g. for multi-select/targeting)
sun-hud.png	Image	Sun/star HUD symbol
vs_mapl.png, vs_mapr.png, vs_mapul.png, vs_mapur.png	Image	Four quadrants of the navigation map (left/right, upper/lower) as radar map background
1.2 Planet Sprites (HUD)
The files follow the schema planet-<type>-hud.png:

File	Planet Type
planet-aerantr-hud.png	Aera (equatorial/tropical zone?)
planet-aridmethane-hud.png	Arid methane world
planet-biodiverse-hud.png	Biodiverse world
planet-biodiversemethane-hud.png	Biodiverse methane world
planet-biosimple-hud.png	Simple biosphere
planet-caribbean-hud.png	Caribbean/ocean world
planet-desert-hud.png	Desert planet
planet-dirt-hud.png	Dirt world / wasteland
planet-earth-hud.png	Earth-like
planet-frozenammonia-hud.png	Frozen ammonia world
planet-gasgiantdwarf-hud.png	Gas dwarf
planet-gasgiant-hud.png	Gas giant
planet-gasgiantmedium-hud.png	Medium gas giant
planet-hud.png	Default planet symbol
planet-lava-hud.png	Lava world
planet-mars-hud.png	Mars-like
planet-molten-hud.png	Molten world
planet-moon-hud.png	Moon
planet-ocean-hud.png	Ocean world
planet-oceanicammonia-hud.png	Oceanic ammonia world
planet-overgrown-hud.png	Overgrown world
planet-overgrownmethane-hud.png	Overgrown methane world
planet-rlaantrantor-hud.png	Rlaan transit/special world
planet-rocky-hud.png	Rocky world
planet-snow-hud.png	Snow world
planet-university-hud.png	University/education world
2. User Manual
2.1 What Is This for the User/Player?
Players: All HUD elements shown in the cockpit or on the navigation map (crosshairs, target frames, planet icons, jump/sun indicators, mouse cursors) come from this folder. They are PNG graphics with transparency and can be viewed directly with an image viewer.

Modders: HUD symbols, planet icons, and UI graphics can be customized or replaced here.

2.2 Viewing / Editing Files
bash
# Open image
eog crosshairs.png
# or
feh crosshairs.png
# or edit with GIMP
gimp planet-earth-hud.png
2.3 Replacing a Sprite (Modding Workflow)
Back up the original (e.g. crosshairs.png → crosshairs.png.bak).

Create a new PNG graphic in the same format/aspect ratio.

Use a transparent background (RGBA) – otherwise the sprites will obscure the cockpit/3D view.

Overwrite the file or register it in the manifest.

Test in-game (show HUD, acquire target, open map).

2.4 Important Notes for Modders
Alpha channel is mandatory: All HUD sprites must be RGBA with a transparent background.

Mind planets.json: The JSON file maps planet types to sprite files. For new planet types, an entry must be added there.

Square/1:1 formats: Many HUD sprites are square and are scaled relative to screen size via .spr descriptors (see separate .spr/cockpit documentation).

sources/ folder: Contains raw data (e.g. GIMP XCF/PSD). Make changes there first, then export as PNG.

2.5 Troubleshooting
Problem	Cause / Solution
Sprite has a black box	No alpha channel – export as RGBA PNG
Sprite appears wrongly scaled/shifted	Check .spr values (scaleX/Y, positionX/Y) or resolution
Planet symbol missing	File missing or entry in planets.json / manifest missing
Mouse cursor invisible	mouse.png missing or wrong transparency
Map background missing	One of the four vs_map*.png quadrants is missing
3. Technical Developer Documentation
3.1 Role in the Asset Workflow
text
Assets-Masters/sprites/
 ├── *.png                (master HUD/UI sprites, RGBA)
 ├── planets.json         (metadata/mapping of planet sprites)
 ├── bases/, campaign/, interfaces/, sources/
        │
        ▼  (build/packaging, possibly scaling/conversion)
Assets-Production/sprites/
        │
        ▼
Engine HUD/navigation:
 ├── Cockpit/HUD renderer (loads sprites + .spr descriptors)
 ├── Nav map (vs_mapl/r/ul/ur.png as background)
 └── Planet icons (planet-*-hud.png via planets.json)
3.2 File Types & Formats
Type	Format	Properties
HUD/UI sprites	PNG (RGBA)	Transparent background, mostly square
Planet sprites	PNG (RGBA)	Round/elliptical planet icons for map/HUD
Crosshair/target frames	PNG (RGBA)	Overlay over 3D scene
Mouse cursor	PNG (RGBA)	Ship/arrow shape, mind hotspot
Map quadrants	PNG (RGBA)	vs_mapl.png, vs_mapr.png, vs_mapul.png, vs_mapur.png
Metadata	JSON (planets.json)	Mapping planet type → sprite file
Sources	sources/	Raw data (e.g. XCF/PSD), not loaded directly by engine
3.3 Integration into the Engine
HUD sprites via .spr descriptors:

Each HUD graphic is positioned and scaled in the HUD via a .spr file (3 lines: imagefile.png alphamask.png, scaleX scaleY, positionX positionY).

See the separate documentation on the Vega Strike sprite/cockpit system (cockpit manifest .cpt with <Meshfile file="...spr"/>).

Planet icons:

Loaded via planets.json or the planet type definition and shown in the HUD/navigation map.

Map background:

The four vs_map*.png quadrants together form the 2D navigation map (left/right, upper/lower half).

UI elements (interfaces/, bases/, campaign/):

Loaded by the UI/menu system or base/campaign code.

3.4 Naming Conventions & Extension
Element	Schema	Example
Planet icon	planet-<type>-hud.png	planet-lava-hud.png
HUD overlay	<function>.png	crosshairs.png, sun-hud.png
Mouse cursor	mouse.png, mouseover.png	–
Map quadrant	vs_map<l/r/ul/ur>.png	vs_mapl.png
Adding a new planet type:

Create sprite as planet-<newname>-hud.png (RGBA).

Add entry in planets.json with mapping.

If needed, register the planet type in the engine configuration/definition.

Adding a new HUD element:

Create PNG (RGBA).

Create .spr descriptor with scaleX/scaleY/positionX/positionY.

Integrate into the cockpit manifest (.cpt) under the appropriate tag (<hull>, <shield_front>, etc. or a custom element).

3.5 Quality Control
Check alpha channel: identify -verbose file.png | grep -i alpha (ImageMagick) or in GIMP.

Resolution/aspect ratio: HUD sprites should match the .spr/HUD reference (e.g. 256×256 for shields, 800×800 for hull).

Consistency: Uniform color palette/style for planet icons.

No background artifacts: Transparent edges, no black halos.

3.6 Known Observations
sources/ subfolder likely contains source files (not directly game-relevant) – start changes there.

planets.json is the central mapping for planet icons; changes to filenames require JSON adjustment.

Four map quadrants (vs_mapl/r/ul/ur.png) must all be present, otherwise the map is partially missing.

No .spr files in the folder: The positioning descriptors are typically in the cockpit/HUD directories (not here in the master sprite folder).

4. Summary
Aspect	Key Statement
What is it?	Master 2D sprites (PNG, RGBA) for HUD, navigation, planet icons, mouse cursors, and UI
Scope	43 items (4 folders + 39 files, ~10.5 MiB)
Folders	bases/, campaign/, interfaces/, sources/
Planets	20+ planet-*-hud.png + planet-hud.png, mapping via planets.json
HUD/Navi	crosshairs.png, sun-hud.png, jump-hud.png, vs_map*.png (4 quadrants), selectbox.png
Mouse/UI	mouse.png, mouseover.png, pause.png, quit.png, died.png, base_locationmarker.png
Format	PNG with alpha channel (RGBA), mostly square
Integration	Via .spr descriptors, .cpt cockpit manifest, planets.json
Modding	Back up original, create RGBA PNG in matching size, adjust planets.json/.spr if needed
