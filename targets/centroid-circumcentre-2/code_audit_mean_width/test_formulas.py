# Floating point tests of the formulas used in prove_width.py and prove_poly.py against the definitions (evidence only).
import numpy as np, math
from flint import arb
import prove_width as W, prove_poly as Q
rng = np.random.default_rng(3)
RHO, SIG, S = .9, 1.25, .95
def phi_def(d, bp):
    k = 1+1/d; a2 = bp/(1-SIG/d); w1 = lambda a, b: (1/a+1/b)*(bp+k*b); L = SIG-1/SIG
    gp0 = lambda a: np.where(a <= S, 2+bp*(1/a-1/S)+k*RHO*np.log(S/a), 2-bp*(1/S-1/a)-k*SIG*np.log(a/S)); gp = lambda a: np.where(a <= a2, gp0(a), gp0(np.float64(a2))-L*np.log(a/a2))
    g1 = w1(S, RHO*S)-2; g2 = w1(S, SIG*S)-2; gm2 = lambda b: g2+bp*(1/b-1/(SIG*S))+k*SIG*np.log(b/(SIG*S)); b3 = SIG*a2
    gm = lambda b: np.where(b < RHO*S, g1+bp*(1/b-1/(RHO*S))-k*RHO*np.log(RHO*S/b), np.where(b <= SIG*S, w1(S, b)-2, np.where(b <= b3, gm2(b), gm2(np.float64(b3))+L*np.log(b/b3))))
    return (lambda m: np.where(m > 0, np.abs(m)*gp(np.abs(m)), np.abs(m)*gm(np.abs(m)))), gp, gm
def phi_sharp(d, r):
    bp = (d-1)*r/d
    def f(m): b = np.abs(m); ka = bp+b/d; return np.where(m >= 0, 2*b+np.maximum(bp-b, 0), 2*b+np.where(b <= r, (ka-b)**2/ka, 0))
    return f
if __name__ == '__main__':
    M = 2000000; t = (np.arange(M)+.5)/M*np.pi-np.pi/2; worst = dict(sec=0, J=0, ineq1=9, ineq2=9, Lx=0, Lb=0)
    for d in (4, 5, 6, 9):
        for r in (1.005, 1.06, 1.12, 1.159):
            bp = (d-1)*r/d; f, gp, gm = phi_def(d, bp); brk, sec = W.sectors(d, arb(bp)); br = [-np.inf]+[float(b) for b in brk]+[np.inf]
            m = np.concatenate([rng.normal(size=4000)*2, rng.standard_cauchy(4000)*3]); i = np.searchsorted(br, m)-1; C = np.array([[float(x) for x in s] for s in sec])[i]
            worst['sec'] = max(worst['sec'], (np.abs(C[:, 0]+C[:, 1]*m+C[:, 2]*m*np.log(np.abs(m))+C[:, 3]*m*m-f(m))/(1+np.abs(m))).max())
            a, b = np.exp(rng.uniform(-7, 7, (2, 400000))); a[:100000] = np.exp(rng.uniform(-.5, .5, 100000)); b[:100000] = np.exp(rng.uniform(-.5, .5, 100000)); w = (np.maximum(a, bp+b/d)+b)*(a+b)
            for key, F in (('ineq1', phi_sharp(d, r)), ('ineq2', f)): worst[key] = min(worst[key], ((w-b*F(a)-a*F(-b))/(a*b)).min())
            Lx, Lb = map(float, W.lipschitz(d, arb(bp), arb(bp)))
            for x in (1e-3, .05, .4, 1.2, 2., 2.6, 2.82):
                g = lambda ff: (np.cos(t)*ff(np.cos(t-x)/np.cos(t))).mean()*np.pi/4; j = g(f); worst['J'] = max(worst['J'], abs(j-float(W.J(arb(x), brk, sec))))
                h = 1e-5; jj = lambda y, B: float(W.J(arb(y), *W.sectors(d, arb(B)))); worst['Lx'] = max(worst['Lx'], abs(jj(x+h/10, bp)-jj(x, bp))/(h/10)/Lx); worst['Lb'] = max(worst['Lb'], abs(jj(x, bp+h)-jj(x, bp))/h/Lb)
    print('sector coefficients against the definition %.1e; J against quadrature %.1e; (4.1) function 1: min %.1e, function 2: min %.1e; derivative/Lipschitz constant: %.2f, %.2f (<= 1)' % tuple(worst[k] for k in ('sec', 'J', 'ineq1', 'ineq2', 'Lx', 'Lb')))
    # P of (3.2): Laurent coefficients against the definition with Gauss quadrature in rho
    X, G = np.polynomial.legendre.leggauss(12); u = (X+1)/2; G = G/2; err = 0
    for d in range(2, 7):
        rc, e = Q.DATA[d]; e = list(map(float, e.split()))
        for case in 'AB':
            c0, A = Q.coeffs(d, case)
            for _ in range(200):
                c, w, R = rng.uniform(0, np.pi), rng.uniform(0, 2*np.pi), rng.random(); p = np.array([np.cos(c), np.sin(c), 0]); y = np.array([R*np.cos(w), R*np.sin(w), np.sqrt(1-R*R) if case == 'A' else 0]); x = p+u[:, None]*(y-p); b = x[:, 0]; n = (x*x).sum(1)
                H1 = e[0]+e[1]*b+e[2]*b*b+e[3]*n; H2 = e[4]+e[5]*b+e[6]*b*b+e[7]*b**3+e[8]*n+e[9]*b*n; v = float(c0)+(G*d*u**(d-1)*((x@p)*H1+p[0]*H2)).sum()-y[0]
                err = max(err, abs(v-sum(float(a)*R**m*np.cos(i*c+j*w) for (m, i, j), a in A.items())))
    print('P of (3.2): Laurent coefficients against the definition: %.1e' % err)
