// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source: https://github.com/kms-gruppe/security-hardware-3d-prints
// Original independent CAD. All dimensions in mm. Experimental.
// AEGIS Protect logo is a trademark; hardware license grants no trademark rights.
$fn=48;
L=72; W=34; H=22; wall=2; floor_t=2; lid_t=2.2; R=4;
base_h=H-lid_t; lip_h=1.6; lip_wall=1.2; lip_gap=0.25;
board_l=21; board_w=17.8; board_t=1.6; board_x=-23.0; board_z=5.0;
board_clear=0.30; screw_x=30; screw_y=12.4; boss_d=6.4; pilot_d=2.1; screw_d=2.8;
usb_w=15; usb_z=4; usb_h=10; wire_x=-19; wire_w=9; wire_z=12;
module rr(l,w,r){ hull() for(x=[-l/2+r,l/2-r],y=[-w/2+r,w/2-r]) translate([x,y]) circle(r=r); }
module prism(l,w,r,h){linear_extrude(h) rr(l,w,r);}
module screw_positions(){for(x=[-screw_x,screw_x],y=[-screw_y,screw_y])translate([x,y,0])children();}
module base(){difference(){union(){
 difference(){prism(L,W,R,base_h);translate([0,0,floor_t])prism(L-2*wall,W-2*wall,R-wall,base_h);}
 // Four lid screw bosses with blind pilots.
 screw_positions(){translate([0,0,floor_t-0.1])cylinder(d=boss_d,h=base_h-floor_t+0.1);}
 // PCB support ledges, open from above. Keep the central underside free.
 for(s=[-1,1]){
  translate([board_x-board_l/2+2,s<0?-10.7:8.0,floor_t-0.1])cube([board_l-4,2.7,board_z-floor_t+0.1]);
  translate([board_x-board_l/2+2,s<0?-11.0:board_w/2+board_clear,floor_t-0.1])cube([board_l-4,1.8,board_z+2.4-floor_t+0.1]);
  // Stops at rear short edge, clear of the board centre and connector.
  translate([board_x+board_l/2+board_clear,s<0?-10.5:6.5,floor_t-0.1])cube([1.5,4,board_z+2.4-floor_t+0.1]);
  // Front edge stops alongside USB, joined to front wall.
  translate([-L/2+wall-0.2,s<0?-11:7.8,floor_t-0.1])cube([0.4,3.2,board_z+2.4-floor_t+0.1]);
 }
 // Join all board supports and rear stops to the shell floor, no floating parts.
 }
 screw_positions(){translate([0,0,base_h-7])cylinder(d=pilot_d,h=7.1);}
 // USB opening, short rectangular bridge, size to be checked with real cable.
 translate([-L/2-0.2,-usb_w/2,usb_z])cube([wall+0.4,usb_w,usb_h]);
 // Open-top wire exit, does not cross the antenna area.
 translate([wire_x-wire_w/2,W/2-wall-0.2,wire_z])cube([wire_w,wall+0.4,base_h-wire_z+0.2]);
 }}
module lid(){difference(){union(){prism(L,W,R,lid_t);
 // Interior locating lip. Print exterior down.
 translate([0,0,lid_t-0.05])difference(){
 prism(L-2*(wall+lip_gap),W-2*(wall+lip_gap),R-wall-lip_gap,lip_h+0.05);
 translate([0,0,-0.1])prism(L-2*(wall+lip_gap+lip_wall),W-2*(wall+lip_gap+lip_wall),max(0.5,R-wall-lip_gap-lip_wall),lip_h+0.3);
 }
 // Lid retention posts above the bare PCB edges, nominal 0.5 mm vertical clearance.
 // The board is not clamped; verify component clearance before use.
 for(x=[board_x-2,board_x+6],s=[-1,1])translate([x-1.6,s<0?-8.9:7.6,lid_t-0.05])cube([3.2,1.3,H-lid_t-board_z-board_t-0.5+0.05]);
 }
 screw_positions(){translate([0,0,-0.1])cylinder(d=screw_d,h=lid_t+lip_h+0.3);}
 // Clear base bosses from the locating lip.
 screw_positions(){translate([0,0,lid_t])cylinder(d=boss_d+0.6,h=lip_h+0.2);}
 // Open matching wire exit; lid itself remains closed. Print Y mirrored relative to assembly.
 translate([wire_x-wire_w/2,-W/2-0.2,lid_t])cube([wire_w,wall+lip_gap+lip_wall+1,lip_h+0.2]);
 // Three short cooling slots over PCB, through lid only.
 for(y=[-4,0,4])translate([board_x,y,-0.1])linear_extrude(lid_t+0.2)hull()for(x=[-5,5])translate([x,0])circle(d=1.8);
 // Engraved actual logo, readable from exterior after flipping around X.
 translate([8,0,-0.05])linear_extrude(0.55)mirror([0,1,0])resize([34,0],auto=true)import("aegis-protect-logo-c.svg",center=true);
 }}
