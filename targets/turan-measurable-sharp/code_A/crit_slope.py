# Curated by Paata Ivanisvili
# At critical points of K_{Lambda,E}(0,0) (jointly in Lambda and E, |E| = delta, E in [0,1]) print the slope  rho = -Re p'(0)/(n-1)  (p(0)=1),
# the ratio  max_E|p|^2 / mean_E|p|^2  (identity: = 1 + 2(n-1) rho), and the numbers x_j = c_j int_E t e^{i l_j t} conj(p) dt / int_E|p|^2 (real).
import sys, numpy as np
sys.argv = ['x'] + sys.argv[1:4] + ['1', '0'] + sys.argv[4:]
src = open('joint_X.py').read().split("if __name__ == '__main__':")[0]; exec(src)
def report(z, name):
    o = minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxiter=600, maxfun=900, ftol=1e-15, gtol=1e-11)); v, g, c, a, b = fg(o.x)
    lam = o.x[:n]; cc = np.array([complex(float(x.real), float(x.imag)) for x in c])
    dp = sum((c[j] * I * arb(float(lam[j])) for j in range(n)), acb(0)); rho = -float(dp.real) / (n - 1)
    L = [arb(float(x)) for x in lam]
    # x_j via T matrix
    kap = float((-arb(-v * 2 * (n - 1) + ref)).exp()); X = []
    for j in range(n):
        s = acb(0)
        for k in range(n):
            mu = L[j] - L[k]
            t = acb(0)
            for i in range(m):
                A, B = arb(float(a[i])), arb(float(b[i]))
                if abs(float(mu)) < 1e-9: t += (B * B - A * A) / 2
                else:
                    im = I * mu; eb = (im * B).exp(); ea = (im * A).exp(); t += (B * eb - A * ea) / im - (eb - ea) / (im * im)
            s += t * c[k].conjugate()
        s = s * c[j]; X.append(complex(float(s.real), float(s.imag)) / kap)
    X = np.array(X); pe = [float(abs(sum((c[j] * (I * L[j] * arb(float(e))).exp() for j in range(n)), acb(0))) ** 2) * delta / kap for e in np.concatenate([a, b])]
    print(name, 'value %.4f' % (-v), 'grad %.1e' % np.abs(g).max(), 'lam', np.round(np.sort(lam) - lam.min(), 2), 'E', [(round(x, 3), round(y, 3)) for x, y in zip(a, b)])
    print('    rho = %.4f' % rho, ' m*delta/kappa at the edges:', np.round(pe, 3), ' 2N+1 =', 2 * n - 1, ' x_j', np.round(X.real, 3), 'max|Im x_j| %.1e' % np.abs(X.imag).max(), 'log10|c_j|', np.round(np.log10(np.abs(cc)), 1)); sys.stdout.flush()
N = n - 1; rng = np.random.default_rng(3)
for name, lam in (('coalesced', rng.normal(size=n) * 0.3), ('two clusters', np.where(np.arange(n) < n // 2, 0.0, 18.0) + rng.normal(size=n) * 0.2), ('progression', np.arange(n) * 10.0),
                  ('cluster+1', np.where(np.arange(n) < n - 1, 0.0, 60.0) + rng.normal(size=n) * 0.2), ('three clusters', np.array([0, 15.0, 30.0])[np.arange(n) * 3 // n] + rng.normal(size=n) * 0.2)):
    best = None
    for s in range(3):
        z = np.concatenate([lam, rng.normal(size=2 * m) * 0.5])
        o = minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxiter=200, maxfun=300))
        if best is None or o.fun < best.fun: best = o
    report(best.x, name)
