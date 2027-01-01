// ---------------------------------------------------------------------------
// Space3D
// Free POV-Ray script for space scenes rendering
// Copyright (C) 2005-2008 Pyramid
// Contact: pedrabella@sapo.pt
// Internet: http://space3d.no.sapo.pt/
//
// This script is distributed with ABSOLUTELY NO WARRANTY;
// See the GNU General Public License for more details,
// which can be found in doc/SPACE3D_LICENSE.txt
//
// Persistence of Vision Ray Tracer Scene Description File
// File       : shield_preview.pov
// Description: Scene collection for shield.inc
// Version    : 0.08
// Date       : 2008-05-31
// Author     : Pyramid
// Scale      : 1 POV Unit = 1km
// ---------------------------------------------------------------------------
// For transparency and 1:1 image ratio Render with command line options:
// +UA +FN +H512 +W512 +A0.3
// povray planet_preview.ini +Iplanet_preview.pov

// ---------------------------------------------------------------------------
// Global Settings
// ---------------------------------------------------------------------------
#version 3.6;

// ---------------------------------------------------------------------------
// Prerequisites
// ---------------------------------------------------------------------------

#declare SCENE_NUMBER = 27; // range 1-27
#declare SHIELD_SEED = frame_number;

#declare show_debug = false;
#declare create_logfile = false;

// ---------------------------------------------------------------------------
// Include Files
// ---------------------------------------------------------------------------
#include "rand.inc" // random number generation macros

// ---------------------------------------------------------------------------
// Macros
// ---------------------------------------------------------------------------
#macro IRand(Min,Max,Stream)
   (int(rand(Stream)*(Max-Min+1)) + Min)
#end

// ---------------------------------------------------------------------------
// Scene Preview
// ---------------------------------------------------------------------------

// vegastrike target shield - medium-cockpit
#if (SCENE_NUMBER = 27)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 1.5;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.800, 0.600, 0.600>; //yellow
   #declare SHIELD_FACE_OCTET = false;
   #declare CAMERA = 6; // 6=face; 7=dual; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// vegastrike target shield - heavy-cockpit
#if (SCENE_NUMBER = 26)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 1.5;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.800, 0.400, 0.400>; //yellow
   #declare SHIELD_FACE_OCTET = false;
   #declare CAMERA = 6; // 6=face; 7=dual; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// vegastrike target shield - bomber-cockpit
#if (SCENE_NUMBER = 25)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 1.5;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.800, 0.800, 0.200>; //yellow
   #declare SHIELD_FACE_OCTET = false;
   #declare CAMERA = 6; // 6=face; 7=dual; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// vegastrike target shield - rlaan-cockpit
#if (SCENE_NUMBER = 24)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 0.95;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.600, 0.400, 0.600>; //violet
   #declare SHIELD_FACE_OCTET = false;
   #declare CAMERA = 6; // 6=face; 7=dual; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// vegastrike target shield - light-cockpit
#if (SCENE_NUMBER = 23)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 1.5;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.400, 0.600, 0.500>; //green
   #declare SHIELD_FACE_OCTET = false;
   #declare CAMERA = 6; // 6=face; 7=dual; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// vegastrike target shield - disabled-cockpit
#if (SCENE_NUMBER = 22)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 1.5;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.400, 0.400, 0.500>; //gray
   #declare SHIELD_FACE_OCTET = false;
   #declare CAMERA = 6; // 6=face; 7=dual; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// flattened shield (vegastrike quad target shield)
#if (SCENE_NUMBER = 21)
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2; //4faces
   #declare SHIELD_FLATNESS = 1.5;
   #declare SHIELD_THICKNESS = 0.490;
   #declare SHIELD_COLOR = rgb <0.400, 0.400, 0.500>; //violet
   #declare CAMERA = 8; // 6=texture; 8=quad
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6)+0.2;
   #include "shield.inc"
#end

// vegastrike rlaan cockpit armor - back
#if (SCENE_NUMBER = 20)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3; //8 faces
   #declare SHIELD_FLATNESS = 0.9;
   #declare SHIELD_THICKNESS = 0.45;
   #declare SHIELD_COLOR = rgb <0.005, 0.001, 0.070>;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6);
   #include "shield.inc"
#end

// vegastrike medium cockpit armor - front
#if (SCENE_NUMBER = 19)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 2;
   #declare SHIELD_THICKNESS = 0.55;
   #declare SHIELD_COLOR = rgb <0.593, 0.002, 0.001>; //dark red
   #include "shield.inc"
#end

// vegastrike light cockpit armor - back
#if (SCENE_NUMBER = 18)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 10;
   #declare SHIELD_THICKNESS = 0.455;
   #declare SHIELD_COLOR = rgb <0.693, 0.037, 0.048>; //light red
   #include "shield.inc"
