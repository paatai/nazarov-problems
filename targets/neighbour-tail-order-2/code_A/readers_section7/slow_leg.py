# Curated by Paata Ivanisvili
"""Type A, slow points (sl): straight nearly degenerate leg X = x(a) = x_m + k a^2/2 on the real axis (alpha'=0), units Lambda = 1.
J' = Re(zeta x) - 1.  Near-maximal set around a = -a_1, where Re(zeta) x = 1.  Compare Q with the main term."""
import numpy as np
def test(k, xm, zeta, n=600001):
    a1 = np.sqrt(2*(1/zeta.real - xm)/k); om = np.sqrt(k*xm/2); ast = np.sqrt(2*xm/k)
    t1 = np.arctan(a1/ast)/om
    # from a = -6 a1 to a = + a1 (minimum of J)
    t0 = -np.arctan(6*a1/ast)/om
    r = np.linspace(t0, t1, n); a = ast*np.tan(om*r); x = xm + 0.5*k*a*a
    J = zeta.real*a - r; Psi = J[r < 0].max(); y = zeta*x
    amp = np.exp(J-Psi)/x; g = y*amp*np.exp(1j*zeta.imag*a); rho = r-np.log(x); dr = r[1]-r[0]
    W = np.zeros(n, complex); blocks = np.unique(np.linspace(0, n-1, 400).astype(int)); acc = 0j
    for i1, i0 in zip(blocks[:0:-1], blocks[-2::-1]):
        rb = rho[i0:i1+1]; er = np.exp(-(rb-rb[-1])); S = er*g[i0:i1+1]; inc = .5*dr*(S[1:]+S[:-1])
        C = np.concatenate([np.cumsum(inc[::-1])[::-1], [0]]); W[i0:i1+1] = (acc-C)/er; acc = W[i0]
    q = (np.conj(W)*g).imag; Q = np.trapezoid(q, r)
    M = np.trapezoid(amp**2*np.abs(y)**2/np.abs(y-2)**2*y.imag, r)
    return Q, M, J[0]-Psi, J[-1]-Psi, 2*np.max(np.abs(np.gradient(y, r))/np.abs(y-2)**2*(J > Psi-6))
print("   k       x_m    zeta              Q/Main     Main     J(start)-Psi  J(end)-Psi   eps=2|y'|/|y-2|^2 on N")
for k in (1e-2, 1e-3, 1e-4):
    for xm in (0.05, 0.3):
        for th in (0.03, -0.4, 1.2):
            z = 1.5*np.exp(1j*th)
            Q, M, js, je, eps = test(k, xm, z); print(f"{k:.0e} {xm:6.2f}  {z.real:6.3f}{z.imag:+6.3f}i  {Q/M:9.4f} {M:10.3e} {js:10.1f} {je:12.1f} {eps:14.2e}")
