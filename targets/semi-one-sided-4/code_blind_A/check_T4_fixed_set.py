# Test for Section 8 of the blind reconstruction (evidence only, not used in any proof).
# F is a union of arcs of total length nu, Y = log(1/rho), u = exp(Y(w - nu)) with w = nu + 2 sum_{l>=1} chi_F^(l) z^l, K = exp((1-nu)Y).
# Heads k_1 = ceil(A*Y), k_{l+1} = ceil(theta*k_l).  Printed: loss exponents log(1/dist)/Y (exact distance) and
# log(1/product)/Y (product of Lemma 1).  Section 8 says: both tend to 0 as A grows, for every nu > 0, uniformly in the number of heads.
# In T1 the loss may be as large as r(1-nu).
import numpy as np
from math import ceil, exp, log
rng = np.random.default_rng(1344)

def coefficients(nu, m, Y, n):
    l = rng.dirichlet(np.ones(m))*nu if m > 1 else np.array([nu])
    g = rng.dirichlet(np.ones(m))*(1-nu) if m > 1 else np.array([1-nu])
    starts = np.cumsum(np.concatenate(([0.0], (l+g)[:-1])))
    q = np.arange(1, n+1)
    chi = sum((np.exp(-2j*np.pi*q*a)-np.exp(-2j*np.pi*q*(a+b)))/(2j*np.pi*q) for a, b in zip(starts, l))
    dw = 2*Y*q*chi                                   # coefficients of z*(Y w)'
    u = np.zeros(n+1, complex); u[0] = 1
    for k in range(1, n+1): u[k] = np.dot(dw[:k], u[k-1::-1])/k
    return u

def distance(u, ks):
    n = ks[-1]+1; C = np.zeros((n, len(ks)), complex)
    for a, k in enumerate(ks): C[:k+1, a] = u[k::-1]
    C /= np.linalg.norm(C, axis=0)
    Q, _ = np.linalg.qr(C); e = np.zeros(n, complex); e[0] = 1
    return np.linalg.norm(e-Q@(Q.conj().T@e))

theta = 1.5
print("theta = 1.5, R(theta) = 3; loss exponents: exact distance / product of Lemma 1; heads: number and largest")
for nu in (0.15, 0.3, 0.6):
    for m in (1, 3):
        for Y in (6.0, 10.0):
            row = []
            for A in (0.25, 1, 4, 16):
                ks = [ceil(A*Y)]
                while len(ks) < 6: ks.append(ceil(theta*ks[-1]))
                u = coefficients(nu, m, Y, ks[-1]); s = np.sqrt(np.cumsum(abs(u)**2)); kk = [0]+ks
                d = distance(u, ks)
                pr = np.prod([s[kk[i]-kk[i-1]-1]/s[kk[i]] for i in range(1, len(kk))])
                assert s[-1] <= exp((1-nu)*Y)*(1+1e-9) and d >= pr*(1-1e-6)
                row.append(f"A={A}: {log(1/d)/Y:.3f}/{log(1/pr)/Y:.3f} (6, {ks[-1]})")
            print(f"  nu={nu} arcs={m} Y={Y} T1 loss {3*(1-nu):.2f} | "+" | ".join(row))

# Remark (3) of Section 8: u is replaced by U = g2*u with g2 in H^infinity, |g2| <= 1, g2(0) != 0 (here g2 has zeros in the disc).
print("U = g2*u, g2(z) = (z-0.6)(z+0.3i)/(1.6*1.3), theta = 1.5, 6 heads; loss exponents log(|g2(0)|/dist)/Y / product of Lemma 1")
g2 = np.polynomial.polynomial.polymul([-0.6, 1], [0.3j, 1])/(1.6*1.3)
for nu in (0.15, 0.3, 0.6):
    for Y in (6.0, 10.0):
        row = []
        for A in (0.25, 1, 4, 16):
            ks = [ceil(A*Y)]
            while len(ks) < 6: ks.append(ceil(theta*ks[-1]))
            U = np.convolve(coefficients(nu, 3, Y, ks[-1]), g2)[:ks[-1]+1]; s = np.sqrt(np.cumsum(abs(U)**2)); kk = [0]+ks
            d = distance(U, ks)                          # distance of the constant 1; that of C_0 = g2(0) is |g2(0)| d
            pr = np.prod([s[kk[i]-kk[i-1]-1]/s[kk[i]] for i in range(1, len(kk))])
            assert s[-1] <= exp((1-nu)*Y)*(1+1e-9) and d >= pr*(1-1e-6)
            row.append(f"A={A}: {log(1/d)/Y:.3f}/{log(1/pr)/Y:.3f}")
        print(f"  nu={nu} arcs=3 Y={Y} | "+" | ".join(row))
