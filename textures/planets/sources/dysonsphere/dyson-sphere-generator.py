# Dyson Sphere Exterior Texture Generator – Equirectangular (2:1) mit Pol-Korrektur
# Prozedural, ohne externe Erdvorlage
# Rauschen wird in 3D-Kugelkoordinaten erzeugt → keine Pol-Verzerrung

import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from scipy.ndimage import gaussian_filter, sobel
import argparse

# =========================================================
# KONFIGURATION
# =========================================================
DEFAULT_OUTPUT_DIR = "/mnt/jailftp/ftp/Produktion/vegastrikejail/Assets-Masters/textures/planets"

# =========================================================
# HILFSFUNKTIONEN
# =========================================================
def hex_to_rgb(h):
    return np.array(mcolors.to_rgb(h))

def lat_lon_to_xyz(lat, lon):
    """Breitengrad [-pi/2, pi/2], Längengrad [-pi, pi] → Einheitskugel."""
    x = np.cos(lat) * np.cos(lon)
    y = np.cos(lat) * np.sin(lon)
    z = np.sin(lat)
    return x, y, z

def generate_sphere_noise(width, height, octaves, freq, seed):
    """
    3D-fraktales Rauschen auf der Einheitskugel.
    Liefert eine (height, width)-Map, die auf der Kugel isotrop ist.
    """
    rng = np.random.RandomState(seed)
    # Pixel → Kugelkoordinaten
    lon = np.linspace(-np.pi, np.pi, width, endpoint=False)[None, :]
    lat = np.linspace(np.pi / 2, -np.pi / 2, height)[:, None]
    x, y, z = lat_lon_to_xyz(lat, lon)

    noise = np.zeros((height, width))
    amplitude = 1.0
    for i in range(octaves):
        f = freq * (2 ** i)
        # 3D-Rauschbasis: zufällige Sinus/Kosinus-Kombinationen
        # (einfache, schnelle Näherung an 3D-Perlin-Noise)
        phase = rng.rand(3) * 2 * np.pi
        kx, ky, kz = rng.randn(3) * f
        octave = (np.sin(kx * x + ky * y + kz * z + phase[0]) +
                  np.sin(kx * y + ky * z + kz * x + phase[1]) +
                  np.sin(kx * z + ky * x + kz * y + phase[2])) / 3.0
        noise += octave * amplitude
        amplitude *= 0.5

    noise = (noise - noise.min()) / (noise.max() - noise.min() + 1e-8)
    return noise

def generate_inner_earth(width, height, seed, colors):
    """Erzeugt eine farbige, beleuchtete Erdtextur für die Fenster (mit Pol-Korrektur)."""
    terrain = generate_sphere_noise(width, height, octaves=6, freq=1.5, seed=seed)
    sea_level = 0.45
    land = terrain > sea_level

    c_sea = hex_to_rgb(colors['inner_sea'])
    c_land = hex_to_rgb(colors['inner_land'])
    c_high = hex_to_rgb(colors['inner_highland'])

    rgb = np.zeros((height, width, 3))
    rgb[~land] = c_sea
    elev = np.clip((terrain - sea_level) / max(1.0 - sea_level, 0.001), 0, 1)
    rgb[land] = (c_land * (1 - elev[land, None]) + c_high * elev[land, None])

    rgb = rgb * 0.9 + rgb * hex_to_rgb('#fff4e0') * 0.1
    return np.clip(rgb, 0, 1), land

def add_stars(rgb, mask, density=0.002, seed=123, color=(0.85, 0.85, 0.9)):
    """Fügt silberne Sternenpunkte in maskierte Bereiche ein (gleichmäßig auf der Kugel)."""
    rng = np.random.RandomState(seed)
    height, width = mask.shape
    # Sterne gleichmäßig auf der Kugel verteilen: Anzahl ∝ cos(lat)
    lat = np.linspace(np.pi / 2, -np.pi / 2, height)[:, None]
    weight = np.cos(lat)  # 0 am Pol, 1 am Äquator
    prob = density * weight
    stars = rng.rand(height, width) < prob
    stars &= mask
    rgb[stars] = color
    return rgb

