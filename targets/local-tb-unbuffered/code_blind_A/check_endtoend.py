"""End-to-end finite model of Section 4 (symmetric case): the tree operator T_0 plus one chain of balls for every
leaf P with one exit link for EVERY cube Q of the tree that contains P. For every cube Q of the tree we build b_Q
(coefficients (g_Q,A_Q) on P and on the balls of the chain of P that lie in Q) and check T b_Q = 0 on Q.
(T_0 is localised to Q here: in the tree the steps of the strict ancestors of Q are not separated in scale from Q, while
in the real construction they contribute only O(1) to T b_Q on Q, see (B3).)  Prints also ||T||_{2->2}, the sup of ||b_Q||_p^p/|Q| for p=1.2 and the size |K| * volume on the chains."""
import numpy as np, sys
nu, N = 2, int(sys.argv[1]); pi = 2.0**(-nu); r = 2.0**(nu+2); p = 1.2
nodes = []; leaves = []
delta = lambda j, n: 2.0**(N-n)*r**(-j)
def grow(a, sg, j, n, W, prob, anc):
    w = a+sg*delta(j, n); me = len(nodes); nodes.append([W, w, a, prob, [], []]); anc = anc+[me]
    if delta(j, n) <= 1:
        leaves.append((prob, anc))
        for q in anc: nodes[q][5].append(len(leaves)-1)
    else:
        nodes[me][4].append(grow(a, sg, j+1, n+1, w, prob*(1-pi), anc))
        nodes[me][4].append(grow(a, sg, j-1, n+1, w, prob*pi, anc) if j >= 1 else grow(w, -sg, 0, n+1, w, prob*pi, anc))
    return me
grow(0.0, 1, 0, 0, 0.0, 1.0, [])
nl = len(leaves)
def pair(root):
    out = {}; st = [(root, 1.0, 0.0)]
    while st:
        k, g, A = st.pop(); W, w, a, pr, ch, lv = nodes[k]; A += g*(w-W)
        if not ch: out[lv[0]] = (g, A)
        else:
            gm = A/(w-a); gp = (g-(1-pi)*gm)/pi; st += [(ch[0], gm, A), (ch[1], gp, A)]
    return out
coef = {q: pair(q) for q in range(len(nodes))}
E, vr = 40.0, 1e-3                                       # E^2*vr=1.6>=1, E^p*vr=0.084
u = np.array([1., -1, 1, -1]); one = np.ones(4)
off = []; vols = []; tot = 0
for (pr, anc) in leaves:
    m = len(anc)+2; off.append(tot); tot += 4*(m+1); vols += [pr]+[vr*pr]*m
w = np.repeat(np.array(vols)/4, 4); K = np.zeros((tot, tot)); K1 = np.zeros((tot, tot)); ksize = 0
for q, (W, wt, a, pr, ch, lv) in enumerate(nodes):       # T_0 acts on the bulk points
    idx = np.concatenate([np.arange(off[l], off[l]+4) for l in lv]); K[np.ix_(idx, idx)] += (wt-W)/pr
exitidx = {}
for l, (pr, anc) in enumerate(leaves):
    m = len(anc)+2; n = 4*(m+1); I = np.arange(off[l], off[l]+n); wl = w[I]; ip = lambda f, g: (wl*f*g).sum()
    on = lambda b, vec=one: np.concatenate([np.zeros(4*b), vec, np.zeros(n-4*b-4)])
    S = [1.]+[E]*m; vol = [pr]+[vr*pr]*m
    e1 = sum(on(b, S[b]*one) for b in range(m+1)); e2 = sum(on(b, S[b]*u) for b in range(m+1))
    dual = lambda b: (on(b, one)/(S[b]*vol[b]), on(b, u)/(S[b]*vol[b]))
    t = [pr/ip(on(i+1), e1) for i in range(m)]; Kl = np.zeros((n, n))
    ex = {i+1: anc[len(anc)-1-i] for i in range(len(anc))}   # link i+1 is the exit of the i-th smallest cube
    for i in range(m):
        be = (-on(0) if i == 0 else -t[i-1]*on(i))+t[i]*on(i+1); reg = on(i)+on(i+1); n1, n2 = dual(i)
        fs, ns, bs = [e1*reg, e2*reg], [n1, n2], [np.zeros(n), be]
        if i in ex:
            q = ex[i]; exitidx[(l, q)] = i; g, A = coef[q][l]; nv = np.hypot(g, A)
            if nv > 0:
                d1, d2 = dual(i+1); fs.append((g*e1+A*e2)*on(i+1)); ns.append((g*(d1-n1)+A*(d2-n2))/nv**2); bs.append(g*pr*d2)
        dK = np.zeros((n, n))
        for x in range(len(fs)):
            dK += np.outer(bs[x], ns[x])+np.outer(ns[x], bs[x])
            for y in range(len(fs)):
                c1, c2 = ip(bs[x], fs[y]), ip(fs[x], bs[y]); assert abs(c1-c2) <= 1e-7*pr*(1+abs(c1)/pr), (c1, c2)
                dK -= c1*np.outer(ns[y], ns[x])
        if i > 0: ksize = max(ksize, np.abs(dK).max()*vol[i])
        Kl += dK
    K[np.ix_(I, I)] += Kl; K1[np.ix_(I, I)] += Kl
worst = 0; Lp = 0; outside = 0
for q in range(len(nodes)):
    b = np.zeros(tot); ins = np.zeros(tot); mass = nodes[q][3]; big = 0
    for l, (g, A) in coef[q].items():
        k = exitidx[(l, q)]; e = np.concatenate([one]+[E*one]*k); f = np.concatenate([u]+[E*u]*k)
        b[off[l]:off[l]+4*(k+1)] = g*e+A*f; ins[off[l]:off[l]+4*(k+1)] = 1; big = max(big, abs(g)+abs(A))
    Tb = K1@(w*b); st = [q]
    while st:                                            # T_0 localised to Q
        k = st.pop(); W, wt, a, pr, ch, lv = nodes[k]; st += ch
        idx = np.concatenate([np.arange(off[l], off[l]+4) for l in lv]); Tb[idx] += (wt-W)*(w[idx]*b[idx]).sum()/pr
    worst = max(worst, np.abs(Tb*ins).max()/(1+big*E)); outside = max(outside, np.abs(Tb*(1-ins)).max())
    Lp = max(Lp, (w*np.abs(b)**p).sum()/mass)
nrm = np.abs(np.linalg.eigvalsh(K*np.sqrt(np.outer(w, w)))).max()
print("N=%d cubes=%d leaves=%d points=%d | symmetric K: %s | max |T b_Q| on Q / (E max(|g|+|A|)) = %.1e | outside Q %.3g | sup ||b_Q||_p^p/|Q| = %.1f | ||T||=%.1f (L=%g) | |K|*vol on chains %.2f"
      % (N, len(nodes), nl, tot, np.allclose(K, K.T), worst, outside, Lp, nrm, 2.0**N, ksize))
