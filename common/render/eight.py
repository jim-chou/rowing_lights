"""Two lights on a stern-coxed racing eight at night, seen from 10, 50 and 100 m.

Adapted from the d18650 prototype of Dec 8, 2026 (eight.py). The hull is a generic eight
proportioned like a Vespoli 8+: 17.4 m long, 0.6 m wide, eight rowers in dark kit with oars
squared, a cox in the stern. One light in nav mode stands on the bow deck 0.4 m from the bow,
LED edge forward; one in stern mode stands 2 m from the stern behind the cox, LED edge aft.
Both are the design's combined board in its tube, with the tube wall's radiance taken from the
wall maps of tube.py. Water reflects 20% (rippled), the sky and water are a dark night.
The eye is 1.5 m above the water. Brightness is luminance after a simple eye blur (1 arcmin plus
glare), log-mapped the same way in every panel and for every design.

World coordinates: metres, x from the stern (0) to the bow (L), y to port, z up from the water.
Needs numpy and Pillow; with numba the search for the box each ray meets is compiled (render_kernel.py).
"""
import math

import numpy as np
from PIL import Image

from tube import NT, NZ, kernel, luminance

L = 17.4                      # hull length, m
EYE_H = 1.5
W, H = 1200, 675
FOV = 100.0                   # same horizontal field at every distance: the boat shrinks with distance
LF, LS = 1e-5, 3e3            # luminance (cd/m2) mapped to black and to full brightness, log scale
DISTANCES = (10, 50, 100)
RAY_BLOCK = 2000              # rays traced at a time; a smaller block takes less memory
SKY0, SKY1 = np.array([0.6, 0.7, 1.0]) * 6e-5, np.array([0.8, 0.85, 1.0]) * 1.6e-4
WATER = np.array([0.5, 0.6, 0.8]) * 2e-5
Y_LUM = np.array([0.2126, 0.7152, 0.0722])


def half_beam(x):
    return 0.30 * np.clip(np.sin(np.pi * np.clip(x, 0, L) / L), 0, 1) ** 0.55


def deck(x):
    return 0.13 + 0.09 * np.clip(np.sin(np.pi * np.clip(x, 0, L) / L), 0, 1) ** 0.5


def boxes():
    B = []

    def box(a, b, rho):
        B.append((np.minimum(a, b), np.maximum(a, b), np.array(rho, float)))
    for k in range(40):                                   # hull, white
        x0, x1 = L * k / 40, L * (k + 1) / 40
        w, h = float(half_beam((x0 + x1) / 2)), float(deck((x0 + x1) / 2))
        if w > 0.02:
            box([x0, -w, 0.0], [x1, w, h], [0.75, 0.75, 0.73])
    for k, xs in enumerate(4.1 + 1.36 * i for i in range(8)):   # stroke seat to bow seat
        s = 1 if k % 2 == 0 else -1
        box([xs - 0.20, -0.21, 0.22], [xs + 0.16, 0.21, 0.95], [0.10, 0.11, 0.16])   # torso
        box([xs - 0.11, -0.10, 0.95], [xs + 0.09, 0.10, 1.20], [0.30, 0.22, 0.18])   # head
        box([xs + 0.25, -0.80, 0.30], [xs + 0.31, 0.80, 0.34], [0.20, 0.20, 0.22])   # rigger
        ya, yb, za, zb = -s * 0.35, s * 3.05, 0.62, 0.05                            # oar, squared
        for i in range(10):
            f0, f1 = i / 10, (i + 1) / 10
            y0, y1 = ya + (yb - ya) * f0, ya + (yb - ya) * f1
            z0, z1 = za + (zb - za) * f0, za + (zb - za) * f1
            box([xs + 0.26, y0, min(z0, z1) - 0.015], [xs + 0.30, y1, max(z0, z1) + 0.015], [0.80, 0.80, 0.80])
        box([xs + 0.16, s * 2.55, 0.0], [xs + 0.40, yb, 0.12], [0.75, 0.70, 0.20])  # blade
    box([2.35, -0.22, 0.15], [2.85, 0.22, 0.80], [0.12, 0.13, 0.18])                # cox
    box([2.40, -0.10, 0.80], [2.60, 0.10, 1.03], [0.30, 0.22, 0.18])
    return (np.array([b[0] for b in B], np.float32), np.array([b[1] for b in B], np.float32),
            np.array([b[2] for b in B], np.float32))


