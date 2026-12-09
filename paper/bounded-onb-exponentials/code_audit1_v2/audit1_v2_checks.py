"""Paper audit 1 (version 2), independent checks of Section 6 and Proposition 7.2 of main.tex.
Written from the paper only (not from check_one_point.py).  mpmath for constants (60 digits) and for the
Bessel values in parts B-F; numpy/scipy only for fast double-precision stress tests (part B2).
  A  decimal constants of Section 6.1, the proof of Theorem D, Remark 6.10(b) and Proposition 7.2;
     whether the printed digits suffice for each step;
  B  Lemma 6.6: random admissible (Lambda, phi, delta, p, q), worst |A_{p,q}| / a(delta); hypothesis at the edge;
  C  Lemma 6.9(b): q_nu <= r_theta at the worst Lambda = theta (n+1);
  D  Theorem D: the bases of the proof for small n, sup on I, against the proved bounds 3.7098 / 5.1480;
  E  Proposition 7.2: formula (7.3) against the cross-Gram projection; the bound b_3 a(delta) for D/n in
     (sqrt 2, 1.56) with the largest admissible delta;
  F  step (iii) of the proof of Theorem D: sum_{k<n} |gamma_k|^2 against (4/pi)(arcsin v - v(1-v^2)^(1/2)).
Writes audit1_v2_checks_output.txt next to this file.  Single-threaded."""
import os, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.special import jv
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "audit1_v2_checks_output.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n"); out.flush()
T0 = time.time()
mp.mp.dps = 60
f = lambda x, d=12: mp.nstr(x, d)

# ---------------------------------------------------------------- A
say("A. Constants (mpmath, 60 digits)")
def bL(L): return (1 - 1 / mp.mpf(L) ** 2) ** mp.mpf("-0.5")
def q14(L): L = mp.mpf(L); return 2 / mp.sqrt(mp.pi * L) * (1 - 1 / L ** 2) ** mp.mpf("0.125")
def a(d): d = mp.mpf(d); return 2 / mp.pi * (mp.log(mp.cot(d / 4)) + d + mp.sqrt(2 * d / mp.sin(d / 2)))
def ablind(d): d = mp.mpf(d); return 2 / mp.pi * (mp.log(mp.cot(d / 4)) + 2 + d)
def tail(r): return 1 / (1 - r) + r / (3 * (1 - r) ** 2)
for L in ("1.24", "3"):
    say(f"  L = {L}: b_L = {f(bL(L))}, b_L^(1/2) = {f(mp.sqrt(bL(L)))}, (m_L M_L)^(1/4) = {f(q14(L))}, "
        f"m_L = {f(4/(mp.pi*mp.mpf(L))*mp.sqrt(1-1/mp.mpf(L)**2))}, M_L = {f(4/(mp.pi*mp.mpf(L)))}")
th = mp.mpf("0.62") * mp.mpf("1.17")
r = (1 - mp.sqrt(1 - th ** 2)) / th
say(f"  theta = {f(th)}, r_theta = {f(r, 15)}, theta/(2-theta r) - r = {f(th/(2-th*r) - r, 3)}, (35/36)^(1/2) = {f(mp.sqrt(mp.mpf(35)/36))}")
say(f"  tail(r_theta) = {f(tail(r), 15)}, b_1.24 * tail(r_theta) = {f(bL('1.24') * tail(r), 15)}  (paper: < 3.7098)")
for rr, bb in (("0.42966", "1.69119"), ("0.42966", None), (None, "1.69119"), ("0.429656", "1.6911887"), ("0.4296560", "1.69118865")):
    rv = mp.mpf(rr) if rr else r; bv = mp.mpf(bb) if bb else bL("1.24")
    say(f"    with r = {rr or 'r_theta'}, b = {bb or 'b_1.24'}: b*tail = {f(bv * tail(rv), 10)}  < 3.7098: {bv * tail(rv) < mp.mpf('3.7098')};  < 3.7099: {bv * tail(rv) < mp.mpf('3.7099')}")
say(f"  3.7098 (mM)^(1/4)_1.24 = {f(mp.mpf('3.7098') * q14('1.24'))}, with 0.88858: {f(mp.mpf('3.7098')*mp.mpf('0.88858'))};  "
    f"3.7099 * 0.88858 = {f(mp.mpf('3.7099')*mp.mpf('0.88858'))}")
