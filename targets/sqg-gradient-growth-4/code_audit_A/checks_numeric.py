# Curated by Paata Ivanisvili
# Numerical tests for the audit of proof_A.tex (N165, part 4). Evidence only. a = 3/4, lam_e = 5/4, torus 8 pi/3 x 4 pi, stream function -psi, psi ~ e = sin(ax) sin(y).
# (1) Lemma 5.2: for random theta' in the class X (many modes) compute d/dt <theta',S_1>, d/dt <theta',N_1> for the flow linearized at -lam_e e directly on the
#     grid, and compare with -<L theta', J(e,chi)>; then the quotient (d/dt sqrt P)/(a sqrt P) under the side condition E <= 0 (the lemma says <= 0.179).
# (2) Steady state (4.4) by a damped iteration in the class X (the symmetries are enforced in every step; without this, rounding errors in the mode
#     cos(ax) sin(y), a translate of e, are amplified and the iteration leaves X and ends at another steady state with |phi| of order 1; both runs are printed): residual, |phi|, psi^e/b, |nabla Psi|, mixed derivative on the grid lines, V(y)/(-a sin y), rates at the
#     hyperbolic points; the identity of Lemma 5.1(i) for random F; the measure of the L^1 distance of the datum in N_(s/5) (the analogue of erratum E1 of part 3).
# (3) Lemma 6.2: shortest time in which a particle gets from the height b above the jump to |x| <= 0.1 if the velocity may be changed by a field of size
#     <= b (one-parameter family of controls): a * time / log(1/b) should tend to 2 (two hyperbolic points).
# (4) Largest growth rate of the linearization J(e, L theta') in the class X (truncated), divided by a.
import numpy as np
rng = np.random.default_rng(11); a, le = .75, 1.25
nx, ny = 384, 576; Lx, Ly = 2 * np.pi / a, 4 * np.pi; x = np.arange(nx) * Lx / nx; y = np.arange(ny) * Ly / ny; X, Y = np.meshgrid(x, y, indexing='ij'); dA = Lx * Ly / nx / ny
kx = a * np.fft.fftfreq(nx, 1 / nx)[:, None]; ky = .5 * np.fft.rfftfreq(ny, 1 / ny)[None, :]; K = np.sqrt(kx**2 + ky**2); Ki = np.where(K > 0, 1 / np.where(K > 0, K, 1), 0)
F = np.fft.rfft2; I = lambda q: np.fft.irfft2(q, s=(nx, ny)); mul = lambda m, f: I(m * F(f)); dx = lambda f: mul(1j * kx, f); dy = lambda f: mul(1j * ky, f); J = lambda p, q: dx(p) * dy(q) - dy(p) * dx(q); ip = lambda f, g: (f * g).sum() * dA
e = np.sin(a * X) * np.sin(Y); s2 = lambda k: np.sin(k * Y / 2); ca = lambda j: np.cos(j * a * X); S1, N1 = s2(1), ca(1) * s2(1); A0 = Lx * Ly / 4; nu = 5 / np.sqrt(13) - 1
def rnd(m, low):
    f = 0 * X
    for _ in range(m):
        f = f + rng.normal() * (ca(rng.integers(0, 6)) * s2(2 * rng.integers(0, 5) + 1) if rng.random() < .5 else np.sin(rng.integers(1, 6) * a * X) * np.sin(rng.integers(1, 6) * Y)) * 10**rng.uniform(-1, 0)
    return f + low * (rng.normal() * S1 + rng.normal() * N1)
err, sup, err2 = 0, -9, 0
L = lambda f: f - le * mul(Ki, f)
for t in range(150):
    v = rnd(rng.integers(3, 14), 10**rng.uniform(-1, 1)); up = (-dy(mul(Ki, v)), dx(mul(Ki, v))); ub = (dy(e), -dx(e)); r = []
    for c in (S1, N1):
        d = ip(v, ub[0] * dx(c) + ub[1] * dy(c)) + ip(-le * e, up[0] * dx(c) + up[1] * dy(c)); err = max(err, abs(d + ip(L(v), J(e, c))) / (abs(d) + 1e-3)); r.append(d)
    q, n = ip(v, S1) / (2 * A0), ip(v, N1) / A0; P = 3 / nu * q * q + n * n; E = ip(L(v), v)
    c6 = [ip(v, s2(3)) / (2 * A0), ip(v, ca(1) * s2(3)) / A0, ip(v, ca(2) * s2(1)) / A0, ip(v, ca(2) * s2(3)) / A0]; lN, l1, l3 = 1 - np.sqrt(5) / 3, 1 - np.sqrt(10) / 4, 1 - 5 * np.sqrt(2) / 12
    Pd = 2 * (3 / nu * q * r[0] / (2 * A0) + n * r[1] / A0); Pf = -a / 4 * (3 * lN / nu * q * c6[1] + n * (c6[0] - l3 * c6[3] + 3 * l1 * c6[2])); err2 = max(err2, abs(Pd - Pf) / (P + sum(z * z for z in c6)))
    if E <= 0: sup = max(sup, (3 / nu * q * r[0] / (2 * A0) + n * r[1] / A0) / P / a)
