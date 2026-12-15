"""Small helper kit shared by the 3Dthat play-food models (manifold3d based)."""
import struct
import numpy as np
from manifold3d import Manifold, CrossSection, Mesh, JoinType, OpType

SEG = 96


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
    T = np.array(T, dtype=np.uint32)
    m = Manifold(Mesh(V, T))
    if m.volume() < 0:
        m = Manifold(Mesh(V, T[:, ::-1].copy()))
    return m


def thread(r, depth, lead, starts, z0, z1, tip=1.0, internal=False):
    """Multi-start thread ridges with 45 degree flanks (support-free either way up).
    external: ridges stand out from radius r.  internal: ridges stand in from radius r."""
    w = tip + 2 * depth
    if internal:
        sec = np.array([(r + 0.3, -w / 2), (r + 0.3, w / 2), (r - depth, tip / 2), (r - depth, -tip / 2)])
    else:
        sec = np.array([(r - 0.3, -w / 2), (r + depth, -tip / 2), (r + depth, tip / 2), (r - 0.3, w / 2)])
    out = None
    turns = (z1 - z0 + 2 * w) / lead
    for s in range(starts):
        st = []
        for deg in np.arange(0, turns * 360 + 0.01, 4.0):
            a = np.radians(deg + 360.0 * s / starts)
            zc = z0 - w + lead * deg / 360.0
            st.append(np.c_[sec[:, 0] * np.cos(a), sec[:, 0] * np.sin(a), zc + sec[:, 1]])
        m = sweep(st)
        out = m if out is None else out + m
    slab = Manifold.cylinder(z1 - z0, r + depth + 2, r + depth + 2, 48).translate((0, 0, z0))
    return out ^ slab


def rounded_rect(w, d, r):
    return CrossSection.square((w - 2 * r, d - 2 * r), center=True).offset(r, JoinType.Round, 2.0, SEG)


def star_cs(n, r_out, r_in, round_r=0.0):
    a = np.arange(2 * n) * np.pi / n + np.pi / 2
    r = np.where(np.arange(2 * n) % 2 == 0, r_out, r_in)
    cs = CrossSection([np.c_[r * np.cos(a), r * np.sin(a)]])
    if round_r:
        cs = cs.offset(-round_r, JoinType.Round, 2.0, 32).offset(round_r, JoinType.Round, 2.0, 32)
    return cs


def spiral_cs(r0, r1, turns, width):
    t = np.linspace(0, 1, 240)
    ang = t * turns * 2 * np.pi
    r = r0 + (r1 - r0) * t
    outer = np.c_[(r + width / 2) * np.cos(ang), (r + width / 2) * np.sin(ang)]
    inner = np.c_[(r - width / 2) * np.cos(ang), (r - width / 2) * np.sin(ang)]
    return CrossSection([np.vstack([outer, inner[::-1]])])


def text_cs(s, height, font="DejaVu Sans"):
    """Bold text outline centred on the origin, cap height = height."""
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), s, size=10, prop=FontProperties(family=font, weight="bold"))
    polys = [p for p in tp.to_polygons() if len(p) > 2]
    cs = CrossSection([np.asarray(p[:-1], dtype=np.float64)[::-1] for p in polys])
    x0, y0, x1, y1 = cs.bounds()
    return cs.translate((-(x0 + x1) / 2, -(y0 + y1) / 2)).scale((height / (y1 - y0),) * 2)


def text_on_wall(s, height, depth=0.6):
    """Text cutter for a flat front (-Y) wall whose outer face is at y=0. Centre at origin."""
    return Manifold.extrude(text_cs(s, height), 2 * depth).rotate((90, 0, 0)).translate((0, depth, 0))


def text_on_cylinder(s, height, R, depth=0.6):
    """Text cutter wrapped round a cylinder of radius R, facing -Y, centred at z=0."""
    m = Manifold.extrude(text_cs(s, height), 2 * depth).translate((0, 0, -depth)).refine_to_length(0.8)

    def f(v):
        th = v[:, 0] / R
        rad = R + v[:, 2]
        return np.c_[rad * np.sin(th), -rad * np.cos(th), v[:, 1]]
    return m.warp_batch(f)


def write_stl(m, path, label=b"3Dthat play food"):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    t = np.asarray(mesh.tri_verts)
    tri = v[t]
    nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = nrm, tri
    with open(path, "wb") as f:
        f.write(label.ljust(80, b" "))
        f.write(struct.pack("<I", len(t)))
        f.write(rec.tobytes())


def export(parts, out):
    """parts: dict name -> Manifold. Writes STLs and prints a size / printability report."""
    import os
    os.makedirs(out, exist_ok=True)
    for name, m in parts.items():
        bb = m.bounding_box()
        tri = np.asarray(m.to_mesh().vert_properties)[:, :3][np.asarray(m.to_mesh().tri_verts)]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        ar = np.linalg.norm(n, axis=1) / 2
        nz = n[:, 2] / np.maximum(2 * ar, 1e-12)
        bad = (nz < -np.sin(np.radians(52))) & (tri[:, :, 2].min(axis=1) > bb[2] + 0.05)
        print(f"{name:26s} {bb[3]-bb[0]:6.1f} x {bb[4]-bb[1]:6.1f} x {bb[5]-bb[2]:6.1f} mm  "
              f"{m.volume()/1000:6.1f} cm3  zmin {bb[2]:5.2f}  pieces {len(m.decompose())}  "
              f"overhang>52deg {ar[bad].sum():7.1f} mm2")
        write_stl(m, os.path.join(out, name + ".stl"))
