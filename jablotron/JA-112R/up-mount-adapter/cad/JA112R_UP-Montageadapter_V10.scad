// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source Location: https://github.com/kms-gruppe/security-hardware-3d-prints
// JA-112R / PLV-JA111R adapter V10 prototype, millimetres
// Origin: centre of bottom edge of 90 mm wall cover; y upwards, z out of wall.
// Device footprint x +/-21.5, y=33..193. Entire back is flat at z=0; print rear down.
// Housing dimensions 43 x 160 x 23: Jablotron PLV-JA111R MLR53301.
// Housing hole centres measured by owner: 42 and 122 mm from bottom.
// Direct pitch reported as 82 mm conflicts with calculated 80 mm; test fit pending.
// Standard 60 mm box pitch on both axes; shared screw compatibility not verified.
// Horizontal-only boxes require a separate suitable lower housing fixing;
// the shared hole alone cannot anchor into an empty box.
// AEGIS Protect logo remains subject to separate trademark rights.
$fn=64;
cover_w=90; cover_h=90; corner_r=4; thickness=4; edge_bevel=0.6;
device_w=43; device_h=160; module_lower_offset=42; module_upper_offset=122;
clearance=0.5; guide_w=2; guide_h=3; guide_length=64;
inner_w=device_w+2*clearance; neck_w=inner_w+2*guide_w;
up_pitch=60; up_hole_d=4.2; up_head_w=8; up_sink_depth=1.9;
bottom_gap=cover_h/2+up_pitch/2-module_lower_offset;
// Wider centred work opening; leaves 5 mm on each side of the 48 mm neck.
cable_w=38; cable_h=32; cable_r=4; cable_x=0; cable_y=bottom_gap+19;
bottom_guide_gap=36;
// Shared upper box fixing passes through original lower housing tamper segment.
module_lower_y=bottom_gap+module_lower_offset;
module_upper_y=bottom_gap+module_upper_offset;
shared_clearance=4.2;
module_upper_slot_w=4.2; module_upper_slot_l=9;
// Horizontal logo fits between lower box screw recess and housing bottom stops.
logo_length=46; logo_height=0.8; logo_x=0; logo_y=(cover_h/2-up_pitch/2+(up_head_w+0.02)/2+bottom_gap-guide_w)/2;

module rounded_rect(w,h,r){
  hull() for(x=[-w/2+r,w/2-r], y=[-h/2+r,h/2-r]) translate([x,y]) circle(r=r);
}
module cover_shape(inset=0){
  translate([0,cover_h/2]) rounded_rect(cover_w-2*inset,cover_h-2*inset,corner_r-inset);
}
module cover(){
  linear_extrude(thickness-edge_bevel) cover_shape();
  hull(){
    translate([0,0,thickness-edge_bevel-0.01]) linear_extrude(0.01) cover_shape();
    translate([0,0,thickness-0.01]) linear_extrude(0.01) cover_shape(edge_bevel);
  }
}
module slot2d(w,l){ hull() for(y=[-(l-w)/2,(l-w)/2]) translate([0,y]) circle(d=w); }
module slot_cut(w,l){translate([0,0,-0.1]) linear_extrude(thickness+0.2) slot2d(w,l);}
module up_screw(x,y){
  translate([x,y,0]) {
    translate([0,0,-0.1]) cylinder(h=thickness+0.2,d=up_hole_d);
    translate([0,0,thickness-up_sink_depth]) cylinder(h=up_sink_depth+0.01,d1=up_hole_d,d2=up_head_w+0.02);
  }
}
module guides(){
  // low locating lips, not structural clamps; original screws secure housing.
  for(s=[-1,1]){
    translate([s==1?inner_w/2:-neck_w/2,bottom_gap,thickness-0.05]) cube([guide_w,guide_length,guide_h+0.05]);
    translate([s==1?bottom_guide_gap/2:-neck_w/2,bottom_gap-guide_w,thickness-0.05]) cube([(neck_w-bottom_guide_gap)/2,guide_w,guide_h+0.05]);
  }
}
module adapter_body(){
difference(){
  union(){
    cover();
    // Coplanar full-length backing, no rounding on upper portion.
    translate([-neck_w/2,cover_h-3,0]) cube([neck_w,bottom_gap+device_h-cover_h+3,thickness]);
    guides();
  }
  up_screw(0,cover_h/2-up_pitch/2);
  for(x=[-up_pitch/2,up_pitch/2]) up_screw(x,cover_h/2);
  // No recess here: screw head bears on the original housing, not the adapter.
  translate([0,module_lower_y,-0.1]) cylinder(h=thickness+0.2,d=shared_clearance);
  translate([cable_x,cable_y,-0.1]) linear_extrude(thickness+0.2) rounded_rect(cable_w,cable_h,cable_r);
  // gently break cable aperture front edge without reducing 38 x 32 clearance
  hull(){
    translate([cable_x,cable_y,thickness-0.5]) linear_extrude(0.01) rounded_rect(cable_w,cable_h,cable_r);
    translate([cable_x,cable_y,thickness+0.01]) linear_extrude(0.01) rounded_rect(cable_w+1,cable_h+1,cable_r+0.5);
  }
  // Upper housing screw passes through the adapter into an appropriate wall anchor.
  translate([0,module_upper_y,0]) slot_cut(module_upper_slot_w,module_upper_slot_l);
}

}
union(){
  adapter_body();
  translate([logo_x,logo_y,thickness-0.05]) linear_extrude(logo_height+0.05)
    resize([logo_length,0],auto=true) import("aegis-protect-logo-c.svg",center=true);
}
