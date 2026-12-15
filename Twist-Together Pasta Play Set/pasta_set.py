#!/usr/bin/env python3
"""Twist-Together Pasta Play Set  (original design, 3Dthat)

Parts
  noodle_x6      spring-style spiral noodle. Two noodles screw into each other
                 (flip one end-for-end) to make a two-colour double spiral.
  pasta_box      box that holds 6 noodles standing up, round window + PASTA in front
  pasta_box_lid  lift-off cap with a spiral logo
  bowl           support-free bowl
  fork           chunky flat fork, centre tine fits the noodle hole

Everything prints without supports in the orientation it is exported in.
Needs: pip install manifold3d numpy matplotlib      Run: python3 pasta_set.py [outdir]
"""
import sys, os, struct
import numpy as np
from manifold3d import Manifold, CrossSection, Mesh, JoinType, OpType

SEG = 96

# ----------------------------------------------------------------------------
# parameters (mm)
# ----------------------------------------------------------------------------
N_RI, N_RO = 4.5, 10.5        # noodle strand inner / outer radius (9 mm hole)
N_PITCH = 20.0                # rise per turn
N_TURNS = 3.0
N_H = 8.6                     # strand height (axial); gap to mate = PITCH/2 - N_H = 1.4
N_FOOT_DEG = 180              # solid "foot" under the first half turn (bed adhesion)
N_Z0 = 0.8                    # strand centre height where it starts

BOX_IN = (70.0, 47.0, 69.0)   # inside W x D x H : 3 x 2 noodles upright
BOX_WALL, BOX_FLOOR, BOX_R = 2.0, 2.0, 7.0
LID_DEPTH, LID_GAP, LID_WALL = 16.0, 0.3, 2.0
WINDOW_D = 28.0

BOWL_RB, BOWL_RT, BOWL_H, BOWL_WALL, BOWL_FLOOR = 30.0, 55.0, 40.0, 2.6, 2.4

FORK_T = 4.6


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def sweep(stations):
    """stations: list of (K,3) arrays of a convex polygon -> closed Manifold."""
    K = len(stations[0])
    V = np.vstack(stations).astype(np.float32)
    T = []
    for i in range(len(stations) - 1):
        a, b = i * K, (i + 1) * K
        for k in range(K):
            k2 = (k + 1) % K
            T += [(a + k, b + k, b + k2), (a + k, b + k2, a + k2)]
    e = (len(stations) - 1) * K
    for k in range(1, K - 1):
        T += [(0, k, k + 1), (e, e + k + 1, e + k)]
    m = Manifold(Mesh(V, np.array(T, dtype=np.uint32)))
    if m.volume() < 0:
        m = Manifold(Mesh(V, np.array(T, dtype=np.uint32)[:, ::-1].copy()))
    return m


def rounded_rect(w, d, r):
    return CrossSection.square((w - 2 * r, d - 2 * r), center=True).offset(r, JoinType.Round, 2.0, SEG)


def text_cs(s, height, font="DejaVu Sans"):
    """Text outline as a CrossSection, centred on the origin, cap height = height."""
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), s, size=10, prop=FontProperties(family=font, weight="bold"))
    polys = [p for p in tp.to_polygons() if len(p) > 2]
    # TrueType outlines are clockwise; reverse so outers are positive and counters are holes
    cs = CrossSection([np.asarray(p[:-1], dtype=np.float64)[::-1] for p in polys])
    x0, y0, x1, y1 = cs.bounds()
    return cs.translate((-(x0 + x1) / 2, -(y0 + y1) / 2)).scale((height / (y1 - y0),) * 2)


# ----------------------------------------------------------------------------
# noodle
# ----------------------------------------------------------------------------
def noodle_section():
    """Strand cross-section in (r, dz). 45 deg V underside prints support-free,
    rounded top."""
    rm, hw, h2 = (N_RI + N_RO) / 2, (N_RO - N_RI) / 2, N_H / 2
    pts = [(N_RI, -(h2 - hw)), (rm, -h2), (N_RO, -(h2 - hw))]
    for a in np.linspace(0, np.pi, 9):
        pts.append((rm + hw * np.cos(a), (h2 - hw) + hw * np.sin(a)))
    return np.array(pts)


