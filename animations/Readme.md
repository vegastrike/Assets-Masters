

General Description

In the animations/ directory, 27 animation bundles are stored. .ani there mostly designates a directory containing image material, not a single animation file. The contents range from numbered PNG image sequences to individual BMPs, and to JPG and PNG images for loading and communication views.

According to README.rst, an ANI text file describes image offset, image count, time interval, and the order of images. The README also notes that not every directory contains such a file. This is clearly true for the current inventory: only four of the 27 bundles actually contain an .ani text descriptor. For the two communication animations, there are 20 entries with repeated image names; the two splash descriptors each point to a single JPG.

Preliminary Categories

Category Examples Observation
Effects for combat and spaceships explosion_aera, explosion_orange, explosion_rlaan, explosion_wave, shield_flicker, shield_ripple, thrust1, warp, streak, mass_driver Mostly numbered image sequences; names suggest explosions, shields, propulsion, warp, and weapons. However, mass_driver contains only one BMP.
Blink and status indicators blink, bluelight, greenlight, redlight, whitelight, scan_complete Colored blink sequences as well as an image sequence for scan feedback.
Communication and character images com_dispute_merchant, com_dispute_socialist, com_tutorial_oswald Small image sets; two bundles with ANI file and additional source files. The animations likely serve communication displays; this is derived from names and inventory.
Disturbances and noise static, static_round Each is a series of 20 noise images; plausibly an interference or static effect.
Loading, splash, and selection images load_screen, load_splash, splash_andolian, splash_tumpy, locationselect, locationselect_up Mostly image material for loading/splash views or alternative selection states; often single images rather than animated.

Yes – in Assets-Production and in the engine code there are much more concrete clues than in the previous overview. However, a current, complete .ani specification is not available in one place there: the production README is explicitly marked as probably outdated and barely covers animations. The README in Assets-Masters describes the basic structure; the actual processing can be seen in the engine loader.

Structure: An .ani usually resides in a directory of the same name. After two header lines, the frame entries follow: count and time per frame, then the image files in playback order. The engine parser also supports options such as interpolateFrames, forceLoop, forceNoLoop, startRandom, and video. An example: load_splash.ani contains 3 30.0 startRandom,video and three image names.

Playback: Repeated image names are useful and hold an image over several frames. blink.ani, for example, has many entries for the last image – the animation thus lingers at the end instead of simply showing a new image every frame. By default, looping for engine animations depends on the call; options in the descriptor can override it.

Integration into the engine: AnimatedTexture loads the .ani as an animation text file and provides the textures listed therein. The separate Animation class uses the same file as an animated surface in space; it reads the first numeric line as dimensions. The first line is therefore context-dependent: the Assets-Masters README describes it as texture offset, while the engine uses it for surface size in Animation, and AnimatedTexture reads the values but does not use them further. It should therefore not be understood universally as an offset specification.

Production formats: In Assets-Production, many frames are stored as .texture, while communication images are .image. The README of Assets-Masters also describes the conversion of PNGs into production textures. However, animations/Makefile.am lists only a few subdirectories and is not a complete overview of the animation inventory.

The engine details are in ani_texture.cpp and, for spatial animation integration, in animation.cpp.

---

1. Spaceship & Cockpit Animations

Moved here: Everything the player sees in the cockpit or what happens directly on the ship (formerly combat effects & blink indicators).

· HUD & Radar (moved from base animations):
  · Radar sweeps (the green circle)
  · Blink and status lights (blink, bluelight, greenlight, redlight, whitelight)
  · System feedback (scan_complete, shield flicker)
· Ship effects & combat:
  · Engine idles (thrust1), warp (warp), streaks (streak)
  · Weapon effects (mass_driver), explosions (explosion_aera, etc.)

2. Menu & Interface Animations (NEW top-level category)

Everything that happens outside gameplay in the user interface.

· Transitions & loading times:
  · Fade-ins/outs, loading bars, splash screens (splash_andolian, splash_tumpy)
· Selection & interaction:
  · Button hover effects, selection frames (locationselect, locationselect_up), loading screens (load_screen, load_splash)

3. Base & Station Animations

Life, infrastructure, and interaction on space stations and planetary bases.

· Infrastructure: Docking bays, sliding doors, elevators, security scanners.
· Vehicles & drones: Repair drones, cargo forklifts, patrol drones.
· Characters & NPCs: Vendors behind counters, contractors in offices, running computer screens, holographic mission selection.
· Shipyard, upgrade & repair bays (NEW):
  · Effects: Spark showers, welding torches (blue arcs), plasma cutters.
  · Assembly: Holographic blueprint (rotating ship), magnetic cranes, docking clamps.
  · Atmosphere: Steam vents, warning lights, oil puddles.

