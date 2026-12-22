# Curated by Paata Ivanisvili
"""Remark 3.5 of constructor_A.md: inequality (3.1), ||P_+(conj(delta) z^y p)|| >= b ||p|| Gamma(y) for all polynomials p of degree <= w, for delta=psi.
Example of audit_hostile_A.md, Section 8.5(b): F^c = comb of density beta, period 1/T on the arc I_1=[0,1/H] and period 1/P, P>y, on the rest, w=2,
H about 7 exp(M/2).  Printed: the best b^2 = lambda_min(G([y,y+2]))/Gamma(y)^2 and the bound 17/(6 Gamma(y)^2) from p=(z-1)^2 (limit T->infinity)."""
import numpy as np


def comb(a, b, P, beta, k):                           # Fourier coefficients of the indicator of {t in [a,b): {Pt}<beta}, a,b multiples of 1/P
    i0, i1 = round(a*P), round(b*P); r = np.exp(-2j*np.pi*k/P)
    with np.errstate(all="ignore"):
        s = np.where(k % P == 0, i1-i0, np.exp(-2j*np.pi*(k*i0 % P)/P)*(1-np.exp(-2j*np.pi*(k*(i1-i0) % P)/P))/(1-r))
    return s*(1-np.exp(-2j*np.pi*k*beta/P))/(2j*np.pi*k)


beta = .2
for M in (2, 4, 6):
    l = M/beta; H = int(round(7*np.exp(M/2))); T = 2*H; J = 4*M; y = int((J+.5)*T); P = (J+3)*T; n = y+3
    k = np.arange(1, n+1); c = np.zeros(n+1, complex); c[1:] = -(comb(0, 1/H, T, beta, k)+comb(1/H, 1, P, beta, k))
    d = np.zeros(n+1, complex); d[0] = 1; jc = np.arange(n+1)*c
    for i in range(1, n+1):
        d[i] = 2*l*np.dot(jc[1:i+1], d[i-1::-1])/i
    V = np.zeros((3, n+1), complex)
    for i in range(3):
        V[i, :y+i+1] = np.conj(d[y+i::-1])
    G = V.conj()@V.T; g2 = G[0, 0].real
    print("M=%d H=%d T=%d y=%d: Gamma(y)^2=%.4g  best b^2=%.3e  bound 17/(6 Gamma^2)=%.3e" % (M, H, T, y, g2, np.linalg.eigvalsh(G)[0]/g2, 17/(6*g2)))
