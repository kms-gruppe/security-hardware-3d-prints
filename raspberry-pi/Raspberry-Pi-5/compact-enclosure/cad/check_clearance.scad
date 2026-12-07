// Nominal, static clearance checks; 0.01 mm separation excludes intended contact planes.
include <enclosure.scad>
check="board";
if(check=="board") intersection(){base(); union(){translate([0,0,0.01]) board_proxy();connector_proxy();cooler_proxy();}}
if(check=="lid") intersection(){base();translate([0,0,0.01]) lid();}
if(check=="lidcomponents") intersection(){lid();union(){board_proxy();connector_proxy();cooler_proxy();}}

if(check=="ports") intersection(){base();plug_access_proxy();}
