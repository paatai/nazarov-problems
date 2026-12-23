# Curated by Paata Ivanisvili
# Paper audit 2, bm-common-approach: the points that are new in draft 1.
# (1) Lemma 10.1, (10.1) and (10.2), and the bound of Lemma 10.2 with the measure of its proof, on f(z) = c prod_j (1-z/z_j) * prod sinc-type factors,
#     spectrum in [0,sigma], |f| <= 1, random real and complex zeros (some of them very close to the line);
# (2) (11.1): log+|F(x)| <= P_h*log+|F|(x) + A0 h for F(z) = polynomial * cos(A z), type A <= A0;
# (3) Section 12: 1/6 - 2 pi e/240 >= 1/12;  (1+eps)/20 <= 1/12;  N_j <= sigma L_j/3 for L_j >= 20/sigma.
import numpy as np
rng = np.random.default_rng(5); print('Curated by Paata Ivanisvili\n')
worst = [-1e9]*3
for trial in range(60):
    m = int(rng.integers(6, 12)); sig = rng.uniform(.3, 2.); a = np.pi*sig/m; nz = int(rng.integers(1, m-2))       # sinc(a z)^m * polynomial of degree nz <= m-3
    zr = rng.normal(size=nz)*6+1j*rng.choice([0, 1e-3, .1, 1., 3.], nz)*rng.choice([-1, 1], nz); shift = rng.uniform(-4, 4)
    kk = np.concatenate([np.arange(-400, 0), np.arange(1, 401)]); zeros = np.concatenate([zr, np.repeat(shift+np.pi*kk/a, m)])
    F = lambda z: np.where(np.abs(z-shift) < 1e-9, 1, np.sin(a*(z-shift+1e-13))/(a*(z-shift+1e-13)))**m*np.prod([z-w for w in zr], 0)
    X = np.linspace(-60, 60, 240001); c = np.abs(F(X)).max()*1.0001; u = lambda x: -np.log(np.abs(F(np.asarray(x, float)))/c+1e-300)
    for _ in range(40):
        x = rng.uniform(-15, 15); r = np.exp(rng.uniform(np.log(.05), np.log(20))); xp = x+rng.uniform(-r, r)
        d = np.abs(zeros-x); lhs = np.sum(np.log(r/d[d < r])); worst[0] = max(worst[0], lhs-(2*sig*r+u(x)))
        rhs = 9*np.pi*sig*r+3*u(xp)+np.sum(np.log(2*r/d[d < 2*r])); worst[1] = max(worst[1], u(x)-rhs)
        I = np.linspace(x-r/2, x+r/2, 2001); U = u(I); am = U.mean(); xx = I[np.argmin(np.abs(U-min(am, U.max())))]; xx = I[U <= am][0]
        N = zeros[np.abs(zeros-xx) < 3*r]; t = np.clip(N.real, x-r/2, x+r/2); V = 9*np.pi*sig*r+3*am+np.sum(np.log(4*r/np.maximum(np.abs(I[:, None]-t[None]), 1e-15)), 1) if len(N) else 9*np.pi*sig*r+3*am+0*I
        worst[2] = max(worst[2], (U-V).max(), len(N)*np.log(2)-(12*sig*r+am))
print('(10.1), (10.2), Lemma 10.2: largest value of left side minus right side: %.3g, %.3g, %.3g (must be <= 0; 2400 random cases)' % tuple(w-0. for w in worst))
T = np.tan(np.linspace(-np.pi/2, np.pi/2, 400002)[1:-1]); w11 = -1e9
for trial in range(12):
    A = rng.uniform(.2, 2.); co = rng.normal(size=5)*3; F = lambda x: np.polyval(co, x)*np.cos(A*x)
    for h in (.05, .4, 2., 9.):
        for x in rng.uniform(-20, 20, 12): w11 = max(w11, np.log(max(1, abs(F(x))))-np.mean(np.log(np.maximum(1, np.abs(F(x+h*T)))))-A*h)
print('(11.1): largest value of left side minus right side: %.3g (must be <= 0)' % w11)
print('Section 12: 1/6-2 pi e/240-1/12 = %.4f, 1/12-(1+1/960)/20 = %.4f, 1/3-1/6-1/20 = %.4f (all must be >= 0)' % (1/6-2*np.pi*np.e/240-1/12, 1/12-(1+1/960)/20, 1/3-1/6-1/20))
