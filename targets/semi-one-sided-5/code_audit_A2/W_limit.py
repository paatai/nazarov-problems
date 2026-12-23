# Curated by Paata Ivanisvili
# Correction to audit A, Proposition 4'': the hypothesis (W) fails for K = {k}, k -> infinity and large mass M = l*beta (Section 5 of the report). Limit functional on a grid of N points of the circle, beta = 1/2:
# E contains the arc J (local density beta*a = 1 there); X = h(S) 1 on the complement of J, S = 1_{J^c} P_- 1_{J^c}, h(t) = 1/t on [t0,tau]; a on J^c from |X| = c*gamma(a) e^{M(1-a)}, gamma(a) = sin(pi beta a)/(pi beta),
# with mean of a = 1.  Output: limits of cost = |v|, and of the fraction of |v|^2 outside E.
import numpy as np
be = .5; N = 600; n = int(.7*N); j = np.arange(n); F = np.exp(-2j*np.pi*np.outer(np.arange(1, N//2+1), j)/N)/np.sqrt(N); S = (F.conj().T@F).conj(); w, V = np.linalg.eigh((S+S.conj().T)/2); q = np.fft.fftfreq(N)*N
gam = lambda a: np.sin(np.pi*be*a)/(np.pi*be)
def solve(lX, M, c):                                                                # a in (0, 1/beta) with log gamma(a)+M(1-a) = log|X|-c (decreasing branch)
    lo = np.full(n, 1e-3); hi = np.full(n, 1/be-1e-12)
    for _ in range(80): m = (lo+hi)/2; b = np.log(gam(m))+M*(1-m) > lX-c; lo = np.where(b, m, lo); hi = np.where(b, hi, m)
    return (lo+hi)/2
for t0, tau in ((1e-2, .2), (1e-3, .1), (1e-4, .05), (1e-5, .03)):
    i = (w < tau) & (w > t0); x = V[:, i]@((V[:, i].conj().T@np.ones(n))/w[i]); x = x/abs(x).max(); lX = np.log(abs(x)+1e-12); ph = np.angle(x); X = np.zeros(N, complex); X[:n] = np.exp(lX+1j*ph); f = np.fft.fft(X)/N; f0 = f[0]; f[q >= 0] = 0; pp = np.fft.ifft(f)*N; print('t0=%g tau=%g: |u|^2/|p|^2 = %.3f, |p|^2 off J / |p|^2 = %.4f' % (t0, tau, abs(f0)**2/(abs(pp)**2).mean(), (abs(pp[:n])**2).sum()/(abs(pp)**2).sum()))
    for M in (30., 300., 3000., 30000.):
        lo, hi = -1e6, 1e6
        for _ in range(200):
            c = (lo+hi)/2; a = solve(lX, M, c); s = (a.sum()+(N-n)/be)/N
            if s > 1: hi = c                                                        # larger c: larger a
            else: lo = c
        A = np.full(N, 1/be); A[:n] = a; Xs = X; dl2 = np.zeros(N); dl2[:n] = (abs(Xs[:n])/gam(a))**2; dl2[n:] = np.exp(2*c+2*M*(1-1/be)); fX = np.fft.fft(Xs)/N; u = fX[0]; P = fX.copy(); P[q >= 0] = 0; p = np.fft.ifft(P)*N
        E = dl2.mean(); W = E+4*M*M*(abs(p)**2).mean(); c2 = 1+4*M*M*abs(u)**2/W; out = ((1-be*A)*(abs(1-4*M*M*u/W*np.conj(p))**2+4*M*M*abs(u)**2/W**2*dl2)).mean()
        print('t0=%g tau=%g M=%g: mean a = %.4f, |v| = %.3f, fraction of |v|^2 outside E = %.4f' % (t0, tau, M, A.mean(), np.sqrt(c2), out/c2), flush=True)
