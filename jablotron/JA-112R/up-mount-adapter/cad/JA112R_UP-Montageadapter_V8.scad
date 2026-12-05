// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source Location: https://github.com/kms-gruppe/security-hardware-3d-prints
//
// JA-112R / PLV-JA111R adapter V8, millimetres.
// Origin: centre of bottom edge of 90 mm wall cover; y upwards, z out of wall.
// Device footprint x +/-21.5, y=20..180. Print rear down, z=0.
// Housing dimensions 43 x 160 x 23: Jablotron PLV-JA111R MLR53301.
// Hole coordinates for device are photo estimates, NOT manufacturer dimensions.
//
// The AEGIS Protect word mark and logo are trademarks. CERN-OHL-S-2.0 does
// not grant any trademark rights. The logo is part of this published model.
$fn=64;
cover_w=90; cover_h=90; corner_r=4; thickness=4; edge_bevel=0.6;
device_w=43; device_h=160; bottom_gap=20;
clearance=0.5; guide_w=2; guide_h=3; guide_length=64;
inner_w=device_w+2*clearance; neck_w=inner_w+2*guide_w;
up_pitch=60; up_slot_w=4.2; up_slot_l=9; up_head_w=8;
// Wider centred work opening; leaves 5 mm on each side of the 48 mm neck.
cable_w=38; cable_h=32; cable_r=4; cable_x=0; cable_y=39;
bottom_guide_gap=36;
// Lower horizontal original slot ~40 mm above device bottom;
// upper vertical original slot ~122 mm above device bottom.
// Lower pilot must be matched to suitable screw / nut; upper hole for wall anchor.
module_lower_y=bottom_gap+40;
module_upper_y=bottom_gap+122;
module_lower_pilot=2.8;
module_upper_slot_w=4.2; module_upper_slot_l=9;
logo_length=72; logo_height=0.8; logo_x=34.5; logo_y=45;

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
module up_screw(y){
  translate([0,y,0]) {
    slot_cut(up_slot_w,up_slot_l);
    // countersink for flat-head device box screws, flush with seating plane
    hull() for(dy=[-(up_slot_l-up_slot_w)/2,(up_slot_l-up_slot_w)/2])
      translate([0,dy,thickness-1.85]) cylinder(h=1.95,d1=up_slot_w,d2=up_head_w+0.2);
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
  up_screw(cover_h/2-up_pitch/2);
  up_screw(cover_h/2+up_pitch/2);
  translate([cable_x,cable_y,-0.1]) linear_extrude(thickness+0.2) rounded_rect(cable_w,cable_h,cable_r);
  // gently break cable aperture front edge without reducing 38 x 32 clearance
  hull(){
    translate([cable_x,cable_y,thickness-0.5]) linear_extrude(0.01) rounded_rect(cable_w,cable_h,cable_r);
    translate([cable_x,cable_y,thickness+0.01]) linear_extrude(0.01) rounded_rect(cable_w+1,cable_h+1,cable_r+0.5);
  }
  translate([0,module_lower_y,-0.1]) cylinder(h=thickness+0.2,d=module_lower_pilot);
  translate([0,module_upper_y,0]) {
    slot_cut(module_upper_slot_w,module_upper_slot_l);
    // Shallow head clearance on the backing; original housing screw remains primary fastener.
    hull() for(dy=[-(module_upper_slot_l-module_upper_slot_w)/2,(module_upper_slot_l-module_upper_slot_w)/2])
      translate([0,dy,thickness-1.6]) cylinder(h=1.7,d1=module_upper_slot_w,d2=8.2);
  }
}

}
union(){
  adapter_body();
  translate([logo_x,logo_y,thickness-0.05]) linear_extrude(logo_height+0.05)
    rotate(90) resize([logo_length,0],auto=true) import("aegis-protect-logo-c.svg",center=true);
}
