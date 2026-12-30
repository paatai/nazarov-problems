# Curated by Paata Ivanisvili
"""min <S,Q> over pseudo-measures S = (S_0,...,S_L) about a centre 0 of maximal Gaussian density (see localmax_sdp.py).
usage: localmax_solve.py s d L N span_below span_above  [nc nb nlam]"""
import sys, numpy as np, cvxpy as cp, time
from scipy.special import gammaln
from localmax_sdp import logLambda, Qblock

def lognorm(s): return -((s/2-1)*np.log(2) + gammaln(s/2))

def Gfac(l, al, be, ga, T, s, h, ln):
    Y, Z = np.meshgrid(np.exp(T), np.exp(T), indexing='ij')
    TT, UU = np.meshgrid(T, T, indexing='ij')
    base = -al*Y**2/2 - be*Z**2/2 + s*(TT+UU) + 2*ln
    if ga == 0:
        return np.exp(base) if l == 0 else np.zeros_like(base)
    M = np.exp(base + logLambda(l, abs(ga)*Y*Z, h))
    return -M if (ga < 0 and l % 2) else M

def build(s, d, L, N, lo, hi, cs, bs, lams):
    h = d/2; ln = lognorm(s)
    T = np.log(np.sqrt(s)) + np.linspace(-lo, hi, N); dt = T[1]-T[0]
    lb = np.linspace(-12, 14, 521); bq = np.exp(lb); wq = bq*(lb[1]-lb[0])
    Q = []
    for l in range(L+1):
        M = Qblock(l, T, s, h, bq, wq)*np.exp(2*ln)*dt**2
        Q.append((M+M.T)/2)
    D = []; lab = []
    for c in cs:
        g1c = np.exp(-c*np.exp(2*T)/2 + s*T + ln)*dt; g11 = np.exp(-np.exp(2*T)/2 + s*T + ln)*dt
        for b in bs:
            for lam in lams:
                blk = []
                for l in range(L+1):
                    G = Gfac(l, c+b*lam**2, b, b*lam, T, s, h, ln)*dt**2*b**(s/2)
                    M = -G
                    if l == 0: M = M + np.outer(g1c, g11)
                    blk.append((M+M.T)/2*c**(s/2))
                D.append(np.array(blk)); lab.append((c, b, lam))
    v = np.exp(-np.exp(2*T)/2 + s*T + ln)*dt
    v0 = v*(np.exp(2*T)-s)/s; v1 = v*np.exp(T)/np.sqrt(s)
    return T, np.array(Q), np.array(D), lab, v, v0, v1

def solve(Q, D, v, v0, v1, verbose=False):
    L = Q.shape[0]-1; N = Q.shape[1]
    # rescale the basis (diagonal congruence is not needed: entries are O(1))
    def comp(w):
        u, sv, vt = np.linalg.svd(w.reshape(1, -1)); return vt[1:].T
    P = {0: comp(v0), 1: comp(v1)}
    X = [cp.Variable((P[l].shape[1] if l in P else N,)*2, PSD=True) for l in range(L+1)]
    def ip(M, l):
        A = P[l].T @ M @ P[l] if l in P else M
        return cp.sum(cp.multiply((A+A.T)/2, X[l]))
    cons = [ip(np.outer(v, v), 0) == 1]
    for k in range(D.shape[0]):
        cons.append(sum(ip(D[k, l], l) for l in range(L+1)) >= 0)
    obj = sum(ip(Q[l], l) for l in range(L+1))
    pr = cp.Problem(cp.Minimize(obj), cons)
    pr.solve(solver=cp.CLARABEL, verbose=verbose)
    S = [(P[l] @ X[l].value @ P[l].T if l in P else X[l].value) for l in range(L+1)]
    return pr.value, pr.status, S, np.array([c.dual_value for c in cons[1:]])

if __name__ == '__main__':
    s, d = float(sys.argv[1]), float(sys.argv[2]); L, N = int(sys.argv[3]), int(sys.argv[4])
    lo, hi = float(sys.argv[5]), float(sys.argv[6])
    nc, nb, nl = (int(x) for x in sys.argv[7:10]) if len(sys.argv) > 7 else (7, 9, 9)
    w = np.sqrt(s)
    cs = np.exp(np.linspace(-2*hi, 2*lo*0.8, nc)); bs = np.exp(np.linspace(-2*hi, 2*lo, nb)); lams = np.linspace(-1.0, 1.4, nl)
    t0 = time.time()
    T, Q, D, lab, v, v0, v1 = build(s, d, L, N, lo, hi, cs, bs, lams)
    print('built', time.time()-t0, 'constraints', len(lab), flush=True)
    val, st, S, dual = solve(Q, D, v, v0, v1)
    print('s,d', s, d, 'L,N', L, N, 'min Q =', val, st, 'time', time.time()-t0)
    print('scale of Q: <1 1^T,Q_0> =', Q[0].sum(), ' trace S_l', [float('%.3g' % np.trace(x)) for x in S])
    act = np.argsort(-np.abs(dual))[:12]
    print('active', [(tuple(round(float(z), 3) for z in lab[k]), float('%.3g' % dual[k])) for k in act])
    np.savez('/tmp/lm_%g_%g.npz' % (s, d), T=T, S=np.array(S), dual=dual, lab=np.array(lab))
