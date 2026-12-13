"""Independent Monte Carlo of the nav board inside a white translucent cylinder.

Differences from the first model (cyl.py):
  * weighted rays and next-event estimation: every wall hit adds its exact contribution
    to the intensity in each viewing direction, so results are for a point direction
    (elevation 0 or +-5 deg), not an average over a +-10 deg band, and noise is low
  * partial diffusion is a forward-scatter lobe (von Mises-Fisher, width sigma) about the
    incident ray, not an unscattered straight-through ray
  * LED X positions use the real board centre (outline 0.8..55.8 mm, centre 28.3)
  * optional battery block on the green face, optional opaque caps, variable wall gap

Coordinates (mm): X aft along the board width (dead ahead is -X), Y to starboard, Z up the cylinder axis.
The optics block's "bow_edge" says which long edge faces the bow: "x_max" or "x_min" (the default).
With the USB-C end up and the green face (F.Cu) to starboard it is x_max. The preliminary board has its
LEDs at x_min with green on F.Cu, so as built it is the mirror image of what this model computes (DA-27).
Board = plane Y=0, |X|<=27.5, |Z|<=54.5. Red on the -Y face (port), green on +Y (starboard).

The board's size, LED positions and fluxes come from designs/<alternative>/<board>/board.json
("optics" block), so the same model serves every design. The cylinder (R, H) is set in trace(): R 28.15 mm, the measured 56.3 mm inside diameter
(common/enclosure/tube_measurements_2026-12-12.md; 28.5 before 2026-12-12), H 115 mm (an estimate).

Usage:  python common/optics/sidelight_cylinder_model.py [MODE] [DESIGN/BOARD]
  MODE          grid (default; wall materials and scattering), sens (sensitivity), or, for a board
                with earlier LED layouts in board.json, validate, place or compare
  DESIGN/BOARD  the board, for example d18650/combined (default preliminary/combined)
The tube's opaque screw cap (top 15.9 mm, CAP_Y) is part of every trace unless cap_y=None is passed.
Prints the tables; writes nothing. Needs numpy, and numba for the compiled ray loop (sidelight_kernel.py,
the default since 2026-12-13; set ENGINE = "numpy" for the older loop, which needs numpy only).
"""
import argparse
import os
import sys

VERSION = "0.1.1"
DEFAULT_BOARD = "preliminary/combined"   # designs/<alternative>/<board>/board.json


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            "Examples:\n"
            "  python common/optics/sidelight_cylinder_model.py grid d18650/combined\n"
            "  python common/optics/sidelight_cylinder_model.py sens preliminary/combined\n\n"
            f"Version: {VERSION}"
        ),
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("mode", metavar="MODE", nargs="?", default="grid",
                    choices=("grid", "sens", "validate", "place", "compare"),
                    help="case set to run")
    ap.add_argument("board", metavar="DESIGN/BOARD", nargs="?", default=DEFAULT_BOARD,
                    help="board folder under designs/")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
from pathlib import Path

import numpy as np

DESIGNS = Path(__file__).resolve().parents[2] / "designs"


