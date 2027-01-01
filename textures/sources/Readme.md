Komplette Anleitung: Textur-Konvertierung Vega Strike
1. Was das Skript macht
Liest alle Texturen aus /home/albert/test-assets/Assets-Masters/textures/ (rekursiv)

Konvertiert sie nach DDS mit passendem DXT-Format + Mipmaps

Behält die Ordnerstruktur bei

Schreibt nach /home/albert/vega-strike/ZeroHour/textures/... (gleicher Relativpfad wie Original)

Überspringt sources/ (XCF/PSD – nicht engine-relevant) und .cube-Dateien (separate POV-Ray-Pipeline)

Loggt alles nach conversion.log

2. Voraussetzungen
Ein Tool zum DDS-Konvertieren. Ich empfehle ImageMagick (einfach, überall verfügbar) – kann DXT1/DXT3/DXT5 mit Mipmaps:

bash
sudo apt install imagemagick
Alternative (bessere Qualität): Compressonator CLI von AMD – optional, das Skript erkennt es automatisch, falls vorhanden.

Prüfen:

bash
convert -version | grep -i dds

3. Format-Zuordnung (DXT-Typ)
Kategorie	Dateien	DXT
Hulls, Materials, Tiles	*Hull*, hull*, white*, grey*, metal*, galva*, glass*, combine*, Random_Metal*, confed_tile*	DXT1
HUD-Sprites, Masken	*-hud*, Neutral*, cargo-hud*, missile-hud*, jump*, blank*, black*, redstripe*, Capskn*, asymmetric*	DXT5 (weiches Alpha)
Shields, Flares, Atmosphäre, Ringe	shield*, flare*, atm*, invisible*, holo*, bubble*, shine*, thrust*, engine*	DXT5
Planeten, Sterne, Galaxien	planets/**, stars/**, sol/**, m31*, m33*, supernova*	DXT1 (falls kein Alpha) / DXT5 (mit Alpha)
Cockpits, GUI, Logos, Cargo, Upgrades, Nav, Mounts, Weapons, Confed, Aera	alle im jeweiligen Ordner	DXT5 (Alpha möglich)
Das Skript entscheidet dynamisch: hat das Bild Alpha → DXT5, sonst DXT1. Das ist robuster als Namensregeln und deckt die Tabelle ab.

4. Das Skript
Speichern als convert-textures.sh:

Angepasstes Skript mit Pfad-Argumenten
Das Skript nimmt jetzt Quelle und Ziel als Argumente entgegen. Ohne Argumente bleiben die bisherigen Pfade als Standard.

Aufruf-Varianten
bash
# Standard (wie bisher)
./convert-textures.sh

# Nur Quelle angeben (Ziel bleibt Standard)
./convert-textures.sh /pfad/zu/Assets-Masters/textures

# Quelle und Ziel angeben
./convert-textures.sh /pfad/zu/Assets-Masters/textures /pfad/zu/ZeroHour/textures

Das Skript

#!/bin/bash
# convert-textures.sh
# Konvertiert Vega-Strike-Master-Texturen nach DDS (.texture, mit Mipmaps)
# Phase 1: Prüft alle Dateien gegen Statusdatei → Liste der zu konvertierenden
# Phase 2: Konvertiert nur die Dateien aus der Liste
#
# Verwendung:
#   ./convert-textures.sh [SRC] [DST]
#
#   SRC  Quellordner (Standard: /home/albert/test-assets/Assets-Masters/textures)
#   DST  Zielordner  (Standard: /home/albert/vega-strike/ZeroHour/textures)

set -euo pipefail

# ---------- Konfiguration ----------
SRC="${1:-/home/albert/test-assets/Assets-Masters/textures}"
DST="${2:-/home/albert/vega-strike/ZeroHour/textures}"
LOG="/home/albert/vega-strike/ZeroHour/conversion.log"
STATE="/home/albert/vega-strike/ZeroHour/.convert-state"

SKIP_DIRS=("sources")
IMG_EXTS=("png" "bmp" "jpg" "jpeg" "tga")

# ---------- Validierung ----------
if [ ! -d "$SRC" ]; then
    echo "FEHLER: Quellordner existiert nicht: $SRC"
    exit 1
fi

if [ "$SRC" = "$DST" ]; then
    echo "FEHLER: Quelle und Ziel dürfen nicht identisch sein."
    exit 1
fi

# ---------- Tool-Erkennung ----------
if command -v compressonatorcli >/dev/null 2>&1; then
    TOOL="compressonatorcli"
elif command -v convert >/dev/null 2>&1; then
    TOOL="imagemagick"
else
    echo "FEHLER: Weder compressonatorcli noch ImageMagick (convert) gefunden."
    echo "Installiere: sudo apt install imagemagick"
    exit 1
fi

echo "→ Tool:   $TOOL"
echo "→ Quelle: $SRC"
echo "→ Ziel:   $DST"
echo ""

mkdir -p "$DST"
: > "$LOG"

# ---------- Hilfsfunktionen ----------
should_skip_dir() {
    local name="$1"
    for s in "${SKIP_DIRS[@]}"; do
        [[ "$name" == "$s" ]] && return 0
    done
    return 1
}

has_alpha() {
    local f="$1"
    identify -format "%[channels]\n" "$f" 2>/dev/null | grep -qi "a"
}

convert_file() {
    local src="$1"
    local dst="$2"
    local dxt="$3"

    mkdir -p "$(dirname "$dst")"

    if [[ "$TOOL" == "compressonatorcli" ]]; then
        compressonatorcli -fd "$dxt" -mipmaps "$src" "$dst" >>"$LOG" 2>&1
    else
        case "$dxt" in
            DXT1) local im_dxt="dxt1" ;;
            DXT5) local im_dxt="dxt5" ;;
        esac
        convert "$src" \
            -define dds:compression="$im_dxt" \
            -define dds:mipmaps=all \
            "$dst" >>"$LOG" 2>&1
    fi
}

# Statusdatei-Zeile für eine Datei auslesen: "size timestamp"
get_state() {
    local rel="$1"
    grep -F "|${rel}|" "$STATE" 2>/dev/null | head -1 | awk -F'|' '{print $3" "$4}'
}

# Statusdatei-Zeile setzen/aktualisieren
set_state() {
    local rel="$1"
    local size="$2"
    local mtime="$3"
    local tmp="${STATE}.tmp"
    grep -vF "|${rel}|" "$STATE" 2>/dev/null > "$tmp" || true
    echo "${rel}|${rel}|${size}|${mtime}" >> "$tmp"
    mv "$tmp" "$STATE"
}

# ---------- Phase 1: Änderungen feststellen ----------
echo "Phase 1: Prüfe Dateien auf Änderungen..."
TO_CONVERT=()
count_unchanged=0
count_skip=0

while IFS= read -r -d '' file; do
    rel="${file#$SRC/}"
    dir="$(dirname "$rel")"
    base="$(basename "$rel")"
    name_noext="${base%.*}"
    ext="${base##*.}"
    ext_lc="${ext,,}"

    # Endung prüfen
    match=0
    for e in "${IMG_EXTS[@]}"; do
        [[ "$ext_lc" == "$e" ]] && match=1 && break
    done
    if [[ $match -eq 0 ]]; then
        count_skip=$((count_skip+1))
        continue
    fi

    # Skip-Verzeichnisse
    skip=0
    IFS='/' read -ra parts <<< "$dir"
    for p in "${parts[@]}"; do
        if should_skip_dir "$p"; then
            skip=1
            break
        fi
    done
    if [[ $skip -eq 1 ]]; then
        count_skip=$((count_skip+1))
        continue
    fi

    dst="$DST/$dir/${name_noext}.texture"

    # Aktuelle Quellwerte
    cur_size=$(stat -c%s "$file")
    cur_mtime=$(stat -c%Y "$file")

    # Gespeicherten Status holen
    prev=$(get_state "$rel")
    prev_size=$(echo "$prev" | awk '{print $1}')
    prev_mtime=$(echo "$prev" | awk '{print $2}')

    reason=""
    if [ ! -f "$dst" ]; then
        reason="Ziel fehlt"
    elif [ "$cur_size" != "$prev_size" ]; then
        reason="Größe ${prev_size:-?}→${cur_size}"
    elif [ "$cur_mtime" != "$prev_mtime" ]; then
        reason="Zeitstempel"
    fi

    if [ -n "$reason" ]; then
        TO_CONVERT+=("$file|$dst|$reason")
    else
        count_unchanged=$((count_unchanged+1))
    fi
done < <(find "$SRC" -type f -print0)

echo "  Zu konvertieren: ${#TO_CONVERT[@]}"
echo "  Unverändert:     $count_unchanged"
echo "  Übersprungen:    $count_skip"
echo ""

if [ "${#TO_CONVERT[@]}" -eq 0 ]; then
    echo "Nichts zu tun."
    exit 0
fi

# ---------- Phase 2: Konvertieren ----------
echo "Phase 2: Konvertiere ${#TO_CONVERT[@]} Datei(en)..."
count_ok=0
count_err=0

for entry in "${TO_CONVERT[@]}"; do
    IFS='|' read -r file dst reason <<< "$entry"
    rel="${file#$SRC/}"

    if has_alpha "$file"; then
        dxt="DXT5"
    else
        dxt="DXT1"
    fi

    echo "CONV  $rel  →  $dxt  [$reason]" | tee -a "$LOG"
    if convert_file "$file" "$dst" "$dxt"; then
        cur_size=$(stat -c%s "$file")
        cur_mtime=$(stat -c%Y "$file")
        set_state "$rel" "$cur_size" "$cur_mtime"
        touch -r "$file" "$dst"
        count_ok=$((count_ok+1))
    else
        echo "ERR   $rel" | tee -a "$LOG"
        count_err=$((count_err+1))
    fi
done

# ---------- Zusammenfassung ----------
echo ""
echo "Fertig."
echo "  Konvertiert:   $count_ok"
echo "  Unverändert:   $count_unchanged"
echo "  Übersprungen:  $count_skip"
echo "  Fehler:        $count_err"
echo "  Log:           $LOG"
echo "  Status:        $STATE"
6. Was danach im Zielordner liegt
text
/home/albert/vega-strike/ZeroHour/textures/
├── AeraHull.dds
├── AeraCockpit.dds
├── shield.dds
├── flare1.dds … flare6.dds
├── hull1.dds
├── ...
├── confed/
│   └── *.dds
├── weapons/
│   └── *.dds
├── planets/
│   └── *.dds
└── ...
Die Struktur entspricht exakt dem Master-Ordner – nur ohne sources/, ohne .cube, und alles als .dds.

7. Wichtige Hinweise
Alpha-Erkennung via identify -format "%[channels]" – zuverlässiger als Namensregeln. Bei Bildern mit Alpha aber ohne echte Transparenz wird trotzdem DXT5 genommen (unkritisch, nur etwas größer).

Mipmaps: ImageMagick erzeugt sie mit -define dds:mipmaps=all. Compressonator mit -mipmaps.

Cubemaps (.cube in backgrounds/): werden nicht angefasst – laut Doku separate POV-Ray-Pipeline.

sources/ (XCF/PSD): übersprungen, da nicht engine-relevant.

Tileability (combine, grey): Das Skript prüft das nicht – das musst du visuell sicherstellen, wie in Abschnitt 3.6 der Doku gefordert.

Größe: PoT (64–1024) wird von ImageMagick/Compressonator nicht erzwungen. Falls nötig, vorher mit -resize auf nächste PoT bringen – sag Bescheid, wenn du das eingebaut haben willst.

8. Troubleshooting
Problem	Lösung
convert: no decode delegate for DDS	ImageMagick ohne DDS-Support → Compressonator installieren
Schwarze/rosa Texturen im Spiel	Falsches DXT-Format oder fehlender Alpha → Log prüfen, Datei manuell mit identify checken
„command not found: convert"	sudo apt install imagemagick
Zu große DDS-Dateien	DXT1 statt DXT5 erzwingen (Skript: has_alpha anpassen)
gut den pfade bitte auch als argument übergeben, als standrad den jetzigen lassen
Angepasstes Skript mit Pfad-Argumenten
Das Skript nimmt jetzt Quelle und Ziel als Argumente entgegen. Ohne Argumente bleiben die bisherigen Pfade als Standard.

Aufruf-Varianten
bash
# Standard (wie bisher)
./convert-textures.sh

# Nur Quelle angeben (Ziel bleibt Standard)
./convert-textures.sh /pfad/zu/Assets-Masters/textures

# Quelle und Ziel angeben
./convert-textures.sh /pfad/zu/Assets-Masters/textures /pfad/zu/ZeroHour/textures


Hinweis zum Log-Pfad
Der Log landet weiterhin fest unter /home/albert/vega-strike/ZeroHour/conversion.log. Falls du willst, dass er neben dem Zielordner liegt (also z. B. $(dirname "$DST")/conversion.log), sag Bescheid – das ist eine Zeile Änderung. Alternativ könnte man ihn auch als drittes optionales Argument übergeben.

