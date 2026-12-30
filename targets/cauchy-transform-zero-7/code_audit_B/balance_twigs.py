# Curated by Paata Ivanisvili
# Theorem F(c), example: the comb of two atoms (masses 1 and 0.6, not balanced) becomes balanced after inserting three twigs at each atom.
# Newton's method for the four real numbers t_10, t_11, t_20, t_21 (t_12, t_22 fixed) such that c_1' = c_2' = 0.
import numpy as np
from twigs import Conf, solve
c = Conf(1.0, 0.6); s = [np.array([0.4, 0.4+2*np.pi/3, 0.4+4*np.pi/3]), np.array([1.1, 1.1+2*np.pi/3, 1.1+4*np.pi/3])]
c0 = [c.m2/(c.x1-c.x2), c.m1/(c.x2-c.x1)]; t = []
for j in range(2):                                    # limit equation: sum_k t_k e^{-i s_k} = c_j (a_j = 1), t_2 so large that all t_k > 0
    e = np.exp(-1j*s[j])
    for t2 in np.arange(.2, 5, .1):
        r = c0[j]-t2*e[2]; A = np.array([[e[0].real, e[1].real], [e[0].imag, e[1].imag]]); y = np.linalg.solve(A, [r.real, r.imag])
        if y.min() > .2: break
    t.append(np.array([y[0], y[1], t2]))
print("limit solution t^0:", np.round(t[0], 5), np.round(t[1], 5))
for g in (.02, .01, .005):
    T = [t[0].copy(), t[1].copy()]; X = None
    def f(v):
        U = [np.array([v[0], v[1], T[0][2]]), np.array([v[2], v[3], T[1][2]])]; Y, c1, c2, res, F = solve(c, g, s, U, X); return np.array([c1.real, c1.imag, c2.real, c2.imag]), Y, res, F, U
    v = np.r_[T[0][:2], T[1][:2]]
    for it in range(12):
        r, X, res, F, U = f(v); J = np.array([(f(v+h)[0]-f(v-h)[0])/2e-5 for h in 1e-5*np.eye(4)]).T; d = np.linalg.solve(J, r); v = v-d
        if abs(d).max() < 1e-11: break
    r, X, res, F, U = f(v); x1, x2 = X[:2]; a, b = X[3:9], X[9:]; p = g*np.r_[U[0], U[1]]; m1, m2 = c.m1-p[:3].sum(), c.m2-p[3:].sum()
    # independent check: C(nu') at the atoms from the charges (contour integrals of F/(z-x) around the twigs), and F^2 without simple poles at the atoms
    circ = np.exp(2j*np.pi*(np.arange(400)+.5)/400); force = []
    for x, y, M in ((x1, x2, m2), (x2, x1, m1)):
        q = M/(x-y)
        for k in range(6): mid = (a[k]+b[k])/2; z = mid+(0.8*abs(a[k]-b[k])+.12*g)*circ; q += np.mean(F(z)*(z-mid)/(x-z))
        force.append(q)
    res2 = [np.mean(F(x+.3*g*circ)**2*.3*g*circ) for x in (x1, x2)]
    print(f"g={g}: t_1 = {np.round(U[0],5)}, t_2 = {np.round(U[1],5)}; |c_1'|, |c_2'| = {abs(r[0]+1j*r[1]):.1e}, {abs(r[2]+1j*r[3]):.1e}; from the charges {abs(force[0]):.1e}, {abs(force[1]):.1e}; residues of F^2 at the atoms {abs(res2[0]):.1e}, {abs(res2[1]):.1e}; mass of the twigs {p.sum():.4f}")
