// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source: https://github.com/kms-gruppe/security-hardware-3d-prints
// Adaptation of project XIAO enclosure V1 rounded shell / screwed lid approach.
// Assembly: X along rail, Y upwards, Z outward from equipment mounting face.
// Original Espressif DevKitC V4 PCB 27.94 x 48.26; antenna overhang 6.04.
// Other board/component heights and retention pad positions are provisional.
$fn=48;
W=44; L=72; cy=14; H=34; wall=2; floor_t=3.2; lid_t=2.4; R=4;
base_h=H-lid_t; lip_h=1.6; lip_wall=1.2; lip_gap=.30;
board_w=27.94; board_l=48.26; board_y=-19.65; board_z=11; board_t=1.6;
board_clear=.35; antenna_l=6.04;
mount_pitch=24; mount_d=3.4; mount_boss_d=9; mount_boss_top=7.8;
nut_af=5.8; nut_depth=2.6;
screw_x=17.5; screw_y=[-16,44]; boss_d=6.4; pilot_d=2.1; screw_d=2.8;
usb_w=15; usb_z=10; usb_h=10;
wire_y=10; wire_w=16; wire_z=22;
module rr(w,l,r){hull() for(x=[-w/2+r,w/2-r],y=[-l/2+r,l/2-r])translate([x,y])circle(r=r);}
module prism(w,l,r,h){translate([0,cy,0])linear_extrude(h)rr(w,l,r);}
module lid_screws(){for(x=[-screw_x,screw_x],y=screw_y)translate([x,y,0])children();}
module mounts(){for(y=[-mount_pitch/2,mount_pitch/2])translate([0,y,0])children();}
module wire_cut(){for(s=[-1,1])translate([s<0?-W/2-.2:W/2-wall-lip_gap-lip_wall-.3,wire_y-wire_w/2,wire_z])cube([wall+lip_gap+lip_wall+.6,wire_w,H-wire_z+.2]);}
module base(){difference(){union(){
 difference(){prism(W,L,R,base_h);translate([0,0,floor_t])prism(W-2*wall,L-2*wall,R-wall,base_h);}
 lid_screws()translate([0,0,floor_t-.05])cylinder(d=boss_d,h=base_h-floor_t+.05);
 mounts()translate([0,0,floor_t-.05])cylinder(d=mount_boss_d,h=mount_boss_top-floor_t+.05);
 // PCB rests on inner-side ledges, leaving underside pin rows (x=+/-12.7) free.
 for(s=[-1,1]){
  translate([s<0?-11:9.7,board_y+2,floor_t-.05])cube([1.3,board_l-4,board_z-floor_t+.05]);
  // Side stops outside board, short enough for plug access above.
  for(y=[board_y+4,board_y+board_l-10])translate([s<0?-board_w/2-board_clear-1.6:board_w/2+board_clear,y,floor_t-.05])cube([1.6,6,board_z+1.9-floor_t+.05]);
  // Stops at both short edges, outside PCB and antenna envelope.
  translate([s<0?-11.3:9.5,board_y-board_clear-1.6,floor_t-.05])cube([1.8,1.6,board_z+1.9-floor_t+.05]);
  translate([s<0?-11.3:9.5,board_y+board_l+board_clear,floor_t-.05])cube([1.8,1.6,board_z+1.9-floor_t+.05]);
 }
 }
 lid_screws()translate([0,0,base_h-7])cylinder(d=pilot_d,h=7.2);
 mounts(){translate([0,0,-.1])cylinder(d=mount_d,h=mount_boss_top+.2);translate([0,0,mount_boss_top-nut_depth])rotate([0,0,30])cylinder(d=nut_af/cos(30),h=nut_depth+.2,$fn=6);}
 translate([-usb_w/2,cy-L/2-.2,usb_z])cube([usb_w,wall+.4,usb_h]);
 wire_cut();
 }}
module lid_assembly(){difference(){union(){
 translate([0,0,H-lid_t])prism(W,L,R,lid_t);
 translate([0,0,H-lid_t-lip_h])difference(){prism(W-2*(wall+lip_gap),L-2*(wall+lip_gap),R-wall-lip_gap,lip_h+.05);translate([0,0,-.1])prism(W-2*(wall+lip_gap+lip_wall),L-2*(wall+lip_gap+lip_wall),max(.4,R-wall-lip_gap-lip_wall),lip_h+.3);}
 // Provisional board retention pads. Small end-edge contacts outside antenna
 // and between header rows. Trim/relocate in CAD if board components interfere.
 for(s=[-1,1],p=[[5.1,board_y+.45],[10.3,board_y+board_l-.45]]){
  translate([s*p[0]-0.75,p[1]-.65,board_z+board_t+.4])cube([1.5,1.3,base_h-board_z-board_t-.35]);
 }
 }
 lid_screws()translate([0,0,H-lid_t-lip_h-.1])cylinder(d=screw_d,h=lid_t+lip_h+.3);
 lid_screws()translate([0,0,H-lid_t-lip_h-.1])cylinder(d=boss_d+.6,h=lip_h+.1);
 // Clear locating lip at cable exits, do not cut deck.
 intersection(){wire_cut();translate([-W,-L,0])cube([2*W,2*L,base_h+.01]);}
 // Ventilation slots away from logo, with short crosswise spans.
 for(y=[22,26,38,42],x=[-8,8])translate([x,y,base_h-.1])linear_extrude(lid_t+.2)hull()for(dx=[-4,4])translate([dx,0])circle(d=2);
 // Tool access, provisional button centres from manufacturer's top drawing.
 for(x=[-8,8])translate([x,board_y+3.4,base_h-.1])cylinder(d=5.5,h=lid_t+.2);
 // Engrave the original mark on outer lid (not an extra solid).
 translate([0,6,H-.5])linear_extrude(.6)resize([33,0],auto=true)import("aegis-protect-logo-c.svg",center=true);
 }}
module lid_print(){translate([0,2*cy,H])rotate([180,0,0])lid_assembly();}
// Nominal board envelope for checks only. Pins and component heights assumed.
module pcb_fixture(){translate([-board_w/2,board_y,board_z])cube([board_w,board_l,board_t]);translate([-9,board_y+board_l,board_z+board_t])cube([18,antenna_l,.9]);for(s=[-1,1])translate([s*12.7-1.27,board_y+.02,board_z+board_t])cube([2.54,board_l-.04,8.5]);}
