# Curated by Paata Ivanisvili
# Hostile audit A of targets/semi-one-sided-4, test of the ADDITION of the auditor (Theorem U in audit_hostile_A.md):
# f in L^2(T), negative spectrum in -Q, Q Hadamard lacunary, f = 0 on a set F of (any) positive measure  ==>  f = 0.
# Tested here, for sets F with |F| < R(theta)/(R(theta)+1) (not covered by Corollary 5) and z_0 near a density point of F:
#  (1) the dual function u = Omega*v has u^(-n) = z_0^n for n >= 0 and u^(k_i) = 0 for the head distances k_i = q_{l+i} - q_l;
#  (2) ||v|| <= rho^{1-eps} (1-s^2)^{-1/2} prod_i (A(2k_i)+s^{k_i} rho^{-eps})/A(P_i)  [Step 3 of the proof];
#  (3) A(x) >= alpha = sqrt(1-s^2)/2 for x >= c q_l - 1, with rho = rho_l as in the proof;
#  (4) the final bound sqrt2 ||v|| / s^{q_l} stays bounded in l  [this gives |f^(-q_l)| <= C s^{q_l}];
#  (5) the duality |B(z_0)| <= (int |h|^2 |Omega|^2)^{1/2} ||v|| and the identity int h u = B(z_0) for random h
#      with spectrum {-k_1,...,-k_J} u {0,...,M}, integrated on a fine grid (independent of the coefficient recursion).
import sys, math
import numpy as np
from flint import arb, acb, acb_series, ctx
ctx.prec = 700                                           # raised in run() with log(1/rho): the series loses many digits

def make_F(G, kind, rng):
    """F = union of cells of Z/G; density point at x = 0."""
    x = (np.arange(G) + .5) / G; d = np.minimum(x, 1 - x)
    mask = np.zeros(G, int)
    if kind == 'arc': mask[d < 0.15] = 1
    if kind == 'holes':                                  # holes that become rarer near 0, nothing far away
        mask[(d < 0.17) & (rng.random(G) > 1.2 * d)] = 1
    if kind == 'dust':                                   # the same, plus thin dust elsewhere
        mask[(d < 0.12) & (rng.random(G) > 1.5 * d)] = 1; mask[(d >= 0.12) & (rng.random(G) < 0.08)] = 1
    return mask

def omega_coeffs(mask, lam, Q):
    """Taylor coefficients of Omega = exp(lam*(chi_F + i conj)), |Omega| = e^lam on F and 1 off F."""
    G = len(mask); J = [int(j) for j in np.nonzero(mask)[0]]; nu = arb(int(mask.sum())) / G
    root = [(acb(0, 1) * arb.pi() * arb(-2 * j) / G).exp() for j in range(G)]
    per = []                                              # sum over cells depends on m mod G only
    for m in range(G): per.append(sum((root[(m * j) % G] for j in J), acb(0)))
    s = [acb(0)] * (Q + 1); s[0] = acb(nu) * lam
    for m in range(1, Q + 1): s[m] = 2 * lam * per[m % G] * (1 - root[m % G]) / (acb(0, 2 * m) * arb.pi())
    ctx.cap = max(ctx.cap, Q + 1)
    e = acb_series(s, Q + 1).exp()
    return [e[i] for i in range(Q + 1)]

def f(x): return float(abs(x).mid())

