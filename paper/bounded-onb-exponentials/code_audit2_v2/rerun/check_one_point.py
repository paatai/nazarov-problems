"""Checks for Section 6 (Theorem D, Lemmas 6.3-6.9, Remark 6.10) and Section 7 (Proposition 7.2) of the paper.

Part (1) encloses, with ball arithmetic (python-flint arb, 200 bits), every numerical constant used in the proofs
of Theorem D and Proposition 7.2, and prints True for each inequality of the proofs.  Parts (2)-(7) are numerical
evidence only; no proof depends on them.
  (1) constants of the proofs;
  (2) the identity of Lemma 6.5 (mpmath, 50 digits);
  (3) Lemma 6.6: worst ratio |A_{a,b}(phi)| / a(delta) over all admissible index ranges (a, b) (the (p, q) of the
      paper), on a grid of (Lambda, phi, delta);
  (4) Proposition 7.2: projections and remainders of the second cluster on I (exact cross-Gram matrix);
  (5) Remark 6.10(a): the bases of Theorem D, sup on I of the last function g and of the polynomial block, and the
      constant C after rescaling (Lemma 2.2), for n <= 1024;
  (6) Remark 6.10(b): Gram-Schmidt for one fixed semicircle weight W_L (L = 3 and L = 1.24), growth of sup_I |g|
      like n^(1/6);
  (7) Section 7: two clusters, L = 3, the column-sum norm of X^*X, where I - X^*X is the Gram matrix of the
      remainders.
Bessel values in (3)-(7) are double precision (scipy), checked in (3) against arb; in (5)-(6) only ratios
J_k / J_(n+1), k > n, are needed below the turning point, and they are obtained by Miller's backward recurrence.
Writes check_one_point_output.txt next to this file."""
import os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.special import jv
from scipy.spatial import ConvexHull
import mpmath as mp
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "check_one_point_output.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n"); out.flush()
T0 = time.time()

# ---------------------------------------------------------------------------------------------------------------
say("(1) Constants of the proofs of Theorem D and of the bound for the second-cluster remainders (arb, 200 bits;")
say("    printed values are midpoints; True/False are certified comparisons of balls)")
ctx.prec = 200
pi = arb.pi()
def a_of(d):                                    # the bound a(delta) of Lemma 6.6, (6.8)
    d = arb(d); return (2 / pi) * ((1 / (d / 4).tan()).log() + d + (2 * d / (d / 2).sin()).sqrt())
def bL(L):                                      # b_L = (1 - L^-2)^(-1/2)
    L = arb(L); return (1 - 1 / (L * L)) ** arb("-0.5")
def mM14(L):                                    # (m_L M_L)^(1/4)
    L = arb(L); return (2 / (pi * L).sqrt()) * (1 - 1 / (L * L)) ** arb("0.125")
def s(x, n=8):
    return x.str(n, radius=False)
checks = []
def chk(label, ok):
    checks.append((label, bool(ok))); say(f"    {label}: {bool(ok)}")

say("  semicircle constants")
for L in ("1.24", "3"):
    say(f"    L = {L}: b_L = {s(bL(L), 10)}, b_L^(1/2) = (M_L/m_L)^(1/2) = {s(bL(L).sqrt(), 8)}, (m_L M_L)^(1/4) = {s(mM14(L), 8)}")
