// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source Location: https://github.com/kms-gruppe/security-hardware-3d-prints
// Nominal static fixture check only; not a print part, not a load test.
// Run separately with -D 'check="locked_rail"' etc. This is NOT a print part.
include <mount.scad>
check="locked_rail";
if(check=="locked_rail") intersection(){union(){base();jaw();}rail_fixture();}
if(check=="open_rail") intersection(){union(){base();jaw(travel);}rail_fixture();}
if(check=="locked_parts") intersection(){base();jaw();}
if(check=="open_parts") intersection(){base();jaw(travel);}
