# Curated by Paata Ivanisvili
# A comb with two atoms (H = -oo on A_1, A_2; classes with gaps): nu = c(delta_1+delta_{-1}) + density on [-b,b], C(nu)^2 = (z^2-b^2)/(z^2-1)^2, c = sqrt(1-b^2)/2.
# Exact: Z = 1/q+(1-b^2/2)q/2+..., span 0 (finite curve system).  Minimum problem (0.1): traces phi on the level u_0 = U([-b,b]);
# energy = outside energy on S + inside energy on the two CLOSED circles A_1, A_2 (this is condition (W2)); phi o tau = phi on S minus A (this is (W4)), tau(v) = -v.
import numpy as np
from scipy.integrate import quad
from span_bounds import matrix, graded
def test(b, M):
    c = np.sqrt(1-b*b)/2; al = np.pi*c                                       # A_1 = [-al,al], A_2 = pi+[-al,al], m = 1
    parts = [(-al, 0.), (0., al), (al, np.pi-al), (np.pi-al, np.pi), (np.pi, np.pi+al), (np.pi+al, 2*np.pi-al)]
    nodes = np.unique(np.concatenate([graded(x0, x1, M) for x0, x1 in parts]).round(14))
    a, e = nodes[:-1], nodes[1:]; n = len(a); mid = (a+e)/2; A1 = np.where(np.abs(mid) < al)[0]; A2 = np.where(np.abs(mid-np.pi) < al)[0]
    dof = {}; col = []                                                        # node i (cyclic, node n = node 0) -> degree of freedom
    for i in range(n):
        v = nodes[i]; inA = abs(v) < al-1e-9 or abs(v-np.pi) < al-1e-9
        key = ("A", round(v, 9)) if inA else ("I", round(np.cos(v), 9)); col.append(dof.setdefault(key, len(dof)))
    B = np.zeros((n, len(dof)))
    for i in range(n): B[i, col[(i+1) % n]] += 1; B[i, col[i]] -= 1           # charge on the segment i = phi(node i+1)-phi(node i)
    K = B.T @ matrix(a, e) @ B
    for idx in (A1, A2): K += B[idx].T @ matrix(a[idx]/c, e[idx]/c) @ B[idx]       # the closed circle of length 2 pi c, rescaled to 2 pi
    L = e-a; r0 = -(np.cos(a)-np.cos(e))/L; r1 = (np.sin(e)-np.sin(a))/L; E = []
    K += np.ones_like(K)/len(K)                                                # constants
    for r in (r0, r1): y = B.T @ r; E.append(y @ np.linalg.solve(K, y))
    u0 = -quad(lambda y: np.sqrt(y*y+b*b)/(1+y*y)-y/(1+y*y), 0, np.inf, limit=400)[0]
    ex = np.exp(-2*u0)*(1-b*b/2)/2
    print("b = %.2f, M = %3d: Re a_1(P) = %.5f, Re a_1(Q) = %.5f, exact a_1(Z) = %.5f, s = %.1e" % (b, M, 2/np.pi*E[0]-1, 1-2/np.pi*E[1], ex, 2/np.pi*(E[0]+E[1])-2))
if __name__ == "__main__":
    for b in (.3, .6, .9):
        for M in (10, 20, 40): test(b, M)
