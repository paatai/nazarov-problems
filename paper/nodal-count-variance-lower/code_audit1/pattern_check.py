# Curated by Paata Ivanisvili
# Direct test (evidence only) of the direction in which the count changes at the loop pattern of Lemma 5.3, of Lemma 2.2 (ii), (iii),
# and of the birth of a component at a local maximum slightly below the level (Section 4).
import numpy as np
from scipy import ndimage
rng = np.random.default_rng(11)
K = 40; th = np.pi*(np.arange(K)+.5)/K; om = np.stack([np.cos(th), np.sin(th)], 1)
def basis(P):
    a = P@om.T; return np.hstack([np.cos(a), np.sin(a)])
def grad0(i): return np.concatenate([np.zeros(K), om[:, i]])
qs = np.pi*np.array([(i, j) for i in range(-4, 5) for j in range(-4, 5) if (i+j) % 2 == 0 and 0 < np.pi*np.hypot(i, j) <= 11])
A = np.vstack([basis(np.zeros((1, 2))), grad0(0), grad0(1), basis(qs)]); rhs = np.concatenate([[0, 0, 0], np.ones(len(qs))])
c1 = np.linalg.lstsq(A, rhs, rcond=None)[0]
print("conditions on w_1: %d points of the lattice, max. error %.1e, rank %d of %d" % (len(qs), np.abs(A@c1-rhs).max(), np.linalg.matrix_rank(A), len(rhs)))
n = 1201; x = np.linspace(-8.5, 8.5, n); X, Y = np.meshgrid(x, x, indexing='ij'); pts = np.stack([X.ravel(), Y.ravel()], 1)
W0 = np.cos(X)-np.cos(Y); BB = basis(pts); W1 = (BB@c1).reshape(n, n); c8 = np.ones((3, 3), int)
def loops(U):                                       # closed curves of {U=0} inside the window
    t = 0
    for g, st in ((U > 0, None), (U <= 0, c8)):
        lab, q = ndimage.label(g, structure=st)
        t += q-len(set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))-{0})
    return t
eta = .05; w = W0+eta*W1; J = np.cos(X/np.sqrt(2))*np.cos(Y/np.sqrt(2))   # J(0) = 1
print("loop pattern w = w_0+eta w_1: count for w-0.01J, w+0.01J:", loops(w-.01*J), loops(w+.01*J), " (rule (ii): +1)")
print("the same for -w:              count for -w-0.01J, -w+0.01J:", loops(-w-.01*J), loops(-w+.01*J), " (rule (iii): -1)")
good = tot = 0
for _ in range(200):                                # random perturbations in the span, small against eta
    c = rng.normal(size=2*K); p = (BB@c).reshape(n, n); p *= .004/np.abs(p).max(); m = n//2
    p = p-p[m, m]*J; tot += 1; good += loops(w+p+.006*J)-loops(w+p-.006*J) == 1
print("random perturbations: change +1 in %d of %d cases" % (good, tot))
M = -.5*(X**2+Y**2)/9
print("maximum, level sets: count below/above:", loops(M-.05), loops(M+.05))
