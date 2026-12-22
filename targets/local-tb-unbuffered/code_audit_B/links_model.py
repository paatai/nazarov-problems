"""Curated by Paata Ivanisvili

Finite linear algebra models of the links of Sections 4.4, 5.3 and 6.4 of blind_reconstruction_A.md (own code, own choice of dual functions).
Every ball carries 4 points of equal weight; on a ball e_1 = E, e_2 = E u, e_1' = E', e_2' = E' u with u = (1,-1,1,-1).  |P| = 1, |ball| = rho0^d.
Ball 0 plays the role of the bulk of P: 'T e_2 = -chi_P' becomes T e_2 = -t_0 theta_0.
(X)      one chain, several nested cubes with their own coefficients (g,A), the same for b^1 and b^2
(X'),(H) two nested cubes R in Q, five P, different coefficients (g,A), (h,B) with sum N_Q |P| = 0, horizontal necklaces
(zones)  three zones with random directions, connecting kernels, Lemma D for every cut
Reported: maximal relative error of the claimed identities for T and T*, and sup |K_i| rho^d (must stay bounded as rho0 -> 0 iff (d-1)(1/p+1/q) > d).
"""
import numpy as np
rng = np.random.default_rng(11)
U4, ONE = np.array([1., -1, 1, -1]), np.ones(4)

class Space:
    def __init__(self, names, d, p, q, k, eps):
        self.ix = {nm: np.arange(4*s, 4*s+4) for s, nm in enumerate(names)}; self.n = 4*len(names)
        self.rho0 = 2.0**-k; self.m = self.rho0**d; self.W = np.full(self.n, self.m/4)
        self.E, self.E1 = self.rho0**(-(d-1)/p+eps), self.rho0**(-(d-1)/q+eps)
        self.t, self.tt = 1/(self.E1*self.m), 1/(self.E*self.m)
        self.K = np.zeros((self.n, self.n)); self.big = 0.0; self.names = names
    def on(self, nm, f): z = np.zeros(self.n); z[self.ix[nm]] = f; return z
    def th(self, nm): return self.on(nm, ONE)
    def ip(self, f, g): return np.sum(self.W*f*g)
    def duals(self, F):
        """dual system inside span(F): <n_a,f_c> = delta_ac; the size condition of Lemma C is then checked through sup|K|"""
        G = np.array([[self.ip(a, b) for b in F] for a in F]); sc = np.sqrt(np.diag(G)); G = G/np.outer(sc, sc)
        I = np.linalg.inv(G); return [sum(I[a, b]/(sc[a]*sc[b])*F[b] for b in range(len(F))) for a in range(len(F))]
    def lemmaC(self, F, H, be, bh):
        C1 = np.array([[self.ip(b, h) for h in H] for b in be]); C2 = np.array([[self.ip(f, b) for b in bh] for f in F])
        assert np.allclose(C1, C2, atol=1e-8*(1+abs(C1).max()), rtol=1e-8), ("compatibility", C1, C2)
        N1, N2 = self.duals(F), self.duals(H)
        Ki = sum(np.outer(b, a) for b, a in zip(be, N1))+sum(np.outer(a, b) for a, b in zip(N2, bh))
        self.add(Ki-sum(C1[a, b]*np.outer(N2[b], N1[a]) for a in range(len(F)) for b in range(len(H))))
    def add(self, Ki): self.K += Ki; self.big = max(self.big, abs(Ki).max()*self.m)
    def T(self, f): return self.K@(self.W*f)
    def Ts(self, f): return self.K.T@(self.W*f)

