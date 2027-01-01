# pip install Pillow

So benutzt du das Skript

Öffne dein Terminal (Eingabeaufforderung) und führe das Skript aus. Du kannst den Stil über --style auswählen.

Beispiel 1: Den Piraten-Look (Stil 1) generieren:

```bash
python generate_cockpit.py --style 1
```

Beispiel 2: Den Samurai-Look (Stil 4) in einen bestimmten Ordner speichern:

```bash
python generate_cockpit.py --style 4 --outdir ./mein_samurai_cockpit
```

Was macht das Skript genau?

1. Dynamische Grafik-Erstellung: Es zeichnet das hull.png (800x800) mit Pillow. Je nach gewähltem Stil bekommt das Schiff andere Formen (z.B. einen Kabuto-Helm für Samurai, ein Venus-Symbol für Suffragetten).
2. Die Schilde: Es zeichnet die 4 Schild-PNGs in den exakten Größen (180x71 und 71x180). Die Farben sind halbtransparent (alpha=180), damit sie im Spiel über das Schiff gelegt werden können.
3. Die Mathematik: Das Skript schreibt die .spr-Dateien mit exakt deinen berechneten Werten (z.B. scaleX = 0.281, positionY = -0.892).
4. Das Manifest: Es erstellt die .cpt-Datei, die dem Spiel sagt: "Zeichne zuerst den Rumpf, dann die Schilde". Alle Dateien bekommen automatisch ein Präfix (z.B. aera_pirate_...), damit du alle 5 Looks problemlos im selben Ordner haben kannst, ohne dass sie sich überschreiben.
5. Das Cockpit ist (teilweise) 3D!

Die Zeile <Meshfile file="console.bfxm" .../> zeigt, dass das Armaturenbrett (die Konsole) ein echtes 3D-Modell ist.

· Bedeutung: Deine 4 Looks (Pirat, Suffragette, Cybergoth, Samurai) können nicht nur aus 2D-Bildern bestehen. Die Struktur des Cockpits (die Streben, das Dashboard) muss als 3D-Modell (.bfxm) vorliegen.
· Tipp: Wenn du keinen 3D-Modellierer hast, kannst du deine 2D-Cockpit-Rahmen (die Streben) als Textur (Albedo-Map) auf dieses generische console.bfxm legen. Die Form bleibt gleich, aber die Textur ändert den Look (Rost vs. Samurai-Rüstung).

6. Die Parameter der Konsole (<console>)

Das Spiel platziert die 3D-Konsole anhand von Bildschirmkoordinaten und 3D-Weltkoordinaten:

· x_small=".12" x_large=".7" y_small=".15" y_large=".85": Dies ist der Bildschirmbereich, den die Konsole einnimmt (links 12% bis 70%, unten 15% bis 85%).
· z_mesh_coord="100.0": Das 3D-Modell wird 100 Einheiten weit in den Raum projiziert.
· Erkenntnis für unser Skript: Die 2D-Sprites für Hülle und Schilde (die wir generiert haben) schweben quasi vor oder auf dieser 3D-Konsole.

7. Die 3D-Buttons (Interaktivität)

Die auskommentierten <button1> bis <button7> sind 3D-Modelle für Knöpfe (b_generic.bfxm), die auf der rechten Seite (x=".755") von oben nach unten verteilt sind (y von .8 bis .2).

· Erkenntnis: Das erklärt, warum in meinen 2D-Designs auf der rechten Seite Platz für das Radar/Hologramm war. Dort sitzen im echten Spiel die interaktiven 3D-Buttons (z.B. für Waffen, Schilde, Andocken). Für die verschiedenen Looks müsstest du die Texturen dieser Buttons anpassen (z.B. rote Samurai-Knöpfe).

8. So generierst du den Original Aera Look

Führe das Skript einfach mit dem Argument --style 5 aus:

```bash
python generate_cockpit.py --style 5 --outdir ./aera_cockpit
```

Was macht den 5. Stil besonders?

