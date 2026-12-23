# Curated by Paata Ivanisvili
# Hostile audit A2 of N187, Theorem 6: groups from the recipe of Section 4 (a=eps/2; E={V=0}; atoms lambda_k of omega=(g+a/pi)dt;
# E^0 = E minus 1/(8a)-neighbourhoods of the atoms; a gap is open if |E^0 in the gap| > 1/a), and the best constants in (b):
#   A1 = sup sum_i int_J |v_i|^2 / int_{J^eps} |v|^2 ,   A2 = sup int_J |v|^2 / sum_i int_{J^eps} |v_i|^2 .
# Gram matrices and the generalised eigenvalues are computed with python-flint at high precision (lambda_max = lim (tr S^p)^{1/p}).
import numpy as np, sys, time
from flint import acb_mat, acb, arb, ctx
from obstacle import solve

def groups(Xi, eps, h=None):
    a = eps/2; t, V, g, h = solve(Xi, a, h); N = sum(m for _, m in Xi)
    E = V <= 1e-9*max(1.0, V.max()); dens = np.clip(g, 0, a/np.pi)+a/np.pi
    cum = np.concatenate([[0], np.cumsum(dens)*h]); edges = np.concatenate([t-h/2, [t[-1]+h/2]])
    k = np.arange(int(np.floor(cum[-1]))+1); tk = np.interp(k, cum, edges); mom = np.concatenate([[0], np.cumsum(dens*t)*h])
    M = np.interp(tk, edges, mom); lam = np.diff(M)
    E0 = E & (abs(np.subtract.outer(t, lam)).min(1) >= 1/(8*a))
    pts = sorted(set(x for x, _ in Xi)); gr = [[pts[0]]]
    for u, v in zip(pts[:-1], pts[1:]):
        meas = E0[(t > u) & (t < v)].sum()*h
        if meas > 1/a: gr.append([v])
        else: gr[-1].append(v)
    diam = sum(q[-1]-q[0] for q in gr)
    return gr, diam, (~E).sum()*h, V, t

def gram(Xi, al, be, bits):
    ctx.prec = bits; L = max(abs(x) for x, _ in Xi); mm = max(m for _, m in Xi); w = (be-al)/2; c = (al+be)/2-0.5
    n = int(L*w+mm+12*(L*w+1)**(1/3))+40+bits//40
    nodes = [arb.legendre_p_root(n, k, weight=True) for k in range(n)]; cols = []
    X = [arb(w)*z+arb(c) for z, _ in nodes]
    for x, m in Xi:
        e = [(acb(0, 1)*acb(arb(x))*acb(s)).exp() for s in X]; f = e
        for r in range(m):
            cols.append(f); f = [u*acb(s)*(2.0/(r+1)) for u, s in zip(f, X)]
    A = acb_mat([[cols[j][i] for j in range(len(cols))] for i in range(n)]); B = acb_mat([[cols[j][i].conjugate()*acb(nodes[i][1]*arb(w)) for i in range(n)] for j in range(len(cols))])
    return B*A
def topeig(S, sq=11):
    n = S.nrows(); lg = 0.0; p = 1
    for _ in range(sq):
        s = max(float(abs(S[i, i]).mid()) for i in range(n)); s = max(s, 1e-300); S = S*(1/acb(s)); lg = lg+np.log(s)/p; S = S*S; p *= 2
    tr = S.trace(); return float(np.exp(lg+np.log(float(tr.real.mid()))/p)), float(tr.real.rad())/float(tr.real.mid())
def block(G, owner):
    n = G.nrows(); return acb_mat([[G[i, j] if owner[i] == owner[j] else acb(0) for j in range(n)] for i in range(n)])
def constants(Xi, gr, J=(0.0, 1.0), eps=1.0, bits=None):
    N = sum(m for _, m in Xi); bits = bits or 400+24*N
    ow = {}
    for i, q in enumerate(gr):
        for x in q: ow[x] = i
    owner = [ow[x] for x, m in Xi for _ in range(m)]
    GJ = gram(Xi, J[0], J[1], bits); GE = gram(Xi, J[0]-eps, J[1]+eps, bits)
    A1, e1 = topeig(GE.solve(block(GJ, owner))); A2, e2 = topeig(block(GE, owner).solve(GJ)); return A1, A2, max(e1, e2)
def report(name, Xi, eps=1.0, J=(0.0, 1.0), h=None):
    Xi = sorted(Xi); N = sum(m for _, m in Xi); gr, diam, om, V, t = groups(Xi, eps, h); a = eps/2
    A1, A2, err = constants(Xi, gr, J, eps)
    sizes = [sum(m for x, m in Xi if q[0] <= x <= q[-1]) for q in gr]
    print('%-40s N=%3d groups=%2d sizes=%s | sum diam/(N/eps)=%.2f (<=10) |R-E| a/(pi N)=%.2f (<=1) | A1=%.3f A2=%.3f err=%.0e' % (name, N, len(gr), str(sizes) if len(sizes) < 13 else str(sizes[:5])[:-1]+', ...]', diam*eps/N, om*a/(np.pi*N), A1, A2, err), flush=True)
if __name__ == '__main__':
    t0 = time.time()
    report('two single points, distance 6', [(0.0, 1), (6.0, 1)])
    report('two single points, distance 9', [(0.0, 1), (9.0, 1)])
    report('two clusters 5+5, distance 30', [(0.0, 5), (30.0, 5)])
    report('two clusters 5+5, distance 24', [(0.0, 5), (24.0, 5)])
    print('time %.0f s' % (time.time()-t0))
