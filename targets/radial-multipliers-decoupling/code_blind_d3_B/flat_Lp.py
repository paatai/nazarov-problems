"""Curated by Paata Ivanisvili
Attempts to refute the discrete inequality for d = 3 in the flat model (clusters of diameter << sqrt(r)):
   I_p = int_{S^2} int_R | sum_P c_P phi(t - pi_omega(P)) |^p dt d omega   against   sum |c_P|^p.
Examples: light ray, random walk along a light ray, circle + hyperbola (all pairs light-like), box with a plane wave.
The ratio should stay bounded for p < 3/2 (the box example is critical at p = 3/2)."""
import numpy as np
rng = np.random.default_rng(5)
h = 1 / 8
rho = np.linspace(0.5, 1.5, 201)[1:-1]
chi = np.exp(-1.0 / (1 - (2 * (rho - 1)) ** 2) + 1.0)
tt = np.arange(-160, 161) * h
phi = np.exp(2j * np.pi * np.outer(tt, rho)) @ chi * (rho[1] - rho[0])
PS = (4 / 3, 1.45, 1.5, 1.6, 2.0)

def profile_norms(x, c):
    k = np.round(x / h).astype(np.int64); k -= k.min(); n = k.max() + 1
    f = np.bincount(k, weights=c.real, minlength=n) + 1j * np.bincount(k, weights=c.imag, minlength=n)
    L = 1 << int(np.ceil(np.log2(n + len(phi))))
    g = np.abs(np.fft.ifft(np.fft.fft(f, L) * np.fft.fft(phi, L)))
    return np.array([np.sum(g ** p) * h for p in PS])

def ratio(Y, R, c, om, w):
    tot = np.zeros(len(PS))
    for o, ww in zip(om, w): tot += ww * profile_norms(R + Y @ o, c)
    return tot / np.array([np.sum(np.abs(c) ** p) for p in PS])

def dirs_axis(m, thmin):
    """directions near -e_1, log-uniform in the angle, with weights"""
    a = np.log(thmin); b = np.log(np.pi)
    th = np.exp(a + (np.arange(m) + rng.random(m)) / m * (b - a)); ps = 2 * np.pi * rng.random(m)
    w = 2 * np.pi * np.sin(th) * th * (b - a) / m
    return np.c_[-np.cos(th), np.sin(th) * np.cos(ps), np.sin(th) * np.sin(ps)], w

def dirs_uniform(m):
    z = 1 - 2 * (np.arange(m) + 0.5) / m; ps = np.pi * (3 - np.sqrt(5)) * np.arange(m); s = np.sqrt(1 - z * z)
    return np.c_[s * np.cos(ps), s * np.sin(ps), z], np.full(m, 4 * np.pi / m)

print("p =", [round(p, 3) for p in PS])
for e in (6, 8, 10, 12, 14):
    N = 2 ** e; n = np.arange(N); om, w = dirs_axis(300, 0.1 / np.sqrt(N))
    one = np.ones(N, complex)
    print("light ray     N =%6d" % N, np.round(ratio(np.c_[n, 0 * n, 0 * n].astype(float), n.astype(float), one, om, w), 3))
    W = np.cumsum(rng.normal(size=(N, 2)), axis=0)
    print("random walk   N =%6d" % N, np.round(ratio(np.c_[n, W], n.astype(float), one, om, w), 3), flush=True)
for Rr in (16, 64, 256, 1024):
    a = np.arange(int(2 * np.pi * Rr)) / Rr; s = np.arange(-Rr, Rr + 1).astype(float)
    Y = np.r_[np.c_[Rr * np.cos(a), Rr * np.sin(a), 0 * a], np.c_[0 * s, 0 * s, s]]; R = np.r_[0 * a, np.sqrt(Rr ** 2 + s ** 2)]
    om, w = dirs_uniform(400)
    print("circle+hyperb R =%6d" % Rr, np.round(ratio(Y, R, np.ones(len(R), complex), om, w), 3), flush=True)
for H in (4, 8, 16, 24):
    g = np.arange(H); G = np.stack(np.meshgrid(g, g, g, g, indexing="ij"), -1).reshape(-1, 4).astype(float)
    c = np.exp(2j * np.pi * (G[:, 0] + G[:, 3]))      # frequency (1,0,0;1) on the light cone
    b = 6.0 / H; m = 400; u = (np.arange(m) + 0.5) / m; th = np.minimum(b, np.pi) * np.sqrt(u); ps = np.pi * (3 - np.sqrt(5)) * np.arange(m)
    om = np.c_[np.cos(th), np.sin(th) * np.cos(ps), np.sin(th) * np.sin(ps)]; w = 2 * np.pi * np.sin(th) / th * min(b, np.pi) ** 2 / 2 / m
    print("box, plane w. H =%6d" % H, np.round(ratio(G[:, :3], G[:, 3], c, om, w), 3), flush=True)