def rim_glow(mask, strength=0.5, sigma=2.0):
    """Glow an den Rändern einer Maske – X-Achse nahtlos."""
    edge = np.abs(sobel(mask.astype(float)))
    glow = gaussian_filter(edge, sigma=sigma, mode='wrap')
    return np.clip(glow * strength, 0, 1)

def save_equirectangular_png(texture, filename):
    """Speichert die Textur exakt ohne Matplotlib-Ränder als PNG."""
    height, width = texture.shape[:2]
    fig = plt.figure(figsize=(width / 100.0, height / 100.0), dpi=100, frameon=False)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(texture, interpolation='nearest', aspect='auto')
    ax.axis('off')
    fig.savefig(filename, dpi=100, pad_inches=0)
    plt.close(fig)

# =========================================================
# HAUPTGENERATOR
# =========================================================
def generate_dyson_exterior(seed, colors, mode='continental_closed',
                            coverage=0.3, city_density=0.4,
                            panel_grid=30, solar_arrays=0.3,
                            pole_hubs=False, equatorial_rings=0,
                            sun_dir=(0.3, 0.4, 0.86),
                            sun_color='#fff4e0', sun_intensity=0.5,
                            ambient=0.06, rim_strength=0.7,
                            star_density=0.003,
                            resolution=(2048, 1024)):
    """
    Außenansicht, Equirectangular (2:1), mit Pol-Korrektur:
    - Land = mattschwarze Außenhaut (schwach beleuchtet)
    - Ozean = Fenster ins Innere (Erde + Sterne + Sonne)
    - Rim-Glow an den Fensterrändern
    """
    width, height = resolution
    assert width == 2 * height, "Equirectangular erfordert 2:1 (Breite = 2 × Höhe)"
    np.random.seed(seed)

    # === 1. Terrain / Maske (3D-Rauschen auf der Kugel) ===
    terrain = generate_sphere_noise(width, height, octaves=6, freq=1.5, seed=seed)
    sea_level = 1.0 - coverage
    land_mask = terrain > sea_level
    ocean_mask = ~land_mask

    # === 2. Panel-Linien (nur auf Land, in Kugelkoordinaten) ===
    panel_lines = np.zeros((height, width), dtype=bool)
    if mode in ('megastructure', 'hybrid'):
        lon = np.linspace(-np.pi, np.pi, width, endpoint=False)[None, :]
        lat = np.linspace(np.pi / 2, -np.pi / 2, height)[:, None]
        warp = generate_sphere_noise(width, height, octaves=3, freq=2.0, seed=seed + 50)
        gx = np.abs(np.sin((lon + warp * 2.0) * panel_grid))
        gy = np.abs(np.sin((lat + warp * 2.0) * panel_grid))
        panel_lines = ((gx > 0.93) | (gy > 0.93)) & land_mask

    # === 3. Außenhaut (Land) – mattschwarz ===
    c_hull = hex_to_rgb(colors['hull_dark'])
    c_hull_high = hex_to_rgb(colors['hull_highland'])
    rgb = np.zeros((height, width, 3))

    elev = np.clip((terrain - sea_level) / max(1.0 - sea_level, 0.001), 0, 1)
    rgb[land_mask] = (c_hull * (1 - elev[land_mask, None]) +
                      c_hull_high * elev[land_mask, None])

    if mode in ('megastructure', 'hybrid'):
        rgb[panel_lines] = hex_to_rgb(colors['panel_line'])

    # === 4. Fenster (Ozean) – innere Erde ===
    inner, inner_land = generate_inner_earth(width, height, seed + 300, colors)
    rgb[ocean_mask] = inner[ocean_mask]

    # Sterne in den Fenstern (wo kein inneres Land ist) – gleichmäßig auf Kugel
    star_mask = ocean_mask & ~inner_land
    rgb[star_mask] = 0.0
    rgb = add_stars(rgb, star_mask, density=star_density, seed=seed + 400)

    # === 5. Innere Sonne (in den Fenstern, mittig am Äquator) ===
    # Position in Kugelkoordinaten: Äquator, Längengrad 0
    lon = np.linspace(-np.pi, np.pi, width, endpoint=False)[None, :]
    lat = np.linspace(np.pi / 2, -np.pi / 2, height)[:, None]
    x, y, z = lat_lon_to_xyz(lat, lon)
    # Sonne bei (lon=0, lat=0) → x=1, y=0, z=0
    sun_xyz = np.array([1.0, 0.0, 0.0])
    dot = x * sun_xyz[0] + y * sun_xyz[1] + z * sun_xyz[2]
    angle = np.arccos(np.clip(dot, -1, 1))
    sun_radius = np.radians(15)
    sun_core = angle < sun_radius
    sun_halo = (angle >= sun_radius) & (angle < sun_radius * 3.0)
    sun_rgb = hex_to_rgb(sun_color)
    rgb[sun_core & ocean_mask] = np.clip(sun_rgb * 1.3, 0, 1)
    halo_falloff = np.clip(1.0 - (angle - sun_radius) / (sun_radius * 2.5), 0, 1)
    rgb[sun_halo & ocean_mask] += (halo_falloff[sun_halo & ocean_mask, None] *
                                   sun_rgb[None, :] * 0.4)

    # === 6. Beleuchtung der Außenhaut (schwach, gerichtet in 3D) ===
    # Normalen aus Terrain (2D-Gradient, für Außenhaut ausreichend)
    gy, gx = np.gradient(terrain)
    nx = -gx * 2.0
    ny = -gy * 2.0
    nz = np.ones_like(terrain)
    norm = np.sqrt(nx**2 + ny**2 + nz**2) + 1e-8
    nx, ny, nz = nx / norm, ny / norm, nz / norm

    sx, sy, sz = sun_dir
    slen = np.sqrt(sx**2 + sy**2 + sz**2) + 1e-8
    sx, sy, sz = sx / slen, sy / slen, sz / slen
    ndotl = np.clip(nx * sx + ny * sy + nz * sz, 0, 1)

    light = ambient + (1.0 - ambient) * ndotl * sun_intensity
    rgb[land_mask] *= light[land_mask, None]

    # === 7. Rim-Glow an Küstenlinien (Wasser→Land) ===
    rim = rim_glow(ocean_mask, strength=rim_strength, sigma=2.0)
    rgb = rgb + rim[..., None] * sun_rgb[None, None, :] * 0.6

    # === 8. Pol-Hubs / Ringe (nur auf Land, in Kugelkoordinaten) ===
    if pole_hubs:
        lat_norm = lat / (np.pi / 2)  # -1 bis 1
        north_hub = np.broadcast_to(lat_norm > 0.92, (height, width)) & land_mask
        south_hub = np.broadcast_to(lat_norm < -0.92, (height, width)) & land_mask
        rgb[north_hub] = hex_to_rgb(colors['pole_hub'])
        rgb[south_hub] = hex_to_rgb(colors['pole_hub'])

    if equatorial_rings > 0:
        for i in range(equatorial_rings):
            pos_lat = (i - (equatorial_rings - 1) / 2) * 0.35
            ring_mask = np.abs(lat - pos_lat) < 0.015
            rgb[np.broadcast_to(ring_mask, (height, width)) & land_mask] = hex_to_rgb(colors['orbital_ring'])

    return np.clip(rgb, 0, 1)

