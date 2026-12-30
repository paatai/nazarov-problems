# Curated by Paata Ivanisvili
# Theorem G, Steps 4 and 5 in the critical regime: a has spectrum close to +-1, e' != 0, kappa not small.
# Test: ||r(a +- t d)|| <= 1 and  [avg psi f(r(a+-td)) - psi f(ra)] <= t^2 (2/kappa^2 + 4(1+K)/kappa),  K^2 := psi(f'(a)^2), 0 < t <= kappa/4;
# also the corner bound e R_lambda e <= (2/kappa) e and int (1-lambda x)^{-2} dmu <= 1 + |f'(x)|.
import sys
import numpy as np
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
f = lambda t: 1 - np.sqrt(np.maximum(1 - t * t, 0))
def fun(a, g):
    w, v = np.linalg.eigh(a); return (v * g(w)) @ v.conj().T
H = lambda x: (x + x.conj().T) / 2
mxnorm = 0; mxratio = -9; mxcorner = 0; neprime = 0; T = 60000; pos = 0
for it in range(T):
    n = int(rng.integers(2, 6)); cplx = rng.random() < .5
    kap = 10 ** rng.uniform(-3, np.log10(.25)); t = kap / 4 * (1 if rng.random() < .5 else rng.random())
    w = np.where(rng.random(n) < .5, 1 - kap * 10 ** rng.uniform(-6, .5, n), rng.uniform(-1, 1, n)) * rng.choice([-1, 1], n); w = np.clip(w, -1 + 1e-13, 1 - 1e-13)
    # state psi = tr(rho .), rho random with small mass where |a| is close to 1 (as Step 2 forces), written in the eigenbasis of a
    G = rng.normal(size=(n, n)) + (1j * rng.normal(size=(n, n)) if cplx else 0)
    D = np.diag((1 - np.abs(w)) ** (rng.uniform(.3, .8)) if rng.random() < .7 else np.ones(n)); G = D @ G
    if rng.random() < .5: G = G[:, :1]
    rho = G @ G.conj().T; rho /= np.trace(rho).real
    K = np.sqrt(np.sum(np.diag(rho).real * w ** 2 / (1 - w ** 2)))
    A = np.diag(w)
    g = rng.normal(size=(n, n)) + (1j * rng.normal(size=(n, n)) if cplx else 0); d0 = H(g)
    if rng.random() < .6: d0 = fun(d0, np.sign)
    else: d0 = d0 / np.linalg.norm(d0, 2)
    e = np.diag((np.abs(w) <= 1 - kap).astype(float)); ep = np.eye(n) - e
    if e.trace() == 0: continue
    neprime += ep.trace() > 0
    d = d0 - ep @ d0 @ ep; r = 1 / (1 + 8 * t * t / kap)
    p, m = r * (A + t * d), r * (A - t * d)
    mxnorm = max(mxnorm, np.linalg.norm(p, 2), np.linalg.norm(m, 2))
    lhs = np.trace(rho @ (fun(p, f) + fun(m, f))).real / 2 - np.sum(np.diag(rho).real * f(r * w))
    rhs = t * t * (2 / kap ** 2 + 4 * (1 + K) / kap); pos += lhs > 0
    mxratio = max(mxratio, lhs / rhs)
    if it % 10 == 0:
        lam = rng.choice([-1, 1]) * (1 - 10 ** rng.uniform(-8, 0)); I = np.eye(n)
        R = (np.linalg.inv(I - lam * p) + np.linalg.inv(I - lam * m)) / 2
        mxcorner = max(mxcorner, np.linalg.eigvalsh(H(e @ R @ e)).max() * kap / 2)
x = np.linspace(-.999999, .999999, 200001); u = np.sqrt(1 - x * x)
print('tests', T, 'with e\' != 0:', neprime, 'positive second difference:', pos)
print('max ||r(a+-td)|| =', mxnorm, '(<= 1)')
print('max of second difference / bound =', mxratio, '(<= 1)')
print('max of ||e R_lambda e|| * kappa/2 =', mxcorner, '(<= 1)')
print('max of int(1-lx)^-2 dmu - 1 - |f\'(x)| =', np.max(1 / (u * (1 + u)) - 1 - np.abs(x) / u), '(<= 0)')
# quadrature check of (G0)
lam = np.cos((np.arange(1, 40001) - .5) * np.pi / 40000); wq = np.pi / 40000 * (1 - lam ** 2) / np.pi
for t0 in (0., .3, -.9, .99):
    print('t=%.2f  int(1-lt)^-1 = %.10f  f/t^2 = %.10f   int(1-lt)^-2 = %.8f  g(1-t^2)^(-1/2) = %.8f' % (t0, np.sum(wq / (1 - lam * t0)), .5 if t0 == 0 else f(t0) / t0 ** 2, np.sum(wq / (1 - lam * t0) ** 2), (.5 if t0 == 0 else f(t0) / t0 ** 2) / np.sqrt(1 - t0 ** 2)))
