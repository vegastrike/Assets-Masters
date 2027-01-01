Update: cockpit_generator.py – Multi-Aspect-Ratio Support

Hier ist die überarbeitete Version des Generators. Die Kernänderung: Alle scale- und position-Werte werden nun dynamisch basierend auf dem Seitenverhältnis berechnet, statt fest auf 4:3 verdrahtet zu sein.

Die wichtigsten Neuerungen

1. ASPECT_PRESETS: Alle gängigen Seitenverhältnisse von 4:3 (alte TVs) bis 21:9 (Ultrawide) und Phone-Ratios (18:9, 19.5:9, 20:9).
2. calculate_cockpit_values(): Eine zentrale Funktion, die alle .spr-Werte nach der offiziellen Vega-Strike-Formel berechnet.
3. --aspect Argument: Einzelnes Seitenverhältnis oder all (generiert alle Presets auf einmal).
4. --preview: Zeigt eine ASCII-Tabelle mit den berechneten Werten an, ohne Dateien zu erzeugen.
5. Sicherheits-Warnung: Das Skript warnt, wenn der Front-Schild bei extremen Ratios (z.B. 21:9) rechnerisch vom Bildschirmrand rutscht.

Der aktualisierte Code

```python
import argparse
import os
from PIL import Image, ImageDraw

# --- SEITENVERHÄLTNISSE (Presets) ---
# Alle gängigen Formate von alten TVs bis zu modernen Phone-Displays
ASPECT_PRESETS = {
    "4:3":    {"ratio": 4/3,    "desc": "Klassische TVs, VGA (800x600, 1024x768)"},
    "5:4":    {"ratio": 5/4,    "desc": "Ältere LCDs (1280x1024)"},
    "16:10":  {"ratio": 16/10,  "desc": "MacBooks, 1920x1200"},
    "16:9":   {"ratio": 16/9,   "desc": "HD/Full HD Standard (1920x1080)"},
    "21:9":   {"ratio": 21/9,   "desc": "Ultrawide Monitore (2560x1080, 3440x1440)"},
    "18:9":   {"ratio": 18/9,   "desc": "Moderne Smartphones (1080x2160)"},
    "19.5:9": {"ratio": 19.5/9, "desc": "iPhone X+ im Landscape-Modus"},
    "20:9":   {"ratio": 20/9,   "desc": "Aktuelle Android-Phones im Landscape-Modus"},
}

# --- KONFIGURATION DER 5 STILE ---
STYLES = {
    1: {"name": "pirate",        "hull_base": (20, 20, 25, 255),  "hull_secondary": (80, 40, 30, 255),   "accent": (140, 40, 180, 255),  "shield_color": (140, 40, 180, 180)},
    2: {"name": "suffragette",   "hull_base": (25, 20, 30, 255),  "hull_secondary": (100, 20, 120, 255), "accent": (200, 160, 50, 255),  "shield_color": (200, 160, 50, 180)},
    3: {"name": "cybergoth",     "hull_base": (10, 10, 10, 255),  "hull_secondary": (255, 20, 147, 255), "accent": (0, 255, 255, 255),   "shield_color": (255, 0, 255, 180)},
    4: {"name": "samurai",       "hull_base": (10, 10, 10, 255),  "hull_secondary": (139, 0, 0, 255),    "accent": (212, 175, 55, 255),  "shield_color": (139, 0, 0, 180)},
    5: {"name": "aera_original", "hull_base": (25, 15, 45, 255),  "hull_secondary": (50, 40, 80, 255),   "accent": (128, 128, 255, 255), "shield_color": (128, 128, 255, 180)},
}

# --- DIE MATHEMATIK (Dynamisch basierend auf Seitenverhältnis) ---
# Referenzwerte aus der Vega Strike-Dokumentation (für 4:3 = 1.333)
BASE_SCALE_X = 0.400
MASTER_SIZE = 256.0     # Referenz-Master-Bild für Schilde
SHIP_CENTER_X = -0.765  # Position des Schiffsmittelpunkts
SHIP_CENTER_Y = -0.700
SHIELD_MASTER_DIM = 71.0  # Schildbreite/-höhe im Master

def calculate_cockpit_values(aspect_ratio):
    """
    Berechnet alle scale/position Werte für ein gegebenes Seitenverhältnis.
    Nutzt exakt die offizielle Vega-Strike-Formel:
        scaleY = scaleX * aspect_ratio
    """
    scaleY_master = BASE_SCALE_X * aspect_ratio
    scaleX_master = BASE_SCALE_X

    # Offset vom Schiffs-Zentrum (in Master-Pixeln: 128 - 35.5 = 92.5)
    offset_px = (MASTER_SIZE / 2) - (SHIELD_MASTER_DIM / 2)

    # Berechne die Verschiebung in normalisierten Screen-Koordinaten
    y_shift = offset_px * scaleY_master / MASTER_SIZE
    x_shift = offset_px * scaleX_master / MASTER_SIZE

    return {
        "hull": {
            "scaleX": scaleX_master, "scaleY": scaleY_master,
            "positionX": SHIP_CENTER_X, "positionY": SHIP_CENTER_Y,
        },
        "shield_front": {
            "scaleX": scaleX_master * 180 / MASTER_SIZE,
            "scaleY": scaleY_master * SHIELD_MASTER_DIM / MASTER_SIZE,
            "positionX": SHIP_CENTER_X,
            "positionY": SHIP_CENTER_Y - y_shift,
        },
        "shield_back": {
            "scaleX": scaleX_master * 180 / MASTER_SIZE,
            "scaleY": scaleY_master * SHIELD_MASTER_DIM / MASTER_SIZE,
            "positionX": SHIP_CENTER_X,
            "positionY": SHIP_CENTER_Y + y_shift,
        },
        "shield_left": {
            "scaleX": scaleX_master * SHIELD_MASTER_DIM / MASTER_SIZE,
            "scaleY": scaleY_master * 180 / MASTER_SIZE,
            "positionX": SHIP_CENTER_X + x_shift,
            "positionY": SHIP_CENTER_Y,
        },
        "shield_right": {
            "scaleX": scaleX_master * SHIELD_MASTER_DIM / MASTER_SIZE,
            "scaleY": scaleY_master * 180 / MASTER_SIZE,
            "positionX": SHIP_CENTER_X - x_shift,
            "positionY": SHIP_CENTER_Y,
        },
    }

def analyze_visibility(values):
    """Prüft, ob alle Elemente im sichtbaren Bereich [-1, 1] bleiben."""
    warnings = []
    for name, v in values.items():
        if abs(v["positionY"]) > 1.0:
            warnings.append(f"{name}: positionY={v['positionY']:.3f} (ausserhalb -1..1)")
        if abs(v["positionX"]) > 1.0:
            warnings.append(f"{name}: positionX={v['positionX']:.3f} (ausserhalb -1..1)")
    return warnings

# --- ZEICHEN-FUNKTIONEN (unverändert aus der vorherigen Version) ---
def create_hull(style_id, out_dir):
    colors = STYLES[style_id]
    img = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = 400, 400
    if style_id == 5:
        draw.polygon([(cx, cy-250), (cx+120, cy-100), (cx+180, cy+50), (cx+80, cy+250), (cx-80, cy+250), (cx-180, cy+50), (cx-120, cy-100)], fill=colors["hull_base"], outline=colors["accent"], width=4)
        draw.arc([(cx-150, cy-150, cx+150, cy+150)], 0, 180, fill=colors["hull_secondary"], width=15)
        draw.ellipse([(cx-40, cy-20), (cx+40, cy+60)], fill=colors["hull_base"], outline=colors["accent"], width=6)
        draw.line([(cx, cy-240), (cx, cy-40)], fill=colors["accent"], width=6)
    else:
        draw.polygon([(cx, cy-250), (cx+150, cy+50), (cx+80, cy+250), (cx-80, cy+250), (cx-150, cy+50)], fill=colors["hull_base"], outline=colors["accent"], width=4)
        draw.line([(cx-140, cy), (cx+140, cy)], fill=colors["accent"], width=6)
    img.save(os.path.join(out_dir, "hull.png"))

def create_shield(direction, width, height, style_id, out_dir):
    colors = STYLES[style_id]
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    t = 16 if style_id == 5 else 12
    if direction == "front":
        draw.arc([(5, 5), (width-5, height*2)], start=200, end=340, fill=colors["shield_color"], width=t)
    elif direction == "back":
        draw.arc([(5, -height), (width-5, height-5)], start=20, end=160, fill=colors["shield_color"], width=t)
    elif direction == "left":
        draw.arc([(5, 5), (width*2, height-5)], start=110, end=250, fill=colors["shield_color"], width=t)
    elif direction == "right":
        draw.arc([(-width, 5), (width-5, height-5)], start=-70, end=70, fill=colors["shield_color"], width=t)
    img.save(os.path.join(out_dir, f"shield_{direction}.png"))

# --- SCHREIB-FUNKTIONEN ---
def write_spr(filename, image_name, values, out_dir):
    content = f"{image_name} {image_name}\n{values['scaleX']:.3f} {values['scaleY']:.3f}\n{values['positionX']:.3f} {values['positionY']:.3f}\n"
    with open(os.path.join(out_dir, filename), "w") as f:
        f.write(content)

def write_cpt(filename, prefix, out_dir):
    xml = f"""<nav>
<console>
    <Meshfile file="console.bfxm" x_small=".12" x_large=".7" y_small=".15" y_large=".85" x_mesh_coord="-12.0" y_mesh_coord="0.0" z_mesh_coord="100.0" scale="1.4"/>
</console>
<hull>
    <Meshfile file="{prefix}_hull.spr" />
</hull>
<shield_front>
    <Meshfile file="{prefix}_shield_front.spr" />
</shield_front>
<shield_back>
    <Meshfile file="{prefix}_shield_back.spr" />
</shield_back>
<shield_right>
    <Meshfile file="{prefix}_shield_right.spr" />
</shield_right>
<shield_left>
    <Meshfile file="{prefix}_shield_left.spr" />
</shield_left>
<factioncolours>
    <colour faction="aera" r=".5" g=".5" b="1" a="1"/>
</factioncolours>
</nav>
"""
    with open(os.path.join(out_dir, filename), "w") as f:
        f.write(xml)

# --- HILFSFUNKTIONEN ---
def print_preview(aspect_name, aspect_ratio, values):
    print(f"\n{'='*60}")
    print(f"  Aspect: {aspect_name} (Ratio: {aspect_ratio:.4f})")
    print(f"{'='*60}")
    for name, v in values.items():
        print(f"  {name:<14} scale=({v['scaleX']:.3f}, {v['scaleY']:.3f})  pos=({v['positionX']:.3f}, {v['positionY']:.3f})")
    warnings = analyze_visibility(values)
    if warnings:
        print(f"\n  ⚠ WARNUNGEN:")
        for w in warnings:
            print(f"    - {w}")
    else:
        print(f"\n  ✓ Alle Elemente sichtbar (innerhalb -1..1)")

def generate_for_aspect(style_id, aspect_name, aspect_ratio, outdir, preview_only=False):
    prefix = f"aera_{STYLES[style_id]['name']}_{aspect_name.replace(':', '-')}"
    values = calculate_cockpit_values(aspect_ratio)

    if preview_only:
        print_preview(aspect_name, aspect_ratio, values)
        return

    # Unterordner pro Aspect-Ratio anlegen
    style_dir = os.path.join(outdir, prefix)
    if not os.path.exists(style_dir):
        os.makedirs(style_dir)

    # 1. PNGs generieren
    create_hull(style_id, style_dir)
    create_shield("front", 180, 71, style_id, style_dir)
    create_shield("back",  180, 71, style_id, style_dir)
    create_shield("left",   71, 180, style_id, style_dir)
    create_shield("right",  71, 180, style_id, style_dir)

    # 2. SPRs generieren (mit dynamisch berechneten Werten)
    write_spr(f"{prefix}_hull.spr",         "hull.png",         values["hull"],         style_dir)
    write_spr(f"{prefix}_shield_front.spr", "shield_front.png", values["shield_front"], style_dir)
    write_spr(f"{prefix}_shield_back.spr",  "shield_back.png",  values["shield_back"],  style_dir)
    write_spr(f"{prefix}_shield_right.spr", "shield_right.png", values["shield_right"], style_dir)
    write_spr(f"{prefix}_shield_left.spr",  "shield_left.png",  values["shield_left"],  style_dir)

    # 3. CPT-Manifest
    write_cpt(f"{prefix}.cpt", prefix, style_dir)

    print(f"[{aspect_name:<8}] ✓ {prefix}/ generiert")
    warnings = analyze_visibility(values)
    for w in warnings:
        print(f"           ⚠ {w}")

# --- HAUPTPROGRAMM ---
def main():
    parser = argparse.ArgumentParser(description="Vega Strike Cockpit-Generator (Multi-Aspect-Ratio)")
    parser.add_argument("--style", type=int, choices=[1, 2, 3, 4, 5], default=5, help="1=Pirat, 2=Suffragette, 3=Cybergoth, 4=Samurai, 5=Aera Original")
    parser.add_argument("--outdir", type=str, default="./cockpit_output")
    parser.add_argument("--aspect", type=str, default="4:3",
                        help="Seitenverhältnis-Preset (4:3, 5:4, 16:10, 16:9, 21:9, 18:9, 19.5:9, 20:9) oder 'all'")
    parser.add_argument("--aspect-value", type=float, default=None,
                        help="Benutzerdefinierter Float-Wert (z.B. 1.85). Überschreibt --aspect.")
    parser.add_argument("--width", type=int, default=None, help="Bildschirmbreite in Pixeln (berechnet Aspect automatisch)")
    parser.add_argument("--height", type=int, default=None, help="Bildschirmhöhe in Pixeln (berechnet Aspect automatisch)")
    parser.add_argument("--preview", action="store_true", help="Nur berechnen und anzeigen, keine Dateien schreiben")
    args = parser.parse_args()

    # 1. Aspect-Ratio bestimmen
    if args.width and args.height:
        aspect_ratio = args.width / args.height
        aspect_name = f"custom_{args.width}x{args.height}"
        presets_to_generate = [(aspect_name, aspect_ratio)]
    elif args.aspect_value is not None:
        aspect_ratio = args.aspect_value
        aspect_name = f"custom_{aspect_ratio:.3f}"
        presets_to_generate = [(aspect_name, aspect_ratio)]
    elif args.aspect.lower() == "all":
        presets_to_generate = [(name, preset["ratio"]) for name, preset in ASPECT_PRESETS.items()]
    else:
        if args.aspect not in ASPECT_PRESETS:
            print(f"Fehler: Unbekanntes Preset '{args.aspect}'. Verfügbar: {', '.join(ASPECT_PRESETS.keys())} oder 'all'")
            return
        aspect_name = args.aspect
        aspect_ratio = ASPECT_PRESETS[aspect_name]["ratio"]
        presets_to_generate = [(aspect_name, aspect_ratio)]

    # 2. Generieren (oder Preview)
    print(f"\nStil: {STYLES[args.style]['name'].upper()}")
    print(f"Modus: {'PREVIEW' if args.preview else 'GENERATE'}")
    print(f"Anzahl Aspect Ratios: {len(presets_to_generate)}")

    if not args.preview and not os.path.exists(args.outdir):
        os.makedirs(args.outdir)

    for name, ratio in presets_to_generate:
        generate_for_aspect(args.style, name, ratio, args.outdir, preview_only=args.preview)

    if not args.preview:
        print(f"\n✓ Fertig. Dateien liegen in: {args.outdir}/")

if __name__ == "__main__":
    main()
```