#end

// vegastrike heavy cockpit armor - back
#if (SCENE_NUMBER = 17)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 1.2;
   #declare SHIELD_THICKNESS = 0.51;
   #declare SHIELD_COLOR = rgb <0.050, 0.572, 0.001>; //grass green
   #include "shield.inc"
#end

// vegastrike bomber cockpit armor - back
#if (SCENE_NUMBER = 16)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*1000, SHIELD_RADIUS*500, -SHIELD_RADIUS*100>;
   #declare sun = light_source { sun_location color rgb <0,1,0> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 1;
   #declare SHIELD_THICKNESS = 0.49;
   #declare SHIELD_COLOR = rgb <0.001, 0.08, 0.02>; //green
   #include "shield.inc"
#end

// vegastrike disabled cockpit armor - back
#if (SCENE_NUMBER = 15)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);

   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }

   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 3;
   #declare SHIELD_THICKNESS = 0.55;
   #declare SHIELD_COLOR = rgb <0.492, 0.055, 0.00>; //bright orange
   #include "shield.inc"
#end

// vegastrike rlaan cockpit armor - front
#if (SCENE_NUMBER = 14)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 0.9;
   #declare SHIELD_THICKNESS = 0.45;
   #declare SHIELD_COLOR = rgb <0.010, 0.001, 0.250>;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6);
   #include "shield.inc"
#end

// flattened shield (vegastrike rlaan cockpit)
#if (SCENE_NUMBER = 13)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2;
   #declare SHIELD_FLATNESS = 0.85;
   #declare SHIELD_THICKNESS = 0.45;
   //#declare SHIELD_COLOR = rgb <0.200, 0.080, 0.459>; //violet
   #declare SHIELD_COLOR = rgb <0.200, 0.100, 1.0>; //violet
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare CAMERA_DISTANCE = -SHIELD_RADIUS*(3.1+(SHIELD_FLATNESS-1)/6);
   #include "shield.inc"
#end

// flattened armor (vegastrike bomber cockpit) - front
#if (SCENE_NUMBER = 12)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 1;
   #declare SHIELD_THICKNESS = 0.49;
   #declare SHIELD_COLOR = rgb <0.001, 0.1, 0.001>; //green
   #include "shield.inc"
#end

// flattened shield (vegastrike bomber cockpit)
#if (SCENE_NUMBER = 11)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 1;
   #declare SHIELD_FLATNESS = 1;
   #declare SHIELD_THICKNESS = 0.49;
   #declare SHIELD_COLOR = rgb <0.001, 0.001, 1.0>; //blue
   #include "shield.inc"
#end

// vegastrike heavy cockpit armor - front
#if (SCENE_NUMBER = 10)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 1.2;
   #declare SHIELD_THICKNESS = 0.51;
   #declare SHIELD_COLOR = rgb <0.173, 0.772, 0.018>; //grass green
   #include "shield.inc"
#end

// flattened shield (vegastrike heavy cockpit)
#if (SCENE_NUMBER = 9)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2;
   #declare SHIELD_FLATNESS = 1.3;
   #declare SHIELD_THICKNESS = 0.49;
   #declare SHIELD_COLOR = rgb <0.820, 0.599, 0.031>; //yellow
   #include "shield.inc"
#end

// vegastrike medium cockpit armor - front
#if (SCENE_NUMBER = 8)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 2;
   #declare SHIELD_THICKNESS = 0.55;
   #declare SHIELD_COLOR = rgb <0.193, 0.010, 0.005>; //dark red
   #include "shield.inc"
#end

// flattened shield (vegastrike medium cockpit)
#if (SCENE_NUMBER = 7)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2;
   #declare SHIELD_FLATNESS = 2;
   #declare SHIELD_THICKNESS = 0.52;
   #declare SHIELD_COLOR = rgb <0.537, 0.218, 0.120>; //orange
   #include "shield.inc"
#end

// flattened armor (vegastrike light cockpit) - front
#if (SCENE_NUMBER = 6)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 10;
   #declare SHIELD_THICKNESS = 0.455;
   #declare SHIELD_COLOR = rgb <0.393, 0.077, 0.086>; //light red
   #include "shield.inc"
#end

// flattened shield (vegastrike light cockpit)
#if (SCENE_NUMBER = 5)
   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);
   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }
   #declare SHIELD_TYPE = 2;
   #declare SHIELD_FLATNESS = 10;
   #declare SHIELD_THICKNESS = 0.455;
   #declare SHIELD_COLOR = rgb <0.529, 0.831, 0.184>; //viper green
   #include "shield.inc"
#end

