"""Operator-level check of Section 4.1-4.2 on the explicit probability tree (dyadic toy version of T_0).
T_0 f = sum over tree nodes P of dW_P * avg_P(f) 1_P (all runs between two branchings are one node).
For every node Q and every birth position inside its run we build b_Q from the companion pair, apply the
operator T_0 (localised to Q) directly and compare with the recorded A. Also prints ||T_0||_{2->2}."""
import numpy as np, sys
sys.setrecursionlimit(10000)
nu, N = 2, int(sys.argv[1]) if len(sys.argv) > 1 else 7
pi = 2.0**(-nu); r = 2.0**(nu+2)
leaves = []; nodes = []                     # node: (W_start, target, a, sigma, j, n, prob, children, leaf range)
delta = lambda j, n: 2.0**(N-n)*r**(-j)
def grow(a, sg, j, n, W, prob):
    w = a+sg*delta(j, n); me = len(nodes); nodes.append(None); lo = len(leaves); ch = []
    if delta(j, n) <= 1: leaves.append(prob)
    else:
        ch.append(grow(a, sg, j+1, n+1, w, prob*(1-pi)))
        ch.append(grow(a, sg, j-1, n+1, w, prob*pi) if j >= 1 else grow(w, -sg, 0, n+1, w, prob*pi))
    nodes[me] = (W, w, a, sg, j, n, prob, ch, lo, len(leaves)); return me
grow(0.0, 1, 0, 0, 0.0, 1.0)
P = np.array(leaves); m = len(P); print("N=%d leaves=%d nodes=%d total prob=%.12f" % (N, m, len(nodes), P.sum()))
def apply_T(f, root, W0):
    """T_0 localised to node `root`, run started at W0 (birth inside the run)"""
    out = np.zeros(m); stack = [root]
    while stack:
        k = stack.pop(); W, w, a, sg, j, n, pr, ch, lo, hi = nodes[k]
        W = W0 if k == root else W
        out[lo:hi] += (w-W)*(P[lo:hi]@f[lo:hi])/P[lo:hi].sum(); stack += ch
    return out
def pair(root, W0, A0):
    g_ = np.zeros(m); A_ = np.zeros(m); stack = [(root, 1.0, A0)]
    while stack:
        k, g, A = stack.pop(); W, w, a, sg, j, n, pr, ch, lo, hi = nodes[k]
        W = W0 if k == root else W
        A = A+g*(w-W)
        if not ch: g_[lo:hi] = g; A_[lo:hi] = A
        else:
            gm = A/(w-a); gp = (g-(1-pi)*gm)/pi
            stack += [(ch[0], gm, A), (ch[1], gp, A)]
    return g_, A_
err = 0; bs = []
for k in range(len(nodes)):
    W, w = nodes[k][0], nodes[k][1]; lo, hi = nodes[k][8:]
    for x in (0, .3, .8):
        W0 = W+x*(w-W); g, A = pair(k, W0, 0.0)
        err = max(err, np.abs(apply_T(g, k, W0)-A).max()/(1+np.abs(A).max()), abs((P*g)[lo:hi].sum()/P[lo:hi].sum()-1))
    if k < 60: bs.append((k, *pair(k, W, 0.0)))
print("max relative error |T_0 b_Q - A_Q|, |avg b_Q - 1| :", err)
# matrix of T_0 on L^2(P): symmetric
M = np.zeros((m, m))
for (W, w, a, sg, j, n, pr, ch, lo, hi) in nodes: M[lo:hi, lo:hi] += (w-W)/P[lo:hi].sum()*np.sqrt(np.outer(P[lo:hi], P[lo:hi]))
print("||T_0||_{2->2} = %.3f,  L = %g" % (np.abs(np.linalg.eigvalsh(M)).max(), 2.0**N))
k0, k1 = bs[0], bs[1]
print("antisymmetric pairing  int_Q (b_R T b_Q - b_Q T b_R) for R=root, Q=first child, T global:")
QS = np.zeros(m); lo, hi = nodes[1][8:]; QS[lo:hi] = 1
Tg = lambda f: apply_T(f, 0, 0.0)
print("   <T b_Q, b_R> - <b_Q, T b_R> = %.3e" % ((P*Tg(k1[1])*k0[1]).sum()-(P*k1[1]*Tg(k0[1])).sum()))
