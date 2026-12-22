# Curated by Paata Ivanisvili
"""Hostile audit A3. Lemma 1 (inf R(p,1)) and Lemma 2 (exact enumeration for atomic nu and omega), m = 2, 3, 4; also the maps S and T on Hom(P_a,P_b)."""
import itertools, math
import numpy as np
from exact_r4 import star, kappa, polygon, prism

rng = np.random.default_rng(7)


def lemma2(b, om, pr):
    """b: atoms of nu (n,m) (even symmetrisation is irrelevant); om: atoms of omega (k,m) with probabilities pr, mean 0. Returns (left side)/(right side)."""
    n, m = b.shape; k = len(om)
    I = np.array(list(itertools.product(range(n), repeat=m))); U = b[I]; D = np.abs(np.linalg.det(U)); q = D > 1e-12; U, D = U[q], D[q]; Z = D.sum(); inv = np.linalg.inv(U)
    J = np.array(list(itertools.product(range(k), repeat=m))); w = pr[J].prod(1); left = 0.
    for Uq, Dq, Vq in zip(U, D, inv):
        rhs = np.einsum('jid,id->ji', om[J], Uq)          # l_i.u_i
        l = rhs@Vq.T                                       # l'.u_i = l_i.u_i  (rows u_i: U l' = rhs)
        left += Dq*(w@np.abs(l@b.T)).sum()
    return left/Z/(pr@np.abs(om@b.T)).sum()


def randlaw(k, m, kind):
    if kind == 'generic': om = rng.normal(size=(k, m)); pr = rng.dirichlet(np.ones(k))
    elif kind == 'two-point': v = rng.normal(size=m); om = np.array([v, -v]); pr = np.array([.5, .5])
    elif kind == 'signs': om = np.array(list(itertools.product([-1, 1], repeat=m)), float)@np.diag(rng.uniform(.3, 2, m))@np.linalg.qr(rng.normal(size=(m, m)))[0]; pr = np.full(2**m, .5**m)
    else: v = rng.normal(size=m); x = rng.normal(size=k); pr = rng.dirichlet(np.ones(k)); om = np.outer(x-pr@x, v)
    return om-pr@om, pr


print('Lemma 1: inf_p R(p,1)')
for name, b in [('m=2: 2 lines', polygon(2)), ('m=2: 3 lines', polygon(3)), ('m=2: regular 3', polygon(3, 0)), ('m=2: regular 12', polygon(12, 0)), ('m=3: 3 lines (cube)', rng.normal(size=(3, 3))), ('m=3: prism', prism(4)),
                ('m=3: 4 generic lines', rng.normal(size=(4, 3))), ('m=3: 5 generic lines', rng.normal(size=(5, 3))), ('m=3: 7 lines', rng.normal(size=(7, 3))), ('m=3: two flags (4 lines, 3 in a plane and 1)', np.array([[1., 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1]])),
                ('m=3: 2+2 lines in two planes', np.array([[1., 0, 0], [0, 1, 0], [1, 0, 1], [0, 1, 1]])), ('m=4: 5 generic lines', rng.normal(size=(5, 4))), ('m=4: 2+3 lines', np.vstack([np.c_[polygon(3), np.zeros((3, 2))], np.c_[np.zeros((3, 2)), polygon(3)]]))]:
    print('  %-48s %.6f' % (name, 1+kappa(b)))
print('Lemma 2: min over random laws of (left side)/(right side)')
for name, mk, N in [('m=2: 2 lines', lambda: polygon(2), 60), ('m=2: 3 lines', lambda: polygon(3), 200), ('m=2: 5 lines', lambda: polygon(5), 100), ('m=3: 3 lines', lambda: rng.normal(size=(3, 3)), 40), ('m=3: 4 generic lines', lambda: rng.normal(size=(4, 3)), 80),
                    ('m=3: 5 generic lines', lambda: rng.normal(size=(5, 3)), 40), ('m=3: prism over 3 lines', lambda: prism(3), 60), ('m=4: 5 generic lines', lambda: rng.normal(size=(5, 4)), 8)]:
    r = {}
    for kind in ('generic', 'two-point', 'signs', 'one line'):
        r[kind] = min(lemma2(mk(), *randlaw(3 if kind != 'signs' else 2, mk().shape[1], kind)) for _ in range(N if kind != 'signs' or mk().shape[1] < 4 else 1))
    print('  %-26s' % name, '  '.join('%s %.5f' % x for x in r.items()))
b = prism(3); om = np.outer([1., -1.], np.linalg.solve(b[[0, 1, 3]], [0, 0, 1.])); print('  prism, omega on the axis form (equality case): %.12f' % lemma2(b, om, np.array([.5, .5])))
b = rng.normal(size=(3, 3)); om = rng.normal(size=(3, 3)); om -= om.mean(0); print('  three lines, arbitrary law (equality for all laws?): %.12f' % lemma2(b, om, np.ones(3)/3))


def ST(ba, bbs, om, pr, N, reps):
    """population dynamics for omega -> T S omega on Hom(P_a,P_b); returns the growth factors of the functional N(omega), mean removed"""
    na, ma = ba.shape; nb, mb = bbs.shape; x = om[rng.choice(len(om), N, p=pr)]; out = []
    def nrm(x): return np.abs(np.einsum('nb,xba,ua->xnu', bbs, x, ba)).sum((1, 2)).mean()
    def mix(x, vec, right):
        m = vec.shape[1]; I = np.array(list(itertools.product(range(len(vec)), repeat=m))); U = vec[I]; D = np.abs(np.linalg.det(U)); q = D > 1e-12; U, D = U[q], D[q]
        c = rng.choice(len(D), N, p=D/D.sum()); Uc = U[c]; y = x[rng.integers(0, N, (N, m))]
        if right: rhs = np.einsum('xiba,xia->xbi', y, Uc); return np.einsum('xbi,xai->xba', rhs, np.linalg.inv(Uc))      # l u_i = l_i u_i
        rhs = np.einsum('xiba,xib->xia', y, Uc); return np.einsum('xbi,xia->xba', np.linalg.inv(Uc), rhs)                   # n_i.l = n_i.l_i
    x = x-x.mean(0); a = nrm(x)
    for _ in range(reps):
        x = mix(mix(x, ba, True), bbs, False); x = x-x.mean(0); b = nrm(x); out.append(b/a); a = b
    return out


print('growth of N(omega) per step of T S (population 200000, mean removed)')
for name, ba, bb in [('3 lines, 3 lines', polygon(3, 0), polygon(3, 0)), ('3 lines, 2 lines', polygon(3, 0), polygon(2, 0)), ('2 lines, 2 lines', polygon(2, 0), polygon(2, 0)), ('hexagonal prism (m=3), 3 lines', prism(3), polygon(3, 0)), ('hexagonal prism, segment', prism(3), np.ones((1, 1)))]:
    mb, ma = bb.shape[1], ba.shape[1]; Hv = star(bb[np.array(list(itertools.combinations(range(len(bb)), mb-1)))]) if mb > 1 else np.ones((1, 1))
    om = rng.normal(size=(4, mb, ma)); pr = np.ones(4)/4
    print('  %-34s' % name, ' '.join('%.4f' % v for v in ST(ba, Hv, om-om.mean(0), pr, 200000, 6)))
