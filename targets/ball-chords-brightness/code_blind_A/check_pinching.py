# Section 9 (k = d-1): rigorous check (mpmath interval arithmetic) that Z^2/(2 kappa m) < 1 for all kappa in (0,1] and max w <= M = ((d-1)/(d+1))^2,
# for the dimensions given on the command line (default 3..20).  For d >= 14 the inequality is also proved by hand in the report.
import sys, math
from mpmath import iv, mpf
iv.prec = 60
I = iv.mpf
up = lambda x: I(x.b); lo = lambda x: I(x.a)
def chi_up(A, B1, B2, kap):                        # upper bound of the root of A chi^2/B1 + (chi+2k)^2/(2(B2+chi+2k)) = 2k (left side increasing in chi)
    a, b1, b2, k = float(A.mid), float(B1.mid), float(B2.mid), float(kap.mid); f = lambda c: a*c*c/b1+(c+2*k)**2/(2*(b2+c+2*k))-2*k; l, h = 0., 4*math.sqrt(k)+4*k
    for _ in range(60): c = (l+h)/2; l, h = (c, h) if f(c) < 0 else (l, c)
    c = I(h*(1+1e-9)+1e-18); assert (A*c*c/B1+(c+2*kap)**2/(2*(B2+c+2*kap))-2*kap).a > 0; return c
def run(d, n=60, ratio=1.12, k0=mpf('1e-4')):
    m = d-1; M = (I(d-1)/(d+1))**2; vp = I(d*d+1)/m**2; A = I(d)/(2*m)
    x = [M*i/n for i in range(n+1)]; lom = [vp*(iv.log((1+t)/(1-t))-2*t/(1+t)) for t in x]; Oup = [up(iv.exp(t)) for t in lom]; Olo = [lo(iv.exp(t)) for t in lom]; neg = [-M*i/6 for i in range(7)]
    smax = [up(((1-x[j])/(1-M))**(I(2)/m)-1) for j in range(n)]; dl = [up(iv.log((1-x[j])/(1-x[j+1]))) for j in range(n)]; iw = [up(1/iv.sqrt(1-x[j+1])) for j in range(n)]
    def T_of(kap):
        T = max((Oup[i+1]*chi_up(A, up(1+x[i+1]), up(1-x[i]), kap)).b for i in range(n)); T2 = max(chi_up(A, up(1+neg[i]), up(1-neg[i+1]), kap).b for i in range(6)); return I(max(T, T2))
    def V1(zb):                                    # upper bounds of V' on the grid intervals
        N = I(0); out = []
        for j in range(n): q = up(1-(1+zb[j]/(1-x[j+1]))**(-I(1)/m)); nu = up((I(d)/m-I('0.5'))*q+A*smax[j]); N = up(N+nu*dl[j]); out.append(up(iw[j]*iv.exp(N)))
        return out
    k0 = I(k0); T = T_of(k0); zb = [up(2*k0+T/Olo[j]) for j in range(n)]; v = V1(zb); e0 = up(iv.sqrt(2*k0))        # kappa <= k0
    def Xh(x0, x1): y0 = up(chi_up(A, up(1+x1), up(1-x0), k0)+2*k0); return up(1/iv.sqrt(A/(1+x1)+1/(2*(1-x0+y0))))
    That = I(max([(Oup[i+1]*Xh(x[i], x[i+1])).b for i in range(n)]+[Xh(neg[i+1], neg[i]).b for i in range(6)])); R0 = (I(max((v[j]*(e0+That/Olo[j])).b for j in range(n)))**2/m).b; worst = [R0]; k = k0
    while k.a < 1:
        k2 = lo(k*ratio); T = T_of(k2); zb = [up(2*k2+T/Olo[j]) for j in range(n)]; v = V1(zb)
        Z = max((m*v[j]*(1-x[j])*(1-(1+zb[j]/(1-x[j]))**(-I(1)/m))).b for j in range(n)); worst.append((I(Z)**2/(2*k*m)).b); k = k2
    return R0, max(worst), len(worst)
if __name__ == "__main__":
    ds = [int(t) for t in sys.argv[1:]] or range(3, 21); ok = True
    for d in ds: R0, R, n = run(d); ok = ok and R < 1; print("d=%d: kappa<=1e-4: %.4f, largest value over (0,1]: %.4f (%d intervals) %s" % (d, float(mpf(R0)), float(mpf(R)), n, "OK" if R < 1 else "FAILED"), flush=True)
    print("ALL OK" if ok else "FAILURE")
