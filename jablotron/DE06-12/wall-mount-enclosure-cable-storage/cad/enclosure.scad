// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source: https://github.com/kms-gruppe/security-hardware-3d-prints
// DE06-12 extended decorative wall cover with cable storage. Unpowered mechanical prototype only.
// AEGIS Protect logo remains a trademark. All dimensions in mm.
// Assembly: X width, Y vertical (positive = 12 V), Z away from wall.
$fn=48;
w=66; h=150; r=5; base_t=3; cover_h=35; wall=2; face_t=2.4;
module_w=50; module_h=50; module_d=25; fit=0.8; lift=2;
module_y=37; guide_y=-38; guide_d=40; guide_half_straight=5; guide_height=22; divider_y=-8;
side_screw_y=65; side_screw_z=8.5; side_pilot=2.2;
module rr(a,b,rad){ hull() for(x=[-a/2+rad,a/2-rad],y=[-b/2+rad,b/2-rad]) translate([x,y]) circle(r=rad); }
module slab(a,b,rad,z,t){ translate([0,0,z]) linear_extrude(t) rr(a,b,rad); }
module side_bore(x,y,z,d,l){translate([x,y,z]) rotate([0,90,0]) cylinder(d=d,h=l,center=true);}
module base(){ difference(){ union(){
 slab(w,h,r,0,base_t);
 // Edge supports lift the nominal module off the base; check on real part.
 for(s=[-1,1]) translate([s*23.4-1.3,module_y-17,base_t-0.05]) cube([2.6,34,lift+0.05]);
 // Stops surround the 51.6 mm nominal pocket; central cable corridors remain open.
 for(s=[-1,1]) for(t=[-1,1]){
  translate([s*(module_w/2+fit+1.5)-1.5,module_y+t*12-5,base_t-0.05]) cube([3,10,10]);
  translate([s*18-4,module_y+t*(module_h/2+fit+1.5)-1.5,base_t-0.05]) cube([8,3,10]);
 }
 // Trial supports for the original diagonal M3 holes, estimated from photos.
 // Rear nut channels permit +/-2.5 mm Y adjustment; actual coordinates unverified.
 for(s=[-1,1]) translate([s*12-5.5,module_y+s*21-6.5,base_t-0.05]) cube([11,13,lift+0.05]);
 // Separate lower cable region: open guide, rounded external contact surface.
 difference(){
  hull() for(y=[-guide_half_straight,guide_half_straight]) translate([0,guide_y+y,base_t-0.05]) cylinder(d=guide_d,h=guide_height+0.05);
  hull() for(y=[-guide_half_straight,guide_half_straight]) translate([0,guide_y+y,base_t-0.1]) cylinder(d=guide_d-6,h=guide_height+0.3);
 }
 // Low split routing stops, not a sealed thermal/fire barrier. Centre remains open.
 for(s=[-1,1]) hull() for(x=[s*10,s*23]) translate([x,divider_y,base_t-0.05]) cylinder(d=3,h=9.05);
 // Short side-screw bosses. 0.4 mm clearance to cover side walls.
 for(s=[-1,1]) for(t=[-1,1]) translate([s*28.1-2.5,t*side_screw_y-3.5,base_t-0.05]) cube([5,7,10]);
 }
 // Two wall screws: heads sit flush; choose fasteners appropriate to substrate.
 for(s=[-1,1]) translate([s*19,s*66,-0.1]){
  cylinder(d=4.2,h=base_t+0.2);
  translate([0,0,base_t-1.9]) cylinder(d1=4.2,d2=8.2,h=2.1);
 }
 // Optional original-module M3 fixation, no modification of factory enclosure.
 for(s=[-1,1]) {
  hull() for(dy=[-2.5,2.5]) translate([s*12,module_y+s*21+dy,-0.1]) cylinder(d=3.6,h=base_t+lift+0.2);
  translate([s*12-2.9,module_y+s*21-6,-0.1]) cube([5.8,12,2.7]);
 }
 // Optional mounting slots for a separately selected suitable cable saddle.
 // No printed clamping surface; clamp height, fastener and cable fit unverified.
 for(s=[-1,1]) hull() for(x=[s*6.5,s*10]) translate([x,module_y-37,-0.1]) cylinder(d=3.4,h=base_t+0.2);
 for(s=[-1,1]) hull() for(x=[s*6.5,s*10]) translate([x,module_y-37,-0.1]) cylinder(d1=6.6,d2=3.4,h=1.8);
 for(s=[-1,1]) for(t=[-1,1]) side_bore(s*28.5,t*side_screw_y,side_screw_z,side_pilot,8);
 }}
module cover(){difference(){union(){
 slab(w,h,r,base_t,cover_h);
 }
 slab(w-2*wall,h-2*wall,r-wall,base_t-0.1,cover_h-face_t+0.1);
 // Rear-open cable notches: plug stays attached; no clamping of cable.
 translate([-7,-h/2-0.2,base_t-0.1]) cube([14,wall+0.4,19]);
 translate([-8,h/2-wall-0.2,base_t-0.1]) cube([16,wall+0.4,28]);
 // 36 side vents, nominal 3 x 22 mm. No thermal qualification.
 for(s=[-1,1]) for(t=[-1,1]) for(p=[12,18,24,30,36,42,48,54,60])
 translate([s*(w/2-wall/2)-wall/2-0.2,t*p-1.5,base_t+5]) cube([wall+0.4,3,22]);
 for(s=[-1,1]) for(t=[-1,1]) side_bore(s*(w/2-wall/2),t*side_screw_y,side_screw_z,3,wall+0.4);
 // Original logo recessed on front (not a substitute for electrical markings).
 translate([0,0,base_t+cover_h-0.45]) linear_extrude(0.55) rotate(0.35) resize([36,0],auto=true) import("aegis-protect-logo-c.svg",center=true);
 }}
// Add modest anti-lift pads to the inside of the cover; do not preload module.
module cover_complete(){ union(){cover(); for(s=[-1,1]) translate([s*20-2.5,module_y-9,base_t+cover_h-face_t-3.5]) cube([5,18,3.55]);} }
module base_print(){base();}
// Front face flat on bed, opening upwards; small engraved features are bridged.
module lid_print(){translate([0,0,base_t+cover_h]) rotate([180,0,0]) cover_complete();}
module nominal_module(){translate([-module_w/2,module_y-module_h/2,base_t+lift]) cube([module_w,module_h,module_d]);}
