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
// Persistence of Vision Ray Tracer Scene Description Include File
// File       : shield.inc
// Description: Simulation of a space ship shield
// Version    : 0.08
// Date       : 2008-05-28
// Author     : Pyramid
// Scale      : 1 POV Unit = 1km
// ---------------------------------------------------------------------------

// ---------------------------------------------------------------------------
// Global Settings
// ---------------------------------------------------------------------------
#version 3.6;
global_settings {
   assumed_gamma 1.0 //2.2
   max_trace_level 10
}

// ---------------------------------------------------------------------------
// Include Files
// ---------------------------------------------------------------------------
#include "rand.inc" // random number generation macros
#include "math.inc" // math function macros

// ---------------------------------------------------------------------------
// Macros
// ---------------------------------------------------------------------------
#macro IRand(Min,Max,Stream)
   (int(rand(Stream)*(Max-Min+1)) + Min)
#end

// ---------------------------------------------------------------------------
// User Settings
// ---------------------------------------------------------------------------
// Declare default values

#ifndef (SHIELD_RADIUS) #declare SHIELD_RADIUS = 1; #end
#ifndef (SHIELD_INTENSITY) #declare SHIELD_INTENSITY = 1.1; #end
#ifndef (SHIELD_COLOR) #declare SHIELD_COLOR = rgb <0.6, 0.8, 1.0>; #end
#ifndef (SHIELD_TRANSLATION) #declare SHIELD_TRANSLATION = <0, 0, 0>; #end
#ifndef (SHIELD_TYPE) #declare SHIELD_TYPE = 1; #end
#ifndef (SHIELD_FLATNESS) #declare SHIELD_FLATNESS = 1; #end
#ifndef (SHIELD_THICKNESS) #declare SHIELD_THICKNESS = 0.4; #end
#ifndef (SHIELD_FACE_OCTET) #declare SHIELD_FACE_OCTET = false; #end
#ifndef (SeedA) #declare SeedA = seed(14735+frame_number); #end
#declare image_part = 0;

// Quality Settings for test & sample or final rendering
#ifndef (RENDER_QUALITY)
   #declare RENDER_QUALITY = 1; // 0=fast; 1=full
#else
   #if (RENDER_QUALITY = 1)
      #declare RENDER_QUALITY = 1; // 0=fast; 1=full
   #else
      #declare RENDER_QUALITY = 0; // 0=fast; 1=full
   #end
#end

// ---------------------------------------------------------------------------
// Scene
// ---------------------------------------------------------------------------
#ifndef (show_debug)
  #declare show_debug = false;
#end
#ifndef (create_logfile)
   #declare create_logfile = false;
#end
#if (create_logfile)
   #if (defined(LogFile)=false)
      #fopen LogFile "gallery/shield.log"
      #if(frame_number<=1) write
      #else append
      #end
   #end
   #write(LogFile,"\n[Frame_",frame_number,"]\n")
#end

// ---------------------------------------------------------------------------
// Camera
// ---------------------------------------------------------------------------

// the following code is for stand-alone rendering only
/*
#ifndef (CAMERA)
  #debug "Planet.inc: camera not defined"
  #declare CAMERA = 4; // 1= full; 2= quarter; 3= closeup; 4= top; 5=right very close
  #debug concat("Planet.inc: camera ", str(CAMERA,4,4),"\n")
#end
*/

#ifdef (CAMERA)

#if (CAMERA = 1) // full distant camera
   camera {
     location <0, 0, -SHIELD_RADIUS*4>
     angle 50
     right <image_width,0,0> up <0,image_height,0>
   }    
#end

#if (CAMERA = 2) // quarter camera
   camera {
     location <0, 0, -SHIELD_RADIUS*4>
     look_at <SHIELD_RADIUS*0.6, SHIELD_RADIUS*0.6, 0>
     angle 20
   }    
#end

#if (CAMERA = 3) // closeup camera
   camera {
     location <0, 0, -SHIELD_RADIUS*4>
     look_at <SHIELD_RADIUS*0.8, SHIELD_RADIUS*0.5, 0>
     angle 10
   }    