def exit_links(d, p, q, k, eps=.01, M=12, exits=(3, 6, 9)):
    S = Space(list(range(M+1)), d, p, q, k, eps); th = [S.th(i) for i in range(M+1)]
    e = [S.E*sum(S.on(i, f) for i in range(M+1)) for f in (ONE, U4)]; h = [S.E1*sum(S.on(i, f) for i in range(M+1)) for f in (ONE, U4)]
    co = {i: rng.normal(size=2)*[1, 10.0**rng.integers(-3, 4)] for i in exits}
    for i in range(M):
        r = th[i]+th[i+1]; F, H = [e[0]*r, e[1]*r], [h[0]*r, h[1]*r]
        be, bh = [0*r, -S.t*th[i]+S.t*th[i+1]], [0*r, -S.tt*th[i]+S.tt*th[i+1]]
        if i in exits:
            g, A = co[i]; o = S.on(i+1, U4)
            F.append((g*e[0]+A*e[1])*th[i+1]); H.append((g*h[0]+A*h[1])*th[i+1]); be.append(g*o/S.ip(o, h[1])); bh.append(g*o/S.ip(o, e[1]))
        S.lemmaC(F, H, be, bh)
    err = max(abs(S.T(e[0])[:-4]).max()/S.t, abs((S.T(e[1])+S.t*th[0])[:-4]).max()/S.t, abs(S.Ts(h[0])[:-4]).max()/S.tt, abs((S.Ts(h[1])+S.tt*th[0])[:-4]).max()/S.tt)
    out = 0
    for i in exits:
        g, A = co[i]; ins = sum(th[:i+1]); V, V1 = (g*e[0]+A*e[1])*ins, (g*h[0]+A*h[1])*ins; sc = abs(g)+abs(A)
        r1, r2 = S.T(V)+A*S.t*th[0], S.Ts(V1)+A*S.tt*th[0]
        err = max(err, abs(r1*ins).max()/(sc*S.t), abs(r2*ins).max()/(sc*S.tt)); out = max(out, abs(r1*th[i+1]).max()/(sc*S.t))
        assert abs(r1*(1-ins-th[i+1])).max() < 1e-7*sc*S.t                       # nothing farther out
    return err, S.big, out

