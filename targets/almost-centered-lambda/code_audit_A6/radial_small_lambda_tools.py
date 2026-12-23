# Curated by Paata Ivanisvili
"""setup and descent of radial_small_lambda.py, for import"""
import numpy as np
from radial_minimize import kernels, J_and_grad

def setup(lam, T, dl):
    n = int(round(T/dl)); K, lo = kernels(lam, dl); L = np.zeros((len(K), n))
    for m in range(K.shape[1]): L[:, (m - lo) % n] += K[:, m]
    KF = np.fft.rfft(L, axis=1); return n, KF, np.conj(KF)

def descend(psi, KF, KFc, iters, lr0):
    best = (9e9, None); m, v = np.zeros_like(psi), np.zeros_like(psi)
    for it in range(iters):
        J, G = J_and_grad(psi, KF, KFc)
        if J < best[0]: best = (J, psi.copy())
        m = .9*m + .1*G; v = .999*v + .001*G*G
        psi = psi - lr0*(1 - it/iters)**1.5*m/(np.sqrt(v) + 1e-14)
    return best
