#!/usr/bin/env python3
"""Fill and Spill Coffee Mug  (original design, 3Dthat)

  mug      the inside wall carries an 8-start thread
  coffee   a disc of "coffee" that rides the thread: turn the heart to raise the level (refill)
           or lower it (drink). Keep turning at the top and it comes right out (spill).

Prints without supports, as exported.   Run: python3 coffee_mug.py [outdir]
"""
import sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType
from toykit import thread, export, SEG

MUG_RI, MUG_WALL, MUG_H, MUG_FLOOR = 27.0, 2.6, 64.0, 2.6
DEPTH, LEAD, STARTS, TIP, GAP = 1.5, 64.0, 8, 2.0, 0.4
DISC_T = 8.0


def mug():
    ro = MUG_RI + MUG_WALL
    prof = [(0, 0), (ro - 0.6, 0), (ro, 0.6), (ro, MUG_H - 1.0), (ro - 1.0, MUG_H), (0, MUG_H)]
    m = Manifold.revolve(CrossSection([np.array(prof)]), 128)
    # handle: both arms slope at 45 degrees so it prints upright with no supports
    outer = CrossSection([np.array([(MUG_RI + 0.6, 8), (46.5, 27), (46.5, 41), (MUG_RI + 0.6, 60)])])
    inner = CrossSection([np.array([(MUG_RI, 19.5), (40.5, 30), (40.5, 38), (MUG_RI, 51.5)])])
    ring = (outer - inner).offset(-1.0, JoinType.Round, 2.0, 32).offset(1.0, JoinType.Round, 2.0, 32)
    m += Manifold.extrude(ring, 12).translate((0, 0, -6)).rotate((90, 0, 0))
    m -= Manifold.cylinder(MUG_H, MUG_RI, MUG_RI, 128).translate((0, 0, MUG_FLOOR))
    m += thread(MUG_RI, DEPTH, LEAD, STARTS, MUG_FLOOR, MUG_H - 5.0, TIP, internal=True)
    return m


def heart_cs(size):
    t = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    return CrossSection([(np.c_[x, y + 2.5] * size / 32.0)[::-1]])


def coffee():
    rc = MUG_RI - DEPTH - GAP
    prof = [(0, 0), (rc - 0.6, 0), (rc, 0.6), (rc, DISC_T - 0.6), (rc - 0.6, DISC_T), (0, DISC_T)]
    m = Manifold.revolve(CrossSection([np.array(prof)]), 128)
    m += thread(rc, DEPTH - 0.1, LEAD, STARTS, 0.0, DISC_T, TIP)
    m += Manifold.extrude(heart_cs(30.0), 7.0, 0, 0, (0.86, 0.86)).translate((0, 0, DISC_T))   # finger grip
    return m


def build():
    return {"mug": mug(), "coffee": coffee()}


if __name__ == "__main__":
    export(build(), sys.argv[1] if len(sys.argv) > 1 else "stl")
