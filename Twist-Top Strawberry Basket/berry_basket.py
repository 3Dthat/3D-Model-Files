#!/usr/bin/env python3
"""Twist-Top Strawberry Basket  (original design, 3Dthat)

  strawberry_x4       chunky strawberry (prints leaf end down)
  strawberry_top_x4   leafy cap that screws into the berry: twist to "hull" it
  berry_basket        slotted basket that holds four

Prints without supports, as exported.   Run: python3 berry_basket.py [outdir]
"""
import sys
import numpy as np
from manifold3d import Manifold, CrossSection
from toykit import thread, star_cs, rounded_rect, export, SEG

B_R, B_H = 18.0, 42.0
POST_R, POST_L = 5.0, 9.5
DEPTH, LEAD, STARTS, TIP, GAP = 1.3, 10.0, 2, 0.8, 0.4
LEAF_T = 2.4
BASKET_BOT, BASKET_TOP, BASKET_H, BASKET_WALL = 80.0, 94.0, 40.0, 2.0


def berry_r(z):
    return B_R * np.sin(np.pi * ((z + 7.0) / (B_H + 7.0)) ** 0.62) ** 0.9


def strawberry():
    z = np.linspace(0, B_H - 0.4, 80)
    prof = [(0, 0)] + [(berry_r(v), v) for v in z] + [(0, B_H)]
    m = Manifold.revolve(CrossSection([np.array(prof)]), 96)
    # seed dimples
    seeds = []
    for i, zz in enumerate(np.arange(6.0, B_H - 6, 6.5)):
        r = berry_r(zz)
        n = max(4, int(2 * np.pi * r / 9.5))
        for k in range(n):
            a = 2 * np.pi * (k + 0.5 * (i % 2)) / n
            seeds.append(Manifold.sphere(1.5, 12).scale((1, 1, 1.5)).translate(((r + 0.3) * np.cos(a), (r + 0.3) * np.sin(a), zz)))
    m -= Manifold.batch_boolean(seeds, __import__("manifold3d").OpType.Add)
    rh = POST_R + DEPTH + GAP
    hole = Manifold.cylinder(POST_L + 1.0, rh, rh, 64) + Manifold.cylinder(rh, rh, 0.01, 64).translate((0, 0, POST_L + 1.0))
    m -= hole.translate((0, 0, -0.01))
    m += thread(rh, DEPTH, LEAD, STARTS, 0.0, POST_L, TIP, internal=True)
    return m


def strawberry_top():
    m = Manifold.extrude(star_cs(6, 18.0, 9.0, 1.2), LEAF_T)
    post = Manifold.cylinder(POST_L, POST_R, POST_R, 48) + thread(POST_R, DEPTH, LEAD, STARTS, 0.0, POST_L - 0.8, TIP)
    post ^= Manifold.cylinder(POST_L, POST_R + DEPTH + POST_L - 1.2, POST_R + DEPTH - 1.2, 48)
    return m + post.translate((0, 0, LEAF_T))


def berry_basket():
    s = BASKET_TOP / BASKET_BOT
    m = Manifold.extrude(rounded_rect(BASKET_BOT, BASKET_BOT, 8), BASKET_H, 0, 0, (s, s))
    ib = BASKET_BOT - 2 * BASKET_WALL
    si = (BASKET_TOP - 2 * BASKET_WALL) / ib
    m -= Manifold.extrude(rounded_rect(ib, ib, 6), BASKET_H, 0, 0, (si, si)).translate((0, 0, BASKET_WALL))
    slot = CrossSection([np.array([(-2.5, 8), (2.5, 8), (2.5, BASKET_H - 12), (0, BASKET_H - 9.5), (-2.5, BASKET_H - 12)])])
    cut = Manifold.extrude(slot, 120).translate((0, 0, -60)).rotate((90, 0, 0))
    for x in (-24, -12, 0, 12, 24):
        m -= cut.translate((x, 0, 0))
        m -= cut.rotate((0, 0, 90)).translate((0, x, 0))
    return m


def build():
    return {"strawberry_x4": strawberry(), "strawberry_top_x4": strawberry_top(), "berry_basket": berry_basket()}


if __name__ == "__main__":
    export(build(), sys.argv[1] if len(sys.argv) > 1 else "stl")
