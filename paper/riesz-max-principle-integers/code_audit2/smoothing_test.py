# Curated by Paata Ivanisvili
# N047, paper audit 2: test of the proposed repair of Lemma "windows" (Monte Carlo, d=4, s=2, scale |v|=1).
# Tsharp(v,u) = mean of Tsym_{w_i}(gv, g'u), g=(e^sigma O) in an e^{-L}-neighbourhood of the identity of R x SO(4).
# Both kernels are divided by l1^{1-s} l2^{-s-1} (what(l1)+what(l2)); the repair needs the columns "smoothed" bounded.
import numpy as np
rng = np.random.default_rng(7)
s, d, ai, l, dl, t0 = 2., 4, .9, .05, .02, 10.      # a = ai for t0 further units, then slope -dl down to -l
def I(tau):                                         # int_0^tau a
    t1 = t0 + (ai+l)/dl
    if tau <= t0: return ai*tau
    if tau <= t1: return ai*tau - dl*(tau-t0)**2/2
    return ai*t1 - dl*(t1-t0)**2/2 - l*(tau-t1)
def rot(n, eps):
    A = rng.uniform(-1, 1, (n, d, d))*eps; A = (A - A.transpose(0, 2, 1))/2
    E = np.eye(d); return np.linalg.solve(E - A/2, np.broadcast_to(E, A.shape) + A/2)   # Cayley map, orthogonal
def Tsym(v, u):                                     # kernel for the pure power r^{-2 ai}
    nv, nu = np.linalg.norm(v, axis=-1), np.linalg.norm(u, axis=-1); w = v-u; nw = np.linalg.norm(w, axis=-1)
    K = lambda x, n: x/n[..., None]**(s+1); G = lambda r: r**(1-s-2*ai)/(s-1+2*ai); dot = lambda p, q: (p*q).sum(-1)
    Kv, Ku, Kw = K(v, nv), K(u, nu), K(w, nw)
    t = -nw**(-2*ai)*dot(Kv-Ku, Kw) - (1-ai)*(nv**(-s-1)*(G(nw)-G(nu)) + nu**(-s-1)*(G(nw)-G(nv)))
    return (t - ai*np.maximum(nv, nu)**(-2*ai)*dot(Ku, Kv))/2
for L in (3., 5.):
    eps = np.exp(-L); N = 400000
    print(f"L={L}: tau=log(1/l1)   frozen/bound   smoothed/bound   |smoothed-frozen|/bound")
    for tau in (.7, 1.5, 3., 5., 7., 10., 20., 40., 80., 200.):
        l1 = np.exp(-tau); e = np.array([.3, np.sqrt(1-.09), 0, 0]); v = np.array([1., 0, 0, 0]); u = v + l1*e
        l2 = min(1., np.linalg.norm(u)); B = l1**(1-s)*l2**(-s-1)*(np.exp(2*I(tau)) + 1)
        if l1 > 1e-7: fro = Tsym(v[None], u[None])[0]
        else: fro = -l1**(1-s-2*ai)*(.5*(1-(s+1)*.09) + (1-ai)/(s-1+2*ai))
        m = []
        for _ in range(8):
            gv = np.exp(rng.uniform(-eps, eps, N))[:, None]*(rot(N, eps) @ v); gu = np.exp(rng.uniform(-eps, eps, N))[:, None]*(rot(N, eps) @ u)
            m.append(Tsym(gv, gu).mean())
        sm, er = np.mean(m), np.std(m)/np.sqrt(8)
        print(f"        {tau:6.1f}        {abs(fro)/B:12.4e}   {abs(sm)/B:12.4e} (+-{er/B:.0e})   {abs(sm-fro)/B:12.4e}")
