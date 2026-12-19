"""The light inside its white translucent tube: wall illuminance maps and close-up views.

Adapted from the d18650 prototypes of Dec 8, 2026 (tubemaps.py, navrender2.py, sternrender.py).
maps(spec)          illuminance on the inner tube wall for nav mode (red + green) and stern mode
                    (white): direct light from each LED (Lambertian, from its board position, shadowed
                    by the board and battery) plus one inter-reflection off the wall
view(spec, maps, ...)  the tube seen from outside at night, as an image

Units: mm and lm, so the maps are lm/mm2 (x 1e6 for lux). See light.py for the coordinates.
Needs numpy and Pillow; with numba the inter-reflection is compiled (render_kernel.py).
"""
import numpy as np
from PIL import Image, ImageFilter

NT, NZ = 180, 125          # wall grid: around the tube, along it
Y_LUM = np.array([0.2126, 0.7152, 0.0722])   # luminance of a display RGB tint
# Exposure for every close-up view of every design and mode, so they compare directly: outer-wall
# luminance (cd/m2) that maps to 1 - 1/e of full white. Set once on Dec 9, 2026, above the 97th
# percentile of the brightest wall rendered then (d18650 stern mode, about 6100 cd/m2), so that
# the brightest views stay short of saturation.
EXPOSURE_CD_M2 = 10000.0


def geometry(spec):
    R = spec["tube"]["radius"]
    H = spec["tube"]["length"]
    ZB, ZT = -H / 2, H / 2
    th = (np.arange(NT) + 0.5) / NT * 2 * np.pi
    zz = ZB + (np.arange(NZ) + 0.5) / NZ * (ZT - ZB)
    TH, ZZ = np.meshgrid(th, zz, indexing="ij")
    P = np.stack([R * np.cos(TH), R * np.sin(TH), ZZ], -1).reshape(-1, 3)   # theta 0 = forward
    Nin = -np.stack([np.cos(TH), np.sin(TH), 0 * TH], -1).reshape(-1, 3)
    dA = (2 * np.pi * R / NT) * ((ZT - ZB) / NZ)
    return R, ZB, ZT, th, zz, P, Nin, dA


def battery_block(spec, A, B):
    """True where segment A->B passes through the battery (a cylinder along Z, or a box)."""
    b = spec["battery"]
    if b["shape"] == "cylinder":
        c = np.array([b["X"], b["Y"]])
        a = A[..., :2] - c
        d = B[..., :2] - A[..., :2]
        t = np.clip(-(a * d).sum(-1) / np.maximum((d * d).sum(-1), 1e-9), 0, 1)
        q = a + t[..., None] * d
        zq = A[..., 2] + t * (B[..., 2] - A[..., 2])
        return ((q * q).sum(-1) < b["r"] ** 2) & (zq > b["Z"][0]) & (zq < b["Z"][1])
    lo, hi = np.array(b["lo"]), np.array(b["hi"])
    D = B - A
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = (lo - A) / D
        t2 = (hi - A) / D
    tn = np.nan_to_num(np.minimum(t1, t2), nan=-np.inf).max(-1)
    tf = np.nan_to_num(np.maximum(t1, t2), nan=np.inf).min(-1)
    return (tf >= tn) & (tn < 1) & (tf > 0)


def board_block(spec, A, B):
    """Segment crosses the board plane Y = 0 inside the board outline."""
    ya, yb = A[..., 1], B[..., 1]
    cross = (ya * yb) < 0
    t = ya / np.where(cross, ya - yb, 1)
    xq = A[..., 0] + t * (B[..., 0] - A[..., 0])
    zq = A[..., 2] + t * (B[..., 2] - A[..., 2])
    return cross & (np.abs(xq) < spec["half_width"]) & (np.abs(zq) < spec["half_length"])


COLOUR_ORDER = ("red", "green", "white")


def kernel(engine="auto"):
    """The compiled loops (render_kernel.py), or None for the numpy ones: "auto" compiles if numba is there."""
    if engine == "numpy":
        return None
    try:
        import render_kernel
        return render_kernel
    except ImportError:
        if engine == "numba":
            raise
        return None


BOUNCE_STEP = 50           # wall points per block in bounce(); a smaller block takes less memory


