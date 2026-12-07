// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source: https://github.com/kms-gruppe/security-hardware-3d-prints
// Raspberry Pi 5 compact enclosure V2. Experimental, indoor low-voltage only.
// Independent CAD; manufacturer dimensions used as reference, no third-party CAD copied.
// Board origin: lower left (power/HDMI edge at Y=0, USB/LAN edge at X=85).
// Assembly Z=0 at external floor. All dimensions in mm.
$fn=48;
pcb_l=85; pcb_w=56; pcb_t=1.6; pcb_r=3;
case_l=96; case_w=66; case_h=32; corner_r=4;
wall=2; floor_t=2.5; lid_t=2.5; standoff_h=5;
center_x=43.5; center_y=28;
xmin=center_x-case_l/2; xmax=center_x+case_l/2;
ymin=center_y-case_w/2; ymax=center_y+case_w/2;
body_h=case_h-lid_t; pcb_z=floor_t+standoff_h; pcb_top=pcb_z+pcb_t;
pcb_holes=[[3.5,3.5],[61.5,3.5],[3.5,52.5],[61.5,52.5]];
// M2.5 thread-forming screws for plastic; pilot diameters trial values.
board_pilot=2.1; board_post_d=5.5; lid_pilot=2.15; lid_clear=2.9; lid_post_d=5.4;
lid_holes=[[xmin+3,ymin+3],[xmax-3,ymin+3],[xmin+3,ymax-3],[xmax-3,ymax-3]];
// Connector centre positions from official reference drawing; clearance sizes are design estimates.
usb_c_x=11.2; hdmi_x=[25.8,39.2];
fan_x=42; fan_y=34; fan_slot_w=4; fan_slot_l=38; fan_pitch=5.6; fan_slots=7;
// Optional openings disabled for standard V2; verify ribbon and connector fit before enabling.
enable_gpio_exit=false; enable_ffc_exit=false; enable_rtc_exit=false;
module rr(l,w,r){hull() for(x=[-l/2+r,l/2-r],y=[-w/2+r,w/2-r]) translate([x,y]) circle(r=r);}
module slab(l,w,r,z,h){translate([center_x,center_y,z]) linear_extrude(h) rr(l,w,r);}
module slot2d(w,l){hull() for(y=[-(l-w)/2,(l-w)/2]) translate([0,y]) circle(d=w);}
module side_y(x,y,z,w,h){translate([x-w/2,y-wall/2-0.2,z]) cube([w,wall+0.4,h]);}
module side_x(x,y,z,w,h){translate([x-wall/2-0.2,y-w/2,z]) cube([wall+0.4,w,h]);}
// Integral bed-flat mounting ears. Four separate 5 mm spacers behind
// the ears keep the floor vents clear when wall mounted.
wall_mount=true; ear_r=6; ear_t=4; ear_hole=4.5; wall_gap=5;
ear_centers=[[12,ymax+6],[74,ymax+6],[55,ymin-6],[76,ymin-6]];
module ears(){for(p=ear_centers) hull(){translate([p[0],p[1],0]) cylinder(r=ear_r,h=ear_t); translate([p[0],p[1]>center_y?ymax-3:ymin+3,0]) cylinder(r=ear_r,h=ear_t);}}
port_windows=[[10.2,17.8,6,21.5],[29.1,14.8,6,21.5],[47,14.8,6,21.5]];
module base(){difference(){union(){
 if(wall_mount) ears();
 difference(){slab(case_l,case_w,corner_r,0,body_h); slab(case_l-2*wall,case_w-2*wall,corner_r-wall,floor_t,body_h-floor_t+0.1);}
 for(p=pcb_holes) translate([p[0],p[1],floor_t-0.05]) cylinder(d=board_post_d,h=standoff_h+0.05);
 // Four corner posts fused to outer walls; outside nominal PCB and ports.
 intersection(){slab(case_l,case_w,corner_r,0,body_h); union() for(p=lid_holes) translate([p[0],p[1],floor_t-0.05]) cylinder(d=lid_post_d,h=body_h-floor_t+0.05);}
 }
 if(wall_mount) for(p=ear_centers) translate([p[0],p[1],-0.1]) cylinder(d=ear_hole,h=ear_t+0.2);
 // Blind board screw pilots; do not extend screws through floor.
 for(p=pcb_holes) translate([p[0],p[1],floor_t+0.5]) cylinder(d=board_pilot,h=standoff_h);
 for(p=lid_holes) translate([p[0],p[1],body_h-8]) cylinder(d=lid_pilot,h=8.1);
 // USB-C and two micro-HDMI; moderate bridges (13.8/11.6 mm).
 side_y(usb_c_x,ymin+wall/2,6.2,13.8,10.5);
 for(x=hdmi_x) side_y(x,ymin+wall/2,6.2,11.6,10.5);
 // Three individual USB/LAN windows, with 2 mm top rail and vertical webs.
 // Longest bridge 17.8 mm; inspect in slicer and on prototype, supports if needed.
 for(p=port_windows) side_x(xmax-wall/2,p[0],p[2],p[1],p[3]);
 // Power button / status LED access. Tool/finger reach and exact placement unverified.
 side_x(xmin+wall/2,15,7,12,11.5);
 // microSD access and bottom finger scoop; card can be withdrawn from short side.
 translate([xmin-0.2,22,-0.1]) cube([12.5,14,9.5]);
 // Side exhaust: 13 on GPIO edge, 6 after HDMI on power edge.
 for(x=[8:5.5:74]) side_y(x,ymax-wall/2,10,3.2,15);
 for(x=[50:5.5:77.5]) side_y(x,ymin+wall/2,10,3.2,15);
 // 3 auxiliary vents in rear short wall, beyond the button/card area.
 for(y=[41,46.5,52]) side_x(xmin+wall/2,y,10,3.2,15);
 // Floor ventilation outside the corner posts; use adhesive feet to keep inlet free.
 for(y=[9,47]) for(x=[15:8:55]) translate([x,y,-0.1]) linear_extrude(floor_t+0.2) rotate(90) slot2d(3,6);
 if(enable_gpio_exit) side_y(29,ymax-wall/2,23,36,body_h-23+0.2);
 if(enable_rtc_exit) side_y(73,ymax-wall/2,5,8,7);
 }}