phi0 = mp.acos(mp.mpf(1) / 3)
v0 = 1 / mp.mpf("1.755")
say(f"  phi_0 = {f(phi0)}, sin(phi_0 - 0.62) = {f(mp.sin(phi0 - mp.mpf('0.62')))}, 1/1.755 = {f(v0)}, sin(phi_0-0.625) = {f(mp.sin(phi0 - mp.mpf('0.625')))}")
say(f"  a(0.62) = {f(a('0.62'))}, a(0.625) = {f(a('0.625'))}, blind form (2/pi)[log cot(d/4)+2+d] at 0.62: {f(ablind('0.62'))}, a(0.2) = {f(a('0.2'))}")
lo = mp.findroot(lambda d: a(d) - mp.mpf("2.86"), mp.mpf("0.62"))
say(f"  a(delta) < 2.86 iff delta > {f(lo, 8)} (near 0.62); sin(phi_0 - delta) > 1/1.755 iff delta < {f(phi0 - mp.asin(v0), 8)}")
W = mp.sqrt(2 / (mp.mpf("5.265") * mp.pi)) * (1 - v0 ** 2) ** mp.mpf("-0.25")
b3 = mp.sqrt(mp.mpf(9) / 8)
say(f"  Lambda >= 1.755*3 = {f(mp.mpf('1.755')*3)}; Watson term = {f(W)} (< 0.3836: {W < mp.mpf('0.3836')})")
s2 = mp.mpf("2.86") + 2 * mp.mpf("0.3836") * b3
say(f"  2.86 + 2*0.3836*b_3 = {f(s2)} (< 3.6738: {s2 < mp.mpf('3.6738')}); with b_3 rounded up to 1.06067: {f(mp.mpf('2.86') + 2*mp.mpf('0.3836')*mp.mpf('1.06067'))}")
kb = 4 / mp.pi * (mp.asin(v0) - v0 * mp.sqrt(1 - v0 ** 2))
say(f"  (4/pi)(arcsin v - v(1-v^2)^(1/2)) at v = 1/1.755: {f(kb)} (< 0.17573: {kb < mp.mpf('0.17573')})")
x = (1 + mp.mpf("3.6738")) / mp.sqrt(mp.mpf("0.82427"))
say(f"  4.6738/0.82427^(1/2) = {f(x)} (< 5.1480: {x < mp.mpf('5.1480')}); 5.1480 (m_3M_3)^(1/4) = {f(mp.mpf('5.148')*q14('3'))}; with 0.64195: {f(mp.mpf('5.148')*mp.mpf('0.64195'))}")
sd = mp.sin(phi0 - mp.mpf("0.2"))
say(f"  sin(phi_0 - 0.2) = {f(sd)}, 4/(3*1.56) = {f(mp.mpf(4)/(3*mp.mpf('1.56')))}, b_3(1+a(0.2)) = {f(b3*(1+a('0.2')))}, b_3 a(0.2) = {f(b3*a('0.2'))}")
say(f"  (4/3)/sin(phi_0) = {f(mp.mpf(4)/3/mp.sin(phi0))} = sqrt 2 = {f(mp.sqrt(2))}: Proposition 7.2 covers all l < n iff D sin(phi_0 - delta) >= 4n/3")
for c in ("1.42", "1.45", "1.5", "1.56"):
    dmax = phi0 - mp.asin(mp.mpf(4) / (3 * mp.mpf(c)))
    say(f"    D = {c} n: largest delta = {f(dmax, 6)}, bound b_3 (1 + a(delta)) = {f(b3 * (1 + a(dmax)), 6)}")
for L in ("3", "1.24"):
    Lm = mp.mpf(L)
    say(f"  Remark 6.10(b): L = {L}: window [2/L, 2/(L^2-1)^(1/2)] = [{f(2/Lm, 6)}, {f(2/mp.sqrt(Lm**2-1), 6)}]")
say(f"  2n/1.24 >= 1.17(n+1) iff n >= {f(mp.mpf('1.17')/(2/mp.mpf('1.24') - mp.mpf('1.17')), 6)}")