BMIN, BMAX, BRHO = boxes()


def nearest_box(O, D):
    """The numpy version of render_kernel.nearest_box(): distance, box number and face normal for each ray."""
    n = len(O)
    tb, ib, nb = np.full(n, np.inf), np.zeros(n, int), np.zeros((n, 3))
    inv = 1.0 / np.where(np.abs(D) < 1e-9, 1e-9, D)
    t1, t2 = (BMIN.min(0) - O) * inv, (BMAX.max(0) - O) * inv     # only rays that meet the whole boat's box
    r = np.flatnonzero(np.maximum(t1, t2).min(-1) >= np.maximum(np.minimum(t1, t2).max(-1), 1e-4))
    if len(r):
        t1 = (BMIN[None] - O[r, None]) * inv[r, None]
        t2 = (BMAX[None] - O[r, None]) * inv[r, None]
        lo, hi = np.minimum(t1, t2), np.maximum(t1, t2)
        tn, tf = lo.max(-1), hi.min(-1)
        tn = np.where(tf >= np.maximum(tn, 1e-4), tn, np.inf)
        k = np.arange(len(r))
        ib[r] = tn.argmin(1)
        tb[r] = tn[k, ib[r]]
        ax = lo[k, ib[r]].argmax(-1)
        nb[r, ax] = -np.sign(D[r, ax])
    return tb, ib, nb


