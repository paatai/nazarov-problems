# Curated by Paata Ivanisvili
"""Checks for the cubic identity  int R^s rho . R^{s'} rho drho = int Q_x(rho) drho(x),  s'=s+kappa, 0<kappa<2.

For the centre x=0 and dmu = |y|^sigma m(tau,omega) dtau domega (sigma=s+kappa/2, y=e^tau omega) the form is
Q_0 = int [ y.grad w(y) - (1-kappa/2)(w(y)-w(0)) ] |y|^{-s-1} dmu(y),   w = |.|^{1-s'} * mu/(1-s'),
and it should equal (1/2pi) sum_l int beta_l(xi) |m_l^(xi)|^2 dxi with
beta_l(xi) = xi Im k_l(xi) * pi^{d/2} Gamma((d+1-s')/2)/(Gamma((s'-1)/2)(s'-1)),
k_l = Gamma((l+s+kappa/2+i xi)/2) Gamma((l-1+kappa/2-i xi)/2)/[Gamma((l+d-s-kappa/2-i xi)/2) Gamma((l+d+1-kappa/2+i xi)/2)].

Test 1 (d=3): m = h(tau) Y_l, direct evaluation of Q_0 by one-dimensional integrals (Funk-Hecke by Gauss-Legendre).
Test 2: 0 < arg k_l < pi on a grid for 1<s<=3, 0<=kappa<2, s+kappa<d+1.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.special import loggamma, gammaln, eval_legendre


def beta(l, xi, s, kap, d):
    sp = s+kap
    k = np.exp(loggamma((l+s+kap/2+1j*xi)/2)+loggamma((l-1+kap/2-1j*xi)/2)
               - loggamma((l+d-s-kap/2-1j*xi)/2)-loggamma((l+d+1-kap/2+1j*xi)/2))
    pref = np.pi**(d/2)*np.exp(gammaln((d+1-sp)/2)-gammaln((sp-1)/2))/(sp-1)
    return xi*np.imag(k)*pref


def test1(l, s, kap):
    # d=3.  dmu = r^sigma h(log r) P_l(cos) dtau domega ;  w-w(0) = r^{1-kappa/2} f(tau) P_l
    sp, sig = s+kap, s+kap/2
    n = 1601
    T = 14.0
    tau = np.linspace(-T, T, n)
    dt = tau[1]-tau[0]
    h = np.exp(-tau**2)*(1+0.7*np.sin(2*tau))
    # kernel: f(tau) = int k(tau-tau') h(tau') dtau',  with y=e^tau, z=e^tau'
    # (|y-z|^{1-sp}-|z|^{1-sp}) |z|^sigma /(1-sp) = |y|^{1-kappa/2} * k,   (1-sp+sigma = 1-kappa/2)
    xg, wg = np.polynomial.legendre.leggauss(160)
    # refine near angle 0 by the substitution  c = 1-2 v^3
    v = 0.5*(xg+1)
    wv = 0.5*wg
    c = 1-2*v**3
    wc = 6*v**2*wv
    Pl = eval_legendre(l, c)
    t = np.arange(-(n-1), n)*dt+0.5*dt   # half-shifted grid avoids t=0
    et = np.exp(t)                        # |y|/|z|
    # with |z|=1,|y|=e^t:   k = e^{-(1-kappa/2)t} * [ avg over angle ] /(1-sp)
    r2 = (et[:, None]-1)**2+2*et[:, None]*(1-c)[None, :]
    ker = (r2**((1-sp)/2)-1.0)@(wc*Pl)*2*np.pi/(1-sp)
    k = np.exp(-(1-kap/2)*t)*ker
    # f at half-shifted points tau_i+dt/2
    f = np.convolve(h, k, mode='full')[(n-1):(2*n-1)]*dt
    th = tau+0.5*dt
    ftau = np.gradient(f, dt, edge_order=2)
    hh = np.exp(-th**2)*(1+0.7*np.sin(2*th))
    norm = 4*np.pi/(2*l+1)
    direct = np.sum(ftau*hh)*dt*norm
    xi = np.linspace(-20, 20, 2001)
    H = np.exp(-1j*np.outer(xi, tau))@h*dt
    b = beta(l, np.where(xi == 0, 1e-9, xi), s, kap, 3)
    spec = np.sum(b*np.abs(H)**2)*(xi[1]-xi[0])/(2*np.pi)*norm
    return direct, spec


if __name__ == "__main__":
    for s, kap in [(1.2, 0.3), (1.2, 1.3), (1.5, 0.8), (1.5, 1.4)]:
        for l in [0, 1, 2, 3]:
            a, b = test1(l, s, kap)
            print("d=3 s=%.2f kappa=%.2f l=%d  direct %.6f  spectral %.6f" % (s, kap, l, a, b), flush=True)
    worst_lo, worst_hi = 9, -9
    xi = np.concatenate([np.geomspace(1e-4, 1, 60), np.linspace(1.05, 60, 60)])
    for d in [2, 3, 4, 5, 6, 8, 12, 20, 40]:
        for s in np.arange(1.02, min(3.0, d-0.02)+1e-9, 0.22):
            for kap in np.arange(0, 1.999, 0.1998):
                if s+kap >= d+1-1e-9:
                    continue
                for l in range(0, 8):
                    a, M, N = (l-1+kap/2)/2, (s+1)/2, (d+1-s-kap)/2
                    e = xi/2
                    if l == 0 and kap == 0:
                        pass
                    A = lambda x: np.imag(loggamma(x+1j*e))
                    th = A(a+M)+A(a+N)-A(a)-A(a+M+N)
                    worst_lo, worst_hi = min(worst_lo, th.min()), max(worst_hi, th.max())
    print("arg k_l over the grid: min %.3e  max-pi %.3e" % (worst_lo, worst_hi-np.pi))