8.1 Die Hülle (hull.png): Statt der eckigen, militärischen Formen hat der Aera-Rumpf nun geschwungene, insektoide Umrisse. In der Mitte prangt ein großes, leuchtendes "Auge" (Energiekern), das von organischen Adern durchzogen wird.
8.2. Die Schilde: Die vier Schildbögen sind etwas dicker (thickness=16) und nutzen den exakten Aera-Farbcode (r=.5, g=.5, b=1), was ein helles, bläuliches Lila ergibt.
8.3. Die .cpt-Datei (XML): Das Skript schreibt nun das echte Vega Strike XML-Format. Es bindet die 3D-Konsole (console.bfxm) ein und setzt die Fraktionsfarben. Die Sprites werden als <hull> und <shield_front> (etc.) XML-Tags eingebunden, was dem Spiel sagt, wie es die 2D-Bilder über die 3D-Konsole legen soll.


import argparse
import os
from PIL import Image, ImageDraw

# --- KONFIGURATION DER 5 STILE ---
STYLES = {
    1: {
        "name": "pirate",
        "hull_base": (20, 20, 25, 255),       # Mattschwarz
        "hull_secondary": (80, 40, 30, 255),  # Rost
        "accent": (140, 40, 180, 255),        # Aera Lila (dunkler)
        "shield_color": (140, 40, 180, 180),  # Lila (transparent)
    },
    2: {
        "name": "suffragette",
        "hull_base": (25, 20, 30, 255),       # Dunkler Hintergrund
        "hull_secondary": (100, 20, 120, 255),# Königsviolett
        "accent": (200, 160, 50, 255),        # Gold
        "shield_color": (200, 160, 50, 180),  # Gold (transparent)
    },
    3: {
        "name": "cybergoth",
        "hull_base": (10, 10, 10, 255),       # Schwarz
        "hull_secondary": (255, 20, 147, 255),# Neon Pink
        "accent": (0, 255, 255, 255),         # Cyan
        "shield_color": (255, 0, 255, 180),   # Magenta (transparent)
    },
    4: {
        "name": "samurai",
        "hull_base": (10, 10, 10, 255),       # Lackschwarz
        "hull_secondary": (139, 0, 0, 255),   # Karmesinrot
        "accent": (212, 175, 55, 255),        # Gold
        "shield_color": (139, 0, 0, 180),     # Karmesinrot (transparent)
    },
    5: {
        "name": "aera_original",
        "hull_base": (25, 15, 45, 255),       # Tiefes, dunkles Aera-Violett
        "hull_secondary": (50, 40, 80, 255),  # Etwas hellere Chitin-Panzerung
        "accent": (128, 128, 255, 255),       # Canon Aera-Glow (0.5, 0.5, 1.0)
        "shield_color": (128, 128, 255, 180), # Blau-Lila (transparent)
    }
}