say("  regime D <= 1.17(n+1), L = 1.24")
theta = arb("0.62") * arb("1.17")
r = (1 - (1 - theta * theta).sqrt()) / theta
tail = 1 / (1 - r) + r / (3 * (1 - r) ** 2)
say(f"    theta = 0.62*1.17 = {s(theta)}, r = (1 - (1 - theta^2)^(1/2))/theta = {s(r, 10)}, theta/(2 - theta r) = {s(theta / (2 - theta * r), 10)}")
say(f"    1/(1-r) + r/(3(1-r)^2) = {s(tail, 10)};  b_1.24 * tail = {s(bL('1.24') * tail, 10)}")
chk("(9 - 1/4)^(1/2)/3 = 0.98601... > theta", (arb(9) - arb("0.25")).sqrt() / 3 > theta)
chk("r < 0.42966", r < arb("0.42966"))
chk("b_1.24 * (1/(1-r) + r/(3(1-r)^2)) < 3.7098", bL("1.24") * tail < arb("3.7098"))
chk("b_1.24^(1/2) < 1.3005", bL("1.24").sqrt() < arb("1.3005"))
chk("3.7098 * (m M)^(1/4) at L = 1.24 < 3.2965", arb("3.7098") * mM14("1.24") < arb("3.2965"))
say("  regime D > 1.17(n+1), L = 3")
phi0 = (arb(1) / 3).acos()
vmax = 1 / arb("1.755")
say(f"    phi_0 = arccos(1/3) = {s(phi0, 10)}, 1/1.755 = {s(vmax, 10)}, sin(phi_0 - 0.62) = {s((phi0 - arb('0.62')).sin(), 10)}")
say(f"    a(0.62) = {s(a_of('0.62'), 10)};  admissible delta: a(delta) < 2.86 needs delta >= 0.6199 (step 1e-4), and")
say(f"    sin(phi_0 - delta) > 1/1.755 needs delta < phi_0 - arcsin(1/1.755) = {s(phi0 - vmax.asin(), 8)}")
J = (2 / (pi * arb("1.755") * 3)).sqrt() * (1 - vmax * vmax) ** arb("-0.25")     # Lambda >= 1.755(n+1), n >= 2
b3 = (arb(9) / 8).sqrt()
kb = (4 / pi) * (vmax.asin() - vmax * (1 - vmax * vmax).sqrt())
say(f"    Watson term (2/(pi 1.755*3))^(1/2)(1 - 1.755^-2)^(-1/4) = {s(J, 10)};  b_3 = {s(b3, 10)}")
say(f"    2.86 + 2*0.3836*b_3 = {s(arb('2.86') + 2 * arb('0.3836') * b3, 10)};  (4/pi)(arcsin v - v(1-v^2)^(1/2)) at v = 1/1.755: {s(kb, 10)}")
chk("sin(phi_0 - 0.62) > 1/1.755", (phi0 - arb("0.62")).sin() > vmax)
chk("0.62 < phi_0", arb("0.62") < phi0)
chk("a(0.62) < 2.86", a_of("0.62") < arb("2.86"))
chk("(2/(pi 1.755*3))^(1/2)(1 - 1.755^-2)^(-1/4) < 0.3836", J < arb("0.3836"))
chk("2.86 + 2*0.3836*b_3 < 3.6738", arb("2.86") + 2 * arb("0.3836") * b3 < arb("3.6738"))
chk("(4/pi)(arcsin v - v(1-v^2)^(1/2)) < 0.17573 at v = 1/1.755", kb < arb("0.17573"))
chk("(1 + 3.6738)/0.82427^(1/2) < 5.1480", (1 + arb("3.6738")) / arb("0.82427").sqrt() < arb("5.1480"))
chk("5.1480 >= b_3", arb("5.1480") >= b3)
chk("5.1480 * (m_3 M_3)^(1/4) < 3.3048", arb("5.1480") * mM14(3) < arb("3.3048"))
chk("(9/8)^(1/4) < 3.31", (arb(9) / 8) ** arb("0.25") < arb("3.31"))
say("  second-cluster remainders (L = 3, D >= 1.56n, delta = 0.2)")
sd = (phi0 - arb("0.2")).sin()
say(f"    sin(phi_0 - 0.2) = {s(sd, 10)}, (4/3)/sin(phi_0 - 0.2) = {s(arb(4) / 3 / sd, 10)}, a(0.2) = {s(a_of('0.2'), 10)},"
    f" b_3(1 + a(0.2)) = {s(b3 * (1 + a_of('0.2')), 10)}")
chk("(4/3)/sin(phi_0 - 0.2) < 1.56", arb(4) / 3 / sd < arb("1.56"))
chk("b_3 (1 + a(0.2)) < 4.6", b3 * (1 + a_of("0.2")) < arb("4.6"))
say("  other values of a(delta)")
for d in ("0.3", "0.6", "1.0", "1.4"):
    say(f"    a({d}) = {s(a_of(d), 8)}")
say(f"  all inequalities True: {all(ok for _, ok in checks)}  ({len(checks)} checks)")

# ---------------------------------------------------------------------------------------------------------------
say("\n(2) Identity S_n(cos phi) = A_{n-1}(phi) - i^n J_n U_{n-2}(cos phi) - i^{n+1} J_{n+1} U_{n-1}(cos phi) (mpmath, 50 digits)")
mp.mp.dps = 50
def Ump(k, phi):
    return mp.sin((k + 1) * phi) / mp.sin(phi)
def Amp(m, Lam, phi):
    return mp.besselj(0, Lam) + 2 * mp.fsum((1j) ** k * mp.besselj(k, Lam) * mp.cos(k * phi) for k in range(1, m + 1))
