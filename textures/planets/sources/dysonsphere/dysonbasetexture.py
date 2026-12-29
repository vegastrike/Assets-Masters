#!/usr/bin/env python3
import argparse
import math
import os
import re
from PIL import Image, ImageDraw

# ==================== FESTE KONFIGURATION ====================
WIDTH = 1920
HEIGHT = 1080
SUPERSAMPLE = 2

HEX_RADIUS = 91          # Umkreisradius (Mitte -> Ecke)
LINE_WIDTH = 1
PIN_WIDTH = 10
PIN_LENGTH = 15          # nur relevant wenn gap == 0 (zentrierte Nieten)

ANGLE_OFFSET_DEG = 90    # 90°-Drehung: flat-top -> pointy-top

DEFAULT_OUTPUT_NAME = "hex_pattern.png"

DEFAULT_LINE_RGB = (255, 255, 255)   # -l  Linien = Weiß
DEFAULT_INSIDE = (0, 0, 0)           # -i  Innen  = Schwarz
DEFAULT_OUTSIDE = (0, 0, 0)          # -o  Außen  = Schwarz
DEFAULT_PINS = 3                     # -p
DEFAULT_GAP = 15                     # -g  Spalt zwischen Sechsecken (0 = zusammengesetzt)
# ============================================================


def hex_to_rgb(value: str):
    v = value.strip().lstrip("#")
    if len(v) != 6:
        raise argparse.ArgumentTypeError(f"Ungültiger Hex-Code: '{value}' (erwartet #RRGGBB)")
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def rgb_code_to_tuple(value: str):
    v = value.strip()
    if v.startswith("#"):
        return hex_to_rgb(v)
    nums = [n for n in re.split(r"[,\s()]+", v) if n != ""]
    if len(nums) != 3:
        raise argparse.ArgumentTypeError(
            f"Ungültiger RGB-Code: '{value}' (erwartet r,g,b oder #RRGGBB)"
        )
    try:
        rgb = tuple(int(n) for n in nums)
    except ValueError:
        raise argparse.ArgumentTypeError(f"RGB-Werte müssen Ganzzahlen sein: '{value}'")
    if any(c < 0 or c > 255 for c in rgb):
        raise argparse.ArgumentTypeError(f"RGB-Werte müssen 0–255 sein: '{value}'")
    return rgb


def positive_int(value: str):
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Keine Ganzzahl: '{value}'")
    if n < 1:
        raise argparse.ArgumentTypeError("Muss >= 1 sein")
    return n


def non_negative_int(value: str):
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Keine Ganzzahl: '{value}'")
    if n < 0:
        raise argparse.ArgumentTypeError("Muss >= 0 sein")
    return n


def parse_args():
    parser = argparse.ArgumentParser(
        description="Erzeugt ein gedrehtes Hexagon-Muster-PNG mit einstellbarem Gap."
    )
    parser.add_argument("-l", "--lines", type=rgb_code_to_tuple, default=DEFAULT_LINE_RGB,
                        metavar="R,G,B",
                        help="Linienfarbe als RGB (z. B. '255,255,255' oder '#ffffff'). Standard: 255,255,255")
    parser.add_argument("-i", "--inside", type=hex_to_rgb, default=DEFAULT_INSIDE,
                        metavar="#RRGGBB",
                        help="Farbe IN den Sechsecken als Hex. Standard: #000000")
    parser.add_argument("-o", "--outside", type=hex_to_rgb, default=DEFAULT_OUTSIDE,
                        metavar="#RRGGBB",
                        help="Farbe ZWISCHEN den Sechsecken als Hex. Standard: #000000")
    parser.add_argument("-p", "--pins", type=positive_int, default=DEFAULT_PINS,
                        help="Anzahl der Pins pro Kante. Standard: 3")
    parser.add_argument("-g", "--gap", type=non_negative_int, default=DEFAULT_GAP,
                        help="Spalt zwischen den Sechsecken in Pixeln (0 = zusammengesetzt). Standard: 0")
    parser.add_argument("-O", "--output", default=None,
                        help=f"Ausgabedatei (Standard: ./{DEFAULT_OUTPUT_NAME} im Aufrufverzeichnis)")
    return parser.parse_args()


