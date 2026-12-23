"""Finite check of the necklace correction (Section 4, Step 3).
Every ball carries 4 sample points with equal weights; bulk of P: 4 points. Patterns u1=1, u2=(+,-,+,-), orthogonal.
Checks: T e1=0, T e2=-chi, T* e1'=0, T* e2'=-chi, and for cuts at links i_Q (one cube Q per link)
T(v 1_{<=i_Q}) = -A_Q chi on the balls <= i_Q, the same for T*, with v=g_Q e1+A_Q e2, v'=g_Q e1'+A_Q e2'.
Also reports sup|K_i| * rho_i^d (on the necklace it stays bounded when rho->0 iff 1/p+1/q > 1+1/(d-1))."""
import numpy as np
rng = np.random.default_rng(1)

def build(d, p, q, J, eps=1e-2, Mneck=12, cuts=(3, 6, 9), amp=0.05):
    a, a2 = d/p-eps, d/q-eps
    rho = 2.0**(-J)
    E, E2 = rho**(-(d-1)/p+eps), rho**(-(d-1)/q+eps)
    rad = [2.0**(-4)]+[2.0**(-i-4) for i in range(1, J-3)]           # B_0, shells B_1.. down to radius ~ rho
    Is = len(rad)-1
    rad += [rho]*Mneck
    M = len(rad)-1
    F = [None]*(M+1); G = [None]*(M+1)                                # sizes for (e1,e2) and (e1',e2')
    for i in range(1, M+1):
        F[i] = amp*2**((i-1)*a) if i <= Is else E
        G[i] = amp*2**((i-1)*a2) if i <= Is else E2
    vol = np.array([r**d for r in rad])
    n = 4+4*(M+1)
    w = np.zeros(n); w[:4] = (1-vol[:Is+1].sum())/4
    idx = [np.arange(4+4*i, 8+4*i) for i in range(M+1)]
    for i in range(M+1): w[idx[i]] = vol[i]/4
    chi = np.zeros(n); chi[:4+4*(Is+1)] = 1.0
    chi[0] = 0.3                                                      # a boundary layer where chi<1
    u2 = np.array([1, -1, 1, -1.0])
    def funcs(S):
        e1 = np.zeros(n); e2 = np.zeros(n); e1[:4] = .5
        for i in range(1, M+1): e1[idx[i]] = S[i]; e2[idx[i]] = S[i]*u2
        rest = (e1*w)[:4+4*(Is+1)].sum(); f0 = (1-rest)/vol[0]
        e1[idx[0]] = f0; e2[idx[0]] = u2
        return e1, e2, f0
    e1, e2, f0 = funcs(F); h1, h2, g0 = funcs(G)
    assert f0 > 0 and g0 > 0
    ip = lambda f, g: (w*f*g).sum()
    mu, mu2 = ip(chi, h1), ip(chi, e1)
    assert abs(mu-mu2) < 1e-12, (mu, mu2)
    th = [np.zeros(n) for _ in range(M+1)]
    for i in range(M+1): th[i][idx[i]] = 1.0
    t = [mu/ip(th[i+1], h1) for i in range(M)]; t2 = [mu/ip(th[i+1], e1) for i in range(M)]
    def dual(i, e1, e2):
        v = np.zeros(n); z = np.zeros(n)
        v[idx[i]] = 1/(e1[idx[i][0]]*vol[i]); z[idx[i]] = u2/(e2[idx[i][0]]*vol[i]); return v, z
    def FR(fs, ns, beta, fp, npr, betap):
        K = np.zeros((n, n))
        for a_ in range(len(fs)):
            for b_ in range(len(fp)):
                c1, c2 = ip(beta[a_], fp[b_]), ip(fs[a_], betap[b_])
                assert abs(c1-c2) < 1e-9*(1+abs(c1)), ("compat", a_, b_, c1, c2)
                K -= c1*np.outer(npr[b_], ns[a_])
            K += np.outer(beta[a_], ns[a_])
        for b_ in range(len(fp)): K += np.outer(npr[b_], betap[b_])
        return K
    Ks = []; sizes = []; Qs = {}
    for i in range(M):
        b2 = (-chi if i == 0 else -t[i-1]*th[i])+t[i]*th[i+1]
        c2 = (-chi if i == 0 else -t2[i-1]*th[i])+t2[i]*th[i+1]
        reg = np.zeros(n); reg[idx[i]] = 1; reg[idx[i+1]] = 1
        if i == 0: reg[:4] = 1
        f = [e1*reg, e2*reg]; fp = [h1*reg, h2*reg]
        if i == 0: f = [e1*(reg+0), e2*reg]; fp = [h1*reg, h2*reg]; 
        n1, n2 = dual(i, e1, e2); m1, m2 = dual(i, h1, h2); z = np.zeros(n)
        if i == 0:                                                    # chi lives on all of P: test functions restricted to P
            regP = np.zeros(n); regP[:4+4*(Is+1)] = 1
            f = [e1*regP, e2*regP]; fp = [h1*regP, h2*regP]
        ns, ms, be, bp = [n1, n2], [m1, m2], [z, b2], [z, c2]
        k = i-Is
        if k in cuts:
            g, A = rng.normal(size=2)*np.array([1, 30.]); Qs[i] = (g, A)
            pl = np.zeros(n); pl[idx[i+1]] = 1
            v, vp = g*e1+A*e2, g*h1+A*h2; nv = np.hypot(g, A)
            hat1, hat2 = dual(i+1, h1, h2)                            # psi: <psi,h1>=0, <psi,h2>=g*mu
            psi = g*mu*hat2
            hat1, hat2 = dual(i+1, e1, e2); psip = g*mu*hat2
            q1, q2 = dual(i+1, e1, e2); r1, r2 = dual(i+1, h1, h2); c, s_ = g/nv, A/nv
            n3 = (c*q1+s_*q2-c*n1-s_*n2)/nv; m3 = (c*r1+s_*r2-c*m1-s_*m2)/nv
            f.append(v*pl); fp.append(vp*pl); ns.append(n3); ms.append(m3); be.append(psi); bp.append(psip)
        K = FR(f, ns, be, fp, ms, bp); Ks.append(K); sizes.append(np.abs(K).max()*rad[i]**d)
    K = sum(Ks)
    T = lambda f: K@(w*f); Ts = lambda f: K.T@(w*f)
    last = np.ones(n); last[idx[M]] = 0
    rel = lambda r, ref: np.abs(r).max()/ref
    err = [rel(T(e1)*last, E), rel((T(e2)+chi)*last, E), rel(Ts(h1)*last, E2), rel((Ts(h2)+chi)*last, E2)]
    for i, (g, A) in Qs.items():
        ins = np.zeros(n); ins[:4+4*(i+1)] = 1
        v, vp = (g*e1+A*e2)*ins, (g*h1+A*h2)*ins
        err += [rel((T(v)+A*chi)*ins, E*abs(A)), rel((Ts(vp)+A*chi)*ins, E2*abs(A))]
    Lp = ((w*np.abs(e1)**p).sum(), (w*np.abs(h1)**q).sum())
    neck = np.zeros(n); neck[4+4*(Is+1):] = 1
    nl = (w*neck*np.abs(e1)**p).sum()/(Mneck*rho)                      # necklace mass per unit length
    return max(err), (sizes[0], max(sizes[1:Is]), max(sizes[Is:])), Lp, nl

for d, p, q in [(3, 1.2, 1.2), (3, 1.1, 1.5), (4, 1.3, 1.3), (3, 1.45, 1.45), (3, 1.6, 1.4)]:
    crit = 1/p+1/q-1-1/(d-1)
    print("d=%d p=%.2f q=%.2f  1/p+1/q-1-1/(d-1)=%+.3f" % (d, p, q, crit))
    for J in (8, 14, 20, 26):
        e, s, Lp, nl = build(d, p, q, J)
        print("   rho=2^-%d  max rel.error %.1e  |K_i|rho_i^d: first link %.3g, shells %.3g, necklace %.3g  ||e1||_p^p=%.3g ||e1'||_q^q=%.3g" % (J, e, s[0], s[1], s[2], Lp[0], Lp[1]))