def horizontal(d, p, q, k, eps=.005, nP=5, Rset=(0, 1, 2), iR=3, iQ=6, Mb=8, LH=4):
    names = [('c', P, i) for P in range(nP) for i in range(Mb+1)]+[('hR', l, j) for l in range(len(Rset)-1) for j in range(LH)]+[('hQ', l, j) for l in range(nP-1) for j in range(LH)]
    S = Space(names, d, p, q, k, eps); th = {nm: S.th(nm) for nm in names}
    e = {P: [S.E*sum(S.on(('c', P, i), f) for i in range(Mb+1)) for f in (ONE, U4)] for P in range(nP)}
    h = {P: [S.E1*sum(S.on(('c', P, i), f) for i in range(Mb+1)) for f in (ONE, U4)] for P in range(nP)}
    data = {}
    for X, Ps in (('R', Rset), ('Q', range(nP))):
        g, A, hh, B = rng.normal(size=(4, len(Ps))); A *= 30; B *= 30; g[0] *= 1e-3; A[0] *= 1e-3; hh = hh-hh.mean()+1
        A = A+np.sum(g*B-hh*A)/np.sum(hh); N = hh*A-g*B; assert abs(N.sum()) < 1e-9                      # (5.3)
        data[X] = dict(zip(Ps, zip(g, A, hh, B))), np.concatenate([[0], np.cumsum(N)])
    for P in range(nP):
        for i in range(Mb):
            b0, b1 = ('c', P, i), ('c', P, i+1); r = th[b0]+th[b1]
            F, H = [e[P][0]*r, e[P][1]*r], [h[P][0]*r, h[P][1]*r]
            be, bh = [0*r, -S.t*th[b0]+S.t*th[b1]], [0*r, -S.tt*th[b0]+S.tt*th[b1]]
            X = 'R' if (P in Rset and i == iR) else 'Q' if i == iQ else None
            if X:
                D, FF = data[X]; l = list(D).index(P); g, A, hh, B = D[P]; nl = len(D)
                Hm = th['h'+X, l-1, LH-1] if l > 0 else 0*r; Hp = th['h'+X, l, 0] if l < nl-1 else 0*r
                s0, s1 = FF[l]/(S.E1*S.m), FF[l+1]/(S.E1*S.m)
                psi = S.on(b1, ONE)*A*S.t-S.on(b1, U4)*g*S.t; psi1 = S.on(b1, ONE)*B*S.tt-S.on(b1, U4)*hh*S.tt
                F.append((g*e[P][0]+A*e[P][1])*th[b0]+S.E*(Hm+Hp)); H.append((hh*h[P][0]+B*h[P][1])*th[b0]+S.E1*(Hm+Hp))
                be.append(-A*S.t*th[b0]-s0*Hm+s1*Hp+psi); bh.append(-B*S.tt*th[b0]+psi1)
            S.lemmaC(F, H, be, bh)
    for X in 'RQ':
        FF = data[X][1]
        for l in range(len(data[X][0])-1):
            for j in range(LH-1):
                a, b = th['h'+X, l, j], th['h'+X, l, j+1]; s = FF[l+1]/(S.E1*S.m)
                S.lemmaC([S.E*(a+b)], [S.E1*(a+b)], [-s*a+s*b], [0*a])
    err = 0
    for X, last in (('R', iR), ('Q', iQ)):
        D = data[X][0]; hb = sum(th[nm] for nm in names if nm[0] == 'h'+X)
        ins = sum(th['c', P, i] for P in D for i in range(last+1)); inside = ins+hb+(sum(th[nm] for nm in names if nm[0] == 'hR') if X == 'Q' else 0)
        b1 = sum(D[P][0]*e[P][0]+D[P][1]*e[P][1] for P in D)*ins+S.E*hb; b2 = sum(D[P][2]*h[P][0]+D[P][3]*h[P][1] for P in D)*ins+S.E1*hb
        w1 = sum(-D[P][1]*S.t*th['c', P, 0] for P in D); w2 = sum(-D[P][3]*S.tt*th['c', P, 0] for P in D)
        err = max(err, abs((S.T(b1)-w1)*inside).max()/abs(w1).max(), abs((S.Ts(b2)-w2)*inside).max()/abs(w2).max())
    return err, S.big