class Scene:
    def __init__(self, spec, M, engine="auto"):
        self.kernel = kernel(engine)
        self.R = (M["R"] + spec["wall"]["thickness_mm"]) / 1000
        self.ZB, self.ZT = M["ZB"] / 1000, M["ZT"] / 1000
        self.lmap = {m: luminance(M[m], spec) for m in ("nav", "stern")}
        # (mode, board centre, rotation: 0 = LED edge forward, pi = LED edge aft)
        self.lights = [("nav", np.array([17.0, 0.0, float(deck(17.0)) - self.ZB]), 0.0),
                       ("stern", np.array([2.0, 0.0, float(deck(2.0)) - self.ZB]), math.pi)]
        # horizontal intensity (cd) of each tube toward each azimuth: visible wall radiance x projected area
        th = (np.arange(NT) + 0.5) / NT * 2 * np.pi
        dz = (self.ZT - self.ZB) / NZ
        cosm = np.clip(np.cos(th[None, :] - th[:, None]), 0, None)
        self.itab = {m: (cosm @ self.lmap[m].sum(1)) * self.R * (2 * np.pi / NT) * dz for m in self.lmap}

    def local(self, P, C, rot):
        d = (P - C) * 1000
        c, s = math.cos(rot), math.sin(rot)
        return c * d[..., 0] + s * d[..., 1], -s * d[..., 0] + c * d[..., 1], d[..., 2]

    def intensity(self, mode, C, rot, P):
        X, Y, Z = self.local(P, C, rot)
        i = ((np.arctan2(Y, X) % (2 * np.pi)) / (2 * np.pi) * NT).astype(int) % NT
        cel = np.hypot(X, Y) / np.maximum(np.sqrt(X * X + Y * Y + Z * Z), 1e-9)
        return self.itab[mode][i] * cel[..., None]

    def tube_hit(self, O, D, C):
        ox, oy = O[:, 0] - C[0], O[:, 1] - C[1]
        a = D[:, 0] ** 2 + D[:, 1] ** 2
        b = 2 * (ox * D[:, 0] + oy * D[:, 1])
        c = ox * ox + oy * oy - self.R ** 2
        disc = b * b - 4 * a * c
        ok = disc > 0
        t = (-b - np.sqrt(np.where(ok, disc, 0))) / np.where(a > 1e-12, 2 * a, 1)
        z = O[:, 2] + t * D[:, 2] - C[2]
        side = ok & (t > 0) & (z > self.ZB) & (z < self.ZT)
        caps = []
        for zc in (self.ZB, self.ZT):
            tc = (C[2] + zc - O[:, 2]) / np.where(np.abs(D[:, 2]) > 1e-12, D[:, 2], 1e-12)
            px, py = ox + tc * D[:, 0], oy + tc * D[:, 1]
            caps.append(np.where((tc > 0) & (px * px + py * py < self.R ** 2), tc, np.inf))
        tcap = np.minimum(*caps)
        tside = np.where(side, t, np.inf)
        return np.minimum(tside, tcap), tside <= tcap

    def radiance(self, P, mode, C, rot):
        X, Y, Z = self.local(P, C, rot)
        i = ((np.arctan2(Y, X) % (2 * np.pi)) / (2 * np.pi) * NT).astype(int) % NT
        j = np.clip(((Z / 1000 - self.ZB) / (self.ZT - self.ZB) * NZ).astype(int), 0, NZ - 1)
        return self.lmap[mode][i, j]

    def trace(self, O, D, reflect=True):
        n = len(O)
        out, refl = np.zeros((n, 3)), np.zeros((n, 3))
        tb, ib, nb = self.kernel.nearest_box(O, D, BMIN, BMAX) if self.kernel else nearest_box(O, D)
        tw = np.where(D[:, 2] < -1e-9, -O[:, 2] / np.where(D[:, 2] < -1e-9, D[:, 2], -1), np.inf)
        tt, tl = np.full(n, np.inf), np.zeros((n, 3))
        for mode, C, rot in self.lights:
            t, side = self.tube_hit(O, D, C)
            closer = t < tt
            P = O + np.where(np.isfinite(t), t, 0)[:, None] * D
            rad = np.where(side[:, None], self.radiance(P, mode, C, rot), 1e-4)
            tl = np.where(closer[:, None], rad, tl)
            tt = np.where(closer, t, tt)
        tmin = np.minimum(np.minimum(tb, tw), tt)
        out[:] = SKY0 + (SKY1 - SKY0) * np.exp(-np.clip(D[:, 2], 0, None) / 0.08)[:, None]
        on_tube = np.isfinite(tt) & (tt <= tmin)
        out[on_tube] = tl[on_tube]
        m = np.isfinite(tb) & (tb <= tmin) & ~on_tube
        if m.any():
            P, N, rho = O[m] + tb[m, None] * D[m], nb[m], BRHO[ib[m]]
            E = np.full((m.sum(), 3), 3e-4)               # night ambient, lx
            for mode, C, rot in self.lights:
                v = P - C
                d2 = (v * v).sum(1)
                cosi = np.clip(-(N * v).sum(1) / np.sqrt(d2), 0, None)
                E += self.intensity(mode, C, rot, P) * (cosi / np.maximum(d2, 0.01))[:, None]
            out[m] = rho * E / np.pi
        m = np.isfinite(tw) & (tw <= tmin)
        out[m] = WATER
        if reflect and m.any():
            P = O[m] + tw[m, None] * D[m]
            Dr = D[m] * np.array([1, 1, -1])
            refl[m] = 0.20 * self.trace(P + Dr * 1e-3, Dr, False)[0]   # water reflectance 20%
        return out, refl


def camera(eye, target):
    f = target - eye
    f /= np.linalg.norm(f)
    r = np.cross(f, [0, 0, 1.0])
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    tx = math.tan(math.radians(FOV) / 2)
    return f, r, u, tx, tx * H / W


def rays(cam, px, py):
    f, r, u, tx, ty = cam
    D = f + ((2 * px / W - 1) * tx)[..., None] * r + ((1 - 2 * py / H) * ty)[..., None] * u
    return D / np.linalg.norm(D, axis=-1, keepdims=True)


def project(cam, eye, P):
    f, r, u, tx, ty = cam
    v = P - eye
    z = v @ f
    return ((v @ r) / z / tx + 1) * W / 2, (1 - (v @ u) / z / ty) * H / 2


def gblur(img, sx, sy):
    """Gaussian blur by circular convolution (padded), no ringing for small sigma."""
    h, w = img.shape[:2]
    Ph, Pw = 2 * h, 2 * w
    Pd = np.zeros((Ph, Pw, img.shape[2]))
    Pd[:h, :w] = img
    y = np.minimum(np.arange(Ph), Ph - np.arange(Ph))[:, None].astype(float)
    x = np.minimum(np.arange(Pw), Pw - np.arange(Pw))[None, :].astype(float)
    k = np.exp(-0.5 * ((x / max(sx, 1e-3)) ** 2 + (y / max(sy, 1e-3)) ** 2))
    K = np.fft.rfft2(k / k.sum())
    o = np.stack([np.fft.irfft2(np.fft.rfft2(Pd[..., c]) * K, s=(Ph, Pw)) for c in range(Pd.shape[2])], -1)
    return np.clip(o[:h, :w], 0, None)


