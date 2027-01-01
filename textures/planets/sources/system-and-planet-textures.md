# System- und Planetentexturen ändern

Diese Anleitung beschreibt, wo die Weltraum-Hintergrundtextur und die
Oberflächentexturen der Planeten für ein System konfiguriert werden. Die
Spieldaten liegen im jeweiligen Assets-/Mod-Datensatz, nicht im
Engine-Quellcode.

## Welche Textur möchtest du ändern?

| Sichtbarer Inhalt | Konfiguration | Texturdateien |
| --- | --- | --- |
| Weltraumhintergrund, z. B. Sternennebel | `background` in der `.system`-Datei des Systems | Dateien mit passendem Präfix, typischerweise `*_light.image` oder Cubemap-Dateien |
| Planetenoberfläche | `texture` für den Planetentyp in der Galaxy-Definition, meist `universe/galaxy.xml` | Der in `texture` angegebene Bildpfad, üblicherweise unter `textures/planets/` |
| Zusätzliche Planetenmerkmale | Weitere Variablen des Planetentyps, z. B. `lights`, `atmosphere` oder `technique` | Je nach Variable zusätzliche Texturdateien bzw. Rendering-Konfiguration |

## Weltraumhintergrund eines Systems

Finde die `.system`-Datei des gewünschten Systems unter
`Assets-Production/universe/` oder im entsprechenden Verzeichnis des Mods.
Die Unterordner und Dateinamen können je nach Datensatz abweichen. Suche darin
nach dem `<System>`-Eintrag und seinem `background`-Attribut:

```xml
<System name="Systemname" background="textures/backgrounds/example">
```

Der Wert ist ein Präfix, nicht zwingend der Name einer einzelnen Bilddatei.
Die Engine verwendet ihn für den Hintergrund und für Environment-Map-Dateien.
Je nach Grafik-/Asset-Setup werden beispielsweise Dateien wie
`example_light.image` oder Cube-Map-Seiten mit Suffixen wie `_right`,
`_left`, `_up`, `_down`, `_front` und `_back` geladen. Prüfe daher, dass die
zum Präfix passenden Dateien im Textur-Datensatz vorhanden sind.

`backgroundColor` und `backgroundDegamma` sind zusätzliche Attribute des
Systems; sie ersetzen die Hintergrundtextur nicht.

## Planetenoberfläche

Die Galaxy-Definition ordnet Planetentypen Texturen zu. Üblicherweise ist das
`Assets-Production/universe/galaxy.xml` oder die entsprechende Datei des Mods.
Suche unter `<planets>` den Typ, den das System verwendet, und ändere dessen
`texture`-Variable:

```xml
<galaxy>
  <planets>
    <planet name="Beispieltyp">
      <var name="texture" value="planets/example.png"/>
    </planet>
  </planets>
</galaxy>
```

Der Beispielname und der Texturpfad sind Platzhalter. Verwende die Schreibweise
und Variablen, die im betreffenden Datensatz bereits vorhanden sind. Der
Texturwert wird als Asset-/Texturpfad aufgelöst; die Bilddatei liegt meist im
`textures/`-Baum, oft unter `textures/planets/`.

Die Systemdaten bestimmen, welche Planetentypen und Bahnen in einem System
vorkommen. Die Galaxy-Definition liefert für den jeweiligen Typ unter anderem
die Textur. Wird die Textur eines gemeinsam genutzten Typs geändert, betrifft
das daher möglicherweise Planeten desselben Typs in anderen Systemen ebenfalls.
Für eine Änderung nur im Startsystem:

1. Ermittle den tatsächlichen Startsystemnamen aus dem aktiven Pilot-/Savegame,
   der Mod-Konfiguration oder einem Startparameter wie `-j`.
2. Prüfe in den System- und Galaxy-Daten, welcher Planetentyp dort verwendet
   wird.
3. Wenn andere Systeme unverändert bleiben sollen, lege einen eigenen
   Planetentyp mit eigener `texture`-Zuordnung an und verwende ihn nur im
   gewünschten System.
4. Vergewissere dich, dass die referenzierte Texturdatei im aktiven Datensatz
   vorhanden ist und der Pfad zur Textur passt.

## Fehlersuche

- **Änderung bleibt unsichtbar:** Prüfe, ob das Spiel tatsächlich den
  bearbeiteten Datensatz lädt (z. B. `-D <Assets-Verzeichnis>` und den richtigen
  Mod mit `-m`). Ein anderer Mod oder eine andere Datenkopie kann die Datei
  überlagern.
- **Falscher Planet ändert sich:** Prüfe, ob mehrere Systeme denselben
  Planetentyp verwenden. Verwende bei systemlokalen Änderungen einen eigenen
  Typ.
- **Textur fehlt oder wird nicht geladen:** Vergleiche den `texture`-Wert mit
  dem Assetpfad und achte auf Groß-/Kleinschreibung sowie Dateiendung.
- **Änderung am Hintergrund wirkt nicht:** Prüfe das `background`-Präfix und
  die dazugehörigen Bilddateien; ein gültiger Präfix muss zu den vorhandenen
  Assets passen.

## Bezug zum Engine-Quellcode

Die Galaxy-XML-Einträge für Planetentypen und deren Variablen werden in
`libraries/root_generic/galaxy.cpp` eingelesen. Die Planetengenerierung liest
die Variable `texture` in `libraries/root_generic/galaxy_gen.cpp`. Das Laden
des Systemhintergrunds anhand des Präfixes erfolgt in
`engine/src/star_system.cpp`; die Systemattribute sind in
`engine/src/star_xml.h` definiert.
