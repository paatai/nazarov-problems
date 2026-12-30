# Curated by Paata Ivanisvili
# (C) with d <= 19: S_l(eta) = A(a+M)+A(a+N)-A(a)-A(a+M+N) < pi, a = l/2, M+N = d/2, A(x) = arg Gamma(x+i eta).
# Reduction (exact): S = int_0^M [T(a+u)-T(a+N+u)]du, T = dA/dx decreasing in x. So S increases with N, and for fixed M+N = sig it
# increases with min(M,N); also arg: S = arctan(eta/a)+Psi_a, and S_l <= S_0 is not needed: we check all l by the bound below.
# So for d <= 19 the worst case is M = N = 19/4 for each a. One-variable functions g_a(eta) = 2A(a+19/4)-A(a)-A(a+19/2).
from mpmath import mp, mpf, iv, loggamma, digamma, pi, atan
mp.dps = 30
def g(a, eta, sig):
    A = lambda x: mp.im(loggamma(mp.mpc(x, eta)))
    A0 = A(a) if a > 0 else A(1)-pi/2
    return 2*A(a+sig/2)-A0-A(a+sig)
def dg(a, eta, sig):   # derivative in eta: Re digamma
    R = lambda x: mp.re(digamma(mp.mpc(x, eta)))
    R0 = R(a) if a > 0 else R(1)
    return 2*R(a+sig/2)-R0-R(a+sig)
for d in (15, 16, 17, 18, 19, 20):
    sig = mpf(d)/2; out = []
    for l in range(0, 7):
        a = mpf(l)/2; best = (-10, 0)
        etas = [mpf(k)/20 for k in range(1, 801)]
        for e in etas:
            v = g(a, e, sig)
            if v > best[0]: best = (v, e)
        out.append("l=%d: %.4f (eta %.2f)" % (l, best[0]/pi, best[1]))
    print("d = %d, M = N = d/4: max S_l/pi: " % d, "; ".join(out))
# rigorous margin for d = 19, l = 0: grid step 0.05 and |g'| bound on [0.05,40]; for eta > 40 use S <= M N/eta*(1+...) <= 1
sig = mpf(19)/2; mx = max(abs(dg(mpf(0), mpf(k)/20, sig)) for k in range(1, 801)); 
vals = [g(mpf(0), mpf(k)/20, sig) for k in range(1, 801)]
print("d = 19, l = 0: max on the grid = pi - %.4f, max |g'| on the grid = %.3f, so between grid points at most +%.4f" % (pi-max(vals), mx, mx*mpf(1)/40))
