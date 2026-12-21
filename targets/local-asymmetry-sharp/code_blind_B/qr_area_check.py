"""Evidence only (never proof) for claim B1 (Theorem 2.1 of blind_reconstruction_B.md) in near-extremal examples with K > 1.

w = G(chi(z)) - G(chi(0)),  G(zeta) = E(L zeta),  E the entire function of NPS, Section 6.1, type: exp(exp(.)) + O(1) in a half
strip, bounded outside it (Cauchy integral of exp(exp t) over the boundary of {Re t > -1/2, |Im t| < h}, pi/2 < h < 3pi/2,
plus the residue inside).  chi: identity, vertical stretch x + iKy, radial stretches at 0 and at a point of the strip, a spiral.
Printed: beta, area of {|z| < 1/4, Re w > 0} and the product area * log(3 + beta), which B1 bounds below by c(K).
"""
import numpy as np

def contour(h, x0=-0.5, n1=140, n2=70, X=3.4):
    x, wx = np.polynomial.legendre.leggauss(n1); x = x0+(x+1)*(X-x0)/2; wx = wx*(X-x0)/2
    y, wy = np.polynomial.legendre.leggauss(n2); y = y*h; wy = wy*h
    t = np.concatenate([x-1j*h, x0+1j*y, x+1j*h])
    d = np.concatenate([-wx+0j, 1j*wy, wx+0j])          # clockwise: E = (1/2 pi i) int exp(exp t)/(t - z) dt + residue inside
    return t, d*np.exp(np.exp(t))/(2j*np.pi)
CONT = {h: contour(h) for h in (2.0, 2.9)}

def parts(z):
    """E(z) = b + exp(e): bounded part b, and e = exp(z) inside the strip (else nan)"""
    use = np.where(np.abs(np.abs(z.imag)-2.0) > 0.45, 2.0, 2.9)
    b = np.zeros(z.shape, complex); e = np.full(z.shape, np.nan+0j)
    for h in (2.0, 2.9):
        m = np.where(use == h)[0]; t, d = CONT[h]
        for i in range(0, m.size, 4000):
            k = m[i:i+4000]; b[k] = (d[None, :]/(t[None, :]-z[k][:, None])).sum(1)
        ins = m[(np.abs(z[m].imag) < h) & (z[m].real > -0.5)]; e[ins] = np.exp(z[ins])
    return b, e

def re_and_log(z, c=0.0):
    """sign of Re E(z) - c and log|Re E(z) - c|, safe for huge values"""
    b, e = parts(z); big = np.nan_to_num(e.real, nan=-1.0) > 300
    v = b.real-c+np.where(np.isnan(e.real) | big, 0, np.exp(np.where(np.isnan(e) | big, 0, e)).real)
    sg = np.where(big, np.sign(np.cos(np.where(big, e.imag, 0))), np.sign(v))
    lg = np.where(big, np.where(big, e.real, 0), np.log(np.abs(v)+1e-300))
    return sg, lg

def radial(z, p):
    r = np.maximum(np.abs(z), 1e-300); return z*r**(p-1)

MAPS = {
 "identity           K=1": lambda z: z,
 "x+iKy              K=2": lambda z: z.real+2j*z.imag,
 "x+iKy              K=4": lambda z: z.real+4j*z.imag,
 "z|z|               K=2": lambda z: radial(z, 2.0),
 "z|z|^(-1/2)        K=2": lambda z: radial(z, 0.5)*0.5,
 "z|z|^(-3/4)        K=4": lambda z: radial(z, 0.25)*0.35,
 "spiral z|z|^i    K=2.6": lambda z: z*np.exp(1j*np.log(np.maximum(np.abs(z), 1e-300)/0.25)),
 "z^3-type at 0.1    K=3": lambda z: 0.1+4*radial(z-0.1, 3.0),
 "root-type at 0.1   K=3": lambda z: 0.1+0.4*radial(z-0.1, 1/3),
}

def run(name, chi, L, N=260):
    def grid(R):
        s = np.linspace(-R, R, N, endpoint=False)+R/N; X, Y = np.meshgrid(s, s); z = (X+1j*Y).ravel(); return z[np.abs(z) < R]
    c = re_and_log(L*chi(np.array([0j]))); c0 = (c[0]*np.exp(c[1]))[0]
    y = grid(0.25); sg, lg = re_and_log(L*chi(y), c0); area = (sg > 0).mean()*np.pi/16
    beta = re_and_log(L*chi(grid(0.75)), c0)[1].max()-lg[np.abs(y) < 0.125].max()
    print(f"{name:24s} L={L:3d} beta={beta:10.3e} area={area:8.5f}  area*log(3+beta)={area*np.log(3+beta):7.4f}", flush=True)

if __name__ == "__main__":
    for name, chi in MAPS.items():
        for L in (4, 8, 16, 32): run(name, chi, L)