# =========================================================
# HAUPTPROGRAMM
# =========================================================
def main():
    parser = argparse.ArgumentParser(
        description="Dyson Sphere Exterior Texture Generator – Equirectangular (2:1)"
    )
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--mode', choices=['continental_closed', 'megastructure', 'hybrid'],
                        default='continental_closed')
    parser.add_argument('--coverage', type=float, default=0.3,
                        help='Landanteil (Erde ≈ 0.3)')
    parser.add_argument('--cities', type=float, default=0.4)
    parser.add_argument('--pole-hubs', action='store_true', default=False)
    parser.add_argument('--no-pole-hubs', dest='pole_hubs', action='store_false')
    parser.add_argument('--rings', type=int, default=0)
    parser.add_argument('--panel-grid', type=int, default=30)
    parser.add_argument('--solar-arrays', type=float, default=0.3)
    parser.add_argument('--resolution', type=int, nargs=2, default=[2048, 1024],
                        help='Breite Höhe (muss 2:1 sein)')
    parser.add_argument('--output-dir', type=str, default=DEFAULT_OUTPUT_DIR)

    parser.add_argument('--sun-dir', type=float, nargs=3, default=[0.3, 0.4, 0.86])
    parser.add_argument('--sun-color', type=str, default='#fff4e0')
    parser.add_argument('--sun-intensity', type=float, default=0.5)
    parser.add_argument('--ambient', type=float, default=0.06)
    parser.add_argument('--rim-strength', type=float, default=0.7)
    parser.add_argument('--star-density', type=float, default=0.003)

    parser.add_argument('--color-hull-dark', type=str, default='#050505')
    parser.add_argument('--color-hull-highland', type=str, default='#121212')
    parser.add_argument('--color-panel', type=str, default='#222222')
    parser.add_argument('--color-hub', type=str, default='#333333')
    parser.add_argument('--color-ring', type=str, default='#222222')
    parser.add_argument('--color-inner-sea', type=str, default='#1a3a6a')
    parser.add_argument('--color-inner-land', type=str, default='#4a6741')
    parser.add_argument('--color-inner-highland', type=str, default='#8b7355')

    args = parser.parse_args()

    res = tuple(args.resolution)
    if res[0] != 2 * res[1]:
        print(f"WARNUNG: Auflösung {res} ist nicht 2:1 – korrigiere auf {res[1]*2} x {res[1]}")
        res = (res[1] * 2, res[1])

    colors = {
        'hull_dark': args.color_hull_dark,
        'hull_highland': args.color_hull_highland,
        'panel_line': args.color_panel,
        'pole_hub': args.color_hub,
        'orbital_ring': args.color_ring,
        'inner_sea': args.color_inner_sea,
        'inner_land': args.color_inner_land,
        'inner_highland': args.color_inner_highland,
    }

    print(f"Generiere Equirectangular-Dyson-Sphäre: seed={args.seed}, res={res}")

    texture = generate_dyson_exterior(
        seed=args.seed, colors=colors, mode=args.mode,
        coverage=args.coverage, city_density=args.cities,
        pole_hubs=args.pole_hubs, equatorial_rings=args.rings,
        panel_grid=args.panel_grid, solar_arrays=args.solar_arrays,
        sun_dir=tuple(args.sun_dir), sun_color=args.sun_color,
        sun_intensity=args.sun_intensity, ambient=args.ambient,
        rim_strength=args.rim_strength, star_density=args.star_density,
        resolution=res
    )

    os.makedirs(args.output_dir, exist_ok=True)
    co_val = int(round(args.coverage * 100))
    sun_val = int(round(args.sun_intensity * 100))
    st_val = int(round(args.star_density * 1000))
    filename = os.path.join(
        args.output_dir,
        f"dysonsphere-co{co_val}sun{sun_val}st{st_val}se{args.seed}.png"
    )
    save_equirectangular_png(texture, filename)
    print(f"Gespeichert (2:1 Equirectangular): {filename}")

if __name__ == "__main__":
    main()