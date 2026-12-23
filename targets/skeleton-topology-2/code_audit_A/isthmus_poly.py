"""Hostile audit A, check 3: the polynomial of Theorem 3(b).
 P(z) = (z-1) prod (z-b_j)(1-conj(b_j) z),  R^2 = n+1/2,  u = log|P| - R^2|z|^2/2,
 b_j = rho e^{i phi_j}, phi_j = Psi((j-1/2)/n), density Q(phi) = Re F(r e^{i phi}/rho), F = ((1+z)/(1-z))^{1/2}.
 Checks: invariance of |z|=1; sign of q(theta) = d_theta u on (0,pi) (fine grid + bound for the grid gap near the ends);
 second radial derivative at -1; comparison with n F(rz)."""
import numpy as np, sys
def F(z): return np.sqrt((1+z)/(1-z))
def build(n, r, rho):
    N = 1 << 17
    phi = 2*np.pi*(np.arange(N+1))/N
    # Lambda(phi) = (1/2pi) int_0^phi Q ; Q = Re F(r/rho e^{i phi}) = 1 + Re sum f_k s^k e^{ik phi}: integrate the Fourier series exactly
    s = r/rho
    M = 1 << 14
    fk = np.fft.fft(F(s*np.exp(2j*np.pi*np.arange(M)/M)))/M          # f_k s^k
    k = np.arange(1, M//2)
    fk = fk[1:M//2].real                                              # real coefficients
    def Lam(p):
        p = np.atleast_1d(p); out = p/(2*np.pi)
        for c0 in range(0, len(k), 512):
            kk = k[c0:c0+512]
            out = out+(np.sin(np.outer(p, kk))@(fk[c0:c0+512]/kk))/(2*np.pi)
        return out
    def Q(p):
        return F(s*np.exp(1j*np.asarray(p))).real
    t = (np.arange(1, n+1)-0.5)/n
    # invert on a table, then Newton
    tab = np.concatenate([[0], np.cumsum((Q(phi[1:])+Q(phi[:-1]))/2)*(phi[1]-phi[0])/(2*np.pi)]); tab /= tab[-1]
    p = np.interp(t, tab, phi)
    for _ in range(5): p = p-(Lam(p)-t)*2*np.pi/Q(p)
    return p, Q
def test(n, r, rho):
    p, Q = build(n, r, rho)
    b = rho*np.exp(1j*p)
    c = r*(1+r)**-1.5*(1-r)**-0.5
    # symmetry
    sym = np.max(np.abs(p+p[::-1]-2*np.pi))
    def q(th):
        out = 0.5/np.tan(th/2)
        for a in range(0, len(th), 2000):
            z = np.exp(1j*th[a:a+2000])[:, None]; out[a:a+2000] += np.sum(((1+np.conj(b)*z)/(1-np.conj(b)*z)).imag, axis=1)
        return out
    th = np.concatenate([np.linspace(1e-6, np.pi-1e-6, 40000), np.pi-np.logspace(-6, -1, 2000)])
    qq = q(th)
    ratio = qq/np.sin(th)
    # derivative at pi: q'(pi) = -1/4 + sum Re[ 2 conj(b) z/(1-conj(b) z)^2 ] at z=-1
    z = -1.0
    dq = -0.25+np.sum((2*np.conj(b)*z/(1-np.conj(b)*z)**2).real)
    urr = -(2*n+1)-dq
    # invariance: d_r u on the circle
    zz = np.exp(1j*np.linspace(0.3, 6.0, 7))[:, None]
    dr = (zz*(1/(zz-1))).real[:, 0]+np.sum((zz/(zz-b)-np.conj(b)*zz/(1-np.conj(b)*zz)).real, axis=1)-(n+0.5)
    # comparison with nF(rz)
    z1 = np.exp(1j*np.linspace(0.01, 3.13, 400))[:, None]
    E = np.sum((1+np.conj(b)*z1)/(1-np.conj(b)*z1), axis=1)-n*F(r*z1[:, 0])
    print("n=%6d r=%.4f rho=%.4f c(r)=%.3f | sym %.1e | max|d_r u| on circle %.1e | min q/(n sin) on (0,pi) = %.4f | q'(pi)/n = %.4f (pred -c) | d_rr u(-1)/n = %.4f | max|E_n|/n = %.2e | %s"
          % (n, r, rho, c, sym, np.max(np.abs(dr)), ratio.min()/n, dq/n, urr/n, np.max(np.abs(E))/n, "LOOP SADDLE" if (ratio.min() > 0 and urr > 0) else "no"))
    return b
if __name__ == "__main__":
    for (n, r, rho) in ((200, .975, .985), (500, .975, .985), (1000, .975, .985), (2000, .975, .985), (4000, .975, .985), (8000, .975, .985), (2000, .98, .985), (4000, .98, .985), (500, .975, .976), (1000, .975, .976), (2000, .975, .976), (300, .975, .98), (4000, .99, .994)):
        test(n, r, rho)