#end

#if (CAMERA = 4) // up camera
   camera {
     location <0, 0, -SHIELD_RADIUS*4>
     look_at <SHIELD_RADIUS*0.1, SHIELD_RADIUS*0.8, 0>
     angle 10
   }    
#end

#if (CAMERA = 5) // right closeup camera
  camera {
    location <SHIELD_RADIUS, 0, -SHIELD_RADIUS*4>
    look_at <SHIELD_RADIUS, 0, 0>
    angle 5
  }    
#end

#if (CAMERA = 6) // image parts camera; rename _1>f, _2>r
  #declare image_part = mod(frame_number-1,2); //range [0-1] 
  camera {
      #ifndef (CAMERA_DISTANCE)
         location <0,0,-SHIELD_RADIUS*(3+(SHIELD_FLATNESS-1)/6)>
      #else
         location <0,0,CAMERA_DISTANCE>
      #end
      right <image_width,0,0> up <0,image_height,0>
      angle 43
  }    
#end

#if (CAMERA = 7) // dual shield view
   camera {
      #ifndef (CAMERA_DISTANCE)
         location <0,0,-SHIELD_RADIUS*(3+(SHIELD_FLATNESS-1)/6)>
      #else
         location <0,0,CAMERA_DISTANCE>
      #end
      right <image_width,0,0> up <0,image_height,0>
      angle 43
   }
#end

#if (CAMERA = 8) // quad shield view
   camera {
      //location <0,0,-SHIELD_RADIUS*SHIELD_FLATNESS*3.0> //flatness 1
      //location <0,0,-SHIELD_RADIUS*SHIELD_FLATNESS*1.55> //flatness 2
      //location <0,0,-SHIELD_RADIUS*SHIELD_FLATNESS*1.1> //flatness 3
      //location <0,0,-SHIELD_RADIUS*SHIELD_FLATNESS*0.9> //flatness 4
      #ifndef (CAMERA_DISTANCE)
         location <0,0,-SHIELD_RADIUS*(3+(SHIELD_FLATNESS-1)/6)>
      #else
         location <0,0,CAMERA_DISTANCE>
      #end
      right <image_width,0,0> up <0,image_height,0>
      angle 43
   }
#end

#declare surface_finish = finish { ambient 0.0 diffuse 1.0 }

#end //def camera

// ---------------------------------------------------------------------------
// Lights
// ---------------------------------------------------------------------------

#ifndef (sun)
   #declare sun_location = <SHIELD_RADIUS*2000, SHIELD_RADIUS*2000, -SHIELD_RADIUS*1000>;
   #declare sun = light_source {
      sun_location
      color rgb <1,1,1>
   }
   light_source { sun }
#end

// ---------------------------------------------------------------------------
// Shield Object
// ---------------------------------------------------------------------------

#switch (RENDER_QUALITY)
   #case (1)
      #declare iIntervals = 50;
      #declare iSamples = 50;
   #break
   #else
      #declare iIntervals = 10;
      #declare iSamples = 10;
   #break
#end

//emission with fade formula
#declare SHIELD_STEPS = 20;
#declare SHIELD_EXPONENT = -1.7;
#declare SHIELD_STRENGTH = 20;
#declare mShield =
media {
	emission 0.30 //<0.05,0.05,0.10>
	intervals iIntervals
	samples iSamples     // more: e.g.100 => smoother
	method 3
	density {
	  spherical
		color_map {
			[0.0 color rgb <0, 0, 0> filter 0 transmit 1] // outside
         #local I=1;#while(I<SHIELD_STEPS)
            #local POS = log(10*(I+1)/(SHIELD_STEPS+1));
            #local VAL = SHIELD_STRENGTH-SHIELD_STRENGTH*pow(1-POS,exp(SHIELD_EXPONENT));
            [(SHIELD_INTENSITY-1)*POS color SHIELD_COLOR*VAL/SHIELD_RADIUS filter 1 transmit 1]
         #local I=I+1;#end
			[(SHIELD_INTENSITY-1) color SHIELD_COLOR*SHIELD_STRENGTH/SHIELD_RADIUS filter 1 transmit 1]
			[(SHIELD_INTENSITY-1) color SHIELD_COLOR*0/SHIELD_RADIUS filter 1 transmit 1]
			[1.0 color rgb 0 transmit 1] // center
		}
	}
}