def noodle():
    sec = noodle_section()
    rm = (N_RI + N_RO) / 2
    total = N_TURNS * 360.0
    taper = 50.0                       # tip tapers over the last 50 degrees
    st = []
    for deg in np.arange(0, total + 0.01, 3.0):
        a = np.radians(deg)
        zc = N_Z0 + N_PITCH * deg / 360.0
        s = 1.0
        if deg > total - taper:
            u = (deg - (total - taper)) / taper
            s = 1.0 - 0.5 * u * u       # shrink to a blunt rounded tip
        r = rm + (sec[:, 0] - rm) * s
        z = zc + sec[:, 1] * s
        st.append(np.c_[r * np.cos(a), r * np.sin(a), z])
    strand = sweep(st)
    # round off the tip
    a = np.radians(total)
    tip = Manifold.sphere((N_RO - N_RI) / 4 * 1.05, 24).scale((1, 1, N_H / (N_RO - N_RI)))
    tip = tip.translate((rm * np.cos(a), rm * np.sin(a), N_Z0 + N_PITCH * N_TURNS))
    # foot: fill under the first half turn so it has a real first layer
    c = 0.6
    ft = []
    for deg in np.arange(0, N_FOOT_DEG + 0.01, 3.0):
        a = np.radians(deg)
        zc = N_Z0 + N_PITCH * deg / 360.0
        p = np.array([(N_RI + c, 0), (N_RO - c, 0), (N_RO, c), (N_RO, zc), (N_RI, zc), (N_RI, c)])
        ft.append(np.c_[p[:, 0] * np.cos(a), p[:, 0] * np.sin(a), p[:, 1]])
    foot = sweep(ft)
    m = strand + tip + foot
    return m.trim_by_plane((0, 0, 1), 0.0)


# ----------------------------------------------------------------------------
# box + lid
# ----------------------------------------------------------------------------
def spiral_cs(r0, r1, turns, width):
    t = np.linspace(0, 1, 240)
    ang = t * turns * 2 * np.pi
    r = r0 + (r1 - r0) * t
    outer = np.c_[(r + width / 2) * np.cos(ang), (r + width / 2) * np.sin(ang)]
    inner = np.c_[(r - width / 2) * np.cos(ang), (r - width / 2) * np.sin(ang)]
    cs = CrossSection([np.vstack([outer, inner[::-1]])])
    return cs.offset(-0.3, JoinType.Round).offset(0.3, JoinType.Round, 2.0, 24)


def pasta_box():
    w, d, h = BOX_IN
    W, D, H = w + 2 * BOX_WALL, d + 2 * BOX_WALL, h + BOX_FLOOR
    outer = rounded_rect(W, D, BOX_R)
    body = Manifold.extrude(outer, H)
    cav = Manifold.extrude(rounded_rect(w, d, BOX_R - BOX_WALL), h + 1).translate((0, 0, BOX_FLOOR))
    body -= cav
    # round window, front (-Y) face
    wz = BOX_FLOOR + 7 + WINDOW_D / 2
    win = Manifold.cylinder(BOX_WALL * 4, WINDOW_D / 2, WINDOW_D / 2, SEG).rotate((90, 0, 0))
    body -= win.translate((0, -D / 2 + BOX_WALL * 2, wz))
    # "PASTA" debossed 0.6 mm above the window (stays visible below the lid)
    txt = Manifold.extrude(text_cs("PASTA", 9.0), 1.2).rotate((90, 0, 0))
    body -= txt.translate((0, -D / 2 + 0.6, wz + WINDOW_D / 2 + 9.5))
    return body


def pasta_box_lid():
    """Printed upside-down (top face on the bed)."""
    w, d, _ = BOX_IN
    iw, idp = w + 2 * BOX_WALL + 2 * LID_GAP, d + 2 * BOX_WALL + 2 * LID_GAP
    W, D = iw + 2 * LID_WALL, idp + 2 * LID_WALL
    top_t = 2.0
    lid = Manifold.extrude(rounded_rect(W, D, BOX_R + LID_GAP + LID_WALL), LID_DEPTH + top_t)
    lid -= Manifold.extrude(rounded_rect(iw, idp, BOX_R + LID_GAP), LID_DEPTH + 1).translate((0, 0, top_t))
    # spiral noodle logo debossed into the top (which is on the bed)
    logo = Manifold.extrude(spiral_cs(2.0, 15.0, 2.25, 3.0), 1.0).translate((0, 0, -0.4))
    return lid - logo


