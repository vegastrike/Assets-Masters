Vega Strike Voice & Audio System – Technical Documentation & User Manual
1. Overview
The present files document the voice and audio system of Vega Strike: voice recordings (barks/dialog lines), news footers, anchor headers, and the associated post-production recipes. They are relevant for developers (integration, modding) and users (recording, editing, integration).
1.1 File Categories
Category
Files
Purpose
Faction voice scripts
andolian.txt, aera_transcript.txt, highborn-script.txt, hunter_script.txt, lihw.txt, mechanist.txt, merchant.txt, merchant_guild_citizen.txt, militia_script.txt, rlaan_script.txt, unadorned.txt
Dialog lines (barks) per faction/role
GNN news
headers.txt, news_footers.txt, GNN_beachhead.txt, preexisting_news.txt
News intro, outro, sample report, text news
Audio post-production
Contained in the voice scripts (Audacity chains)
Sound character per faction
Translation/lore notes
aera_transcript.txt (Editor's Notes), rlaan_script.txt (arthropod note)
Production notes

2. User Manual
2.1 For Players / Modders: What Are These Files?
    • Voice scripts contain the text lines that NPCs speak in the game (greeting, warning, attack, docking, death).
    • GNN files provide the news framework: header (intro), footer (outro), sample report, and text news.
    • Post-production notes describe how recordings are sonically altered (e.g., robot voice for Mechanists, alien click sounds for Rlaan).
2.2 Dialog Line Types (Barks)
Each faction file typically contains the following categories:
Category
Example (Militia)
Greeting
"Good day, citizen."
Smalltalk
"How's business?"
Friendly
"Good to see you again, citizen."
Neutral
"Communications link is open."
Hostile
"I will kill you and all of your pirate friends."
Combat
"Cease your fire! I am not your enemy!"
Death
"It appears we have something in common, privateer..."
Docking
"Docking operation complete. You're free of the docking clamps."
Scan
"No contraband detected: You may proceed."
Landing
"Request Clearance To Land."
2.3 GNN News System
Flow of a news item:
text
Copy
Download
[HEADER]  →  [NEWS TEXT]  →  [FOOTER]
    • Header (headers.txt): 5 variants, e.g. "The following is a GNN special report."
    • Footer (news_footers.txt): 21 variants, always prefixed with "GNN --", e.g. "GNN -- Where the action is".
    • Sample report (GNN_beachhead.txt): complete script with NARRATOR, ANCHOR, REPORTER, music/SFX cues.
    • Text news (preexisting_news.txt): 27 items (e.g. "TEENAGE BOY OUTSMARTS SYSTEM", "VICTORY AT RACENE STAR").
Rule: A footer consists of the "GNN" phrase + exactly one matching footer. Authors may omit the footer.
2.4 Recording Workflow (User)
    1. Select text (e.g. a line from militia_script.txt).
    2. Record with a speaking voice (microphone, quiet environment).
    3. Post-production according to the faction-specific Audacity chain (see 3.4).
    4. Export as mono WAV/OGG, normalized to full volume.
    5. Name according to convention (e.g. militia_greeting_01.ogg).
    6. Integrate into the faction voice configuration (engine-side).
2.5 Faction Sound Character (Overview)
Faction
Voice
Post-Production
Aera
MS Narrator (Michael, Pitch 4, Tempo 5) + alien track
Humpback whale songs, tempo 350%, pitch −1 octave; alien at 25% of translator volume
Rlaan
4 voices (DTMF tones)
4 mouthparts, DTMF from first 9–15 letters, 1 s, 95% tone/5% silence, tempo/pitch −87%, −7 dB
Mechanist
Paolo D'Emilio
Pitch −2 semitones, C* ChorusI (11.875, 1, 1.25, 1, 0.25, 0.725), tempo +30% (+25% for fast lines)
Andolian
Paolo D'Emilio
Phaser (20 phases, dry/wet 50%, LFO 2 Hz, phase 100, depth 100, feedback 40)
LIHW
Paolo D'Emilio
Standard chain (2× noise/click, low/high-pass, leveller)
Merchant
Paolo D'Emilio
Standard chain (radio equalizer)
Merchant Guild Citizen
Lisa Willadsen
Standard chain
Militia
Lisa Willadsen
Standard chain
Highborn
Don "Turbo" Willadsen
Standard chain
Hunter
Don "Turbo" Willadsen
Standard chain
Unadorned
Don "Turbo" Willadsen
Standard chain
2.6 Mood Codes (Rlaan)
In rlaan_script.txt, prefixes indicate the mood:
Code
Meaning
+
friendly
-
hostile
x
neutral

3. Developer Documentation
3.1 Data Model
text
Copy
Download
Faction
 ├── voice_script (txt)        → list of barks
 ├── post_production_recipe    → Audacity chain (text description)
 └── mood_tags (optional)      → e.g. +, -, x (Rlaan)

NewsSystem
 ├── headers.txt               → 5 intro variants
 ├── news_footers.txt          → 21 outro variants (GNN prefix)
 ├── GNN_beachhead.txt         → script template (NARRATOR/ANCHOR/REPORTER + cues)
 └── preexisting_news.txt      → 27 text items (title: text)
3.2 Bark Categories (Implicitly Derivable from the Files)
The scripts are not formally tagged but follow a recognizable schema:
    1. Greeting – "Good day, citizen."
    2. Smalltalk – "How's business?"
    3. Friendly – "Good to see you again, citizen."
    4. Neutral – "Communications link is open."
    5. Hostile – "I will kill you and all of your pirate friends."
    6. Combat – "Cease your fire! I am not your enemy!"
    7. Death – "It appears we have something in common, privateer..."
    8. Docking – Standardized docking lines (identical in almost all factions)
    9. Scan – "No contraband detected: You may proceed."
    10. Landing – "Request Clearance To Land."
Recommendation: When integrating into the engine, these categories should be added as tags, e.g.:
text
Copy
Download
[greeting] Good day, citizen.
[hostile]  I will kill you and all of your pirate friends.
3.3 GNN Script Structure (Formal)
GNN_beachhead.txt shows the production format:
text
Copy
Download
Play "news" music
    NARRATOR
        <Text>
Fade out news music
    ANCHOR
        <Text>
Start battlefield background noise: <description>
    REPORTER
        <Text>
    ANCHOR
        <Text>
    REPORTER
        <Text>
    ANCHOR
        <Text>
End battlefield sounds
Fade in "news" music
    NARRATOR
        <Text>
Cue types:
Cue
Meaning
Play "news" music
Start music
Fade out news music
Fade out music
Fade in "news" music
Fade in music
Start battlefield background noise: ...
Start SFX layer
End battlefield sounds
Stop SFX layer
NARRATOR
Off-screen voice
ANCHOR
Studio moderator
REPORTER
Field correspondent
3.4 Post-Production Chains (Audacity)
Standard chain (LIHW, Merchant, Militia, Highborn, Hunter, Unadorned):
text
Copy
Download
1. Noise Removal
2. Click Removal
3. Low Pass Filter 15 kHz (defaults)
4. High Pass Filter 1000 Hz (defaults)
5. Leveller (heaviest)
6. Click Removal
7. Stereo Split → merged channels as mono
Merchant (additional):
text
Copy
Download
8. Low Pass Filter (One Pole) 9000 Hz
9. Equalization (amradio curve)
10. Click Removal
Plugin: cmt (Computer Music Toolkit, Debian package)
Mechanist:
text
Copy
Download
1–6 as standard
7. Pitch down 2 semitones
8. C* ChorusI mono (11.875, 1, 1.25, 1, 0.25, 0.725)
9. Click Removal
10. Tempo +30% (+25% for fast lines)
11. Stereo Split → one channel as mono
Plugin: caps (C* Audio Plugin Suite, Debian package)
Andolian:
text
Copy
Download
1–6 as standard
7. Phaser (20 phases, dry/wet 50%, LFO 2 Hz, LFO Phase 100, Depth 100, Feedback 40)
8. Stereo Split → merged channels as mono
Aera:
text
Copy
Download
Translator: MS Narrator (Michael, Pitch 4, Tempo 5)
Alien: Humpback whale songs, tempo 350%, pitch −1 octave
Mix: alien at 25% of translator volume
Silent passages: fill with interesting alien track
Unintelligible words: mute alien track
Acceptance: eyes closed → translator understandable, alien consciously perceptible
Rlaan:
text
Copy
Download
4 voices (4 mouthparts)
DTMF tones from first 9–15 letters, 1 s, 95% tone / 5% silence
Tempo/pitch −87%, amplify −7 dB
3.5 Integration into the Engine (Developer)
Proposed manifest (e.g. voice/faction_militia.xml):
xml
Copy
Download
Run
<voice faction="militia" speaker="Lisa Willadsen">
  <bark category="greeting" file="militia_greeting_01.ogg"/>
  <bark category="smalltalk" file="militia_smalltalk_01.ogg"/>
  <bark category="hostile"  file="militia_hostile_01.ogg"/>
  <bark category="combat"   file="militia_combat_01.ogg"/>
  <bark category="death"    file="militia_death_01.ogg"/>
  <bark category="docking"  file="militia_docking_01.ogg"/>
  <bark category="scan"     file="militia_scan_01.ogg"/>
  <bark category="landing"  file="militia_landing_01.ogg"/>
</voice>
GNN manifest:
xml
Copy
Download
Run
<news>
  <headers>
    <header id="1" text="The following is a public service announcement."/>
    <header id="2" text="And now, for a public service announcement."/>
    <header id="3" text="The following is a GNN special report."/>
    <header id="4" text="We now go live to the GNN news center..."/>
    <header id="5" text="And now, a Galactic News Network update."/>
  </headers>
  <footers>
    <footer id="1" text="GNN -- Where the action is"/>
    <!-- ... 21 footers ... -->
  </footers>
</news>
Playback rule (engine):
    1. Choose header at random.
    2. Play news text.
    3. Choose footer at random (or omit).
    4. Always prepend the "GNN" phrase (audio asset GNN.ogg).
3.6 Naming Conventions (Recommended)
Element
Schema
Example
Bark
<faction>_<category>_<nn>.ogg
militia_hostile_01.ogg
GNN header
gnn_header_<nn>.ogg
gnn_header_03.ogg
GNN footer
gnn_footer_<nn>.ogg
gnn_footer_07.ogg
GNN phrase
gnn_phrase.ogg
–
News report
gnn_news_<slug>.ogg
gnn_news_beachhead.ogg
3.7 Technical Specifications (Audio)
Parameter
Recommendation
Format
OGG Vorbis (or WAV for master)
Channels
Mono (for 3D positioning)
Sample rate
44.1 kHz
Bitrate
≥ 96 kbps (OGG)
Normalization
Peak −1 dBFS
Bark length
1–5 s
GNN report length
30–90 s
3.8 Quality Control
    • Intelligibility: Check Aera mix with eyes closed (translator clear, alien present).
    • Consistency: All barks of a faction through the same Audacity chain.
    • Loudness: Uniform leveller setting per faction.
    • Mono compatibility: Stereo split → mono to avoid phase cancellation.
    • Cue fidelity: Produce GNN scripts exactly in cue order.
3.9 Extension: Adding a New Faction
    1. Create script file <faction>.txt (barks by category).
    2. Document post-production chain (Audacity).
    3. Record, edit, export (<faction>_<category>_<nn>.ogg).
    4. Create manifest <faction>.xml.
    5. Register in engine faction configuration.
    6. Test: greeting, combat, docking, scan, death.
3.10 Extension: New GNN News Item
    1. Add text to preexisting_news.txt (format TITLE: TEXT).
    2. Optionally: create audio script following the GNN_beachhead.txt template.
    3. Assign header/footer (or omit).
    4. Export as gnn_news_<slug>.ogg and register in the news manifest.

4. Summary
Aspect
Key Statement
Purpose
Voice barks per faction + GNN news system
Barks
10 categories (Greeting … Landing), faction-specific sound chains
GNN
Header (5) + footer (21) + report script + text news (27)
Post-production
Audacity chains per faction (Standard, Merchant, Mechanist, Andolian, Aera, Rlaan)
Integration
XML manifests + naming convention + mono OGG
QC
Intelligibility, consistency, loudness, cue fidelity
Thus all present voice and news files are documented as a consistent audio system – with a user guide for recording/modding and a developer reference for integration and extension.

