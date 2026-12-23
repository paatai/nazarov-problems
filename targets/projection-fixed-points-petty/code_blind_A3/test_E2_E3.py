# Exact enumeration tests of E2 and E3 for discrete measures (floating point; not part of the proofs).
import itertools, numpy as np
rng = np.random.default_rng(7); det = np.linalg.det
def E2(U, a, Lx, w):
    """U: N x m points (one from each pair +-u), masses a; omega = sum w_j delta_{Lx_j}, mean 0.  returns LHS, RHS of E2"""
    N, m = U.shape; q = len(w); Z = lhs = 0.
    combos = list(itertools.product(range(q), repeat=m)); W = np.array([np.prod(w[list(c)]) for c in combos]); C = np.array(combos)
    for t in itertools.product(range(N), repeat=m):
        M = U[list(t)]; D = abs(det(M))
        if D < 1e-12: continue
        g = np.prod(a[list(t)])*D; Z += g; val = np.stack([(Lx@U[t[i]])[C[:, i]] for i in range(m)], 1)       # l_i . u_i
        lp = np.linalg.solve(M, val.T).T; lhs += g*(W@(np.abs(lp@U.T)@a))
    return lhs/Z, w@(np.abs(Lx@U.T)@a)
def Hf(U, a, P):
    N, m = U.shape; h = np.zeros(len(P))
    for t in itertools.product(range(N), repeat=m-1):
        c = np.array([det(np.vstack([e, U[list(t)]]) if m > 1 else e[None]) for e in np.eye(m)]); h += np.prod(a[list(t)])*np.abs(P@c)
    return h
def E3(U, a, p, y=None):
    N, m = U.shape; HU = Hf(U, a, U); Hp = Hf(U, a, p[None])[0]; Z = a@HU; y = Hp if y is None else y; s = 0.
    for t in itertools.product(range(N), repeat=m):
        M = U[list(t)]; D = abs(det(M)); g = np.prod(a[list(t)])
        for i in range(m):
            M2 = M.copy(); M2[i] = p; s += g*min(y*D, abs(det(M2))*HU[t[i]])
    return s/(Z*min(y, Hp))
def omega(m, q):
    L = rng.normal(size=(q, m))*np.exp(rng.normal(size=(q, 1))); w = rng.dirichlet(np.ones(q)); return L-w@L, w
if __name__ == "__main__":
    for m, N in ((2, 3), (2, 5), (3, 4), (3, 5), (4, 5)):
        r2, r3, r3y = [], [], []
        for k in range(12 if m < 4 else 3):
            U = rng.normal(size=(N, m)); U /= np.linalg.norm(U, axis=1)[:, None]; a = rng.dirichlet(np.ones(N)); L, w = omega(m, 3 if m < 4 else 2); l, r = E2(U, a, L, w); r2.append(l/r)
            for p in list(U)+list(rng.normal(size=(4, m))): r3.append(E3(U, a, p)); r3y.append(E3(U, a, p, y=np.exp(rng.normal())*Hf(U, a, p[None])[0]))
        print("generic nu, m=%d N=%d: min ratio E2 %.5f, E3 (y=H(p)) %.5f, E3 (random y) %.5f" % (m, N, min(r2), min(r3), min(r3y)))
    # special measures in R^3: hexagon + segment (equality cases), two planes meeting in a line, coordinate vectors + sum
    hexa = np.array([[1, 0, 0], [.5, .75**.5, 0], [-.5, .75**.5, 0]]); e3 = np.eye(3)[2:]
    U = np.vstack([hexa, e3]); a = np.ones(4)/4; L, w = omega(3, 3)
    print("hexagon+segment: E2, omega general %.6f; omega on the line e_3 %.6f; E3 at p=e_3 %.6f, at p=e_1 %.6f, at (1,1,1) %.6f" % (np.divide(*E2(U, a, L, w)), np.divide(*E2(U, a, L*[0, 0, 1], w)), E3(U, a, e3[0]), E3(U, a, hexa[0]), E3(U, a, np.ones(3))))
    U = np.vstack([np.eye(3), np.ones((1, 3))/3**.5]); print("e_1,e_2,e_3,e_1+e_2+e_3: E2 %.6f, E3 at p=e_1: %.6f, at e_1+e_2: %.6f" % (np.divide(*E2(U, a, L, w)), E3(U, a, np.eye(3)[0]), E3(U, a, np.array([1., 1, 0]))))