// random color
#if (SCENE_NUMBER = 4)

   #declare show_debug = false;
   #declare create_logfile = true;
   #declare RENDER_QUALITY = 0;
   #declare SeedH = seed(114+SHIELD_SEED);

   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 8; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }

   #declare SHIELD_TYPE = 2;
   #declare SHIELD_FLATNESS = frame_number; //3;
   #declare SHIELD_THICKNESS = 0.5;
   //#declare SHIELD_COLOR = rgb <RRand(0,1,SeedH), RRand(0,1,SeedH), RRand(0,1,SeedH)>; //random
   //nice colors
   #declare SHIELD_COLOR = rgb <0.6, 0.8, 1.0>; //light blue
   //#declare SHIELD_COLOR = rgb <0.2, 0.2, 1.0>; //blue
   //#declare SHIELD_COLOR = rgb <1.0, 0.2, 0.3>; //red
   //#declare SHIELD_COLOR = rgb <0.2, 1.0, 0.2>; //green
   //#declare SHIELD_COLOR = rgb <0.040, 0.804, 0.199>; //green
   //#declare SHIELD_COLOR = rgb <0.107, 0.810, 0.767>; //blue-green
   //#declare SHIELD_COLOR = rgb <0.529, 0.831, 0.184>; //viper green
   //#declare SHIELD_COLOR = rgb <0.373, 0.872, 0.018>; //grass green
   //#declare SHIELD_COLOR = rgb <0.564, 0.612, 0.023>; //yellow-green
   //#declare SHIELD_COLOR = rgb <0.400, 0.190, 0.859>; //violet
   //#declare SHIELD_COLOR = rgb <0.327, 0.016, 0.935>; //rosy violet
   //#declare SHIELD_COLOR = rgb <0.490, 0.290, 0.779>; //light violet
   //#declare SHIELD_COLOR = rgb <0.749, 0.036, 0.352>; //dark rose
   //#declare SHIELD_COLOR = rgb <0.848, 0.064, 0.194>; //red slightly blue
   //#declare SHIELD_COLOR = rgb <0.593, 0.077, 0.186>; //light red
   //#declare SHIELD_COLOR = rgb <0.437, 0.118, 0.020>; //orange
   //#declare SHIELD_COLOR = rgb <0.692, 0.105, 0.027>; //bright orange
   //#declare SHIELD_COLOR = rgb <0.015, 0.098, 0.603>; //plain blue
   //#declare SHIELD_COLOR = rgb <0.125, 0.201, 0.687>; //pale blue
   //#declare SHIELD_COLOR = rgb <0.079, 0.345, 0.605>; //aquamarine
   //#declare SHIELD_COLOR = rgb <0.501, 0.365, 0.022>; //dark yellow
   //#declare SHIELD_COLOR = rgb <0.004, 0.023, 0.360>; //dark blue
   //#declare SHIELD_COLOR = rgb <0.820, 0.599, 0.031>; //yellow
   //#declare SHIELD_COLOR = rgb <0.884, 0.845, 0.033>; //light yellow
   //#declare SHIELD_COLOR = rgb <>; //
   #include "shield.inc"

#end

// flattened armor (vegastrike disabled cockpit) - front
#if (SCENE_NUMBER = 3)

   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SHIELD_FACE_OCTET = true;
   #declare SeedH = seed(114+SHIELD_SEED);

   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }

   #declare SHIELD_TYPE = 3;
   #declare SHIELD_FLATNESS = 3;
   #declare SHIELD_THICKNESS = 0.55;
   #declare SHIELD_COLOR = rgb <0.692, 0.105, 0.027>; //bright orange
   #include "shield.inc"

#end

// flattened shield (vegastrike disabled cockpit)
#if (SCENE_NUMBER = 2)

   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 1;
   #declare SeedH = seed(114+SHIELD_SEED);

   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 6; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }

   #declare SHIELD_TYPE = 2;
   #declare SHIELD_FLATNESS = 3;
   #declare SHIELD_THICKNESS = 0.54;
   #declare SHIELD_COLOR = rgb <0.125, 0.201, 0.687>; //pale blue
   #include "shield.inc"

#end

// completely round shield
#if (SCENE_NUMBER = 1)

   #declare show_debug = false;
   #declare create_logfile = false;
   #declare RENDER_QUALITY = 0;
   #declare SeedH = seed(112+SHIELD_SEED);

   #declare SHIELD_RADIUS = 1;
   #declare CAMERA = 8; // 6=texture; 8=full
   #declare sun_location = <SHIELD_RADIUS*100, SHIELD_RADIUS*50, -SHIELD_RADIUS*10>;
   #declare sun = light_source { sun_location color rgb <1,1,1> } 
   light_source { sun }

   #declare SHIELD_TYPE = 1;
   #declare SHIELD_COLOR = rgb <0.2, 0.2, 1.0>; //blue
   #include "shield.inc"

#end

//EOF