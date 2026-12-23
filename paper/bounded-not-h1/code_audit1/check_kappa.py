# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bounded-not-h1.  The last open question of Section 10 (Section 6 of the audit report):
# finite sections of the example  A = U sigma D U^T,  M = (1-m^2)^(1/2) U U^T,  L = 1 - M,  U = F(S),
# F(z) = exp(-c h(z) J), c = artanh m, h(z) = (1/pi) log((1+z)/(1-z)), D = diag(q^-n), S the backward shift.
# Printed: ||L||, ||P - P_0||, and the three smallest singular values of f -> P U f
# from |D^-theta f| to ||A|^-theta .|, theta = s - 1/2.  Two of them decay like (z_0/r)^N if r = q^-theta > z_0 = tanh(pi^2/(4c)).
import sys
import mpmath as mp


def section(q, m, N, thetas, dps):
    mp.mp.dps = dps
    q, m = mp.mpf(q), mp.mpf(m)
    c = mp.atanh(m)
    # Taylor coefficients of cos(c h) and sin(c h): w = exp(i c h), w' = i c h' w, h' = (2/pi)/(1-z^2)
    hp = [(2 / mp.pi) if k % 2 == 0 else mp.mpf(0) for k in range(N + 1)]
    w = [mp.mpc(1)]
    for k in range(N):
        w.append(1j * c * mp.fsum(hp[i] * w[k - i] for i in range(k + 1)) / (k + 1))
    co, si = [x.real for x in w], [x.imag for x in w]
    U = mp.matrix(2 * N, 2 * N)
    for n in range(N):
        for j in range(n, N):
            k = j - n                         # F_k = co_k - si_k J, J = [[0,-1],[1,0]]
            U[2 * n, 2 * j] = co[k]
            U[2 * n + 1, 2 * j + 1] = co[k]
            U[2 * n, 2 * j + 1] = si[k]
            U[2 * n + 1, 2 * j] = -si[k]
    a = [q ** (-(i // 2)) * (1 if i % 2 == 0 else -1) for i in range(2 * N)]
    A = U * mp.diag(a) * U.T
    A = (A + A.T) / 2
    M = mp.sqrt(1 - m * m) * (U * U.T)
    evL = mp.eigsy(mp.eye(2 * N) - (M + M.T) / 2, eigvals_only=True)
    nL = max(abs(evL[i]) for i in range(2 * N))
    E, V = mp.eigsy(A)
    pos = [i for i in range(2 * N) if E[i] > 0]
    Vp = mp.matrix(2 * N, len(pos))
    for s_, i in enumerate(pos):
        for r in range(2 * N):
            Vp[r, s_] = V[r, i]
    P = Vp * Vp.T
    P0 = mp.diag([1 if i % 2 == 0 else 0 for i in range(2 * N)])
    dP = mp.eigsy(((P - P0) + (P - P0).T) / 2, eigvals_only=True)
    ndP = max(abs(dP[i]) for i in range(2 * N))
    B = Vp.T * U                              # coordinates of P U f in the eigenbasis
    res = []
    for th in thetas:
        th = mp.mpf(th)
        T = mp.matrix(len(pos), N)
        for i in range(len(pos)):
            for n in range(N):
                T[i, n] = E[pos[i]] ** (-th) * B[i, 2 * n] * q ** (-th * n)
        G = T.T * T
        ev = mp.eigsy((G + G.T) / 2, eigvals_only=True)
        res.append(sorted(mp.sqrt(abs(ev[i])) for i in range(N))[:3])
    return nL, ndP, res


q, m = 100, '0.99'
thetas = ['0.01', '0.03', '0.05', '0.1', '0.2', '0.4']
z0 = mp.tanh(mp.pi ** 2 / (4 * mp.atanh(mp.mpf(m))))
print("q = %s, m = %s, z_0 = %s, threshold s - 1/2 = log(1/z_0)/log q = %s (limit q -> infinity)" %
      (q, m, mp.nstr(z0, 5), mp.nstr(mp.log(1 / z0) / mp.log(q), 4)))
for N in (6, 12, 18, 24):
    nL, ndP, res = section(q, m, N, thetas, 30 + int(2.6 * N))
    print("N=%2d ||L||=%s ||P-P0||=%s" % (N, mp.nstr(nL, 5), mp.nstr(ndP, 3)))
    for th, v in zip(thetas, res):
        print("      s-1/2=%s r=%.3f z0/r=%.3f : %s" % (th, float(mp.mpf(q) ** (-mp.mpf(th))), float(z0 * mp.mpf(q) ** mp.mpf(th)),
                                                     "  ".join(mp.nstr(x, 4) for x in v)))
    sys.stdout.flush()
