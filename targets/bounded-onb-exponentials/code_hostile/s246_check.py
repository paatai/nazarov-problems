"""Hostile checks of constructor_A Prop 2.1, Thm 4.3, Lemma 6.2, Thms 6.3 / 6.3', and inequality (W).

(a) Prop 2.1: max_{n<3000} max_{|t|<=1/3} sqrt((2n+1)/3)|P_n(t)| vs 0.8217.
(b) Thm 4.3: worst column sum of G - I for the triangle weight (AP of step gamma_0 is extremal for the bound), and the
    sup on R of the Loewdin basis vs 2^{1/2}; also random gamma_0-separated sets.
(c) Lemma 6.2: Bessel formula vs direct quadrature (independent code), and the bound 2 c_L (k+1)(l+1)|lam|^{-4/3}.
(d) Thm 6.3 / 6.3': exact column sums of the cross-Gram X (Bessel formula) for r equally spaced clusters of equal size
    n at gap g = 7 n^{9/4} and g = 4.6 n^2, vs 1/2; and an end-to-end Loewdin sup on I for small cases.
(e) (W): monotonicity in x and the bound (pi/2)(x^2-nu^2)^{1/2}(J^2+Y^2) < 1 for non-integer and integer nu.
(f) the numerical constants used in §6.2.
"""
import numpy as np
from scipy.special import eval_legendre, jv, yv, eval_chebyu, zeta

out = []
def pr(*s):
    line = " ".join(str(x) for x in s)
    print(line, flush=True)
    out.append(line)

# (a)
t = np.linspace(-1 / 3, 1 / 3, 2001)
mx = 0.0
for n in range(3000):
    mx = max(mx, np.sqrt((2 * n + 1) / 3) * np.abs(eval_legendre(n, t)).max())
pr(f"(a) Prop 2.1: max_n<3000 sup_I |u_n| = {mx:.5f} (claimed < {np.sqrt(2/np.pi)*(9/8)**0.25:.5f})")

# (b)
g0 = np.pi * np.sqrt(32 / 27)
def gram_T(xi):
    d = xi[None, :] - xi[:, None]          # d[j,k] = xi_k - xi_j
    return np.exp(1j * d / 2) * np.sinc(3 * d / (4 * np.pi)) ** 2   # np.sinc(u) = sin(pi u)/(pi u)
def loewdin_sup(xi, xs):
    G = gram_T(xi)
    ev, U = np.linalg.eigh(G)
    A = U @ np.diag(ev ** -0.5) @ U.conj().T
    F = np.exp(1j * np.outer(xs, xi))       # f_j(x)
    Uv = F @ A                              # u_k(x) = sum_j A_{jk} f_j(x)
    return np.abs(Uv).max(), np.abs(G - np.eye(len(xi))).sum(axis=0).max()
rng = np.random.default_rng(0)
xs = np.linspace(-3, 4, 3001)
for name, xi in [("AP step gamma0, N=400", g0 * np.arange(400)),
                 ("random gaps in [g0, 1.3 g0], N=400", np.cumsum(g0 * (1 + 0.3 * rng.random(400)))),
                 ("random gaps in [g0, 3 g0], N=400", np.cumsum(g0 * (1 + 2 * rng.random(400))))]:
    s, cs = loewdin_sup(xi, xs)
    pr(f"(b) Thm 4.3 [{name}]: max column sum |G-I| = {cs:.4f} (<= 0.5), sup_[-3,4] |u_k| = {s:.4f} (<= 1.4142)")

# (c)
gq, gw = np.polynomial.legendre.leggauss(4000)
ph = (gq + 1) * np.pi / 2
tt = np.cos(ph)
meas = (2 / np.pi) * np.sin(ph) ** 2 * gw * np.pi / 2      # (2/pi) sqrt(1-t^2) dt with t = cos(ph)
x = 0.5 + 1.5 * tt
def X_quad(k, l, D):
    return np.sum(np.exp(1j * D * x) * eval_chebyu(k, tt) * eval_chebyu(l, tt) * meas)
def X_bes(k, l, D):
    lam = 1.5 * D
    s = 0
    for j in range(min(k, l) + 1):
        m = abs(k - l) + 2 * j
        s += (1j) ** m * (m + 1) * jv(m + 1, lam)
    return np.exp(1j * D / 2) * (2 / lam) * s
cL = 0.7857468704
err, rat = 0.0, 0.0
for k in range(0, 25, 2):
    for l in range(0, 25, 3):
        for D in [-37.0, -3.3, 0.4, 2.0, 11.0, 90.0, 700.0]:
            a, b = X_quad(k, l, D), X_bes(k, l, D)
            err = max(err, abs(a - b))
            rat = max(rat, abs(b) / (2 * cL * (k + 1) * (l + 1) * abs(1.5 * D) ** (-4 / 3)))
