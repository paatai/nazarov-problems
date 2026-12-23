"""Curated by Paata Ivanisvili

End-to-end finite models for Theorems 3 and 4 of blind_reconstruction_A.md (own code).

Part A (Theorem 3).  Probability tree of the walk 4.1; every run step has modulus <= 1 and halves the cube, so that T_0 = sum of c_P avg_P(.) 1_P over all
run steps P is a genuine dyadic operator with |K| <= 2/|smallest common cube|.  Every leaf carries one cube P with bulk, B_0, shells B_1..B_J and a
necklace; every node of the tree is a cube Q with its own pair (g_Q,A_Q) and its own exit link.  No localization: T b_Q is computed with the full operator.
Part B (Theorem 4).  Tree of the mixed walk 5.1 with extra steps (z = +-1/sqrt2) ; T_0 is not symmetric.  T_0 localized to Q (the scales above Q give O(1)
in the paper).  Exact check of T_0 b^1 = A, T_0* b^2 = B, of the zero mean of N_Q = hA - gB, and of T_1 with horizontal necklaces for EVERY node Q at once.
"""
import numpy as np
import scipy.sparse as sp
U4, ONE = np.array([1., -1, 1, -1]), np.ones(4)

class Block:
    """accumulates link kernels of Lemma C as sparse blocks"""
    def __init__(self, n, W): self.n, self.W, self.r, self.c, self.v, self.big, self.neck = n, W, [], [], [], 0.0, 0.0
    def lemmaC(self, idx, F, H, be, bh, vol, neck=False):
        w = self.W[idx]; ip = lambda f, g: np.sum(w*f*g)
        def duals(F):
            G = np.array([[ip(a, b) for b in F] for a in F]); s = np.sqrt(np.diag(G)); I = np.linalg.inv(G/np.outer(s, s))
            return [sum(I[a, b]/(s[a]*s[b])*F[b] for b in range(len(F))) for a in range(len(F))]
        C1 = np.array([[ip(b, h) for h in H] for b in be]); C2 = np.array([[ip(f, b) for b in bh] for f in F])
        assert np.allclose(C1, C2, atol=1e-7*(1+abs(C1).max()), rtol=1e-7), ("compatibility", C1, C2)
        N1, N2 = duals(F), duals(H)
        K = sum(np.outer(b, a) for b, a in zip(be, N1))+sum(np.outer(a, b) for a, b in zip(N2, bh))-sum(C1[a, b]*np.outer(N2[b], N1[a]) for a in range(len(F)) for b in range(len(H)))
        sz = abs(K).max()*vol; k = len(idx)
        if neck: self.neck = max(self.neck, sz)
        else: self.big = max(self.big, sz)
        self.r.append(np.repeat(idx, k)); self.c.append(np.tile(idx, k)); self.v.append(K.ravel())
    def matrix(self): return sp.csr_matrix((np.concatenate(self.v), (np.concatenate(self.r), np.concatenate(self.c))), shape=(self.n, self.n))

# ---------------------------------------------------------------------------------------------------------------- Part A
def treeA(N, nu):
    pi, r = 2.0**-nu, 2.0**(nu+2); nodes, leaves = [], []
    def grow(a, sg, j, n, W, wt, anc):
        me = len(nodes); nodes.append(dict(W=W, a=a, wt=wt, c=0.0, kids=[], kind='leaf')); anc = anc+[me]
        d = 2.0**(N-n)*r**(-j); w = a+sg*d
        if abs(W-w) > 1e-12:
            c = max(-1.0, min(1.0, w-W)); nodes[me].update(c=c, kind='run')
            nodes[me]['kids'] = [grow(a, sg, j, n, W+c, wt/2, anc) for _ in range(2)]
        elif d > 1:
            nodes[me]['kind'] = 'br'
            nodes[me]['kids'] = [grow(a, sg, j+1, n+1, W, wt*(1-pi), anc), grow(a, sg, j-1, n+1, W, wt*pi, anc) if j >= 1 else grow(W, -sg, 0, n+1, W, wt*pi, anc)]
        else: nodes[me]['leaf'] = len(leaves); leaves.append((wt, anc))
        return me
    grow(0.0, 1, 0, 0, 0.0, 1.0, []); return nodes, leaves, pi

