Space3D Shield Generator – Benutzer- und Entwicklerhandbuch
1. Überblick
Das Space3D Shield-System ist eine POV-Ray-Skriptsammlung zur Darstellung von Raumschiff-Schilden und Panzerungen (Armor) für Space-Szenen. Es wurde von Pyramid (2005–2008) entwickelt und ist unter der GNU General Public License veröffentlicht.
Version: 0.08 (2008-05-28)
Skalierung: 1 POV-Einheit = 1 km
POV-Ray-Version: 3.6 (erforderlich)
Dateien
Datei
Zweck
shield.inc
Kern-Include-Datei: definiert Medien, Objekte, Kameras, Lichter
shield_preview.pov
Szenensammlung mit 27 vordefinierten Szenen (SCENE_NUMBER 1–27)
shield_preview.ini
Render- und Animations-Einstellungen
shield_version_history.txt
Versionshistorie und To-Do-Liste

2. Benutzerguide
2.1 Schnellstart
Einzelbild rendern (Kommandozeile):
text
Copy
Download
povray +Ishield_preview.pov +A0.3 +W512 +H512 +P
Über INI-Datei rendern:
text
Copy
Download
povray shield_preview.ini +Ishield_preview.pov
Transparenter Hintergrund (Alpha-Kanal):
text
Copy
Download
povray +Ishield_preview.pov +UA +FN +W512 +H512 +A0.3
2.2 Szene auswählen
In shield_preview.pov wird die Szene über folgende Variable gesteuert:
povray
Copy
Download
#declare SCENE_NUMBER = 27; // Bereich 1–27
Jede Szene konfiguriert SHIELD_TYPE, SHIELD_FLATNESS, SHIELD_THICKNESS, SHIELD_COLOR und CAMERA vor dem #include "shield.inc".
2.3 Szenenübersicht (Auszug)
SCENE_NUMBER
Beschreibung
SHIELD_TYPE
FLATNESS
Farbe
27
Medium-Cockpit-Schild
2
1.5
Hellrot
26
Heavy-Cockpit-Schild
2
1.5
Rot
25
Bomber-Cockpit-Schild
2
1.5
Gelb
24
Rlaan-Cockpit-Schild
2
0.95
Violett
23
Light-Cockpit-Schild
2
1.5
Grün
22
Disabled-Cockpit-Schild
2
1.5
Grau
21
Quad-Target-Schild
2
1.5
Violett
20
Rlaan-Cockpit-Panzerung (hinten)
3
0.9
Dunkelblau
19
Medium-Cockpit-Panzerung (vorn)
3
2
Dunkelrot
18
Light-Cockpit-Panzerung (hinten)
3
10
Hellrot
17
Heavy-Cockpit-Panzerung (hinten)
3
1.2
Grasgrün
16
Bomber-Cockpit-Panzerung (hinten)
3
1
Grün
15
Disabled-Cockpit-Panzerung (hinten)
3
3
Hellorange
14
Rlaan-Cockpit-Panzerung (vorn)
3
0.9
Dunkelblau
13
Rlaan-Cockpit-Schild (flach)
2
0.85
Violett
12
Bomber-Cockpit-Panzerung (vorn)
3
1
Grün
11
Bomber-Cockpit-Schild (flach)
1
1
Blau
10
Heavy-Cockpit-Panzerung (vorn)
3
1.2
Grasgrün
9
Heavy-Cockpit-Schild (flach)
2
1.3
Gelb
8
Medium-Cockpit-Panzerung (vorn)
3
2
Dunkelrot
7
Medium-Cockpit-Schild (flach)
2
2
Orange
6
Light-Cockpit-Panzerung (vorn)
3
10
Hellrot
5
Light-Cockpit-Schild (flach)
2
10
Viper-Grün
4
Zufallsfarbe (Test)
2
frame_number
Hellblau
3
Disabled-Cockpit-Panzerung (vorn)
3
3
Hellorange
2
Disabled-Cockpit-Schild (flach)
2
3
Hellblau
1
Komplett runder Schild
1
–
Blau
2.4 Konfigurationsvariablen (User Settings)
Alle Variablen werden in shield.inc mit #ifndef-Fallback deklariert, sodass sie vor dem Include überschrieben werden können:
Variable
Standard
Bedeutung
SHIELD_RADIUS
1
Radius des Schildes (POV-Einheiten)
SHIELD_INTENSITY
1.1
Intensität/Leuchtkraft (bestimmt Skalierung)
SHIELD_COLOR
rgb <0.6, 0.8, 1.0>
Farbe des Schildes
SHIELD_TRANSLATION
<0, 0, 0>
Verschiebung des Objekts
SHIELD_TYPE
1
1=rund, 2=flach mit Fade, 3=Panzerung, 4=flach (mShield_03)
SHIELD_FLATNESS
1
Abflachungsfaktor (1=Kugel, >1=flacher)
SHIELD_THICKNESS
0.4
Relative Dicke (nur bei Typ 3/4 relevant)
SHIELD_FACE_OCTET
false
Acht-Flächen-Modus (Oktanten) aktivieren
RENDER_QUALITY
1
0=schnell (10 Intervalle/Samples), 1=voll (50/50)
CAMERA
–
Kameranummer 1–8 (muss definiert sein)
CAMERA_DISTANCE
–
Optional: manuelle Kameradistanz
SeedA
seed(14735+frame_number)
Zufallsseed
show_debug
false
Debug-Ausgaben
create_logfile
false
Logdatei gallery/shield.log schreiben
2.5 Kameramodi
CAMERA
Beschreibung
1
Vollansicht aus der Ferne (Winkel 50°)
2
Viertelansicht (Blick auf 0.6R, 0.6R)
3
Nahaufnahme (0.8R, 0.5R, Winkel 10°)
4
Aufsicht (0.1R, 0.8R, Winkel 10°)
5
Rechte Nahaufnahme (Winkel 5°)
6
Einzelne Bildhälfte (für Textur-Rendering, image_part 0/1)
7
Zwei Schilde (dual view)
8
Vier Schilde (quad view)
2.6 Render-Optionen (INI)
In shield_preview.ini:
ini
Copy
Download
Output_File_Type=N     ; N=png, C=tga komprimiert, S=bmp, T=tga unkomprimiert
Bits_Per_Color=16
+UA                    ; transparenter Hintergrund + Alpha-Kanal
Input_File_Name=shield_preview.pov
Output_File_Name=gallery/targetshieldf_medium.png
Final_Frame=2
Subset_End_Frame=1
Auflösungsvorgaben (auskommentiert in der INI):
Format
Auflösung
4:3
1280×1024, 1280×960, 1024×768, 800×600, 640×480, 480×360, 320×240, 160×120
1:1
256×256, 512×512 (aktiv), 1024×1024
Kommandozeilen-Parameter:
Parameter
Bedeutung
+I<datei>
Input-Datei
+O<datei>
Output-Datei
+W<n> / +H<n>
Breite / Höhe
+A<wert>
Antialiasing (0.0–1.0)
+P
Pause nach Render
+UA
Alpha-Kanal
+FN
PNG-Format
+Q<1-11>
Qualität
+SR / +ER
Start-/End-Zeile
+SC / +EC
Start-/End-Spalte
2.7 Farbreferenz (auskommentierte Beispiele in Szene 4)
    • Hellblau: rgb <0.6, 0.8, 1.0>
    • Blau: rgb <0.2, 0.2, 1.0>
    • Rot: rgb <1.0, 0.2, 0.3>
    • Grün: rgb <0.2, 1.0, 0.2>
    • Viper-Grün: rgb <0.529, 0.831, 0.184>
    • Grasgrün: rgb <0.373, 0.872, 0.018>
    • Violett: rgb <0.400, 0.190, 0.859>
    • Rosy Violett: rgb <0.327, 0.016, 0.935>
    • Dunkelrose: rgb <0.749, 0.036, 0.352>
    • Hellrot: rgb <0.593, 0.077, 0.186>
    • Orange: rgb <0.437, 0.118, 0.020>
    • Hellorange: rgb <0.692, 0.105, 0.027>
    • Gelb: rgb <0.820, 0.599, 0.031>
    • Hellgelb: rgb <0.884, 0.845, 0.033>
    • Dunkelblau: rgb <0.004, 0.023, 0.360>
    • Aquamarin: rgb <0.079, 0.345, 0.605>

