"""Curated by Paata Ivanisvili
Test of (3.1) and of the step before (3.4) of blind_reconstruction_A4.md for arbitrary convex bodies of revolution (evidence only), r = rho^(n-1)/mean:
   1-e^{-delta} <= <grad psi, grad phi>,      int r|grad phi|^2 <= int r<grad psi,grad phi> + (n-1) int delta r + n int delta r |grad phi|^2.
Meridians: |x|^p+|z/c|^p <= 1 (p near 1: vertices and flat parts; p large: cylinders) and intersections of two of them (corners)."""
import numpy as np
rng = np.random.default_rng(7); N = 2400; t = (np.arange(N)+.5)*np.pi/2/N
def lp(p, c):
    s, z = np.sin(t), np.cos(t)/c; g = s**p+z**p; return -np.log(g)/p, -(s**(p-1)*np.cos(t)-z**(p-1)*np.sin(t)/c)/g
worst = [9, 9]; ex = 9; cnt = 0
for n in (3, 4, 5, 8):
    w = np.sin(t)**(n-2); w /= w.sum(); out = []
    for _ in range(40):
        p0, c0 = rng.choice([1.02, 1.2, 1.7, 2.3, 4.0, 12.0]), np.exp(rng.normal()*0.4); ph, dph = lp(p0, c0); kind = 'single'
        if rng.random() < .5:
            b = lp(rng.choice([1.2, 2.0, 6.0]), np.exp(rng.normal()*0.3)); sh = rng.normal()*0.05; i = b[0]+sh < ph; ph, dph = np.where(i, b[0]+sh, ph), np.where(i, b[1], dph); kind = 'intersection'
        rho = np.exp(ph); T = np.r_[-t[::-1], t, np.pi-t[::-1]]; RR = np.r_[rho[::-1], rho, rho[::-1]]; h = np.empty(N); dps = np.empty(N)
        for a in range(0, N, 500): V = RR[None]*np.cos(t[a:a+500, None]-T[None]); j = V.argmax(1); h[a:a+500] = V.max(1); dps[a:a+500] = np.tan(T[j]-t[a:a+500])
        dl = np.maximum(np.log(h)-ph, 0); r = np.exp((n-1)*ph); r /= (w*r).sum(); m = lambda f: (w*f).sum()
        lhs = m(r*dph**2); rhs = m(r*dps*dph)+(n-1)*m(dl*r)+n*m(dl*r*dph**2); out.append(rhs/lhs); gap = dps*dph-(1-np.exp(-dl)); j = gap.argmin(); cnt += 1
        if gap[j] < worst[0]: worst = [gap[j], f'n={n}, {kind}, p={p0}, c={c0:.3f}, direction {t[j]:.4f}, |grad phi|={abs(dph[j]):.3f}, |grad psi|={abs(dps[j]):.3f}, delta={dl[j]:.2e}']
    print(f"n={n}: 40 bodies, right side/left side of the integral inequality between {min(out):.3f} and {max(out):.3f}", flush=True)
print(f"(3.1): smallest value of <grad psi,grad phi>-(1-e^-delta) over {cnt} bodies and {N} directions: {worst[0]:.1e} (grid step {np.pi/2/N:.1e}); there: {worst[1]}")
