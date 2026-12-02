// Aqara Wireless Mini Switch wall plate (single-gang, US toggle size)
// Replaces a toggle switch plate; the Aqara button snaps into a framed pocket.
// Units: mm. z = 0 is the wall surface.

/* [Variant] */
// "flush"  = switch removed; button sinks into the box, face flush with plate (recommended)
// "flat"   = switch removed; button sits in a raised frame on the plate
// "toggle" = switch left in place, locked ON; boss hides the toggle lever
variant = "flush";

/* [Aqara Wireless Mini Switch WXKG11LM: 45 x 45 x 12 mm per aqara.com spec] */
btn_w      = 45.0;   // button outside width (square)
btn_t      = 12.0;   // button thickness
btn_r      = 10.0;   // button corner radius
tape_t     = 0.0;    // set ~1.0 if you keep the foam tape on the back
clear      = 0.3;    // pocket clearance per side
depth_clr  = 0.2;    // extra pocket depth

/* [Plate: standard single-gang toggle] */
/* [Mounting] */
// "drywall" = screws go straight into the wall above/below the hole (flush variant only)
// "box"     = standard 3-9/32" screws into the box / switch yoke
mount      = "drywall";
dw_plate_w = 79.4;   // 3-1/8" (midway/oversize plate, covers ragged hole edges)
dw_plate_h = 123.8;  // 4-7/8"
dw_screw_sp = 104;   // screws 52 mm above/below center, clear of a ~3"(76 mm) hole
dw_screw_d = 4.2;    // #6 drywall screw clearance
dw_head_d  = 8.8;    // #6 bugle head

drywall = (variant == "flush" && mount == "drywall");
std_plate_w = 69.85;  // 2.75"
std_plate_h = 114.3;  // 4.5"
plate_w    = drywall ? dw_plate_w : std_plate_w;
plate_h    = drywall ? dw_plate_h : std_plate_h;
plate_d    = 5.0;    // plate thickness at the edge
plate_r    = 3.0;
bevel      = 1.6;    // front edge chamfer
screw_sp   = drywall ? dw_screw_sp : 83.34;  // 3-9/32" screw spacing
screw_d    = drywall ? dw_screw_d  : 3.8;    // 6-32 clearance
head_d     = drywall ? dw_head_d   : 7.6;    // countersink diameter
recess_w   = 54;     // back recess for yoke / box ears
recess_h   = 106;
recess_d   = drywall ? 0 : 2.0;   // plate sits flat on drywall

/* [Pocket frame] */
wall       = 2.4;    // frame wall thickness
floor_t    = 1.6;
lip        = 0.7;    // snap lip overhang over the button top edge (left/right)
lip_h      = 1.2;    // lip thickness
finger_w   = 22;     // width of each flexing snap finger
slot_w     = 1.2;    // relief slot width beside each finger
notch_w    = 14;     // pry notch in bottom wall (for removal)
notch_d    = 3.0;

/* [Flush variant] */
cup_wall   = 1.6;    // cup wall that goes into the box (cup is ~49 mm square)
flush_lip_h = 1.0;   // lip thickness at the plate face (button face sits this far back)
gap_w      = 1.2;    // gap around each snap finger so it can flex
// "ribs" = crush-rib friction fit, nothing flexes or breaks (default)
// "snap" = original flexing snap fingers (broke in testing, 2026-12-01)
retention  = "ribs";
rib_in     = 0.55;   // how far each rib sticks into the pocket (0.25 mm squeeze on the button)
rib_d      = 2.0;    // rib diameter
rib_pos    = 12;     // ribs at +/- this from the center of each side

/* [Toggle variant] */
toggle_tip = 20;     // wall to tip of toggle lever (ON) + margin
toggle_w   = 16;     // cavity width around lever
toggle_h   = 34;     // cavity height around lever

$fn = 64;

pw   = btn_w + 2*clear;                       // pocket width
pr   = btn_r + clear;
fw   = pw + 2*wall;                           // frame outer width
fr   = pr + wall;
floor_z = (variant == "toggle") ? toggle_tip + floor_t : recess_d + floor_t;
top_z   = floor_z + btn_t + tape_t + depth_clr + lip_h;   // frame top

module rrect(w, h, r, t) {
    linear_extrude(t) offset(r) square([w-2*r, h-2*r], center=true);
}

module plate_body() {
    hull() {
        rrect(plate_w, plate_h, plate_r, plate_d - bevel);
        translate([0,0,plate_d-bevel-0.01])
            rrect(plate_w-2*bevel, plate_h-2*bevel, max(plate_r-bevel,0.5), bevel+0.01);
    }
}

module frame_body() {
    // frame rises from the plate; chamfered top edge
    hull() {
        translate([0,0,0.5]) rrect(fw + (variant=="toggle" ? 8 : 0), fw + (variant=="toggle" ? 8 : 0), fr, 0.01);
        translate([0,0,top_z-1.0]) rrect(fw, fw, fr, 0.01);
        translate([0,0,top_z-0.01]) rrect(fw-2, fw-2, fr-1, 0.01);
    }
}

module pocket() {
    // main pocket, open to the top
    translate([0,0,floor_z]) rrect(pw, pw, pr, top_z);
}

module lips_cut() {
    // remove lip overhang everywhere except on the two snap fingers (left/right)
    translate([0,0,top_z-lip_h-0.01]) difference() {
        rrect(pw, pw, pr, lip_h+1);
        for (s=[-1,1]) translate([s*(pw/2 - lip/2 + 0.01), 0, -1])
            cube([lip+0.02, finger_w, lip_h+4], center=true);
    }
}

module lip_chamfer() {
    // lead-in so the button pushes the fingers outward
    for (s=[-1,1])
        translate([s*(pw/2 - lip), 0, top_z]) rotate([0, s*45, 0])
            cube([lip*2.2, finger_w+1, lip*2.2], center=true);
}

