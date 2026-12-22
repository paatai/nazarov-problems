# Curated by Paata Ivanisvili
# Proposition D of constructor_A.md: symmetric chain x - v_0 - ... - v_L - y (plus an edge x - y), killed at y only; q(v_i) = b 2^i, b chosen so that ||T|| = rho.
import numpy as np

def example(rho, L):
    n = L + 3; y = n - 1; Lam = 2.0**(L + 1)*L; Q = np.zeros((n, n))
    def edge(i, j, c):
        Q[i, j] += c; Q[j, i] += c; Q[i, i] -= c; Q[j, j] -= c
    edge(0, 1, 1.0); edge(0, y, float(L)); edge(L + 1, y, 2.0**L); Q[y, y] -= Lam
    for i in range(L): edge(1 + i, 2 + i, 2.0**(i + 1))
    G = np.linalg.inv(-Q); G0 = np.linalg.inv(-Q[:-1, :-1])
    r = L/(L + 1); i = np.arange(L + 1); m = np.maximum.outer(i, i)
    err = np.abs(G0[1:, 1:] - (2.0**-m - r/(1 + r)*np.outer(2.0**-i, 2.0**-i))).max()
    om = np.zeros(n); om[1:L + 2] = 2.0**i; s = np.sqrt(om)
    norm1 = np.linalg.norm(s[:, None]*G*s[None], 2); b = rho/norm1; om *= b
    mean = (G[0]*om).sum(); gauge = np.linalg.solve(np.eye(n) - G*om[None], np.ones(n))[0]
    assert 0.5 <= norm1 <= 7 and mean <= 4*rho and gauge >= np.exp(rho*(L + 1)/14)/(L + 1) and np.ptp(G[:, y])*Lam < 1e-9
    return norm1, b, mean, gauge, err

for rho, L in [(.3, 20), (.3, 48), (.6, 30), (.6, 48), (.9, 20), (.9, 40)]:
    print("rho=%.1f L=%d  ||T||/b=%.4f b=%.4f  E A=%.5f  E exp(A)=%.4f  (formula for G^0: error %.1e)" % ((rho, L) + example(rho, L)))
