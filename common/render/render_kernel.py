"""Compiled (numba) versions of the two slow loops of the renders. A helper for tube.py and eight.py, not a program.

The same arithmetic as the numpy code they replace, one point or ray at a time:
bounce()       tube.maps(): the light each wall point gets from the rest of the wall; agrees with numpy to
               rounding (about 1e-15 of the value), because the sums are added in another order
nearest_box()  eight.Scene.trace(): the first box each ray meets; the same numbers exactly
Each point or ray is computed on its own, so the result does not depend on the number of threads.

The first call after a change compiles (a few seconds); the compiled code is kept in __pycache__, where
other processes load it. Without numba the callers use numpy (tube.kernel() chooses). A change to the
physics must be made here and in the numpy code; run.py's --engine compares them.
"""
import math

import numba
import numpy as np
from numba import njit, prange


def set_threads(n):
    """Use n threads in this process, at most numba's own limit."""
    numba.set_num_threads(max(1, min(n, numba.config.NUMBA_NUM_THREADS)))


def compile_all():
    """Compile both loops, or load them from __pycache__, so that the worker processes need not compile."""
    one, v = np.ones((1, 3)), np.ones(3)
    bounce(one, one, 1.0, np.ones((1, 9)), 1.0, 1.0, 1.0, True, 1.0, 1.0, 1.0, v, v)
    nearest_box(one, one, np.ones((1, 3), np.float32), np.ones((1, 3), np.float32))


@njit(cache=True, inline="always", error_model="numpy")
def _hits_box(ax, ay, az, dx, dy, dz, lo, hi):
    """tube.battery_block() for a box: the segment from a, along d to its end, meets lo..hi."""
    tn, tf = -np.inf, np.inf
    a, d = (ax, ay, az), (dx, dy, dz)
    for k in range(3):
        t1, t2 = (lo[k] - a[k]) / d[k], (hi[k] - a[k]) / d[k]
        if math.isnan(t1) or math.isnan(t2):       # along a face: this axis decides nothing
            continue
        tn, tf = max(tn, min(t1, t2)), min(tf, max(t1, t2))
    return tf >= tn and tn < 1 and tf > 0


@njit(cache=True, parallel=True, error_model="numpy")
def bounce(P, Nin, dA, E1, rho, half_w, half_l, cylinder, bx, by, br, lo, hi):
    """The wall's one inter-reflection. P, Nin: wall points and inward normals; E1: direct light (n, 9).
    The battery is a cylinder along Z (bx, by, br, from lo[2] to hi[2]) or, if not `cylinder`, the box lo..hi."""
    n, m = P.shape[0], E1.shape[1]
    E2 = np.zeros((n, m))
    for i in prange(n):
        ax, ay, az = P[i, 0], P[i, 1], P[i, 2]
        s = np.zeros(m)
        for j in range(n):
            dx, dy, dz = P[j, 0] - ax, P[j, 1] - ay, P[j, 2] - az      # source minus receiver
            d2 = dx * dx + dy * dy + dz * dz
            if d2 < 1:
                continue
            d = math.sqrt(d2)
            cs = -(dx * Nin[j, 0] + dy * Nin[j, 1] + dz * Nin[j, 2]) / d
            cr = (dx * Nin[i, 0] + dy * Nin[i, 1] + dz * Nin[i, 2]) / d
            if not (cs > 0 and cr > 0):
                continue
            by_ = P[j, 1]
            if ay * by_ < 0:                                           # crosses the board's plane
                t = ay / (ay - by_)
                if abs(ax + t * dx) < half_w and abs(az + t * dz) < half_l:
                    continue
            if cylinder:
                qx, qy = ax - bx, ay - by
                t = min(max(-(qx * dx + qy * dy) / max(dx * dx + dy * dy, 1e-9), 0.0), 1.0)
                ex, ey, zq = qx + t * dx, qy + t * dy, az + t * dz
                if ex * ex + ey * ey < br * br and zq > lo[2] and zq < hi[2]:
                    continue
            elif _hits_box(ax, ay, az, dx, dy, dz, lo, hi):
                continue
            k = cs * cr / (np.pi * d2) * dA
            for c in range(m):
                s[c] += k * E1[j, c]
        for c in range(m):
            E2[i, c] = rho * s[c]
    return E2


@njit(cache=True, parallel=True, error_model="numpy")
def nearest_box(O, D, BMIN, BMAX):
    """For each ray: distance to the first box (inf if none), the box's number and the normal of the face it enters."""
    n = O.shape[0]
    tb, ib, nb = np.full(n, np.inf), np.zeros(n, np.int64), np.zeros((n, 3))
    for r in prange(n):
        i0 = 1.0 / (1e-9 if abs(D[r, 0]) < 1e-9 else D[r, 0])
        i1 = 1.0 / (1e-9 if abs(D[r, 1]) < 1e-9 else D[r, 1])
        i2 = 1.0 / (1e-9 if abs(D[r, 2]) < 1e-9 else D[r, 2])
        ax = 0
        for b in range(BMIN.shape[0]):
            a0, b0 = (BMIN[b, 0] - O[r, 0]) * i0, (BMAX[b, 0] - O[r, 0]) * i0
            a1, b1 = (BMIN[b, 1] - O[r, 1]) * i1, (BMAX[b, 1] - O[r, 1]) * i1
            a2, b2 = (BMIN[b, 2] - O[r, 2]) * i2, (BMAX[b, 2] - O[r, 2]) * i2
            l0, l1, l2 = min(a0, b0), min(a1, b1), min(a2, b2)
            tn = max(l0, l1, l2)
            if min(max(a0, b0), max(a1, b1), max(a2, b2)) >= max(tn, 1e-4) and tn < tb[r]:
                tb[r], ib[r] = tn, b
                ax = 0 if l0 == tn else (1 if l1 == tn else 2)         # the first of equals, as argmax
        if tb[r] < np.inf:
            nb[r, ax] = -np.sign(D[r, ax])
    return tb, ib, nb
