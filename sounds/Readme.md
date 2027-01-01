Vega Strike Master-Sound-Assets (Assets-Masters/sounds/) – Technical Documentation & User Manual
1. Overview
The pictured folder (/home/albert/test-assets/Assets-Masters/sounds/) contains the Vega Strike master sound assets (SFX) – the source audio files for weapons, shields, engines, explosions, warp/VDU tones, and tutorial voice lines.

The files are stored in uncompressed WAV format (.wav), alongside packed archive files (.tar.gz, e.g. lockwarning.tar.gz) and one subfolder (com_tutorial_oswald). In the game itself, these sources are loaded via the sound configuration (sounds.json / audio database) and the engine audio component (OpenAL/FFmpeg) and played on actions (firing, hits, docking, warning messages).

2. User Manual
2.1 What Is This Folder For?
Players / Preview: The .wav files can be played directly with any audio player to preview the sounds.

Modders / Sound Designers: This is where the source assets (masters) live from which game sounds are generated or replaced.

Developers: Reference for sound IDs and mapping to game events.

2.2 Playing Files (Linux/CLI)
bash
# Play a single file
aplay armorhit.wav
# or
ffplay -autoexit armorhit.wav
# or
mpv armorhit.wav
2.3 Replacing Individual Sounds (Modding Workflow)
Back up the original (e.g. armorhit.wav → armorhit.wav.bak).

Create a new audio file in the same format (see 2.4).

Overwrite the file or register it in the configuration.

Test in-game: fire a weapon, hit shield/hull, start engine, etc.

2.4 Recommended Audio Specifications for Replacement Files
Parameter	Recommendation
Format	WAV (PCM 16-bit) as master; in-game possibly OGG/FLAC/MP3
Channels	Mono for 3D-positioned SFX; stereo only for UI/music
Sample rate	44.1 kHz or 22.05 kHz
Bit depth	16-bit PCM
Loudness	Normalized to approx. −1 dBFS peak
Length	Short one-shots: 0.2–3 s; loops (engine/afterburner): seamless (mind loop points)
Looping	For engine_5.wav, afterburner.wav, ensure seamless repetition
2.5 Extracting the .tar.gz Archives
bash
tar -xzf lockwarning.tar.gz
tar -xzf missilelockwarning.tar.gz
Then check whether the contained files need to be converted (e.g. to .wav) and added to the sound master set.

2.6 Troubleshooting
Problem	Cause / Solution
Sound silent in-game	File missing/renamed, wrong format, or not registered in sounds.json/audio config
Clicks on loops	Loop points not set or file not seamless
3D positioning wrong	File is stereo instead of mono – convert to mono
Too quiet/loud	Normalize level (peak −1 dBFS), check engine volume
3. Technical Developer Documentation
3.1 Role in the Asset Workflow
text
Assets-Masters/sounds/*.wav            (source masters, uncompressed)
        │
        ▼  (build/conversion step: e.g. ffmpeg/sox, extract tar archives if needed)
Assets-Production/sounds/*             (game assets, possibly OGG/compressed)
        │
        ▼
Engine audio subsystem (OpenAL / FFmpeg)  +  sound mapping (sounds.json / audio config)
3.2 Observed Filenames & Presumed Mapping
File	Presumed In-Game Trigger
beam.wav, beam1.wav	Beam weapons firing / continuous beam
Laser.wav	Laser shot
ION.WAV	Ion weapon
Particle.wav	Particle weapon
Neutron.wav, Tachyon.wav	Heavy beam/energy weapons
MASS.WAV	Mass driver shot
bolt.wav	Bolt/projectile weapon
explosion.wav, explosion2.wav, EXPLOSIONPROMISING.wav	Explosions (various sizes/classes)
Gorgon.wav	Special missile/weapon ("Gorgon")
shieldhit.wav, shieldhit2.wav	Shield hit
armorhit.wav	Armor/hull hit
afterburner.wav	Afterburner
engine_5.wav	Engine loop (variant 5)
cloak.wav	Cloak on/off
electricity.wav, Flux.wav	Energy/lightning/flux effects
missile_3.wav	Missile launch
locked.wav, locking.bak.wav	Target lock acquired / in progress
lockwarning.tar.gz, missilelockwarning.tar.gz	Raw/archive sources for lock warnings
sfx07c.wav, sfx43.wav	Generic numbered SFX (UI/ambient)
vdu_a.wav … vdu_d.wav	VDU keyboard clicks (4 variants)
com_tutorial_oswald/	Tutorial voice pack (speaker Oswald)
3.3 Integration Notes for Developers
Format compatibility: Check whether the engine accepts WAV directly or whether conversion to a compressed format (e.g. OGG) is required. Typical conversion:

bash
ffmpeg -i input.wav -c:a libvorbis -q:a 4 output.ogg
Sound registration: Files must be linked to the respective trigger in the sound configuration (e.g. sounds.json / faction/weapon config).

Looping: For endless sounds (engine_5.wav, afterburner.wav), loop metadata or engine-side loop flags must be set.

3D audio: Prefer mono; the engine positions the source in space.

Loudness consistency: Normalize all WAVs to a uniform level to avoid jumps between weapon/hit sounds.

Archive files: Extract .tar.gz sources, review, and optionally move them into the standard WAV master set.

3.4 Dependencies / Tools
Tool	Purpose
ffmpeg / sox	Conversion, normalization, trimming
aplay / ffplay / mpv	Auditioning
tar	Extracting the .tar.gz archives
Audacity	Visual editing, loop points, effects
4. Summary
Aspect	Key Statement
What is it?	Master sound effect sources (WAV) for Vega Strike
Contents	33 files + 1 tutorial voice folder (com_tutorial_oswald)
Categories	Weapons, explosions, shield/hull hits, engines, missiles/lock, systems (cloak/energy), VDU UI, tutorial voice
Archive files	lockwarning.tar.gz, missilelockwarning.tar.gz must be extracted
Format	WAV (PCM), mono for 3D SFX, normalize to −1 dBFS
Integration	Bind to the engine via sound config/trigger mapping
Modding	Back up files, replace in the matching format, test in-game