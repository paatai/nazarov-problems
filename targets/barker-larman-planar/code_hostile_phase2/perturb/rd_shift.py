"""[AUDIT COPY: D(theta) = ell(theta) - ell(theta + pi/2 + ETA), ETA from the environment]
Rigorous epsilon-certificate (ball arithmetic, python-flint arb/acb) for a stored numerical body.

K = {t u(phi): 0 <= t <= rho(phi)},  rho(phi) = sum_k c_{2k} cos(2k phi)   (exact dyadic c's; odd modes set to 0).
Proves, with outward-rounded ball arithmetic:
  (i)   min rho > 1                                  (B in int K)
  (ii)  rho^2 + 2 rho'^2 - rho rho'' > 0              (K strictly convex)
  (iii) rho(0) - rho(pi/2) != 0                       (K != R K, R = rotation by pi/2)
  (iv)  sup_theta |ell_K(theta) - ell_{RK}(theta)| <= eps, where ell_{RK}(theta) = ell_K(theta + pi/2).
Method for (iv): D(theta) = ell(theta) - ell(theta + pi/2) is pi-periodic.
  * D(theta_j), theta_j = pi j / n (n = 2N+1), enclosed by interval Newton for the two boundary points of each chord.
  * |D| <= M on |Im theta| <= s, from a contraction argument for the chord endpoints on a complex strip |Im phi| <= t.
  * sup|D| <= (2 + H_N) max_j |D(theta_j)| + 4 M e^{-2s(N+1)} / (1 - e^{-2s})   (Lebesgue constant + aliasing).
Usage: python rigorous_defect.py coeffs.npy N s t [prec_bits]
       python rigorous_defect.py coeffs.txt N s t [prec_bits]   (lines "k c_k", c_k an exact decimal string)
"""
import sys
import time
import numpy as np
from flint import arb, acb, ctx

ctx.prec = int(sys.argv[5]) if len(sys.argv) > 5 else 128
t0 = time.time()
path = sys.argv[1]
N = int(sys.argv[2])
s_strip = float(sys.argv[3])
t_arg = float(sys.argv[4])
n = 2 * N + 1

if path.endswith(".txt"):
    dec = {}
    for line in open(path):
        if line.strip() and not line.startswith("#"):
            k, v = line.split()
            if int(k) % 2 == 0:
                dec[int(k)] = v
    cf = np.zeros(max(dec) + 1)
    for k, v in dec.items():
        cf[k] = float(v)
    C = [(k, arb(v)) for k, v in sorted(dec.items()) if float(v) != 0.0]
else:
    cf = np.load(path).astype(float)
    cf[1::2] = 0.0
    dec = {k: repr(float(cf[k])) for k in range(0, len(cf), 2)}
    C = [(k, arb(float(cf[k]))) for k in range(0, len(cf), 2) if cf[k] != 0.0]
PI = arb.pi()
HALFPI = PI / 2
import os
SHIFT = HALFPI + arb(os.environ.get('ETA', '0'))
SHIFTF = float(SHIFT.mid())
out = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line, flush=True)
    out.append(line)


say(f"# rigorous_defect.py  file={path}  N={N} (n={n} nodes)  s={s_strip}  t={t_arg}  prec={ctx.prec} bits")
say("# coefficients (exact values: binary64 repr round-trips, or the decimal strings of the input): k c_k")
for k, ck in C:
    say(f"#   {k:3d} {dec[k]}")


def rho3(phi):
    r = 0
    d = 0
    dd = 0
    for k, ck in C:
        sn, cs = (k * phi).sin_cos()
        r += ck * cs
        d -= ck * k * sn
        dd -= ck * (k * k) * cs
    return r, d, dd


def g_and_gp(phi, th):
    r, d, _ = rho3(phi)
    sn, cs = (phi - th).sin_cos()
    return r * cs - 1, d * cs - r * sn


# ---------- (i)-(iii) ----------
nsub = 4000
lo_rho = None
lo_curv = None
for i in range(nsub):
    I = arb((i + 0.5) / nsub) * HALFPI + arb(0, 0.5 / nsub) * HALFPI * arb(1.0000001)
    r, d, dd = rho3(I)
    cv = r * r + 2 * d * d - r * dd
    lr, lc = r.lower(), cv.lower()
    lo_rho = lr if lo_rho is None or lr < lo_rho else lo_rho
    lo_curv = lc if lo_curv is None or lc < lo_curv else lo_curv
say(f"(i)   rigorous lower bound of rho on [0,pi/2] (hence everywhere): {lo_rho.str(10)}  -> min rho > 1: {lo_rho > 1}")
say(f"(ii)  rigorous lower bound of rho^2+2rho'^2-rho rho'': {lo_curv.str(10)}  -> strictly convex: {lo_curv > 0}")
dlt = rho3(arb(0))[0] - rho3(HALFPI)[0]
say(f"(iii) rho(0) - rho(pi/2) = {dlt.str(20)}  (so sup|rho_K - rho_RK| >= this; K != RK: {abs(dlt).lower() > 0})")
assert lo_rho > 1 and lo_curv > 0 and abs(dlt).lower() > 0

# ---------- float roots for starting values ----------
mm = np.arange(len(cf))


def frho(p):
    return np.cos(np.outer(p, mm)) @ cf


def fdrho(p):
    return -(np.sin(np.outer(p, mm)) * mm) @ cf


def froot(th, side):
    p = th + side * np.arccos(1 / cf[0])
    for _ in range(100):
        g = frho(p) * np.cos(p - th) - 1
        gp = fdrho(p) * np.cos(p - th) - frho(p) * np.sin(p - th)
        st = g / gp
        p = p - st
        if np.max(np.abs(st)) < 1e-15:
            break
    return p


