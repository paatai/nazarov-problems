# Curated by Paata Ivanisvili
# (39.2): superharmonicity of E(z) = h(rho_z) - (1/2)log(2 pi e sigma), rho_z = |P_z R(y+i eta)|^2 gamma_sigma(eta), n = 1, R on the circle (length 2 pi), random and positive R.
import numpy as np
rng = np.random.default_rng(1)
def E(c, ks, z, ny=128, nh=1601):
    s = z.real; H = 10*np.sqrt(s)+2*s*(abs(ks).max()+1); eta = np.linspace(-H, H, nh); y = np.arange(ny)*2*np.pi/ny
    A = c*np.exp(-z*ks**2); U = np.einsum('k,yk,ek->ye', A, np.exp(1j*np.outer(y, ks)), np.exp(-np.outer(eta, ks)))
    r = abs(U)**2*np.exp(-eta**2/(2*s))/np.sqrt(2*np.pi*s); d = (eta[1]-eta[0])/ny; m = r.sum()*d; r = r/m
    return -(np.where(r > 1e-300, r*np.log(np.maximum(r, 1e-300)), 0)).sum()*d-.5*np.log(2*np.pi*np.e*s), m
for t in range(8):
    N = rng.integers(2, 5); ks = np.arange(-N, N+1); 
    if t % 2: 
        g = np.exp(rng.normal(size=128)[:1]*0+sum(rng.normal()*np.cos(j*np.arange(128)*2*np.pi/128+rng.uniform(0, 6)) for j in (1, 2))); c = np.fft.fft(g)/128; ks = np.fft.fftfreq(128, 1/128); sel = abs(ks) <= 8; c, ks = c[sel], ks[sel]
    else: c = rng.normal(size=2*N+1)+1j*rng.normal(size=2*N+1)
    c = c/np.sqrt((abs(c)**2).sum()); z = rng.uniform(.03, .4)+1j*rng.uniform(-1, 1); h = .05*z.real
    e = [E(c, ks, z+dz)[0] for dz in (0, h, -h, 1j*h, -1j*h)]; lap = (sum(e[1:])-4*e[0])/h**2
    # boundary average (ENT) at sigma_0
    s0 = .05; Et, m = E(c, ks, s0+0j); y = np.arange(256)*2*np.pi/256; ta = np.arange(4000)*2*np.pi/4000-np.pi   # 2pi-periodic in tau
    M = np.exp(1j*np.outer(y, ks)); S = np.array([-(lambda q: (q*np.log(np.maximum(q, 1e-300))).mean())(abs(M @ (c*np.exp(-1j*tt*ks**2)))**2) for tt in ta])
    P = np.sinh(s0)/(np.cosh(s0)-np.cos(ta)); print(f'{"pos" if t%2 else "rnd"} mass {m:.6f} Laplacian of E at z={z:.3f}: {lap:.4f};  E({s0}) = {Et:.5f} >= Poisson average of S {np.mean(P*S):.5f}; S_0 = {S[2000]:.5f}', flush=True)
