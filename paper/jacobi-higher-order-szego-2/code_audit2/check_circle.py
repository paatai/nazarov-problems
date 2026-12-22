"""Curated by Paata Ivanisvili
Paper audit 2, independent checks of Sections 2 and 3 (evidence only; no proof depends on it).
(1) Lemma 2.2: the symbol of the quartic part of the local terms, against the coefficient extracted from h by differentiation in the amplitudes (exact rational Taylor arithmetic in the amplitudes).
(2) formula (3.1): mean of h over a period = (2/P) int W log r dm.
(3) Lemma 3.1: K_6 - sum |N_tau|^2/W(tau) >= 2 sum w_k |zeta_k|^6, with K_6 extracted from h, for resonant points of type 2 and a point of type 1.
The local term h is computed from its definition (Schur recursion of truncated power series), not from the formulas of the paper.
"""
import numpy as np
rng = np.random.default_rng(12)

def weight(points):                                          # W = prod (1-cos(t-th))^m, returns coefficients W_{-M..M}
    c = np.array([1.+0j])
    for th, m in points:
        for _ in range(m): c = np.convolve(c, np.array([-.5*np.exp(1j*th), 1., -.5*np.exp(-1j*th)]))      # coefficients of e^{-it}, 1, e^{it}
    return c
val = lambda c, t: np.real(sum(ck*np.exp(1j*(k-len(c)//2)*t) for k, ck in enumerate(c)))

def h_terms(al, c):
    """h(alpha_n..alpha_{n+M}) for periodic alpha, all n"""
    P = len(al); M = len(c)//2; out = []
    for n in range(P):
        f = np.zeros(M+1, complex)                           # Taylor coefficients of f_{n+M+1}: irrelevant beyond order, start with 0
        for l in range(n+M, n, -1):                          # f_l = (a + z f)/(1 + conj(a) z f)
            a = al[l % P]; zf = np.concatenate([[0], f[:-1]]); num = zf.copy(); num[0] += a; den = np.conj(a)*zf; den[0] += 1; g = np.zeros(M+1, complex)
            for k in range(M+1): g[k] = (num[k]-sum(den[j]*g[k-j] for j in range(1, k+1)))/den[0]
            f = g
        a = al[n]; u = np.conj(a)*np.concatenate([[0], f[:-1]])                                             # log(1+u) series
        L = np.zeros(M+1, complex); L[0] = 0
        d = u.copy(); d[0] += 1
        for k in range(1, M+1): L[k] = (k*d[k]-sum(j*L[j]*d[k-j] for j in range(1, k)))/k
        out.append(-c[M].real*np.log(1-abs(a)**2)+2*np.real(sum(c[M-j]*L[j] for j in range(1, M+1))))       # W_{-j} = c[M-j]
    return np.array(out)
def mean_h_scaled(al, c, deg, r0=.35, N=16):                 # coefficient of t^deg of the mean of h(t alpha), t complex is not allowed (conjugates) -> real t, polynomial fit in t^2
    ts = r0*np.cos(np.pi*(np.arange(N)+.5)/(2*N)); y = [h_terms(t*al, c).mean() for t in ts]; V = np.array([[t**(2*k) for k in range(1, N+1)] for t in ts], float); s = np.linalg.solve(V, y); return s[deg//2-1]
def kappa4(a, b, cc, d, c):
    W = lambda t: val(c, t); u, up = cc-a, cc-b
    if abs(np.sin(u/2)) < 1e-9 or abs(np.sin(up/2)) < 1e-9: e = 1e-4; return .5*(kappa4(a-e, b+e*1.7, cc+e*.3, d+e*.4, c)+kappa4(a+e, b-e*1.7, cc-e*.3, d-e*.4, c))
    return (W(a)+W(b)+W(cc)+W(d)+(W(cc)+W(d)-W(a)-W(b))/np.tan(u/2)/np.tan(up/2))/8
if __name__ == "__main__":
    P = 7; grid = 2*np.pi*np.arange(P)/P; n = np.arange(P); c = weight([(grid[1], 2), (1.3, 1), (4., 1)]); worst = 0
    for _ in range(4):                                        # (1) random P-periodic alpha: quartic coefficient = sum over all resonant quadruples
        A = rng.normal(size=P)+1j*rng.normal(size=P); A *= .3/abs(A).max(); al = sum(A[k]*np.exp(-1j*grid[k]*n) for k in range(P)); al4 = al/abs(al).max()*.9; A4 = A/abs(al).max()*.9
        lhs = mean_h_scaled(al4, c, 4); rhs = 0
        for a in range(P):
            for b in range(P):
                for cc in range(P): d = (a+b-cc) % P; rhs += kappa4(grid[a], grid[b], grid[cc], grid[d], c)*np.conj(A4[a]*A4[b])*A4[cc]*A4[d]
        worst = max(worst, abs(lhs-rhs)/abs(lhs))
    print("(1) Lemma 2.2, random periodic sequences (P = 7): relative error %.1e" % worst)
    al = .4*(rng.normal(size=6)+1j*rng.normal(size=6)); al /= max(1, abs(al).max()/.7); ph = np.linspace(0, 2*np.pi, 200001)[:-1]; z = np.exp(1j*ph); T = np.array([[np.ones_like(z), 0*z], [0*z, np.ones_like(z)]])
    for a in al: r = (1-abs(a)**2)**.5; M = np.array([[z, a*np.ones_like(z)], [np.conj(a)*z, np.ones_like(z)]])/r; T = np.einsum('ijk,jlk->ilk', T, M)
    tr = T[0, 0]+T[1, 1]; de = z**6; q = np.sqrt(tr*tr-4*de+0j); rad = np.maximum(abs((tr+q)/2), abs((tr-q)/2)); print("(2) formula (3.1): mean of h %.9f, (2/P) int W log r dm %.9f" % (h_terms(al, c).mean(), 2/6*np.mean(val(c, ph)*np.log(rad))))
    # (3) sharp test: points of type 2 with resonances
    for name, pts, P in (("three points of type 2 (0, 2pi/5, 4pi/5), type 1 at 6pi/5", [(0, 2), (2*np.pi/5, 2), (4*np.pi/5, 2), (6*np.pi/5, 1)], 5), ("two points of type 2 (0, 2pi/7), type 1 at 1.7", [(0, 2), (2*np.pi/7, 2), (1.7, 1)], 7), ("two opposite points of type 2, type 1 at 2pi/3", [(0, 2), (np.pi, 2), (2*np.pi/3, 1)], 2)):
        c = weight(pts); th2 = [p for p, m in pts if m == 2]; K = len(th2); n = np.arange(P); crit = [p for p, m in pts]; mn = 9; hi = -9
        for _ in range(12):
            z = (rng.normal(size=K)+1j*rng.normal(size=K)); z /= np.sum(abs(z)); al = sum(z[k]*np.exp(-1j*th2[k]*n) for k in range(K)); K6 = mean_h_scaled(al, c, 6, .6, 14); N = {}
            for b in range(K):
                for cc in range(K):
                    for d in range(K):
                        t = (th2[cc]+th2[d]-th2[b]) % (2*np.pi)
                        if min(abs(np.sin((t-p)/2)) for p in crit) > 1e-9: key = round(t, 6) % round(2*np.pi, 6); N[key] = N.get(key, 0)+2*kappa4(t, th2[b], th2[cc], th2[d], c)*np.conj(z[b])*z[cc]*z[d]
            L = K6-sum(abs(v)**2/val(c, t) for t, v in N.items()); w = [np.prod([(1-np.cos(p-q))**m for q, m in pts if q != p])/4 for p in th2]; R = 2*sum(wk*abs(zk)**6 for wk, zk in zip(w, z)); mn = min(mn, L/R); hi = max(hi, L/R)
        print("(3) Lemma 3.1, %s: left/right in [%.6f, %.6f]" % (name, mn, hi))