VIEWS = [  # key, caption, eye position as a function of distance, where the distance is measured from
    ("ahead", "Dead ahead", lambda d: np.array([L + d, 0, EYE_H]), "the bow"),
    ("starboard", "Starboard beam", lambda d: np.array([L / 2, -d, EYE_H]), "amidships"),
    ("port_bow", "45° off the port bow", lambda d: np.array([L / 2 + d * 0.7071, d * 0.7071, EYE_H]), "amidships"),
    ("astern", "Dead astern", lambda d: np.array([-d, 0, EYE_H]), "the stern"),
]


def panel(scene, eyef, dist):
    """One view at one distance. Returns the image and each light's intensity toward the eye (cd)."""
    eye = eyef(dist)
    cam = camera(eye, np.array([L / 2, 0, 0.45]))
    py, px = np.mgrid[0:H, 0:W].astype(float)
    D = rays(cam, px + 0.5, py + 0.5).reshape(-1, 3)
    O = np.broadcast_to(eye, D.shape).copy()
    img, rf = np.zeros((W * H, 3)), np.zeros((W * H, 3))
    for a in range(0, len(D), RAY_BLOCK):
        b = a + RAY_BLOCK
        img[a:b], rf[a:b] = scene.trace(O[a:b], D[a:b])
    img, rf = img.reshape(H, W, 3), rf.reshape(H, W, 3)
    for mode, C, rot in scene.lights:                     # supersample the tubes and their reflections 8 x 8
        for Cc in (C, C * np.array([1, 1, -1])):
            pts = np.array([Cc + np.array([dx, dy, dz]) for dx in (-.04, .04) for dy in (-.04, .04) for dz in (-.07, .07)])
            if ((pts - eye) @ cam[0] <= 0).any():
                continue
            xs, ys = project(cam, eye, pts)
            x0, x1 = int(max(0, xs.min() - 2)), int(min(W, xs.max() + 3))
            y0, y1 = int(max(0, ys.min() - 2)), int(min(H, ys.max() + 3))
            if x1 <= x0 or y1 <= y0:
                continue
            SS = 8
            gy, gx = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(float)
            Dd = rays(cam, (gx + 0.5) / SS, (gy + 0.5) / SS).reshape(-1, 3)
            o, r = scene.trace(np.broadcast_to(eye, Dd.shape).copy(), Dd)
            hh, ww = y1 - y0, x1 - x0
            img[y0:y1, x0:x1] = o.reshape(hh, SS, ww, SS, 3).mean((1, 3))
            rf[y0:y1, x0:x1] = r.reshape(hh, SS, ww, SS, 3).mean((1, 3))
    sig = max(W / FOV / 60, 0.35)                         # 1 arcmin
    rf = gblur(rf, sig * 1.5, sig * 14)                   # ripples stretch the reflection vertically
    Lm = img + rf
    Lm = gblur(Lm, sig, sig) + 0.025 * gblur(Lm, 5 * sig, 5 * sig) + 0.0015 * gblur(Lm, 25 * sig, 25 * sig)
    lum = Lm @ Y_LUM
    v = np.clip(np.log10(np.maximum(lum, 1e-12) / LF) / np.log10(LS / LF), 0, 1)
    rgb = (Lm / np.maximum(Lm.max(-1, keepdims=True), 1e-30) * v[..., None]) ** 1.1
    cd = {mode: float(scene.intensity(mode, C, rot, eye[None])[0] @ Y_LUM) for mode, C, rot in scene.lights}
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)), cd


def panel_job(job):
    """panel() for a worker process: (light, wall maps, index in VIEWS, distance, engine)."""
    spec, M, i, dist, engine = job
    return panel(Scene(spec, M, engine), VIEWS[i][2], dist)


def start_worker(engine, threads):
    """Set up a worker process: the compiled loops use this many threads in it."""
    K = kernel(engine)
    if K:
        K.set_threads(threads)