def load(board=DEFAULT_BOARD):
    """Read the board's geometry, LED positions (board x, board y) and fluxes from its board.json "optics" block."""
    global HALF_W, HALF_L, XC, SX, RED, GREEN, WHITE, RED_V1, GREEN_V1, RED_6, BAT_LO, BAT_HI
    global FLUX_RED_REPORT, FLUX_GREEN_DS, FLUX_GREEN_REPORT, FLUX_WHITE_FACE, FLUX_RED_6
    o = json.loads((DESIGNS / board / "board.json").read_text(encoding="utf-8"))["optics"]
    SX = {"x_min": 1.0, "x_max": -1.0}[o.get("bow_edge", "x_min")]   # board x -> X = SX * (x - XC)
    pairs = lambda rows: [tuple(r) for r in rows]
    HALF_W, HALF_L, XC = o["half_width"], o["half_length"], o["centre_x"]
    RED, GREEN, WHITE = (pairs(o["leds"][k]) for k in ("red", "green", "white"))
    f = o["flux_lm"]
    FLUX_RED_REPORT, FLUX_GREEN_DS, FLUX_WHITE_FACE = f["red"], f["green"], f["white_per_face"]
    FLUX_GREEN_REPORT = f.get("green_report_basis", f["green"])
    # earlier layouts, used only by the validate, place and compare modes
    e = o.get("earlier", {})
    RED_V1, GREEN_V1, RED_6 = (pairs(e[k]) if k in e else None for k in ("red_v1", "green_v1", "red_6"))
    FLUX_RED_6 = e.get("flux_red_6")
    bat = o["battery_block"]   # on the green face
    bx = sorted(SX * (x - XC) for x in bat["x"])
    BAT_LO = np.array([bx[0], 0.0, HALF_L - bat["y"][1]])
    BAT_HI = np.array([bx[1], bat["thickness"], HALF_L - bat["y"][0]])