def pairs(nodes, pi, root, A0):
    out, st = {}, [(root, 1.0, A0)]
    while st:
        v, g, A = st.pop(); nd = nodes[v]
        if nd['kind'] == 'leaf': out[nd['leaf']] = (g, A)
        elif nd['kind'] == 'run': st += [(k, g, A+g*nd['c']) for k in nd['kids']]
        else:
            gm = A/(nd['W']-nd['a']); gp = (g-(1-pi)*gm)/pi; st += [(nd['kids'][0], gm, A), (nd['kids'][1], gp, A)]
    return out

def partA(N, nu, d, p, q, J, eps=.01, kappa=.05):
    nodes, leaves, pi = treeA(N, nu); al, al1 = d/p-eps, d/q-eps; rho0 = 2.0**(-J-4)
    E, E1 = rho0**(-(d-1)/p+eps), rho0**(-(d-1)/q+eps); vb = {2: 3.14, 3: 4.19, 4: 4.93}[d]
    depth = max(len(a) for _, a in leaves); Mn = 2*depth+4                                   # necklace balls per P
    nb = 1+1+J+Mn; npt = 4*nb; n = npt*len(leaves); W = np.zeros(n)                          # part 0: rest of P, 1: B_0, 2..J+1: shells, then necklace
    vol = np.array([0, vb*2.0**(-4*d)]+[vb*2.0**(-(i+4)*d) for i in range(1, J+1)]+[vb*rho0**d]*Mn); vol[0] = 1-vol[1:J+2].sum()
    s1 = np.array([1., 1.]+[kappa*2**(i*al) for i in range(1, J+1)]+[E]*Mn); s2 = np.array([1., 1.]+[kappa*2**(i*al1) for i in range(1, J+1)]+[E1]*Mn)
    om, om1 = [(1-(vol*s)[2:J+2].sum())/(vol[0]+vol[1]) for s in (s1, s2)]; s1[:2] = om; s2[:2] = om1
    e = [np.repeat(s1, 4), np.concatenate([0*ONE, U4]+[s1[i]*U4 for i in range(2, nb)])]; h = [np.repeat(s2, 4), np.concatenate([0*ONE, U4]+[s2[i]*U4 for i in range(2, nb)])]
    inP = np.concatenate([np.ones(4*(J+2)), np.zeros(4*Mn)]); th = [np.concatenate([(ONE if k == i else 0*ONE) for k in range(nb)]) for i in range(nb)]
    B = None; QP = {v: pairs(nodes, pi, v, 0.0) for v in range(len(nodes))}
    par = {k: v for v, nd in enumerate(nodes) for k in nd['kids']}
    for v in range(len(nodes)):                                                              # A_0 = T_k 1_Q = c |Q|/|P| for the parent step
        if v in par and nodes[par[v]]['kind'] == 'run': QP[v] = pairs(nodes, pi, v, nodes[par[v]]['c']*nodes[v]['wt']/nodes[par[v]]['wt'])
    B = Block(n, W); ex = {}
    for l, (wt, anc) in enumerate(leaves):
        W[l*npt:(l+1)*npt] = np.repeat(vol, 4)*wt/4
    for l, (wt, anc) in enumerate(leaves):
        w = W[l*npt:(l+1)*npt]; ip = lambda f, g: np.sum(w*f*g)
        t = [wt/ip(th[i], h[0]) for i in range(2, nb)]; tt = [wt/ip(th[i], e[0]) for i in range(2, nb)]
        for m, v in enumerate(reversed(anc)): ex[v, l] = J+2+2*m+1                              # part index of the last ball inside Q
        rev = {ex[v, l]: v for v in anc}
        for i in range(1, nb-1):                                                             # link i joins part i and part i+1 (i=1: (L0) on the whole of P)
            lo = np.arange(0, 4*(J+2)) if i == 1 else np.arange(4*i, 4*i+8); idx = l*npt+lo; f = lambda x: x[lo]
            be = (-inP+t[0]*th[2]) if i == 1 else (-t[i-2]*th[i]+t[i-1]*th[i+1]); bh = (-inP+tt[0]*th[2]) if i == 1 else (-tt[i-2]*th[i]+tt[i-1]*th[i+1])
            F, H, b1, b2 = [f(e[0]), f(e[1])], [f(h[0]), f(h[1])], [0*f(e[0]), f(be)], [0*f(e[0]), f(bh)]
            if i == 1:                                                                       # dual functions supported in B_0
                sup = (lo >= 4) & (lo < 8); n1 = [sup*1.0/(om*vol[1]*wt), sup*f(e[1])/(vol[1]*wt)]; n2 = [sup*1.0/(om1*vol[1]*wt), sup*f(h[1])/(vol[1]*wt)]
                K = np.outer(b1[1], n1[1])+np.outer(n2[1], b2[1]); assert abs(ip(be, h[0])) < 1e-9*wt and abs(ip(e[0], bh)) < 1e-9*wt
                B.big = max(B.big, abs(K).max()*wt); k = len(idx); B.r.append(np.repeat(idx, k)); B.c.append(np.tile(idx, k)); B.v.append(K.ravel()); continue
            if i in rev and QP[rev[i]][l] != (0, 0):
                g, A = QP[rev[i]][l]; o = np.concatenate([U4 if k == i+1 else 0*ONE for k in range(nb)])
                F.append(f((g*e[0]+A*e[1])*th[i+1])); H.append(f((g*h[0]+A*h[1])*th[i+1])); b1.append(f(g*wt*o/ip(o, h[1]))); b2.append(f(g*wt*o/ip(o, e[1])))
            B.lemmaC(idx, F, H, b1, b2, vol[i]*wt, neck=i > J+1)
    K1 = B.matrix(); Lf = [np.arange(l*npt, l*npt+4*(J+2)) for l in range(len(leaves))]
    under = {v: [] for v in range(len(nodes))}
    for l, (_, anc) in enumerate(leaves):
        for v in anc: under[v].append(l)
    runs = [v for v in range(len(nodes)) if nodes[v]['kind'] == 'run']; ptsv = {v: np.concatenate([Lf[l] for l in under[v]]) for v in range(len(nodes))}
    def T0(f):
        o = np.zeros(n)
        for v in runs: i = ptsv[v]; o[i] += nodes[v]['c']*np.sum(W[i]*f[i])/nodes[v]['wt']
        return o
    T = lambda f: T0(f)+K1@(W*f); Ts = lambda f: T0(f)+K1.T@(W*f)
    r1 = r2 = np1 = np2 = out = 0
    for v in range(len(nodes)):
        b1 = np.zeros(n); b2 = np.zeros(n); ins = np.zeros(n, bool)
        for l in under[v]:
            g, A = QP[v][l]; cut = np.arange(npt) < 4*(ex[v, l]+1); s = slice(l*npt, (l+1)*npt)
            b1[s] = (g*e[0]+A*e[1])*cut; b2[s] = (g*h[0]+A*h[1])*cut; ins[s] = cut
        wt = nodes[v]['wt']; b1 /= np.sum(W*b1)/wt; b2 /= np.sum(W*b2)/wt
        x, y = T(b1), Ts(b2); r1 = max(r1, abs(x[ins]).max()); r2 = max(r2, abs(y[ins]).max()); out = max(out, abs(x[~ins]).max())
        np1 = max(np1, np.sum(W*abs(b1)**p)/wt); np2 = max(np2, np.sum(W*abs(b2)**q)/wt)
    f = np.random.default_rng(0).normal(size=n)
    sw = np.sqrt(W); f = sw*f
    for _ in range(60): g = sw*T(f/sw); f = sw*Ts(g/sw); nr = np.linalg.norm(f); f /= nr
    return f"leaves {len(leaves)}, cubes {len(nodes)}: |T b| {r1:.2f}, |T*b'| {r2:.2f} on Q; {out:.1e} outside Q; {np1:.2f}, {np2:.2f}; kernels: shells {B.big:.3g}, necklaces {B.neck:.3g}; norm {nr**.5:.1f}"

