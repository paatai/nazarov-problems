# Curated by Paata Ivanisvili
# Independent check of Lemma 4 (Toeplitz pattern) for one scale (hostile audit A). Evidence only.
import numpy as np

print('   M     |T|   M^{1/4}*rowsum  M^{1/4}*colsum | M^{1/4}*sup_N mean|b(R tau)| (c1) | (c2) short, long | (c3) mean at ceil(vt/tau)')
for M in (16, 64, 256, 1024, 4096):
    th, vt = M**-.5, M**-.25
    n = np.arange(-(M-1), M); n = n[n != 0]
    cn = np.exp(1j*th*n)-np.exp(1j*vt*n)
    # row sums from the definition T_{jl}=c_{l-j}/(l-j)
    full = np.zeros(2*M-1, complex); full[n+M-1] = cn/n
    cs = np.concatenate([[0], np.cumsum(full)])
    j = np.arange(1, M+1)
    row = cs[(M-j)+M-1+1]-cs[(1-j)+M-1]
    col = cs[(j-1)+M-1+1]-cs[(j-M)+M-1]
    nrm = np.nan
    if M <= 1024:
        T = np.array([[0 if l == i else full[l-i+M-1] for l in range(M)] for i in range(M)])
        nrm = np.linalg.norm(T, 2)
        assert np.allclose(T.sum(1), row) and np.allclose(T.sum(0), col)
    w = (1-np.abs(n)/M)*cn/n
    tau = 1/(17.3*M)                                        # some tau <= 1/M, not commensurable with 2 pi
    Nmax = int(40/tau)

    def b(phi):
        out = np.empty(len(phi), complex)
        for i in range(0, len(phi), 2000):
            out[i:i+2000] = np.exp(1j*np.outer(phi[i:i+2000], n))@w
        return out
    if M > 1024:
        Nmax = int(8/tau)
    R = np.arange(0, Nmax+1)
    if M > 1024:                                            # evaluate b by FFT interpolation on a fine grid
        G = 1 << 21
        c = np.zeros(G, complex); c[n % G] = w
        grid = np.fft.ifft(c)*G
        ev = lambda phi: grid[np.round(phi/(2*np.pi)*G).astype(int) % G]
    else:
        ev = b
    bp, bm = ev(R*tau), ev(-R*tau)
    mean_p = np.cumsum(np.abs(bp[1:]))/np.arange(1, Nmax+1)
    mean_m = np.cumsum(np.abs(bm))/np.arange(1, Nmax+2)
    N = np.arange(1, Nmax+2)
    short = mean_m[N*tau <= th/2].max() if (N*tau <= th/2).any() else np.nan
    long_ = mean_m[N*tau >= 1].max()
    N3 = int(np.ceil(vt/tau)); m3 = bm[:N3].mean()
    q = M**.25
    print('%5d %7.4f %10.3f %14.3f %18.3f %20.3f %8.3f    %s  (times M^{1/4}: %.3f)' % (
        M, nrm, q*np.linalg.norm(row)/M**.5, q*np.linalg.norm(col)/M**.5, q*mean_p.max(), q*short, q*long_,
        np.round(m3, 3), q*abs(m3+2j*np.pi)))
print('2 pi =', 2*np.pi)