def basis(normal):
    a = np.where(np.abs(normal[:, 0:1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    t1 = np.cross(normal, a)
    t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
    t2 = np.cross(normal, t1)
    return t1, t2


def cos_power(rng, normal, m=1.0):
    """Directions with intensity ~ cos^m about per-ray normals (m=1 Lambertian)."""
    n = len(normal)
    u1, u2 = rng.random(n), rng.random(n)
    ct = u1 ** (1.0 / (m + 1.0))
    st = np.sqrt(1 - ct * ct)
    phi = 2 * np.pi * u2
    t1, t2 = basis(normal)
    return (st * np.cos(phi))[:, None] * t1 + (st * np.sin(phi))[:, None] * t2 + ct[:, None] * normal


CHUNK = 512   # rays per block at a wall hit (speed only; see trace())


_LOBES = {}


def lobe_for(sigma_deg):
    """The Lobe for this width, built once per process (its table uses a fixed seed)."""
    if sigma_deg not in _LOBES:
        _LOBES[sigma_deg] = Lobe(sigma_deg)
    return _LOBES[sigma_deg]


class Lobe:
    """Forward-scatter lobe: vMF about the incident direction, truncated to the outward hemisphere."""

    def __init__(self, sigma_deg):
        self.k = 1.0 / np.radians(sigma_deg) ** 2
        k = self.k
        self.C = k / (2 * np.pi * (1 - np.exp(-2 * k)))
        # fraction of the lobe in the outward hemisphere as a function of mu = D.n
        rng = np.random.default_rng(7)
        self.mu = np.linspace(0, 1, 101)
        m = 40000
        u = rng.random(m)
        w = 1 + np.log(u + (1 - u) * np.exp(-2 * k)) / k
        phi = 2 * np.pi * rng.random(m)
        sw = np.sqrt(np.clip(1 - w * w, 0, 1))
        frac = []
        for mu in self.mu:
            sm = np.sqrt(1 - mu * mu)
            # D = (sm, 0, mu); tangent basis e1 = (mu, 0, -sm), e2 = (0, 1, 0); z of sample:
            z = sw * np.cos(phi) * (-sm) + w * mu
            frac.append((z > 0).mean())
        self.frac = np.maximum(np.array(frac), 1e-3)

    def pdf(self, D, n, omega, nw=None):
        """Probability per steradian of leaving along omega (k x 3) for each ray: (rays x k).
        nw: n @ omega.T, if the caller has it already."""
        mu = np.clip(np.einsum('ij,ij->i', D, n), 0, 1)
        F = np.interp(mu, self.mu, self.frac)
        if nw is None:
            nw = n @ omega.T
        e = D @ omega.T
        e -= 1
        e *= self.k
        np.exp(e, out=e)
        e *= (self.C / F)[:, None]
        e[nw <= 0] = 0.0
        return e


class Screens:
    """Tape and fins outside the tube, for trace()'s vis. window: (from, to) degrees left clear, measured
    on the tube from the board's LED edge; fins: (angle on the tube, direction it points, length mm), black.
    The ends of the tube count as covered."""

    def __init__(self, window, fins):
        self.window, self.fins = window, fins

    def __call__(self, hit, side, omega, R):
        """0 or 1 per ray and direction (the numpy loop's form)."""
        window = self.window
        ph = np.degrees(np.arctan2(hit[:, 1], -hit[:, 0]))
        v = np.repeat((side & (ph >= window[0]) & (ph <= window[1]))[:, None].astype(float), len(omega), 1)
        u = omega[:, :2] / np.linalg.norm(omega[:, :2], axis=1)[:, None]
        unit = lambda a: np.array([-np.cos(np.radians(a)), np.sin(np.radians(a))])
        for az, direction, length in self.fins:
            f, q = unit(direction), R * unit(az) - hit[:, :2]
            den = u[:, 0] * f[1] - u[:, 1] * f[0]
            with np.errstate(divide="ignore", invalid="ignore"):
                t = (q[:, 0] * f[1] - q[:, 1] * f[0])[:, None] / den
                s = (q[:, 0][:, None] * u[:, 1] - q[:, 1][:, None] * u[:, 0]) / den
            v[(t > 1e-6) & (s >= -.02) & (s <= length)] = 0
        return v


# "numba": the compiled loop in sidelight_kernel.py (default when numba is installed); "numpy": the loop
# below, which gives the figures from before 2026-12-13 digit for digit. Both are the same model; their
# random numbers differ, so their results differ within the Monte Carlo noise.
ENGINE = "numba"

# The RowKraft tube's screw cap is opaque and covers the top 15.9 +- 0.75 mm of the tube
# (common/enclosure/tube_measurements_2026-12-12.md). The cap is on whenever the light is in use, so every
# trace has it unless cap_y=None is passed. 15.9 is the tight case: the board's top edge (y = 0) at the cap end.
CAP_Y = 15.9


def trace(leds, side, T, Rw, s, sigma, omega, R=28.15, H=115.0, RB=0.75, n_per=40000, m_led=1.0,
          battery=False, R_bat=0.3, caps_opaque=False, xshift=0.0, yb=0.0, seed=1, wmin=1e-4, max_bounce=300, vis=None,
          engine=None, cap_y="tube"):
    """Returns (per-unit-flux intensity in each omega direction [1/sr], escaped fraction).
    vis(hit points, on the side wall, omega, R) -> 0..1 per ray and direction: tape or screens outside the tube.
    The numba engine takes vis only as a Screens; any other vis uses the numpy loop.
    cap_y: an opaque black cap over the top of the tube, down to board y = cap_y mm (from the board's top
    edge). Light reaching it is lost: the side wall above that line and the top end. "tube" (the default):
    the RowKraft cap, CAP_Y. None: no cap (results from before 2026-12-13 were without it)."""
    if isinstance(cap_y, str):
        cap_y = CAP_Y
    lobe = lobe_for(sigma) if s < 1 else None
    pts = [np.tile([SX * (bx - XC) + xshift, 0.0, HALF_L - by], (n_per, 1)) for bx, by in leds]
    p = np.vstack(pts)
    p[:, 1] = yb + side * 1e-6   # yb: board plane offset from the cylinder axis (mm, + = starboard)
    n = len(p)
    engine = engine or ENGINE
    if engine == "numba" and (vis is None or isinstance(vis, Screens)):
        try:
            from sidelight_kernel import trace_rays
        except ImportError:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from sidelight_kernel import trace_rays
        use_bat = battery and side > 0
        I, esc = trace_rays(np.ascontiguousarray(p, float), float(side), float(T), float(Rw), float(s),
                            lobe is not None, lobe.k if lobe else 0.0, lobe.C if lobe else 0.0,
                            lobe.frac if lobe else np.ones(101), np.ascontiguousarray(omega, float),
                            float(R), float(H), float(RB), float(m_led), use_bat,
                            BAT_LO.astype(float), BAT_HI.astype(float), float(R_bat), bool(caps_opaque), float(yb),
                            float(HALF_W), float(HALF_L), int(seed), float(wmin), int(max_bounce),
                            np.array(vis.window if vis else (-180.0, 180.0), float),
                            np.array(vis.fins if vis and len(vis.fins) else np.zeros((0, 3)), float).reshape(-1, 3),
                            vis is not None, cap_y is not None, float(HALF_L - (cap_y or 0.0)))
        return I, float(esc)
    rng = np.random.default_rng(seed)
    d = cos_power(rng, np.tile([0, side, 0.0], (n, 1)), m_led)
    w = np.full(n, 1.0 / n)
    I = np.zeros(len(omega))
    esc = 0.0
    use_bat = battery and side > 0
    for _ in range(max_bounce):
        if not len(p):
            break
        a = d[:, 0] ** 2 + d[:, 1] ** 2
        b = 2 * (p[:, 0] * d[:, 0] + p[:, 1] * d[:, 1])
        c = p[:, 0] ** 2 + p[:, 1] ** 2 - R * R
        disc = np.maximum(b * b - 4 * a * c, 0)
        with np.errstate(divide='ignore', invalid='ignore'):
            t_side = np.where(a > 1e-14, (-b + np.sqrt(disc)) / (2 * a), np.inf)
            t_cap = np.where(d[:, 2] > 0, (H / 2 - p[:, 2]) / d[:, 2],
                             np.where(d[:, 2] < 0, (-H / 2 - p[:, 2]) / d[:, 2], np.inf))
            t_brd = np.where(np.abs(d[:, 1]) > 1e-14, (yb - p[:, 1]) / d[:, 1], np.inf)
        t_brd = np.where(t_brd > 1e-7, t_brd, np.inf)
        hb = p + np.where(np.isfinite(t_brd), t_brd, 0)[:, None] * d
        t_brd = np.where((np.abs(hb[:, 0]) <= HALF_W) & (np.abs(hb[:, 2]) <= HALF_L), t_brd, np.inf)
        t_bat = np.full(len(p), np.inf)
        bat_axis = np.zeros(len(p), int)
        if use_bat:
            with np.errstate(divide='ignore', invalid='ignore'):
                t1 = (BAT_LO - p) / d
                t2 = (BAT_HI - p) / d
            tn, tf = np.minimum(t1, t2), np.maximum(t1, t2)
            tn = np.where(np.isnan(tn), -np.inf, tn)
            tf = np.where(np.isnan(tf), np.inf, tf)
            tmin, tmax = tn.max(axis=1), tf.min(axis=1)
            hitb = (tmax >= tmin) & (tmin > 1e-7)
            t_bat = np.where(hitb, tmin, np.inf)
            bat_axis = tn.argmax(axis=1)
        t = np.minimum(np.minimum(t_side, t_cap), np.minimum(t_brd, t_bat))
        hit = p + t[:, None] * d
        kind = np.where(t == t_bat, 3, np.where(t == t_brd, 2, np.where(t == t_cap, 1, 0)))
        newp, newd, neww = hit.copy(), d.copy(), w.copy()
        # ---- board
        m2 = kind == 2
        if m2.any():
            sg = -np.sign(d[m2, 1])
            bn = np.zeros((m2.sum(), 3))
            bn[:, 1] = sg
            newd[m2] = cos_power(rng, bn)
            newp[m2, 1] = yb + sg * 1e-6
            neww[m2] = w[m2] * RB
        # ---- battery
        m3 = kind == 3
        if m3.any():
            ax = bat_axis[m3]
            bn = np.zeros((m3.sum(), 3))
            bn[np.arange(m3.sum()), ax] = -np.sign(d[m3][np.arange(m3.sum()), ax])
            newd[m3] = cos_power(rng, bn)
            newp[m3] = hit[m3] + bn * 1e-6
            neww[m3] = w[m3] * R_bat
        # ---- wall and caps
        mw = kind <= 1
        if mw.any():
            nrm = np.zeros((mw.sum(), 3))
            k0 = kind[mw] == 0
            nrm[k0, 0:2] = hit[mw][k0, 0:2] / R
            nrm[~k0, 2] = np.sign(hit[mw][~k0, 2])
            ww, Dw = w[mw], d[mw]
            Tloc = np.full(mw.sum(), T)
            if caps_opaque:
                Tloc[~k0] = 0.0
            if cap_y is not None:
                lost = np.where(k0, hit[mw][:, 2] > HALF_L - cap_y, hit[mw][:, 2] > 0)
                Tloc[lost] = 0.0
            esc += (ww * Tloc).sum()
            wT, hw = ww * Tloc, hit[mw]
            # in blocks of rays, so that the (rays x directions) arrays stay in the processor's cache:
            # with whole arrays the run was limited by memory speed and gained nothing past 6 processes
            for j in range(0, len(wT), CHUNK):
                b = slice(j, j + CHUNK)
                nw = nrm[b] @ omega.T
                if lobe is None:
                    contrib = np.maximum(nw, 0)
                    contrib *= s
                    contrib /= np.pi
                else:
                    contrib = lobe.pdf(Dw[b], nrm[b], omega, nw)
                    if s != 0:
                        contrib *= 1 - s
                        contrib += s * np.maximum(nw, 0) / np.pi
                if vis is not None:
                    contrib *= vis(hw[b], k0[b], omega, R)
                I += wT[b] @ contrib
            newd[mw] = cos_power(rng, -nrm)
            newp[mw] = hit[mw] - nrm * 1e-6
            neww[mw] = ww * Rw
            if cap_y is not None:
                neww[np.nonzero(mw)[0][lost]] = 0.0
        # Russian roulette on small weights
        small = neww < wmin / n
        if small.any():
            surv = rng.random(small.sum()) < 0.25
            idx = np.nonzero(small)[0]
            neww[idx[surv]] *= 4
            keep = np.ones(len(neww), bool)
            keep[idx[~surv]] = False
            newp, newd, neww = newp[keep], newd[keep], neww[keep]
        if cap_y is not None:
            keep = neww > 0
            newp, newd, neww = newp[keep], newd[keep], neww[keep]
        p, d, w = newp, newd, neww
    return I, esc


def view_dirs(side, bow, angles, elev=0.0):
    """Unit vectors at bow-relative azimuths, positive toward the light's own side.
    bow = -1: the LED end of the board (board x = 0 edge) faces forward; +1: it faces aft."""
    a = np.radians(np.asarray(angles, float))
    e = np.radians(elev)
    return np.stack([bow * np.cos(a) * np.cos(e), side * np.sin(a) * np.cos(e), np.full(len(a), np.sin(e))], axis=1)


ANG = [0, 5, 10, 30, 90, -5, -10]


def run(col, T, Rw, s, sigma, v1=False, **kw):
    """v1=True uses the LED positions from before the move."""
    leds, side = ((RED_V1 if v1 else RED), -1) if col == 'red' else ((GREEN_V1 if v1 else GREEN), 1)
    om = np.vstack([view_dirs(side, -1, ANG), view_dirs(side, +1, ANG)])
    I, esc = trace(leds, side, T, Rw, s, sigma, om, **kw)
    return I[:len(ANG)], I[len(ANG):], esc


# Usage: python common/optics/sidelight_cylinder_model.py [validate|grid|sens|place|compare] [alternative/board]
# The board defaults to preliminary/combined. Needs numpy only.
if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        mode = _ARGS.mode
        board = _ARGS.board
        rec.work["mode"] = mode
        rec.work["board"] = board
        rec.work["engine"] = ENGINE
        rec.phase("load")
        load(board)
        if mode in ('validate', 'place', 'compare') and RED_V1 is None:
            sys.exit(f"{mode} compares earlier LED layouts; this board's board.json has no \"earlier\" block")
        rec.phase("trace")
        fl = {'red': FLUX_RED_REPORT, 'green': FLUX_GREEN_DS}
        print(f"flux: red {FLUX_RED_REPORT:.1f} lm (report basis), green {FLUX_GREEN_DS:.1f} lm (datasheet curve; report basis {FLUX_GREEN_REPORT:.1f} lm)")
        if mode == 'validate':
            # same cases as cyl.py at 100% diffusion, report flux for both colours
            for name, T, Rw in (('T75 R20', .75, .20), ('T55 R40', .55, .40), ('T35 R55', .35, .55)):
                for col, F in (('red', FLUX_RED_6), ('green', FLUX_GREEN_REPORT)):
                    near, far, esc = run(col, T, Rw, 1.0, 0, n_per=60000, v1=True)
                    print(f"{name} {col:5s} loss {1-esc:4.0%} near " + ' '.join(f"{v*F:5.2f}" for v in near)
                          + "   far " + ' '.join(f"{v*F:5.2f}" for v in far))
        elif mode == 'grid':
            mats = [('T85 R12 A3', .85, .12), ('T75 R21 A4', .75, .21), ('T65 R31 A4', .65, .31),
                    ('T50 R45 A5', .50, .45), ('T35 R57 A8', .35, .57), ('T20 R70 A10', .20, .70)]
            diffs = [('Lambertian', 1.0, 0), ('lobe 42deg', 0.0, 42), ('lobe 30deg', 0.0, 30), ('lobe 18deg', 0.0, 18)]
            print('angles (deg from bow, own side +):', ANG)
            for name, T, Rw in mats:
                for dn, s, sg in diffs:
                    for col in ('red', 'green'):
                        near, far, esc = run(col, T, Rw, s, sg, battery=(col == 'green'))
                        F = fl[col]
                        print(f"{name:12s} {dn:11s} {col:5s} loss {1-esc:4.0%} | near " + ' '.join(f"{v*F:5.2f}" for v in near)
                              + " | far " + ' '.join(f"{v*F:5.2f}" for v in far), flush=True)
        elif mode == 'sens':
            base = dict(T=.65, Rw=.31, s=1.0, sigma=0)
            cases = [('base R28.15 RB.75', {}), ('gap 0.5 (R28.0)', dict(R=28.0)), ('gap 2 (R29.5)', dict(R=29.5)),
                     ('gap 5 (R32.5)', dict(R=32.5)), ('RB 0.60', dict(RB=.60)), ('RB 0.85', dict(RB=.85)),
                     ('caps opaque', dict(caps_opaque=True)), ('H 130', dict(H=130.0)),
                     ('LED cos^1.3', dict(m_led=1.3)), ('elev +5', None), ('LEDs 8 mm fwd', dict(xshift=-8.0))]
            for cn, kw in cases:
                for col in ('red', 'green'):
                    if kw is None:
                        leds, side = (RED, -1) if col == 'red' else (GREEN, 1)
                        for el in (5.0, -5.0):
                            om = np.vstack([view_dirs(side, -1, ANG, el), view_dirs(side, +1, ANG, el)])
                            I, esc = trace(leds, side, omega=om, **base)
                            print(f"elev {el:+.0f} {col:5s} loss {1-esc:4.0%} | near " + ' '.join(f"{v*fl[col]:5.2f}" for v in I[:7])
                                  + " | far " + ' '.join(f"{v*fl[col]:5.2f}" for v in I[7:]), flush=True)
                        continue
                    near, far, esc = run(col, **base, **kw)
                    print(f"{cn:18s} {col:5s} loss {1-esc:4.0%} | near " + ' '.join(f"{v*fl[col]:5.2f}" for v in near)
                          + " | far " + ' '.join(f"{v*fl[col]:5.2f}" for v in far), flush=True)
            near, far, esc = run('green', **base, battery=True)
            print(f"{'battery block':18s} green loss {1-esc:4.0%} | near " + ' '.join(f"{v*fl['green']:5.2f}" for v in near)
                  + " | far " + ' '.join(f"{v*fl['green']:5.2f}" for v in far))
        elif mode == 'place':
            # effect of moving the sidelight LEDs toward the forward edge (LED end forward)
            ang2 = [0, 5, 10, 30, 90, 112.5]
            walls = (('T65 Lambertian', .65, .31, 1, 0), ('T50 Lambertian', .50, .45, 1, 0),
                     ('T75 lobe 42', .75, .21, 0, 42), ('T75 lobe 18', .75, .21, 0, 18))

            def go(name, leds, side, F, **kw):
                om = view_dirs(side, -1, ang2)
                for mat, T, Rw, s, sg in walls:
                    I, esc = trace(leds, side, T, Rw, s, sg, om, **kw)
                    print(f"{name:24s} {mat:16s} " + ' '.join(f"{v*F:5.2f}" for v in I), flush=True)
            print('angles', ang2)
            go('red before move', RED_V1, -1, FLUX_RED_6)
            for sh in (-4, -8, -12):
                go(f'red before, {-sh} mm fwd', RED_V1, -1, FLUX_RED_6, xshift=sh)
            go('red one column x=5', [(5.0, y) for _, y in RED_6], -1, FLUX_RED_6)
            go('red after move (x=8)', RED_6, -1, FLUX_RED_6)
            go('red, 8 LEDs at 40 mA', RED, -1, FLUX_RED_REPORT)
            go('green before move', GREEN_V1, 1, FLUX_GREEN_DS, battery=True)
            go('green after move (x=12.5)', GREEN, 1, FLUX_GREEN_DS, battery=True)
        elif mode == 'compare':
            # before and after the LED move, and the sternlight, at 0/10/30/90 (67.5 for white)
            walls = (('T65 fully diffusing', .65, .31, 1, 0), ('T50 fully diffusing', .50, .45, 1, 0), ('T35 fully diffusing', .35, .57, 1, 0),
                     ('T75 lobe 42', .75, .21, 0, 42), ('T85 lobe 18', .85, .12, 0, 18))
            for mat, T, Rw, s, sg in walls:
                print(mat)
                for name, leds, side, F, kw in (('red before', RED_V1, -1, FLUX_RED_6, {}), ('red after', RED_6, -1, FLUX_RED_6, {}),
                                                ('red 8 LEDs', RED, -1, FLUX_RED_REPORT, {}),
                                                ('green before', GREEN_V1, 1, FLUX_GREEN_DS, dict(battery=True)), ('green after', GREEN, 1, FLUX_GREEN_DS, dict(battery=True))):
                    I, esc = trace(leds, side, T, Rw, s, sg, view_dirs(side, -1, [0, 10, 30, 90, 112.5]), n_per=80000, **kw)
                    print(f"  {name:13s} 0/10/30/90/112.5: " + ' '.join(f"{v*F:5.2f}" for v in I), flush=True)
                # sternlight: both faces lit, viewed from astern (+X end), own side plus the other face's spill
                ang = [0, 10, 30, 67.5, 90]
                for name, leds in (('white as built', WHITE), ('white x=46', [(46.0, y) for _, y in WHITE])):
                    I, esc = trace(leds, -1, T, Rw, s, sg, np.vstack([view_dirs(-1, +1, ang), view_dirs(-1, +1, [-a for a in ang])]), n_per=80000)
                    tot = (I[:5] + I[5:]) * FLUX_WHITE_FACE
                    print(f"  {name:13s} 0/10/30/67.5/90 from astern: " + ' '.join(f"{v:5.2f}" for v in tot), flush=True)