pr(f"(c) Lemma 6.2: max |quadrature - formula| = {err:.2e};  max |X|/(2c_L(k+1)(l+1)|lam|^(-4/3)) = {rat:.4f} (<= 1)")

# (d)
def colsum_max(n, r, g):
    # equally spaced clusters eta_i = i g, equal sizes n; worst column = middle cluster
    i0 = r // 2
    worst = 0.0
    for l in range(n):
        s = 0.0
        for i in range(r):
            if i == i0:
                continue
            D = (i0 - i) * g          # X_{(i,k),(i0,l)} = <u^{(i0)}_l, u^{(i)}_k> -> phase e^{i(eta_i0-eta_i)x}
            for k in range(n):
                s += abs(X_bes(l, k, D))
        worst = max(worst, s)
    return worst
for n in [1, 2, 4, 8, 16, 24]:
    r = 41
    c1 = colsum_max(n, r, 7 * n ** 2.25)
    c2 = colsum_max(n, r, 4.6 * n ** 2)
    pr(f"(d) n={n:<3d} r={r}: max column sum at g=7n^(9/4): {c1:.4f};  at g=4.6n^2: {c2:.4f}  (both must be < 0.5)")

def cluster_onb_sup(n, r, g, xs):
    # Loewdin of union of Chebyshev-U blocks, weight W0; sup on I
    tt_ = (2 * xs - 1) / 3
    blocks = []
    for i in range(r):
        for k in range(n):
            blocks.append((i * g, k))
    Nn = len(blocks)
    G = np.eye(Nn, dtype=complex)
    for a_ in range(Nn):
        for b_ in range(Nn):
            if blocks[a_][0] != blocks[b_][0]:
                D = blocks[b_][0] - blocks[a_][0]    # G_{ab} = <f_b, f_a> = int e^{i(eta_b - eta_a)x} U U W0
                G[a_, b_] = X_bes(blocks[a_][1], blocks[b_][1], D)
    ev, U = np.linalg.eigh(G)
    A = U @ np.diag(ev ** -0.5) @ U.conj().T
    F = np.array([np.exp(1j * e * xs) * eval_chebyu(k, tt_) for (e, k) in blocks]).T
    return np.abs(F @ A).max(), ev.min()
xsI = np.linspace(0, 1, 801)
for n, r in [(3, 5), (6, 4), (10, 3)]:
    s, emin = cluster_onb_sup(n, r, 4.6 * n ** 2, xsI)
    pr(f"(d') end-to-end n={n}, r={r}, g=4.6n^2: lambda_min(G)={emin:.4f}, sup_I|u| = {s:.4f} (claimed <= 1.5)")

# (e)
worst = 0.0
nonmono = 0
for nu in [0.1, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 7.5, 20.0, 64.0, 199.0, 500.0]:
    xx = nu + np.geomspace(1e-8, 200 * nu + 200, 200001)
    F = (np.pi / 2) * np.sqrt(xx * xx - nu * nu) * (jv(nu, xx) ** 2 + yv(nu, xx) ** 2)
    worst = max(worst, F.max())
    nonmono += int(np.sum(np.diff(F) < -1e-12))
pr(f"(e) (W): max (pi/2)(x^2-nu^2)^(1/2)(J^2+Y^2) = {worst:.12f} (< 1);  decreasing steps found: {nonmono}")

# (f)
z43, z32 = zeta(4 / 3), zeta(1.5)
c63 = 4 * cL * z43 * (2 / 3) ** (4 / 3)
c63p = 4 * np.sqrt(2 / np.pi) * (4 / 3) ** 0.25 * z32 * (2 / 3) ** 1.5
pr(f"(f) zeta(4/3)={z43:.6f}, (2/3)^(4/3)={(2/3)**(4/3):.6f}, 4 c_L zeta(4/3)(2/3)^(4/3) = {c63:.4f} (claimed <= 6.60), "
   f"times 7^(-4/3) = {c63*7**(-4/3):.4f} (< 0.5)")
pr(f"    (2/pi)^(1/2)(4/3)^(1/4) = {np.sqrt(2/np.pi)*(4/3)**0.25:.6f}; 6.3' constant = {c63p:.4f} (claimed 4.878); "
   f"threshold (2*c)^(2/3) = {(2*c63p)**(2/3):.4f} (claimed < 4.567)")
m6, M6 = 8 * np.sqrt(2) / (9 * np.pi), 4 / (3 * np.pi)
pr(f"    Thm 6.3 weight: m={m6:.5f}, M={M6:.5f}, (M/m)^(1/2)={np.sqrt(M6/m6):.5f}, 1.5(mM)^(1/4)={1.5*(m6*M6)**0.25:.5f}")

with open(__file__.replace(".py", ".txt"), "w") as f:
    f.write("\n".join(out) + "\n")
