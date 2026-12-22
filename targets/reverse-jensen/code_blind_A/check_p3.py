"""Evidence (not proof) for P3: the cycle 0-1-...-n with edges delta and one weak edge {0,n} of weight n*delta^n.

mpmath, 80 digits.  G = (I-W)^{-1}, q = beta = rho/||G||, x = 0, y = n.
 mean  = beta * G^2(0,n)/G(0,n),    expo = ((1-beta)I - W)^{-1}(0,n)/G(0,n).
The exponential moment is computed a second time from the conditioned chain itself: rates W(i,j)h(j)/h(i), killing rate 1/h(n) at n only.
The quasi-metric constant of the chain is printed too: it must blow up when R does.
"""
import mpmath as mp

mp.mp.dps = 80


def example(n, delta, rho):
    delta = mp.mpf(delta)
    W = mp.zeros(n + 1)
    for i in range(n):
        W[i, i + 1] = W[i + 1, i] = delta
    W[0, n] = W[n, 0] = n * delta ** n
    I = mp.eye(n + 1)
    G = mp.inverse(I - W)
    normW = max(abs(e) for e in mp.eigsy(W, eigvals_only=True))
    evmax = max(mp.eigsy(W, eigvals_only=True))
    normG = 1 / (1 - evmax)
    beta = mp.mpf(rho) / normG
    G2 = G * G
    mean = beta * G2[0, n] / G[0, n]
    expo = mp.inverse((1 - beta) * I - W)[0, n] / G[0, n]
    # conditioned chain: f(w) = E_w exp(beta * lifetime) solves ((1-beta) I - W^h) f = k^h
    h = [G[i, n] for i in range(n + 1)]
    Wh = mp.matrix(n + 1)
    for i in range(n + 1):
        for j in range(n + 1):
            Wh[i, j] = W[i, j] * h[j] / h[i]
    kh = mp.matrix(n + 1, 1)
    for i in range(n + 1):
        kh[i] = 1 - sum(Wh[i, j] for j in range(n + 1))
    f = mp.lu_solve((1 - beta) * I - Wh, kh)
    assert abs(f[0] - expo) < mp.mpf(10) ** (-20) * expo
    assert all(abs(kh[i]) < mp.mpf(10) ** (-40) for i in range(n)) and abs(kh[n] - 1 / h[n]) < mp.mpf(10) ** (-40)
    # best constant kappa' in the modification-free four-point condition  G(u,v)G(w,y) ^ G(v,w)G(u,y) <= kappa' G(u,w)G(v,y)
    kap = 0
    for u in range(n + 1):
        for v in range(n + 1):
            for w in range(n + 1):
                for y in range(n + 1):
                    kap = max(kap, min(G[u, v] * G[w, y], G[v, w] * G[u, y]) / (G[u, w] * G[v, y]))
    return normW, beta, mean, expo, kap


if __name__ == "__main__":
    print(" rho   n  delta     beta      mean/rho   E[e^A]        limit (1-rho)^(-n-1)/(n+1)   4-point constant")
    for rho, n in ((0.5, 6), (0.5, 12), (0.5, 18), (0.2, 18), (0.2, 26), (0.9, 5)):
        for delta in ("1e-3", "1e-5"):
            _, beta, mean, expo, kap = example(n, delta, rho)
            lim = (1 - mp.mpf(rho)) ** (-n - 1) / (n + 1)
            assert mean <= 3 * mp.mpf(rho) * (1 + mp.mpf(10) ** -60) or delta == "1e-3"
            print(f"{rho:4.2f} {n:3d}  {delta}  {mp.nstr(beta, 8):>10s} {mp.nstr(mean / rho, 6):>9s}  {mp.nstr(expo, 8):>12s}  {mp.nstr(lim, 8):>12s}   {mp.nstr(kap, 4)}")
