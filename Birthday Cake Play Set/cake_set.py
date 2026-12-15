#!/usr/bin/env python3
"""Birthday Cake Play Set  (original design, 3Dthat)

  cake_slice_x6   six slices make the cake. Frosting band and drips, candle socket on top,
                  and a slot underneath for the server.
  candle_x6       square candles that push into the slices (print flat)
  cake_plate
  cake_server     slides into the slot under a slice to lift it out

Prints without supports, as exported.   Run: python3 cake_set.py [outdir]
"""
import sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType, OpType
from toykit import export, SEG

CAKE_R, CAKE_H, N_SLICE = 45.0, 34.0, 6
SLICE_GAP = 0.3
CANDLE = 6.0                    # square candle body
CANDLE_HOLE, HOLE_DEPTH, CANDLE_AT = 6.5, 12.0, 26.0
SLOT_W, SLOT_H = 20.0, 3.4
PLATE_R = 60.0


def wedge_cs(r):
    half = np.pi / N_SLICE
    tri = CrossSection([np.array([(0, 0), (2 * r * np.cos(half), -2 * r * np.sin(half)),
                                  (2 * r * np.cos(half), 2 * r * np.sin(half))])])
    return tri


def round_in(cs, inset, r=1.2):
    return cs.offset(-(inset + r), JoinType.Round, 2.0, 32).offset(r, JoinType.Round, 2.0, 32)


def cake_slice():
    footprint = round_in(wedge_cs(CAKE_R) ^ CrossSection.circle(CAKE_R, 180), SLICE_GAP)
    m = Manifold.extrude(footprint, CAKE_H)
    # frosting band round the top edge, 45 degree underside
    side = Manifold.extrude(round_in(wedge_cs(CAKE_R + 5), SLICE_GAP), CAKE_H)
    rb = CAKE_R - SLICE_GAP
    band = Manifold.revolve(CrossSection([np.array([(rb - 2, CAKE_H - 9.4), (rb + 1.6, CAKE_H - 5.8),
                                                    (rb + 1.6, CAKE_H), (rb - 2, CAKE_H)])]), 180)
    drips = band
    for deg, length in [(-21, 9), (-10.5, 15), (0, 8), (10.5, 13), (21, 10)]:
        a = np.radians(deg)
        d = Manifold.cylinder(length, 3.0, 3.0, 32).translate((0, 0, CAKE_H - 5 - length)) \
            + Manifold.sphere(3.0, 32).translate((0, 0, CAKE_H - 5 - length))
        drips += d.translate(((rb - 1.4) * np.cos(a), (rb - 1.4) * np.sin(a), 0))
    m += drips ^ side
    # candle socket
    m -= Manifold.cube((CANDLE_HOLE, CANDLE_HOLE, HOLE_DEPTH + 1), True).translate(
        (CANDLE_AT, 0, CAKE_H - HOLE_DEPTH / 2 + 0.5))
    # server slot underneath
    m -= Manifold.cube((60, SLOT_W, SLOT_H * 2), True).translate((14 + 30, 0, 0))
    return m


def candle():
    body = CrossSection.square((CANDLE, 42), True).translate((0, 21))
    flame = CrossSection.batch_hull([CrossSection.circle(4.2, 48).translate((0, 46)),
                                     CrossSection.circle(1.0, 24).translate((0, 56))])
    return Manifold.extrude(body + flame, CANDLE)


def cake_plate():
    prof = [(0, 0), (PLATE_R - 10, 0), (PLATE_R, 10), (PLATE_R - 3.0, 10), (PLATE_R - 11.2, 2.4), (0, 2.4)]
    return Manifold.revolve(CrossSection([np.array(prof)]), 180)


def cake_server():
    blade = CrossSection.batch_hull([CrossSection.circle(3.0, 32).translate((0, 44)),
                                     CrossSection.square((18, 2), True).translate((0, 1))])
    neck = CrossSection.batch_hull([CrossSection.square((18, 2), True).translate((0, 1)),
                                    CrossSection.circle(5.0, 32).translate((0, -14))])
    handle = CrossSection.batch_hull([CrossSection.circle(5.0, 32).translate((0, -14)),
                                      CrossSection.circle(8.0, 48).translate((0, -80))])
    cs = CrossSection.batch_boolean([blade, neck, handle], OpType.Add)
    return Manifold.extrude(cs, 2.6) + Manifold.extrude(handle.offset(-1.5, JoinType.Round, 2.0, 32), 5.0)


def build():
    return {"cake_slice_x6": cake_slice(), "candle_x6": candle(), "cake_plate": cake_plate(),
            "cake_server": cake_server()}


if __name__ == "__main__":
    export(build(), sys.argv[1] if len(sys.argv) > 1 else "stl")
