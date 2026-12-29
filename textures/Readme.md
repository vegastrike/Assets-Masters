Vega Strike Master-Textures (Assets-Masters/textures/) – Technical Documentation & User Manual
1. Overview & Directory Structure
The folder /home/albert/test-assets/Assets-Masters/textures/ is the central texture master directory of the Vega Strike engine. It contains source textures for 3D models (ships, cockpits, bases, cargo, planets, rings, mounts, weapons) as well as 2D HUD/effect textures (flares, shields, targeting aids, backgrounds) and UI graphics.

In total, the folder contains 15 subfolders and 71 files in the root directory (approx. 2.9 MiB).

1.1 Subfolders (15)
Folder	Content / Category
backgrounds/	POV-Ray background sources, cubemaps (.cube), Space3D scripts
cargo/	Cargo containers, raw materials, trade goods icons/textures
cockpits/	3D cockpit dashboards, consoles, HUD overlays (.bfxm/.xmesh textures)
confed/	Confed faction textures (ships, bases, armor, logos)
gui/	Interface elements (menus, HUD frames, buttons, panels)
logos/	Faction, manufacturer, and ship logos
mounts/	Weapon mounts, turrets, missile launchers, hardpoints
nav/	Navigation consoles/computers (.xmesh textures for nav screens/buttons)
planets/	Planet and moon textures (surfaces, atmospheres, clouds)
rings/	Planetary ring textures (alpha masks/loops)
sol/	Solar system-specific textures (Earth, Mars, Sun, Jupiter, Saturn, …)
sources/	Raw data (e.g. .xcf, .psd, uncompressed templates)
stars/	Star/sun textures, corona, flare templates
upgrades/	Upgrade/component icons (shields, reactors, weapons, sensors, ECM, …)
weapons/	Weapon textures (beams, projectiles, missiles, turrets, explosions, shields)
1.2 Root Files (71) – by Category
The 71 files in the main folder can be grouped into the following functional categories:

A. Ship Hulls & Armor
File	Type	Use
AeraHull.png, AeraHull2.bmp, AeraHull3.png	Hull	Aera ship hull (3 variants)
AeraCockpit.png	Cockpit	Aera cockpit texture
hull1.bmp, hull2.bmp	Hull	Generic hull textures
white.bmp, white_hull256.png	Hull	Neutral/white hull textures (base for liveries)
grey_metal.png, greypanel.png	Armor	Metal/panel textures for hulls
Random_Metal.png	Armor	Random metal structure
combine.bmp, combine.jpg, combine2.png, combine4.png, confed_tile_stripe.png	Armor/Tiles	Confed/combined armor tiles
B. Shields & Energy Fields
File	Type	Use
shield.bmp	Shield	Shield texture (color/transparency gradient)
shield_generic.png	Shield	Generic shield (HUD/3D)
invisible.png	Shield/Alpha	Invisibility/cloak texture
holo.png	Hologram	Holographic effects
C. Weapons, Projectiles & Effects
File	Type	Use
beam.png / beam1.png (possibly in weapons/)	Beam	Beam weapon texture
9x12.bmp	Projectile/UI	Small projectile/icon texture
thrust2.png	Thrust	Engine flame
flare1.png–flare6.png	Flare	Lens/star flares (6 variants)
shine.png	Gloss	Gloss/highlight texture
supernova.bmp	Explosion	Supernova/large explosion
redstripe1.png, redstripe2.png, redstripe3.png	Warning stripes	Red hazard/warning stripes
atm.png	Atmosphere	Atmosphere glow texture
galva.png, glass.png	Material	Galvanized metal / glass
metal47.png, metal59t.bmp	Material	Metal textures
turret1.png, turret1ppl.png, turret1pplwAlpha.png, turret2.png	Turret	Turret textures (incl. alpha variants)
D. HUD, Radar & Targeting Aids
File	Type	Use
asteroid.png, asteroid-hud.png, asteroid-jump-hud.png	Asteroid	Asteroid texture + HUD symbols
asteroid01.png–asteroid05.png	Asteroid	5 asteroid variants
Asteroid.bmp	Asteroid	Older/alternative asteroid texture
missile-hud.png	HUD	Missile HUD symbol
NeutralPri.png, NeutralSec.png	HUD	Neutral primary/secondary targets
cargo-hud.png	HUD	Cargo HUD symbol
jump.png	HUD/Navi	Jump point symbol
bubble_norm0001.png	Effect	Bubble/shockwave texture
Capskn3.bmp	UI/HUD	Capsule/ship button (3D UI)
m31.png, m33.png	Galaxies	Andromeda (M31) / Triangulum Galaxy (M33)
E. Bases, Doors & Structure
File	Type	Use
basecomputer.png	Base	Base computer screen
black.png, blackclear.png, blank.png, blank256.png, blank512.png	Neutral	Black/empty placeholders (various resolutions)
blue.bmp, blue.png	Neutral	Blue base/color textures
asymmetric.png	Structure	Asymmetric structure (ship/base)
engine1.png	Thrust	Engine nozzle
F. Miscellaneous
File	Type	Use
black.png / blackclear.png	Alpha	Opaque/transparent black (masks)
2. User Manual
2.1 What Is This Folder?
Players: All visible 3D surfaces (ships, planets, bases, weapons, cockpit displays) and HUD effects (flares, shields, targeting aids) are based on these textures.