3. Entwicklerguide
3.1 Architektur
text
Copy
Download
shield_preview.pov
   ├── definiert Szene (SCENE_NUMBER, Variablen)
   └── #include "shield.inc"
          ├── Global Settings (Gamma, max_trace_level)
          ├── Include: rand.inc, math.inc
          ├── Makro: IRand(Min,Max,Stream)
          ├── User Settings (Fallback-Deklarationen)
          ├── Kamera-Block (#ifdef CAMERA → CAMERA 1–8)
          ├── Licht (sun, sun_location)
          ├── Medien-Definitionen:
          │     mShield      (Typ 1, Exponent -1.7, Stärke 20)
          │     mShield_02   (Typ 2, Exponent -1.1, Stärke 20)
          │     mShield_03   (Typ 4, Exponent -0.5, Stärke 9)
          │     mArmor       (Typ 3, Exponent -0.1, Stärke 80)
          ├── Objekt-Definitionen:
          │     oShieldSPhere (je nach SHIELD_TYPE)
          │     oShieldFilter (Zylinder-Cutout)
          │     oShieldQuadrant1/2 (Box-Cutouts, 135°/45°)
          │     oShieldOctant (Box-Cutout, 90°)
          └── oShieldPart = difference { Kugel − Filter − Quadranten [− Oktant] }
3.2 Medien-Dichtefunktion (Fade-Formel)
Alle vier Medien verwenden eine sphärische Dichte mit einer color_map, die in einer Schleife (SHIELD_STEPS = 20) generiert wird:
povray
Copy
Download
#local POS = log(10*(I+1)/(SHIELD_STEPS+1));
#local VAL = SHIELD_STRENGTH - SHIELD_STRENGTH * pow(1-POS, exp(SHIELD_EXPONENT));
    • POS liegt logarithmisch zwischen ~0 und ~1 (Annäherung an den Rand).
    • VAL steigt von 0 (außen) auf SHIELD_STRENGTH (innen) an.
    • Der Eintrag erfolgt bei Position (SHIELD_INTENSITY-1)*POS mit Farbe SHIELD_COLOR*VAL/SHIELD_RADIUS.
    • SHIELD_INTENSITY wird vor der Objekt-Skalierung modifiziert:
SHIELD_INTENSITY = 1 + (SHIELD_INTENSITY-1)/SHIELD_FLATNESS
Dadurch bleibt die optische Dichte bei Abflachung erhalten.
Medienparameter im Vergleich:
Medium
Typ
Exponent
Strength
Emission
Besonderheit
mShield
1
-1.7
20
0.30
filter 0 transmit 1 (außen)
mShield_02
2
-1.1
20
0.30
sin(I/STEPS)-Modulation, transmit 0
mShield_03
4
-0.5
9
0.30
Cutout bei SHIELD_THICKNESS/2
mArmor
3
-0.1
80
0.30
Cutout bei 0.4/SHIELD_FLATNESS
3.3 Objekt-Konstruktion
Grundkörper: sphere { <0,0,0>, 1 } mit hollow on, interior { media { ... } }, skaliert mit SHIELD_RADIUS * SHIELD_INTENSITY.
Cutouts (Differenzoperationen):
    • oShieldFilter: Zylinder entlang Z, Radius fFilterSize = (SHIELD_FLATNESS-SHIELD_THICKNESS)/SHIELD_FLATNESS - 0.11*SHIELD_THICKNESS → zentraler Ausschnitt.
    • oShieldQuadrant1: Box <0,-1.1,-1.1> bis <1.1,1.1,1.1>, rotiert um 134.999999° (135° mit Überlappung gegen Rundungsartefakte).
    • oShieldQuadrant2: gleiche Box, rotiert um 45.000001°.
    • oShieldOctant: Box <0,0,-1.1> bis <1.1,1.1,1.1>, rotiert um 90° (nur bei SHIELD_FACE_OCTET = true).
Finales Objekt:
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
Kamera-Ausgabe:
    • CAMERA = 6: ein oShieldPart (eine Bildhälfte)
    • CAMERA = 7: zwei Instanzen, rotiert um 0° und 180°
    • CAMERA = 8: vier Instanzen, rotiert um 0°, 90°, 180°, 270°
3.4 Wichtige technische Details
    • image_part: wird bei CAMERA = 6 auf mod(frame_number-1, 2) gesetzt (0 oder 1), um die beiden Hälften eines Textur-Bildes zu rendern.
    • SHIELD_FLATNESS skaliert die Kugel in X/Y (nicht Z) und verschiebt sie um (SHIELD_FLATNESS-1) in Richtung des jeweiligen Quadranten.
    • Überlappungen (134.999999° statt 135°, 45.000001° statt 45°) verhindern sichtbare Nähte durch Fließkomma-Rundungsfehler.
    • hollow on ist notwendig, damit das Medium im Inneren gerendert wird.
    • no_shadow auf allen Cutout-Objekten verhindert Schattenartefakte.
    • max_trace_level 10 in global_settings begrenzt die Strahlverfolgungstiefe.
    • assumed_gamma 1.0 (auskommentiert: 2.2) – bei Bedarf anpassen.
3.5 Erweiterung: Neuen Schildtyp hinzufügen
    1. Neues Medium mShield_XX in shield.inc definieren (Fade-Formel kopieren, Exponent/Strength anpassen).
    2. Neuen #if (SHIELD_TYPE=5)-Block mit oShieldSPhere-Definition anlegen, interior { media { mShield_XX } }.
    3. Optional: SHIELD_THICKNESS-Cutout in oShieldPart anpassen.
    4. Szene in shield_preview.pov mit #if (SCENE_NUMBER = 28) hinzufügen und SCENE_NUMBER-Bereich dokumentieren.
3.6 Erweiterung: Neue Kamera
    1. #if (CAMERA = 9)-Block in shield.inc einfügen (analog zu CAMERA 6–8).
    2. Bei Bedarf CAMERA_DISTANCE-Fallback verwenden.
    3. Ausgabe-Teil (#if (CAMERA = 9) object { ... } #end) ergänzen.
3.7 Debugging
    • #declare show_debug = true; aktiviert Debug-Blöcke (aktuell auskommentiert).
    • #declare create_logfile = true; schreibt gallery/shield.log mit Frame-Nummern.
    • Debug-Pigmente in Cutout-Objekten (auskommentiert): rgb<1,0,0> transmit 0.91 etc., um Cutout-Positionen sichtbar zu machen.
    • Debug-Objekte am Ende von shield.inc (auskommentiert) zeigen Kugel, Filter und Quadranten separat.
3.8 Bekannte Einschränkungen / To-Do
    • Die To-Do-Liste in shield_version_history.txt ist leer (nur Überschrift).
    • CAMERA muss vor dem Include definiert sein, sonst wird kein Kamerablock ausgeführt (Standalone-Code ist auskommentiert).
    • SHIELD_INTENSITY wird durch die Skalierung indirekt auch zur Größenänderung genutzt (scale SHIELD_RADIUS * SHIELD_INTENSITY).
    • Bei SHIELD_TYPE = 3 (Armor) ist SHIELD_THICKNESS nur über den Cutout-Parameter 0.4/SHIELD_FLATNESS wirksam.
    • math.inc wird eingebunden, aber im sichtbaren Code nicht direkt verwendet (Reserve für zukünftige Funktionen).
3.9 Versionshistorie (Kurzfassung)
Datum
Version
Änderung
2008-05-28
0.08
Kamera 7 für duale Schilde
2008-05-06
0.07
Option für 8 Flächen (Oktanten)
2008-02-16
0.06
Kantenartefakt-Korrektur, konfigurierbare Kameradistanz, neue Vega-Strike-Schilder
2008-02-15
0.05
Kamera passt Distanz an SHIELD_FLATNESS an; getestet mit 1–10
2008-02-10
0.04
Trennung Schild/Panzerung; Verbesserungen an Kamera und Transparenzgradient
2008-02-08
0.03
Vollansicht des abgeflachten Schildes; Farbkatalog
2008-02-08
0.02
Abgeflachter Schild, variable Dicke, Farbrandomizer
2008-02-07
0.01
Basis-Rundschild-Icon
2008-02-07
0.00
Erstellt

4. Lizenz
GNU General Public License. Lizenztext in doc/SPACE3D_LICENSE.txt.
Copyright (C) 2005–2008 Pyramid – Kontakt: pedrabella@sapo.pt – http://space3d.no.sapo.pt/

