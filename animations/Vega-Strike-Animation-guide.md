General Description

In the animations/ directory, 27 animation bundles are stored. There, .ani usually designates a directory containing image material, not a single animation file. The contents range from numbered PNG image sequences and individual BMPs to JPG and PNG images for loading and communication views.

According to README.rst, an ANI text file describes image offset, image count, and time interval as well as the order of the images. The README also notes that not every directory contains such a file. This is clearly true for the current inventory: only four of the 27 bundles actually contain an .ani text descriptor. For the two communication animations, there are 20 entries with repeated image names; the two splash descriptors each reference a single JPG.

Preliminary Categories

Category Examples Observation
Effects for Combat and Spaceships explosion_aera, explosion_orange, explosion_rlaan, explosion_wave, shield_flicker, shield_ripple, thrust1, warp, streak, mass_driver Mostly numbered image sequences; names suggest explosions, shields, propulsion, warp, and weapons. However, mass_driver contains only one BMP.
Blink and Status Indicators blink, bluelight, greenlight, redlight, whitelight, scan_complete Colored blink sequences as well as an image sequence for scan feedback.
Communication and Character Images com_dispute_merchant, com_dispute_socialist, com_tutorial_oswald Small image sets; two bundles include an ANI file and additional source files. The animations likely serve communication displays; this is inferred from names and inventory.
Interference and Noise static, static_round Each a series of 20 noise images; plausibly an interference or static effect.
Loading, Splash, and Selection Images load_screen, load_splash, splash_andolian, splash_tumpy, locationselect, locationselect_up Mostly image material for loading/splash views or alternative selection states; often single images rather than animated.

Yes — in Assets-Production and in the engine code, there are significantly more concrete clues than in the previous overview. However, a current, complete .ani specification is not available in one place there: the production README is explicitly marked as probably outdated and barely addresses animations. The README in Assets-Masters describes the basic structure; the actual processing can be seen in the engine loader.

Structure: An .ani usually resides in a directory of the same name. After two header lines, the frame entries follow: count and time per frame, then the image files in playback order. The engine parser also supports options such as interpolateFrames, forceLoop, forceNoLoop, startRandom, and video. For example: load_splash.ani contains 3 30.0 startRandom,video and three image names.

Playback: Repeated image names are useful and hold an image over multiple frames. blink.ani, for example, has many entries for the last image — the animation therefore lingers at the end instead of simply showing a new image every frame. By default, looping for engine animations depends on the call; options in the descriptor can override this.

Integration into the Engine: AnimatedTexture loads the .ani as an animation text file and provides the textures listed therein. The separate Animation class uses the same file as an animated surface in space; it reads the first numeric line as dimensions. The first line is therefore context-dependent: the Assets-Masters README describes it as texture offset, while the engine uses it for the surface size in Animation, and AnimatedTexture reads the values but does not use them further. It should therefore not be universally understood as a universal offset specification.

Production Formats: In Assets-Production, many frames are stored as .texture, while communication images are stored as .image. The Assets-Masters README also describes the conversion of PNGs into production textures. However, animations/Makefile.am lists only a few subdirectories and is not a complete overview of the animation inventory.

The engine details are in ani_texture.cpp, and for spatial animation integration in animation.cpp.