# ----------------------------------------------------------------------------
# bowl
# ----------------------------------------------------------------------------
def bowl():
    n = 40
    z = np.linspace(0, BOWL_H, n)
    ro = BOWL_RB + (BOWL_RT - BOWL_RB) * np.sin(np.pi / 2 * z / BOWL_H)   # <= 45 deg overhang
    zi = np.linspace(BOWL_FLOOR, BOWL_H, n)
    ri = BOWL_RB + (BOWL_RT - BOWL_RB) * np.sin(np.pi / 2 * zi / BOWL_H) - BOWL_WALL
    rim = [(BOWL_RT - BOWL_WALL / 2 + BOWL_WALL / 2 * np.cos(a), BOWL_H + BOWL_WALL / 2 * np.sin(a))
           for a in np.linspace(0, np.pi, 9)[1:-1]]
    c = 0.6
    prof = [(0, 0), (BOWL_RB - c, 0)] + [(r, zz) for r, zz in zip(ro, z) if zz >= c] + rim \
        + list(zip(ri[::-1], zi[::-1])) + [(0, BOWL_FLOOR)]
    cs = CrossSection([np.array(prof)])
    return Manifold.revolve(cs, 128)


# ----------------------------------------------------------------------------
# fork
# ----------------------------------------------------------------------------
def fork_outline():
    tine_w, gap, tine_l = 6.0, 6.0, 34.0
    head_w = 3 * tine_w + 2 * gap
    parts = []
    for i in (-1, 0, 1):                                         # tines (along +Y)
        x = i * (tine_w + gap)
        parts.append(CrossSection.square((tine_w, tine_l), center=True).translate((x, tine_l / 2))
                     + CrossSection.circle(tine_w / 2, 32).translate((x, tine_l)))
    head = CrossSection.batch_hull([
        CrossSection.square((head_w, 2), center=True).translate((0, 1)),
        CrossSection.circle(6, 48).translate((0, -16))])
    handle = CrossSection.batch_hull([
        CrossSection.circle(6, 48).translate((0, -16)),
        CrossSection.circle(9.5, 64).translate((0, -88))])
    cs = CrossSection.batch_boolean(parts + [head, handle], OpType.Add)
    # soften inside corners between the tines
    cs = cs.offset(1.5, JoinType.Round, 2.0, 32).offset(-1.5, JoinType.Round, 2.0, 32)
    hang = CrossSection.circle(4.0, 48).translate((0, -88))      # hanging hole
    return cs - hang


def fork():
    cs = fork_outline()
    steps = [0.6, 0.4, 0.2]            # 0.2 mm stepped edge round-over, top and bottom
    layers = []
    z = 0.0
    for o in steps:
        layers.append(Manifold.extrude(cs.offset(-o, JoinType.Round), 0.2).translate((0, 0, z))); z += 0.2
    mid = FORK_T - 2 * len(steps) * 0.2
    layers.append(Manifold.extrude(cs, mid).translate((0, 0, z))); z += mid
    for o in steps[::-1]:
        layers.append(Manifold.extrude(cs.offset(-o, JoinType.Round), 0.2).translate((0, 0, z))); z += 0.2
    m = layers[0]
    for l in layers[1:]:
        m += l
    return m


# ----------------------------------------------------------------------------
def write_stl(m, path):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    t = np.asarray(mesh.tri_verts)
    tri = v[t]
    nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = nrm, tri
    with open(path, "wb") as f:
        f.write(b"pasta play set - 3Dthat".ljust(80, b" "))
        f.write(struct.pack("<I", len(t)))
        f.write(rec.tobytes())


PARTS = {
    "noodle_x6": noodle,
    "pasta_box": pasta_box,
    "pasta_box_lid": pasta_box_lid,
    "bowl": bowl,
    "fork": fork,
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for name, fn in PARTS.items():
        m = fn()
        bb = m.bounding_box()
        print(f"{name:16s} {bb[3]-bb[0]:6.1f} x {bb[4]-bb[1]:6.1f} x {bb[5]-bb[2]:6.1f} mm  "
              f"vol {m.volume()/1000:6.1f} cm3  tris {m.num_tri()}  genus {m.genus()}")
        write_stl(m, os.path.join(out, name + ".stl"))