# ---------------------------------------------------------------------------------------------------------------- Part B
def treeB(N, nu, k1, k2):
    pi, r, cyc = 2.0**-nu, 2.0**(nu+2), k1+2*k2; nodes, leaves = [], []
    def grow(a, sg, j, n, W, vis, extra, wt, anc):
        me = len(nodes); nodes.append(dict(W=W, a=a, wt=wt, kids=[], kind='leaf', extra=extra)); anc = anc+[me]; d = 2.0**(N-n)*r**(-j); w = a+sg*d
        if extra > 0:
            nodes[me]['kind'] = 'ex'; nodes[me]['kids'] = [grow(a, sg, j, n, W, vis, extra-1, wt/2, anc) for _ in range(2)]
        elif abs(W-w) > 1e-12: nodes[me].update(kind='run', c=w-W); nodes[me]['kids'] = [grow(a, sg, j, n, w, vis, 0, wt, anc)]
        elif d > 1:
            nodes[me]['kind'] = 'br'; nv = vis+1; ex = 0 if (nv-1) % cyc < 2*k2 else 4**(N-n-1)
            nodes[me]['kids'] = [grow(a, sg, j+1, n+1, W, vis, 0, wt*(1-pi), anc), grow(a, sg, j-1, n+1, W, vis, 0, wt*pi, anc) if j >= 1 else grow(W, -sg, 0, n+1, W, nv, ex, wt*pi, anc)]
        else: nodes[me]['leaf'] = len(leaves); leaves.append((wt, anc))
        return me
    grow(0.0, 1, 0, 0, 0.0, 1, 0, 1.0, []); return nodes, leaves, pi

