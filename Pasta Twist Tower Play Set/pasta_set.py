#!/usr/bin/env python3
"""Twist-Down Pasta Play Set  (original design, 3Dthat)

  noodle_x8     twisted three-lobe noodle
  pasta_tower   four twisted chutes: drop a noodle in the top and it spins its way down.
                Slots let you watch. Each chute holds two noodles; the top one sticks out.
  tower_base    tray the tower stands in. Lift the tower off and the pasta is served.
  twirl_fork    the socket on the end twists onto a noodle to pick it up
  bowl

Everything prints without supports, as exported.
Needs: pip install manifold3d numpy matplotlib      Run: python3 pasta_set.py [outdir]
"""
import sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType, OpType
from toykit import rounded_rect, text_on_wall, export, SEG

# ---------------------------------------------------------------- parameters (mm)
LEAD = 84.0            # noodle rise per full turn (steep, so it spins down under its own weight)
N_LEN = 54.0           # noodle length
LOBE_R, LOBE_C, CORE_R = 5.2, 5.8, 5.5    # three lobes of radius LOBE_R centred LOBE_C out, round core
CHUTE_GAP = 0.7        # clearance, noodle to chute (per side)
SOCKET_GAP = 0.5       # clearance, noodle to fork socket
TUBE_WALL = 1.8
TUBE_H = 92.0          # two noodles = 108, so the top one stands 16 proud for the fork
PITCH = 29.0           # chute spacing
BOX = 64.0             # tower footprint
COLLAR_H = 22.0
BOWL_RB, BOWL_RT, BOWL_H, BOWL_WALL, BOWL_FLOOR = 30.0, 55.0, 40.0, 2.6, 2.4


def twist(h):
    return 360.0 * h / LEAD


def noodle_cs(grow=0.0):
    parts = [CrossSection.circle(CORE_R, 64)]
    for k in range(3):
        a = np.radians(90 + 120 * k)
        parts.append(CrossSection.circle(LOBE_R, 64).translate((LOBE_C * np.cos(a), LOBE_C * np.sin(a))))
    cs = CrossSection.batch_boolean(parts, OpType.Add)
    cs = cs.offset(1.2, JoinType.Round, 2.0, 48).offset(-1.2, JoinType.Round, 2.0, 48)   # soften the valleys
    return cs.offset(grow, JoinType.Round, 2.0, 48) if grow else cs


def twisted(cs, h, z0=0.0, scale_top=1.0):
    """Twisted extrusion that stays in phase with a noodle whose base is at z=0."""
    m = Manifold.extrude(cs, h, int(max(h, 2)), twist(h), (scale_top, scale_top))
    return m.rotate((0, 0, twist(z0))).translate((0, 0, z0))


def noodle():
    rmax = LOBE_C + LOBE_R
    c = 2.6
    prof = [(0, 0), (rmax - c, 0), (rmax + 0.2, c + 0.2), (rmax + 0.2, N_LEN - c - 0.2), (rmax - c, N_LEN), (0, N_LEN)]
    return twisted(noodle_cs(), N_LEN) ^ Manifold.revolve(CrossSection([np.array(prof)]), SEG)


