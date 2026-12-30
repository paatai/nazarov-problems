# Curated by Paata Ivanisvili
# Check of (6) (signs n_j^i, dominance of the highest mixed saddle) and of L7 for point masses: C = sum m_k/(z-a_k), E = {a_k}.
import numpy as np
rng = np.random.default_rng(4)
def run():
    K = rng.integers(4, 8); a = rng.random(K)+1j*rng.random(K); m = rng.uniform(.3, 1, K); phi = rng.uniform(0, 2*np.pi); ef = np.exp(1j*phi)
    C = lambda z: (m/(np.asarray(z)[..., None]-a)).sum(-1); C1 = lambda z: -(m/(np.asarray(z)[..., None]-a)**2).sum(-1); C2 = lambda z: 2*(m/(np.asarray(z)[..., None]-a)**3).sum(-1)
    num = np.zeros(1)                                               # zeros of C': numerator polynomial
    for k in range(K): num = np.polyadd(num, m[k]*np.poly(np.delete(np.repeat(a, 2), [2*k, 2*k+1])))
    Z = np.roots(num); p = lambda z: (ef*C(z)).real
    def end(z):                                                     # ascending line: dz/dx = e^{-i phi}/C'(z), adaptive step
        for _ in range(60000):
            k = np.argmin(abs(z-a)); d = abs(z-a[k])
            if d < 1e-3 and p(z) > 100: return k
            v = 1/(ef*C1(z)); h = .02*min(d, .3)/abs(v); z2 = z+.5*h*v; z = z+h/(ef*C1(z2))
            if abs(z) > 6: return -1
        return -2
    lines = {}
    for q, z in enumerate(Z):
        dr = 1/np.sqrt(ef*C2(z)/2); s = 1e-4*dr/abs(dr); lines[q] = (end(z+s), end(z-s), dr)
    n = np.exp(1j*rng.uniform(0, 2*np.pi)); ip = lambda z: (np.conj(n)*z).real; lv = np.sort(ip(a)); j = rng.integers(0, K-1); a0 = lv[[j, j+1]].mean()
    if lv[j+1]-lv[j] < .1: return None
    # b = {ip > a0} cut from a rectangle, side directions n, i n; margin around the atoms
    im = (np.conj(n)*a).imag; mg = .35; x1, y0, y1 = ip(a).max()+mg, im.min()-mg, im.max()+mg; x0 = ip(a).min()-mg
    G = 4000; seg = lambda A, B: A+(B-A)*(np.arange(G)+.5)/G
    P = np.concatenate([seg(x0+1j*y0, x1+1j*y0), seg(x1+1j*y0, x1+1j*y1), seg(x1+1j*y1, x0+1j*y1), seg(x0+1j*y1, x0+1j*y0)])*n; mP = p(P).max()
    om = lambda e: 1 if e >= 0 and ip(a[e]) > a0 else 0
    mix = [q for q in lines if lines[q][0] > -2 and lines[q][1] > -2 and om(lines[q][0]) != om(lines[q][1]) and p(Z[q]) > mP]
    if not mix: return None
    q = max(mix, key=lambda q: p(Z[q])); w0 = C(Z[q]); dr = lines[q][2]; e0, e1 = lines[q][:2]          # l^0 = +dr, l^1 = -dr
    n0 = om(e1)-om(e0); S = n0*a[e0]-n0*a[e1]                          # n^0 = om(e^1)-om(e^0), n^1 = -n^0
    gap = p(Z[q])-max([p(Z[k]) for k in mix if k != q]+[mP])
    out = []; cut = max(p(np.concatenate([seg(a0+1j*y0, x1+1j*y0), seg(x1+1j*y0, x1+1j*y1), seg(x1+1j*y1, a0+1j*y1), seg(a0+1j*y1, a0+1j*y0)])*n)); exc = cut-p(Z[q])
    if exc*60 > 22: return None                                     # otherwise double precision cannot resolve the integral
    c = [a0+1j*y0, x1+1j*y0, x1+1j*y1, a0+1j*y1]; g, gw = np.polynomial.legendre.leggauss(40)
    for r in (20., 60.):
        t = r*ef; I = 0
        for A, B in zip(c, c[1:]+c[:1]):
            M = 600; ed = np.linspace(0, 1, M+1); s = (ed[:-1, None]+ed[1:, None])/2+(ed[1:, None]-ed[:-1, None])/2*g[None]; zz = (A+(B-A)*s)*n
            I += (np.exp(t*(C(zz)-w0))*gw[None]/2/M).sum()*(B-A)*n
        out.append(I/(2*n0*(1j*dr)*np.sqrt(np.pi)/2/np.sqrt(r)))       # leading term: n0(v^0-v^1), v^0 = zeta + i dr sqrt(x)
    return gap, ip(S), out, exc
k = 0
while k < 15:
    R = run()
    if R is None or R[0] < .15: continue
    k += 1; print(f"gap {R[0]:.2f}  <n,S> = {R[1]:.3f}  max p on the polygon minus M0 = {R[3]:.3f}  I/leading term: r=20: {R[2][0]:.4f}  r=60: {R[2][1]:.4f}")