def partB(N, nu, k1, k2, d, p, q, k, eps=.004):
    nodes, leaves, pi = treeB(N, nu, k1, k2); Z = 1/np.sqrt(2); nl = len(leaves); wl = np.array([w for w, _ in leaves])
    under = {v: [] for v in range(len(nodes))}
    for l, (_, anc) in enumerate(leaves):
        for v in anc: under[v].append(l)
    def four(root):
        g, A, h, Bb = (np.zeros(nl) for _ in range(4)); st = [(root, 1., 0., 1., 0.)]
        while st:
            v, a, b, c, e = st.pop(); nd = nodes[v]
            if nd['kind'] == 'leaf': i = nd['leaf']; g[i], A[i], h[i], Bb[i] = a, b, c, e
            elif nd['kind'] == 'run': st.append((nd['kids'][0], a, b+a*nd['c'], c, e+c*nd['c']))
            elif nd['kind'] == 'ex': et = -2*e/nd['extra']; st += [(nd['kids'][s], a, b+z*a, c+et*z, e+et/2) for s, z in ((0, Z), (1, -Z))]
            else:
                x = nd['W']-nd['a']; gm, hm = b/x, e/x; st += [(nd['kids'][0], gm, b, hm, e), (nd['kids'][1], (a-(1-pi)*gm)/pi, b, (c-(1-pi)*hm)/pi, e)]
        return g, A, h, Bb
    def T0loc(root, f, star):
        o = np.zeros(nl); st = [root]
        while st:
            v = st.pop(); nd = nodes[v]; u = under[v]; st += nd['kids']
            if nd['kind'] == 'run': o[u] += nd['c']*np.sum(wl[u]*f[u])/nd['wt']
            elif nd['kind'] == 'ex':
                z = np.zeros(nl)
                for s, zz in ((0, Z), (1, -Z)): z[under[nd['kids'][s]]] = zz
                o[u] += np.sum(wl[u]*z[u]*f[u])/nd['wt'] if star else z[u]*np.sum(wl[u]*f[u])/nd['wt']
        return o
    Q = {v: four(v) for v in range(len(nodes))}; e0 = e1 = e2 = 0
    for v, (g, A, h, Bb) in Q.items():
        sc = 1+max(abs(A).max(), abs(Bb).max(), abs(g).max(), abs(h).max()); u = under[v]
        e0 = max(e0, abs(np.sum(wl*g)/nodes[v]['wt']-1), abs(np.sum(wl*h)/nodes[v]['wt']-1)); e1 = max(e1, abs(T0loc(v, g, False)-A).max()/sc, abs(T0loc(v, h, True)-Bb).max()/sc)
        e2 = max(e2, abs(np.sum(wl*(h*A-g*Bb)))/nodes[v]['wt']/sc**2)
    # links: ball 0 of the chain of P is the bulk; one exit per ancestor; horizontal necklaces with 3 balls for every Q with more than one leaf
    rho0 = 2.0**-k; m = rho0**d; E, E1 = rho0**(-(d-1)/p+eps), rho0**(-(d-1)/q+eps); off, cnt = {}, 0; ex = {}
    def new(): nonlocal cnt; cnt += 1; return np.arange(4*(cnt-1), 4*cnt)
    ball = {}; ww = []
    for l, (w, anc) in enumerate(leaves):
        for m_, v in enumerate(reversed(anc)): ex[v, l] = 1+2*m_
        for i in range(2*len(anc)+2): ball['c', l, i] = new(); ww.append(w)
    Qh = [v for v in Q if len(under[v]) > 1]
    minw = wl.min()
    for v in Qh:
        for a in range(len(under[v])-1):
            for j in range(3): ball['h', v, a, j] = new(); ww.append(None)
    # all balls are given the same volume rho0^d * (smallest |P|); the quantities t below use the true |P|
    vol = m*minw; n = 4*cnt; W = np.full(n, vol/4); Bk = Block(n, W); t, tt = wl/(E1*vol), wl/(E*vol)
    F_ = {v: np.concatenate([[0], np.cumsum(wl[under[v]]*(Q[v][2]*Q[v][1]-Q[v][0]*Q[v][3])[under[v]])]) for v in Qh}
    for l, (w, anc) in enumerate(leaves):
        inv = {ex[v, l]: v for v in anc}; T_ = len(anc)
        for i in range(2*T_+1):
            parts = [ball['c', l, i], ball['c', l, i+1]]; v = inv.get(i); Hm = Hp = None
            if v is not None and v in F_:
                a = under[v].index(l)
                if a > 0: Hm = len(parts); parts.append(ball['h', v, a-1, 2])
                if a < len(under[v])-1: Hp = len(parts); parts.append(ball['h', v, a, 0])
            K_ = len(parts); vec = lambda *x: np.concatenate(list(x)+[0*ONE]*(K_-len(x)))
            F, H = [vec(E*ONE, E*ONE), vec(E*U4, E*U4)], [vec(E1*ONE, E1*ONE), vec(E1*U4, E1*U4)]
            be, bh = [vec(), vec(-t[l]*ONE, t[l]*ONE)], [vec(), vec(-tt[l]*ONE, tt[l]*ONE)]
            if v is not None:
                g, A, h, Bb = (x[l] for x in Q[v])
                f3, h3 = vec(E*(g*ONE+A*U4)), vec(E1*(h*ONE+Bb*U4)); b3 = vec(-A*t[l]*ONE, t[l]*(A*ONE-g*U4)); c3 = vec(-Bb*tt[l]*ONE, tt[l]*(Bb*ONE-h*U4))
                for pos, a_, sg in ((Hm, (a if v in F_ else 0), -1), (Hp, (a+1 if v in F_ else 0), 1)):
                    if pos is None: continue
                    f3[4*pos:4*pos+4] = E; h3[4*pos:4*pos+4] = E1; b3[4*pos:4*pos+4] = sg*F_[v][a_]/(E1*vol)
                if np.abs(f3).max() > 0 and np.abs(h3).max() > 0: F.append(f3); H.append(h3); be.append(b3); bh.append(c3)
            Bk.lemmaC(np.concatenate(parts), F, H, be, bh, vol)
    for v in Qh:
        for a in range(len(under[v])-1):
            s = F_[v][a+1]/(E1*vol)
            for j in range(2): Bk.lemmaC(np.concatenate([ball['h', v, a, j], ball['h', v, a, j+1]]), [E*np.ones(8)], [E1*np.ones(8)], [np.concatenate([-s*ONE, s*ONE])], [np.zeros(8)], vol)
    K1 = Bk.matrix(); e3 = 0
    for v in Q:
        g, A, h, Bb = Q[v]; b1, b2, w1, w2, ins = (np.zeros(n) for _ in range(5))
        for l in under[v]:
            for i in range(ex[v, l]+1): ix = ball['c', l, i]; b1[ix] = E*(g[l]*ONE+A[l]*U4); b2[ix] = E1*(h[l]*ONE+Bb[l]*U4); ins[ix] = 1
            w1[ball['c', l, 0]] = -A[l]*t[l]; w2[ball['c', l, 0]] = -Bb[l]*tt[l]
        for R in Qh:
            if set(under[R]) <= set(under[v]):
                for a in range(len(under[R])-1):
                    for j in range(3):
                        ix = ball['h', R, a, j]
                        if R == v: b1[ix] = E; b2[ix] = E1
                        if R >= v: ins[ix] = 1                                               # nodes are numbered in depth-first order: R below v or R = v
        sc1, sc2 = t.max()*(1+abs(A).max()+abs(g).max()), tt.max()*(1+abs(Bb).max()+abs(h).max())
        e3 = max(e3, abs((K1@(W*b1)-w1)*ins).max()/sc1, abs((K1.T@(W*b2)-w2)*ins).max()/sc2)
    return dict(leaves=nl, cubes=len(Q), points=n, mean_g_h="%.0e" % e0, T0_b="%.0e" % e1, mean_N="%.0e" % e2, links="%.0e" % e3, kernel=float("%.3g" % Bk.big))