def pasta_tower():
    centers = [(sx * PITCH / 2, sy * PITCH / 2) for sx in (-1, 1) for sy in (-1, 1)]
    outer = noodle_cs(CHUTE_GAP + TUBE_WALL)
    body = Manifold.extrude(rounded_rect(BOX, BOX, 6), 3.0)
    collar = rounded_rect(BOX, BOX, 6) - rounded_rect(BOX - 4, BOX - 4, 4)
    body += Manifold.extrude(collar, COLLAR_H)
    for (x, y) in centers:
        body += twisted(outer, TUBE_H).translate((x, y, 0))
    # webs tying neighbouring chutes together
    h = PITCH / 2
    for (x, y, w, d) in [(0, h, PITCH, 2), (0, -h, PITCH, 2), (h, 0, 2, PITCH), (-h, 0, 2, PITCH)]:
        body += Manifold.cube((w, d, TUBE_H), True).translate((x, y, TUBE_H / 2))
    cav = noodle_cs(CHUTE_GAP)
    for (x, y) in centers:
        body -= twisted(cav, TUBE_H + 2, -1).translate((x, y, 0))
        # viewing slot on the outward corner, pointed top so it prints clean
        z0, z1, w = COLLAR_H + 8, TUBE_H - 12, 9.0
        slot = CrossSection([np.array([(-w / 2, z0), (w / 2, z0), (w / 2, z1), (0, z1 + w / 2), (-w / 2, z1)])])
        cut = Manifold.extrude(slot, 16).rotate((90, 0, 0)).translate((0, -4.5, 0))
        body -= cut.rotate((0, 0, np.degrees(np.arctan2(x, -y)))).translate((x, y, 0))
    body -= text_on_wall("PASTA", 10.0).translate((0, -BOX / 2, COLLAR_H / 2 + 0.5))
    return body


def tower_base():
    gap, wall, floor, lip = 0.3, 2.2, 2.4, 9.0
    inner = BOX + 2 * gap
    m = Manifold.extrude(rounded_rect(inner + 2 * wall, inner + 2 * wall, 6 + gap + wall), floor + lip)
    m -= Manifold.extrude(rounded_rect(inner, inner, 6 + gap), lip + 1).translate((0, 0, floor))
    # finger scallops on two sides to grab the tower collar
    for s in (-1, 1):
        m -= Manifold.cylinder(20, 13, 13, 64).rotate((0, 90, 0)).translate((s * (inner / 2 + wall) - 10, 0, floor + lip + 5))
    return m


def twirl_fork():
    sock_h, depth, roof, taper = 20.0, 18.0, 12.0, 14.0
    outer = noodle_cs(SOCKET_GAP + 2.0)
    m = twisted(outer, sock_h)
    m += twisted(outer, taper, sock_h, scale_top=0.48)                 # neck down to the handle
    hr = 6.5
    m += Manifold.cylinder(128 - sock_h - taper + 2, hr, hr, 48).translate((0, 0, sock_h + taper - 2))
    m += Manifold.sphere(hr, 48).translate((0, 0, 128))
    cav = noodle_cs(SOCKET_GAP)
    m -= twisted(cav, depth + 1, -1)
    m -= twisted(cav, roof, depth, scale_top=0.04)                     # self-supporting pointed roof
    return m


def bowl():
    n = 40
    z = np.linspace(0, BOWL_H, n)
    ro = BOWL_RB + (BOWL_RT - BOWL_RB) * np.sin(np.pi / 2 * z / BOWL_H)
    zi = np.linspace(BOWL_FLOOR, BOWL_H, n)
    ri = BOWL_RB + (BOWL_RT - BOWL_RB) * np.sin(np.pi / 2 * zi / BOWL_H) - BOWL_WALL
    rim = [(BOWL_RT - BOWL_WALL / 2 + BOWL_WALL / 2 * np.cos(a), BOWL_H + BOWL_WALL / 2 * np.sin(a))
           for a in np.linspace(0, np.pi, 9)[1:-1]]
    c = 0.6
    prof = [(0, 0), (BOWL_RB - c, 0)] + [(r, zz) for r, zz in zip(ro, z) if zz >= c] + rim \
        + list(zip(ri[::-1], zi[::-1])) + [(0, BOWL_FLOOR)]
    return Manifold.revolve(CrossSection([np.array(prof)]), 128)


def build():
    return {"noodle_x8": noodle(), "pasta_tower": pasta_tower(), "tower_base": tower_base(),
            "twirl_fork": twirl_fork(), "bowl": bowl()}


if __name__ == "__main__":
    export(build(), sys.argv[1] if len(sys.argv) > 1 else "stl")
