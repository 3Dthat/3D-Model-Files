// Snap-Together Toy Car Track  (parametric, OpenSCAD)
// ---------------------------------------------------------------
// Square-grid road tiles that drop together like puzzle pieces.
// Every road end is identical (one tab + one socket, mirrored), so
// ANY end fits ANY other end. Kids just line them up and push down.
//
// Render one piece:  openscad -D 'piece="straight"' -o straight.stl car_track.scad
// Pieces: straight, straight_long, curve, curve_big, tee, cross, ramp
// part="body"   -> road tile (dash marks recessed)
// part="dashes" -> dash inlays (load with body as 2nd colour, or skip)
// part="all"    -> both (preview)

piece = "straight";
part  = "all";

/* [Grid] */
U        = 160;   // tile size (mm). 160 fits monster trucks easily
road_w   = 120;   // driving lane width between curbs
base_t   = 4;     // tile thickness
/* [Curbs] */
curb_w   = 6;     // curb width
curb_h   = 6;     // curb height above road (0 = no curbs)
/* [Puzzle tabs] */
tab_off  = 35;    // tab / socket distance from road centre line
tab_d    = 15;    // knob diameter
tab_neck = 8;     // neck width
tab_reach= 18;    // how far the knob sticks out
clear    = 0.3;   // socket clearance (raise if too tight)
/* [Centre line] */
dash_len = 20;    // dash pattern: 20 on / 20 off, lines up across tiles
dash_w   = 5;
dash_d   = 0.8;   // inlay depth (4 layers @0.2)
/* [Ramp] */
ramp_len = 60;
ramp_min = 0.8;

$fn = 96;
eps = 0.01;

// ---------- connector -------------------------------------------------
// End frame: origin on the tile edge at road centre, +x points OUT.
module tab2d(c=0) {
    translate([-eps, -tab_neck/2 - c]) square([tab_reach - tab_d/2 + eps, tab_neck + 2*c]);
    translate([tab_reach - tab_d/2, 0]) circle(d = tab_d + 2*c);
}
module tab_plus()  translate([0,  tab_off]) tab2d();
module tab_minus() mirror([1,0]) translate([0, -tab_off]) tab2d(clear);

// ends: list of [x, y, angle]
module tile2d(sz, ends) {
    difference() {
        union() {
            square(sz, center=true);
            for (e = ends) translate([e[0], e[1]]) rotate(e[2]) tab_plus();
        }
        for (e = ends) translate([e[0], e[1]]) rotate(e[2]) tab_minus();
    }
}

// ---------- road shapes (2D, extended past open ends) ------------------
module arm2d(a, len) rotate(a) translate([0, -road_w/2]) square([len, road_w]);

function ends_of(p) =
    p == "straight"      ? [[ U/2,0,0],[-U/2,0,180]] :
    p == "straight_long" ? [[ U,0,0],[-U,0,180]] :
    p == "curve"         ? [[0,-U/2,-90],[-U/2,0,180]] :
    p == "curve_big"     ? [[U/2,-U,-90],[-U,U/2,180]] :
    p == "tee"           ? [[U/2,0,0],[-U/2,0,180],[0,U/2,90]] :
    p == "cross"         ? [[U/2,0,0],[-U/2,0,180],[0,U/2,90],[0,-U/2,-90]] :
    p == "ramp"          ? [[ramp_len/2,0,0]] : [];

function size_of(p) =
    p == "straight_long" ? [2*U, U] :
    p == "curve_big"     ? [2*U, 2*U] :
    p == "ramp"          ? [ramp_len, U] : [U, U];

// arc centre + radius for curves
function arc_of(p) = p == "curve" ? [[-U/2,-U/2], U/2] : [[-U,-U], 1.5*U];

module road2d(p) {
    sz = size_of(p);
    if (p == "straight" || p == "straight_long" || p == "ramp")
        translate([-sz[0]/2 - 2, -road_w/2]) square([sz[0] + 4, road_w]);
    else if (p == "tee")   for (a = [0, 90, 180]) arm2d(a, U);
    else if (p == "cross") for (a = [0, 90, 180, 270]) arm2d(a, U);
    else {
        c = arc_of(p)[0]; r = arc_of(p)[1];
        intersection() {
            translate(c) difference() { circle(r + road_w/2, $fn=240); circle(r - road_w/2, $fn=240); }
            square([sz[0] + 4, sz[1] + 4], center=true);
        }
    }
}

