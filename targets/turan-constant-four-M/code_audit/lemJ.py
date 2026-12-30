# Curated by Paata Ivanisvili
# Test of Lemma J (= Lemma 4.1) with own code: largest value of  l!(k-1-l)!|D_l| / ( |beta|^{k-1} L^{k-1-l} prod m_s ),  claim <= 1;
# also the same quotient with the factors 2 in L removed (L1 = mu_* + sum 1/m_s + (k-1)/|beta|), to see how much room there is.
import mpmath as mp, numpy as np, sys, math
from w_test import wron_poly
mp.mp.dps = 40

def derivs(pol, mu, z, order):
    """values f_j^{(r)}(z), r = 0..order, for f_j = P_j e^{i mu_j z}"""
    k = len(mu); cur = [[mp.mpc(complex(c)) for c in p] for p in pol]; out = []
    for r in range(order+1):
        out.append([mp.polyval(list(reversed(cur[j])), z)*mp.expj(mu[j]*z) for j in range(k)])
        nxt = []
        for j in range(k):
            p = cur[j]; dp = [i*p[i] for i in range(1, len(p))]+[mp.mpc(0)]
            nxt.append([dp[i]+1j*mu[j]*p[i] for i in range(len(p))])
        cur = nxt
    return out

def test(mu, pol, a, b):
    k = len(mu); d = sum(len(p)-1 for p in pol)
    w = wron_poly([float(m) for m in mu], pol)[:d+1]; c = mp.mpc(complex(w[d]))
    t = [mp.mpc(z) for z in mp.polyroots([mp.mpc(complex(z)) for z in reversed(w)], maxsteps=300, extraprec=300)] if d else []
    F = derivs(pol, mu, a, k-1); fb = derivs(pol, mu, b, 0)[0]; beta = b-a
    ms = [max(abs(a-s), abs(b-s)) for s in t]; mstar = max(abs(m) for m in mu)
    L = 2*mstar+2*sum(1/m for m in ms)+(k-1)/abs(beta); L1 = mstar+sum(1/m for m in ms)+(k-1)/abs(beta)
    pm = mp.mpf(1)
    for m in ms: pm *= m
    res = []
    for l in range(k):
        A = mp.matrix(k, k)
        for r in range(k):
            for j in range(k): A[r, j] = fb[j] if r == l else F[r][j]
        D = abs(mp.det(A)/c)
        res.append((float(mp.factorial(l)*mp.factorial(k-1-l)*D/(abs(beta)**(k-1)*L**(k-1-l)*pm)), float(mp.factorial(l)*mp.factorial(k-1-l)*D/(abs(beta)**(k-1)*L1**(k-1-l)*pm))))
    return res

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
    for k in (2, 3, 4, 5):
        W = np.zeros((k, 2))
        for it in range(N):
            degs = rng.integers(0, 4 if k < 4 else 3, size=k)
            mu = [mp.mpf(float(v)) for v in rng.normal(size=k)*10**rng.uniform(-1.5, 1.5)]
            if min(abs(mu[i]-mu[j]) for i in range(k) for j in range(i)) < 1e-2*max(abs(m) for m in mu): continue
            pol = [(rng.normal(size=dd+1)+1j*rng.normal(size=dd+1))*10**rng.uniform(-1, 1, size=dd+1) for dd in degs]
            a = mp.mpf(float(rng.normal())); b = a+mp.mpf(float(10**rng.uniform(-1.5, 1.5)*rng.choice([-1, 1])))
            W = np.maximum(W, np.array(test(mu, pol, a, b)))
        print("k", k, "largest quotient for l=0..k-1 (claim <= 1):", np.round(W[:, 0], 5), "| without the factors 2:", np.round(W[:, 1], 5), flush=True)
