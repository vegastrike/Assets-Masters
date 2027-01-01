#!/bin/bash
# ============================================================================
# build-cockpit-production.sh
# Konvertiert Cockpit-PNGs aus einem Quellverzeichnis in DDS-Produktionsdateien
# und legt DDS + SPR + CPT im ZeroHour-Zielverzeichnis ab.
#
# Verwendung:
#   ./build-cockpit-production.sh <quellverzeichnis>
#
# Beispiel:
#   ./build-cockpit-production.sh ~/Assets-Masters/cockpits
# ============================================================================

set -euo pipefail

# ============================================================================
# KONFIGURATION
# ============================================================================
ZIEL_BASIS="/home/albert/vega-strike/Assets-ZeroHour/cockpits"

# DXT-Komprimierung: Standard DXT5 (BC3) für Schilde mit Transparenz.
# Für opake Rümpfe kann auf -bc1 (DXT1) umgestellt werden – siehe unten.
NVCOMPRESS_OPTS="-bc3 -nomips"

# ============================================================================
# HILFSFUNKTIONEN
# ============================================================================
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"
}

die() {
    log "FEHLER: $*" >&2
    exit 1
}

usage() {
    cat <<EOF
Verwendung: $0 <quellverzeichnis>

  <quellverzeichnis>  Verzeichnis mit Cockpit-Unterordnern (z. B. ~/Assets-Masters/cockpits)

Ziel: ${ZIEL_BASIS}/<cockpit-name>/
EOF
    exit 1
}

# ============================================================================
# MAIN
# ============================================================================
main() {
    if [[ $# -ne 1 ]]; then
        usage
    fi

    local QUELLE="$1"

    if [[ ! -d "$QUELLE" ]]; then
        die "Quellverzeichnis nicht gefunden: $QUELLE"
    fi

    if ! command -v nvcompress &>/dev/null; then
        die "nvcompress nicht gefunden. Installiere: sudo apt install libnvtt-bin"
    fi

    log "Quelle: $QUELLE"
    log "Ziel:   $ZIEL_BASIS"

    mkdir -p "$ZIEL_BASIS"

    local count=0

    # Jeden Cockpit-Unterordner im Quellverzeichnis verarbeiten
    for cockpit_dir in "$QUELLE"/*/; do
        [[ -d "$cockpit_dir" ]] || continue

        local cockpit_name
        cockpit_name=$(basename "$cockpit_dir")

        # Nur Ordner mit PNG-Dateien verarbeiten
        if ! compgen -G "$cockpit_dir"/*.png >/dev/null 2>&1; then
            log "Überspringe '$cockpit_name' (keine PNG-Dateien)"
            continue
        fi

        local target_dir="$ZIEL_BASIS/$cockpit_name"
        mkdir -p "$target_dir"

        log "Verarbeite: $cockpit_name"

        # 1. PNG → DDS (in Zielverzeichnis, Quelle bleibt unverändert)
        for png in "$cockpit_dir"/*.png; do
            [[ -f "$png" ]] || continue
            local base
            base=$(basename "$png" .png)
            local dds="$target_dir/${base}.dds"

            # Rumpf opak → DXT1, Schilde transparent → DXT5
            # Einfache Heuristik: Dateiname enthält "shield" → bc3, sonst bc1
            local opts="$NVCOMPRESS_OPTS"
            if [[ "$base" != *shield* ]]; then
                opts="-bc1 -nomips"
            fi

            nvcompress $opts "$png" "$dds" 2>/dev/null || {
                log "  WARNUNG: nvcompress fehlgeschlagen für $png"
                continue
            }
            log "  DDS: ${base}.dds"
        done

        # 2. SPR- und CPT-Dateien direkt kopieren (Textdateien)
        for f in "$cockpit_dir"/*.spr "$cockpit_dir"/*.cpt; do
            [[ -f "$f" ]] || continue
            cp -v "$f" "$target_dir/" 2>/dev/null || true
        done

        count=$((count + 1))
    done

    log "Fertig. $count Cockpit-Ordner nach $ZIEL_BASIS verarbeitet."
}

main "$@"