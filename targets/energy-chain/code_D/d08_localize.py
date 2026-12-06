"""D08: (a) F(t) in log space; (b) localization of the top eigenvector under random perturbations;
(c) perturbations restricted to the window x <= xs (relative) plus log-scale perturbations u -> u^(1+eta) beyond xs.
"""
import numpy as np
import d06_zq as Z

wt = np.load("d06_best.npy")
vals, k1, k2, q = wt[:16], wt[16], wt[17], wt[18]
U, h, k = Z.U, Z.h, Z.k

print("(a) F(t) = sqrt(sum_{j>=1} rho_j Z_j^2), sites with u,w > 1e-150; contributions by region")
W2 = U[k:, 1:] ** 2
U2 = U[:-k, :-1] ** 2
Zs = np.cumsum((W2 - U2)[:, ::-1], axis=1)[:, ::-1]
for t in [5, 8, 10, 12, 15, 20, 25, 30, 35, 39.5]:
    n = int(round(t / h))
    u = U[n, :-1]; w = U[n + k, 1:]
    J = np.where((u > 1e-150) & (w > 1e-150))[0].max()
    j = np.arange(1, J + 1)
    x = j - 2 * t
    phi, _ = Z.phi_eval(x, vals, k1, k2)
    a = u[1:J + 1] + w[1:J + 1]
    zz = Zs[n, 1:J + 1]
    with np.errstate(divide="ignore"):
        lt = phi - q * np.log(a) + 2 * np.log(np.abs(zz))
    terms = np.exp(lt)
    F = np.sqrt(terms.sum())
    back = np.sqrt(terms[x < -10].sum()); mid = np.sqrt(terms[(x >= -10) & (x <= 2)].sum())
    tip = np.sqrt(terms[x > 2].sum())
    print(f"   t={t:5.1f}: F={F:.3e} (x<-10: {back:.2e}, [-10,2]: {mid:.2e}, x>2: {tip:.2e})  "
          f"max|w^2-u^2|={np.abs(W2[n, :J] - U2[n, :J]).max():.2e}")

rng = np.random.default_rng(2)


def state(n, d=0):
    return U[n, :-1].copy(), U[n + k + d, 1:].copy(), U[n + k + d, 0] ** 2


def top(u, w, g, t):
    P = Z.prep_state(u, w, g, t, 1e-250)
    ev, vec = Z.maxeig(P, vals, k1, k2, q)
    return ev, P["x"][np.argmax(np.abs(vec))], P["x"]


print("(b) localization of the top eigenvector under iid relative perturbations (eps=0.05)")
locs = []
for n in range(3000, 3050, 5):
    u0, w0, g0 = state(n)
    for _ in range(20):
        u = u0 * (1 + 0.05 * rng.uniform(-1, 1, u0.size)); w = w0 * (1 + 0.05 * rng.uniform(-1, 1, w0.size))
        ev, xl, _ = top(u, w, g0, n * h)
        if ev > -0.05:
            locs.append(round(xl))
print("   x-locations of bad eigenvectors (counts):", {v: locs.count(v) for v in sorted(set(locs))})

print("(c) relative perturbations only for x <= xs, log-scale u -> u^(1+eta) for x > xs")
for xs in [-2.0, 0.0, 1.0, 2.0]:
    for eps in [0.03, 0.05, 0.1]:
        for eta in [0.0, 0.01, 0.03]:
            worst = -np.inf
            for n in range(3000, 3050, 5):
                u0, w0, g0 = state(n)
                xu = np.arange(u0.size) - 2 * n * h
                xw = xu
                for _ in range(15):
                    ru = np.where(xu <= xs, 1 + eps * rng.uniform(-1, 1, u0.size), 1.0)
                    rw = np.where(xw <= xs, 1 + eps * rng.uniform(-1, 1, w0.size), 1.0)
                    pu = np.where(xu > xs, 1 + eta * rng.uniform(-1, 1, u0.size), 1.0)
                    pw = np.where(xw > xs, 1 + eta * rng.uniform(-1, 1, w0.size), 1.0)
                    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
                        u = np.where(u0 > 0, (u0 * ru) ** pu, 0.0)
                        w = np.where(w0 > 0, (w0 * rw) ** pw, 0.0)
                    ev, _, _ = top(u, w, g0, n * h)
                    worst = max(worst, ev)
            print(f"   xs={xs:+.0f} eps={eps:.2f} eta={eta:.2f}: worst {worst: .4f}")
