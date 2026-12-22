# Claim 6: rigorous check (mpmath interval arithmetic) of  tau_m Z^2/(2 t m) < 1  for all t = c-1 in (0,1], max w <= M = 1-2/d,  weight omega_2 of report A, section 9;
# tau_m = m * (mean of the torsion function of the hemisphere of S^m).   usage: check_claim6.py d_first d_last
import sys, math
from mpmath import iv, mpf, mp
iv.prec = 60; mp.prec = 60
I = iv.mpf
up = lambda x: I(x.b); lo = lambda x: I(x.a)
def tau_up(m, n=3000):                             # m*int A^2/sin^{m-1} / A(pi/2),  A(t) = int_0^t sin^{m-1};  upper and lower sums
    h = iv.pi/2/n; s = [iv.sin(h*i)**(m-1) for i in range(1, n+1)]; Au = Al = I(0); S = I(0)
    for i in range(n):                             # cell [i h,(i+1) h]
        prev = s[i-1] if i else I(0); A1 = up(Au+h*s[i]); Al = lo(Al+h*prev)
        S = up(S+h*(A1*h if i == 0 else A1**2/prev)); Au = A1    # A/sin^{m-1} <= t on the first cell
    return up(m*S/Al)
def chi_up(A, B1, B2, kap):                        # upper bound of the root of A chi^2/B1 + (chi+2k)^2/(2(B2+chi+2k)) = 2k (left side increasing in chi)
    a, b1, b2, k = float(A.mid), float(B1.mid), float(B2.mid), float(kap.mid); h = 2*math.sqrt(k); f = lambda c: a*c*c/b1+(c+2*k)**2/(2*(b2+c+2*k))-2*k; l = 0.
    while f(h) < 0: h *= 2
    for _ in range(50): c = (l+h)/2; l, h = (c, h) if f(c) < 0 else (l, c)
    c = I(h*(1+1e-9)+1e-18); assert (A*c*c/B1+(c+2*kap)**2/(2*(B2+c+2*kap))-2*kap).a > 0; return c
def run(d, n, k0=mpf('1e-6')):
    m = d-1; M = 1-I(2)/d; vp = I(d*d+1)/m**2; A = I(d)/(2*m); T0 = tau_up(m)
    x = [M*i/n for i in range(n+1)]; lom = [vp*(iv.log((1+t)/(1-t))-2*t/(1+t)) for t in x]; Oup = [up(iv.exp(t)) for t in lom]; Olo = [lo(iv.exp(t)) for t in lom]; neg = [-M*i/6 for i in range(7)]
    smax = [up(((1-x[j])/(1-M))**(I(2)/m)-1) for j in range(n)]; dl = [up(iv.log((1-x[j])/(1-x[j+1]))) for j in range(n)]; iw = [up(1/iv.sqrt(1-x[j+1])) for j in range(n)]
    b1 = [up(1+t) for t in x]; b2 = [up(1-t) for t in x]; ai = [lo(1-t) for t in x]; mi = -I(1)/m; c0 = up(I(d)/m-I('0.5')); As = [up(A*s) for s in smax]
    def T_of(kap):
        T = max((Oup[i+1]*chi_up(A, b1[i+1], b2[i], kap)).b for i in range(n)); T2 = max(chi_up(A, up(1+neg[i]), up(1-neg[i+1]), kap).b for i in range(6)); return I(max(T, T2))
    def V1(zb):                                    # upper bounds of V' on the grid cells
        N = I(0); out = []
        for j in range(n): q = up(1-(1+zb[j]/ai[j+1])**mi); N = up(N+(c0*q+As[j])*dl[j]); out.append(up(iw[j]*iv.exp(N)))
        return out
    k0 = I(k0); T = T_of(k0); zb = [up(2*k0+T/Olo[j]) for j in range(n)]; v = V1(zb); e0 = up(iv.sqrt(2*k0))        # t <= k0, by scaling
    def Xh(x0, x1): y0 = up(chi_up(A, up(1+x1), up(1-x0), k0)+2*k0); return up(1/iv.sqrt(A/(1+x1)+1/(2*(1-x0+y0))))
    That = I(max([(Oup[i+1]*Xh(x[i], x[i+1])).b for i in range(n)]+[Xh(neg[i+1], neg[i]).b for i in range(6)])); R = (T0*I(max((v[j]*(e0+That/Olo[j])).b for j in range(n)))**2/m).b; R0 = R; worst = R; k = k0; steps = 1
    while k.a < 1:
        k2 = lo(k*min(mpf('1.5'), max(mpf('1.01'), mpf('0.985')/R*(R > 0)))); T = T_of(k2); zb = [up(2*k2+T/Olo[j]) for j in range(n)]; v = V1(zb)
        Z = max((m*v[j]*b2[j]*(1-(1+zb[j]/b2[j])**mi)).b for j in range(n)); val = (T0*I(Z)**2/(2*k*m)).b; worst = max(worst, val); R = (T0*I(Z)**2/(2*k2*m)).b; k = k2; steps += 1
    return T0, R0, worst, steps
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); ok = True
    for d in range(a, b+1):
        T0, R0, w, st = run(d, 260 if d < 9 else 160 if d < 13 else 80); ok = ok and w < 1; print("d=%d tau_m<=%.4f: t<=1e-6: %.4f, largest value over (0,1]: %.4f (%d intervals) %s" % (d, float(mpf(T0.b)), float(mpf(R0)), float(mpf(w)), st, "OK" if w < 1 else "FAILED"), flush=True)
    print("ALL OK" if ok else "FAILURE")