# ---------------------------------------------------------------- B
say("\nB. Lemma 6.6, random admissible parameters (scipy jv, checked against mpmath at a sample)")
rng = np.random.default_rng(91)
def a_np(d): return (2 / np.pi) * (np.log(1 / np.tan(d / 4)) + d + np.sqrt(2 * d / np.sin(d / 2)))
worst = 0.0; worst_at = None; ntest = 0; maxerr = 0.0
for trial in range(4000):
    Lam = float(np.exp(rng.uniform(np.log(0.3), np.log(2000.0))))
    phi = rng.uniform(0.02, np.pi - 0.02)
    dmax = min(phi, np.pi - phi)
    d = rng.uniform(0.01, 1.0) * dmax * 0.999
    M = int(np.floor(Lam * min(np.sin(phi - d), np.sin(phi + d))))     # admissible: p >= -M
    p = -M + int(rng.integers(0, 4)) if rng.uniform() < 0.7 else int(rng.integers(-M, M + 30))
    K = int(Lam + 15 * Lam ** (1 / 3) + 40)
    qmax = K
    q = int(rng.integers(p, max(p, qmax) + 1)) if rng.uniform() < 0.8 else qmax
    ks = np.arange(p, q + 1)
    c = (1j) ** (ks % 4) * jv(np.abs(ks), Lam) * np.where((ks < 0) & (ks % 2 == 1), -1.0, 1.0)
    A = abs(np.sum(c * np.exp(1j * ks * phi)))
    rat = A / a_np(d); ntest += 1
    if rat > worst:
        worst, worst_at = rat, (Lam, phi, d, p, q)
    if trial % 800 == 0 and len(ks) < 400:
        mp.mp.dps = 30
        Am = abs(mp.fsum(mp.mpc(0, 1) ** int(k) * mp.besselj(int(k), Lam) * mp.exp(mp.mpc(0, 1) * int(k) * phi) for k in ks))
        maxerr = max(maxerr, abs(float(Am) - A))
        mp.mp.dps = 60
say(f"  {ntest} tests; worst |A_pq|/a(delta) = {worst:.4f} at (Lambda, phi, delta, p, q) = "
    f"({worst_at[0]:.3f}, {worst_at[1]:.4f}, {worst_at[2]:.4f}, {worst_at[3]}, {worst_at[4]}); max |double - mpmath| = {maxerr:.1e}")
# hypothesis is needed for the proof but the bound may hold beyond it: tails that violate (6.7)
viol = 0.0
for Lam in (50.0, 400.0):
    for phi in (np.pi / 2, 1.0):
        d = 0.3
        M = int(np.floor(Lam * min(np.sin(phi - d), np.sin(phi + d))))
        for p in (-M - 1, -M - 5, -int(1.2 * Lam)):
            ks = np.arange(p, p + 1)
            Ks = np.arange(p, int(Lam + 60))
            c = (1j) ** (Ks % 4) * jv(np.abs(Ks), Lam) * np.where((Ks < 0) & (Ks % 2 == 1), -1.0, 1.0)
            P = np.cumsum(c * np.exp(1j * Ks * phi))
            viol = max(viol, float(np.max(np.abs(P))) / a_np(d))
say(f"  (outside the hypothesis, p < -M: largest |A_(p,q)|/a(0.3) seen = {viol:.3f}; not covered by the lemma)")

# ---------------------------------------------------------------- C
say("\nC. Lemma 6.9(b) at Lambda = theta (n+1), theta = 0.7254 and 0.98: max_{nu >= n+1} q_nu against r_theta")
mp.mp.dps = 40
for th_s in ("0.7254", "0.98"):
    thv = mp.mpf(th_s); rth = (1 - mp.sqrt(1 - thv ** 2)) / thv
    mx = mp.mpf(0); pos = True
    for n in (2, 3, 5, 10, 40, 150):
        Lam = thv * (n + 1)
        Js = [mp.besselj(nu, Lam) for nu in range(n + 1, n + 60)]
        pos = pos and all(j > 0 for j in Js)
        mx = max(mx, max(Js[i + 1] / Js[i] for i in range(len(Js) - 1)))
    say(f"  theta = {th_s}: r_theta = {f(rth, 10)}, max q_nu over n in (2,3,5,10,40,150), nu in [n+1, n+58] = {f(mx, 10)}; all J_nu > 0: {pos}")

# ---------------------------------------------------------------- D
say("\nD. Bases of Theorem D for small n (tail sum below the switch, direct difference above; 40 digits, 801 points of I)")
def basis_sup(n, D):
    L = mp.mpf("1.24") if D <= mp.mpf("1.17") * (n + 1) else mp.mpf(3)
    Lam = L * D / 2
    ts = [-1 / L + 2 / L * mp.mpf(i) / 800 for i in range(801)]
    phis = [mp.acos(t) for t in ts]
    if L < 2:
        K = n + 80
        gam = [2 * (k + 1) / Lam * mp.mpc(0, 1) ** k * mp.besselj(k + 1, Lam) for k in range(n, K)]
        nr = mp.sqrt(mp.fsum(abs(g) ** 2 for g in gam))
        vals = [abs(mp.fsum(g * mp.sin((k + 1) * ph) / mp.sin(ph) for k, g in zip(range(n, K), gam))) for ph in phis]
    else:
        gam = [2 * (k + 1) / Lam * mp.mpc(0, 1) ** k * mp.besselj(k + 1, Lam) for k in range(0, n)]
        nr = mp.sqrt(1 - mp.fsum(abs(g) ** 2 for g in gam))
        vals = [abs(mp.exp(mp.mpc(0, 1) * Lam * t) - mp.fsum(g * mp.sin((k + 1) * ph) / mp.sin(ph) for k, g in enumerate(gam)))
                for t, ph in zip(ts, phis)]
    return float(L), float(max(vals) / nr), float(nr ** 2)
