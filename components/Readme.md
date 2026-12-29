Vega Strike Component System – Technical Developer & User Manual
1. Overview
The provided files (master_component_list.json and shield_gen.py) document the component/upgrade database of Vega Strike and a Python post-processing script that enriches component descriptions. Together they form a toolchain for maintaining ship equipment data (weapons, shields, reactors, capacitors, armor, sensors, etc.).
1.1 Files
File
Type
Purpose
master_component_list.json
JSON array
Master list of all ship components/upgrades with price, mass, volume, category, description
shield_gen.py
Python script
Enriches quadshield entries with lore descriptions, writes new.json
1.2 Data Model (per component)
json
Copy
Download
{
    "file": "quadshield01",
    "categoryname": "upgrades/Shield_Systems/Standard_Quad_Shields",
    "price": "500",
    "mass": "1",
    "volume": "4",
    "description": "@upgrades/shield.image@GEM shielding, fore, aft, port, and starboard decoupling."
}
Field
Meaning
file
Internal component ID (referenced by ships/units)
categoryname
Path-like category (upgrades/<Group>/<Subgroup>)
price
Cost in credits (string-encoded integer)
mass
Mass in tons (string-encoded, may be float)
volume
Volume in m³ (string-encoded, may be float)
description
Text; @path/to/image@ prefix embeds an icon reference
Icon convention: @upgrades/shield.image@Text → image upgrades/shield.image, display text Text.

2. User Manual
2.1 What Is This For?
    • Players/Modders: The JSON is the authoritative catalog of everything you can buy or mount on a ship. It defines what each component costs, weighs, occupies, and does.
    • Developers: It is the data source for the game's upgrade/equipment system. Ships reference component IDs (file) in their unit definitions.
2.2 Category Overview
From the master list, the following categories exist:
Category
Examples
upgrades/Packages/Milspec
Full-custom milspec packages per ship (Areus, Clydesdale, Gawain, …)
upgrades/Weapons/Capship
Capital-ship weapons (beam_heavy_lr, flak, photon_capship, …)
upgrades/Weapons/Beam_Arrays_Light/Medium/Heavy
Beam weapons (Plasma_Plume, Particle_Beam, Heavy_Ion_Beam, …)
upgrades/Weapons/Beam_Arrays_Confed_Milspec
Confed milspec beams (Shield_Breaker, tractor_heavy, …)
upgrades/Weapons/Beam_Arrays_Rlaan_Milspec
Rlaan beams (Ktek_Beam, Ktek_Beam_PD)
upgrades/Weapons/Mounted_Guns_Light/Medium/Heavy
Mounted guns (Ion_Burster, Micro_Driver, Disruptor, …)
upgrades/Weapons/Mounted_Guns_Confed_Milspec
Confed milspec guns (Hephaestus_Mini, leech_gun, crippler, razor_gun, reaper_cannon, stormfire)
upgrades/Weapons/Mounted_Guns_Aera_Milspec
Aera guns (Photon_MK_I/II/III)
upgrades/Weapons/Mounted_Guns_Rlaan_Milspec
Rlaan guns (Ktek_Gun, Ktek_Mini_Grav-thumper)
upgrades/Weapons/Mount_Enhancements
tractor_capability, autotracking
upgrades/Weapons/Turrets (+ /Aera, /Rlaan)
Turrets (beam_turret, heavy_turret, aera_turret_pd, …)
upgrades/Ammunition/Common/Confed/Aera/Rlaan/Uncommon/Capship
Ammo for guns, missiles, torpedoes, mines
upgrades/Experimental
cloaking_device
upgrades/Capacitors/Standard
capacitor01–15
upgrades/Reactors/Standard
reactor01–15
upgrades/Shield_Systems/Standard_Dual_Shields
dualshield01–15
upgrades/Shield_Systems/Standard_Quad_Shields
quadshield01–15
upgrades/Overdrive
mult_overdrive01–06
upgrades/Jump_Drives
jump_drive
upgrades/SPEC_Capacitors
add_spec_capacitor01–05
upgrades/Armor
armor01–06
upgrades/DEPRICATED / DEPRECATED_FUNCTIONALITY
Reinforced_Cockpit, hud_repair
upgrades/Sensors/Common/Confed/Highborn/Rlaan
skyscope, starscanner, hawkeye, surveyor, rlaantracker
upgrades/Cargo
add_cargo_expansion
upgrades/Shady_Mechanic
mult_shady_* (trade-offs)
upgrades/Repair_Systems
repair_droid01–05
upgrades/ECM_Systems
ecm_package01–03
upgrades/Miscellaneous/Aera_Milspec
cloaking_device (Aera)
upgrades/Passenger_Quarters
passenger_quarters_01–04
2.3 How to Read a Component
Example: quadshield01
    • File ID: quadshield01
    • Category: Standard Quad Shields
    • Price: 500 credits
    • Mass: 1 ton
    • Volume: 4 m³
    • Description: "Originally designed by General Physics over a century ago…"
