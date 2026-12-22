# Curated by Paata Ivanisvili
"""Hostile audit A, part 2: Section 5 of the claim (Lemmas 5.2-5.4), numerically on atoms.
Sets: (i) random Cantor sets, 4 children of ratio 1/4, positions drawn anew in every cell (T_K unbounded, V grows);
(ii) three rings and a segment, cut by a randomly shifted grid of squares (cells touch).
Checked: |h_Q| stays bounded while V_Q and v grow; (u^i v^i)_Q = (kappa^i)_Q; the martingale identities; the drift formula;
sum E|h_j-h_{j-1}|^2 against 1 + sigma V^{1/2}; V <= C + 2F/mu (Lemma 5.4)."""
import numpy as np
rng = np.random.default_rng(7)
def sums(z, m, block=1000):
    n = len(z); u = np.zeros(n, complex); v = u.copy(); k = u.copy()
    for a in range(0, n, block):
        d = z[a:a+block, None]-z[None, :]; i = np.arange(len(d)); d[i, a+i] = 1; c = 1/d; K = np.conj(d)*c*c; c[i, a+i] = 0; K[i, a+i] = 0
        u[a:a+block] = K@m; v[a:a+block] = c@m; k[a:a+block] = (K*c)@(m*m)
    return u, v, k
def report(name, z, m, labels):
    """labels[j]: cell index of every atom at level j = 0..n, level n = atoms"""
    u, v, k = sums(z, m); G = u*v-k; tot = m.sum()
    def av(f, L):
        w = np.bincount(L, m); return ((np.bincount(L, m*f.real)+1j*np.bincount(L, m*f.imag))/w)
    U = [av(u, L)[L] for L in labels]; V = [av(v, L)[L] for L in labels]; g = [av(G, L)[L] for L in labels]; h = [g[j]-U[j]*V[j] for j in range(len(labels))]
    E = lambda f: np.sum(m*f)/tot
    s2, V2 = E(abs(u)**2), E(abs(v)**2); dU = sum(E(abs(U[j]-U[j-1])**2) for j in range(1, len(h))); dV = sum(E(abs(V[j]-V[j-1])**2) for j in range(1, len(h)))
    dh = sum(E(abs(h[j]-h[j-1])**2) for j in range(1, len(h))); drift = 0
    for j in range(1, len(h)):
        L = labels[j-1]; drift = max(drift, abs(av(h[j]-h[j-1], L)+av((U[j]-U[j-1])*(V[j]-V[j-1]), L)).max())
    print("%-28s N=%6d sigma^2=%7.2f V=%8.2f max|v|=%6.2f max|V_Q|=%6.2f  max|h_Q|: %s" % (name, len(z), s2, V2, abs(v).max(), max(abs(x).max() for x in V), " ".join("%.2f" % abs(x).max() for x in h)))
    print("     sum|dU|^2-sigma^2 = %.1e, sum|dV|^2-V = %.1e, drift formula error %.1e, sum E|dh|^2 = %.2f, ratio to 1+sigma V^(1/2): %.3f" % (dU-s2, dV-V2, drift, dh, dh/(1+(s2*V2)**.5)))
    return u, v, k
for depth in (3, 4, 5, 6):
    z = np.zeros(1, complex); lab = [np.zeros(4**depth, int)]
    for j in range(depth):
        P = rng.integers(0, 4, (len(z), 1)); base = np.array([-1.5-1.5j, 1.5-1.5j, -1.5+1.5j, 1.5+1.5j])/4*1.0
        sh = base[None, :]*np.exp(1j*rng.random((len(z), 1))*2*np.pi*.0)+.12*(rng.standard_normal((len(z), 4))+1j*rng.standard_normal((len(z), 4)))*.5
        z = (z[:, None]+4.0**-j*sh).ravel()
    N = len(z); m = np.full(N, 1/N); lab = [np.arange(N)//4**(depth-j) for j in range(depth+1)]
    u, v, k = report("random Cantor, depth %d" % depth, z, m, lab)
# exact cancellation inside one cell
Q = np.arange(4**4); uu, vv, kk = sums(z[Q], m[Q]); print("(u^i v^i)_Q - (kappa^i)_Q on one cell: %.1e, size of (|u^i v^i|)_Q: %.2f" % (abs(np.sum(m[Q]*(uu*vv-kk)))/m[Q].sum(), np.sum(m[Q]*abs(uu*vv))/m[Q].sum()))
# touching cells: rings of the golden ratio, plus a segment through them
x = (3-5**.5)/2
for lev in (4, 5, 6, 7):
    h0 = 2.0**-lev/3; pts = []
    for i in range(12):
        r = x**i
        if 2*np.pi*r > 3*h0: M = int(2*np.pi*r/h0); pts.append(r*np.exp(2j*np.pi*(np.arange(M)+.37)/M)); 
    z = np.concatenate(pts+[np.arange(-1.3, 1.3, h0)+.0113j]); shift = rng.random(2); X = z.real+2+shift[0]*.3; Y = z.imag+2+shift[1]*.3
    lab = []
    for j in range(0, lev+1):
        s = 4.0/2**j; key = np.floor(X/s).astype(int)*100003+np.floor(Y/s).astype(int); lab.append(np.unique(key, return_inverse=True)[1])
    # atoms = finest cells
    L = lab[-1]; mm = np.bincount(L, np.full(len(z), h0)); zc = (np.bincount(L, z.real)+1j*np.bincount(L, z.imag))/np.bincount(L); first = np.zeros(len(mm), int); first[L] = np.arange(len(L))
    lab = [np.unique(a[first], return_inverse=True)[1] for a in lab]; lab[-1] = np.arange(len(mm))
    report("rings + segment, level %d" % lev, zc, mm, lab)
# Lemma 5.4: V <= C + 2F/mu with fat triples
z = z[rng.permutation(len(z))[:260]]; m = np.full(len(z), 6/len(z)); u, v, k = sums(z, m); V2 = np.sum(m*abs(v)**2); S = F = T = 0
for i in range(len(z)):
    for j in range(i+1, len(z)):
        kk = np.arange(j+1, len(z)); a, b, c = abs(z[j]-z[kk]), abs(z[i]-z[kk]), abs(z[i]-z[j]); ar = abs(((z[j]-z[i])*np.conj(z[kk]-z[i])).imag)/2
        cm2 = (4*ar/(a*b*c))**2; s_ = np.sort(np.stack([a, b, np.full(len(kk), c)]), 0); cosm = (s_[0]**2+s_[1]**2-s_[2]**2)/(2*s_[0]*s_[1]); w = m[i]*m[j]*m[kk]
        S += np.sum(w*cm2); F += np.sum((w*cm2)[cosm > -2**-.5])
diag = np.sum(m*np.array([np.sum((m**2)[np.arange(len(z)) != i]/abs(z[i]-z[np.arange(len(z)) != i])**2) for i in range(len(z))]))
sg = np.sum(m*abs(u)**2); dk = diag
print("Lemma 5.4 on 260 points: mu V - diagonal - S = %.1e;  S = %.2f <= (mu sigma^2 + 5F)/3 = %.2f, fat part F = %.2f" % (V2-diag-S, S, (sg+5*F)/3, F))