for n in (2, 3, 6, 12):
    best = {}
    for D in [mp.mpf(x) * 1.17 * (n + 1) for x in ("0.05", "0.3", "0.6", "0.9", "1.0", "1.0001", "1.05", "1.3", "2", "4")]:
        L, B, k2 = basis_sup(n, D)
        key = "below" if L < 2 else "above"
        if key not in best or B > best[key][0]:
            best[key] = (B, float(D) / n, k2)
    say(f"  n = {n:3d}: max sup_I|g| below = {best['below'][0]:.4f} (D/n = {best['below'][1]:.3f}), above = {best['above'][0]:.4f} "
        f"(D/n = {best['above'][1]:.3f}, ||R||^2 = {best['above'][2]:.4f});  proved bounds 3.7098 / 5.1480")

# ---------------------------------------------------------------- E
say("\nE. Proposition 7.2 (L = 3): formula (7.3) against sum_k X_kl U_k, and sup_{|t|<=1/3} |Pi(e U_l)| against b_3 a(delta)")
mp.mp.dps = 30
def proj_check(n, Dn, l, npts=161):
    Lam = mp.mpf(3) * Dn * n / 2
    Jc = [mp.mpc(0, 1) ** m * mp.besselj(m, Lam) for m in range(0, 2 * n + 3)]
    cm = lambda m: Jc[abs(m)]
    X = [cm(k - l) - cm(k + l + 2) for k in range(n)]
    m = l + 1
    errs = 0; sup = 0
    for i in range(npts):
        t = -mp.mpf(1) / 3 + mp.mpf(2) / 3 * i / (npts - 1)
        ph = mp.acos(t)
        direct = mp.fsum(X[k] * mp.sin((k + 1) * ph) / mp.sin(ph) for k in range(n))
        A1 = mp.fsum(cm(k) * mp.exp(mp.mpc(0, 1) * k * ph) for k in range(-n - m, n - m + 1))
        A2 = mp.fsum(cm(k) * mp.exp(mp.mpc(0, 1) * k * ph) for k in range(-n + m, n + m + 1))
        form = (mp.exp(mp.mpc(0, 1) * m * ph) * A1 - mp.exp(-mp.mpc(0, 1) * m * ph) * A2) / (2 * mp.mpc(0, 1) * mp.sin(ph))
        errs = max(errs, abs(direct - form)); sup = max(sup, abs(direct))
    return float(errs), float(sup)
for n, Dn in ((12, mp.mpf("1.42")), (12, mp.mpf("1.5")), (20, mp.mpf("1.45")), (20, mp.mpf("1.56")), (30, mp.mpf("1.43"))):
    dmax = phi0 - mp.asin(mp.mpf(4) / (3 * Dn))
    bound = b3 * a(dmax)
    res = [proj_check(n, Dn, l) for l in (0, n // 2, n - 1)]
    say(f"  n = {n}, D/n = {f(Dn, 4)}: largest delta = {f(dmax, 4)}, b_3 a(delta) = {f(bound, 5)}; |formula - direct| <= {max(r_[0] for r_ in res):.1e}; "
        f"max_l sup|Pi(e U_l)| (l = 0, n/2, n-1) = {max(r_[1] for r_ in res):.4f}")

# ---------------------------------------------------------------- F
say("\nF. Step (iii): sum_{k<n}|gamma_k|^2 against (4/pi)(arcsin v - v(1-v^2)^(1/2)), v = (n+1)/Lambda")
mp.mp.dps = 30
for n, Lam in ((2, mp.mpf("5.27")), (5, mp.mpf("10.6")), (20, mp.mpf("36.9")), (60, mp.mpf("107.1")), (60, mp.mpf(400))):
    S = mp.fsum((2 * (k + 1) / Lam * mp.besselj(k + 1, Lam)) ** 2 for k in range(n))
    vv = (n + 1) / Lam
    B = 4 / mp.pi * (mp.asin(vv) - vv * mp.sqrt(1 - vv ** 2))
    say(f"  n = {n:3d}, Lambda = {f(Lam, 6)}: sum = {f(S, 6)}, bound = {f(B, 6)}, ok: {S <= B}")

say(f"\ntotal time {time.time() - T0:.1f} s")
out.close()
