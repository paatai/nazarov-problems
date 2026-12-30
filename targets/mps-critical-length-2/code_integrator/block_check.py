# Curated by Paata Ivanisvili
# Test of the one-block lemma (evidence only): h = u + v on I, int|u|^2 <= 4n, int|v| <= 9[(a+1/n)log L + (na)^-3].
import numpy as np
from math import log, pi

def coeffs(n):
    p = np.ones(n)
    q = np.convolve(p, p)
    return np.convolve(q, q) / n**3          # c_0,...,c_{4n-4}

def block(L, n, a, t):
    """h(t) summed directly from its frequencies iP+l and real coefficients (-1)^(i+l) c_i."""
    P = L + 1 - a
    c = coeffs(n)
    i = np.arange(4*n - 3); l = np.arange(L)
    A = np.exp(2j*pi*np.outer(t, i*P)) @ (c * (-1.0)**i)
    B = np.exp(2j*pi*np.outer(t, l)) @ ((-1.0)**l)
    return A * B

def product(L, n, a, tau):
    P = L + 1 - a
    y = P*tau + a/2
    s = np.sin(pi*y)
    D = np.where(np.abs(s) < 1e-12, n, (np.sin(pi*n*y)/np.where(np.abs(s) < 1e-12, 1, s))**4 / n**3)
    st = np.sin(pi*tau)
    E = np.where(np.abs(st) < 1e-14, L, np.abs(np.sin(pi*L*tau))/np.where(np.abs(st) < 1e-14, 1, st))
    return D, np.abs(E)

# 1. identity |h(tau-1/2)| = |D_n(P tau+a/2)| |E(tau)|
rng = np.random.default_rng(1)
for (L, n, a) in [(2, 1, .5), (4, 3, .3), (16, 7, .1), (32, 20, .5), (64, 5, .01)]:
    tau = rng.random(400)
    D, E = product(L, n, a, tau)
    print("identity", L, n, a, np.max(np.abs(np.abs(block(L, n, a, tau - .5)) - D*E)))

# 2. the two bounds
print(" L      n     a      int|u|^2/(4n)   int|v|/bound    int|h|")
worst = [0, 0]
for L in [2, 4, 8, 32, 128, 1024, 8192]:
    for n in [1, 2, 5, 20, 80]:
        for a in [.5, .2, .05, .01]:
            P = L + 1 - a
            M = int(min(4e6, 400*n*P)) + 1
            tau = (np.arange(M) + .5)/M
            D, E = product(L, n, a, tau)
            U = D*np.minimum(E, pi/2); V = D*np.maximum(E - pi/2, 0)
            r1 = np.mean(U**2)/(4*n)
            r2 = np.mean(V)/(9*((a + 1/n)*log(L) + (n*a)**-3))
            worst = [max(worst[0], r1), max(worst[1], r2)]
            if (n, a) in [(20, .2), (80, .05), (5, .5)]:
                print("%5d %5d %5.2f   %10.4f    %10.5f   %10.4f" % (L, n, a, r1, r2, np.mean(D*E)))
print("largest quotients", worst)