worst = 0
for n in (2, 3, 7, 20, 41):
    for Lam in (mp.mpf("0.7"), mp.mpf(5), mp.mpf("31.3"), mp.mpf(80)):
        for phi in (mp.mpf("0.4"), mp.mpf("1.3"), mp.mpf("2.9")):
            S = mp.fsum((2 / Lam) * (1j) ** k * (k + 1) * mp.besselj(k + 1, Lam) * Ump(k, phi) for k in range(n))
            rhs = Amp(n - 1, Lam, phi) - (1j) ** n * mp.besselj(n, Lam) * Ump(n - 2, phi) \
                - (1j) ** (n + 1) * mp.besselj(n + 1, Lam) * Ump(n - 1, phi)
            worst = max(worst, abs(S - rhs))
say(f"    max |difference| over n in {{2,3,7,20,41}}, Lambda in {{0.7,5,31.3,80}}, phi in {{0.4,1.3,2.9}}: {mp.nstr(worst, 3)}")

# ---------------------------------------------------------------------------------------------------------------
say("\n(3) Bound a(delta) for Jacobi-Anger partial sums: for fixed (Lambda, phi, delta) let M = floor(Lambda min_{|psi-phi|<=delta} sin psi);")
say("    the hypothesis holds iff a >= -M, and with P(k) = sum_{j<=k} i^j J_j e^{ij phi} the worst admissible |A_{a,b}| is diam{P(k): k >= -M-1}")
ctx.prec = 2000
def a_np(d):
    return (2 / np.pi) * (np.log(1 / np.tan(d / 4)) + d + np.sqrt(2 * d / np.sin(d / 2)))
def bessel_table(Lam):
    K = int(np.ceil(Lam + 12 * Lam ** (1 / 3) + 60))
    k = np.arange(0, K + 1)
    Jp = jv(k, Lam)
    return np.arange(-K, K + 1), np.concatenate([((-1.0) ** k[:0:-1]) * Jp[:0:-1], Jp])
def diam(pts):
    if len(pts) < 3:
        return float(np.max(np.abs(pts[:, None] - pts[None, :])))
    try:
        v = pts[ConvexHull(np.column_stack([pts.real, pts.imag])).vertices]
    except Exception:
        v = pts
    return float(np.max(np.abs(v[:, None] - v[None, :])))
for Lam in (3.0, 77.7, 1000.0, 3000.0):
    ks, Jt = bessel_table(Lam)
    kk = int(Lam * 0.7)
    say(f"    Lambda = {Lam:7.1f}: |sum J_k^2 - 1| = {abs(np.sum(Jt ** 2) - 1):.1e},  |J_{kk} - arb| = "
        f"{abs(jv(kk, Lam) - float(arb(Lam).bessel_j(kk).mid())):.1e}")
rng = np.random.default_rng(20261209)
deltas = (0.05, 0.1, 0.2, 0.3, 0.6, 0.62, 1.0, 1.4)
worst = {}
for Lam in (0.5, 2.0, 5.0, 10.0, 31.6, 100.0, 316.0, 1000.0, 3000.0):
    ks, Jt = bessel_table(Lam)
    for phi in np.concatenate([np.linspace(0.02, np.pi - 0.02, 157), rng.uniform(0.01, np.pi - 0.01, 60)]):
        P = np.cumsum((1j) ** (ks % 4) * Jt * np.exp(1j * ks * phi))
        for d in deltas:
            if not (d < phi < np.pi - d):
                continue
            M = int(np.floor(Lam * min(np.sin(phi - d), np.sin(phi + d))))
            i0 = (-M - 1) - ks[0]
            pts = P[max(i0, 0):]
            if i0 < 0:
                pts = np.concatenate([[0j], pts])
            rat = diam(pts) / a_np(d)
            if d not in worst or rat > worst[d][0]:
                worst[d] = (rat, Lam, phi)
for d in deltas:
    rat, Lam, phi = worst[d]
    say(f"    delta = {d:4.2f}: a(delta) = {a_np(d):.4f}, worst ratio = {rat:.4f} (Lambda = {Lam}, phi = {phi:.4f})")
say(f"    overall worst ratio: {max(w[0] for w in worst.values()):.4f}")

# ---------------------------------------------------------------------------------------------------------------
say("\n(4) Second-cluster projections (L = 3): Pi(e^{i Lambda t} U_l) = sum_k X_kl U_k with X_kl = c_{k-l} - c_{k+l+2}, c_m = i^m J_m(Lambda)")
say("    (exact cross-Gram matrix); comparison with the Jacobi-Anger formula of the proof, and sizes on I (bounds b_3 a(0.2) = 3.5089, 4.5696)")
b3f = (9 / 8) ** 0.5; phi0f = np.arccos(1 / 3)
def cross_gram(n, Lam):
    """X_kl = <e^{i Lam t} U_l, U_k> in L^2(W_3), k, l < n."""
    m = np.arange(-n, 2 * n + 2)
    cm = (1j) ** (m % 4) * jv(m, Lam)
    k, l = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    return cm[k - l + n] - cm[k + l + 2 + n]
