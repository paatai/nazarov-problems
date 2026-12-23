# Curated by Paata Ivanisvili
# Illustration of Sections 1 and 7 of blind_reconstruction_A.md (evidence only).
# Model: M = { e_i, e_i + r : i = 1,2,3 }, 6 vectors of rank 4, beta(M) = 2/3, so the threshold of Theorem 4(b) is p > 1/3.
# (1) frequency with which a random set with n^p elements contains such a configuration (three disjoint pairs with the same difference);
# (2) for one copy in a random set: measure of {|P| < eta |P|_2} on T against the measure of {|Q| < eta |c|_2} on T^4;
# (3) Lemma 1 for the pair (P, Q) with the constants of the lemma.
import numpy as np
rng = np.random.default_rng(2)

def triple(A):
    """three disjoint pairs with the same difference, or None"""
    A = np.sort(A); D = (A[None, :] - A[:, None])[np.triu_indices(len(A), 1)]; I, J = np.triu_indices(len(A), 1)
    o = np.argsort(D, kind="stable"); D = D[o]; b = np.flatnonzero(np.r_[True, D[1:] != D[:-1]]); l = np.diff(np.r_[b, len(D)])
    for k in np.flatnonzero(l >= 3):
        used, pairs = set(), []
        for q in o[b[k]:b[k] + l[k]]:
            if I[q] not in used and J[q] not in used: used |= {I[q], J[q]}; pairs.append((A[I[q]], A[J[q]]))
        if len(pairs) >= 3: return pairs[:3]
    return None

for p in (0.20, 0.28, 0.45):
    row = []
    for n in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
        N = int(n ** p); T = 60
        row.append(np.mean([triple(rng.choice(n, N, replace=False) + 1) is not None for _ in range(T)]))
    print("p = %.2f: frequency of the configuration for n = 1e4..1e7:" % p, np.round(row, 2))

n = 10 ** 6; A = rng.choice(n, int(n ** .55), replace=False) + 1; pr = triple(A)
b = np.array([1, 1, 1.0]); c = np.r_[b, -b]                                   # Q = (sum b_i e(y_i)) (1 - e(y_4)) : a double zero set
fr = np.array([q[0] for q in pr] + [q[1] for q in pr], float); nc = np.linalg.norm(c); K = 4 * 10 ** 6
x = rng.random(K); P = abs(sum(ci * np.exp(2j * np.pi * ((f * x) % 1)) for ci, f in zip(c, fr))) / nc
y = rng.random((4, K)); Q = abs(np.exp(2j * np.pi * y[:3]).sum(0)) * abs(1 - np.exp(2j * np.pi * y[3])) / nc
print("frequencies of P:", fr.astype(int))
for eta in (.4, .2, .1, .05): print("eta = %.2f: measure on T %.4f, on T^4 %.4f" % (eta, (P < eta).mean(), (Q < eta).mean()))
s = 6
for eta, tau in ((.9, .3), (.9, .1), (.5, .1)):
    lam = np.log(1 / tau); D = int(np.ceil(s * lam / eta ** 2)); e1 = eta / 2 / lam ** .5
    phi = lambda u: (1 - u * u / s) ** D
    print("Lemma 1, eta %.1f tau %.1f D %d eta1 %.3f: P(u2 <= eta1^2) = %.4f, E phi: %.5f and %.5f, bound %.4f" % (eta, tau, D, e1, (Q <= e1).mean(), phi(P).mean(), phi(Q).mean(), 2 * (P < eta).mean() + 2 * tau))
