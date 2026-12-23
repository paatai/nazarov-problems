# Curated by Paata Ivanisvili
"""Common routines: Taylor coefficients of psi=exp(2l sum_{k>=1} chi_F^(k) z^k) for a union of arcs, Gram matrices of the reversed partial sums."""
import mpmath as mp


def psi_coeffs(arcs, l, n):
    c = [mp.mpc(0)]+[sum((mp.expjpi(-2*k*a)-mp.expjpi(-2*k*b)) for a, b in arcs)/(2j*mp.pi*k) for k in range(1, n+1)]
    d = [mp.mpc(1)]
    for k in range(1, n+1):
        d.append(2*l*sum(j*c[j]*d[k-j] for j in range(1, k+1))/k)
    return d


def G(d, S):
    return mp.matrix([[sum(mp.conj(d[s-m])*d[t-m] for m in range(min(s, t)+1)) for t in S] for s in S])


def ld(d, S):
    return mp.log(mp.re(mp.det(G(d, S)))) if S else mp.mpf(0)