def bounce(spec, E1):
    """Light reflected once off the wall, as maps() needs it: the numpy version of render_kernel.bounce()."""
    _, _, _, _, _, P, Nin, dA = geometry(spec)
    E2 = np.zeros_like(E1)
    for i0 in range(0, len(P), BOUNCE_STEP):
        Pi, Ni = P[i0:i0 + BOUNCE_STEP], Nin[i0:i0 + BOUNCE_STEP]
        v = P[None, :, :] - Pi[:, None, :]       # source minus receiver
        d2 = (v * v).sum(-1)
        d2[d2 < 1] = 1e9
        d = np.sqrt(d2)
        cs = -(v * Nin[None]).sum(-1) / d
        cr = (v * Ni[:, None]).sum(-1) / d
        k = np.where((cs > 0) & (cr > 0), cs * cr / (np.pi * d2), 0) * dA
        A = np.broadcast_to(Pi[:, None, :], v.shape)
        B = np.broadcast_to(P[None], v.shape)
        k[board_block(spec, A, B) | battery_block(spec, A, B)] = 0
        E2[i0:i0 + BOUNCE_STEP] = spec["wall"]["reflect"] * k @ E1
    return E2


def bounce_compiled(spec, E1, K):
    """The same with the compiled loop."""
    _, _, _, _, _, P, Nin, dA = geometry(spec)
    b = spec["battery"]
    cyl = b["shape"] == "cylinder"
    x, y, r = (b["X"], b["Y"], b["r"]) if cyl else (0, 0, 0)
    lo, hi = ([0, 0, z] for z in b["Z"]) if cyl else (b["lo"], b["hi"])
    return K.bounce(P, Nin, float(dA), E1, float(spec["wall"]["reflect"]), float(spec["half_width"]),
                    float(spec["half_length"]), cyl, float(x), float(y), float(r),
                    np.array(lo, float), np.array(hi, float))


def maps(spec, engine="auto"):
    """Inner-wall illuminance (lm/mm2) as NT x NZ x 3 display-RGB maps: one per colour, and the
    sums "nav" (red + green) and "stern" (white). Each tint is scaled so its luminance is the flux.
    engine: see kernel()."""
    from light import COLOURS
    R, ZB, ZT, th, zz, P, Nin, dA = geometry(spec)
    E1 = np.zeros((len(P), 9))
    for led in spec["leds"]:
        L = np.array([led["X"], led["side"] * 0.8, led["Z"]])
        v = P - L
        d2 = (v * v).sum(1)
        d = np.sqrt(d2)
        ce = led["side"] * v[:, 1] / d            # emission cosine about the face normal
        ci = (v * (-Nin)).sum(1) / d              # incidence cosine on the wall
        e = np.where((ce > 0) & (ci > 0), led["flux"] / np.pi * ce * ci / d2, 0)
        if led["side"] < 0:                       # the battery is on the starboard (green) face
            e[battery_block(spec, np.broadcast_to(L, P.shape), P)] = 0
        k = 3 * COLOUR_ORDER.index(led["colour"])
        col = np.array(spec.get("colours", COLOURS)[led["colour"]])
        E1[:, k:k + 3] += e[:, None] * col / (col @ Y_LUM)
    # one inter-reflection: the wall reflects diffusely, seen past the board and battery
    K = kernel(engine)
    E2 = bounce_compiled(spec, E1, K) if K else bounce(spec, E1)
    E = (E1 + E2).reshape(NT, NZ, 9)
    out = {c: E[..., 3 * i:3 * i + 3] for i, c in enumerate(COLOUR_ORDER)}
    out.update(nav=out["red"] + out["green"], stern=out["white"], th=th, zz=zz, ZB=ZB, ZT=ZT, R=R,
               direct_to_bounce=float(E1.sum() / max(E2.sum(), 1e-30)))
    return out


def intensity(spec, M, key, azimuth_deg):
    """Horizontal intensity (cd) of the tube toward an azimuth (0 = the board's LED edge, +90 = port),
    from the near wall's luminance only (the far wall seen through it, about 5% more, is left out)."""
    Lw = luminance(M[key], spec) @ Y_LUM                       # NT x NZ, cd/m2
    th = M["th"]
    a = np.radians(azimuth_deg)
    w = np.clip(np.cos(th - a), 0, None)
    Ro = (M["R"] + spec["wall"]["thickness_mm"]) / 1000
    dz = (M["ZT"] - M["ZB"]) / NZ / 1000
    return float((w @ Lw.sum(1)) * Ro * (2 * np.pi / NT) * dz)