def run(theta, Qseq, kind, s, seed, G=240, lmax=4, qmax=1300):
    rng = np.random.default_rng(seed); mask = make_F(G, kind, rng); nu = mask.mean()
    x = (np.arange(40 * G) + .5) / (40 * G); P = (1 - s * s) / np.abs(np.exp(2j * np.pi * x) - s) ** 2
    fine = np.repeat(mask, 40); eps = float((P * (1 - fine)).mean())
    r = 1
    while (theta - 1) * theta ** (r - 1) < 3: r += 1
    c = (theta - 1) * min(1, theta - 1); alpha = math.sqrt(1 - s * s) / 2
    R = 1
    while (theta - 1) * theta ** (R - 1) <= 1: R += 1
    print(f'theta={theta} set={kind} |F|={nu:.3f} (Corollary 5 needs > {R/(R+1):.3f}), s={s}, eps={eps:.4f}, r={r}, allowed eps <= {min(1/(2*(r+1)), c/2):.4f}')
    out = []
    for l in range(1, lmax + 1):
        ql = Qseq[l - 1]; ks = [q - ql for q in Qseq[l:] if q - ql <= qmax // 2]
        lam = ((c * ql - 1) * math.log(1 / s) - math.log(1 / alpha)) / eps     # log(1/rho_l)
        if lam <= 0 or len(ks) < 2: continue
        ctx.prec = int(1500 + 40 * lam)
        O = omega_coeffs(mask, arb(lam), 2 * ks[-1])
        z = arb(s); Oz = sum((O[q] * z ** q for q in range(len(O))), acb(0))
        Oz_exact = math.exp(lam * (1 - eps))                                  # |Omega(z_0)| = rho^{-(1-eps)} (tail of the series is negligible or not: reported)
        M = int(80 / math.log(1 / s)); d = [o / Oz for o in O]
        A2 = []; t = arb(0)
        for q in d: t += abs(q) ** 2; A2.append(t)
        A = lambda y: math.sqrt(float(A2[min(int(y), len(A2) - 1)].mid()))
        v = {-n: acb(z ** n) / Oz for n in range(0, M + 1)}
        n0 = math.sqrt(sum(f(a) ** 2 for a in v.values())); prod = n0; prev = 0; minA = 9e9
        for k in ks:
            p = k - prev - 1; minA = min(minA, A(p))
            Ri = sum((a * d[k - m] for m, a in v.items() if k - m < len(d)), acb(0))
            for j in range(p + 1): v[k - j] = -Ri * d[j].conjugate() / A2[p]
            prod *= (A(2 * k) + s ** k * math.exp(eps * lam)) / A(p); prev = k
        nv = math.sqrt(float(sum((abs(a) ** 2 for a in v.values()), arb(0)).mid()))
        coef = lambda n: sum((a * O[n - m] for m, a in v.items() if 0 <= n - m < len(O)), acb(0))
        e1 = max(f(coef(-n) - acb(z ** n)) for n in range(0, 6)); e2 = max(f(coef(k)) for k in ks)
        # duality on a grid, random h
        N = 1 << 14; tt = np.arange(N) / N; E = lambda n: np.exp(2j * np.pi * n * tt)
        cf = {**{-k: rng.normal() + 1j * rng.normal() for k in ks}, **{n: (rng.normal() + 1j * rng.normal()) / (1 + n) for n in range(0, 60)}}
        h = sum(a * E(n) for n, a in cf.items()); Bz = sum(a * s ** n for n, a in cf.items() if n >= 0)
        num = lambda q: complex(float(q.real.mid()), float(q.imag.mid()))
        vv = np.zeros(N, complex)
        for m, a in v.items(): vv[m % N] += num(a)
        vg = np.fft.ifft(vv) * N
        W = np.where(np.repeat(mask, 64)[(tt * 64 * G).astype(int)] == 1, math.exp(2 * lam), 1.0)
        rhs = math.sqrt(float((np.abs(h) ** 2 * W).mean())) * math.sqrt(float((np.abs(vg) ** 2).mean()))
        # exact value of int h u from coefficients of u
        ident = abs(sum(a * num(coef(-n)) for n, a in cf.items()) - Bz)
        ok = (e1 < 1e-12, e2 < 1e-25, nv <= prod * (1 + 1e-9), minA >= alpha * (1 - 1e-9), abs(Bz) <= rhs * (1 + 1e-6), ident < 1e-10)
        out.append((l, ql, len(ks), lam, nv, prod, math.sqrt(2) * nv / s ** ql, math.sqrt(2) * prod / s ** ql, ok))
        print(f'  l={l} q_l={ql} heads={len(ks)} log(1/rho)={lam:.2f}: ||v||={nv:.3e} <= product bound {prod:.3e}; sqrt2||v||/s^q_l = {math.sqrt(2)*nv/s**ql:.3e}; '
              f'min A(P_i)={minA:.3f} >= alpha={alpha:.3f}; |Omega(z0)| series/exact={f(Oz)/Oz_exact:.6f}; |B(z0)|/(dual bound)={abs(Bz)/rhs:.2e}; tests {"ok" if all(ok) else ok}', flush=True)
    return out

if __name__ == '__main__':
    pw = lambda t, n: [int(t ** j) for j in range(1, n)]
    run(3.0, [3 ** j for j in range(1, 8)], 'arc', 0.93, 1)
    run(3.0, [3 ** j for j in range(1, 8)], 'holes', 0.95, 2)
    run(2.4, [5, 13, 32, 77, 186, 447, 1074], 'holes', 0.95, 3)
    run(2.4, [5, 13, 32, 77, 186, 447, 1074], 'dust', 0.95, 4)
    run(2.0, [2 ** j for j in range(2, 11)], 'arc', 0.96, 5, lmax=6)
    run(2.0, [3, 7, 15, 31, 64, 129, 260, 521, 1044], 'dust', 0.96, 6, lmax=6)
