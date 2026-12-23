# Curated by Paata Ivanisvili
# Independent end-to-end check of a certificate file written by sos_exact.py:
# for random real f on R^m (m = 2, 3) with Hermite degrees in [d, D] compare
#   (1) E f^3 Lf - lam E f^4  by Gauss-Hermite quadrature from the Hermite coefficients, and
#   (2) sum_{l,j} sum_{I,J} B[I,J] <T^_I, K_{l,j} T^_J>, computed directly from the symmetric tensors T_n of f:
#       T_I = T_a x_k T_b (k indices contracted), T^_I = (T_I with the first p legs placed on the subset S)_S,
#       K_{l,j} = W^T P W, P = orthogonal projection of functions on j-subsets onto harmonic functions (computed by linear
#       algebra as the kernel of the down map), W = inclusion maps. No closed formula of sos_exact.py is used here.
# usage: python3 verify_cert.py cert.json m
import sys
import json
import itertools
from math import factorial, sqrt
import numpy as np
from scipy.special import roots_hermitenorm

cert = json.load(open(sys.argv[1]))
m = int(sys.argv[2])
d, D, lam = cert["d"], cert["D"], None
num, den = cert["lambda"].split("/")
lam = int(num) / int(den)
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 0)

# random f: coefficients c_alpha of normalized Hermite functions h_alpha, |alpha| in [d, D]
alphas = [al for al in itertools.product(range(D + 1), repeat=m) if d <= sum(al) <= D]
coef = {al: rng.standard_normal() * 3.0 ** (-(sum(al) - d) / 2) for al in alphas}
# symmetric tensors: f_n = :<T_n, x^n>:, h_alpha = :x^alpha:/sqrt(alpha!), so T_n[word] = c_alpha sqrt(alpha!)/n! * (n!/alpha!)/... :
# :<T, x^n>: = sum_words T[word] :x^word:, and :x^alpha: = sqrt(alpha!) h_alpha, number of words of type alpha = n!/alpha!
T = {}
for n in range(d, D + 1):
    t = np.zeros((m,) * n)
    for word in itertools.product(range(m), repeat=n):
        al = tuple(word.count(i) for i in range(m))
        if al in coef:
            cnt = factorial(n)
            for a in al:
                cnt //= factorial(a)
            af = np.prod([factorial(a) for a in al])
            t[word] = coef[al] / sqrt(af) / cnt
    T[n] = t

# (1) quadrature
Q = 2 * D + 1
x, w = roots_hermitenorm(Q); w = w / w.sum()
H = np.zeros((D + 1, Q)); H[0] = 1; H[1] = x
for a in range(1, D): H[a + 1] = (x * H[a] - sqrt(a) * H[a - 1]) / sqrt(a + 1)
grid = np.array(list(itertools.product(range(Q), repeat=m)))
W = np.prod(w[grid], axis=1)
f = np.zeros(len(grid)); Lf = np.zeros(len(grid))
for al, c in coef.items():
    v = np.ones(len(grid))
    for r in range(m): v = v * H[al[r]][grid[:, r]]
    f += c * v; Lf += sum(al) * c * v
lhs = float((W * f**3 * Lf).sum() - lam * (W * f**4).sum())


# (2) direct channel forms
def contract(A, B, k):
    a, b = A.ndim, B.ndim
    return np.tensordot(A, B, axes=(list(range(a - k, a)), list(range(b - k, b)))) if k else np.multiply.outer(A, B)


def harmonic_projection(l, j):
    subs = [frozenset(s) for s in itertools.combinations(range(l), j)]
    if j == 0:
        return subs, np.ones((1, 1))
    lower = [frozenset(s) for s in itertools.combinations(range(l), j - 1)]
    li = {s: i for i, s in enumerate(lower)}
    M = np.zeros((len(lower), len(subs)))
    for c, s in enumerate(subs):
        for e in s:
            M[li[s - {e}], c] = 1
    U, sv, Vt = np.linalg.svd(M, full_matrices=True)
    null = Vt[np.sum(sv > 1e-9):]
    return subs, null.T @ null


rhs = 0.0
smallest = np.inf
for key, blk in cert["blocks"].items():
    l, j = map(int, key.split(","))
    idx = [tuple(t) for t in blk["index"]]
    B = np.array([[float(int(s.split("/")[0]) / int(s.split("/")[1]) if "/" in s else int(s)) for s in row] for row in blk["B"]])
    subs_j, P = harmonic_projection(l, j)
    Wmaps = {}
    That = []
    ps = []
    for (a, b, k) in idx:
        p, q = a - k, b - k
        ps.append(p)
        if p not in Wmaps:
            subs_p = [frozenset(s) for s in itertools.combinations(range(l), p)]
            Wm = np.array([[1.0 if r <= s else 0.0 for s in subs_p] for r in subs_j])
            Wmaps[p] = (subs_p, Wm)
        C = contract(T[a], T[b], k)          # shape (m,)*(p+q), first p legs from vertex 1
        subs_p, _ = Wmaps[p]
        arr = []
        for s in subs_p:
            pos1 = sorted(s); pos2 = [r for r in range(l) if r not in s]
            order = [0] * l
            for t_, r in enumerate(pos1): order[r] = t_
            for t_, r in enumerate(pos2): order[r] = p + t_
            arr.append(np.transpose(C, order).ravel())
        That.append(np.array(arr))
    # normalization of the kernel used in sos_exact.py: h(t)/h(j) with h/h(j) = 1 at t = j; the projection P has P(R,R) = dim/|J|
    scaleP = P[0, 0]
    n = len(idx)
    Gm = np.zeros((n, n))
    for I in range(n):
        for J in range(n):
            K = Wmaps[ps[I]][1].T @ P @ Wmaps[ps[J]][1] / scaleP
            Gm[I, J] = np.sum(K * (That[I] @ That[J].T))
    val = float(np.sum(B * Gm))
    rhs += val
    smallest = min(smallest, np.linalg.eigvalsh((B + B.T) / 2)[0])
print("cert %s, m=%d: E f^3 Lf - lam E f^4 = %.12f (quadrature); sum of channel forms = %.12f; difference %.2e; smallest eigenvalue of all B: %.3e"
      % (sys.argv[1], m, lhs, rhs, lhs - rhs, smallest))