//emission with fade formula
#declare SHIELD_INTENSITY = 1+(SHIELD_INTENSITY-1)/SHIELD_FLATNESS;
#declare SHIELD_STEPS = 20;
#declare SHIELD_EXPONENT = -1.1; // shield = -1.3
#declare SHIELD_STRENGTH = 20; // shield = 20
#declare mShield_02 =
media {
	emission 0.30 //<0.05,0.05,0.10>
	intervals iIntervals
	samples iSamples     // more: e.g.100 => smoother
	method 3
	density {
	  spherical
		color_map {
			[0.0 color rgb <0, 0, 0> filter 1 transmit 0] // outside
         #local I=1;#while(I<SHIELD_STEPS)
            #local POS = log(10*(I+1)/(SHIELD_STEPS+1));
            #local VAL = SHIELD_STRENGTH-SHIELD_STRENGTH*pow(1-POS,exp(SHIELD_EXPONENT));
            [(SHIELD_INTENSITY-1)*POS color <SHIELD_COLOR.red*1/SHIELD_COLOR.red,SHIELD_COLOR.green*1/SHIELD_COLOR.green,SHIELD_COLOR.blue*1/SHIELD_COLOR.blue>*sin(I/SHIELD_STEPS)*SHIELD_COLOR*VAL/SHIELD_RADIUS filter 1 transmit 0 ]
         #local I=I+1;#end
			[(SHIELD_INTENSITY-1)*0.4/SHIELD_FLATNESS color SHIELD_COLOR*SHIELD_STRENGTH/SHIELD_RADIUS filter 1 transmit 0]
			[(SHIELD_INTENSITY-1)*0.4/SHIELD_FLATNESS color rgb 0 filter 1 transmit 0] 
			[1.0/SHIELD_FLATNESS color rgb 0 filter 1 transmit 0] // center
		}
	}
}

//emission with fade formula
#declare SHIELD_INTENSITY = 1+(SHIELD_INTENSITY-1)/SHIELD_FLATNESS;
#declare SHIELD_STEPS = 20;
#declare SHIELD_EXPONENT = -0.5; // shield = -1.3
#declare SHIELD_STRENGTH = 9; // shield = 20
#declare mShield_03 =
media {
   emission 0.30 //<0.05,0.05,0.10>
   intervals iIntervals
   samples iSamples     // more: e.g.100 => smoother
   method 3
   density {
     spherical
      color_map {
         [0.0 color rgb <0, 0, 0> filter 1 transmit 0] // outside
         #local I=1;#while(I<SHIELD_STEPS)
            #local POS = log(10*(I+1)/(SHIELD_STEPS+1));
            #local VAL = SHIELD_STRENGTH-SHIELD_STRENGTH*pow(1-POS,exp(SHIELD_EXPONENT));
            [(SHIELD_INTENSITY-1)*POS color <SHIELD_COLOR.red*1/SHIELD_COLOR.red,SHIELD_COLOR.green*1/SHIELD_COLOR.green,SHIELD_COLOR.blue*1/SHIELD_COLOR.blue>*sin(I/SHIELD_STEPS)*SHIELD_COLOR*VAL/SHIELD_RADIUS filter 1 transmit 0 ]
         #local I=I+1;#end
         //[(SHIELD_INTENSITY-1)*0.4/SHIELD_FLATNESS color SHIELD_COLOR*SHIELD_STRENGTH/SHIELD_RADIUS filter 1 transmit 0]
         //[(SHIELD_INTENSITY-1)*0.4/SHIELD_FLATNESS color rgb 0 filter 1 transmit 0] 
         [SHIELD_THICKNESS/2 color rgb 0 filter 1 transmit 0] 
         [1.0/SHIELD_FLATNESS color rgb 0 filter 1 transmit 0] // center
      }
   }
}

