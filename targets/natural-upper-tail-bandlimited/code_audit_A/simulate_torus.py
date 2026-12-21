# Curated by Paata Ivanisvili
# Direct simulation on T^2 = R^2/2piZ^2 (evidence only): disc band |k| <= T, flat coefficients.
# (a) number Omega of nodal domains, number N of components of Z(f): N <= Omega + m - 1 and Omega <= N + 1;
# (b) peaks (one maximum point of |f| per nodal domain) in cells of side 4 pi in natural units (two wavelengths; a unit cell almost never
#     contains two peaks): P{kappa >= n}, and pairs of neighbouring cells;
# (c) relative standard deviation of N at two values of T.
import numpy as np, scipy.ndimage as nd, sys, time
rng = np.random.default_rng(5); t0 = time.time()
def field(T, M):
    k = np.fft.fftfreq(M, 1/M); KX, KY = np.meshgrid(k, k, indexing='ij'); w = (KX**2+KY**2 <= T*T)
    g = np.fft.fft2(rng.normal(size=(M, M)))*w; f = np.fft.ifft2(g).real; return f/f.std()
class UF:
    def __init__(s, n): s.p = list(range(n))
    def f(s, a):
        while s.p[a] != a: s.p[a] = s.p[s.p[a]]; a = s.p[a]
        return a
    def u(s, a, b): s.p[s.f(a)] = s.f(b)
def label_per(mask, eight):
    st = np.ones((3, 3)) if eight else None; lab, n = nd.label(mask, structure=st); uf = UF(n+1)
    def glue(A, B):
        for a, b in set(zip(A[(A > 0) & (B > 0)], B[(A > 0) & (B > 0)])): uf.u(a, b)
    for sh in ((-1, 0, 1) if eight else (0,)):
        glue(lab[0], np.roll(lab[-1], sh)); glue(lab[:, 0], np.roll(lab[:, -1], sh))
    root = np.array([uf.f(i) for i in range(n+1)]); r2, inv = np.unique(root[1:], return_inverse=True); m = np.zeros(n+1, int); m[1:] = inv+1
    return m[lab], len(r2)
def boundary_components(pos, M):
    # number of components of the interface between {f>0} (8-connected) and {f<0} (4-connected): via dual loops
    # count loops of the oriented edge curve on the torus grid by union-find on the edges between pixels of opposite sign
    H = pos ^ np.roll(pos, -1, 0); V = pos ^ np.roll(pos, -1, 1)          # edge below pixel (i,j); edge right of pixel (i,j)
    idH = -np.ones((M, M), int); idH[H] = np.arange(H.sum()); idV = -np.ones((M, M), int); idV[V] = H.sum()+np.arange(V.sum()); uf = UF(H.sum()+V.sum())
    # at the vertex between pixels (i,j),(i+1,j),(i,j+1),(i+1,j+1): edges V[i,j], V[i+1,j], H[i,j], H[i,j+1]
    a = idV; b = np.roll(idV, -1, 0); c = idH; d = np.roll(idH, -1, 1); cnt = (a >= 0).astype(int)+(b >= 0)+(c >= 0)+(d >= 0)
    for i, j in zip(*np.where(cnt == 2)):
        e = [x[i, j] for x in (a, b, c, d) if x[i, j] >= 0]; uf.u(e[0], e[1])
    for i, j in zip(*np.where(cnt == 4)):                                # saddle: positive pixels are joined (8-connectivity)
        if pos[i, j]: uf.u(a[i, j], d[i, j]); uf.u(b[i, j], c[i, j])       # pos on the diagonal (i,j),(i+1,j+1): separate the negative corners
        else: uf.u(a[i, j], c[i, j]); uf.u(b[i, j], d[i, j])
    return len({uf.f(x) for x in range(len(uf.p))})
def sample(T, M):
    f = field(T, M); pos = f > 0; lp, np_ = label_per(pos, True); ln, nn = label_per(~pos, False); N = boundary_components(pos, M)
    lab = np.where(pos, lp, np_+ln); peaks = nd.maximum_position(np.abs(f), lab, np.arange(1, np_+nn+1)); return N, np_+nn, np.array(peaks)
for T, M, S in ((8, 256, 600), (16, 512, 300)):
    Ns = []; bad = 0; hist = np.zeros(12); pair = 0; cells = 0; K = T//2
    for _ in range(S):
        N, Om, P = sample(T, M); Ns.append(N); bad += not (N <= Om+1 and Om <= N+1)
        c = (P*K//M).astype(int); kap = np.zeros((K, K), int); np.add.at(kap, (c[:, 0], c[:, 1]), 1)
        hist += [(kap >= n).sum() for n in range(12)]; pair += ((kap >= 2) & (np.roll(kap, 1, 0) >= 2)).sum(); cells += K*K
    p = hist/cells
    print("T=%d: N/(2 pi T)^2 = %.4f, sd/mean = %.4f; violations of N<=Omega+1, Omega<=N+1: %d; P{kappa>=n}, n=1..6: %s; P{neighbours both >=2} = %.1e versus P{>=2}^2 = %.1e" %
          (T, np.mean(Ns)/(2*np.pi*T)**2, np.std(Ns)/np.mean(Ns), bad, ' '.join('%.1e' % x for x in p[1:7]), pair/cells, p[2]**2), flush=True)
print("time %.0fs" % (time.time()-t0))
