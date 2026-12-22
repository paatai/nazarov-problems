# Hostile audit A, test 3: the A_4 characteristic (r=mp=4, m=p=2, n=1) and the sparse norm of the weight of Section 6 for large J, by scanning all intervals with endpoints on a graded grid.
# Claims: [w]_{A_4} ~ J^5 = J^{(m+1)p-1}, ||A_{S,2}||_{L^4(w)xL^4(w)->L^2(w)} >= c J^3. rho=1/4, delta=J^-2, L0=2 as in example_3b.py. Usage: python3 characteristic_3b.py
import numpy as np
from example_3b import weight, grid
g5, w5 = np.polynomial.legendre.leggauss(5)
for J in (10, 20, 40, 80, 160):
    w, s0, I, de = weight(J); b = grid(J, I, de); hh = np.diff(b); xx = ((b[1:]+b[:-1])/2)[:, None]+hh[:, None]/2*g5; W = (w(xx)*w5).sum(1)*hh/2; S = (w(xx)**(-1/3.)*w5).sum(1)*hh/2; mid = (b[1:]+b[:-1])/2
    cw, cs = np.concatenate([[0], np.cumsum(W)]), np.concatenate([[0], np.cumsum(S)]); best = 0
    for a in range(len(b)-1):
        l = b[a+1:]-b[a]; best = max(best, np.max((cw[a+1:]-cw[a])/l*((cs[a+1:]-cs[a])/l)**3))
    A = np.zeros(len(mid))
    for i in I:
        L, H = -2.**(3-i)/3, 2*2.**(3-i)/3; ins = (mid > max(L, -1)) & (mid < min(H, 1)); A += (S[ins].sum()/2.**(3-i))**2*((mid > L) & (mid < H))
    Q = np.abs(mid) < 1; nA = np.sqrt(np.sum(A*A*W))/S[Q].sum()**.5
    print(f'J={J:3d} grid={len(b)}: sup over intervals of <w><sigma>^3 = {best:.3e}, /J^5 = {best/J**5:.5f}, /J^3 = {best/J**3:.3f};   ||A_S|| >= {nA:.3e}, /J^3 = {nA/J**3:.4f}', flush=True)
