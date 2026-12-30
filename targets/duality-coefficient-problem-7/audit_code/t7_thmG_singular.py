# Curated by Paata Ivanisvili
# Theorem G for a nearly singular state on M_2: rho = diag(1-del, del) (rotated or not); the maximiser a has an eigenvalue closer to 1 than kappa (e' != 0).
# U is computed by smooth maximisation over a (interior maximum because rho is faithful), in the parametrisation a = V diag(tanh x) V^*, 4 real parameters, high accuracy.
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5)
P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])]
def val_grad(q, Y, rho):
    # a = q0 + q1..3 . sigma ; eigenvalues q0 +- |q|;  maximise tr(Ya) + tr(rho (1-a^2)^{1/2}) - 1
    r = np.linalg.norm(q[1:]); l = np.array([q[0] + r, q[0] - r])
    if np.max(np.abs(l)) >= 1: return np.inf
    g = np.sqrt((1 - l) * (1 + l)); n = q[1:] / r if r > 0 else np.zeros(3)
    y = np.array([np.trace(Y @ p).real for p in P]); t = np.array([np.trace(rho @ p).real for p in P])
    return -(y @ q + (g[0] + g[1]) / 2 * t[0] + (g[0] - g[1]) / 2 * (t[1:] @ n) - 1)
def U(Y, rho):
    best = np.inf; arg = None
    for s in range(2):
        q0 = np.zeros(4) if s == 0 else rng.normal(size=4) * .2
        r = minimize(val_grad, q0 + 1e-3, args=(Y, rho), method='Nelder-Mead', options=dict(maxiter=20000, maxfev=20000, xatol=1e-13, fatol=1e-15, adaptive=True))
        r = minimize(val_grad, r.x, args=(Y, rho), method='Nelder-Mead', options=dict(maxiter=20000, maxfev=20000, xatol=1e-14, fatol=1e-16))
        if r.fun < best: best, arg = r.fun, r.x
    return -best, arg
worst = 9
for de in (1e-3, 1e-4, 1e-5, 1e-6):
    rho = np.diag([1 - de, de]); rr = np.sqrt(rho); E = [np.array([[0, 0], [0, 1.]]), np.array([[1., 0], [0, 0]]), np.array([[0, 1.], [0, 0]]), np.array([[0, 0], [1., 0]])]
    Ys = [(rr @ h.T + (rr @ h.T).T) / 2 for h in E]           # y_j(b) = Re tr(b rho^{1/2} h_j^*): (G1) with K = 1
    for s in ([.99, .1, 0, 0], [.97, .1, .02, .2]):
        s = np.array(s) / np.linalg.norm(s); Y = sum(a * b for a, b in zip(s, Ys)); U0, q = U(Y, rho)
        r = np.linalg.norm(q[1:]); top = max(abs(q[0] + r), abs(q[0] - r))
        for j in (1, 3):
            nj = np.abs(np.linalg.eigvalsh(Ys[j])).sum(); c = min(1, nj); kap = c * c / 256
            gains = [((U(Y + t * Ys[j], rho)[0] + U(Y - t * Ys[j], rho)[0]) / 2 - U0) / t ** 2 for t in (1., .3, .1)]
            worst = min(worst, min(gains) / c ** 2)
            print(f'delta={de:.0e} s={np.round(s,2)} j={j} ||y_j||={nj:.3f} 1-||a||={1-top:.2e} kappa={kap:.1e} e-prime nonzero={1-top<kap} gain/tau^2 for tau=1,0.3,0.1: {np.round(gains,4)}', flush=True)
print('smallest gain/(tau c)^2 =', worst, '; claimed kappa^2/256 = about', (1 / 256) ** 2 / 256)
