# Curated by Paata Ivanisvili
# Test 2: Claims A, D and Proposition II.9, with the minimizer from krein_min.py.
#  (1) rho_s from the linear system sum_i rho_i c_{i+j}=nu_j, j=0..d; then rho_s>=0 on R and the root equations (9.2).
#  (2) e(w)=t(w)+V(s')-V(s): e>=0, g(s')<=96 e, and the quotients of (ii),(iii).
#  (3) for A(2)A(-2)!=0: Psi_A against brute force minimization of sum t(w_n) over a long tail.
import numpy as np
from scipy.optimize import minimize
from krein_min import *
rng = np.random.default_rng(11)
weights = {'x^2': [0, 0], '(x-1)^2': [1, 1], '(x-1)^4': [1] * 4, 'x^4': [0] * 4, 'x^2(x-1)^2': [0, 0, 1, 1],
           '(2-x)^2': [2, 2], '(2-x)^4': [2] * 4, '(4-x^2)^2': [2, 2, -2, -2], '(2-x)^2 x^4': [2, 2, 0, 0, 0, 0]}
def rand_state(k, eps):
    return eps * rng.uniform(-1, 1, k), 1 + 0.5 * eps * rng.uniform(-1, 1, k)
for name, z in weights.items():
    W = Weight(z); k = W.k; d = W.d
    mm = max(z.count(v) for v in z)
    for eps in ((0.2, 0.05, 0.0125) if mm == 2 else (0.02, 0.005, 0.00125)):
        skipped = 0
        r_ii, r_iii, r_i, r_e, r_root, r_rho, nev, minrho = [], [], [], [], [], [], 0, []
        for trial in range(12):
            q, p = rand_state(k, eps)
            o = minimizer(W, q, p)
            if o.res > 1e-9:
                skipped += 1
                continue
            # (1)
            big = evalP(W, o.P, 2 * d + 1)
            c = moments_from_chi(big.chi)
            H = np.array([[c[i + j] for i in range(d + 1)] for j in range(d + 1)])
            rho = np.linalg.solve(H, W.nu[:d + 1])
            xx = np.linspace(-6, 6, 24001)
            minrho.append(np.min(Pl.polyval(xx, rho) / (1 + xx ** 2) ** k))
            # (9.2): roots in the upper half plane
            rt = Pl.polyroots(rho)
            Ls = lambda h: sum(hc * c[i] for i, hc in enumerate(h))
            r_rho.append(abs(Ls(rho) - W.nubar))
            for l in rt:
                if l.imag > 1e-4:
                    quo = -Pl.polydiv(rho.astype(complex), [-l, 1])[0]      # rho/(l-x)
                    zeta = (l - np.sqrt(l - 2) * np.sqrt(l + 2)) / 2
                    if abs(zeta) > 1: zeta = 1 / zeta
                    K = 0.5 * (Pl.polyval(l, W.dPhi) - W.Aval(np.array([l]))[0] * (1 / zeta - zeta))
                    r_root.append(abs(Ls(quo) - K))
            nev += len(o.intervals) > 0
            # (2)
            for sc in (1.0, 0.1):
                y = o.Psi + sc * eps * rng.uniform(-1, 1, 2)
                qw = np.append(q, y[0]); pw = np.append(p, y[1])
                o1 = minimizer(W, qw[1:], pw[1:])
                if o1.res > 1e-9:
                    skipped += 1
                    continue
                e = t_window(W, qw, pw) + o1.V - o.V
                dist2 = np.sum((y - o.Psi) ** 2)
                r_e.append(e)
                r_i.append(o1.g / e if e > 1e-13 else 0)
                r_ii.append(dist2 / (e + o.g)); r_iii.append((e - o.g) / dist2)
        print(f"{name:12s} eps={eps:7.4f} min e={min(r_e):.2e} max g(s')/e={max(r_i):.3f} (ii) max={max(r_ii):.3f} "
              f"(iii) max={max(r_iii):.3f} #g>0:{nev}/12 L(rho)-nu={max(r_rho):.1e} root eq={max(r_root) if r_root else 0:.1e} min rho={min(minrho):.1e} skipped={skipped}", flush=True)
print()
print('(3) brute force')
for name in ('x^2', '(x-1)^2', '(x-1)^4', 'x^4', 'x^2(x-1)^2'):
    W = Weight(weights[name]); k = W.k
    q, p = rand_state(k, 0.15)
    o = minimizer(W, q, p)
    M = 45
    def energy(v):
        qq = np.concatenate([q, v[:M]]); pp = np.concatenate([p, 1 + v[M:]])
        return Lambda_halfline(W, qq, pp)
    # start from zero, analytic gradient replaced by finite differences of local terms
    def grad(v):
        g = np.zeros(2 * M); h = 1e-6
        qq = np.concatenate([q, v[:M], np.zeros(k + 4)]); pp = np.concatenate([p, 1 + v[M:], np.ones(k + 4)])
        for i in range(2 * M):
            idx = k + (i % M)
            arr = qq if i < M else pp
            lo = max(0, idx - k - 1)
            old = arr[idx]
            vals = []
            for s in (1, -1):
                arr[idx] = old + s * h
                vals.append(sum(t_window(W, qq[n:n + k + 2], pp[n:n + k + 2]) for n in range(lo, idx + 1)))
            arr[idx] = old
            g[i] = (vals[0] - vals[1]) / (2 * h)
        return g
    r = minimize(energy, np.zeros(2 * M), jac=grad, method='BFGS', options={'maxiter': 400, 'gtol': 1e-9})
    print(f"{name:12s} Psi(Krein)={o.Psi} brute force={r.x[0]:.6f},{1+r.x[M]:.6f}  V={o.V:.8f} energy={r.fun:.8f}")
