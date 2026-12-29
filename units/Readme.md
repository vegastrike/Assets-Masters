Vega Strike Master-Units (Assets-Masters/units/) – Technical Documentation & User Manual
1. Overview & Directory Structure
The folder /home/albert/test-assets/Assets-Masters/units/ is the master directory of unit definitions (ships, bases, factions, cargo, weapons, subunits) in Vega Strike. In Vega Strike, all playable and non-playable objects are defined via XML files (.xml), organized in this folder structure by category.

The folder contains 10 subfolders that group the different types of game objects (units) by function/faction.

1.1 Subfolders (10)
Folder	Content / Category
cargo/	Cargo goods, containers, trade item definitions
eject/	Ejection pods (escape pods / eject pods)
equipment/	Equipment items (upgrades, component references)
factions/	Faction definitions (relations, colors, logos, AI parameters)
installations/	Space stations, bases, outposts, shipyards
landscape/	Planet/landscape objects, surface objects
subunits/	Sub-units (turrets, sensors, engines, docking bays of capital ships)
vessels/	Ships (fighters, corvettes, cruisers, capital ships, civilian ships)
weapons/	Weapon objects (beams, projectiles, missiles, torpedoes, mines)
wormhole/	Wormhole/jump point definitions (jump points)
2. User Manual
2.1 What Is This Folder for Players and Modders?
Players: Every ship, station, faction, weapon, and cargo item that exists in the game is defined here as an XML file. The folder structure corresponds to the object types in the game.

Modders: New ships, bases, factions, weapons, and wormholes are created or existing ones modified here.

Developers: Reference for the unit XML schema (attributes such as maxspeed, armor, shield, cargo, weapons, roles, etc.).

2.2 How a Unit Definition Is Structured (Example)
A typical ship XML (in vessels/) contains:

xml
<Unit name="Llama" type="Vessel" ...>
  <Subunit file="subunits/llama_cockpit.bfxm"/>
  <Armor .../>
  <Shield .../>
  <Weapons>
    <Weapon file="weapons/laser.xml" .../>
  </Weapons>
  <Cargo .../>
  <Flight .../>
  <AI .../>
  <Faction .../>
</Unit>
The associated 3D models and textures are located in Assets-Masters/meshes/ and Assets-Masters/textures/.

2.3 Adding a New Unit (Modder Workflow)
Choose folder: Select the appropriate subfolder (e.g. vessels/ for a new ship).

Create XML file: Follow the pattern of an existing file in the same folder (e.g. copy llama.xml and adapt).

Set references: Enter paths to models (meshes/...bfxm/.xmesh), textures (textures/...), weapons (weapons/...xml), subunits (subunits/...), and faction (factions/...xml).

Register: Add the new name/entry to the central units.csv (game configuration) so the game loads the unit.

Test: Spawn/acquire in-game and check behavior.

2.4 Important Notes for Modders
XML schema: Each unit XML has a <Unit> root element with attributes like name, type, role, military_spec, etc.

References are relative: Paths to .bfxm/.xmesh, .spr, textures, and other XMLs are resolved relative to Assets-Masters/ or the unit folder.

Subunits vs. vessels: Large ships/stations define their turrets, sensors, and docking bays as separate subunits (in subunits/), referenced in the main XML.

Factions: Each unit has a faction (<Faction file="factions/confed.xml"/> etc.) that determines relations, colors, logos, and AI behavior.

Weapons: Weapons are separate XMLs in weapons/; ships reference them via <Weapon file="..."/>.

Wormholes: Wormholes/jump points are separate units in wormhole/; they connect systems in the universe.

Cargo/Eject/Equipment: Cargo, escape pods, and equipment are also defined as units so they can exist as objects in space, be docked, picked up, or ejected.

Landscape: Defines landscape/surface objects on planets (e.g. buildings, vegetation, terrain parts) for the planet landing mode.

