#!/usr/bin/env python3
"""Twist Tomato and Sauce Jar  (original design, 3Dthat)

  tomato_top / tomato_bottom   two halves on a fast 4-start thread: a flick spins them apart
  sauce_jar / sauce_jar_lid    jar with a third-of-a-turn screw lid; the tomato fits inside

Prints without supports, as exported.   Run: python3 tomato_jar.py [outdir]
"""
import sys
import numpy as np
from manifold3d import Manifold, CrossSection
from toykit import thread, star_cs, text_on_cylinder, export, SEG

# ---------------------------------------------------------------- parameters (mm)
T_R = 26.0                      # tomato radius
T_LOBE = 0.035                  # depth of the 5 lobes
POST_R, POST_L = 6.0, 11.0      # threaded post on the bottom half
T_DEPTH, T_LEAD, T_STARTS, T_TIP, T_GAP = 1.5, 24.0, 4, 1.0, 0.4

JAR_RI, JAR_H, JAR_WALL, JAR_FLOOR = 28.6, 80.0, 2.4, 2.4
NECK_H = 9.0
J_DEPTH, J_LEAD, J_STARTS, J_TIP, J_GAP = 1.2, 24.0, 6, 0.6, 0.45
JAR_RO = JAR_RI + JAR_WALL + J_DEPTH + 0.2     # body is flush with the thread crests


def tomato_body():
    s = Manifold.sphere(T_R, 128)

    def f(v):
        th = np.arctan2(v[:, 1], v[:, 0])
        rxy = np.hypot(v[:, 0], v[:, 1])
        k = 1 + T_LOBE * np.cos(5 * th) * np.clip(rxy / T_R, 0, 1)
        dip = 3.0 * np.exp(-(rxy / 9.0) ** 2) * (v[:, 2] > 0)          # hollow where the stem sits
        return np.c_[v[:, 0] * k, v[:, 1] * k, v[:, 2] - dip]
    return s.warp_batch(f)


def tomato_bottom():
    body = tomato_body()
    zb = -T_R * np.cos(np.radians(45))                                 # flat base where the wall hits 45 deg
    m = body.trim_by_plane((0, 0, 1), zb).trim_by_plane((0, 0, -1), 0)
    post = Manifold.cylinder(POST_L, POST_R, POST_R, 64)
    post += thread(POST_R, T_DEPTH, T_LEAD, T_STARTS, 0.0, POST_L - 1.0, T_TIP)
    chamfer = Manifold.cylinder(POST_L, POST_R + T_DEPTH + POST_L - 1.5, POST_R + T_DEPTH - 1.5, 64)
    m += post ^ chamfer
    return m.translate((0, 0, -zb))


def tomato_top():
    body = tomato_body()
    m = body.trim_by_plane((0, 0, 1), 0)
    leaf = Manifold.extrude(star_cs(5, 14.0, 5.5, 0.8), T_R + 5) ^ body.scale((1.055, 1.055, 1.055))
    m += leaf.trim_by_plane((0, 0, 1), 8)
    m += Manifold.cylinder(6.5, 3.2, 2.6, 32).translate((0, 0, T_R - 6))    # stem
    rh = POST_R + T_DEPTH + T_GAP
    hole = Manifold.cylinder(POST_L + 1.0, rh, rh, 64) + Manifold.cylinder(rh, rh, 0.01, 64).translate((0, 0, POST_L + 1.0))
    m -= hole.translate((0, 0, -0.01))
    m += thread(rh, T_DEPTH, T_LEAD, T_STARTS, 0.0, POST_L, T_TIP, internal=True)
    return m


def sauce_jar():
    neck_r = JAR_RI + JAR_WALL
    z_n = JAR_H - NECK_H
    prof = [(0, 0), (JAR_RO - 0.6, 0), (JAR_RO, 0.6), (JAR_RO, z_n - 1.5), (neck_r, z_n), (neck_r, JAR_H),
            (JAR_RI, JAR_H), (JAR_RI, JAR_FLOOR), (0, JAR_FLOOR)]
    m = Manifold.revolve(CrossSection([np.array(prof)]), 128)
    m += thread(neck_r, J_DEPTH, J_LEAD, J_STARTS, z_n + 1.0, JAR_H - 1.0, J_TIP)
    m -= text_on_cylinder("SAUCE", 12.0, JAR_RO).translate((0, 0, 36))
    return m


def sauce_jar_lid():
    """Printed top-down."""
    top, skirt = 2.4, NECK_H + 0.5
    rh = JAR_RI + JAR_WALL + J_DEPTH + J_GAP
    ro = rh + 2.4
    flutes = CrossSection.circle(ro, 128)
    for k in range(18):
        a = 2 * np.pi * k / 18
        flutes -= CrossSection.circle(2.2, 24).translate(((ro + 1.1) * np.cos(a), (ro + 1.1) * np.sin(a)))
    m = Manifold.extrude(flutes, top + skirt)
    m -= Manifold.cylinder(skirt + 1, rh, rh, 128).translate((0, 0, top))
    m += thread(rh, J_DEPTH, J_LEAD, J_STARTS, top, top + skirt - 0.5, J_TIP, internal=True)
    # tomato leaf star debossed into the top face (on the bed)
    m -= Manifold.extrude(star_cs(5, 16.0, 6.5, 1.0), 1.2).translate((0, 0, -0.6))
    return m


def build():
    return {"tomato_top": tomato_top(), "tomato_bottom": tomato_bottom(),
            "sauce_jar": sauce_jar(), "sauce_jar_lid": sauce_jar_lid()}


if __name__ == "__main__":
    export(build(), sys.argv[1] if len(sys.argv) > 1 else "stl")
