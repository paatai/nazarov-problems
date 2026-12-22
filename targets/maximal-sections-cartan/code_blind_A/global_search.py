# Curated by Paata Ivanisvili
# Question (b), m = 1: the quotient RHS/LHS of the identity (8.1) for random invariant bodies.  Every invariant gauge is, on the chamber
# l1 >= l2 >= l3, a supremum of forms a l1 + b (-l3) with a, b >= 0; here finitely many forms are taken (the plane section is a polygon).
# |a w1 + b w2|^2 = (2/3)(a^2 + a b + b^2) for the two fundamental weights.
import sys
import numpy as np
from global_ratio import Body, sphere3


def body(forms, nodes):
    A = np.array(forms, float)

    def val(l1, l3):
        return np.max([a * l1 - b * l3 for a, b in A], axis=0)

    def grad2(l1, l2, l3):
        i = np.argmax([a * l1 - b * l3 for a, b in A], axis=0)
        a, b = A[i, 0], A[i, 1]
        return 2 / 3 * (a * a + a * b + b * b)
    return Body(lambda l1, l2, l3: val(l1, l3), grad2, nodes)


if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]))
    nodes = sphere3(9, 9, 18)
    best = []
    fixed = [[(0, 1)], [(0, 1), (0.3, 0.5)], [(0, 1), (0.45, 0.1)], [(0.2, 0.9)], [(0.5, 0.5)], [(1, 0.2)]]
    for it in range(int(sys.argv[2])):
        if it < len(fixed):
            forms = fixed[it]
        else:
            k = rng.integers(1, 5)
            t = rng.uniform(0, 1, k)
            r = np.exp(rng.normal(0, 0.35, k))
            forms = [(float(x * q), float((1 - x) * q)) for x, q in zip(t, r)]
        B = body(forms, nodes)
        L = B.lhs()
        R, s, d = B.rhs(6)
        best.append((R / L, forms))
        print('%.4f' % (R / L), [tuple(round(float(x), 3) for x in f) for f in forms], flush=True)
    best.sort(key=lambda z: -z[0])
    print('largest quotients:', ['%.4f' % b[0] for b in best[:8]])