//emission with fade formula
#declare SHIELD_INTENSITY = 1+(SHIELD_INTENSITY-1)/SHIELD_FLATNESS;
#declare SHIELD_STEPS = 20;
#declare SHIELD_EXPONENT = -0.1; // shield = -1.5
#declare SHIELD_STRENGTH = 80; // 40
#declare mArmor =
media {
   emission 0.30 //<0.05,0.05,0.10>
   intervals iIntervals
   samples iSamples     // more: e.g.100 => smoother
   method 3
   density {
     spherical
      color_map {
         [0.0 color rgb <0, 0, 0> filter 1 transmit 0] // outside
         #local I=1;#while(I<SHIELD_STEPS)
            #local POS = log(10*(I+1)/(SHIELD_STEPS+1));
            #local VAL = SHIELD_STRENGTH-SHIELD_STRENGTH*pow(1-POS,exp(SHIELD_EXPONENT));
            [(SHIELD_INTENSITY-1)*POS color <SHIELD_COLOR.red*1/SHIELD_COLOR.red,SHIELD_COLOR.green*1/SHIELD_COLOR.green,SHIELD_COLOR.blue*1/SHIELD_COLOR.blue>*sin(I/SHIELD_STEPS)*SHIELD_COLOR*VAL/SHIELD_RADIUS filter 1 transmit 0 ]
         #local I=I+1;#end
         [(SHIELD_INTENSITY-1)*0.4/SHIELD_FLATNESS color SHIELD_COLOR*SHIELD_STRENGTH/SHIELD_RADIUS filter 1 transmit 0]
         [(SHIELD_INTENSITY-1)*0.4/SHIELD_FLATNESS color rgb 0 filter 1 transmit 0] 
         //[1.0 color rgb 0 filter 1 transmit 0] // center
         [0.4/SHIELD_FLATNESS color rgb 0 filter 1 transmit 0] // center
      }
   }
}

#if (SHIELD_TYPE=1)
   // sphere for shield
   #declare oShieldSPhere = sphere { < 0, 0, 0>, 1
      pigment { color SHIELD_COLOR transmit 1}
   	hollow on
   	interior { media { mShield } }
   	finish { surface_finish }
   	scale SHIELD_RADIUS * SHIELD_INTENSITY
      translate SHIELD_TRANSLATION
   }
#end //shield 1

#if (SHIELD_TYPE=2)
   // sphere for shield
   #declare oShieldSPhere = sphere { < 0, 0, 0>, 1
      pigment { color SHIELD_COLOR transmit 1}
   	hollow on
   	interior { media { mShield_02 } }
   	finish { surface_finish }
   	scale SHIELD_RADIUS * SHIELD_INTENSITY
      translate SHIELD_TRANSLATION
   }
#end //shield 2

#if (SHIELD_TYPE=3) //armor
   // sphere for shield
   #declare oShieldSPhere = sphere { < 0, 0, 0>, 1
      pigment { color SHIELD_COLOR transmit 1}
      hollow on
      interior { media { mArmor } }
      finish { surface_finish }
      scale SHIELD_RADIUS * SHIELD_INTENSITY
      translate SHIELD_TRANSLATION
   }
#end //armor

#if (SHIELD_TYPE=4) //armor
   // sphere for shield
   #declare oShieldSPhere = sphere { < 0, 0, 0>, 1
      pigment { color SHIELD_COLOR transmit 1}
      hollow on
      interior { media { mShield_03 } }
      finish { surface_finish }
      scale SHIELD_RADIUS * SHIELD_INTENSITY
      translate SHIELD_TRANSLATION
   }
#end //armor

