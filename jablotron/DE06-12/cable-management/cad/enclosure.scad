// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source: https://github.com/kms-gruppe/security-hardware-3d-prints
// DE06-12 separate cable storage cover, UNPOWERED mechanical prototype only.
// AEGIS Protect logo remains a trademark. Dimensions mm.
$fn=48;
w=66; h=84; r=5; base_t=3; cover_h=35; wall=2; face_t=2.4;
side_screw_y=32; side_screw_z=8.5; side_pilot=2.2;
module rr(a,b,rad){ hull() for(x=[-a/2+rad,a/2-rad],y=[-b/2+rad,b/2-rad]) translate([x,y]) circle(r=rad); }
module slab(a,b,rad,z,t){translate([0,0,z]) linear_extrude(t) rr(a,b,rad);}
module side_bore(x,y,z,d,l){translate([x,y,z]) rotate([0,90,0]) cylinder(d=d,h=l,center=true);}
module base(){difference(){union(){
 slab(w,h,r,0,base_t);
 // One generous rounded oblong guide, not a clamp. Verify actual cable bend radius.
 hull() for(y=[-7,7]) translate([0,y,base_t-0.05]) cylinder(d=40,h=22.05);
 for(s=[-1,1]) translate([s*27.3-3.3,s*side_screw_y-3.5,base_t-0.05]) cube([6.6,7,10]);
 for(s=[-1,1]) translate([s*29.1-1.5,-s*side_screw_y-3,base_t-0.05]) cube([3,6,5]);
 }
 // Hollow the guide above the base; open to front.
 hull() for(y=[-7,7]) translate([0,y,base_t+0.1]) cylinder(d=34,h=22.2);
 for(s=[-1,1]) translate([s*20,s*34,-0.1]){
 cylinder(d=4.2,h=base_t+0.2);
 translate([0,0,base_t-1.9]) cylinder(d1=4.2,d2=8.2,h=2.1);
 }
 for(s=[-1,1]) side_bore(s*28.5,s*side_screw_y,side_screw_z,side_pilot,8);
}}
module cover(){difference(){
 slab(w,h,r,base_t,cover_h);
 slab(w-2*wall,h-2*wall,r-wall,base_t-0.1,cover_h-face_t+0.1);
 // Both notches rear-open, broad enough for the intact cord; not a strain relief.
 for(s=[-1,1]) translate([-8,s>0?h/2-wall-0.2:-h/2-0.2,base_t-0.1]) cube([16,wall+0.4,24]);
 for(s=[-1,1]) for(t=[-1,1]) for(p=[3,9,15,21,27]) translate([s*(w/2-wall/2)-wall/2-0.2,t*p-1.5,base_t+5]) cube([wall+0.4,3,22]);
 for(s=[-1,1]) side_bore(s*(w/2-wall/2),s*side_screw_y,side_screw_z,3,wall+0.4);
 translate([0,0,base_t+cover_h-0.45]) linear_extrude(0.55) rotate(0.35) resize([36,0],auto=true) import("aegis-protect-logo-c.svg",center=true);
}}
module base_print(){base();}
module lid_print(){translate([0,0,base_t+cover_h]) rotate([180,0,0]) cover();}