2.4 Shield Families (Quad Shields)
The script shield_gen.py documents two product lines:
Line
Models
Power Levels
Description Style
GP (General Purpose)
gp-100, 122, 135, 198, 204, 303, 306, 401, 411, 499, 507
75–1000
Basic, widely produced
GPX (premium)
gpx-1 … gpx-5
1200–2000
More expensive, consistent quality
Index mapping (quadshieldNN → model):
    • quadshield01–10 → GP models (index 0–9)
    • quadshield11–15 → GPX models (index 10–14)
2.5 Using the Script (User)
bash
Copy
Download
python shield_gen.py
Input: master_component_list.json
Output: new.json (same data, but quadshield* descriptions replaced with lore text)
What it does:
    1. Loads the JSON array.
    2. Iterates all components.
    3. For quadshield* entries: computes index = int(name[10:]) - 1.
    4. If index < 10: prepends GP description + GP model description.
    5. Else: prepends GPX description + GPX model description.
    6. Writes enriched list to new.json (UTF-8, indented).

3. Developer Documentation
3.1 Architecture
text
Copy
Download
master_component_list.json
        │
        ▼
shield_gen.py
  ├── hardcoded GP/GPX metadata (models, power, descriptions)
  ├── loads JSON
  ├── enriches quadshield* entries
  └── writes new.json
        │
        ▼
new.json  →  game data pipeline (units.csv references component IDs)
3.2 Script Breakdown
Constants:
python
Copy
Download
gp_models  = [100,122,135,198,204,303,306,401,411,499,507]
gpx_models = [1,2,3,4,5]
gp_power   = [75,150,300,400,500,600,700,800,900,1000]
gpx_power  = [1200,1400,1600,1800,2000]
Descriptions:
    • gp_description / gpx_description: shared intro per product line.
    • gp_model_description[]: 11 entries (one per GP model).
    • gpx_model_description[]: 5 entries (one per GPX model).
Main loop:
python
Copy
Download
with open('master_component_list.json') as f:
    components = json.loads(f.read())
    for component in components:
        if component['file'].startswith('quadshield'):
            index = int(component['file'][10:]) - 1
            if index < 10:
                component['description'] = gp_description + gp_model_description[index]
            else:
                component['description'] = gpx_description + gpx_model_description[index-10]
with open('new.json', 'w') as f:
    json.dump(components, f, ensure_ascii=False, indent=4)
Index logic:
    • file[10:] strips "quadshield" (10 chars) → "01" … "15".
    • int(...) - 1 → 0-based index.
    • < 10 → GP; >= 10 → GPX with index - 10.
3.3 Data Schema Reference
Field
Type (JSON)
Notes
file
string
Unique ID; used by ships/units
categoryname
string
Slash-separated path
price
string (numeric)
Parse as int
mass
string (numeric)
Parse as float
volume
string (numeric)
Parse as float
description
string
May start with @image@
Recommended validation:
    • file unique per category.
    • price, mass, volume numeric-parseable.
    • description icon path exists in upgrades/ or cargo/ or weapons/.
3.4 Extension Points
Add a new component manually:
    1. Append object to master_component_list.json with all six fields.
    2. Ensure file is unique.
    3. Use existing image path in description or omit @...@.
Add a new shield line (e.g. "GPZ"):
    1. Extend shield_gen.py with new constants (gpz_models, gpz_description, …).
    2. Extend index logic (e.g. quadshield16+ → GPZ).
    3. Re-run script.
Generalize enrichment:
Replace the if component['file'].startswith('quadshield') block with a mapping table:
python
Copy
Download
ENRICH = {
    "quadshield": (gp_description, gp_model_description, gpx_description, gpx_model_description),
    # add more families here
}
3.5 Known Issues / Observations
    • Typo in category: upgrades/DEPRICATED (should be DEPRECATED) – keep as-is for compatibility.
    • Duplicate cloaking_device: appears twice (Experimental and Aera_Milspec) with different prices/volumes.
    • String-encoded numerics: price, mass, volume are strings; consumers must cast.
    • Icon prefix: @path@text convention must be parsed by the engine.
    • new.json overwrite: script always writes new.json; no backup, no merge.
    • GP/GPX index assumption: script assumes quadshield01–10 = GP, 11–15 = GPX. If new models are inserted, indices shift and descriptions mismatch.
    • shield_gen.py does not validate that quadshield entries exist or match expected count.
3.6 Recommended Improvements
    1. Validation pass: check numeric fields, unique IDs, existing icon paths.
    2. Idempotency: avoid re-prefixing already-enriched descriptions (check for existing prefix).
    3. Config-driven mapping: move GP/GPX metadata to a separate JSON.
    4. CLI arguments: --input, --output, --family.
    5. Logging: report enriched/skipped counts.
    6. Schema version: add "schema_version" field for future migrations.

4. Summary
Aspect
Key Statement
Purpose
Master component database + quad-shield description enricher
Data
200+ components across weapons, shields, reactors, armor, sensors, etc.
Script
shield_gen.py maps quadshield01–15 to GP/GPX lore descriptions
Output
new.json with enriched descriptions
Conventions
@image@ prefix for icons; string-encoded numerics
Extension
Add entries to JSON; extend script constants for new shield lines
Caveats
Typo category, duplicate ID, index-shift risk, no validation