#declare fFilterSize = (SHIELD_FLATNESS-SHIELD_THICKNESS)/SHIELD_FLATNESS-0.11*SHIELD_THICKNESS;
// center cutout
#declare oShieldFilter = cylinder { <0, 0, -1.1>, <0, 0, 1.1>, fFilterSize
   //pigment { color rgb<1,0,0> transmit 0.91 } //debug
   pigment { color rgb<0,0,0> transmit 1 }
   no_shadow
}
// parts cutout
#declare oShieldQuadrant1 = box { <0, -1.1, -1.1>, <1.1, 1.1, 1.1>
   //pigment { color rgb<1,1,0> transmit 0.91 } //debug
   pigment { color rgb<0,0,0> transmit 1 }
   no_shadow
   rotate <0, 0, 134.999999> //135 with minor overlap to prevent artefacts from rounding errors
}
#declare oShieldQuadrant2 = box { <0, -1.1, -1.1>, <1.1, 1.1, 1.1>
   //pigment { color rgb<1,0,1> transmit 0.91 } //debug
   pigment { color rgb<0,0,0> transmit 1 }
   no_shadow
   rotate <0, 0, 45.000001> //45 with minor overlap to prevent artefacts from rounding errors
}

#declare oShieldOctant = box { <0, 0, -1.1>, <1.1, 1.1, 1.1>
   //pigment { color rgb<1,0,1> transmit 0.91 } //debug
   pigment { color rgb<0,0,0> transmit 1 }
   no_shadow
   rotate <0, 0, 90> //0 with minor overlap to prevent artefacts from rounding errors
}

// final object
#declare fTranslateX = cos(radians(270+90*image_part))*(SHIELD_FLATNESS-1);
#declare fTranslateY = sin(radians(270+90*image_part))*(SHIELD_FLATNESS-1);

#declare oShieldPart = difference {
   object { oShieldSPhere scale SHIELD_FLATNESS translate <fTranslateX, fTranslateY, 0> }
   //object { oShieldFilter scale <(SHIELD_FLATNESS-SHIELD_THICKNESS),(SHIELD_FLATNESS-SHIELD_THICKNESS), SHIELD_FLATNESS> translate <fTranslateX, fTranslateY, 0> }
   object { oShieldFilter scale <SHIELD_FLATNESS, SHIELD_FLATNESS, SHIELD_FLATNESS> translate <fTranslateX, fTranslateY, 0> }
   //#if (CAMERA = 6)
      object { oShieldQuadrant1 scale SHIELD_FLATNESS rotate <0, 0, -180+90*image_part> }
      object { oShieldQuadrant2 scale SHIELD_FLATNESS rotate <0, 0, -180+90*image_part> }
   //#end
   #if (SHIELD_FACE_OCTET)
      object { oShieldOctant scale SHIELD_FLATNESS rotate <0, 0, -90+90*image_part> }
   #end
}

//object { oShieldOctant scale SHIELD_FLATNESS rotate <0, 0, -90+90*image_part> rotate <0, 0, 90*I> }

#if (CAMERA = 6)
   object { oShieldPart }
#end

#if (CAMERA = 7)
   #local I=0; #while(I<=1)
      object { oShieldPart rotate <0, 0, 180*I> }
   #local I=I+1;#end
#end

#if (CAMERA = 8)
   #local I=0; #while(I<=3)
      object { oShieldPart rotate <0, 0, 90*I> }
   #local I=I+1;#end
#end

// ---------------------------------------------------------------------------
// Debug and Log
// ---------------------------------------------------------------------------

//debug
//   object { oShieldSPhere scale SHIELD_FLATNESS translate <0, -SHIELD_FLATNESS+1 ,0> }
//   object { oShieldFilter scale (SHIELD_FLATNESS-0.4)/SHIELD_FLATNESS translate <0, -SHIELD_FLATNESS+1 ,0> }
//   object { oShieldQuadrant1 scale SHIELD_FLATNESS rotate <0, 0, -180> }
//   object { oShieldQuadrant2 scale SHIELD_FLATNESS rotate <0, 0, -180> }

#if (show_debug)
   //#debug concat("fTranslateX: ",str(fTranslateX,4,4),"\n")
   //#debug concat("fTranslateY: ",str(fTranslateY,4,4),"\n")
#end


//logging
#if (create_logfile)
   //#write(LogFile,"O_StarCluster Number = ",I,"\n")
   //#write(LogFile,"starfield_star_intensity = ",starfield_star_intensity,"\n")
   //#write(LogFile,"SHIELD_COLOR = ",vstr(3,SHIELD_COLOR,", ",0,3),"\n")
#end

//EOF