# the extremal direction: maximize over the six coefficients with E = 0 by random search
best = -9; el = np.array([1 / 3, 1 - np.sqrt(5) / 3, 1 - np.sqrt(10) / 4, 1 - 5 * np.sqrt(2) / 12]); z = rng.normal(size=(2000000, 6)); q, n = z[:, 0], z[:, 1]; w = z[:, 2:]
P = 3 / nu * q**2 + n**2; Dp = (el * w**2).sum(1); w = w * np.sqrt(nu * P / Dp)[:, None]
rate = -(1 / 8) * (3 * el[1] / nu * q * w[:, 1] + n * (w[:, 0] - el[3] * w[:, 3] + 3 * el[2] * w[:, 2])) / P; best = rate.max()
print(f'(1) relative error of the formula for d/dt <theta\',chi>: {err:.1e}; error of the formula for P\' (six coefficients against the grid): {err2:.1e}; largest growth quotient/a: {sup:.4f} (random fields with E <= 0), {best:.5f} (six coefficients, E = 0); bound 0.179')
# (2)
sym = lambda f: (lambda h: .5 * (h + np.roll(h[::-1, (ny // 2 - np.arange(ny)) % ny], 1, axis=0)))(.5 * (f - f[:, (-np.arange(ny)) % ny]))
for s, b, proj in [(.015, .003, False), (.03, .006, True), (.015, .003, True), (.0075, .0015, True)]:
    f = lambda r: np.maximum(np.abs(r) - s, 0) * np.sign(r); g = lambda r: r - f(r); sig = np.sign(np.sin(Y / 2)) * (np.abs(np.sin(Y / 2)) > 1e-12); phi = 0 * X; e2 = ip(e, e); om = .5
    for it in range(400):
        gp = g(e + phi); mu = 1 / (1 - ip(gp, e) / e2); h = le * mu * (gp - ip(gp, e) / e2 * e) + b * sig; new = -mul(np.where(K > 0, 1 / np.where(np.abs(K - le * mu) > 1e-9, K - le * mu, 1e9), 0), h); new = new - ip(new, e) / e2 * e; new = sym(new) if proj else new
        d = np.abs(new - phi).max(); phi = phi + om * (new - phi)
        if d < 1e-11: break
    out_of_X = np.abs(phi - sym(phi)).max(); psi = e + phi; vs = mul(Ki, sig); Psi = psi + b * vs; res = np.sqrt(ip(mul(K, psi) - le * mu * f(psi) + b * sig, mul(K, psi) - le * mu * f(psi) + b * sig)); refl = lambda u: np.roll(u[::-1], 1, axis=0); pe, po = .5 * (psi + refl(psi)), .5 * (psi - refl(psi))
    mx = dx(dy(po)); m0 = mx[0] - a * np.cos(Y[0]); i2 = nx // 2; m1 = mx[i2] + a * np.cos(Y[0]); m2 = mx[:, 0] - a * np.cos(a * x); m3 = mx[:, ny // 4] + a * np.cos(a * x); V = -dx(po)[0]; w = (Y[0] > .05) & (Y[0] < np.pi - .05); rt = V[w] / (-np.sin(Y[0][w]))
    Tb = -mul(K, psi); idn = 0
    AA = lambda G: (s * np.abs(G - b * sig) + (G - b * sig)**2 / (2 * le * mu)).sum() * dA - .5 * ip(G, mul(Ki, G)); Tc = b * sig - le * mu * f(psi); QQ = lambda h: ip(h, h) / (2 * le * mu) - .5 * ip(h, mul(Ki, h))
    for _ in range(5):
        G = Tc + rnd(6, 1) * 10**rng.uniform(-2, 0); l = AA(G) - AA(Tc); rr = (s * np.abs(G - b * sig) + g(psi) * (G - b * sig)).sum() * dA + QQ(G - Tc); idn = max(idn, abs(l - rr) / (abs(l) + abs(rr)))
    print(f'(2) s={s}, b={b}, symmetries enforced: {proj}; distance of phi from X: {out_of_X:.1e}; {it} iterations, last change {d:.1e}, residual (L2) {res:.1e}, mu={mu:.4f}, |phi|={np.abs(phi).max():.4f}, max|psi^e|/b={np.abs(pe).max()/b:.2f}, max|grad Psi|={np.sqrt(dx(Psi)**2+dy(Psi)**2).max():.3f}')
    print(f'    mixed derivative minus that of e on x=0, x=pi/a, y=0, y=pi: {np.abs(m0).max():.3f}, {np.abs(m1).max():.3f}, {np.abs(m2).max():.3f}, {np.abs(m3).max():.3f}; V/(-sin y) in [{rt.min():.3f},{rt.max():.3f}]; identity 5.1(i) error {idn:.1e}')
    k0 = [np.minimum(1, np.abs(np.sin(Y / 2)) / h0) * sig for h0 in (.1, .03)]; print('    int over N_(s/5) of |Theta_0 - b sigma|/b for front widths 0.2, 0.06:', ', '.join(f'{(np.abs(Tc + b * (qq - sig) - b * sig) * (np.abs(psi) < s / 5)).sum() * dA / b:.3f}' for qq in k0))
# (3)
out = []
for b in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
    Lb = np.log(1 / b); eta = b; best = 1e9
    for frac in np.linspace(.05, 1, 40):                     # the control pushes in the unstable directions; its direction is optimized over a family
        p = np.array([np.pi / a, b]); t = 0; dt = 2e-3
        while p[0] > .1 and t < 200:
            v = np.array([np.sin(a * p[0]) * np.cos(p[1]), -a * np.cos(a * p[0]) * np.sin(p[1])]); c = np.array([-frac, np.sqrt(1 - frac**2 + 1e-15)]) if p[1] < np.pi - 1e-2 else np.array([-1., 0.]); p = p + dt * (v + eta * c); p[1] = min(p[1], np.pi); t += dt
        best = min(best, t)
    out.append((b, a * best / Lb))
print('(3) b, a*time/log(1/b):', '; '.join(f'{b:.0e}: {r:.3f}' for b, r in out))
# (4)
for JJ, KK in [(6, 12), (10, 20), (14, 28)]:
    idx = {}
    for j in range(0, JJ + 1):
        for k in range(1, 2 * KK + 1):
            if k % 2 == 1: idx[('c', j, k)] = len(idx)
            elif j >= 1: idx[('s', j, k)] = len(idx)
    n = len(idx); M = np.zeros((n, n)); fr = lambda m: np.sqrt(9 * m[1]**2 + 4 * m[2]**2) / 4
    nxs, nys = 4 * (JJ + 2), 4 * (KK + 2) * 2; xs = np.arange(nxs) * Lx / nxs; ys = np.arange(nys) * Ly / nys
    cx, sx = np.array([np.cos(j * a * xs) for j in range(JJ + 1)]), np.array([np.sin(j * a * xs) for j in range(JJ + 1)]); sy, cy = np.array([np.sin(k * ys / 2) for k in range(2 * KK + 1)]), np.array([np.cos(k * ys / 2) for k in range(2 * KK + 1)])
    ex, ey = a * np.outer(np.cos(a * xs), np.sin(ys)), np.outer(np.sin(a * xs), np.cos(ys))
    for m, c in idx.items():
        ty, j, k = m; l = 1 - le / fr(m); px, qx = (-j * a * sx[j], cx[j]) if ty == 'c' else (j * a * cx[j], sx[j]); R = l * (ex * np.outer(qx, k / 2 * cy[k]) - ey * np.outer(px, sy[k])); C1, S_ = cx @ R @ sy.T, sx @ R @ sy.T
        for mm, r in idx.items(): M[r, c] = (C1 if mm[0] == 'c' else S_)[mm[1], mm[2]] * 4 / (nxs * nys) * (.5 if mm[1] == 0 else 1)
    print(f'(4) truncation {JJ} x {KK}: largest real part / a = {np.linalg.eigvals(M).real.max() / a:.4f}')