def main():
    args = parse_args()

    line_color = args.lines
    interior_color = args.inside
    outside_color = args.outside
    pin_count = args.pins
    gap_px = args.gap

    if args.output:
        output_path = os.path.abspath(os.path.expanduser(args.output))
    else:
        output_path = os.path.join(os.getcwd(), DEFAULT_OUTPUT_NAME)
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # Supersampling
    ss = SUPERSAMPLE
    W = WIDTH * ss
    H = HEIGHT * ss

    R = HEX_RADIUS * ss
    gap = gap_px * ss
    line_width = max(1, int(round(LINE_WIDTH * ss)))
    pin_width = max(1, int(round(PIN_WIDTH * ss)))
    pin_length = PIN_LENGTH * ss

    # Pointy-top-Kachelung
    dx = math.sqrt(3) * R + gap
    dy = 1.5 * R + (math.sqrt(3) / 2.0) * gap

    img = Image.new("RGB", (W, H), outside_color)
    draw = ImageDraw.Draw(img)

    cx0 = W / 2.0
    cy0 = H / 2.0
    num_cols = int(W / dx) + 4
    num_rows = int(H / dy) + 4

    hexagons = []
    for row in range(-num_rows, num_rows + 1):
        y_offset = row * dy
        x_shift = (row % 2) * (dx / 2.0)
        for col in range(-num_cols, num_cols + 1):
            x_offset = col * dx + x_shift
            hexagons.append((cx0 + x_offset, cy0 + y_offset))

    angle_offset = math.radians(ANGLE_OFFSET_DEG)

    # 1. Füllungen innen
    for (cx, cy) in hexagons:
        verts = []
        for k in range(6):
            a = angle_offset + math.radians(k * 60)
            verts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
        draw.polygon(verts, fill=interior_color)

    # 2. Umrisse + Pins
    for (cx, cy) in hexagons:
        verts = []
        for k in range(6):
            a = angle_offset + math.radians(k * 60)
            verts.append((cx + R * math.cos(a), cy + R * math.sin(a)))

        draw.polygon(verts, outline=line_color, width=line_width)

        for i in range(3):
            v1 = verts[i]
            v2 = verts[(i + 1) % 6]
            na = (angle_offset + math.radians(i * 60)
                  + angle_offset + math.radians((i + 1) * 60)) / 2.0
            nx, ny = math.cos(na), math.sin(na)

            for j in range(pin_count):
                t = (j + 1) / (pin_count + 1)
                px = v1[0] + t * (v2[0] - v1[0])
                py = v1[1] + t * (v2[1] - v1[1])

                if gap > 0:
                    ex = px + nx * gap
                    ey = py + ny * gap
                    draw.line([(px, py), (ex, ey)], fill=line_color, width=pin_width)
                else:
                    half = pin_length / 2.0
                    sx = px - nx * half
                    sy = py - ny * half
                    ex = px + nx * half
                    ey = py + ny * half
                    draw.line([(sx, sy), (ex, ey)], fill=line_color, width=pin_width)

    if ss > 1:
        img = img.resize((WIDTH, HEIGHT), Image.LANCZOS)

    img.save(output_path)
    print(f"Gespeichert: {output_path} ({WIDTH}x{HEIGHT})")
    print(f"  Lines   (-l): {line_color}")
    print(f"  Inside  (-i): {interior_color}")
    print(f"  Outside (-o): {outside_color}")
    print(f"  Pins    (-p): {pin_count}")
    print(f"  Gap     (-g): {gap_px} px")


if __name__ == "__main__":
    main()