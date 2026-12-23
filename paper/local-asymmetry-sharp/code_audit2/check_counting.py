"""The counting step of Section 6.3 and its sharp form.  Cells of a kappa x kappa grid, a next-cell map Q -> Q+ to a neighbour along which a height
l increases by at least c/a_Q, 0 <= l <= L.  Lower bounds: (paper) sum a_Q >= c kappa^2 log(kappa)/L; (audit) sum a_Q >= c kappa^2 log^2(kappa)/L,
because (sum A_Q^{1/2})^2 <= (sum A_Q dl_Q)(sum 1/dl_Q) <= kappa^2 L sum 1/dl_Q, A_Q = number of starting cells whose path passes Q.
This script builds the hierarchical (dyadic) drainage tree and prints S = sum A^{1/2}/(kappa^2 log kappa) and the value of L*sum a_Q for the optimal
heights dl_Q ~ A_Q^{-1/2}; it shows that log^2 is what this counting can give and that it cannot be improved without new information."""
import numpy as np, math
def tree(m):
    """grid 2^m; route every cell to the corner of its dyadic square, level by level (diagonal/horizontal/vertical unit steps)."""
    n = 2**m; nxt = {}
    root = (0, 0)
    # each dyadic square of side 2^k drains to its corner nearest the parent's corner: use the lower-left corner; corner of a child -> walk to the parent's corner
    for k in range(1, m+1):
        s = 2**k; h = s//2
        for X in range(0, n, s):
            for Y in range(0, n, s):
                for (cx, cy) in ((h, 0), (0, h), (h, h)):
                    x, y = X+cx, Y+cy
                    while (x, y) != (X, Y) and (x, y) not in nxt:
                        dx = -1 if x > X else 0; dy = -1 if y > Y else 0
                        nxt[(x, y)] = (x+dx, y+dy); x += dx; y += dy
    return n, nxt, root
for m in range(3, 11):
    n, nxt, root = tree(m)
    A = np.ones((n, n)); order = sorted(nxt, key=lambda p: -(p[0]+p[1]))
    depth_ok = True
    for p in order: A[nxt[p]] += A[p]
    S = np.sum(np.sqrt(A)); dl = 1/np.sqrt(A)
    H = np.zeros((n, n))
    for p in reversed(order): H[p] = H[nxt[p]] + dl[p]
    L = H.max(); suma = np.sum(1/dl)                        # a_Q = 1/dl_Q (c = 1)
    lk = math.log(n)
    print(f"kappa={n:5d}: sum A^(1/2)/(k^2 log k) = {S/(n*n*lk):.3f};  L*sum a/(k^2 log k) = {L*suma/(n*n*lk):.3f};  L*sum a/(k^2 log^2 k) = {L*suma/(n*n*lk*lk):.3f};  A(root)={A[root]:.0f}")
