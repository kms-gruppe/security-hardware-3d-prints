// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source: https://github.com/kms-gruppe/security-hardware-3d-prints
// Independent geometry; AEGIS Protect logo remains a trademark.
// Assembly coordinates: X along rail, Y across rail, Z toward rail.
// Nominal TH35/7.5: 35 mm width, 1 mm sheet; physical fit not verified.
$fn=64;
w=30; body_bottom=-36; body_top=26; base_t=6;
rail_w=35; edge_clear=0.5; flange_t=1; flange_z_clear=0.6;
engage=2.3; hook_h=5; hook_wall=4;
mount_pitch=24; mount_d=3.4; mount_head=6.5;
clamp_pitch=18; clamp_y=-30.5; clamp_d=3.4; nut_af=5.8; nut_depth=2.6;
slot_len=12; slot_y=-29.5; jaw_end=-40; jaw_t=5; travel=5;
root=rail_w/2+edge_clear; lip=rail_w/2-engage; lip_z=base_t+flange_t+flange_z_clear;
// Extrude a Y/Z cross-section along X, centred on X=0.
module profile(p){ multmatrix([[0,0,1,-w/2],[1,0,0,0],[0,1,0,0],[0,0,0,1]]) linear_extrude(w) polygon(p); }
module slot2d(d,l){ hull() for(y=[-(l-d)/2,(l-d)/2]) translate([0,y]) circle(d=d); }
module logo(size){ rotate(0.35) resize([size,0],auto=true) import("aegis-protect-logo-c.svg",center=true); }
module base(){ difference(){ union(){
 translate([-w/2,body_bottom,0]) cube([w,body_top-body_bottom,base_t]);
 profile([[root,base_t-0.05],[root+hook_wall,base_t-0.05],[root+hook_wall,base_t+hook_h],[lip+0.6,base_t+hook_h],[lip,base_t+hook_h-0.6],[lip,lip_z],[root,lip_z]]);
 }
 for(y=[-mount_pitch/2,mount_pitch/2]) translate([0,y,0]){
  translate([0,0,-0.1]) cylinder(h=base_t+0.2,d=mount_d);
  translate([0,0,base_t-(mount_head-mount_d)/2]) cylinder(h=(mount_head-mount_d)/2+0.1,d1=mount_d,d2=mount_head+0.2);
 }
 for(x=[-clamp_pitch/2,clamp_pitch/2]) translate([x,clamp_y,0]){
  translate([0,0,-0.1]) cylinder(h=base_t+0.2,d=clamp_d);
  // Clamp screws enter from the equipment side.
 }
 // Recessed mark on flat equipment face (not a raised obstruction).
 translate([0,21,-0.1]) mirror([1,0,0]) linear_extrude(0.55) logo(21);
 }}
module jaw(offset=0){ translate([0,-offset,0]) difference(){
 profile([[jaw_end,base_t],[-root,base_t],[-root,lip_z],[-lip,lip_z],[-lip,base_t+hook_h-0.6],[-lip-0.6,base_t+hook_h],[jaw_end,base_t+jaw_t]]);
 for(x=[-clamp_pitch/2,clamp_pitch/2]) {
 translate([x,slot_y,base_t-0.1]) linear_extrude(hook_h+0.2) slot2d(clamp_d,slot_len);
 // Rear nut track: M3 hex nut slides with screw while jaw translates.
 translate([x-nut_af/2,slot_y-8,base_t+jaw_t-nut_depth]) cube([nut_af,16,nut_depth+0.1]);
 }
 translate([0,-30,base_t+jaw_t-0.45]) linear_extrude(0.55) logo(11.5);
 }}
// Print on side to build the hook profile in the layer plane.
module base_print(){ translate([0,-body_bottom,w/2]) rotate([0,90,0]) base(); }
module jaw_print(){ translate([-base_t,-jaw_end,w/2]) rotate([0,90,0]) jaw(); }
// Simplified nominal rail fixture, for interference tests ONLY; not a print part.
module rail_fixture(){
 for(s=[-1,1]){
 translate([-50,s>0?13.5:-17.5,base_t]) cube([100,4,1]);
 translate([-50,s>0?12.5:-13.5,base_t+0.8]) cube([100,1,6.7]);
 }
 translate([-50,-13.5,base_t+6.5]) cube([100,27,1]);
}