for n, ratio in ((8, 1.56), (32, 1.56), (32, 2.0), (64, 1.56), (128, 1.56), (128, 3.0)):
    Lam = 1.5 * ratio * n
    X = cross_gram(n, Lam)
    phis = np.linspace(phi0f, np.pi - phi0f, 2001)
    Uk = np.array([np.sin((k + 1) * phis) / np.sin(phis) for k in range(n)])
    Pi = X.T @ Uk
    ks, Jt = bessel_table(Lam)
    Tc = (1j) ** (ks % 4) * Jt
    E = np.exp(1j * np.outer(phis, ks))
    err = 0.0
    for l in (0, n // 2, n - 1):
        m = l + 1
        s1 = (ks >= -n - m) & (ks <= n - m); s2 = (ks >= -n + m) & (ks <= n + m)
        rep = (np.exp(1j * m * phis) * (E[:, s1] * Tc[s1]).sum(1) - np.exp(-1j * m * phis) * (E[:, s2] * Tc[s2]).sum(1)) \
            / (2j * np.sin(phis))
        err = max(err, float(np.max(np.abs(rep - Pi[l]))))
    say(f"    n = {n:4d}, D/n = {ratio:4.2f}: |formula - direct| <= {err:.1e};  max_l sup_I|Pi(eU_l)| = {np.abs(Pi).max():.4f};"
        f"  max_l sup_I|r_l| = {np.abs(np.exp(1j * Lam * np.cos(phis)) * Uk - Pi).max():.4f}")

# ---------------------------------------------------------------------------------------------------------------
def ratios(n, Lam):
    """y_k = J_k(Lam)/J_{n+1}(Lam), k = n+1..K, by backward recurrence from K' >> K."""
    K = int(max(n + 1, Lam) + 14 * max(Lam, 1) ** (1 / 3) + 60)
    Kp = K + 80
    y = np.zeros(Kp + 2); y[Kp] = 1e-300
    for k in range(Kp, n + 1, -1):
        y[k - 1] = (2 * k / Lam) * y[k] - y[k + 1]
        if abs(y[k - 1]) > 1e250:
            y[k - 1:Kp + 2] *= 1e-250
    y = y[n + 1:K + 1]
    return y / y[0], K
def usum(kk, c, phi, block=128):
    R = np.zeros(len(phi), dtype=complex); sp = np.sin(phi)
    for i in range(0, len(kk), block):
        R += c[i:i + block] @ (np.sin(np.outer(kk[i:i + block] + 1, phi)) / sp)
    return R
def g_data(n, D, L, ngrid):
    """sup_I |g| for the last Gram-Schmidt function g of 1, x, ..., x^{n-1}, e_D in L^2(W_L), and kappa = ||R||^2."""
    Lam = D * L / 2
    t = np.linspace(-1 / L, 1 / L, ngrid); phi = np.arccos(t)
    if Lam > n + 2:
        kk = np.arange(0, n)
        c = (2 / Lam) * (1j) ** (kk % 4) * (kk + 1) * jv(kk + 1, Lam)
        kap = 1 - np.sum(np.abs(c) ** 2)
        return np.abs(np.exp(1j * Lam * t) - usum(kk, c, phi)).max() / np.sqrt(kap), kap
    y, K = ratios(n, Lam)
    kk = np.arange(n, K)
    c = (1j) ** (kk % 4) * (kk + 1) * y[:len(kk)]
    return np.abs(usum(kk, c, phi)).max() / np.sqrt(np.sum(np.abs(c) ** 2)), float("nan")
def ublock_sup(n, L, ngrid):
    t = np.linspace(-1 / L, 1 / L, ngrid); phi = np.arccos(t)
    return max(np.abs(np.sin((k + 1) * phi) / np.sin(phi)).max() for k in range(n))
def consts(L):
    """b_L, (M_L/m_L)^(1/2) = b_L^(1/2), (m_L M_L)^(1/4)."""
    b = (1 - L ** -2) ** -0.5
    return b, b ** 0.5, (2 / np.sqrt(np.pi * L)) * (1 - L ** -2) ** 0.125

say("\n(5) Bases of Theorem D (L = 1.24 for D <= 1.17(n+1), L = 3 above); 152 values of D below and 180 above the switch;")
say("    grid of 6001 points of I (12001 for n = 1024); C = max{(M/m)^(1/2), max(U-block, sup g) (mM)^(1/4)} (rescaling lemma)")
for n, D, L in ((16, 5.0, 1.24), (64, 40.0, 1.24), (256, 250.0, 1.24)):
    Lam = D * L / 2
    y, K = ratios(n, Lam)
    kk = np.arange(n + 1, n + 21)
    direct = jv(kk, Lam) / jv(n + 1, Lam)
    say(f"    recurrence check n = {n}, Lambda = {Lam}: max rel. error of J_k/J_(n+1), k <= n+20: {np.max(np.abs(y[:20] - direct) / np.abs(direct)):.1e}")
say("    n | max sup_I|g| below (at D/n) | max sup_I|g| above (at D/n), min kappa | U-block sup (L = 1.24 / 3) | C below / above")
for n in (2, 3, 4, 8, 16, 64, 256, 1024):
    Ds_b = np.concatenate([np.linspace(1e-3, 1.0, 12) * 1.17 * (n + 1), np.linspace(1.0, 1.17 * (n + 1), 140)])
    Ds_a = 1.17 * (n + 1) * np.concatenate([np.linspace(1.0, 1.6, 90), np.linspace(1.6, 8.0, 90)])
    ngrid = 6001 if n <= 256 else 12001
    gb = [(g_data(n, D, 1.24, ngrid)[0], D / n) for D in Ds_b]
    ga = [g_data(n, D, 3.0, ngrid) + (D / n,) for D in Ds_a]
    mb = max(gb); ma = max((x[0], x[2]) for x in ga); kmin = min(x[1] for x in ga)
    ub124 = ublock_sup(n, 1.24, ngrid); ub3 = ublock_sup(n, 3.0, ngrid)
    _, s124, q124 = consts(1.24); _, s3, q3 = consts(3.0)
    Cb = max(s124, max(mb[0], ub124) * q124); Ca = max(s3, max(ma[0], ub3) * q3)
    say(f"    n = {n:5d} | {mb[0]:.4f} ({mb[1]:.3f}) | {ma[0]:.4f} ({ma[1]:.3f}), kappa >= {kmin:.4f} | {ub124:.4f} / {ub3:.4f} | {Cb:.4f} / {Ca:.4f}")

# ---------------------------------------------------------------------------------------------------------------
say("\n(6) One fixed semicircle weight W_L: max over D of sup_I|g| near the window D/n in [2/L, 2/(L^2-1)^(1/2)]")
for L in (3.0, 1.24):
    lo, hi = 2 / L, 2 / np.sqrt(L * L - 1)
    say(f"    L = {L}: window [{lo:.4f}, {hi:.4f}]")
    prev = None
    for n in (16, 64, 256, 1024, 4096):
        ng = 6001 if n <= 1024 else 16001
        rs = np.linspace(lo * 0.97, hi * 1.03, 61)
        vals = [g_data(n, q * n, L, ng)[0] for q in rs]
        i = int(np.argmax(vals))
        rr = np.linspace(rs[max(i - 1, 0)], rs[min(i + 1, len(rs) - 1)], 21)
        v2 = [g_data(n, q * n, L, ng)[0] for q in rr]
        j = int(np.argmax(v2)); m = v2[j]
        ratio = "" if prev is None else f";  ratio to the previous n: {m / prev:.4f} (4^(1/6) = {4 ** (1 / 6):.4f})"
        say(f"      n = {n:5d}: max sup_I|g| = {m:.4f} at D/n = {rr[j]:.4f};  max/n^(1/6) = {m / n ** (1 / 6):.4f}{ratio}")
        prev = m

# ---------------------------------------------------------------------------------------------------------------
say("\n(7) Two clusters, L = 3: ||X^*X||_{1->1} (maximal column sum), X_kl = c_{k-l} - c_{k+l+2}")
say("    D/n:      " + "".join(f"{q:>8.2f}" for q in (1.56, 2.0, 3.0, 4.0, 6.0)))
for n in (8, 16, 32, 64, 128, 256, 512, 1024):
    row = []
    for q in (1.56, 2.0, 3.0, 4.0, 6.0):
        X = cross_gram(n, 1.5 * q * n)
        row.append(np.abs(X.conj().T @ X).sum(axis=0).max())
    say(f"    n = {n:5d}" + "".join(f"{v:8.3f}" for v in row))

say(f"\ntotal time {time.time() - T0:.1f} s")
out.close()
