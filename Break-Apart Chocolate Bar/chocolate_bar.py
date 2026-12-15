#!/usr/bin/env python3
"""Break-Apart Chocolate Bar  (original design, 3Dthat)

  chocolate_piece_x8   squares that press together with hidden puzzle knobs and snap apart
  wrapper              sleeve the 2 x 4 bar slides into

Prints without supports, as exported.   Run: python3 chocolate_bar.py [outdir]
"""
import sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType
from toykit import rounded_rect, star_cs, text_on_wall, export, SEG

SQ, BASE_T, TOP_T = 28.0, 4.6, 4.4      # square size, base slab, pillow top
KNOB_R, KNOB_OUT, NECK_W, KNOB_T = 3.1, 3.5, 3.8, 3.4
KNOB_GAP = 0.22                         # socket is this much bigger all round
COLS, ROWS = 2, 4
WRAP_GAP, WRAP_WALL, WRAP_H = 0.6, 1.6, 78.0


def knob_cs(grow=0.0):
    cs = CrossSection.circle(KNOB_R, 48).translate((KNOB_OUT, 0)) + \
        CrossSection.square((KNOB_OUT + 1.0, NECK_W), True).translate(((KNOB_OUT - 1.0) / 2, 0))
    return cs.offset(grow, JoinType.Round, 2.0, 32) if grow else cs


def chocolate_piece():
    m = Manifold.extrude(rounded_rect(SQ, SQ, 1.5), BASE_T)
    s = (SQ - 3.0 - 2 * TOP_T * 0.6) / (SQ - 3.0)
    m += Manifold.extrude(rounded_rect(SQ - 3.0, SQ - 3.0, 2.0), TOP_T, 0, 0, (s, s)).translate((0, 0, BASE_T))
    m -= Manifold.extrude(star_cs(5, 7.5, 3.6), 1.0).translate((0, 0, BASE_T + TOP_T - 0.6))
    knob = Manifold.extrude(knob_cs(), KNOB_T)
    sock = Manifold.extrude(knob_cs(KNOB_GAP), KNOB_T + 0.5).translate((0, 0, -0.01))
    m += knob.translate((SQ / 2, 0, 0)) + knob.rotate((0, 0, 90)).translate((0, SQ / 2, 0))
    m -= sock.translate((-SQ / 2, 0, 0)) + sock.rotate((0, 0, 90)).translate((0, -SQ / 2, 0))
    return m


def wrapper():
    w = COLS * SQ + KNOB_OUT + KNOB_R + 2 * WRAP_GAP
    d = BASE_T + TOP_T + 2 * WRAP_GAP
    W, D = w + 2 * WRAP_WALL, d + 2 * WRAP_WALL
    m = Manifold.extrude(rounded_rect(W, D, 2.4), WRAP_H)
    m -= Manifold.extrude(rounded_rect(w, d, 0.8), WRAP_H).translate((0, 0, WRAP_WALL))
    m -= text_on_wall("CHOCO", 9.0, 0.5).translate((0, -D / 2, WRAP_H / 2))
    # thumb notch at the open end
    m -= Manifold.cylinder(D + 2, 9, 9, 48).translate((0, 0, -D / 2 - 1)).rotate((90, 0, 0)).translate((0, 0, WRAP_H + 2))
    return m


def build():
    return {"chocolate_piece_x8": chocolate_piece(), "wrapper": wrapper()}


if __name__ == "__main__":
    export(build(), sys.argv[1] if len(sys.argv) > 1 else "stl")
