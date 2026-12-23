"""Theorem 5 on an example: X = l_inf^M (C(T) on M points), x_j*(f) = (f,psi_j) in L^2 of the uniform measure, psi_j orthonormal; Y_N = l_1^n (complex), T_N = extension of step
functions with n steps.  The proof is followed literally: N_n, c_n, d_j, u_j, b_j, maximal unimodular combination, norming functional, F."""
import numpy as np
rng = np.random.default_rng(4)
t = np.exp(2j*np.pi*np.arange(720)/720); k0 = np.inf                    # convexity constant of l_1^n
for _ in range(4000):
    n = rng.integers(1, 6); z = (rng.normal(size=n)+1j*rng.normal(size=n))*10**rng.uniform(-2, 1, n); h = (rng.normal(size=n)+1j*rng.normal(size=n))*10**rng.uniform(-2, 1, n)
    if rng.random() < .3: z = h*rng.uniform(0, 2)
    k0 = min(k0, (np.mean(np.abs(z[None]+t[:, None]*h[None]).sum(1)**2)-np.abs(z).sum()**2)/np.abs(h).sum()**2)
print('l_1^n, complex: smallest value of (mean ||z+e^{it}h||^2-||z||^2)/||h||^2 in 4000 tests: %.4f; k = 1/2 is used' % k0); k = .5
M = 720; x = np.arange(M)
for sysname in ('characters', 'random orthonormal', 'products with signs'):
    J0 = 40; E = np.exp(2j*np.pi*np.outer(np.arange(1, J0+1), x)/M)
    if sysname == 'random orthonormal': E = np.sqrt(M)*np.linalg.qr(rng.normal(size=(M, J0))+1j*rng.normal(size=(M, J0)))[0].T
    if sysname == 'products with signs': E = E*rng.choice([-1, 1], M)
    fun = np.conj(E)/M                                                   # x_j* as vectors in l_1^M
    for kind in ('flat', 'fast', 'spike'):
        a = {'flat': np.ones(J0), 'fast': 2.0**-np.arange(J0), 'spike': np.r_[1, .02*np.ones(J0-1)]}[kind]; a = a/np.linalg.norm(a)
        Ns = []; q = 1                                                    # N_1 < N_2 < ... with tail <= 8^-n
        while not Ns or Ns[-1] < J0:
            i = Ns[-1]+1 if Ns else 1
            while np.sum(a[i:]**2) > 8.0**-q: i += 1
            Ns.append(min(i, J0)); q += 1
        L = len(Ns); cn = 2.0**(-np.arange(1, L+1)/2); cn[-1] *= np.sqrt(2)     # finite system: the last weight takes the rest of the sum
        steps = [min(M, [90, 180, 360, 720][min(i, 3)]) if sysname != 'random orthonormal' and sysname != 'products with signs' else M for i in range(L)]
        TT = [np.repeat(np.eye(s), M//s, axis=0) for s in steps]           # M x n matrices, norm 1 from l_inf^n to l_inf^M
        W = [fun@A for A in TT]; beta = min(np.abs(W[i][:Ns[i]]).sum(1).min() for i in range(L))
        d2 = np.array([np.sum(cn[[i for i in range(L) if Ns[i] >= j]]**2) for j in range(1, J0+1)]); S41 = np.sum(a**2/d2**2); b = a/d2
        U = [cn[i]*W[i] for i in range(L)]; nu = np.sqrt(sum(np.abs(u).sum(1)**2 for u in U)); assert np.all(nu >= beta*np.sqrt(d2)-1e-12)
        nrm = lambda y: np.sqrt(sum(np.abs(v).sum()**2 for v in y)); best = None
        for start in range(4):
            ze = np.exp(2j*np.pi*rng.random(J0)); y = [(ze*b)@u for u in U]
            for sweep in range(60):
                old = nrm(y)
                for j in range(J0):
                    w = [v-ze[j]*b[j]*u[j] for v, u in zip(y, U)]; h = [b[j]*u[j] for u in U]; tt = np.exp(2j*np.pi*(np.arange(64)+rng.random())/64)
                    val = sum(np.abs(p[None]+tt[:, None]*r[None]).sum(1)**2 for p, r in zip(w, h)); i = np.argmax(val)
                    if np.sqrt(val[i]) > nrm(y): ze[j] = tt[i]; y = [p+tt[i]*r for p, r in zip(w, h)]
                if nrm(y) < old*(1+1e-9): break
            if best is None or nrm(y) > best[0]: best = (nrm(y), y)
        Ny, y = best; ystar = [np.exp(-1j*np.angle(v))*np.abs(v).sum()/Ny for v in y]     # norming functional of the l^2-sum of l_1's
        val = np.abs(sum(u@s for u, s in zip(U, ystar))); low = k*beta**2*a/(2*np.linalg.norm(b)); F = 2*np.linalg.norm(b)/(k*beta**2)*sum(cn[i]*(TT[i]@ystar[i]) for i in range(L)); Fj = np.abs(fun@F)
        print('%-20s a %-5s: N=%s beta=%.3f sum a^2 d^-4=%.3f (<=2) |y|/|b|=%.3f  min |y*(u_j)|/bound=%.2f  min |F_j|/a_j=%.2f  ||F||=%.2f, 3/(k beta^2)=%.2f' % (sysname, kind, Ns, beta, S41, Ny/np.linalg.norm(b), (val/low).min(), (Fj/a).min(), np.abs(F).max(), 3/(k*beta**2)))