# ---------- point enclosures of D(theta_j) ----------
RAD = arb(2) ** -(ctx.prec - 38)


def root_enclosure(th, p0):
    p = arb(float(p0))
    for _ in range(5 if ctx.prec <= 128 else 4 + int(np.ceil(np.log2(ctx.prec / 50)))):
        g, gp = g_and_gp(p, th)
        p = (p - g / gp).mid()
    Phi = p + arb(0, RAD)
    g0, _ = g_and_gp(p, th)
    _, gpI = g_and_gp(Phi, th)
    Nw = p - g0 / gpI
    if not Phi.contains_interior(Nw):
        raise RuntimeError("interval Newton failed")
    return Nw


def ell_enclosure(th, pa, pb):
    A = root_enclosure(th, pa)
    Bq = root_enclosure(th, pb)
    x1, x2 = th - A, Bq - th
    assert x1 > 0 and x1 < HALFPI and x2 > 0 and x2 < HALFPI   # cw / ccw boundary points
    return x1.tan() + x2.tan()


thf = np.pi * np.arange(n) / n
pa1, pb1 = froot(thf, -1), froot(thf, 1)
pa2, pb2 = froot(thf + SHIFTF, -1), froot(thf + SHIFTF, 1)
maxD = arb(0)
Dmid = []
for j in range(n):
    th = PI * j / n
    e1 = ell_enclosure(th, pa1[j], pb1[j])
    e2 = ell_enclosure(th + SHIFT, pa2[j], pb2[j])
    Dj = e1 - e2
    Dmid.append(float(Dj.mid()))
    u = abs(Dj).upper()
    if u > maxD:
        maxD = u
say(f"(iv-a) nodes: max_j |D(theta_j)| <= {maxD.str(6)}   (max of float midpoints {max(abs(x) for x in Dmid):.3e}; time {time.time()-t0:.0f}s)")

# ---------- strip bound: contraction of phi -> theta -/+ alpha(phi) on U = {|Im phi| <= t} ----------
# a(theta) = theta - alpha(a), b(theta) = theta + alpha(b), alpha = arccos(1/rho) (principal branch).
# If on U: |rho| > 1, Re(1 - rho^-2) > 0, lam := sup|alpha'| < 1 and s + sup|Im alpha| <= t, then for every
# |Im theta| <= s both maps send U into U and are lam-contractions; the fixed points are holomorphic in theta,
# real for real theta (hence the geometric roots), and ell = E(a) + E(b) with E = rho*sqrt(1 - rho^-2).
t_strip = t_arg
nbx = 300
nby = int(np.ceil(2 * t_strip / (np.pi / nbx)))
rx = arb(0, float(np.pi / (2 * nbx)) * 1.001)
ry = t_strip / nby * 1.001
lam = arb(0)
im_alpha = arb(0)
supE = arb(0)
min_rho = None
min_re = None
for i in range(nbx):
    X = PI * (2 * i + 1) / (2 * nbx) + rx
    for j in range(nby):
        yc = -t_strip + (j + 0.5) * (2 * t_strip / nby)
        Ph = acb(X, arb(yc, ry))
        r, d, _ = rho3(Ph)
        ar = abs(r).lower()
        min_rho = ar if min_rho is None or ar < min_rho else min_rho
        z = 1 - 1 / (r * r)
        zr = z.real.lower()
        min_re = zr if min_re is None or zr < min_re else min_re
        sq = z.sqrt()
        dal = abs(d / (r * r * sq)).upper()
        al = (1 / r).acos()
        ia = abs(al.imag).upper()
        E = abs(r * sq).upper()
        lam = dal if dal > lam else lam
        im_alpha = ia if ia > im_alpha else im_alpha
        supE = E if E > supE else supE
cond = (min_rho > 1) and (min_re > 0) and (lam < 1) and (arb(s_strip) + im_alpha <= arb(t_strip))
say(f"(iv-b) on U = {{|Im phi| <= {t_strip}}} ({nbx}x{nby} boxes): |rho| >= {min_rho.str(6)}, Re(1-rho^-2) >= {min_re.str(6)},"
    f" sup|alpha'| <= {lam.str(6)}, sup|Im alpha| <= {im_alpha.str(6)}, sup|E| <= {supE.str(6)}")
say(f"       contraction conditions for |Im theta| <= {s_strip}: {cond}")
assert cond
Mell = 2 * supE
M = 2 * Mell
say(f"       so sup|ell| <= {Mell.str(6)} and M = sup|D| <= {M.str(6)} on |Im theta| <= {s_strip}  (time {time.time()-t0:.0f}s)")

# ---------- combine ----------
H = sum(arb(1) / k for k in range(1, N + 1))
Lam = 2 + H
q = (-2 * arb(s_strip)).exp()
tail = 4 * M * q ** (N + 1) / (1 - q)
eps = Lam * maxD + tail
say(f"(iv-c) Lebesgue constant <= 2 + H_N = {Lam.upper().str(8)};  aliasing tail <= {tail.upper().str(4)}")
say(f"RESULT: sup_theta |ell_K - ell_RK| <= {eps.upper().str(6)}   [rigorous]")
say(f"        relative to ell ~ 2:  {float(eps.upper())/2:.2e};  K vs RK radial distance >= {abs(dlt).lower().str(6)}")
say(f"total time {time.time()-t0:.0f}s")
with open(path.replace(".npy", "").replace(".txt", "") + f"_rigorous_N{N}.txt", "w") as f:
    f.write("\n".join(out) + "\n")
