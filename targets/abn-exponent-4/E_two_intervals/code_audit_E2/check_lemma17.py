# Curated by Paata Ivanisvili
# Own test of Lemmas 16(ii), 17, 18, 21: potential theory for a base interval B with small pieces to the right and to the left.
import numpy as np
from martin import Martin
rng = np.random.default_rng(11)
def pieces(k, q, gl, gh):                           # k pieces of total length q, gaps log-uniform in [gl,gh]
    l = np.exp(rng.uniform(-6, 0, k)); l *= q/l.sum(); return [(float(np.exp(rng.uniform(np.log(gl), np.log(gh)))), float(x)) for x in l]
def Xi(P):
    s = y = 0; I = []; 
    for g, l in P: I.append((y+g, y+g+l)); y += g+l
    ends = [0]+[b for a, b in I]
    for j, (a, b) in enumerate(I):
        yy = a+(b-a)*(np.arange(300)+.5)/300; s += np.minimum(1, sum((I[i][0]-ends[i])/(yy-ends[i]) for i in range(j+1))).mean()*(b-a)
    return s, I
def setup(PR, PL, ell):
    XR, IR = Xi(PR) if PR else (0, []); XL, IL = Xi(PL) if PL else (0, []); T = [(-ell-b, -ell-a) for a, b in IL[::-1]]+[(-ell, 0)]+IR; M = Martin(T); return T, M, XR, XL, IR, IL
def side(M, T, idx, IR, ell, right=True):           # outward majorant on one side as (s, value, ds) list, s = distance from B
    S, V, D = [], [], []; cur = 0
    for j, (a, b) in list(zip(idx, IR))[::-1]:
        x, u = M.at(j); s = x if right else (-ell-x)[::-1]; u = u if right else u[::-1]; r = np.maximum(np.maximum.accumulate(u[::-1])[::-1], cur); ph = (np.arange(len(s))+.5)*np.pi/len(s); S.append(s); V.append(r); D.append((b-a)/2*np.sin(ph)*np.pi/len(s)); cur = r.max(); k = IR.index((a, b)); lo = IR[k-1][1] if k else 0
        if a > lo: th = (np.arange(200)+.5)/200*np.pi/2; S.append(lo+(a-lo)*np.sin(th)**2); V.append(np.full(200, cur)); D.append((a-lo)*2*np.sin(th)*np.cos(th)*np.pi/400)
    return (np.concatenate(S), np.concatenate(V), np.concatenate(D)) if S else (np.zeros(0),)*3
def lhs(T, M, IR, IL, ell, xs):
    nl = len(IL); R = side(M, T, range(nl+1, nl+1+len(IR)), IR, ell); L = side(M, T, range(nl-1, -1, -1), IL, ell, False); out = []
    for b in xs:                                    # b = distance of x from the right end
        a = ell-b; f = lambda Q, bb: (np.sqrt(a*b)/np.pi*Q[1]*Q[2]/np.sqrt(Q[0]*(Q[0]+ell))/(Q[0]+bb)).sum() if len(Q[0]) else 0; out.append(np.sqrt(a*b)+f(R, b)+f(L, a))
    return np.array(out), R, L
if __name__ == '__main__':
    worst = -9; w16 = 0; w18 = 9; n18 = 0
    for it in range(2500):
        ell = float(rng.uniform(.25, 2)); q = float(np.exp(rng.uniform(-8, -3.5))); kR, kL = rng.integers(1, 7), rng.integers(0, 5); fr = rng.uniform(.3, 1) if kL else 1
        PR = pieces(kR, q*fr, 1e-7, .02); PL = pieces(kL, q*(1-fr), 1e-7, .02) if kL else []; T, M, XR, XL, IR, IL = setup(PR, PL, ell); sig = max([b for a, b in IR+IL])
        t = 4*q; gd = lambda P: np.cumsum([g for g, l in P]); f = sum(l for P in (PR, PL) if P for G, (g, l) in zip(gd(P), P) if G >= t/4); v, R, L = lhs(T, M, IR, IL, ell, ell*np.linspace(.01, .99, 99)); r = (v.max()-.5*(ell+q)+.05*(XR+XL))/(q*q+t*q+sig*f); worst = max(worst, r)
        G = gd(PR)                                  # Lemma 16(ii) for the right side
        for i, (a, b) in enumerate(IR):
            if q <= .01 and b <= .01: mu = sum(l for H, (g, l) in zip(G, PR) if H >= G[i]/2); w16 = max(w16, M.at(len(IL)+1+i)[1].max()/(3*mu/np.sqrt(G[i])))
    print(f'Lemma 17: 2500 random sets (up to 6+4 pieces): max of [max_x(LHS) - (|B|+q)/2 + .05(Xi_R+Xi_L)]/(q^2+tq+sigma f) = {worst:.3f} (must stay bounded); Lemma 16(ii): max quotient {w16:.3f} (claim <= 1)')
    for it in range(4000):                          # Lemma 18: |T| = 1, tiny gaps
        k = rng.integers(2, 8); l = np.exp(rng.uniform(-7, 0, k)); l /= l.sum(); g = np.exp(rng.uniform(-16, -4, k-1)); I = []; y = 0
        for i in range(k): I.append((y, y+l[i])); y += l[i]+(g[i] if i < k-1 else 0)
        M = Martin(I); m = M.max(); d = 1-2*m; j0 = int(np.argmax([u.max() for u in M.u]))
        if d > .1: continue
        for side_ in (1, -1):
            G = 0; j = j0
            while 0 <= j+side_ < k:
                G += g[j] if side_ == 1 else g[j-1]; j += side_; qq = l[j:].sum() if side_ == 1 else l[:j+1].sum(); qq = min(qq, .5)
                if G <= qq/40: w18 = min(w18, d/(.29*qq/np.log(32*qq/G))); n18 += 1
    print(f'Lemma 18: {n18} cases, min of d/(.29 q/log(32q/G)) = {w18:.3f} (claim >= 1)')
