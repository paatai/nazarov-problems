# Curated by Paata Ivanisvili
# Sharpness of Theorem 3(b) in the plane (evidence only): E = stripes {frac(N x_1) < theta} in the unit square, |E| = theta, M over discs,
# t slightly above theta. Theorem 3(b): |{M 1_E > t}|/|E| >= 1/t for every E, and the values for theta -> t, N -> oo tend to 1/t.
# {M 1_E > t} = union over r of ({A_r 1_E > t} + B(0,r)); A_r by FFT, the sum with the disc by a distance transform.
import numpy as np
from scipy.fft import rfft2, irfft2
from scipy.ndimage import distance_transform_edt as edt
def ratio(px, N, theta, t):
    n = px; L = int(1.5 * n); w = n // N                     # pixels per unit length n, period w pixels; window of side 1.5
    f = np.zeros((L, L)); o = (L - n) // 2; x = np.arange(n)
    f[o:o + n, o:o + n] = ((x % w) < round(theta * w))[:, None]
    F = rfft2(f); U = np.zeros((L, L), bool); g = np.fft.fftfreq(L) * L; R2 = g[:, None] ** 2 + g[None] ** 2
    r = 1.5
    while r < L / 5:
        D = (R2 <= r * r).astype(float); A = irfft2(F * rfft2(D), s=(L, L)) / D.sum()
        S = A > t * (1 + 1e-9)
        if S.any(): U |= edt(~S) <= r
        r *= 1.08
    return U.sum() / f.sum(), f.sum() / n ** 2
for (px, N, th, t) in [(768, 8, .75, .78), (768, 16, .75, .78), (768, 32, .75, .78), (1024, 64, .75, .78), (1024, 64, .5, .53), (1024, 64, .875, .89)]:
    r, th1 = ratio(px, N, th, t)
    print("theta %.3f t %.3f N %3d : |{M 1_E > t}|/|E| = %.4f ; 1/t = %.4f ; 1/theta = %.4f" % (th1, t, N, r, 1 / t, 1 / th1), flush=True)