module finger_slots() {
    for (s=[-1,1]) for (t=[-1,1])
        translate([s*(fw/2 - wall/2 - 1), t*(finger_w/2 + slot_w/2), (floor_z+top_z)/2 + 1.5])
            cube([wall+4, slot_w, top_z - floor_z - 2.5 + 0.02], center=true);
}

module pry_notch() {
    translate([0, -(pw/2 + wall/2), top_z - notch_d/2 + 0.01])
        cube([notch_w, wall+4, notch_d+0.02], center=true);
}

module screw_holes() {
    for (s=[-1,1]) translate([0, s*screw_sp/2, 0]) {
        translate([0,0,-1]) cylinder(d=screw_d, h=plate_d+2);
        translate([0,0,plate_d-(head_d-screw_d)/2]) cylinder(d1=screw_d, d2=head_d, h=(head_d-screw_d)/2+0.01);
        translate([0,0,plate_d]) cylinder(d=head_d, h=1);
    }
}

module plate() {
    difference() {
        union() { plate_body(); frame_body(); }
        pocket();
        translate([0,0,-0.01]) rrect(recess_w, recess_h, 4, recess_d);
        if (variant == "toggle")
            translate([0,0,-0.01]) rrect(toggle_w, toggle_h, 3, toggle_tip);
        screw_holes();
        finger_slots();
        pry_notch();
    }
    // snap lips
    difference() {
        intersection() {
            translate([0,0,top_z-lip_h]) rrect(pw+0.02, pw+0.02, pr, lip_h);
            union() for (s=[-1,1]) translate([s*(pw/2 - lip/2), 0, top_z-lip_h/2])
                cube([lip, finger_w, lip_h], center=true);
        }
        lip_chamfer();
    }
}

// ---------- flush variant ----------
fpw = pw;  fcw = pw + 2*cup_wall;
f_top   = plate_d;
f_floor = f_top - (retention == "snap" ? flush_lip_h : 0) - depth_clr - btn_t - tape_t;   // below the wall (negative z)

module crush_ribs() {
    for (a=[0:90:270]) rotate([0,0,a]) for (t=[-1,1])
        translate([fpw/2 + rib_d/2 - rib_in, t*rib_pos, f_floor - 0.01]) {
            cylinder(d=rib_d, h=f_top - 1.5 - f_floor, $fn=24);
            translate([0,0,f_top - 1.5 - f_floor - 0.01])      // lead-in taper
                cylinder(d1=rib_d, d2=rib_d - 2*rib_in, h=1.0, $fn=24);
        }
}

module flush_plate() {
    difference() {
        union() {
            plate_body();
            translate([0,0,f_floor-floor_t]) rrect(fcw, fcw, pr+cup_wall, f_top-(f_floor-floor_t)-bevel);
        }
        // pocket
        translate([0,0,f_floor]) rrect(fpw, fpw, pr, 50);
        // back recess (ring around the cup)
        if (recess_d > 0) translate([0,0,-0.01]) difference() {
            rrect(recess_w, recess_h, 4, recess_d);
            translate([0,0,-1]) rrect(fcw, fcw, pr+cup_wall, recess_d+2);
        }
        screw_holes();
        // free the two snap fingers: U-shaped gap through plate + cup wall slots
        if (retention == "snap") for (s=[-1,1]) {
            // gap outside the finger, through the plate
            translate([s*(fcw/2 + gap_w/2 - 0.01), 0, f_floor+2])
                cube([gap_w, finger_w + 2*gap_w, 50], center=true);
            // slots each side of finger in the cup wall + plate
            for (t=[-1,1])
                translate([s*(fpw/2 + (cup_wall+gap_w)/2), t*(finger_w/2 + gap_w/2), f_floor + 3 + 25])
                    cube([cup_wall+gap_w+0.02, gap_w, 50], center=true);
        }
        // fingernail scoop at the bottom edge for removal
        translate([0, -(fpw/2), f_top]) scale([1,0.6,0.5]) rotate([0,90,0]) cylinder(d=12, h=notch_w, center=true);
    }
    if (retention == "ribs") intersection() {
        crush_ribs();
        translate([0,0,f_floor-1]) rrect(fpw+0.1, fpw+0.1, pr, 50);   // keep ribs inside the pocket
    }
    // snap lips at the plate face
    if (retention == "snap") difference() {
        for (s=[-1,1]) translate([s*(fpw/2 - lip/2 + 0.3), 0, f_top-flush_lip_h/2])
            cube([lip+0.6, finger_w, flush_lip_h], center=true);
        // lead-in chamfer on the inside (back) of the lip
        for (s=[-1,1]) translate([s*(fpw/2 - lip), 0, f_top-flush_lip_h]) rotate([0, s*45, 0])
            cube([lip*1.6, finger_w+1, lip*1.6], center=true);
    }
}

// Dummy button for previews
module aqara_button() {
    color("white") translate([0,0,(variant=="flush" ? f_floor : floor_z) + tape_t])
        difference() {
            rrect(btn_w, btn_w, btn_r, btn_t);
            translate([0,0,btn_t-0.3]) difference() { cylinder(d=26.4, h=1); cylinder(d=26, h=1); }
        }
}

part = "plate";  // plate | assembly | section
module the_plate() { if (variant == "flush") flush_plate(); else plate(); }
if (part == "plate") the_plate();
else if (part == "section") {
    difference() { color("SlateGray") the_plate(); translate([-100, -200, -50]) cube([200, 200, 200]); }
    difference() { aqara_button(); translate([-100, -200, -50]) cube([200, 200, 200]); }
}
else { color("SlateGray") the_plate(); aqara_button(); }