2.5 Troubleshooting
Problem	Cause / Solution
Ship does not appear in-game	Unit not registered in units.csv or XML path wrong
Weapon does not fire	Weapon XML missing or <Weapon> reference wrong
Faction not recognized	factions/*.xml missing or reference in unit XML wrong
Subunit (turret) not visible	subunits/*.bfxm missing or wrong position/scaling
Wormhole leads nowhere	Target system/connection in wormhole/*.xml wrongly defined
Crash on load	XML syntax error or missing referenced file
3. Technical Developer Documentation
3.1 Role in the Asset Workflow
text
Assets-Masters/units/
 ├── vessels/          (ships: fighters, cruisers, civilian ships …)
 ├── installations/    (stations, bases, shipyards)
 ├── subunits/         (turrets, sensors, engines, docking bays)
 ├── weapons/          (beam, projectile, missile, torpedo, mine XMLs)
 ├── factions/         (faction definitions: relations, colors, AI)
 ├── cargo/            (trade goods/container definitions)
 ├── eject/            (escape pods)
 ├── equipment/        (upgrades/components)
 ├── landscape/        (planet/surface objects)
 └── wormhole/         (jump points/wormholes)
        │
        ▼  (loaded by engine + units.csv index)
Engine unit loader (XML parser)
        │
        ├── 3D models: Assets-Masters/meshes/*.bfxm|*.xmesh
        ├── Textures:  Assets-Masters/textures/*
        ├── HUD/Cockpit: Assets-Masters/sprites/* + cockpits/*.cpt
        └── Sounds:    Assets-Masters/sounds/*
3.2 The 10 Unit Categories in Detail
1. vessels/ – Ships
Content: All flying units (fighters, bombers, corvettes, frigates, destroyers, cruisers, carriers, civilian freighters, passenger ships, shuttles, rescue ships).

Typical XML elements: <Unit type="Vessel">, <Armor>, <Shield>, <Hull>, <Weapons>, <Cargo>, <Flight>, <AI>, <Faction>, <Cockpit>, <Sound>, <Subunit>.

References: Subunits (turrets/engines), weapon XMLs, faction XML, cockpit manifest (.cpt), sound files.

2. installations/ – Stations & Bases
Content: Space stations, orbitals, outposts, shipyards, mines, refueling stations, trade bases.

Typical XML elements: <Unit type="Installation">, <Docking>, <Cargo>, <Weapons> (defense turrets), <Subunit>, <Faction>.

References: Docking bay subunits, base sprites/textures, trade/cargo definitions.

3. subunits/ – Sub-Units
Content: Components of capital ships/stations: turrets (turret), sensors (sensor), engines (engine), docking bays (docking bay), cockpits (cockpit), shields (shield).

Typical XML elements: <Unit type="SubUnit">, <Meshfile>, <Mount> (position/orientation), <Weapon> (for turrets), <AI>.

References: .bfxm/.xmesh models, weapon XMLs, turret textures.

4. weapons/ – Weapons
Content: Beam weapons, projectiles (bolts, mass drivers), missiles (dumbfire, heatseeker, IFF, image recognition, torpedo, cluster, swarm), mines, special weapons (disruptor, Ktek, PESC photon), turret weapons.

Typical XML elements: <Unit type="Weapon">, <Damage>, <Range>, <Speed>, <FireRate>, <Ammo>, <Sound>, <Beam>/<Projectile>, <Mount>.

References: Ammunition XMLs (from component JSON, upgrades/Ammunition/...), sound files (beam.wav, missile_3.wav), beam/projectile textures.

5. factions/ – Factions
Content: Definition of all factions (Confederation, Aera, Rlaan, Andolian, Highborn, Unadorned, LIHW, Mechanist, Merchant Guild, Militia, Hunter, pirates, ISO, Purist, Shapers, etc.).

Typical XML elements: <Faction>, <Relations> (relations to other factions), <Color> (HUD/ship color), <Logo>, <AI> default parameters, <Voice> (voice script), <Shipyard> (available ships).

References: Voice scripts (andolian.txt, aera_transcript.txt, …), logos (textures/logos/), faction sprites.

6. cargo/ – Cargo
Content: Trade goods, raw materials, containers, illegal goods (contraband), special cargo.

Typical XML elements: <Unit type="Cargo">, <Cargo> (amount/value), <Mass>, <Volume>, <Price>, <Category>.

References: Cargo icons/textures (textures/cargo/), trade configuration, component JSON.

7. eject/ – Ejection Pods
Content: Escape pods, eject pods, ejectable cargo containers.

Typical XML elements: <Unit type="Eject">, <Meshfile>, <Mass>, <Flight> (flight behavior after ejection), <Cargo>.

References: Eject models (meshes/), textures, sound.

8. equipment/ – Equipment
Content: Equipment XMLs referencing the components from master_component_list.json (upgrades, weapons, shields, reactors, sensors, ECM, repair droids).

Typical XML elements: <Unit type="Upgrade"> or references to component IDs (quadshield01, reactor05, …).

References: master_component_list.json / new.json (price, mass, volume, description, icon).

9. landscape/ – Planet/Surface Objects
Content: Objects for planet landing mode/planet surface (buildings, landing pads, vegetation, terrain).

Typical XML elements: <Unit type="Landscape">, <Meshfile>, <Position>, <Scale>.

References: Models (meshes/landscape/), textures (textures/planets/, textures/…).

10. wormhole/ – Wormholes / Jump Points
Content: Definition of jump points between star systems.

Typical XML elements: <Unit type="Wormhole">, <Destination> (target system/coordinates), <Radius>, <Meshfile> (visualization), <Faction>.

References: System configuration (star system map), jump textures (textures/jump.png), sound.

3.3 Interaction with Other Master Folders
Unit Element	Referenced In
<Meshfile file="..."/>	Assets-Masters/meshes/ (.bfxm, .xmesh)
<Texture> / material	Assets-Masters/textures/
<Cockpit>	Assets-Masters/cockpits/*.cpt (see cockpit doc)
<Sound>	Assets-Masters/sounds/ (see sound doc)
<Cargo> icons	Assets-Masters/sprites/ + textures/cargo/
Components (equipment)	master_component_list.json (see component doc)
Faction voice	*.txt voice scripts (see voice doc)
Background	textures/backgrounds/*.cube (see POV-Ray doc)
3.4 Engine Load/Resolution Logic
Index: The engine reads units.csv (or the unit registry), which references the XML files in the 10 subfolders.

Parsing: Each XML is loaded via the unit XML parser; <Unit> attributes (type, name, role, military_spec) determine behavior.

Reference resolution: Paths to meshes, textures, cockpits, sounds, and subunits are resolved relative to the master/production paths.

Inheritance/extension: Many units inherit properties from base XMLs (e.g. faction defaults) or reference components from the JSON database.

Runtime: The loaded units are instantiated in-game as ships/stations/weapons/cargo/wormholes.

3.5 Naming Conventions & Extension
Area	Convention (observed/common)
Ships	<shipname>.xml (e.g. llama.xml, clydesdale.xml)
Stations	<basename>.xml
Subunits	<parent>_<part>.xml (e.g. llama_cockpit.xml, turret_...xml)
Weapons	<weaponname>.xml (e.g. laser.xml, photon_MK_I.xml)
Factions	<factionname>.xml (e.g. confed.xml, aera.xml)
Wormholes	<system>_<target>.xml or <name>.xml
Cargo	<itemname>.xml
Eject	<podname>.xml
Equipment	<upgradename>.xml
Landscape	<objectname>.xml
Adding a new unit:

Choose the appropriate subfolder.

Create XML following the template of an existing file.

Set references (mesh, texture, cockpit, sound, faction, weapons, subunits).

Register in units.csv.

Test (spawn, combat, docking, trade, jump).

Adding a new faction:

Create factions/<name>.xml (relations, color, logo, AI, voice).

Provide voice script <name>.txt and audio assets if needed.

Place logo/sprite in textures/logos/ or sprites/.

Reference in units (<Faction file="factions/<name>.xml"/>).

Register in the engine faction configuration.

3.6 Quality Control
XML validity: Well-formed, no missing tags.

Reference integrity: All <Meshfile>, <Weapon>, <Faction>, <Subunit> paths exist.

Balance: Price/mass/volume consistent with master_component_list.json.

Faction consistency: Colors/logos/voice match the faction.

Spawn test: Load unit in-game, fly, fire, dock, jump.

3.7 Known Observations
No files in the root of units/: All definitions are in the 10 subfolders; the root only serves categorization.

Heavy cross-referencing: Units are strongly interconnected (ship → subunits → weapons → sounds → textures); missing references lead to load errors or invisible objects.

equipment/ vs. master_component_list.json: The JSON is the master catalog (prices/mass/volume/descriptions); equipment/ contains the game-side XML definitions/references.

landscape/ is only relevant for planet landing mode.

wormhole/ defines interstellar travel (jump network).

4. Summary
Aspect	Key Statement
What is it?	Master directory of unit definitions (XML) for Vega Strike
Scope	10 subfolders (no root files)
Subfolders	cargo, eject, equipment, factions, installations, landscape, subunits, vessels, weapons, wormhole
Purpose	Definition of all game objects: ships, stations, factions, weapons, cargo, pods, equipment, landscape, subunits, wormholes
Format	XML (.xml), references meshes (.bfxm/.xmesh), textures, sprites, sounds, cockpits, JSON components
Registration	Via units.csv (unit registry)
Extension	Create XML in the matching subfolder, set references, register in units.csv, test
Caveats	Heavy interconnection; missing references → load errors/invisible units
