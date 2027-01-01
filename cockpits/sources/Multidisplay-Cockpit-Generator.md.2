Handbuch: Vega Strike Cockpit-Generator (Multi-Aspect-Ratio)
1. Zweck
Das Skript cockpit-generator-multidsplay.py erzeugt Cockpit-Grafiken und Steuerdateien für Vega Strike – für beliebige Bildschirm-Seitenverhältnisse (4:3 bis 21:9, Phone-Ratios) und fünf verschiedene visuelle Stile.

Es generiert pro Stil und Seitenverhältnis:

5 PNG-Bilder: Rumpf (hull.png) und vier Schilde (shield_front/back/left/right.png)

5 SPR-Dateien: Skalierungs- und Positionswerte für die Engine

1 CPT-Datei: XML-Manifest, das die Grafiken referenziert

2. Voraussetzungen
Python 3.8 oder neuer

Pillow (PIL)

Installation auf Debian Trixie:

bash
sudo apt install -y python3-pil
Prüfung:

bash
python3 -c "from PIL import Image; print('Pillow OK')"
3. Grundlegende Verwendung
Einzelner Stil, einzelne Auflösung
bash
python3 cockpit-generator-multidsplay.py --style 5 --aspect 16:9
Erzeugt den Ordner aera_aera_original_16-9/ im Elternverzeichnis von --outdir (Standard: eine Ebene über sources/).

Alle Stile für eine Auflösung
bash
python3 cockpit-generator-multidsplay.py --style all --aspect 1360x768
Erzeugt fünf Ordner:

text
aera_pirate_1360x768/
aera_suffragette_1360x768/
aera_cybergoth_1360x768/
aera_samurai_1360x768/
aera_aera_original_1360x768/
Alle Stile, alle Auflösungen
bash
python3 cockpit-generator-multidsplay.py --style all --aspect all
Benutzerdefinierte Auflösung
bash
python3 cockpit-generator-multidsplay.py --style 5 --width 1920 --height 1080
Nur Vorschau (keine Dateien schreiben)
bash
python3 cockpit-generator-multidsplay.py --style all --aspect 1360x768 --preview
4. Argumente im Überblick
Argument	Werte	Standard	Beschreibung
--style	1–5 oder all	5	Visueller Stil
--aspect	Preset-Name oder all	4:3	Seitenverhältnis
--aspect-value	Float (z. B. 1.85)	–	Benutzerdefiniertes Verhältnis
--width	Integer	–	Bildschirmbreite in Pixeln
--height	Integer	–	Bildschirmhöhe in Pixeln
--outdir	Pfad	./cockpit_output	Bezugsverzeichnis (Cockpits landen eine Ebene höher)
--preview	Flag	aus	Nur berechnen, keine Dateien
5. Die fünf Stile
ID	Name	Beschreibung
1	pirate	Dunkler Rumpf, violette Akzente
2	suffragette	Dunkler Rumpf, goldene Akzente
3	cybergoth	Schwarz, pink/cyan Akzente
4	samurai	Schwarz, rot/gold Akzente
5	aera_original	Dunkelviolett, blaue Akzente (Standard)
6. Die Seitenverhältnis-Presets
Preset	Ratio	Beschreibung
4:3	1.333	Klassische TVs, VGA
5:4	1.250	Ältere LCDs (1280x1024)
16:10	1.600	MacBooks, 1920x1200
16:9	1.778	HD/Full HD Standard
1360x768	1.771	HD-Ready 1360x768 (85:48)
21:9	2.333	Ultrawide
18:9	2.000	Moderne Smartphones
19.5:9	2.167	iPhone X+ Landscape
20:9	2.222	Aktuelle Android-Phones
7. Die Mathematik hinter den Werten
Vega Strike verwendet normalisierte Bildschirmkoordinaten (-1 bis +1). Die Skalierung folgt der offiziellen Formel:

text
scaleY = scaleX × aspect_ratio
BASE_SCALE_X = 0.400 (Referenz für 4:3)

SHIP_CENTER_X = -0.765, SHIP_CENTER_Y = -0.700 (Position des Schiffs)

SHIELD_MASTER_DIM = 71.0 (Schildgröße im Master-Bild)

MASTER_SIZE = 256.0

Die Schild-Positionen werden aus dem Offset zwischen Schiffsmitte und Schildmitte berechnet:

text
offset_px = (MASTER_SIZE / 2) − (SHIELD_MASTER_DIM / 2)
y_shift = offset_px × scaleY_master / MASTER_SIZE
x_shift = offset_px × scaleX_master / MASTER_SIZE
8. Ausgabe-Struktur
Pro Stil und Auflösung entsteht ein Ordner mit:

text
aera_<style>_<aspect>/
├── hull.png
├── shield_front.png
├── shield_back.png
├── shield_left.png
├── shield_right.png
├── aera_<style>_<aspect>_hull.spr
├── aera_<style>_<aspect>_shield_front.spr
├── aera_<style>_<aspect>_shield_back.spr
├── aera_<style>_<aspect>_shield_left.spr
├── aera_<style>_<aspect>_shield_right.spr
└── aera_<style>_<aspect>.cpt
SPR-Dateiformat
Jede .spr-Datei enthält drei Zeilen:

text
hull.png hull.png
0.400 0.711
-0.765 -0.700
Zeile 1: Bildname (zweimal, für Vorder-/Rückseite)

Zeile 2: scaleX scaleY

Zeile 3: positionX positionY

CPT-Dateiformat
Die .cpt-Datei ist ein XML-Manifest, das die Engine lädt:

xml
<nav>
<console>
    <Meshfile file="console.bfxm" .../>
</console>
<hull>
    <Meshfile file="aera_..._hull.spr" />
</hull>
<shield_front>
    <Meshfile file="aera_..._shield_front.spr" />
</shield_front>
...
</nav>
9. Sichtbarkeitswarnungen
Das Skript prüft, ob alle Elemente im sichtbaren Bereich [-1, 1] bleiben. Bei extremen Seitenverhältnissen (z. B. 21:9) kann der Front-Schild rechnerisch über den Rand rutschen:

text
⚠ WARNUNGEN:
  - shield_front: positionY=-1.037 (ausserhalb -1..1)
Das ist ein bekanntes Limit der offiziellen Formel – der Schild ist noch teilweise sichtbar, aber nicht mehr vollständig.

10. Integration in Vega Strike
Generierte Ordner in das Cockpit-Verzeichnis von Assets-Production kopieren:

bash
cp -r aera_aera_original_1360x768 ~/Assets-Production/cockpits/
In der config.json (oder vegastrike.config) den Cockpit-Pfad setzen:

json
"cockpit": "cockpits/aera_aera_original_1360x768/aera_aera_original_1360x768.cpt"
Auflösung in config.json auf 1360x768 setzen:

json
"graphics": {
    "resolution_x": 1360,
    "resolution_y": 768
}
Spiel starten:

bash
~/vega-strike/vegastrike-engine -d~/vega-strike/Assets-Production
11. Fehlerbehebung
Fehler	Ursache	Lösung
ModuleNotFoundError: No module named 'PIL'	Pillow fehlt	sudo apt install python3-pil
ValueError: incorrect coordinate type	draw.arc mit Liste statt Tupel	Alle draw.arc-Aufrufe mit 4-Tupel (x0, y0, x1, y1)
Fehler: Unbekanntes Preset	Tippfehler im --aspect	Verfügbare Presets prüfen
Fehler: Ungültiger Stil	--style nicht 1–5 oder all	--style 5 oder --style all
Ordner landet am falschen Ort	--outdir wird als Bezugsverzeichnis interpretiert	Cockpits landen im Elternverzeichnis von --outdir
12. Beispiele
Alle Stile für 1360x768 (dein aktueller Anwendungsfall):

bash
cd ~/AssetsmitMasters/cockpits/sources
python3 cockpit-generator-multidsplay.py --style all --aspect 1360x768
Nur Aera-Original für 16:9, Vorschau:

bash
python3 cockpit-generator-multidsplay.py --style 5 --aspect 16:9 --preview
Benutzerdefinierte Auflösung 3440x1440 (Ultrawide):

bash
python3 cockpit-generator-multidsplay.py --style all --width 3440 --height 1440
Alle Stile, alle Presets (große Sammlung):

bash
python3 cockpit-generator-multidsplay.py --style all --aspect all --outdir ./cockpit_output
13. Hinweise
--outdir ist nur ein Bezugsverzeichnis – die Cockpit-Ordner landen eine Ebene höher. Wenn du sie direkt in --outdir willst, musst du die Zeile in generate_for_aspect anpassen (style_dir = os.path.join(outdir, prefix)).

--preview schreibt keine Dateien – gut zum Prüfen der berechneten Werte, bevor du generierst.

--style all ist neu – generiert alle fünf Stile in einem Durchlauf.

1360x768 ist als Preset enthalten (Ratio 1.7708, entspricht 85:48).

Die generierten .spr-Werte sind dynamisch – sie passen sich dem Seitenverhältnis an, statt fest auf 4:3 verdrahtet zu sein.

