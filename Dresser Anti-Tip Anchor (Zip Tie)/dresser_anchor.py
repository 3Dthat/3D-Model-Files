"""Printable dresser anti-tip anchor for a heavy (~200 lb) zip tie.
Two identical brackets: one screws into a wall stud, one into the dresser.

v1 (tall thin ear like the steel original) failed FEA for sideways pulls.
This version: a low, full-width block with the tie tunnel just above the plate,
PRINTED ON ITS SIDE (one long 96 mm edge on the bed, tunnel vertical) so the
bending stresses from every pull direction run along the layers, not across them.
No supports needed.  Units: mm.  Z = away from the wall, Y = print-up direction.
"""
import numpy as np
from manifold3d import Manifold, CrossSection

# ---- parameters ----
PLATE_L, PLATE_W, PLATE_T = 96.0, 34.0, 8.0
EDGE_CH = 3.0                         # 45 deg chamfer on the plate's corner edges
HOLE_X, HOLE_D = 37.0, 5.5            # #10 / 5 mm wood screws, with washers
BLOCK_HALF, BLOCK_H = 26.0, 14.0      # block above the plate (rounded profile in XZ)
BASE_R = 3.0                          # fillet where the block ends meet the plate
TOP_CH = 4.0                          # 45 deg chamfer on the block's long top edges (tie wraps here)
TUN_L, TUN_H, TUN_FLOOR = 13.0, 4.6, 2.0   # tie tunnel (fits ~9 x 2.2 mm 175-250 lb ties)
FLARE = 2.0                           # rounded flare at both tunnel mouths
SEG = 96


def stadium(l, w, n=SEG):
    r = w / 2
    pts = []
    for a in np.linspace(-np.pi / 2, np.pi / 2, n // 2):
        pts.append((l / 2 - r + r * np.cos(a), r * np.sin(a)))
    for a in np.linspace(np.pi / 2, 3 * np.pi / 2, n // 2):
        pts.append((-l / 2 + r + r * np.cos(a), r * np.sin(a)))
    return CrossSection([pts])


def xz_extrude(poly_xz, t):
    """Extrude an XZ outline (CCW) symmetrically through Y by thickness t."""
    m = Manifold.extrude(CrossSection([poly_xz]), t).rotate((90, 0, 0))
    return m.translate((0, t / 2, 0))


def yz_extrude(poly_yz, length):
    """Extrude a YZ outline (CCW) symmetrically along X."""
    m = Manifold.extrude(CrossSection([poly_yz]), length)
    return m.transform([[0, 0, 1, -length / 2], [1, 0, 0, 0], [0, 1, 0, 0]])


def build():
    L, W, c = PLATE_L / 2, PLATE_W / 2, EDGE_CH
    plate = Manifold.extrude(CrossSection([[(-L + c, -W), (L - c, -W), (L, -W + c), (L, W - c),
                                            (L - c, W), (-L + c, W), (-L, W - c), (-L, -W + c)]]), PLATE_T)

    # block profile in XZ: rounded top, concave fillet at the plate
    zs = np.concatenate([np.linspace(0, BASE_R, 16), np.linspace(BASE_R, BLOCK_H, SEG // 2)[1:]])
    w = BLOCK_HALF * np.sqrt(np.clip(1 - (zs / BLOCK_H) ** (1 / 0.3), 0, 1))
    w += np.where(zs < BASE_R, BASE_R - np.sqrt(np.clip(BASE_R ** 2 - (BASE_R - zs) ** 2, 0, None)), 0)
    right = [(wi, PLATE_T + z) for wi, z in zip(w, zs)]
    arch = [(w[0], PLATE_T - 1)] + right[:-1] + [(0.0, PLATE_T + BLOCK_H)] + \
           [(-x, z) for x, z in right[::-1][1:]] + [(-w[0], PLATE_T - 1)]
    top = PLATE_T + BLOCK_H
    yz = [(-W, PLATE_T - 1), (W, PLATE_T - 1), (W, top - TOP_CH), (W - TOP_CH, top),
          (-W + TOP_CH, top), (-W, top - TOP_CH)]
    block = xz_extrude(arch, PLATE_W) ^ yz_extrude(yz, 2 * (BLOCK_HALF + BASE_R) + 2)
    body = plate + block

    for x in (-HOLE_X, HOLE_X):
        body -= Manifold.cylinder(PLATE_T * 3, HOLE_D / 2, -1.0, 48).translate((x, 0, -PLATE_T))

    # tie tunnel through the block (along Y) with rounded flared mouths
    zc = PLATE_T + TUN_FLOOR + TUN_H / 2
    tunnel = Manifold.extrude(stadium(TUN_L, TUN_H), PLATE_W + 10).translate((0, 0, -(PLATE_W + 10) / 2))
    body -= tunnel.rotate((90, 0, 0)).translate((0, 0, zc))

    def slab(grow, y):
        s = Manifold.extrude(stadium(TUN_L + 2 * grow, TUN_H + 2 * grow), 0.01).translate((0, 0, -0.005))
        return s.rotate((90, 0, 0)).translate((0, y, zc))

    steps = 12
    for s in (1, -1):
        for i in range(steps):
            t0, t1 = i / steps * np.pi / 2, (i + 1) / steps * np.pi / 2
            g0, d0 = FLARE * (1 - np.cos(t0)), FLARE * (1 - np.sin(t0))
            g1, d1 = FLARE * (1 - np.cos(t1)), FLARE * (1 - np.sin(t1))
            body -= Manifold.batch_hull([slab(g0, s * (W - d0)), slab(g1, s * (W - d1))])
    return body


def save_stl(m, path, print_pose=False):
    import trimesh
    if print_pose:   # lay it on its side: -Y face on the bed
        m = m.rotate((-90, 0, 0))
        bb = m.bounding_box()
        m = m.translate((0, 0, -bb[2]))
    mesh = m.to_mesh()
    trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts).export(path)


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    b = build()
    print("volume cm3", round(b.volume() / 1000, 2), "genus", b.genus(), "bbox", b.bounding_box())
    save_stl(b, f"{out}/dresser_anchor_bracket_x2.stl", print_pose=True)
    save_stl(b, f"{out}/_analysis_pose.stl")