if __name__ == "__main__":
    print("Part A: |T b_Q| and |T* b_Q'| on Q (max over ALL cubes Q of the tree); |T b_Q| outside Q; avg|b_Q|^p, avg|b_Q'|^q; sup|K_i| rho_i^d; ||T||")
    for N, nu, d, p, q, J in ((1, 1, 3, 1.2, 1.25, 6), (2, 1, 3, 1.2, 1.25, 6), (2, 1, 3, 1.2, 1.25, 30), (2, 2, 3, 1.2, 1.25, 14), (2, 1, 3, 1.4, 1.45, 6), (2, 1, 3, 1.4, 1.45, 22)):          # larger J: rounding, the values outside Q reach 1e16
        print(f"  N={N} nu={nu} d={d} p={p} q={q} J={J} (d-1)(1/p+1/q)-d={(d-1)*(1/p+1/q)-d:+.2f}:", partA(N, nu, d, p, q, J), flush=True)
    print("Part B: errors of mean one, of T_0 b = A and T_0* b' = B, of the zero mean of N_Q, of the links (all cubes at once); sup|K| rho^d")
    for N, nu, k1, k2, d, p, q, k in ((3, 1, 1, 1, 4, 1.05, 2.2, 20), (3, 1, 1, 1, 4, 1.05, 2.2, 60), (3, 2, 1, 1, 4, 1.05, 2.2, 60), (3, 3, 1, 1, 5, 1.1, 2.5, 60)):
        print(f"  N={N} nu={nu} k1={k1} k2={k2} d={d} p={p} q={q} rho0=2^-{k}:", partB(N, nu, k1, k2, d, p, q, k), flush=True)