Modders: Ship liveries, faction colors, weapon effects, HUD symbols, and planet surfaces can be customized here.

Developers: Reference for texture naming conventions and mapping to 3D models/components.

2.2 Viewing Textures
bash
eog shield.bmp
feh flare1.png
gimp planets/
2.3 Replacing a Texture (Modding Workflow)
Back up the original (e.g. hull1.bmp → hull1.bmp.bak).

Create a new texture in the same format and aspect ratio (PNG/BMP/TGA).

Keep the size (power-of-two, e.g. 256×256, 512×512) for GPU compatibility.

For alpha textures (shields, flares, HUD): Use RGBA with transparency.

Overwrite the file or redirect it in the material/model configuration.

Test in-game (view ship, fire weapon, check HUD).

2.4 Important Notes
Power-of-two sizes: 64, 128, 256, 512, 1024 pixels – for mipmapping and GPU compatibility.

Alpha channel: Mandatory for shields, flares, HUD symbols, rings, and atmospheres (RGBA).

Faction-specific paths: confed/, sol/, etc. already contain faction/system-specific variants; root files are mostly generic.

Source files: The sources/ folder contains raw data (XCF/PSD) – start changes there and export as PNG/BMP.

blank*.png / black*.png: Placeholders/masks – do not overwrite accidentally.

2.5 Troubleshooting
Problem	Cause / Solution
Texture black/pink	Missing texture or wrong path/format
HUD effect has a black box	No alpha channel – export as RGBA
Texture blurry	Resolution too low or no mipmapping
Ship has wrong colors	Wrong faction/variant texture assigned
Visible seams	Texture not tileable (check tile stripes)
3. Technical Developer Documentation
3.1 Role in the Asset Workflow
text
Assets-Masters/textures/            (source textures: PNG, BMP, TGA, JPG)
 ├── Root (71 files)                (generic hulls, shields, flares, HUD symbols …)
 └── 15 subfolders                  (faction-/function-specific textures)
        │
        ▼  (build/conversion: DDS compression, mipmaps, cubemaps)
Assets-Production/textures/
        │
        ▼
Engine renderer (OpenGL):
 ├── 3D models (.bfxm/.xmesh) → material textures (hull, cockpit, turret, mounts)
 ├── Particles/effects (flares, beams, shields, explosions)
 ├── Planets/rings/stars
 └── HUD/UI (icons, targeting aids, logos)
3.2 Texture Types & Formats
Texture Type	Formats	Special Features
Diffuse/Albedo	PNG, BMP, JPG, TGA	Base color, often with alpha
Specular/Glow	PNG, BMP	Gloss/emission channels (often *PPL suffix = specular/glow)
Alpha Masks	PNG (RGBA), BMP	Shields, flares, HUD, rings
Normal/Bump Maps	PNG, BMP	Surface relief (e.g. bubble_norm0001.png)
Cubemaps	.cube (DDS DXT1)	Backgrounds (see separate POV-Ray pipeline doc)
HUD/Icon Sprites	PNG (RGBA)	2D overlays, planet icons, targeting aids
Tile/Armor Textures	PNG, JPG, BMP	Tileable (e.g. combine*, confed_tile_stripe.png)
Raw Data	sources/ (XCF/PSD)	Not loaded directly by the engine
3.3 Naming Conventions (Observed)
Pattern	Meaning
<Faction>Hull*.png/bmp	Faction hull texture (e.g. AeraHull*)
*-hud.png	HUD symbol (e.g. asteroid-hud.png, missile-hud.png)
flare1..6.png	Flare variants
turret1*.png	Turret textures (incl. ppl = specular/glow, wAlpha = with alpha)
blank<N>.png	Empty placeholders at resolution <N>
combine*.png/bmp/jpg	Combined armor tiles
redstripe<N>.png	Warning stripe variants
<Name>.bmp vs. <Name>.png	BMP = older/uncompressed variant, PNG = newer/alpha-capable variant
3.4 Faction / Category Inventory (Current State)
By Faction (derivable from existing folders/files)
Faction / Area	Folder / Files
Confederation (Confed)	confed/, combine*, confed_tile_stripe.png
Aera	AeraHull.png, AeraHull2.bmp, AeraHull3.png, AeraCockpit.png
Sol / Humanity	sol/ (Earth, Mars, Sun, Jupiter, Saturn, …)
Neutral / Generic	Root hulls (hull1/2, white*, grey*), NeutralPri.png, NeutralSec.png
Other factions	In subfolders upgrades/, weapons/, cockpits/, mounts/ (Rlaan, Andolian, Highborn, etc. – depending on subfolder contents)
Note: Since the screenshot only shows the root directory and folder names, the exact faction-specific distribution inside the subfolders (confed/, upgrades/, weapons/, cockpits/, mounts/, nav/, planets/, rings/, stars/, cargo/, gui/, logos/, sources/, backgrounds/, sol/) is not fully visible. The table above lists the root-visible faction-related files as well as the folder names.

