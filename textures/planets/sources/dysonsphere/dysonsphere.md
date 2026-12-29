Was macht die Textur jetzt?
Kontinente (land_mask) = mattschwarze Außenhaut (#0a0a0a bis #1a1a1a), nur schwach von außen beleuchtet (--ambient 0.08, --sun-intensity 0.6). Höhen und Panel-Linien bleiben sichtbar.

Ozeane (~land_mask) = Fenster ins Innere: farbige Erdtextur (Meer, Land, Hochland), uniform beleuchtet.

Sterne: In den Fenstern, wo kein inneres Land ist, silberne Sternenpunkte (--star-density).

Innere Sonne: In der Mitte der Textur (Äquator) ein heller Kern mit Halo, nur in den Fenstern sichtbar.

Rim-Glow: An den Rändern der Fenster (Übergang Land→Ozean) ein heller Saum, der das nach außen strahlende Sonnenlicht simuliert.

Pol-Hubs/Ringe: Nur auf Land, dunkel.

Beispielaufruf
bash
python3 dyson-sphere-generator.py --seed 42 --coverage 0.85 \
  --ambient 0.08 --sun-intensity 0.6 --rim-strength 0.8 --star-density 0.003
Wenn du die Fenster größer/kleiner willst, ändere --coverage (0.7 = mehr Ozean/Fenster, 0.95 = fast nur Land). Für mehr Sterne --star-density 0.005. Für stärkeren Rim-Glow --rim-strength 1.0.

Da der Generator rein prozedural arbeitet (kein echtes Erd-Mapping), erreicht man „erdähnlich“ über die Parameter:

--coverage 0.3 → 30 % Land, 70 % Ozean/Fenster (wie Erde)

--mode continental_closed → zusammenhängende Kontinente statt Megastruktur-Panels

--cities 0.2 → wenige Städte (Erde ist nicht voller Lichter)

--rings 0 → keine Äquator-Ringe (Erde hat keine)

--no-pole-hubs → keine Pol-Hubs (Erde hat keine)

--ambient 0.05 → sehr dunkle Außenhaut (mattschwarz)

--sun-intensity 0.4 → schwaches Sternenlicht von außen

--rim-strength 0.7 → deutlicher Rim-Glow an den Fensterrändern

--star-density 0.003 → silberne Sterne in den Ozean-Fenstern

--seed 42 → reproduzierbar

Erdähnlicher Beispielaufruf
bash
python3 dyson-sphere-generator.py \
  --seed 42 \
  --mode continental_closed \
  --coverage 0.3 \
  --cities 0.2 \
  --no-pole-hubs \
  --rings 0 \
  --panel-grid 30 \
  --solar-arrays 0.0 \
  --ambient 0.05 \
  --sun-intensity 0.4 \
  --rim-strength 0.7 \
  --star-density 0.003 \
  --color-hull-dark "#050505" \
  --color-hull-highland "#121212" \
  --color-inner-sea "#1a3a6a" \
  --color-inner-land "#4a6741" \
  --color-inner-highland "#8b7355" \
  --output-dir /mnt/jailftp/ftp/Produktion/vegastrikejail/Assets-Masters/textures/planets
Was das erzeugt
Parameter	Wert	Bedeutung
coverage	0.3	30 % Land, 70 % Ozean-Fenster (Erde: ~29 % Land)
mode	continental_closed	zusammenhängende Kontinente, keine Panel-Struktur
cities	0.2	wenige Stadtlichter
no-pole-hubs	–	keine künstlichen Pol-Hubs
rings	0	keine Äquator-Ringe
ambient	0.05	Außenhaut fast schwarz
sun-intensity	0.4	schwaches Sternenlicht von außen
rim-strength	0.7	deutlicher Glow an den Fensterrändern
star-density	0.003	silberne Sterne in den Ozean-Fenstern
Hinweis zur Kontinentverteilung
Der prozedurale Fractal-Noise erzeugt zufällige Kontinente, keine echte Erdgeometrie. Wenn du exakt die Erdkontinente (Afrika, Eurasien, Amerika, Australien, Antarktis) willst, müsste man eine Erd-Equirectangular-Maske (z. B. aus einer Blue-Marble-Textur oder einem Land-Sea-Mask-Bild) laden und als land_mask verwenden. Sag Bescheid, wenn ich das einbauen soll – dann kann der Generator eine echte Erdmaske als Input nehmen und die Außenhaut/Fenster entsprechend mappen.