def luminance(E, spec):
    """Outer-wall luminance (cd/m2) from inner-wall illuminance (lm/mm2), fully diffusing wall."""
    return spec["wall"]["transmit"] * E * 1e6 / np.pi


def view(spec, M, mode, cam, target, fov, W=900, H=1100):
    """The tube from outside at night: the near wall, a little of the far wall through it, dark end caps."""
    E = luminance(M[mode], spec)
    R, ZB, ZT = M["R"], M["ZB"], M["ZT"]
    Ro = R + spec["wall"]["thickness_mm"]

    def lookup(theta, z):
        i = ((theta % (2 * np.pi)) / (2 * np.pi) * NT).astype(int) % NT
        j = np.clip(((z - ZB) / (ZT - ZB) * NZ).astype(int), 0, NZ - 1)
        return E[i, j]

    cam = np.array(cam, float)
    f = np.array(target, float) - cam
    f /= np.linalg.norm(f)
    up = np.array([0, 0, 1.0])
    r = np.cross(f, up)
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    t = np.tan(np.radians(fov) / 2)
    py, px = np.mgrid[0:H, 0:W]
    sx = (2 * (px + 0.5) / W - 1) * t * W / H
    sy = (1 - 2 * (py + 0.5) / H) * t
    D = f + sx[..., None] * r + sy[..., None] * u
    D /= np.linalg.norm(D, axis=-1, keepdims=True)
    sky = np.array([0.002, 0.0025, 0.004])
    a = D[..., 0] ** 2 + D[..., 1] ** 2
    b = 2 * (cam[0] * D[..., 0] + cam[1] * D[..., 1])
    c = cam[0] ** 2 + cam[1] ** 2 - Ro ** 2
    disc = b * b - 4 * a * c
    ok = disc > 0
    sq = np.sqrt(np.where(ok, disc, 0))
    a2 = np.where(a > 1e-9, 2 * a, 1)
    t0, t1 = (-b - sq) / a2, (-b + sq) / a2
    P0, P1 = cam + t0[..., None] * D, cam + t1[..., None] * D
    hit = ok & (t0 > 0) & (P0[..., 2] > ZB) & (P0[..., 2] < ZT)
    front = lookup(np.arctan2(P0[..., 1], P0[..., 0]), P0[..., 2])
    back = lookup(np.arctan2(P1[..., 1], P1[..., 0]), P1[..., 2]) * 0.12
    back = np.where((board_block(spec, P0, P1) | battery_block(spec, P0, P1))[..., None], 0, back)
    L = np.where(hit[..., None], front + back, 0) / EXPOSURE_CD_M2
    for zc, nz in ((ZT, 1), (ZB, -1)):            # opaque end caps
        tc = (zc - cam[2]) / np.where(np.abs(D[..., 2]) > 1e-9, D[..., 2], 1e-9)
        Pc = cam + tc[..., None] * D
        rc = np.hypot(Pc[..., 0], Pc[..., 1])
        near = (tc > 0) & (rc < Ro) & (nz * (cam[2] - zc) > 0) & (~hit | (tc < t0))
        cap = np.array([0.012, 0.012, 0.014]) + 0.006 * np.clip(1 - rc / Ro, 0, 1)[..., None]
        L = np.where(near[..., None], cap, L)
        hit = hit | near
    out = np.where(hit[..., None], 1 - np.exp(-L), sky)
    im = Image.fromarray((np.clip(out, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8))
    glow = im.filter(ImageFilter.GaussianBlur(18))
    arr = np.clip(np.asarray(im) / 255 + 0.45 * np.asarray(glow) / 255, 0, 1)
    return Image.fromarray((arr * 255).astype(np.uint8))


# camera (mm), target, vertical field (deg), caption
VIEWS = [
    ("ahead", [260, 0, 90], [0, 0, 0], 38, "from ahead, 20° above"),
    ("starboard", [0, -300, 25], [0, 0, 0], 34, "starboard beam"),
    ("port", [0, 300, 25], [0, 0, 0], 34, "port beam"),
    ("astern", [-260, 0, 90], [0, 0, 0], 38, "from astern, 20° above"),
]
