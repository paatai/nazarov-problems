"""Explicit constant C_4 in the normalisation lemma (paper, Lemma lem:normalise, M = 4), Step 4 made quantitative.

Setting (Section 6 of blind_reconstruction_C.md): h_L = 1 + f1, eta = ||f1||_{C^4} <= eta0, a_i = ||f1^(i)||_oo.
Paper Steps 1-3 give Y = Y_z, |z| = nu <= 3 eta, and t = pi / int_0^pi h_{e^Y L}.  After a rotation, chi = 0 and
  h_{e^Y L} = N (1 + f1 o vartheta),  N = p^(1/2),  vartheta' = 1/p,  p = cosh 2nu + sinh 2nu cos 2theta.
With sigma = sinh 2nu <= 2 nu s2 (s2 = sinh(2nu0)/(2nu0)), E = e^{nu0}, |p^(j)| <= 2^j sigma, 1/p <= E^2:
  bounds n_j >= sup|(N-1)^(j)|/nu,  T_j >= sup|vartheta^(j)|,  then Faa di Bruno + Leibniz, linear in (a_0..a_4).
Result: ||f||_{C^4} <= C_4 eta for every eta <= eta0.
"""
from math import comb
from mpmath import iv
from ia import I, hi, lo, sinh


def C4(eta0, verbose=True):
    eta0 = I(eta0)
    nu0 = 3 * eta0
    E = iv.exp(nu0)
    s2 = sinh(2 * nu0) / (2 * nu0)
    sg = lambda k: 2 * s2 * (2 * nu0 * s2)**(k - 1)        # sigma^k <= nu * sg(k)
    # (N - 1)^(j) / nu
    n = [None] * 5
    n[0] = (E - 1) / nu0
    n[1] = E * sg(1)
    n[2] = 2 * E * sg(1) + E**3 * sg(2)
    n[3] = 4 * E * sg(1) + 6 * E**3 * sg(2) + 3 * E**5 * sg(3)
    n[4] = 8 * E * sg(1) + 28 * E**3 * sg(2) + 36 * E**5 * sg(3) + 15 * E**7 * sg(4)
    # sup |N^(j)|  (absolute, j >= 1 uses nu <= nu0), sup N <= E
    Nsup = [E] + [n[j] * nu0 for j in range(1, 5)]
    # vartheta derivatives
    sig0 = sinh(2 * nu0)
    T1 = E**2
    T2 = E**4 * 2 * sig0
    T3 = 4 * E**4 * sig0 + 8 * E**6 * sig0**2
    T4 = 8 * E**4 * sig0 + 48 * E**6 * sig0**2 + 48 * E**8 * sig0**3
    # g = f1 o vartheta: G[i] = coefficient vector over (a0..a4) bounding ||g^(i)||
    z = [I(0)] * 5

    def vec(**kw):
        v = list(z)
        for k, val in kw.items():
            v[int(k[1])] = val
        return v
    G = [vec(a0=I(1)),
         vec(a1=T1),
         vec(a2=T1**2, a1=T2),
         vec(a3=T1**3, a2=3 * T1 * T2, a1=T3),
         vec(a4=T1**4, a3=6 * T1**2 * T2, a2=4 * T1 * T3 + 3 * T2**2, a1=T4)]
    # sum_j ||(N g)^(j)||  <=  sum_j sum_i C(j,i) Nsup[j-i] G[i]
    c = list(z)
    for j in range(5):
        for i in range(j + 1):
            for k in range(5):
                c[k] = c[k] + comb(j, i) * Nsup[j - i] * G[i][k]
    cmax = max(ck.b for ck in c)
    sumn = sum(n, I(0))
    # mean(N) = perimeter(e^Y B)/(2 pi) >= 1 (area pi, isoperimetric), mean(N) <= sqrt(mean p) = sqrt(cosh 2nu) (Jensen):
    # |mean h_{e^Y L} - 1| <= (sqrt(cosh 2nu) - 1) + E a0 <= m1 * eta,   mean h_{e^Y L} >= 1 - E eta0.
    m1 = (iv.sqrt((iv.exp(2 * nu0) + iv.exp(-2 * nu0)) / 2) - 1) / eta0 + E
    t = 1 / (1 - E * eta0)
    C = t * (3 * sumn + iv.mpf(cmax) + m1)
    if verbose:
        print(f"eta0 = {float(eta0.b):.3g}: n_j <= {[round(hi(x), 4) for x in n]}, sum = {hi(sumn):.4f}")
        print(f"   coefficients of a_i in sum_j ||(N g)^(j)||: {[round(hi(x), 5) for x in c]}")
        print(f"   |t - 1| <= t * {hi(m1):.4f} eta,  t <= {hi(t):.6f}")
        print(f"   ==> C_4 <= {hi(C):.4f}")
    return C


if __name__ == "__main__":
    for e0 in ["1e-4", "1e-3", "0.01", "0.06"]:
        C4(e0)
    for G4, e0 in [("0.01", "1e-4")]:
        C = C4(e0, verbose=False)
        g4 = I(e0)
        print(f"gamma_4 = {e0}: C_4(eta0={e0}) * gamma_4 <= {hi(C * g4):.6f} <= Gamma_4 = {G4}: {(C * g4).b <= I(G4).a}")
