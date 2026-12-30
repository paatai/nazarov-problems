# Curated by Paata Ivanisvili
# N223 blind reconstruction: numerical test of Lemmas 1, 2 (pointwise in t1) for both choices of u_i.
import numpy as np
rng = np.random.default_rng(1)
M = 2**18                                   # grid in t2
def onesided(u):                            # h = u^(0) + 2 sum_{z>0} u^(-z) e(-z t2)
    c = np.fft.fft(u)/M                     # c[k] = u^(k), index mod M
    d = np.zeros(M, complex); d[0] = c[0]
    d[M//2+1:] = 2*c[M//2+1:]               # negative frequencies only
    return np.fft.ifft(d)*M, c[0].real
def run(E, a, blocks, w, psi, variant):
    J = len(blocks); f = []; hs = []; u0 = []
    G = np.conj(a)/np.abs(a)*psi(np.abs(a))
    for B in blocks:                        # B = index array into E (E is decreasing)
        d = np.zeros(M, complex); d[(-E[B]) % M] = w[B]*G[B]
        fi = np.fft.ifft(d)*M; f.append(fi)
        u = np.abs(fi) if variant == 'abs' else J/2*np.abs(fi)**2+1/(2*J)
        assert np.all(u >= np.abs(fi)-1e-12)
        h, m = onesided(u); hs.append(h); u0.append(m)
    F = np.zeros(M, complex)
    for i in range(J): F = F*np.exp(-hs[i])+f[i]
    c = np.fft.fft(F)/M                     # c[k] = int F e(-k t2); c_y = int F e(y t2) = c[-y]
    cy = c[(-E) % M]
    kap = [np.exp(-sum(u0[i+1:])) for i in range(J)]
    main = sum(kap[i]*np.sum(w[blocks[i]]*np.abs(a[blocks[i]])*psi(np.abs(a[blocks[i]]))) for i in range(J))
    low = E[blocks[-1]].min()
    below = np.abs(c[(-np.arange(low-2000, low)) % M]).max()
    return np.abs(F).max(), below, np.sum(a*cy).real/main, min(kap)
for trial in range(6):
    R, k1, J = 1024, 3, 2
    n = k1*R+400                            # 400 further rows of E below the blocks
    E = np.sort(rng.choice(np.arange(-15000, 15000), n, replace=False))[::-1]
    a = np.exp(rng.normal(0, 2.5, n))*np.exp(2j*np.pi*rng.random(n))   # moduli of very different size
    lam = np.exp(rng.normal(0, 1)); psi = lambda u: np.minimum(1, u/lam)
    k = [0, k1, k1*R]; blocks = [np.arange(k[i], k[i+1]) for i in range(J)]
    w = np.zeros(n)
    for B in blocks: w[B] = 1/(2*len(B))
    for v in ('abs', 'square'):
        s, b, q, km = run(E, a, blocks, w, psi, v)
        print(f'trial {trial} {v:6s} max|F| = {s:.3f} (<=2)  max|c_y| below = {b:.1e}  Re sum/main = {q:.3f} (>=0.5)  min kappa = {km:.3f}')
print('coherent phases, consecutive rows:')
R, J = 1024, 2
for k1 in (1, 4):
    n = k1*R+400; E = 9000-np.arange(n); k = [0, k1, k1*R]
    blocks = [np.arange(k[i], k[i+1]) for i in range(J)]; w = np.zeros(n)
    for B in blocks: w[B] = 1/(2*len(B))
    top = np.arange(n) < k1
    cases = {'a=1': np.ones(n), 'top rows large': np.where(top, 1e3, 1.0), 'top rows small': np.where(top, 1.0, 1e3),
             'sign change': np.where(top, 1.0, -1.0), 'top large, sign change': np.where(top, 1e3, -1.0),
             'top small, sign change': np.where(top, 1.0, -1e3)}
    for lam in (0.5, 30.0):
        psi = lambda u: np.minimum(1, u/lam)
        for name, a in cases.items():
            for v in ('abs', 'square'):
                s, b, q, km = run(E, a.astype(complex), blocks, w, psi, v)
                assert s <= 2 and b < 1e-6 and q >= 0.5
                print(f'k1={k1} lam={lam:4.1f} {name:24s} {v:6s} max|F| = {s:.3f}  below = {b:.0e}  Re sum/main = {q:.4f}')
print('small ratio R = 4, 5 blocks (hypotheses (I), (II) NOT satisfied; only |F| <= 2 and one-sidedness are guaranteed):')
R, J = 4, 5; k = [0]+[R**i for i in range(J)]; n = k[-1]; E = 500-np.arange(n)
blocks = [np.arange(k[i], k[i+1]) for i in range(J)]; w = np.zeros(n)
for B in blocks: w[B] = 1/(2*len(B))
for v in ('abs', 'square'):
    s, b, q, km = run(E, np.ones(n, complex), blocks, w, lambda u: np.minimum(1, u), v)
    assert s <= 2 and b < 1e-6
    print(f'{v:6s} max|F| = {s:.3f}  below = {b:.0e}  Re sum/main = {q:.3f}  min kappa = {km:.3f}')