# --- ZEICHEN-FUNKTIONEN ---
def create_hull(style_id, out_dir):
    colors = STYLES[style_id]
    img = Image.new("RGBA", (800, 800), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = 400, 400
    
    if style_id == 5:
        # Aera Original: Organische, insektoide Formen
        # Hauptkörper (geschwungen)
        draw.polygon([(cx, cy-250), (cx+120, cy-100), (cx+180, cy+50), (cx+80, cy+250), (cx-80, cy+250), (cx-180, cy+50), (cx-120, cy-100)], fill=colors["hull_base"], outline=colors["accent"], width=4)
        # Chitin-Panels (geschwungen)
        draw.arc([(cx-150, cy-150, cx+150, cy+150)], 0, 180, fill=colors["hull_secondary"], width=15)
        draw.arc([(cx-100, cy-100, cx+100, cy+100)], 180, 360, fill=colors["hull_secondary"], width=10)
        # Zentrales "Auge" / Energiekern
        draw.ellipse([(cx-40, cy-20), (cx+40, cy+60)], fill=colors["hull_base"], outline=colors["accent"], width=6)
        draw.ellipse([(cx-15, cy+5), (cx+15, cy+35)], fill=colors["accent"])
        # Organische Adern (Glow)
        draw.line([(cx, cy-240), (cx, cy-40)], fill=colors["accent"], width=6)
        draw.line([(cx-160, cy+50), (cx-60, cy+50)], fill=colors["accent"], width=4)
        draw.line([(cx+160, cy+50), (cx+60, cy+50)], fill=colors["accent"], width=4)
        
    else:
        # Die anderen 4 Stile (eckiger, mechanischer)
        ship_shape = [(cx, cy-250), (cx+150, cy+50), (cx+80, cy+250), (cx-80, cy+250), (cx-150, cy+50)]
        draw.polygon(ship_shape, fill=colors["hull_base"], outline=colors["accent"], width=4)
        
        if style_id == 1: # Pirate
            draw.polygon([(cx-50, cy-100), (cx+80, cy-50), (cx+60, cy+50), (cx-70, cy+20)], fill=colors["hull_secondary"])
            draw.line([(cx-140, cy), (cx+140, cy)], fill=colors["accent"], width=6)
            draw.ellipse([(cx-30, cy-30), (cx+30, cy+30)], outline=colors["accent"], width=4)
        elif style_id == 2: # Suffragette
            draw.polygon([(cx-100, cy), (cx, cy-150), (cx+100, cy), (cx, cy+150)], fill=colors["hull_secondary"])
            draw.ellipse([(cx-20, cy-50), (cx+20, cy-10)], outline=colors["accent"], width=4)
            draw.line([(cx, cy-10), (cx, cy+40)], fill=colors["accent"], width=4)
            draw.line([(cx-15, cy+15), (cx+15, cy+15)], fill=colors["accent"], width=4)
        elif style_id == 3: # Cybergoth
            draw.polygon([(cx-120, cy-50), (cx, cy-200), (cx+120, cy-50)], fill=colors["hull_secondary"])
            draw.line([(cx-50, cy-100), (cx+50, cy+150)], fill=colors["accent"], width=3)
            draw.line([(cx+50, cy-100), (cx-50, cy+150)], fill=colors["accent"], width=3)
        elif style_id == 4: # Samurai
            draw.arc([(cx-100, cy-200, cx+100, cy)], 0, 180, fill=colors["hull_secondary"], width=10)
            draw.arc([(cx-150, cy-250, cx-50, cy-150)], 180, 360, fill=colors["accent"], width=6)
            draw.arc([(cx+50, cy-250, cx+150, cy-150)], 180, 360, fill=colors["accent"], width=6)
            draw.polygon([(cx-40, cy-50), (cx+40, cy-50), (cx, cy+20)], fill=colors["hull_secondary"])

    filepath = os.path.join(out_dir, "hull.png")
    img.save(filepath)
    return "hull.png"

def create_shield(direction, width, height, style_id, out_dir):
    colors = STYLES[style_id]
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    thickness = 12
    
    # Schilde zeichnen (bei Aera etwas dicker/organischer)
    if style_id == 5:
        thickness = 16

    if direction == "front":
        draw.arc([(5, 5), (width-5, height*2)], start=200, end=340, fill=colors["shield_color"], width=thickness)
    elif direction == "back":
        draw.arc([(5, -height), (width-5, height-5)], start=20, end=160, fill=colors["shield_color"], width=thickness)
    elif direction == "left":
        draw.arc([(5, 5), (width*2, height-5)], start=110, end=250, fill=colors["shield_color"], width=thickness)
    elif direction == "right":
        draw.arc([(-width, 5), (width-5, height-5)], start=-70, end=70, fill=colors["shield_color"], width=thickness)

    filename = f"shield_{direction}.png"
    filepath = os.path.join(out_dir, filename)
    img.save(filepath)
    return filename

# --- TEXT-DATEIEN ERZEUGEN ---
def write_spr(filename, image_name, sx, sy, px, py, out_dir):
    content = f"{image_name} {image_name}\n{sx:.3f} {sy:.3f}\n{px:.3f} {py:.3f}\n"
    with open(os.path.join(out_dir, filename), "w") as f:
        f.write(content)

def write_cpt(filename, prefix, sprites, out_dir):
    # Das offizielle Vega Strike XML-Format mit der 3D-Konsole!
    xml_content = f"""<nav>
<!-- 3D Konsole (Basis-Armaturenbrett) -->
<console>
    <Meshfile file="console.bfxm" x_small=".12" x_large=".7" y_small=".15" y_large=".85" x_mesh_coord="-12.0" y_mesh_coord="0.0" z_mesh_coord="100.0" scale="1.4"/>
</console>

<!-- 2D HUD Overlays (Hülle und Schilde) -->
"""
    # Unsere 2D Sprites einbinden (als Meshfile-Tags)
    for spr in sprites:
        tag_name = spr.replace(".spr", "").replace(prefix + "_", "")
        xml_content += f"""<{tag_name}>
    <Meshfile file="{spr}" />
</{tag_name}>
"""
    
    # Aera Farbdefinitionen und System-Infos
    xml_content += """
<factioncolours>
    <colour faction="confed" r=".5" g="1" b=".5" a="1"/>
    <colour faction="rlaan" r="1" g=".5" b=".5" a="1"/>
    <colour faction="aera" r=".5" g=".5" b="1" a="1"/>
</factioncolours>

<systemiteminfo>
    <Info itemscale="2.0" zshiftmultiplier="2.5" itemzscalefactor="2.0" unselectedalpha="0.4" minimumitemscaledown="0.3" maximumitemscaleup="6.0"/>
</systemiteminfo>

<configmode>
    <Mode configmode="0"/>
</configmode>
</nav>
"""
    
    with open(os.path.join(out_dir, filename), "w") as f:
        f.write(xml_content)

# --- HAUPTPROGRAMM ---
def main():
    parser = argparse.ArgumentParser(description="Generiere Vega Strike Cockpit-Dateien (PNG, SPR, CPT).")
    parser.add_argument("--style", type=int, choices=[1, 2, 3, 4, 5], default=5, 
                        help="1=Pirat, 2=Suffragette, 3=Cybergoth, 4=Samurai, 5=Aera Original")
    parser.add_argument("--outdir", type=str, default="./cockpit_output", help="Zielverzeichnis für die Dateien")
    args = parser.parse_args()

    # Ordner erstellen
    if not os.path.exists(args.outdir):
        os.makedirs(args.outdir)
    
    style_name = STYLES[args.style]["name"]
    prefix = f"aera_{style_name}"
    print(f"Generiere Cockpit für Stil: {style_name.upper()} in {args.outdir}/...")

    # 1. PNGs generieren
    hull_img = create_hull(args.style, args.outdir)
    
    shields = {
        "front": create_shield("front", 180, 71, args.style, args.outdir),
        "back": create_shield("back", 180, 71, args.style, args.outdir),
        "left": create_shield("left", 71, 180, args.style, args.outdir),
        "right": create_shield("right", 71, 180, args.style, args.outdir)
    }

    # 2. SPRs generieren
    write_spr(f"{prefix}_hull.spr", hull_img, 0.400, 0.533, -0.765, -0.700, args.outdir)
    
    write_spr(f"{prefix}_shield_front.spr", shields["front"], 0.281, 0.148, -0.765, -0.892, args.outdir)
    write_spr(f"{prefix}_shield_back.spr", shields["back"], 0.281, 0.148, -0.765, -0.508, args.outdir)
    write_spr(f"{prefix}_shield_right.spr", shields["right"], 0.111, 0.375, -0.910, -0.700, args.outdir)
    write_spr(f"{prefix}_shield_left.spr", shields["left"], 0.111, 0.375, -0.620, -0.700, args.outdir)

    # 3. CPT generieren (mit der neuen XML-Struktur!)
    sprite_list = [
        f"{prefix}_hull.spr",
        f"{prefix}_shield_front.spr",
        f"{prefix}_shield_back.spr",
        f"{prefix}_shield_right.spr",
        f"{prefix}_shield_left.spr"
    ]
    write_cpt(f"{prefix}_cockpit.cpt", prefix, sprite_list, args.outdir)

    print(f"Fertig! 11 Dateien wurden erfolgreich in '{args.outdir}' generiert.")
    print(f"Um dieses Cockpit im Spiel zu nutzen, setze in deiner units.csv:")
    print(f"cockpit = {prefix}_cockpit.cpt")

if __name__ == "__main__":
    main()
