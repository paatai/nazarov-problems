#!/usr/bin/env python3
"""Deterministic check of the mode weights in bigbump_audit_s2.py: Var f(x) = sum of squared weights = 1 on every ring,
and Cov(f(th_i,0), f(th_k,phi)) = sum_mu cos(mu phi) sum_l M[i,l] M[k,l] equals (x.y)^n.  Usage: python3 check_sampler_exact.py"""
import numpy as np
from bigbump_audit_s2 import KostlanS2
for n, h in ((40, 0.5), (400, 0.3), (900, 0.3)):
    K = KostlanS2(n, h=h)
    var = sum((Mm ** 2).sum(axis=1) for Mm in K.M)
    i, k = K.Nt // 5, K.Nt // 4
    phis = np.linspace(0, np.pi, 7)
    cov = np.array([sum(np.cos(mu * p) * (K.M[mu][i] @ K.M[mu][k]) for mu in range(K.mu_max + 1)) for p in phis])
    x = np.array([np.sin(K.th[i]), 0, np.cos(K.th[i])])
    ys = np.array([[np.sin(K.th[k]) * np.cos(p), np.sin(K.th[k]) * np.sin(p), np.cos(K.th[k])] for p in phis])
    ex = (ys @ x) ** n
    print("n=%d Nt=%d Np=%d mu_max=%d: max|Var-1| = %.2e ; max|Cov-(x.y)^n| = %.2e ; cov sample %s" %
          (n, K.Nt, K.Np, K.mu_max, np.abs(var - 1).max(), np.abs(cov - ex).max(), np.round(ex[:3], 4)))