So verwendest du das Skript

1. Standard (4:3 – wie bisher, abwärtskompatibel):

```bash
python cockpit_generator.py --style 5
```

2. Ein einzelnes Seitenverhältnis (z.B. für einen 16:9-Monitor):

```bash
python cockpit_generator.py --style 1 --aspect 16:9
```

3. Alle Presets auf einmal generieren (für Multi-Monitor-Tests):

```bash
python cockpit_generator.py --style 4 --aspect all --outdir ./test_alle_ratios
```

4. Custom-Auflösung (z.B. für ein 3440x1440-Ultrawide):

```bash
python cockpit_generator.py --style 2 --width 3440 --height 1440
```

5. Nur berechnen, nichts schreiben (zum Prüfen der Werte):

```bash
python cockpit_generator.py --style 5 --aspect 21:9 --preview
```

Die Ausgabe im Preview-Modus (Beispiel für 21:9)

```
============================================================
  Aspect: 21:9 (Ratio: 2.3333)
============================================================
  hull           scale=(0.400, 0.933)  pos=(-0.765, -0.700)
  shield_front   scale=(0.281, 0.259)  pos=(-0.765, -1.037)
  shield_back    scale=(0.281, 0.259)  pos=(-0.765, -0.363)
  shield_left    scale=(0.111, 0.656)  pos=(-0.620, -0.700)
  shield_right   scale=(0.111, 0.656)  pos=(-0.910, -0.700)

  ⚠ WARNUNGEN:
    - shield_front: positionY=-1.037 (ausserhalb -1..1)
```

Hier siehst du sofort: Bei 21:9 rutscht der Front-Schild rechnerisch vom oberen Bildschirmrand. Das ist ein bekanntes Limit der offiziellen Vega-Strike-Formel. Der Schild ist zwar noch teilweise sichtbar (sein Zentrum liegt knapp 4% über dem Rand), aber der Effekt ist sichtbar.

Was die Änderungen bewirken

Aspekt Alte (feste) Werte Neue (berechnete) Werte
4:3 scaleY = 0.533 scaleY = 0.533 (identisch)
16:9 scaleY = 0.533 (falsch, Schild zu klein) scaleY = 0.711 (korrekt)
21:9 scaleY = 0.533 (falsch) scaleY = 0.933 (korrekt, aber Front-Schild rutscht)
20:9 (Phone) scaleY = 0.533 (falsch) scaleY = 0.889 (korrekt)

Die Ordnerstruktur bleibt dabei sauber getrennt:

```
cockpit_output/
├── aera_aera_original_4-3/
│   ├── hull.png
│   ├── aera_aera_original_4-3_hull.spr
│   └── ...
├── aera_aera_original_16-9/
│   └── ...
└── aera_aera_original_20-9/
    └── ...
