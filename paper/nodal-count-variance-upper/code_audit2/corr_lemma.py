# Curated by Paata Ivanisvili
# Audit 2.  (A) Lemma 2.3 for random isotropic symmetric tensors: largest ratio |E W_qF W_qF'| / (kappa^(q-2) tau ||W_qF|| ||W_qF'||), must be <= 1.
#           (B) without isotropy the factor tau is lost: largest ratio for general symmetric tensors (may exceed 1).
#           (C) Section 7.3: the maximum over symmetric tensors against the program's value for larger K.
# usage: python3 corr_lemma.py
import itertools
import numpy as np
from scipy.special import jv
from order4_sym import gram
rng = np.random.default_rng(5)
def tensor(q, K, iso):
    P = rng.normal(size=(2*K+1,)*q); P = sum(np.transpose(P, p) for p in itertools.permutations(range(q)))
    if iso: s = sum(np.arange(-K, K+1).reshape([-1 if i == j else 1 for j in range(q)]) for i in range(q)); P = np.where(s == 0, P, 0)
    return P/np.linalg.norm(P)
def best(q, K, D, iso):
    """alternating maximization of <T^(x)q Phi, Phi'> over (isotropic) symmetric unit tensors"""
    T = np.array([[jv(j-k, D) for k in range(-K, K+1)] for j in range(-K, K+1)]); ka = np.linalg.norm(T, 2); ta = max((T**2).sum(0).max(), (T**2).sum(1).max()); m = 0
    s = sum(np.arange(-K, K+1).reshape([-1 if i == j else 1 for j in range(q)]) for i in range(q))
    for _ in range(6):
        P = tensor(q, K, iso)
        for it in range(60):
            A = P
            for i in range(q): A = np.moveaxis(np.tensordot(T if it % 2 == 0 else T.T, A, axes=(0, i)), 0, i)
            if iso: A = np.where(s == 0, A, 0)
            v = np.linalg.norm(A); P = A/v
        m = max(m, v)
    return m/(ka**(q-2)*ta), ka, ta
for q, K in ((2, 4), (3, 4), (4, 3)):
    print("q = %d, K = %d:" % (q, K), "  ".join("D=%-5g iso %.3f general %.3f" % (D, best(q, K, D, True)[0], best(q, K, D, False)[0]) for D in (2., 7., 20., 100., 1000.)), flush=True)
for (n, K), v in {(40, 6): 1579.83, (80, 6): 2211.25, (160, 6): 2861.92, (80, 8): 3822.32}.items():
    s = np.linalg.eigvalsh(gram(n, K, True)[0])[-1]; print("n = %d, K = %d: symmetric %.2f, program*(n+1)/n %.2f, /(K^3(1+log_+)) %.3f" % (n, K, s, v*(n+1)/n, s/(K**3*(1+max(np.log(n/K**2), 0)))), flush=True)
