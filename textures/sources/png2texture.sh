#!/bin/bash
# convert-textures.sh
# Konvertiert Vega-Strike-Master-Texturen nach DDS (.texture, mit Mipmaps)
#
# Verwendung:
#   ./convert-textures.sh [SRC] [DST] [AUSWAHL]
#
#   SRC      Quellordner (Standard: /home/albert/test-assets/Assets-Masters/textures)
#   DST      Zielordner  (Standard: /home/albert/vega-strike/ZeroHour/textures)
#   AUSWAHL  Optional: Nummer oder Name eines Unterordners, "1" für Root,
#            "all" für alles. Ohne Angabe wird interaktiv gefragt.

set -euo pipefail

# ---------- Konfiguration ----------
SRC="${1:-/home/albert/test-assets/Assets-Masters/textures}"
DST="${2:-/home/albert/vega-strike/ZeroHour/textures}"
SEL="${3:-}"

LOG="/home/albert/vega-strike/ZeroHour/conversion.log"
STATE="/home/albert/vega-strike/ZeroHour/.convert-state"

SKIP_DIRS=("sources")
IMG_EXTS=("png" "bmp" "jpg" "jpeg" "tga")

# Unterordner in fester Reihenfolge
SUBDIRS=(
    "backgrounds"
    "cargo"
    "cockpits"
    "confed"
    "gui"
    "logos"
    "mounts"
    "nav"
    "planets"
    "rings"
    "sol"
    "stars"
    "upgrades"
    "weapons"
)

# ---------- Validierung ----------
[ -d "$SRC" ] || { echo "FEHLER: Quellordner existiert nicht: $SRC"; exit 1; }
[ "$SRC" != "$DST" ] || { echo "FEHLER: Quelle und Ziel dürfen nicht identisch sein."; exit 1; }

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

# ---------- Auswahl ----------
print_menu() {
    echo "Was soll konvertiert werden?"
    echo "  1) Root (nur Dateien direkt in $SRC, ohne Unterordner)"
    echo "  2) All (gesamtes Verzeichnis inkl. aller Unterordner)"
    local i=3
    for d in "${SUBDIRS[@]}"; do
        echo "  $i) $d"
        i=$((i+1))
    done
}

resolve_selection() {
    # $1 = Eingabe; setzt SELECTED_DIR ("" für Root, "." für All, sonst Ordnername)
    local input="$1"
    case "$input" in
        1) SELECTED_DIR="__ROOT__" ;;
        2|all|ALL|All) SELECTED_DIR="__ALL__" ;;
        *)
            if [[ "$input" =~ ^[0-9]+$ ]]; then
                local idx=$((input - 3))
                if [ "$idx" -ge 0 ] && [ "$idx" -lt "${#SUBDIRS[@]}" ]; then
                    SELECTED_DIR="${SUBDIRS[$idx]}"
                else
                    echo "FEHLER: Ungültige Nummer: $input"
                    return 1
                fi
            else
                # Name direkt
                local found=0
                for d in "${SUBDIRS[@]}"; do
                    if [ "$input" = "$d" ]; then
                        SELECTED_DIR="$d"
                        found=1
                        break
                    fi
                done
                if [ "$found" -eq 0 ]; then
                    echo "FEHLER: Unbekannter Ordner: $input"
                    return 1
                fi
            fi
            ;;
    esac
    return 0
}

if [ -z "$SEL" ]; then
    print_menu
    echo ""
    read -r -p "Auswahl: " SEL
fi

SELECTED_DIR=""
resolve_selection "$SEL" || exit 1

case "$SELECTED_DIR" in
    __ROOT__) echo "→ Auswahl: Root (nur direkte Dateien)";;
    __ALL__)  echo "→ Auswahl: All (gesamtes Verzeichnis)";;
    *)        echo "→ Auswahl: $SELECTED_DIR (inkl. Unterordner)";;
esac
echo ""

mkdir -p "$DST"
: > "$LOG"
[ -f "$STATE" ] || : > "$STATE"

# ---------- Hilfsfunktionen ----------
should_skip_dir() {
    local name="$1"
    for s in "${SKIP_DIRS[@]}"; do
        [ "$name" = "$s" ] && return 0
    done
    return 1
}

has_alpha() {
    local f="$1"
    local ch
    ch=$(identify -format "%[channels]" "$f" 2>/dev/null || true)
    case "$ch" in
        *a*|*A*) return 0 ;;
        *)       return 1 ;;
    esac
}

convert_file() {
    local src="$1"
    local dst="$2"
    local dxt="$3"

    mkdir -p "$(dirname "$dst")"

    if [ "$TOOL" = "compressonatorcli" ]; then
        compressonatorcli -fd "$dxt" -mipmaps "$src" "$dst" >>"$LOG" 2>&1
    else
        local im_dxt
        case "$dxt" in
            DXT1) im_dxt="dxt1" ;;
            DXT5) im_dxt="dxt5" ;;
        esac
        convert "$src" \
            -define dds:compression="$im_dxt" \
            -define dds:mipmaps=all \
            "$dst" >>"$LOG" 2>&1
    fi
}