def zones(d, p, q, k, eps=.01, lens=(11, 12, 13)):
    """ball 0: bulk, ball 1: B_J, then the zones N_s, ..., 1 from the inside to the outside"""
    M = 1+sum(lens); S = Space(list(range(M+1)), d, p, q, k, eps); th = [S.th(i) for i in range(M+1)]
    e = [S.E*sum(S.on(i, f) for i in range(M+1)) for f in (ONE, U4)]; h = [S.E1*sum(S.on(i, f) for i in range(M+1)) for f in (ONE, U4)]
    r = th[0]+th[1]; S.lemmaC([e[0]*r, e[1]*r], [h[0]*r, h[1]*r], [0*r, -S.t*th[0]+S.t*th[1]], [0*r, -S.tt*th[0]+S.tt*th[1]])
    dual = lambda f, i: S.on(i, 1.0)*f/S.ip(S.on(i, 1.0)*f, f)                    # f_V and f_U are orthogonal on every ball
    Z, a = [], 2
    pend = [(np.array([1, 0.]), 0*e[0], 0*e[0]), (np.array([0, 1.]), S.t*th[1], S.tt*th[1])]            # (coordinates, r(X), r'(X')) produced so far at the open end
    openU = [1]
    for ln in lens:
        b = a+ln-1; ph = rng.uniform(0, 2*np.pi); v = np.array([np.cos(ph), np.sin(ph)]); u = np.array([-v[1], v[0]])
        fV, fU, hV, hU = v[0]*e[0]+v[1]*e[1], u[0]*e[0]+u[1]*e[1], v[0]*h[0]+v[1]*h[1], u[0]*h[0]+u[1]*h[1]
        nV, nU, mV, mU = [{i: dual(f, i) for i in range(a, b+1)} for f in (fV, fU, hV, hU)]
        z = 0*fV; Kz = 0
        for j in range(a, b+1):
            Kz = Kz+np.outer(mU[j], nV.get(j-1, z)-nV.get(j-2, z))+np.outer(mV[j], nU.get(j+1, z)-nU.get(j+2, z))        # (6.2)
        S.add(Kz)
        # connecting kernel: cancels what is pending at the open end and the terms at a+1 of this zone (coordinates: V, U basis)
        loc = openU+[a, a+1]; r = sum(th[i] for i in loc)
        def lin(which, x): return sum((x@c)*(w1 if which == 0 else w2) for c, w1, w2 in pend)+(x@v)*(mU[a+1] if which == 0 else nU[a+1])
        E1, E2 = np.array([1, 0.]), np.array([0, 1.])
        S.lemmaC([e[0]*r, e[1]*r], [h[0]*r, h[1]*r], [-lin(0, E1), -lin(0, E2)], [-lin(1, E1), -lin(1, E2)])
        pend = [(v, z, z), (u, mV[b-1], nV[b-1])]; openU = [b-1, b]; Z.append((a, b, v)); a = b+1
    inner = np.ones(S.n); inner[S.ix[M-1]] = 0
    err = max(abs(S.T(e[0])*inner).max()/S.t, abs((S.T(e[1])+S.t*th[0])*inner).max()/S.t, abs(S.Ts(h[0])*inner).max()/S.tt, abs((S.Ts(h[1])+S.tt*th[0])*inner).max()/S.tt)
    good = []
    for zi, (a, b, v) in enumerate(Z):
        for c in range(a, b+1):
            ins = sum(th[:c+1]); r1 = S.T((v[0]*e[0]+v[1]*e[1])*ins)+v[1]*S.t*th[0]; r2 = S.Ts((v[0]*h[0]+v[1]*h[1])*ins)+v[1]*S.tt*th[0]
            allow = np.ones(S.n)
            if c+2 <= M: allow[S.ix[c+2]] = 0
            ok = max(abs(r1*allow).max()/S.t, abs(r2*allow).max()/S.tt) < 1e-7
            good.append((zi, c-a, b-c, ok))
    bad = [(z, x, y) for z, x, y, ok in good if not ok]
    return err, S.big, bad

if __name__ == "__main__":
    print("(X): identities T e_1=0, T e_2=-chi, T(V 1_Q) = -A chi on Q, the same for T*; third number: size of T b_Q outside Q / (|V| E)")
    for d, p, q in ((3, 1.25, 1.25), (3, 1.05, 1.7), (5, 1.5, 1.5), (3, 1.4, 1.4)):
        print(f"  d={d} p={p} q={q} (d-1)(1/p+1/q)-d={(d-1)*(1/p+1/q)-d:+.3f}:", [(k, "err %.0e, sup|K|rho^d %.3g, %.2g" % exit_links(d, p, q, k)) for k in (6, 12, 24, 48)])
    print("(X'),(H):")
    for d, p, q in ((4, 1.05, 2.2), (4, 1.02, 2.6), (6, 1.1, 3.0), (4, 1.2, 2.2)):
        print(f"  d={d} p={p} q={q} (d-1)(1/p+1/q)-d={(d-1)*(1/p+1/q)-d:+.3f}:", [(k, "err %.0e, sup|K|rho^d %.3g" % horizontal(d, p, q, k)) for k in (10, 30, 60)])
    print("zones: identities; cuts (zone, distance to its first ball, distance to its last ball) for which Lemma D fails:")
    for d, p, q in ((3, 1.25, 1.25), (4, 1.3, 1.4), (3, 1.4, 1.4)):
        for k in (6, 24):
            e, s, bad = zones(d, p, q, k); print(f"  d={d} p={p} q={q} rho0=2^-{k}: err %.0e, sup|K|rho^d %.3g, failing cuts:" % (e, s), bad)