module lid(){difference(){
 slab(case_l,case_w,corner_r,body_h,lid_t);
 for(p=lid_holes) translate([p[0],p[1],body_h-0.1]) cylinder(d=lid_clear,h=lid_t+0.2);
 // 7 elongated 4 x 38 mm slots above the estimated fan centre.
 for(i=[-(fan_slots-1)/2:(fan_slots-1)/2]) translate([fan_x+i*fan_pitch,fan_y,body_h-0.1]) linear_extrude(lid_t+0.2) slot2d(fan_slot_w,fan_slot_l);
 // Additional top relief over the heat sink region, away from logo and bosses.
 for(x=[12,17]) translate([x,32,body_h-0.1]) linear_extrude(lid_t+0.2) slot2d(3,28);
 if(enable_ffc_exit) translate([32,56,body_h-0.1]) linear_extrude(lid_t+0.2) rotate(90) slot2d(2.5,22);
 // Recessed original AEGIS mark, external face. No new branding.
 translate([43,7,case_h-0.45]) linear_extrude(0.55) rotate(0.35) resize([36,0],auto=true) import("aegis-protect-logo-c.svg",center=true);
 }}
// Both STL exports have flat exterior floor / interior lid at Z=0.
module base_print(){base();}
module lid_print(){translate([0,0,-body_h]) lid();}
// Approximate reference-only collision geometry, NOT a printable board or cooler model.
module board_proxy(){translate([pcb_l/2,pcb_w/2,pcb_z]) linear_extrude(pcb_t) rr(pcb_l,pcb_w,pcb_r);}
module connector_proxy(){
 for(y=[29.1,47]) translate([70.5,y-6.6,pcb_top]) cube([17.5,13.2,16.2]);
 translate([66.5,2,pcb_top]) cube([21.5,16.4,14]);
 translate([usb_c_x-4.6,-1.6,pcb_top]) cube([9.2,7.2,4.0]);
 for(x=hdmi_x) translate([x-3.8,-1.6,pcb_top]) cube([7.6,7.1,4.4]);
 translate([-1.8,22,pcb_z-2.2]) cube([9,14,2.2]);
 translate([-0.5,15.8,pcb_top]) cube([3.5,5.2,3]);
}
module cooler_proxy(){translate([0.5,6.5,pcb_top]) cube([63.5,42.5,13.7]);}

// Access corridors through the USB/LAN face, simplified trial dimensions.
module plug_access_proxy(){for(p=[[10.2,16.8,7.0,19],[29.1,13.8,7.0,19],[47,13.8,7.0,19]]) translate([87,p[0]-p[1]/2,p[2]]) cube([9,p[1],p[3]]);}
