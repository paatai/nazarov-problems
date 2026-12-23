# Curated by Paata Ivanisvili
# Audit of constructor_A.md (N180): numerical tests of the linear lemmas on random data.
#  (a) Lemma 3(b):  [e^{-t/a}]_{H^s(0,oo)}^2 = theta_s a^{1-2s}  (scaling) and the value for s = 1 (1/(2a));
#  (b) Lemma 8:     int |f-f(0)|^2 t^{-2s} dt <= (1/2)((2s+1)/(2s-1))^2 [f]_s^2;
#  (c) Lemma 9(c):  ||(Sf)'|| <= ||f'||, trace (Sf)_+(0) = f_+(0), for indefinite A and vector-valued f;
#  (d) (9.1):       |P_n f_+(0) - q_n| in the norm of Ran A_+^{s-1/2} is controlled by [f]_s, uniformly in the mode;
#  (e) the plain truncation f -> T(1_+ f) is NOT bounded on H^1(0,oo) (so the trace correction is needed).
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(3)

def semi(f, s, T=60.0, hmin=1e-7, nh=400, nt=20000):
    """[f]_{H^s(0,oo)}^2 = 2 int_0^oo h^{-1-2s} int_0^oo |f(t+h)-f(t)|^2 dt dh, f scalar callable"""
    hs = np.geomspace(hmin, T, nh); v = np.empty(nh)
    t = np.r_[0.0, np.geomspace(1e-9, T, nt)]
    for i, h in enumerate(hs): v[i] = np.trapezoid((f(t+h)-f(t))**2, t)
    return 2*np.trapezoid(v*hs**(-2*s), np.log(hs))

if __name__ == "__main__":
    print("(a) scaling of the free solution: [e^{-t/a}]_s^2 / a^{1-2s}")
    for s in (0.55, 0.75, 0.95):
        print("   s=%.2f:" % s, ["%.4f" % (semi(lambda t: np.exp(-t/a), s, T=60*max(a, .02), hmin=1e-7*a)/a**(1-2*s)) for a in (1.0, 0.1, 0.01)])
    print("(b) Hardy quotient / bound (must be <= 1)")
    worst = 0
    for s in (0.6, 0.75, 0.9):
        for _ in range(6):
            c = rng.standard_normal(5); lam = np.exp(rng.uniform(-3, 5, 5))
            f = lambda t: sum(ci*np.exp(-li*t) for ci, li in zip(c, lam))
            t = np.r_[np.geomspace(1e-10, 80, 60000)]
            H = np.trapezoid((f(t)-f(0.0))**2*t**(-2*s), t) + f(0.0)**2*80**(1-2*s)/(2*s-1)
            q = H/(0.5*((2*s+1)/(2*s-1))**2*semi(f, s, T=400.0))
            worst = max(worst, q)
    print("   worst ratio:", round(worst, 4))
    print("(c) ||(Sf)'||/||f'|| for random f = sum c_j e^{-l_j t}, A = diag(a_i), a_i of both signs; exact formulas")
    w = 0; tr = 0
    for _ in range(400):
        m = 6; a = np.exp(rng.uniform(-7, 0.5, m))*rng.choice([-1, 1], m)
        J = 5; lam = np.exp(rng.uniform(-2, 6, J)); C = rng.standard_normal((m, J))
        # solution of a y' = -y + f:  y = sum_j C_ij e^{-l_j t}/(1 - a_i l_j) + k_i e^{-t/a_i};  a_i>0: y(0)=f(0); a_i<0: k_i=0
        num = 0; den = 0
        for i in range(m):
            coef = C[i]/(1-a[i]*lam); ex = lam.copy()
            if a[i] > 0:
                k = C[i].sum()-coef.sum(); coef = np.r_[coef, k]; ex = np.r_[ex, 1/a[i]]
                tr = max(tr, abs(coef.sum()-C[i].sum()))
            d1 = -coef*ex; d0 = -C[i]*lam
            num += sum(d1[p]*d1[q]/(ex[p]+ex[q]) for p in range(len(ex)) for q in range(len(ex)))
            den += sum(d0[p]*d0[q]/(lam[p]+lam[q]) for p in range(J) for q in range(J))
        w = max(w, np.sqrt(num/den))
    print("   max ratio %.6f (must be <= 1), trace error %.1e" % (w, tr))
    print("(d) a^{1/2-s}|f(0)-int_0^oo a^{-1}e^{-u/a} f(u)du| / [f]_s for f = e^{-l t}: sup over a/l")
    for s in (0.6, 0.75, 0.9):
        th = semi(lambda t: np.exp(-t), s)
        r = max(a**(0.5-s)*(1-1/(1+a*l))/np.sqrt(th*l**(2*s-1)) for a in np.geomspace(1e-6, 1, 60) for l in np.geomspace(1e-2, 1e6, 80))
        print("   s=%.2f: %.4f" % (s, r))
    print("(e) ||(T 1_+ f)'||^2 for f = e^{-t}, a -> 0 (untruncated trace f(0) != 0): grows like 1/(2a)")
    for a in (1e-1, 1e-2, 1e-3):
        # y = (e^{-t}-e^{-t/a})/(1-a)
        v = (1/2 + 1/(2*a) - 2*(1/a)/(1+1/a))/(1-a)**2
        print("   a=%.0e: %.2f   1/(2a)=%.2f" % (a, v, 1/(2*a)))
