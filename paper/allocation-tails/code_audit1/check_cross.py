# Curated by Paata Ivanisvili
# Paper audit 1. Section 4.7, Steps 4-7: the function near a junction, computed from its definition with 60 digits (no use of (4.14)-(4.21)):
#   G(z) = Psi_h(z^2) + e^{z^2/2}(g_1-1) + e^{-h-z^2/2}(g_2-1),  g_1 = 1-k1(Phi_5(z)-1/2),  g_2 = 1-k2 m(-iz)      (chi = delta_h, remote terms = 0).
# U = log|G|-|z|^2/2, grad U = conj(G'/G)-z.  Tests, for several kappa, h:
#   (a) boundary |xy| = beta: grad U points into the cross;
#   (b) parent ridge: at the points with U_y = 0 near the real axis U_x < 0 for all |x| <= R;
#   (c) side ridge: at the points with U_x = 0 near the imaginary axis sgn(y) U_y < 0 for all y with y^2 > h+x^2 (here kappa' must beat kappa^2 n).
import sys
from mpmath import mp, mpf, mpc, exp, sqrt, pi, erfc, log, ceil
mp.dps = 60
phi5 = lambda z: exp(-z*z/10)/sqrt(10*pi)
Phi5 = lambda z: erfc(-z/sqrt(mpf(10)))/2
def setup(kap, h, gam1=mpf('0.7'), gam2=mpf('0.8')):
    n = int(ceil(4*log(1/kap))); beta = mpf(1)/(8*n); k1 = kap/gam1; k2 = kap**1.5/gam2; e2 = 2*Phi5(mpf(-2))
    m = lambda v: Phi5(v-2)+Phi5(-v-2)-e2
    dm = lambda v: phi5(v-2)-phi5(v+2)
    def grad(x, y):
        z = mpc(x, y); w = z*z
        if (h+w).real >= 0: v = exp(-n*(h+w)); Psi = exp(w/2)*(1+v)**(mpf(1)/n); dPsi = Psi*(mpf(1)/2-v/(1+v))         # d/dw
        else: v = exp(n*(h+w)); Psi = exp(-h-w/2)*(1+v)**(mpf(1)/n); dPsi = Psi*(-mpf(1)/2+v/(1+v))
        a = exp(w/2); b = exp(-h-w/2); g1 = -k1*(Phi5(z)-mpf(1)/2); g2 = -k2*m(-1j*z)
        G = Psi+a*g1+b*g2; dG = 2*z*dPsi+a*(z*g1-k1*phi5(z))+b*(-z*g2+1j*k2*dm(-1j*z))
        q = dG/G; return (q.real-x, -q.imag-y)
    return n, beta, grad
def root(f, a, b, it=70):
    fa, fb = f(a), f(b)
    if fa*fb > 0: return None
    for _ in range(it):
        c = (a+b)/2; fc = f(c)
        if fa*fc <= 0: b, fb = c, fc
        else: a, fa = c, fc
    return (a+b)/2
R = mpf(14)
for kap in (mpf('1e-5'), mpf('1e-7')):
    for h in (mpf(1), mpf('2.1'), mpf(3)):
        n, beta, grad = setup(kap, h); worst = -mpf(10)
        for i in range(0, 241):                                                       # (a) hyperbolas, log-spaced
            x = beta/R*(R*R/beta)**(mpf(i)/240)
            for sx in (1, -1):
                for sy in (1, -1):
                    X, Y = sx*x, sy*beta/x; u, v = grad(X, Y); worst = max(worst, (abs(Y)*sx*u+abs(X)*sy*v)/beta)
        wb = -mpf(10); miss = 0
        for i in range(-140, 141):                                                    # (b)
            x = R*i/140; lim = min(mpf(1)/2, beta/abs(x)) if x else mpf(1)/2; y = root(lambda t: grad(x, t)[1], -lim, lim)
            if y is None: miss += 1; continue
            wb = max(wb, grad(x, y)[0]/(kap*phi5(x)))
        wc = -mpf(10)
        for i in range(0, 281):                                                       # (c)
            y0 = sqrt(h)+mpf(10)**-3+(R-sqrt(h)-mpf(10)**-3)*i/280
            for sy in (1, -1):
                y = sy*y0; lim = beta/abs(y); x = root(lambda t: grad(t, y)[0], -lim, lim)
                if x is None: miss += 1; continue
                if y*y <= h+x*x: continue
                wc = max(wc, sy*grad(x, y)[1]/(kap**1.5*phi5(abs(y)-2)))
        print("kappa %s h %s n %d kappa^(1/2) n = %.3f: (a) max normal component/beta %.4f; (b) max U_x/(kappa phi5(x)) = %.4f; (c) max sgn(y)U_y/(kappa' phi5(|y|-2)) = %.4f; no root: %d"
              % (mp.nstr(kap, 2), mp.nstr(h, 3), n, float(sqrt(kap)*n), float(worst), float(wb), float(wc), miss)); sys.stdout.flush()
