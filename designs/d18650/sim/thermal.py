"""Steady-state heat model of the d18650 board in its closed tube: nav, stern and charging.

The board is a 0.25 mm grid on both layers (real copper from thermal_board.npz, FR-4, vias).
Each face loses heat by natural convection to the air in its half of the tube and by radiation
to its half of the wall; the cell in its holder covers part of the green face. The wall loses
heat outside by convection (still air or wind) and radiation. Every heat source sits on the
pads of its own part.

The USB-C sockets are inside the tube, so the light is charged with the enclosure open. The charging
cases therefore have the board in open air ("open"); the closed-tube charging cases are kept to
show the worst case, for example a board charged while still inside the open tube.

Run: ../../../.venv/Scripts/python.exe -I thermal.py            (prints; writes results_thermal.json)
     ... thermal.py --map out.png                               (also draws the temperature maps)
     ... thermal.py --check [fine.npz]                          (energy balance, grid size)
Refresh the copper after a layout change with thermal_dump.py.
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
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--map", default=None, metavar="PNG", help="also draw temperature maps to PNG")
    ap.add_argument("--check", action="store_true", help="check energy balance and grid size")
    ap.add_argument("fine", metavar="FINE_NPZ", nargs="*",
                    help="optional finer .npz raster(s) to compare under --check")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    a = ap.parse_args(argv)
    if a.fine and not a.check:
        ap.error("extra files are only used with --check")
    if any(not f.endswith(".npz") for f in a.fine):
        ap.error("expected .npz file(s)")
    return a


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")   # the workers run side by side; numpy's own threads would fight them
from concurrent.futures import ProcessPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SB = 5.67e-8
K_FR4 = 0.8          # in-plane, W/mK (0.8 to 0.9 published for FR-4); 0.3 through the board
COARSE = 14          # cells per side of a coarse-grid block in the solver (speed only)
RED = [f"D{i}" for i in (*range(4, 10), *range(12, 18))]
GREEN = ["D1", "D2", "D3"]
WHITE = [f"D{i}" for i in range(20, 28)]

# Junction to solder point, K/W. Green: OSRAM LV CRBP.01 datasheet (7.5 typ, 8.9 max).
# Red: not in the TUOZHAN datasheet; assumed for a 2835 package (20 to 50). White: typical DURIS E 2835.
RTH_JS = dict(red=30.0, green=7.5, white=20.0)

# The cell (NCR18650GA): I2R with about 65 mohm DC (the specification gives under 38 mohm at 1 kHz AC only).
# The hot case adds 0.16 W per amp: Batemo measured a 1.6 C surface rise at C/10 (0.33 A, 25 C air), which takes
# about 0.06 W, more than I2R gives. One temperature for the whole cell is enough: with 0.43 W/mK across the
# winding (Samsung 25R, NASA TFAWS18-IN-08) its own heat makes the core under 1 C warmer than the can.
CELL_A = dict(nav=0.69, stern=0.38, charge=1.49, charge_half=0.75)
CELL_HOT_W_PER_A = 0.16

# Heat left on the board, W per part. Electrical figures from drivers.py (3.7 V cell) with the drivers'
# efficiency taken at 85 % (TI's curves) rather than the model's 90 %. Light leaves the LED as light:
# red 30 %, green 50 %, white 45 % of the electrical power.
# Snubbers R34, R35: C V^2 f with 220 pF and 1.2 MHz at about 13 V (red), 9 V (green) and 12.5 V (white).
# Charging: D31 is lit through R6; D32 with R7 and R36-R38 lights only when the cell is full.
def losses(mode):
    if mode == "nav":
        q = {d: 0.115 * 0.70 for d in RED}
        q |= {d: 0.169 * 0.50 for d in GREEN}        # 66 mA since R17 became 7.5 ohm (2026-12-10); was 78
        q |= dict(U3=0.150, L1=0.030, D34=0.055, R34=0.045, R14=0.008, R15=0.005, R42=0.005, R43=0.004, R12=0.031, R13=0.031)
        q |= dict(U4=0.055, L2=0.010, D35=0.021, R35=0.021, R16=0.008, R17=0.005)
        q |= dict(Q2=0.021, Q6=0.021, U2=0.017)
        light, cell = 12 * 0.115 * 0.30 + 3 * 0.169 * 0.50, 0.032
    elif mode == "stern":
        q = {d: 0.158 * 0.55 for d in WHITE}          # 105 mA; was 117
        q |= dict(U4=0.117, L2=0.027, D35=0.045, R35=0.041, R18=0.028, R19=0.028, R9=0.008, R16=0.008, R17=0.005)
        q |= dict(Q2=0.011, Q6=0.011, U2=0.009)
        light, cell = 8 * 0.158 * 0.45, 0.014
    elif mode == "charge":
        # 1.49 A into a 3.7 V cell from 5 V USB (about 1.34 A)
        q = dict(D28=0.54, U1=0.35, L3=0.03, Q2=0.12, U2=0.10, D31=0.013, R6=0.019)
        light, cell = 0.0, 0.13 + 0.07
    elif mode == "charge_half":
        # the charger's half rate from 45 C at TH1: 0.75 A into the cell, about 0.65 A from USB
        q = dict(D28=0.24, U1=0.16, L3=0.01, Q2=0.03, U2=0.025, D31=0.013, R6=0.019)
        light, cell = 0.0, 0.05
    return q, light, cell


class Board:
    def __init__(self, step_mult=1, path=os.path.join(HERE, "thermal_board.npz")):
        d = np.load(path)
        ny, nx = d["shape"]
        k = step_mult
        self.cu = []
        for s in "FB":
            m = np.unpackbits(d[s], axis=1)[:, :nx].astype(float)
            self.cu.append(m[:ny // k * k, :nx // k * k].reshape(ny // k, k, nx // k, k).mean(axis=(1, 3)))
        self.cu = np.array(self.cu)
        self.h = float(d["step"]) * k
        self.x0 = float(d["x0"])
        self.ny, self.nx = self.cu.shape[1:]
        self.x = self.x0 + (np.arange(self.nx) + 0.5) * self.h
        self.y = (np.arange(self.ny) + 0.5) * self.h
        sheet = 390 * 35e-6 * self.cu + K_FR4 * 0.8e-3      # W/K per square: copper plus half the FR-4
        self.gx = 2 / (1 / sheet[:, :, 1:] + 1 / sheet[:, :, :-1])
        self.gy = 2 / (1 / sheet[:, 1:] + 1 / sheet[:, :-1])
        a = (self.h * 1e-3) ** 2
        self.a = a
        self.gz = np.full((self.ny, self.nx), 0.3 / 1.6e-3 * a)
        for vx, vy, dr in d["vias"]:
            j, i = int(vy / self.h), int((vx - self.x0) / self.h)
            self.gz[min(j, self.ny - 1), min(i, self.nx - 1)] += np.pi * dr * 1e-3 * 20e-6 * 390 / 1.6e-3
        self.pads = {}
        for ref, side, g in zip(d["pad_ref"], d["pad_side"], d["pad_geo"]):
            self.pads.setdefault(str(ref), []).append((0 if side == "F" else 1, *g))
        X, Y = np.meshgrid(self.x, self.y)
        bt = np.array([p[1:3] for p in self.pads["BT1"]])            # the two contacts; the body is centred between them
        cx, cy = (bt.min(0) + bt.max(0)) / 2
        self.holder = (abs(X - cx) < 10.3) & (abs(Y - cy) < 38.5)   # 77 x 20.6 mm body

    def coarse(self, gA, gW, gC, D, k=COARSE):
        """Inverse of the same equations on blocks of k x k cells (each face apart) plus the five small nodes.

        Plain conjugate gradients needs thousands of steps here, because heat crosses the copper far more
        easily than it leaves the board; solving the block averages exactly at every step removes that.
        """
        if not hasattr(self, "agg"):
            J, I = np.arange(self.ny) // k, np.arange(self.nx) // k
            nj, ni = J[-1] + 1, I[-1] + 1
            self.nc = 2 * nj * ni
            a = np.arange(2)[:, None, None] * nj * ni + J[None, :, None] * ni + I[None, None, :]
            self.agg = a.ravel()
            L = np.zeros((self.nc, self.nc))
            for g, u, v in ((self.gx, a[:, :, 1:], a[:, :, :-1]), (self.gy, a[:, 1:], a[:, :-1]), (self.gz, a[0], a[1])):
                u, v, g = u.ravel(), v.ravel(), g.ravel()
                d = u != v
                u, v, g = u[d], v[d], g[d]
                np.add.at(L, (u, u), g); np.add.at(L, (v, v), g)
                np.add.at(L, (u, v), -g); np.add.at(L, (v, u), -g)
            self.lat = L
        nc = self.nc
        A = np.zeros((nc + 5, nc + 5))
        A[:nc, :nc] = self.lat
        A[np.arange(nc), np.arange(nc)] += np.bincount(self.agg, (gA + gW + gC).ravel(), nc)
        z = np.zeros_like(gC[0])
        for k5, g in enumerate(([gA[0], z], [z, gA[1]], [gW[0], z], [z, gW[1]], gC)):
            A[:nc, nc + k5] = A[nc + k5, :nc] = -np.bincount(self.agg, np.asarray(g).ravel(), nc)
        A[nc:, nc:] = D
        return np.linalg.inv(A)

    def mask(self, ref):
        m = np.zeros_like(self.cu, bool)
        for side, x, y, w, h in self.pads[ref]:
            i0, i1 = int((x - w / 2 - self.x0) / self.h), int(np.ceil((x + w / 2 - self.x0) / self.h))
            j0, j1 = int((y - h / 2) / self.h), int(np.ceil((y + h / 2) / self.h))
            m[side, max(j0, 0):max(j1, j0 + 1), max(i0, 0):max(i1, i0 + 1)] = True
        return m

    def solve(self, q, light, qcell, tamb, wind=0.0, hin=1.0, wall_mm=1.5, tol=1e-9, open_air=False):
        """Temperatures of the board and of [air F, air B, wall F, wall B, cell]."""
        Q = np.zeros_like(self.cu)
        for ref, p in q.items():
            m = self.mask(ref)
            Q[m] += p / m.sum()
        # Light that does not get out: 15 % (8 to 20 % in the light model), half absorbed by the board, half by the wall.
        Q += 0.075 * light / Q.size
        s = np.array([0, 0, 0.0375 * light, 0.0375 * light, qcell])
        L, R, H = 0.109, 0.02815, 0.115   # R: measured 56.3 mm inside diameter (2026-12-12)
        Aw = np.pi * R * H + np.pi * R * R          # half the side wall plus half of both ends
        free = np.array([~self.holder, np.ones_like(self.holder)])
        Ab = free.sum(axis=(1, 2)) * self.a
        T = np.full_like(self.cu, tamb + 20.0)
        n = np.full(5, tamb + 15.0)
        nat = lambda dT, l: 1.42 * (max(abs(dT), 0.5) / l) ** 0.25
        rad = lambda a, b: 4 * SB * ((a + b) / 2 + 273.15) ** 3
        if wind:
            re = wind * 0.06 / 1.6e-5
            hwind = 0.193 * re ** 0.618 * 0.71 ** (1 / 3) * 0.026 / 0.06
        for outer in range(40):
            Told, nold = T.copy(), n.copy()
            gA, gW, gC = np.zeros_like(T), np.zeros_like(T), np.zeros_like(T)
            S = np.zeros((5, 5))           # conductances among the small nodes
            G = np.zeros(5)                # to ambient
            for f in (0, 1):
                # local temperature, so hot spots shed more heat per area
                gA[f] = free[f] * hin * 1.42 * (np.maximum(abs(T[f] - n[f]), 0.5) / L) ** 0.25 * self.a
                gW[f] = free[f] * hin * rad(T[f], n[2 + f]) / (1 / 0.9 + Ab[f] / Aw * (1 / 0.9 - 1)) * self.a
                S[f, 2 + f] = hin * nat(n[f] - n[2 + f], H) * Aw
                he = (hwind if wind else nat(n[2 + f] - tamb, H)) + 0.9 * rad(n[2 + f], tamb)
                G[2 + f] = 1 / (1 / he + wall_mm * 1e-3 / 0.2) * Aw * 1.05
            # The cell: 1.5 mm of holder floor and about 3 mm of air under it, the end contacts,
            # the air and wall around it, and a 10 x 65 mm strip 2 mm from the wall.
            gC[0] = self.holder * 12.0 * self.a
            for ref in ("BT1",):
                m = self.mask(ref)
                gC[m] += 0.02 / m.sum()
            S[0, 4] = hin * nat(n[4] - n[0], 0.02) * 0.0035
            S[2, 4] = 6.5e-4 * (0.026 / 0.002 + 6) + 0.0035 * 0.8 * rad(n[4], n[2])
            if open_air:
                # No tube: both faces and the cell lose heat straight to the room. The air and wall
                # nodes are tied to ambient, and the 2 mm gap beside the cell becomes open air.
                S[:4, :4] = 0
                S[0, 4] = hin * nat(n[4] - tamb, 0.02) * (0.0035 + 6.5e-4)
                S[2, 4] = 0.0035 * 0.8 * rad(n[4], tamb)
                G[:] = 0
                G[:4] = 1e3
            S = S + S.T
            D = np.diag(S.sum(1) + G + [gA[0].sum(), gA[1].sum(), gW[0].sum(), gW[1].sum(), gC.sum()]) - S

            def mul(t, m):
                o = (gA + gW + gC) * t
                fx = self.gx * (t[:, :, 1:] - t[:, :, :-1])
                fy = self.gy * (t[:, 1:] - t[:, :-1])
                fz = self.gz * (t[0] - t[1])
                o[:, :, 1:] += fx; o[:, :, :-1] -= fx
                o[:, 1:] += fy; o[:, :-1] -= fy
                o[0] += fz; o[1] -= fz
                for f in (0, 1):
                    o[f] -= gA[f] * m[f] + gW[f] * m[2 + f]
                o -= gC * m[4]
                e = D @ m
                e -= [(gA[0] * t[0]).sum(), (gA[1] * t[1]).sum(), (gW[0] * t[0]).sum(), (gW[1] * t[1]).sum(), (gC * t).sum()]
                return o, e

            P = gA + gW + gC + self.gz
            P[:, :, 1:] += self.gx; P[:, :, :-1] += self.gx
            P[:, 1:] += self.gy; P[:, :-1] += self.gy
            Pm = np.diag(D)
            Ci = self.coarse(gA, gW, gC, D)

            def pre(r, rm):
                """Jacobi plus an exact solve on the coarse grid (blocks of cells and the five small nodes)."""
                c = Ci @ np.concatenate([np.bincount(self.agg, r.ravel(), self.nc), rm])
                return r / P + c[self.agg].reshape(r.shape), rm / Pm + c[self.nc:]

            t, m = T - tamb, n - tamb                  # rises above ambient
            o, e = mul(t, m)
            r, rm = Q - o, s - e
            z, zm = pre(r, rm)
            p, pm = z, zm
            rz = (r * z).sum() + rm @ zm
            # stop on the residual with the diagonal alone, as before the coarse grid was added
            stop = tol * (Q.sum() + s.sum()) ** 2
            for it in range(20000):
                o, e = mul(p, pm)
                al = rz / ((p * o).sum() + pm @ e)
                t = t + al * p; m = m + al * pm
                r = r - al * o; rm = rm - al * e
                if (r * r / P).sum() + rm @ (rm / Pm) < stop:
                    break
                z, zm = pre(r, rm)
                new = (r * z).sum() + rm @ zm
                p, pm = z + new / rz * p, zm + new / rz * pm
                rz = new
            T, n = t + tamb, m + tamb
            if abs(T - Told).max() < 0.02 and abs(n - nold).max() < 0.02:
                break
        self.last = dict(q_in=float(Q.sum() + s.sum()), q_out=float((G * (n - tamb)).sum()), outer=outer + 1, it=it)
        return T, n

    def at(self, T, ref):
        return float(T[self.mask(ref)].mean())


def report(b, mode, tamb, **kw):
    q, light, cell = losses(mode)
    ks = kw.pop("loss", 1.0)
    q = {k: v * ks for k, v in q.items()}
    if ks > 1:
        cell += CELL_HOT_W_PER_A * CELL_A[mode]
    T, n = b.solve(q, light, cell, tamb, **kw)
    r = dict(board_mean=float(T.mean()), air_green_side=n[0], air_red_side=n[1], wall=float(n[2:4].mean()), cell=n[4],
             TH1=b.at(T, "TH1"), heat_W=b.last["q_in"])
    for name, refs in (("red", RED), ("green", GREEN), ("white", WHITE)):
        if refs[0] in q:
            j = [b.at(T, d) + q[d] * RTH_JS[name] for d in refs]
            r[name + "_Tj_mean"], r[name + "_Tj_max"] = float(np.mean(j)), max(j)
    for u, rth in (("U3", 30), ("U4", 30), ("U1", 15), ("D28", 15)):     # case to junction, rough
        if u in q:
            r[u + "_Tj"] = b.at(T, u) + q[u] * rth
    return {k: round(float(v), 1 if k != "heat_W" else 2) for k, v in r.items()}, T


SCEN = {"still air": {}, "3 m/s wind": dict(wind=3.0),
        "still air, hot case": dict(hin=0.8, loss=1.15), "still air, cool case": dict(hin=1.25, loss=0.9)}



OPEN = {"room air": {}, "room air, hot case": dict(hin=0.8, loss=1.15), "room air, cool case": dict(hin=1.25, loss=0.9)}


def job(j):
    mode, sc, ta = j
    if sc in OPEN:
        return report(Board(), mode, float(ta), open_air=True, **OPEN[sc])[0]
    return report(Board(), mode, float(ta), **SCEN[sc])[0]


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(os.path.join(HERE, "thermal_board.npz"))
        rec.work["mode"] = "check" if _ARGS.check else "solve"
        rec.phase("load")
        b = Board()
        out = dict(note="Temperatures in C. hot case: 15 % more heat, 20 % less heat transfer inside the tube, extra heat in the cell; "
                        "cool case: 10 % less heat, 25 % more transfer.", nav={}, stern={}, charge={}, charge_half={})
        if _ARGS.check:
            rec.phase("check")
            fine = _ARGS.fine     # a finer raster from thermal_dump.py
            for f in fine:
                rec.add_file(f)
            for bb in [Board(1), Board(2)] + [Board(1, f) for f in fine]:
                r, _ = report(bb, "nav", 25.0)
                print(f"grid {bb.h} mm:", bb.last, r)
            T, n = b.solve({}, 0, 0, 25.0)
            print("no heat: largest rise", abs(T - 25).max())
            sys.exit()
        jobs = [(mode, sc, ta) for mode, ambs in (("nav", (0, 10, 20, 25, 30, 35, 43)), ("stern", (25, 35, 43)),
                                                  ("charge", (0, 10, 20, 25, 30, 35, 40)), ("charge_half", (25, 40))) for sc in SCEN for ta in ambs]
        jobs += [(mode, sc, ta) for mode in ("charge", "charge_half") for sc in OPEN for ta in (10, 25, 35, 45)]
        workers = min(12, os.cpu_count() or 1)
        rec.work["jobs"] = len(jobs)
        rec.work["workers"] = workers
        rec.phase("solve")
        with ProcessPoolExecutor(workers) as ex:
            for (mode, sc, ta), r in zip(jobs, ex.map(job, jobs)):
                out[mode].setdefault(sc, {})[str(ta)] = r
                if ta == 25:
                    print(mode, "|", sc, "| 25 C:", r, flush=True)
        def ambient_at(mode, sc, t):
            """Outside temperature at which TH1 reaches t (straight line through the cases)."""
            p = sorted((v["TH1"], float(k)) for k, v in out[mode][sc].items())
            g, c = np.polyfit([x[0] for x in p], [x[1] for x in p], 1)
            return float(g * t + c)

        lim = {sc: dict(half_rate_above=round(ambient_at("charge", sc, 45), 1), stops_above=round(ambient_at("charge_half", sc, 48), 1))
               for sc in (*OPEN, *SCEN)}
        for sc, v in lim.items():
            print(f"charging, {sc}: full rate up to {v['half_rate_above']:.0f} C outside, stops above {v['stops_above']:.0f} C")
        out["charge_limits"] = lim

        def cell_at(mode, sc, t):
            p = sorted((v["cell"], float(k)) for k, v in out[mode][sc].items())
            g, c = np.polyfit([x[0] for x in p], [x[1] for x in p], 1)
            return float(g * t + c)

        # The NCR18650GA's own limit: 60 C while discharging (Panasonic specification, 5.12)
        out["outside_at_cell_60C"] = {m: {sc: round(cell_at(m, sc, 60), 1) for sc in SCEN} for m in ("nav", "stern")}
        print("outside temperature that brings the cell to 60 C:", out["outside_at_cell_60C"])
        rec.phase("write")
        json.dump(out, open(os.path.join(HERE, "results_thermal.json"), "w"), indent=1)
        if _ARGS.map:
            rec.phase("map")
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots(1, 3, figsize=(10.5, 6.6), layout="constrained")
            for a, (mode, f, name) in zip(ax, (("nav", 1, "Nav, red face"), ("nav", 0, "Nav, green face"), ("charge", 1, "Charging in open air, port face"))):
                _, T = report(b, mode, 25.0, open_air=mode == "charge")
                im = a.imshow(T[f], extent=(b.x[0], b.x[-1], b.y[-1], b.y[0]), cmap="inferno", vmin=35, vmax=80)
                a.set_title(name, fontsize=10); a.set_xlabel("board x, mm (LED edge on the right)")
            fig.colorbar(im, ax=ax, label="°C (25 °C still air outside)", shrink=0.8)
            fig.savefig(_ARGS.map, dpi=130)
