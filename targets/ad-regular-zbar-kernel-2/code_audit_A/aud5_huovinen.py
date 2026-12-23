# Curated by Paata Ivanisvili
"""Hostile audit A, part 5: Huovinen's set (construction as in Corollary E) after 1, 2, 3 double steps.
Odd step: J -> J and J + i|J|/m1; even step: J -> m2 subsegments of length |J|/(2 m2) with equal gaps.  Every segment carries its length.
E|T1|^2 is computed with random target points and exact integration over each segment,
  int K(z-t)dt = log(w0/w1) - 2 i y (1/w1-1/w0),   int x y^2/|w|^4 dt = y^2/(2|w1|^2) - y^2/(2|w0|^2),   w0 = z-p, w1 = w0-l, y = Im w0,
for K = conj z/z^2 and for the kernel x y^2/|z|^4 for which the set was made (Huovinen 2001).
Expected for K: every doubling step adds (pi/2)^2 = 2.47 to E|Im T1|^2 when m1, m2/m1 -> infinity (so T_K is unbounded); for the other kernel no growth."""
import numpy as np
rng = np.random.default_rng(5)
def build(ms):
    p, L = np.zeros(1, complex), 1.0
    for m1, m2 in ms:
        p = np.concatenate([p, p+1j*L/m1]); p = (p[:, None]+L*(2*np.arange(1, m2+1)-1)/(2*m2)).ravel(); L /= 2*m2
    return p, L
def fields(p, L, nt):
    z = p[rng.integers(0, len(p), nt)]+L*rng.random(nt); u = np.zeros(nt, complex); h = np.zeros(nt)
    for i in range(nt):
        w0 = z[i]-p; w1 = w0-L; y = w0.imag; same = y == 0; lg = np.where(same, np.log(np.abs(w0/w1)), np.log(w0)-np.log(w1))
        u[i] = np.sum(lg-2j*y*(1/w1-1/w0)); h[i] = np.sum(y*y/2*(1/abs(w1)**2-1/abs(w0)**2))
    return u, h
for m, steps in (((8, 32), 3), ((32, 128), 2), ((128, 512), 2)):
    old = 0
    for s in range(1, steps+1):
        p, L = build([m]*s); nt = 1500 if len(p) < 1e5 else 400; u, h = fields(p, L, nt); I = np.mean(u.imag**2)
        print("m1, m2 = %s, double steps %d, %7d segments: E|T_K 1|^2 = %6.2f, imaginary part %.2f (increase %.2f);  kernel xy^2/|z|^4: %.4f" % (m, s, len(p), np.mean(abs(u)**2), I, I-old, np.mean(h**2)), flush=True); old = I