3. Base & Station Animations – EXTENDED

3.1 Stationary Systems & Infrastructure (unchanged)

· Docking bays, sliding doors, elevators, security scanners.

3.2 Vehicles & Drones (unchanged)

· Repair drones, cargo forklifts, patrol drones.

3.3 Characters & Interaction (unchanged)

· Vendors behind counters, contractors in offices, mission selection animations, running computer screens.

3.4 NEW: Shipyard, Upgrade & Repair Bays

This is where the player spends a lot of time. These animations must convey the feeling of heavy machinery, heat, and high technology.

· Welding & Spark Effects (The classics):
  · Spark Showers: Random small yellow/white particles bouncing off a weld seam and falling to the ground in an arc.
  · Welding Torches: An extremely bright blue-white arc slowly moving along a crack in the hull, accompanied by a small cloud of smoke.
  · Plasma Cutters: An orange-red beam cutting through a thick metal plate while molten metal (slag) drips down.
· Ship Upgrade & Assembly:
  · Holographic Blueprint: A rotating blue 3D wireframe model of the player's ship floating above a platform.
  · Magnetic Cranes / Heavy-Lift Drones: Large gripper arms mounting huge engines or weapons from the cargo hold onto the ship.
  · Docking Clamps: Mechanical arms holding the ship in place during repairs (can open and close).
· Atmosphere & Environment (The "dirty" side):
  · Steam Vents: Hissing white steam clouds escaping from floor piping when pressure is released.
  · Warning Lights: Rotating yellow/orange warning lights on the walls (similar to a workshop).
  · Oil/Lubricant Puddles: On the floor (static, but can be animated with bubbling if needed).
· Interactive Terminals (For the upgrade menu):
  · Holographic Interface: A glowing panel that unfolds when the player interacts. Displays weapon, shield, or engine slots.
  · Progress Bars (Holographic): Shows how much longer a module installation will take (pulses in Aera purple or Confederation green).

4. Industrial Animations

Heavy industry, mining, and the dirty side of space (fitting the Industrial World).

· Mining & Extraction: Drilling laser effects, conveyor belts (with ore), scooping claws.
· Production & Factories: Smoke plumes, robotic arms (welding), smelting furnaces (glowing), steam valves, floating cranes.
· Environment & Pollution: Toxic clouds, exhaust flares (on gas giants), slag runoff.

5. Communication & Character Animations (Comms)

The faces of NPCs in radio communication.

· com_dispute_merchant, com_dispute_socialist, com_tutorial_oswald

6. Disturbances & Noise (Interference)

Important for atmosphere and damaged systems.

· static, static_round (20-part image series)

7. Environment & Miscellaneous

For everything that doesn't fit into another category.

· Starfields, nebula effects, passing asteroids.

---

Important Technical Insights for Asset Production

Your analysis of the engine (ani_texture.cpp and animation.cpp) is invaluable. For creating the new animations (especially for the industrial and base animations), we must note:

1. The first line is context-dependent: For HUD elements (AnimatedTexture), it is often ignored; for 3D surfaces (Animation), it defines the size. We should adhere to the Assets-Masters README and declare it as a texture offset to be on the safe side.
2. File formats: In production (Assets-Production), .texture is used for frames and .image for comms. We must therefore convert our PNGs later.
3. forceLoop vs. forceNoLoop: For industrial smoke plumes, we need forceLoop. For explosions or scan_complete, we need forceNoLoop (so they don't run endlessly once finished).
4. Repeated frames: To save framerate, we can simply list the last image (e.g., the finished scan result or the final stage of an explosion) 10 times in a row in the .ani file. The engine will then stay on that image for 10 frames.

---

Here is the classification by image count (frames), alpha channel (transparency), and animation tricks (engine options), followed by an object-oriented Python class design that mirrors this logic.

1. The Classification Matrix

Category (from structure) Typical Frames Alpha needed? Animation tricks / Engine options Example
1. Cockpit & Spaceship 10 - 40 Yes (mandatory) forceLoop (radar), forceNoLoop (explosions), ping-pong (blinking) radar_sweep, explosion_aera
2. Menu & Interface 2 - 30 Partly (buttons yes, splash screens no) interpolateFrames (for smooth fades), forceNoLoop load_screen, button_hover
3. Base & Stations 10 - 60 Yes (for effects over 3D background) startRandom (smoke/sparks), loop for idles, forceNoLoop for doors sparks, hologram
4. Industry 20 - 60 Yes (smoke, sparks) startRandom (so not everything smokes in sync), loop smoke_vent, conveyor_belt
5. Comms (NPCs) 2 - 10 Yes Ping-pong (breathing), holding last frame (speaking) com_dispute_merchant
6. Disturbances (Static) 20 Yes startRandom, forceLoop (endless loop) static, static_round
7. Environment 30+ Yes forceLoop, slow scrolling (offset in .ani) starfield, nebula

The tricks in detail:

· Ping-Pong (back and forth): Simulated in the .ani file by listing frames forward then backward (e.g., 1, 2, 3, 2, 1). Perfect for blinking lights or breathing NPCs.
· Frame-Hold (dwell time): An image is called multiple times in a row in the .ani to make it stay longer (e.g., the end of an explosion).
· startRandom: The engine starts the animation at a random frame. Extremely important for smoke, sparks, and static so that not all effects in a room blink in sync.

2. The Python Class Design (The Framework)

We build a framework where you feed the images (or procedural generators) into a class, and that class handles saving, naming, and writing the .ani file.

```python
import os
import shutil

class AnimationBundle:
    """
    Base class for all animations.
    Manages the output directory, the frames, and writes the .ani file.
    """
    def __init__(self, name, out_dir, fps=30.0):
        self.name = name
        self.out_dir = os.path.join(out_dir, name)
        self.fps = fps
        self.frames = [] # List of filenames (e.g., ["frame_01.png", ...])
        
        # Create the animation directory (as in the Vega Strike asset format)
        if not os.path.exists(self.out_dir):
            os.makedirs(self.out_dir)

    def add_frame(self, image_path_or_pil, frame_name):
        """Adds a frame (copies the image into the folder)."""
        target_path = os.path.join(self.out_dir, frame_name)
        if hasattr(image_path_or_pil, 'save'): # If it's a PIL Image object
            image_path_or_pil.save(target_path)
        else: # If it's a file path
            shutil.copy(image_path_or_pil, target_path)
        self.frames.append(frame_name)

    def compile_ani(self, options=None):
        """
        Writes the .ani text file according to Vega Strike specification.
        Format:
        [Frame count] [FPS] [Options]
        [Frame1]
        [Frame2]
        ...
        """
        ani_path = os.path.join(self.out_dir, f"{self.name}.ani")
        with open(ani_path, "w") as f:
            # Header (line 1)
            opt_str = ",".join(options) if options else ""
            f.write(f"{len(self.frames)} {self.fps} {opt_str}\n")
            
            # Frame list (from line 2)
            for frame in self.frames:
                f.write(f"{frame}\n")
                
        print(f"[{self.name}] .ani file successfully created: {ani_path}")


# --- SPECIALIZED CLASSES FOR THE DIFFERENT TRICKS ---

class LoopingEffect(AnimationBundle):
    """For radar, smoke, static: Endless repetition."""
    def compile_ani(self):
        super().compile_ani(options=["forceLoop"])

class OneShotEffect(AnimationBundle):
    """For explosions, doors: Plays once and stays on the last frame."""
    def compile_ani(self):
        # Trick: Append the last frame multiple times so it "holds"
        if self.frames:
            self.frames.extend([self.frames[-1]] * 5) 
        super().compile_ani(options=["forceNoLoop"])

class RandomStartEffect(AnimationBundle):
    """For sparks, smoke: Each effect in the room starts at a different frame."""
    def compile_ani(self):
        super().compile_ani(options=["startRandom", "forceLoop"])

class SpriteSheetAnimation(AnimationBundle):
    """For NPCs or menus: Slices a large image into individual frames."""
    def __init__(self, name, out_dir, sheet_path, cols, rows, fps=30.0):
        super().__init__(name, out_dir, fps)
        self.sheet_path = sheet_path
        self.cols = cols
        self.rows = rows
        self._extract_frames()

    def _extract_frames(self):
        # Here would be the Pillow logic that slices the spritesheet into
        # individual images and stores them in self.frames.
        # (Placeholder for the actual image processing)
        pass 

# --- EXAMPLE USAGE ---
if __name__ == "__main__":
    # Suppose we have generated 20 images for a smoke effect
    smoke = RandomStartEffect(name="industry_smoke", out_dir="./assets/animations", fps=15.0)
    # Here we would call smoke.add_frame(...) in a loop
    # smoke.compile_ani()
```

3. How the Scripts Create the Folder Structure for the "Master"

When you use this framework, your Python script will ultimately generate exactly the structure that the Vega Strike engine expects:

```text
/my_asset_folder/animations/
│
├── explosion_aera/          <-- Folder (created by AnimationBundle)
│   ├── explosion_aera.ani   <-- Descriptor (created by compile_ani)
│   ├── frame_01.png
│   ├── frame_02.png
│   └── frame_03.png
│
├── industry_smoke/          <-- Folder
│   ├── industry_smoke.ani
│   ├── smoke_01.png
│   ├── smoke_02.png
│   └── ...
│
└── radar_sweep/
    ├── radar_sweep.ani
    └── ...
```