module curbs2d(p) {
    sz = size_of(p);
    intersection() {
        difference() { offset(r = curb_w) road2d(p); road2d(p); }
        square(sz, center=true);
    }
}

// ---------- centre dashes ---------------------------------------------
module dash_line(len) {  // dashes along +x from 0..len, phase locked to tile edge
    n = max(1, round(len / (2*dash_len)));
    for (i = [0 : 1 : n - 1]) translate([dash_len/2 + i*2*dash_len, -dash_w/2]) square([dash_len, dash_w]);
}
module dashes2d(p) {
    sz = size_of(p);
    if (p == "straight" || p == "straight_long")
        translate([-sz[0]/2, 0]) dash_line(sz[0]);
    else if (p == "ramp") { }   // no centre line on the ramp
    else if (p == "tee" || p == "cross") {
        arms = p == "tee" ? [0, 90, 180] : [0, 90, 180, 270];
        for (a = arms) rotate(a) translate([U/2, 0]) mirror([1,0]) dash_line(U/2 - road_w/2);
    } else {
        c = arc_of(p)[0]; r = arc_of(p)[1];
        n = p == "curve" ? 3 : 9;
        da = (dash_len / (2*PI*r)) * 360;
        for (i = [0 : 1 : n - 1]) {
            a = (90 / n) * (i + 0.5);
            translate(c) rotate(a - da/2)
                rotate_extrude(angle = da, $fn = 240)
                    translate([r - dash_w/2, 0]) square([dash_w, 1]);
        }
    }
}
// curve dashes are already 3D (rotate_extrude); wrap uniformly:
module dashes3d(p, h) {
    if (p == "curve" || p == "curve_big") scale([1,1,h]) dashes2d(p);
    else linear_extrude(h) dashes2d(p);
}

// ---------- assembly --------------------------------------------------
module body(p) {
    sz = size_of(p); ends = ends_of(p);
    difference() {
        union() {
            linear_extrude(base_t) tile2d(sz, ends);
            if (curb_h > 0 && p != "ramp")
                translate([0,0,base_t - eps]) linear_extrude(curb_h + eps) curbs2d(p);
        }
        translate([0,0,base_t - dash_d]) dashes3d(p, dash_d + 1);
        if (p == "ramp")   // slope down toward the free end (-x)
            translate([-ramp_len/2, 0, ramp_min])
                rotate([0, -atan((base_t - ramp_min) / ramp_len), 0])
                    translate([-10, -U, 0]) cube([ramp_len*2, 2*U, 20]);
    }
}
module dashes(p) {
    if (p != "ramp") translate([0,0,base_t - dash_d]) dashes3d(p, dash_d);
}

if (piece != "layout" && piece != "showcase" && (part == "body" || part == "all")) color("dimgray") body(piece);
if (piece != "layout" && piece != "showcase" && (part == "dashes" || part == "all")) color("gold") dashes(piece);

// ---------- preview layouts (piece="layout" / "showcase") ---------------
module show(p, x, y, r) translate([x, y, 0]) rotate(r) {
    color([0.32,0.32,0.35]) body(p);
    color("gold") translate([0,0,0.02]) dashes(p);
}
if (piece == "layout") {
    show("curve",0,0,180);   show("straight",U,0,0); show("straight",2*U,0,0); show("curve",3*U,0,270);
    show("straight",0,U,90); show("straight",3*U,U,90);
    show("curve",0,2*U,90);  show("straight",U,2*U,0); show("tee",2*U,2*U,0); show("curve",3*U,2*U,0);
    show("straight",2*U,3*U,90); show("ramp",2*U,3.5*U + ramp_len/2,-90);
}
if (piece == "showcase") {
    show("straight",0,0,0); show("curve",1.25*U,0,0); show("tee",2.5*U,0,0); show("cross",3.75*U,0,0);
    show("straight_long",0.5*U,-1.35*U,0); show("ramp",1.95*U,-1.35*U,0); show("curve_big",3.45*U,-1.85*U,0);
}