By Category (Root Files)
Category	Files (selection / fully visible)
Hull/Armor	AeraHull.png, AeraHull2.bmp, AeraHull3.png, hull1.bmp, hull2.bmp, white.bmp, white_hull256.png, grey_metal.png, greypanel.png, Random_Metal.png, combine.bmp, combine.jpg, combine2.png, combine4.png, confed_tile_stripe.png
Cockpit	AeraCockpit.png (more in cockpits/)
Shields/Energy	shield.bmp, shield_generic.png, invisible.png, holo.png, bubble_norm0001.png
Weapons/Projectiles/Turrets	9x12.bmp, turret1.png, turret1ppl.png, turret1pplwAlpha.png, turret2.png (beams/projectiles in weapons/)
Flares/Stars/Explosions	flare1.png–flare6.png, shine.png, supernova.bmp, atm.png, m31.png, m33.png (stars in stars/)
Materials	galva.png, glass.png, metal47.png, metal59t.bmp, grey_metal.png, greypanel.png, Random_Metal.png
Asteroids	asteroid.png, asteroid-hud.png, asteroid-jump-hud.png, asteroid01.png–asteroid05.png, Asteroid.bmp
HUD/Targeting	missile-hud.png, NeutralPri.png, NeutralSec.png, cargo-hud.png, jump.png, basecomputer.png, Capskn3.bmp, asymmetric.png
Warn/Tiles	redstripe1.png–redstripe3.png
Placeholders/Neutral	black.png, blackclear.png, blank.png, blank256.png, blank512.png, blue.bmp, blue.png
Engines/Thrust	engine1.png, thrust2.png
3.5 Integration into the Engine
3D models (.bfxm/.xmesh): Reference textures via <Mesh texture="..."> (see .xmesh doc). Paths are relative to textures/ or the material definitions.

HUD/cockpit sprites: Integrated via .spr descriptors and .cpt manifests (see cockpit/sprite doc).

Effects (flares, beams, shields): Loaded by the particle/weapon system; alpha channel is critical.

Planets/rings/stars: Loaded by the planet system via name/type mapping.

Upgrades/component icons: Referenced via the description field (@upgrades/...image@) in the component JSON (see component doc).

Backgrounds: Cubemaps (.cube) in the backgrounds/ folder, rendered via the POV-Ray pipeline (see background doc).

3.6 Quality Control & Conversion
DDS conversion: For 3D textures often to DXT1/DXT3/DXT5 (via ImageMagick/Compressonator/texconv) with mipmaps.

Power-of-two: 64/128/256/512/1024 px.

Check alpha: identify -verbose <file> | grep -i alpha.

Tileability: For combine*, confed_tile_stripe.png, grey*, ensure seamless edges.

Consistency: Keep faction colors and materials uniform per faction.

3.7 Known Observations / To-Do
Duplicate formats: Many textures exist as .bmp and .png (e.g. AeraHull2.bmp vs. AeraHull*.png) – .png is usually the newer/alpha-capable variant.

sources/ contains raw data – not directly game-relevant, but the starting point for changes.

Subfolder split is functionally/factionally mixed (confed/ faction-related, weapons/ functional, upgrades/ UI icons).

backgrounds/ contains the POV-Ray pipeline (see separate doc).

No uniform faction structure in the root: Aera files are in the root, Confed in the confed/ subfolder.

4. Summary
Aspect	Key Statement
What is it?	Central texture master directory (source textures) for Vega Strike
Scope	15 subfolders + 71 root files (~2.9 MiB)
Subfolders	backgrounds, cargo, cockpits, confed, gui, logos, mounts, nav, planets, rings, sol, sources, stars, upgrades, weapons
Root categories	Hull/Armor, Cockpit, Shields, Weapons/Turrets, Flares/Explosions, Materials, Asteroids, HUD/Targeting, Warn/Tiles, Placeholders, Engines
Factions (visible)	Confed (confed/, combine*), Aera (AeraHull*, AeraCockpit), Sol (sol/), Neutral/Generic (root)
Formats	PNG, BMP, JPG, TGA (master); .cube (DDS DXT1, backgrounds); XCF/PSD (sources/)
Conventions	*-hud.png, flare1..6.png, turret1*ppl*, blank<N>, combine*
Integration	3D models (.xmesh/.bfxm), .spr/.cpt (HUD/cockpit), component JSON (@...image@), cubemaps
Modding	Back up original, same size/format (PoT, alpha), test