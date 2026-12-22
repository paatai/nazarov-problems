# Curated by Paata Ivanisvili
"""Hostile audit A, script 4: Theorem 1 (which pairs are good), recomputed with 30 digits.

 (a) for random (s,d), d real in (1,60), 1<s<d: sign of (G) against sup over l and tau of theta_l(tau) - pi,
     theta_l computed from the product formula for arg Gamma (not from log Gamma):
        theta_l(tau) = sum_n [ T(a+n)-T(a+M+n)-T(a+N+n)+T(a+M+N+n) ],  a=(l-1)/2, M=(s+1)/2, N=(d-s+1)/2,
        T(x)=arg(x+i tau/2)  (the terms are O(n^{-3}); tail by Richardson extrapolation);
 (b) thresholds s_d and integer pairs;
 (c) the borderline pair (11/2,11): the smallest value of (pi-theta_l)/eta over l and eta;
 (d) Lemma 3.4: monotonicity of A'_eta(u+c)/Psi'(u) on a grid.
"""
import mpmath as mp, random
mp.mp.dps = 30

def T(x, eta):
    return mp.atan2(eta, x)

def theta_sum(l, s, d, tau, N0=32, K=6):
    a = mp.mpf(l-1)/2; M = (s+1)/2; N = (d-s+1)/2; eta = tau/2
    N0 = int(max(N0, 4*eta, 4*(M+N)))
    S = mp.mpf(0); sv = []; marks = {N0*2**i for i in range(K+1)}
    for n in range(N0*2**K+1):
        if n in marks:
            sv.append(S)
        S += T(a+n, eta)-T(a+M+n, eta)-T(a+N+n, eta)+T(a+M+N+n, eta)
    for m in range(K):
        f = mp.mpf(2)**(2+m)
        sv = [(f*sv[i+1]-sv[i])/(f-1) for i in range(len(sv)-1)]
    return sv[0]

def theta(l, s, d, tau):
    e = tau/2
    A = lambda x: mp.im(mp.loggamma(mp.mpc(x, e)))
    return A((l+s)/2)+A((l+d-s)/2)-A(mp.mpf(l-1)/2)-A((l+d+1)/2)

def G(s, d):
    return mp.digamma(mp.mpf(3)/2)+mp.digamma((d+1)/2)-mp.digamma(s/2)-mp.digamma((d-s)/2)

if __name__ == "__main__":
    random.seed(5)
    w = 0
    for (l, s, d, tau) in [(0, 2, 4, 1), (0, mp.mpf('5.5'), 11, mp.mpf('0.3')), (1, 3, 7, 5), (3, mp.mpf('1.2'), 3, mp.mpf('0.1')), (0, 6, 12, mp.mpf('0.2'))]:
        x = theta_sum(l, mp.mpf(s), mp.mpf(d), mp.mpf(tau)); y = theta(l, mp.mpf(s), mp.mpf(d), mp.mpf(tau)); w = max(w, abs(x-y))
    print("product formula against log Gamma: largest difference", mp.nstr(w, 3))
    mism = 0; cnt = 0
    taus = [mp.mpf(10)**(mp.mpf(k)/4) for k in range(-12, 13)]
    for _ in range(250):
        d = mp.mpf(random.uniform(1.05, 60)) if random.random() < .5 else mp.mpf(random.randint(2, 40))
        s = mp.mpf(random.uniform(1.0001, float(d)-0.0001)); g = G(s, d)
        if abs(g) < 1e-4: continue
        th = [theta(l, s, d, t) for l in (0, 1, 2, 3, 6, 15) for t in taus]
        good = max(th) < mp.pi; cnt += 1
        if good != (g > 0) or min(th) <= 0:
            mism += 1; print("MISMATCH", d, s, g, max(th)-mp.pi, min(th))
    print("random pairs:", cnt, "mismatches:", mism)
    for d in range(12, 19):
        f = lambda s: G(s, mp.mpf(d))
        lo, hi = mp.mpf(3), mp.mpf(d)/2
        for _ in range(80):
            m = (lo+hi)/2
            if f(m) > 0: lo = m
            else: hi = m
        print("d=%d s_d=%s" % (d, mp.nstr(lo, 8)))
    print("g(11) =", mp.nstr(G(mp.mpf(11)/2, mp.mpf(11)), 12), " 4 log 2 - pi + 199/420 =", mp.nstr(4*mp.log(2)-mp.pi+mp.mpf(199)/420, 12), " g(12) =", mp.nstr(G(mp.mpf(6), mp.mpf(12)), 12))
    bad = {}
    for d in range(2, 41):
        bad[d] = [n for n in range(2, d) if G(mp.mpf(n), mp.mpf(d)) < 0]
    print("integers n (1<n<d) that are not good: ", {d: v for d, v in bad.items() if v and d <= 18}, " none for d<=11:", all(not bad[d] for d in range(2, 12)))
    print("for 16<=d<=40 the good n are exactly min(n,d-n)<=3:", all(bad[d] == [n for n in range(2, d) if min(n, d-n) >= 4] for d in range(16, 41)))
    m = min(((mp.pi-theta(l, mp.mpf(11)/2, mp.mpf(11), 2*e))/e, l, e) for l in range(0, 12) for e in [mp.mpf(10)**(mp.mpf(k)/5) for k in range(-20, 11)])
    print("pair (11/2,11): min over l<12 and 1e-4<=eta<=100 of (pi-theta_l)/eta =", mp.nstr(m[0], 8), "at l=%d eta=%s" % (m[1], mp.nstr(m[2], 3)))
    ok = True
    for c in (0, mp.mpf(1)/2, 1, 3, 10):
        for eta in ('0.01', '0.3', '1', '5', '50'):
            eta = mp.mpf(eta); prev = None
            for j in range(1, 41):
                u = mp.mpf(j)/4; r = mp.im(mp.digamma(mp.mpc(u+c, eta)))/mp.polygamma(1, u)
                if prev is not None and r <= prev: ok = False
                prev = r
    print("Lemma 3.4 on the grid:", ok)