get_state() {
    local rel="$1"
    local line
    line=$(grep -F "|${rel}|" "$STATE" 2>/dev/null | head -1 || true)
    [ -z "$line" ] && { echo ""; return 0; }
    echo "$line" | awk -F'|' '{print $3" "$4}'
}

set_state() {
    local rel="$1"
    local size="$2"
    local mtime="$3"
    local tmp="${STATE}.tmp"
    if grep -qF "|${rel}|" "$STATE" 2>/dev/null; then
        grep -vF "|${rel}|" "$STATE" > "$tmp" || true
    else
        cp "$STATE" "$tmp"
    fi
    echo "${rel}|${rel}|${size}|${mtime}" >> "$tmp"
    mv "$tmp" "$STATE"
}

# Prüft eine Datei; gibt "file|dst|reason" aus, wenn konvertiert werden muss
check_one() {
    local file="$1"
    local rel="$2"
    local dir base name_noext ext ext_lc match skip p dst cur_size cur_mtime prev prev_size prev_mtime reason

    dir="$(dirname "$rel")"
    base="$(basename "$rel")"
    name_noext="${base%.*}"
    ext="${base##*.}"
    ext_lc="${ext,,}"

    match=0
    for e in "${IMG_EXTS[@]}"; do
        [ "$ext_lc" = "$e" ] && match=1 && break
    done
    [ "$match" -eq 0 ] && return 0

    skip=0
    IFS='/' read -ra parts <<< "$dir"
    for p in "${parts[@]}"; do
        if should_skip_dir "$p"; then
            skip=1
            break
        fi
    done
    [ "$skip" -eq 1 ] && return 0

    dst="$DST/$dir/${name_noext}.texture"
    cur_size=$(stat -c%s "$file")
    cur_mtime=$(stat -c%Y "$file")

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

    [ -n "$reason" ] && printf '%s|%s|%s\n' "$file" "$dst" "$reason"
    return 0
}

# ---------- Phase 1: Änderungen feststellen ----------
echo "Phase 1: Prüfe Dateien auf Änderungen..."

TO_CONVERT_FILE="/tmp/convert-list.$$"
: > "$TO_CONVERT_FILE"

count_unchanged=0
count_skip=0

process_file() {
    local file="$1"
    local rel="${file#$SRC/}"
    local before after
    before=$(wc -l < "$TO_CONVERT_FILE" | tr -d ' ')
    check_one "$file" "$rel" >> "$TO_CONVERT_FILE"
    after=$(wc -l < "$TO_CONVERT_FILE" | tr -d ' ')
    if [ "$before" = "$after" ]; then
        case "${file,,}" in
            *.png|*.bmp|*.jpg|*.jpeg|*.tga) count_unchanged=$((count_unchanged+1)) ;;
            *) count_skip=$((count_skip+1)) ;;
        esac
    fi
}

case "$SELECTED_DIR" in
    __ROOT__)
        # nur Dateien direkt in $SRC, keine Unterordner
        while IFS= read -r -d '' file; do
            process_file "$file"
        done < <(find "$SRC" -maxdepth 1 -type f -print0)
        ;;
    __ALL__)
        while IFS= read -r -d '' file; do
            process_file "$file"
        done < <(find "$SRC" -type f -print0)
        ;;
    *)
        BASE="$SRC/$SELECTED_DIR"
        if [ ! -d "$BASE" ]; then
            echo "FEHLER: Ordner existiert nicht: $BASE"
            rm -f "$TO_CONVERT_FILE"
            exit 1
        fi
        while IFS= read -r -d '' file; do
            process_file "$file"
        done < <(find "$BASE" -type f -print0)
        ;;
esac

count_convert=$(wc -l < "$TO_CONVERT_FILE" | tr -d ' ')

echo "  Zu konvertieren: $count_convert"
echo "  Unverändert:     $count_unchanged"
echo "  Übersprungen:    $count_skip"
echo ""

if [ "$count_convert" -eq 0 ]; then
    rm -f "$TO_CONVERT_FILE"
    echo "Nichts zu tun."
    exit 0
fi

# ---------- Phase 2: Konvertieren ----------
echo "Phase 2: Konvertiere $count_convert Datei(en)..."
count_ok=0
count_err=0

while IFS='|' read -r file dst reason; do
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
done < "$TO_CONVERT_FILE"

rm -f "$TO_CONVERT_FILE"

# ---------- Zusammenfassung ----------
echo ""
echo "Fertig."
echo "  Konvertiert:   $count_ok"
echo "  Unverändert:   $count_unchanged"
echo "  Übersprungen:  $count_skip"
echo "  Fehler:        $count_err"
echo "  Log:           $LOG"
echo "  Status:        $STATE"