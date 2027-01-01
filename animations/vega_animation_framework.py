import os
import math
import random
from PIL import Image, ImageDraw

# ==========================================
# 1. DIE BASIS-KLASSE (Die Fabrik-Verwaltung)
# ==========================================
class AnimationBundle:
    def __init__(self, name, out_dir, fps=30.0):
        self.name = name
        self.out_dir = os.path.join(out_dir, name)
        self.fps = fps
        self.frames = []
        
        if not os.path.exists(self.out_dir):
            os.makedirs(self.out_dir)

    def add_frame(self, image_obj, frame_name):
        target_path = os.path.join(self.out_dir, frame_name)
        image_obj.save(target_path)
        self.frames.append(frame_name)

    def compile_ani(self, options=None):
        ani_path = os.path.join(self.out_dir, f"{self.name}.ani")
        with open(ani_path, "w") as f:
            opt_str = ",".join(options) if options else ""
            f.write(f"{len(self.frames)} {self.fps} {opt_str}\n")
            for frame in self.frames:
                f.write(f"{frame}\n")
        print(f"[{self.name}] .ani erstellt ({len(self.frames)} Frames).")

# ==========================================
# 2. SPEZIALISIERTE KLASSEN (Die Tricks)
# ==========================================

class LoopingEffect(AnimationBundle):
    """Für Radar, Rauch, Static: Endlose Wiederholung."""
    def compile_ani(self):
        super().compile_ani(options=["forceLoop"])

class OneShotEffect(AnimationBundle):
    """Für Explosionen, Türen: Spielt einmal, hält den letzten Frame."""
    def compile_ani(self):
        if self.frames:
            # Trick: Den letzten Frame 5-mal anhängen, damit er "hält"
            self.frames.extend([self.frames[-1]] * 5) 
        super().compile_ani(options=["forceNoLoop"])

class RandomStartEffect(AnimationBundle):
    """Für Funken, Rauch: Jeder Effekt im Raum startet zufällig."""
    def compile_ani(self):
        super().compile_ani(options=["startRandom", "forceLoop"])

class PingPongEffect(AnimationBundle):
    """Für Blinklichter, Atmen (NPCs): Spielt vorwärts und rückwärts."""
    def compile_ani(self):
        # Die Liste der Frames wird verdoppelt, aber der letzte und erste Frame
        # werden ausgelassen, um einen flüssigen Übergang zu schaffen.
        # Aus [1,2,3] wird [1,2,3,2,1]
        if len(self.frames) > 2:
            reversed_frames = self.frames[-2:0:-1]
            self.frames.extend(reversed_frames)
        super().compile_ani(options=["forceLoop"])

class MenuFadeEffect(AnimationBundle):
    """Für Menü-Übergänge: Nutzt die Engine-Interpolation für weiche Fades."""
    def compile_ani(self):
        super().compile_ani(options=["interpolateFrames", "forceNoLoop"])

# ==========================================
# 3. DIE PROZEDURALEN GENERATOREN (Die Maler)
# ==========================================

def generate_sparks(anim_bundle, num_frames=20, width=64, height=64):
    """Malt Funken (Partikel) und füttert die AnimationBundle-Klasse."""
    particles = [(width//2, height//2, random.uniform(-2, 2), random.uniform(-4, -1), 255) for _ in range(20)]
    
    for f in range(num_frames):
        img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        for i, (x, y, dx, dy, alpha) in enumerate(particles):
            # Bewegen und Schwerkraft anwenden
            x += dx
            y += dy
            dy += 0.2 # Schwerkraft
            alpha = max(0, alpha - 15) # Ausbleichen
            
            if alpha > 0:
                draw.ellipse([(x, y), (x+2, y+2)], fill=(255, 255, 100, alpha))
                particles[i] = (x, y, dx, dy, alpha)
                
        anim_bundle.add_frame(img, f"spark_{f:03d}.png")

def generate_smoke(anim_bundle, num_frames=30, width=128, height=128):
    """Malt Rauch (wabernde Kreise) und füttert die AnimationBundle-Klasse."""
    for f in range(num_frames):
        img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Rauch steigt auf und wird breiter/transparenter
        progress = f / num_frames
        radius = 10 + (progress * 40)
        alpha = int(200 * (1 - progress))
        y_offset = int(progress * 50)
        
        # Mehrere Kreise für den wabernden Look
        for _ in range(5):
            ox = random.randint(-10, 10)
            oy = random.randint(-10, 10)
            draw.ellipse(
                [(width//2 - radius + ox, height//2 - radius + oy + y_offset), 
                 (width//2 + radius + ox, height//2 + radius + oy + y_offset)],
                fill=(100, 100, 100, alpha)
            )
            
        anim_bundle.add_frame(img, f"smoke_{f:03d}.png")

# ==========================================
# 4. BEISPIEL: SO WIRD ES BENUTZT
# ==========================================
if __name__ == "__main__":
    OUTPUT_DIR = "./assets/animations"
    
    # 1. Werft-Funken (Startet zufällig, wiederholt sich endlos)
    sparks = RandomStartEffect("shipyard_sparks", OUTPUT_DIR, fps=24.0)
    generate_sparks(sparks)
    sparks.compile_ani()
    
    # 2. Industrie-Rauch (Endlosschleife)
    smoke = LoopingEffect("factory_smoke", OUTPUT_DIR, fps=15.0)
    generate_smoke(smoke)
    smoke.compile_ani()
    
    # 3. Explosion (Nur einmal abspielen und halten)
    explosion = OneShotEffect("ship_explosion", OUTPUT_DIR, fps=30.0)
    # Hier würden wir generate_explosion(explosion) aufrufen...
    # explosion.compile_ani()
    
    # 4. Blinkendes Warnlicht (Ping-Pong)
    warning_light = PingPongEffect("hazard_blink", OUTPUT_DIR, fps=10.0)
    # Hier würden wir generate_warning_light(warning_light) aufrufen...
    # warning_light.compile_ani()
