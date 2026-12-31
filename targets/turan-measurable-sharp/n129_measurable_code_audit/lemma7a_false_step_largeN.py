# Curated by Paata Ivanisvili
# the example of Issue 1 for N = 60 and N = 200: multiplicity of the zeros at 0 and 2 pi is N-1 (K = 1), kappa close to 1
import mpmath as mp
mp.mp.dps = 400
h, gam, d = mp.mpf('1e-6'), mp.mpf('0.01'), 2*mp.pi
F = lambda x, n: x*d + 2*mp.arg(mp.mpc(x, h)) + gam - 2*mp.pi*n
def bis(a, b, n):
    fa = F(a, n)
    for _ in range(1330):
        m = (a+b)/2
        fm = F(m, n)
        if (fm > 0) == (fa > 0): a, fa = m, fm
        else: b = m
    return (a+b)/2
def sols(M):
    s = []
    for k in range(-M, 0):            # left of 0: phase = 2 pi x + 2 pi + gam - small; level n = k + 1
        s.append(bis(mp.mpf(k) - mp.mpf('0.3'), mp.mpf(k) + mp.mpf('0.3'), k + 1))
    s.append(bis(mp.mpf('-0.3'), mp.mpf('-7e-4'), 1)); s.append(bis(mp.mpf('-7e-4'), mp.mpf('-1e-5'), 1))
    for k in range(1, M + 1):
        s.append(bis(mp.mpf(k) - mp.mpf('0.3'), mp.mpf(k) + mp.mpf('0.3'), k))
    return s
for N in (60, 200):
    lam = sols(N//2)[:N+1]
    c = []
    for j, l in enumerate(lam):
        w = mp.mpf(1)
        for k, m in enumerate(lam):
            if k != j: w *= l - m
        c.append((l + 1j*h)/w)
    nrm = mp.mpf(1)
    out = []
    for t0 in (mp.mpf(0), d):
        a = [cj*mp.exp(1j*l*t0) for cj, l in zip(c, lam)]
        mx = max(abs(sum(aj*(1j*l)**k for aj, l in zip(a, lam)))/mp.factorial(k) for k in range(N-1))
        top = abs(sum(aj*(1j*l)**(N-1) for aj, l in zip(a, lam)))/mp.factorial(N-1)
        out.append((mp.nstr(mx, 3), mp.nstr(top, 3)))
    g = min(lam[i+1]-lam[i] for i in range(N))
    print('N=%d terms=%d spread/N=%.3f smallest gap=%s  max_{k<=N-2}|f^(k)|/k! and |f^(N-1)|/(N-1)! at 0 and 2pi: %s' % (N, len(lam), float((lam[-1]-lam[0])/N), mp.nstr(g, 6), out))
