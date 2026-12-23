# Curated by Paata Ivanisvili
"""Hostile audit A, script 6: the error term of Theorem 2' for surface measure on the square [-1,1]^2 in R^4 (s=n=2).

error(delta) = mean over x of int int_{p>delta, q>delta, r<=delta} [B_x(y,z) - 2(s-1) K(x-y).K(x-z)] dy dz
(the exact value of  mean Q_{x,delta} - 2(s-1) mean |R_delta nu|^2  by the antisymmetry argument in 5.2).
Monte Carlo with r uniform in (0,delta) (the weight r dr cancels the singularity r^{-1}) and p^{-2}-distributed distances.
Limit for delta->0 at interior points: 8 pi (pi-2) = 28.691 (closed form, see the report); so the error in Theorem 2'
does not tend to 0 for smooth surfaces (last sentence of A.2), and it stays bounded.
"""
import numpy as np
rng = np.random.default_rng(4); s = 2.0
def run(dl, N=4000000):
    x = rng.uniform(-1, 1, (N, 2))
    # y = x + p e, density of p on (dl, 3) proportional to p^{-2}
    u = rng.uniform(size=N); a, b = 1/dl, 1/3.0; p = 1/(a+(b-a)*u); jac = (a-b)*p**2     # dp = jac du
    ph = rng.uniform(0, 2*np.pi, N); y = x+np.c_[p*np.cos(ph), p*np.sin(ph)]
    r = dl*rng.uniform(size=N); ps = rng.uniform(0, 2*np.pi, N); z = y+np.c_[r*np.cos(ps), r*np.sin(ps)]
    q = np.sqrt(((z-x)**2).sum(1))
    ok = (np.abs(y).max(1) < 1) & (np.abs(z).max(1) < 1) & (q > dl)
    p, q, r, jac = p[ok], q[ok], r[ok], jac[ok]
    B = (p**(-s-1)*(r**(1-s)-q**(1-s))+q**(-s-1)*(r**(1-s)-p**(1-s))
         + (s-1)*((p*p+r*r-q*q)/(2*p**(s+1)*r**(s+1))+(q*q+r*r-p*p)/(2*q**(s+1)*r**(s+1))))
    KK = (p*p+q*q-r*r)/(2*(p*q)**(s+1))
    w = jac*p*2*np.pi*dl*r*2*np.pi
    v = np.zeros(N); v[:len(w)] = w*(B-2*(s-1)*KK)
    return v.mean(), v.std()/np.sqrt(N)
if __name__ == "__main__":
    for dl in (0.5, 0.25, 0.125, 0.03, 0.01, 0.003):
        m, e = run(dl); print("delta=%.3f  error term %.3f +- %.3f" % (dl, m, e), flush=True)
    print("8 pi (pi-2) = %.3f" % (8*np.pi*(np.pi-2)))
