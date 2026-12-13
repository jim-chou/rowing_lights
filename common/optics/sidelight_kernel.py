"""Compiled (numba) version of the ray loop in sidelight_cylinder_model.trace().

The same physics as the numpy loop there, one ray at a time instead of all rays at once: it needs no
large arrays, so it runs at the processor's speed rather than the memory's. Each ray has its own random
numbers (splitmix64 from the seed and the ray's number), so a result does not depend on how the rays
are split between processes, but the numbers are not numpy's: results agree with the numpy loop to
within the Monte Carlo noise, not digit for digit.

Not run by itself; sidelight_cylinder_model.trace() calls trace_rays(). The first call in a new
environment compiles it (about 10 s); the compiled code is kept in __pycache__.
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Example:\n  .venv/Scripts/python.exe common/optics/sidelight_kernel.py\n\nVersion: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)
    with perflog.run(__file__, VERSION):
        print(__doc__)
        sys.exit()

import math

import numpy as np
from numba import njit

_GOLDEN = np.uint64(0x9E3779B97F4A7C15)
_M1 = np.uint64(0xBF58476D1CE4E5B9)
_M2 = np.uint64(0x94D049BB133111EB)


@njit(cache=True, inline="always")
def _next(state):
    """splitmix64: (new state, uniform in [0, 1))."""
    state = state + _GOLDEN
    z = state
    z = (z ^ (z >> np.uint64(30))) * _M1
    z = (z ^ (z >> np.uint64(27))) * _M2
    z = z ^ (z >> np.uint64(31))
    return state, (z >> np.uint64(11)) * (1.0 / 9007199254740992.0)


@njit(cache=True, inline="always")
def _cos_power(state, nx, ny, nz, m):
    """A direction with intensity ~ cos^m about the unit normal (nx, ny, nz), as cos_power() in the model."""
    state, u1 = _next(state)
    state, u2 = _next(state)
    ct = u1 ** (1.0 / (m + 1.0))
    st = math.sqrt(max(1.0 - ct * ct, 0.0))
    phi = 2.0 * math.pi * u2
    if abs(nx) < 0.9:
        ax, ay, az = 1.0, 0.0, 0.0
    else:
        ax, ay, az = 0.0, 1.0, 0.0
    t1x, t1y, t1z = ny * az - nz * ay, nz * ax - nx * az, nx * ay - ny * ax
    L = math.sqrt(t1x * t1x + t1y * t1y + t1z * t1z)
    t1x, t1y, t1z = t1x / L, t1y / L, t1z / L
    t2x, t2y, t2z = ny * t1z - nz * t1y, nz * t1x - nx * t1z, nx * t1y - ny * t1x
    c, s = st * math.cos(phi), st * math.sin(phi)
    return state, c * t1x + s * t2x + ct * nx, c * t1y + s * t2y + ct * ny, c * t1z + s * t2z + ct * nz


@njit(cache=True, error_model="numpy")
def trace_rays(start, side, T, Rw, s, use_lobe, lk, lC, lfrac, omega, R, H, RB, m_led, use_bat, bat_lo, bat_hi,
               R_bat, caps_opaque, yb, half_w, half_l, seed, wmin, max_bounce, window, fins, use_vis, cap_on, cap_z):
    """start: (n, 3) ray origins. lfrac: the lobe's hemisphere fraction at mu = 0, 0.01, ... 1.
    window: (lo, hi) degrees left clear on the side wall; fins: (k, 3) angle on the tube, direction, length.
    cap_on: an opaque black cap absorbs light on the side wall above z = cap_z and on the top end.
    Returns (intensity per unit flux in each omega direction, escaped fraction)."""
    n, m = start.shape[0], omega.shape[0]
    I = np.zeros(m)
    esc = 0.0
    w0 = 1.0 / n
    small = wmin / n
    ok = np.empty(m)
    # per direction: unit vector in the horizontal plane, for the fins
    ux, uy = np.empty(m), np.empty(m)
    for j in range(m):
        L = math.sqrt(omega[j, 0] ** 2 + omega[j, 1] ** 2)
        ux[j], uy[j] = omega[j, 0] / L, omega[j, 1] / L
    nfrac = lfrac.shape[0] - 1
    base = np.uint64(seed) * np.uint64(0x2545F4914F6CDD1D)
    for i in range(n):
        state = base ^ (np.uint64(i) * _GOLDEN)
        state, _ = _next(state)
        px, py, pz = start[i, 0], yb + side * 1e-6, start[i, 2]
        state, dx, dy, dz = _cos_power(state, 0.0, float(side), 0.0, m_led)
        w = w0
        for _b in range(max_bounce):
            # side wall
            a = dx * dx + dy * dy
            if a > 1e-14:
                b = 2.0 * (px * dx + py * dy)
                c = px * px + py * py - R * R
                t_side = (-b + math.sqrt(max(b * b - 4.0 * a * c, 0.0))) / (2.0 * a)
            else:
                t_side = np.inf
            # caps
            if dz > 0:
                t_cap = (H / 2 - pz) / dz
            elif dz < 0:
                t_cap = (-H / 2 - pz) / dz
            else:
                t_cap = np.inf
            # board
            t_brd = np.inf
            if abs(dy) > 1e-14:
                t = (yb - py) / dy
                if t > 1e-7 and abs(px + t * dx) <= half_w and abs(pz + t * dz) <= half_l:
                    t_brd = t
            # battery block (a box on the green face)
            t_bat = np.inf
            bat_ax = 0
            if use_bat:
                tmin, tmax = -np.inf, np.inf
                pp = (px, py, pz)
                dd = (dx, dy, dz)
                for k in range(3):
                    t1 = (bat_lo[k] - pp[k]) / dd[k]
                    t2 = (bat_hi[k] - pp[k]) / dd[k]
                    tn, tf = min(t1, t2), max(t1, t2)
                    if math.isnan(tn):
                        tn = -np.inf
                    if math.isnan(tf):
                        tf = np.inf
                    if tn > tmin:
                        tmin, bat_ax = tn, k
                    tmax = min(tmax, tf)
                if tmax >= tmin and tmin > 1e-7:
                    t_bat = tmin
            t = min(min(t_side, t_cap), min(t_brd, t_bat))
            hx, hy, hz = px + t * dx, py + t * dy, pz + t * dz
            if t == t_bat:
                nb = [0.0, 0.0, 0.0]
                dd = (dx, dy, dz)
                nb[bat_ax] = -1.0 if dd[bat_ax] > 0 else (1.0 if dd[bat_ax] < 0 else 0.0)
                state, dx, dy, dz = _cos_power(state, nb[0], nb[1], nb[2], 1.0)
                px, py, pz = hx + nb[0] * 1e-6, hy + nb[1] * 1e-6, hz + nb[2] * 1e-6
                w *= R_bat
            elif t == t_brd:
                sg = 1.0 if dy < 0 else -1.0
                state, dx, dy, dz = _cos_power(state, 0.0, sg, 0.0, 1.0)
                px, py, pz = hx, yb + sg * 1e-6, hz
                w *= RB
            else:
                on_side = t != t_cap
                if cap_on and ((on_side and hz > cap_z) or (not on_side and hz > 0)):
                    break      # absorbed by the cap
                if on_side:
                    nx, ny, nz = hx / R, hy / R, 0.0
                else:
                    nx, ny, nz = 0.0, 0.0, (1.0 if hz > 0 else (-1.0 if hz < 0 else 0.0))
                Tl = 0.0 if (caps_opaque and not on_side) else T
                wT = w * Tl
                esc += wT
                if wT > 0:
                    if use_vis:
                        clear = 0.0
                        if on_side:
                            ph = math.degrees(math.atan2(hy, -hx))
                            if ph >= window[0] and ph <= window[1]:
                                clear = 1.0
                        for j in range(m):
                            ok[j] = clear
                        if clear > 0:
                            for f in range(fins.shape[0]):
                                az, dr, length = math.radians(fins[f, 0]), math.radians(fins[f, 1]), fins[f, 2]
                                fx, fy = -math.cos(dr), math.sin(dr)
                                qx, qy = -R * math.cos(az) - hx, R * math.sin(az) - hy
                                for j in range(m):
                                    den = ux[j] * fy - uy[j] * fx
                                    tt = (qx * fy - qy * fx) / den
                                    ss = (qx * uy[j] - qy * ux[j]) / den
                                    if tt > 1e-6 and ss >= -0.02 and ss <= length:
                                        ok[j] = 0.0
                    F = 1.0
                    if use_lobe:
                        mu = min(max(dx * nx + dy * ny + dz * nz, 0.0), 1.0)
                        x = mu * nfrac
                        k0 = min(int(x), nfrac - 1)
                        F = lfrac[k0] + (x - k0) * (lfrac[k0 + 1] - lfrac[k0])
                    for j in range(m):
                        if use_vis and ok[j] == 0.0:
                            continue
                        nw = nx * omega[j, 0] + ny * omega[j, 1] + nz * omega[j, 2]
                        if nw <= 0:
                            continue
                        cj = s * nw / math.pi
                        if use_lobe:
                            dw = dx * omega[j, 0] + dy * omega[j, 1] + dz * omega[j, 2]
                            cj += (1.0 - s) * lC * math.exp(lk * (dw - 1.0)) / F
                        I[j] += wT * cj
                state, dx, dy, dz = _cos_power(state, -nx, -ny, -nz, 1.0)
                px, py, pz = hx - nx * 1e-6, hy - ny * 1e-6, hz - nz * 1e-6
                w *= Rw
            # Russian roulette on small weights
            if w < small:
                state, u = _next(state)
                if u < 0.25:
                    w *= 4.0
                else:
                    break
    return I, esc
