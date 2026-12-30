# Curated by Paata Ivanisvili
# N054, target -5: numerical check of the comb axioms (C1)-(C5) on examples.
# nu = p^*(arcsine measure of [-1,1]), m = deg p, U = log|p+sqrt(p^2-1)| (up to a constant), E = p^{-1}([-1,1]).
# Lines: p(Z) = cosh(W), W = u+iv, v mod 2 pi m, followed from large u down to u = 0.
import numpy as np, sys
rng = np.random.default_rng(1)
examples = {
 'segment':   [1,0],
 'hyperbola': [1,0,-1j],
 'tripod':    [2,0,0,-1],
 'cross':     [2,0,0,0,-1],
 'cubic':     [1,0.2,-1.4+0.3j,0.5j],
 'quartic':   [1,0,-1.1+0.6j,0.4,0.3-0.7j],
}
def lines(c, N):
    m = len(c)-1; dc = np.polyder(np.array(c,complex)); c = np.array(c,complex)
    v = 2*np.pi*m*(np.arange(N)+0.37)/N
    u = 6.0
    z = (np.exp(u+1j*v)/(2*c[0]))**(1.0/m)          # principal root, then correct the branch
    z = (np.exp(u)/(2*abs(c[0])))**(1.0/m)*np.exp(1j*(v-np.angle(c[0]))/m)
    us = np.concatenate([np.arange(6,0.3,-0.02),np.arange(0.3,0.02,-0.002),np.arange(0.02,-1e-9,-0.0005)])
    for u in us:
        w = np.cosh(u+1j*v)
        for _ in range(4):
            z = z-(np.polyval(c,z)-w)/np.polyval(dc,z)
    return v, z, m
def U(c,z):
    p = np.polyval(np.array(c,complex),z); s = np.sqrt(p-1)*np.sqrt(p+1)
    return np.log(np.maximum(abs(p+s),abs(p-s)))
def merge(c, pts, n=360, R=None):
    R = R or 1.25*max(1.0,abs(pts).max())
    x = np.linspace(-R,R,n); X,Y = np.meshgrid(x,x); val = U(c,X+1j*Y).ravel()
    h = x[1]-x[0]
    idx = (np.rint((pts.imag+R)/h).astype(int))*n+np.rint((pts.real+R)/h).astype(int)
    order = np.argsort(val); par = -np.ones(n*n,int); rank = np.empty(n*n,int); rank[order] = np.arange(n*n)
    members = {}
    K = len(pts); J = np.full((K,K),np.inf)
    where = {}
    for k,i in enumerate(idx): where.setdefault(i,[]).append(k)
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for i in order:
        par[i] = i; members[i] = list(where.get(i,[])); t = val[i]
        for a in members[i]:
            for b in members[i]: J[a,b] = min(J[a,b],t)
        r,s = divmod(i,n)
        for dr in (-1,0,1):
            for ds in (-1,0,1):
                rr,ss = r+dr,s+ds
                if (dr or ds) and 0<=rr<n and 0<=ss<n:
                    q = rr*n+ss
                    if par[q] >= 0:
                        A,B = find(i),find(q)
                        if A != B:
                            if members[A] and members[B]:
                                a = np.array(members[A]); b = np.array(members[B])
                                J[np.ix_(a,b)] = t; J[np.ix_(b,a)] = t
                            if len(members[A]) < len(members[B]): A,B = B,A
                            par[B] = A; members[A] += members[B]; members[B] = []
    return J, h
def between(a,b,x): return (a < x < b) if a < b else (x > a or x < b)
def sep(v1,v2,w1,w2): return between(v1,v2,w1) != between(v1,v2,w2)
for name,c in examples.items():
    N = 2400
    v,z,m = lines(c,N)
    p = np.polyval(np.array(c,complex),z)
    err = abs(p-np.cos(v)).max()
    D = abs(z[:,None]-z[None,:]); M = 2*np.pi*m
    dv = abs(v[:,None]-v[None,:]); dv = np.minimum(dv,M-dv)
    # partner: closest end among lines whose cos agrees and that are not neighbours
    D2 = np.where(dv < 4*M/N, np.inf, D); t = D2.argmin(1)
    ok = D2.min(1) < 0.02
    good = ok & (t[t] >= 0)
    invol = np.mean(np.minimum(abs(v[t[t]]-v),M-abs(v[t[t]]-v))[good] < 3*M/N)
    # local slope of tau: tau(v+h)-tau(v) = -h
    s = np.array([((v[t[(i+1)%N]]-v[t[i]]+M/2)%M)-M/2 for i in range(N)])/(M/N)
    slope = np.median(s[good]); frac = np.mean(abs(s[good]+1) < 1.01)
    cross = 0; tot = 0
    for _ in range(20000):
        i,k = rng.integers(0,N,2)
        if len({i,k,t[i],t[k]}) == 4 and ok[i] and ok[k] and min(dv[i,k],dv[i,t[k]],dv[t[i],k],dv[t[i],t[k]]) > 4*M/N:
            tot += 1; cross += sep(v[i],v[t[i]],v[k],v[t[k]])
    sel = np.sort(rng.choice(np.flatnonzero(good),60,replace=False))
    J,h = merge(c,z[sel]); Jt = J; tol = 8*np.sqrt(h) if False else 0.12
    w4 = w5 = n4 = n5 = 0; w4m = w5m = -9
    vs = v[sel]; ts = v[t[sel]]
    for i in range(60):
        for a in range(60):
            for b in range(60):
                if len({i,a,b}) == 3 and sep(vs[i],ts[i],vs[a],vs[b]):
                    n4 += 1; w4m = max(w4m,J[i,a]-J[a,b])
    for _ in range(60000):
        i,k,a,b = rng.choice(60,4,replace=False)
        if sep(vs[i],vs[k],vs[a],vs[b]):
            n5 += 1; w5m = max(w5m,J[i,a]-max(J[i,k],J[a,b]))
    print(f"{name:9s} m={m} p(e)-cos v: {err:.1e}; ends paired: {ok.mean():.3f}; tau^2=id: {invol:.3f}; median slope of tau {slope:.2f}, slope -1 for {frac:.3f}; crossings {cross}/{tot}; max violation of (C4) {w4m:.3f} ({n4} triples), (C5) {w5m:.3f} ({n5}); merging levels {np.unique(np.round(J[J<np.inf],1))[:8]}")
