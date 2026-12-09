"""Hostile audit B: stress test of Lemma 3.3 (constructor_B.md) for ALL admissible index pairs (a, b), and of the
identity behind Proposition B2.  Evidence only (double precision Bessel values, checked against arb).

For fixed (Lam, phi, delta) put M = floor(Lam * min_{|psi-phi|<=delta} sin psi).  Condition (3.1) holds iff
a >= -M (the term -(b+1) in the max is redundant because b >= a).  With P(k) = sum_{j<=k} i^j J_j(Lam) e^{ij phi},
A_{a,b} = P(b) - P(a-1), so the worst admissible |A_{a,b}| equals diam{P(k) : k >= -M-1}.  We compare it with a(delta).
Writes check_lemma33.txt."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.special import jv
from scipy.spatial import ConvexHull
from flint import arb, ctx
ctx.prec = 2000

out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_lemma33.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")

def a_of(d):
    return (2/np.pi)*(np.log(1/np.tan(d/4)) + d + np.sqrt(2*d/np.sin(d/2)))

def bessel_table(Lam):
    K = int(np.ceil(Lam + 12*Lam**(1/3) + 60))
    k = np.arange(0, K + 1)
    Jp = jv(k, Lam)
    Jfull = np.concatenate([((-1.0)**k[:0:-1])*Jp[:0:-1], Jp])   # index -K..K
    ks = np.arange(-K, K + 1)
    return ks, Jfull

def diam(pts):
    if len(pts) < 3:
        return float(np.max(np.abs(pts[:, None] - pts[None, :])))
    xy = np.column_stack([pts.real, pts.imag])
    try:
        h = ConvexHull(xy); v = pts[h.vertices]
    except Exception:
        v = pts
    return float(np.max(np.abs(v[:, None] - v[None, :])))

# sanity: Bessel accuracy (Parseval and Neumann sums, and mpmath spot checks)
for Lam in (3.0, 77.7, 1000.0, 3000.0):
    ks, J = bessel_table(Lam)
    say(f"Lam={Lam:7.1f}: |sum J_k^2 - 1| = {abs(np.sum(J**2) - 1):.1e}, |sum J_k - 1| = {abs(np.sum(J) - 1):.1e}, "
        f"|J_{int(Lam*0.7)} - arb| = {abs(jv(int(Lam*0.7), Lam) - float(arb(Lam).bessel_j(int(Lam*0.7)).mid())):.1e}")

rng = np.random.default_rng(20261209)
worst = {}
deltas = (0.05, 0.1, 0.2, 0.3, 0.6, 0.62, 1.0, 1.4)
for Lam in (0.5, 2.0, 5.0, 10.0, 31.6, 100.0, 316.0, 1000.0, 3000.0):
    ks, J = bessel_table(Lam)
    phis = np.concatenate([np.linspace(0.02, np.pi - 0.02, 157), rng.uniform(0.01, np.pi - 0.01, 60)])
    for phi in phis:
        T = (1j)**(ks % 4) * J * np.exp(1j*ks*phi)
        P = np.cumsum(T)
        for d in deltas:
            if not (d < phi < np.pi - d):
                continue
            smin = min(np.sin(phi - d), np.sin(phi + d))
            M = int(np.floor(Lam*smin))
            i0 = (-M - 1) - ks[0]          # array index of k = -M-1
            pts = P[max(i0, 0):]
            if i0 < 0:                     # P(-M-1) = 0 if -M-1 < -K
                pts = np.concatenate([[0.0 + 0.0j], pts])
            val = diam(pts)
            rat = val/a_of(d)
            if d not in worst or rat > worst[d][0]:
                worst[d] = (rat, Lam, phi, M, val)
say("\nworst diam{P(k): k >= -M-1} / a(delta), i.e. worst |A_{a,b}| over ALL admissible (a,b):")
for d in deltas:
    rat, Lam, phi, M, val = worst[d]
    say(f"  delta={d:4.2f}: a(delta)={a_of(d):.4f}  worst ratio={rat:.4f}  (Lam={Lam}, phi={phi:.4f}, M={M}, value={val:.4f})")

# Without margin: what happens if (3.1) is violated slightly (a = -M-j)?  Shows the lemma's hypothesis matters.
say("\nviolating (3.1): a = -(Lam*sin(phi)) - 1 + j for j<0 ... value of |A_{a,inf}| at phi = pi/2:")
for Lam in (100.0, 1000.0):
    ks, J = bessel_table(Lam)
    phi = np.pi/2
    T = (1j)**(ks % 4) * J * np.exp(1j*ks*phi)
    tail = np.cumsum(T[::-1])[::-1]          # tail[k] = sum_{j>=k}
    for a in (-int(Lam) - 20, -int(Lam), -int(Lam) + 20, -int(0.9*Lam)):
        say(f"  Lam={Lam}: a={a}: |sum_(k>=a)| = {abs(tail[a - ks[0]]):.4f}")

# Identity behind Proposition B2 and the bound sup_I |Pi(e^{iLam t}U_l)| <= b_3 a(delta)
say("\nProposition B2: direct projection Pi(e^{iLam t} U_l) = sum_k X_kl U_k (exact cross-Gram, Lemma cheb(b)) vs the")
say("Jacobi-Anger representation, and the maximum over l < n, x in I (L = 3) compared with b_3 a(0.2) = 3.5089:")
b3 = (9/8)**0.5
phi0 = np.arccos(1/3)
for n, ratio in ((8, 1.56), (32, 1.56), (32, 2.0), (64, 1.56), (128, 1.56), (128, 3.0)):
    D = ratio*n; Lam = 1.5*D
    ks, J = bessel_table(Lam)
    Jd = {int(k): float(v) for k, v in zip(ks, J)}
    X = np.zeros((n, n), dtype=complex)
    for k in range(n):
        for l in range(n):
            s = 0j
            for j in range(min(k, l) + 1):
                m = abs(k - l) + 2*j
                s += (1j)**(m % 4)*(m + 1)*Jd[m + 1]
            X[k, l] = 2*s/Lam
    phis = np.linspace(phi0, np.pi - phi0, 2001)
    Uk = np.array([np.sin((k + 1)*phis)/np.sin(phis) for k in range(n)])
    Pi = X.T @ Uk                                  # row l: Pi(e U_l)(cos phi)
    T = (1j)**(ks % 4)*J
    E = np.exp(1j*np.outer(phis, ks))
    err = 0.0
    for l in (0, n//2, n - 1):
        m = l + 1
        sel1 = (ks >= -n - m) & (ks <= n - m)
        sel2 = (ks >= -n + m) & (ks <= n + m)
        A1 = (E[:, sel1]*T[sel1]).sum(1); A2 = (E[:, sel2]*T[sel2]).sum(1)
        rep = (np.exp(1j*m*phis)*A1 - np.exp(-1j*m*phis)*A2)/(2j)/np.sin(phis)
        err = max(err, float(np.max(np.abs(rep - Pi[l]))))
    say(f"  n={n:4d} D/n={ratio:4.2f}: max|Pi - JA rep| = {err:.1e};  max_l sup_I|Pi(eU_l)| = {np.abs(Pi).max():.4f};"
        f"  max_l sup_I|r_l| = {np.abs(np.exp(1j*Lam*np.cos(phis))*Uk - Pi).max():.4f}  (bound 4.5696)")
out.close()
