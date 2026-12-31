# Curated by Paata Ivanisvili
# B14, Lemma 1 and B15, 1.4: farthest points of K_h are tips, and the tooth points into the extremal direction.
# Skeleton K_0: closed disc with slits attached one after another (a random dendrite), given by an EXACT exterior map
#   psi = f_1 o f_2 o ... o f_n,  f_j = rotation of the map of {|xi|>1} onto the exterior of (disc u radial slit of length d_j).
# Set K_h in the coordinate zz = N log(xi) - m:  body {Re zz <= -a}, teeth = wedges {2 pi i l - s + i y, |y| <= th0*s} (th0=0: segments).
# Random centres R_0 (near, inside, far) and random directions; maximum of |z-R_0| (or Re) over dense points of the boundary.
import numpy as np
rng = np.random.default_rng(11)

def slit_map(xi, d):
    # exterior of the disc -> exterior of disc u [1,1+d]; xi=1 -> tip 1+d.  Koebe transform: k(z)=z+1/z ; [-2,2] stretched to [-2,2+h]
    h = d * d / (1 + d)                       # (1+d)+1/(1+d)-2
    J = xi + 1 / xi                           # exterior of [-2,2]
    w = (1 + h / 4) * J + h / 2               # exterior of [-2,2+h]
    r = np.sqrt(w / 2 - 1) * np.sqrt(w / 2 + 1)
    z = w / 2 + r
    return np.where(np.abs(z) < 1, 1 / z, z)

def dslit(xi, d, z):
    h = d * d / (1 + d)
    return (1 + h / 4) * (1 - 1 / xi ** 2) / (1 - 1 / z ** 2)

def make(n, dmin, dmax):
    return rng.uniform(0, 2 * np.pi, n), np.exp(rng.uniform(np.log(dmin), np.log(dmax), n))

def psi(xi, sl):
    ang, ds = sl; D = np.ones_like(xi)
    for t, d in zip(ang[::-1], ds[::-1]):
        e = np.exp(1j * t); u = xi / e; z = slit_map(u, d); D = D * dslit(u, d, z); xi = z * e
    return xi, D

def test(nsl, N, m, a, th0, ntr):
    sl = make(nsl, .15, 1.2)
    l = np.arange(N)
    tips = 2j * np.pi * l
    s = a * np.array([1e-3, 1e-2, .05, .15, .3, .5, .7, .85, 1.0])
    side = [tips - q + 1j * sg * th0 * q for q in s for sg in ((1, -1) if th0 > 0 else (1,))]
    y = 2 * np.pi * (np.arange(1, 24) / 24)
    body = [tips - a + 1j * yy for yy in y if th0 * a < yy < 2 * np.pi - th0 * a]
    zz = np.concatenate([tips] + side + body); kind = np.concatenate([np.zeros(N, int), np.ones(len(side) * N, int), 2 * np.ones(len(body) * N, int)])
    xi = np.exp((zz + m) / N); z, D = psi(xi, sl); D = D * xi / N                      # dz/dzz
    fdir = D[:N] / np.abs(D[:N])
    diam = np.abs(z - z[0]).max(); bad = 0; worst = 0.; hit = set(); margin = 9e9
    for tr in range(ntr):
        typ = tr % 4
        if typ == 3:
            e0 = np.exp(2j * np.pi * rng.random()); val = (np.conj(e0) * z).real
        else:
            R0 = z[rng.integers(len(z))] + diam * [.05, .5, 5][typ] * (rng.normal() + 1j * rng.normal()); val = np.abs(z - R0)
        i = int(np.argmax(val)); n = e0 if typ == 3 else (z[i] - R0) / abs(z[i] - R0)
        if kind[i] != 0: bad += 1
        else:
            hit.add(i); worst = max(worst, abs(np.angle(fdir[i] / n)))
            nt = val[kind != 0].max(); margin = min(margin, (val[i] - nt) / np.abs(D[i]))
    return bad, worst, len(hit), margin

print("slits   N     m   a  th0   trials  maximum not at a tip   different tips hit   max|arg(e/n)|*m/a   min (value at tip - best non-tip)/|dz/dzz|")
for nsl, N, m, a in [(1, 3000, 150, 3), (8, 3000, 150, 3), (25, 6000, 300, 3), (25, 6000, 300, 6), (60, 12000, 600, 3)]:
    for th0 in (0.0, 0.01, 0.1):
        b, w, h, mg = test(nsl, N, m, a, th0, 1200)
        print("%4d %6d %5d %3d %5.2f %6d %12d %20d %20.3f %20.4f" % (nsl, N, m, a, th0, 1200, b, h, w * m / a, mg), flush=True)
