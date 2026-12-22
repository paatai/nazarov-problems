# Curated by Paata Ivanisvili
# Lemma 3.5 in dimension 1 (m=1 analogue; all statements are dimension free): Gram matrix in H^s of the nested bumps
#   phi_{i,0} = r^g chi((x-c)/r),  phi_{i,1} = phi_{i,0} (x-c)/r,   g = s - m/2,
# for families that are 3r-separated at each scale and nested over all scales.  The proof needs only an upper bound for the
# largest eigenvalue, uniform in the number of scales and bumps.
import numpy as np

def chi(u):
    # smooth cut-off: 1 on |u|<=1, 0 for |u|>=2
    a = np.abs(u)
    out = np.zeros_like(a)
    out[a <= 1] = 1.0
    mid = (a > 1) & (a < 2)
    v = a[mid] - 1
    f = lambda z: np.exp(-1.0 / np.maximum(z, 1e-300))
    out[mid] = f(1 - v) / (f(1 - v) + f(v))
    return out

def gram_top(J, s, nested=True, n=2**17, Lbox=4.0):
    x = np.linspace(-Lbox/2, Lbox/2, n, endpoint=False); dx = x[1] - x[0]
    xi = 2*np.pi*np.fft.fftfreq(n, d=dx)
    w = (1 + xi**2)**(s/2)
    g = s - 0.5
    rows = []
    rng = np.random.default_rng(0)
    for j in range(J):
        r = 0.25 * 2.0**(-j)
        if nested:
            # all bumps of scale r with centres on a 3r grid that lie near the point 0 (up to 5 of them), plus a few random ones
            cs = [3*r*k + 0.3*r for k in range(-2, 3)]
        else:
            cs = [3*r*k for k in range(-int(0.6/(3*r)), int(0.6/(3*r)) + 1)][:60]
        for c in cs:
            if abs(c) > 1.4: continue
            u = (x - c)/r
            p0 = r**g * chi(u); p1 = p0 * u
            for p in (p0, p1):
                rows.append(np.fft.fft(p) * w * dx)
    A = np.array(rows)
    dxi = 2*np.pi/Lbox
    G = (A @ A.conj().T).real * dxi/(2*np.pi)
    ev = np.linalg.eigvalsh(G)
    return len(rows), ev[-1], ev[0]

for s in [2.2, 2.6, 3.4]:
    for J in [1, 2, 4, 6, 8, 10]:
        n, top, bot = gram_top(J, s, nested=True)
        print(f"s={s}: scales J={J:2d}, functions {n:3d}: largest eigenvalue {top:10.3f}   smallest {bot:9.2e}", flush=True)
