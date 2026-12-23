# Lemma 2.2 says: S < 1 excludes a common solution. So for true zero sets of functions p in V_Q
# the number S must be >= 1 for every M > max|mu_k| and every rho > 0. Exact S (sampled maxima), 50 digits.
import mpmath as mp
from math import factorial
mp.mp.dps = 50
def prod(it):
    p = mp.mpf(1)
    for a in it: p *= a
    return p
def dd1(pts):
    s = mp.mpf(0)
    for i, a in enumerate(pts): s += mp.exp(a)/prod(a-b for k, b in enumerate(pts) if k != i)
    return s
def S(mu, zz, M, rho, K=36):
    n, N = len(mu), len(zz)
    c = [mp.expjpi(2*(mp.mpf(i)+mp.mpf('0.21'))/K) for i in range(K)]
    q = [abs(prod(M*e-a for a in mu)) for e in c]; b = [abs(prod(rho*e-a for a in zz)) for e in c]
    Phi = mp.mpf(0)
    for iz in range(0, K, 2):
        for iw in (iz, K//2):                      # w with Re(zeta w) large, and another direction
            z = M*c[iz]; w = rho*mp.conj(c[iz]) if iw == iz else rho*c[iw]
            x = [mp.re(z*a) for a in [w]+zz]
            x = [v+mp.mpf(10)**-6*k*(k+1) for k, v in enumerate(x)]   # separates coincident nodes
            Phi = max(Phi, factorial(N)*dd1(x))
    return max(q)/min(q)*max(b)/rho**N*Phi*sum((n-k)*(M*rho)**(N-k)*mp.mpf(factorial(k))/factorial(N) for k in range(n))
def centre(v):
    m = sum(v)/len(v); return [a-m for a in v]
I = mp.mpc(0, 1); w3 = mp.expjpi(mp.mpf(2)/3)
j1, j2 = mp.besseljzero(1.5, 1), mp.besseljzero(1.5, 2)
G = lambda x: 2*mp.cos(mp.sqrt(3)*x/2)+mp.exp(-3*x/2)      # e^{z}+e^{wz}+e^{w^2 z} at z=-x (times e^{-x/2})
R1 = mp.findroot(G, 1.85); R2 = mp.findroot(G, 5.44)
ray = [mp.expjpi(mp.mpf(2*k+1)/3) for k in range(3)]
sets = {
 'sin z, 2 zeros': ([I, -I], [mp.mpf(0), mp.pi]),
 'sin z, 5 zeros': ([I, -I], [mp.pi*k for k in range(5)]),
 '(e^{iz}-1)^2 e^{-iz}, 3 double zeros': ([I, 0*I, -I], [2*mp.pi*k for k in (0, 0, 1, 1, 2, 2)]),
 'z^2 j_1(z), triple zero and next zero': ([I, I, -I, -I], [mp.mpf(0)]*3+[j1]),
 'z^2 j_1(z), 7 zeros': ([I, I, -I, -I], [mp.mpf(0)]*3+[j1, -j1, j2, -j2]),
 'e^z+e^{wz}+e^{w^2 z}, 3 zeros': ([mp.mpc(1), w3, w3**2], [R1*e for e in ray]),
 'e^z+e^{wz}+e^{w^2 z}, 6 zeros': ([mp.mpc(1), w3, w3**2], [R*e for R in (R1, R2) for e in ray]),
}
for name, (mu, zz) in sets.items():
    mu, zz = centre([mp.mpc(a) for a in mu]), centre([mp.mpc(a) for a in zz])
    best = None
    for a in range(1, 13):
        M = mp.mpf('1.05')*mp.mpf('1.35')**(a-1)
        for b in range(0, 14):
            rho = mp.mpf('0.15')*mp.mpf('1.6')**b
            v = S(mu, zz, M, rho)
            if best is None or v < best[0]: best = (v, M, rho)
    print('%-40s n=%d N=%d  min S = %-8s at M=%s rho=%s' % (name, len(mu), len(zz), mp.nstr(best[0], 5), mp.nstr(best[1], 4), mp.nstr(best[2], 4)))
