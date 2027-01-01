Userguide for cockpit-generator.py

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
