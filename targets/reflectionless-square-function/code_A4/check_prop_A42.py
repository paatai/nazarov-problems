# Curated by Paata Ivanisvili
"""constructor_A4.md, Section 3 (d=3, s=1.4, W'(r)=r^{-s}exp(-int_0^{log r} kappa), kappa=tanh profile from 0.9 to 1.5).
(1) formula (3.2) for the form with Psi=-p^{-s-1}V against a direct evaluation of the kernel, for rho=|y|^{-1}G(log|y|)Y_l;
(2) the form restricted to Gauss-Hermite functions of width T: negative eigenvalues for wide functions.
Usage: python3 check_prop_A42.py formula | negative"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import loggamma, eval_legendre
s = 1.4; kc = 4-2*s; k1, k2, eps = 0.9, 1.5, 0.7; d = 3
kap = lambda t: k1+(k2-k1)*0.5*(1+np.tanh(eps*t))
# w(t)=W'(e^t)e^{(s+kc)t}=exp(-int_0^t (kap-kc))
lw = lambda t: -((k1-kc)*t+(k2-k1)*0.5*(t+np.log(np.cosh(eps*t))/eps))
wfun = lambda t: np.exp(lw(t))
tt = np.linspace(-90, 90, 60001); wv = wfun(tt)          # decays like e^{-(kc-k1)|t|}, e^{-(k2-kc)t}
def c(z):  # c(kc+z)=int w e^{z t} dt, z=i lam
    return np.trapezoid(wv*np.exp(z*tt), tt)
def beta(l, xi, kp):
    sg = s+kp/2; sp = s+kp
    kl = lambda x: np.exp(loggamma((l+sg+1j*x)/2)+loggamma((l-1+kp/2-1j*x)/2)-loggamma((l+d-sg-1j*x)/2)-loggamma((l+d+1-kp/2+1j*x)/2))
    cc = np.pi**(d/2-1)*np.exp(loggamma((d+1-sp)/2)-loggamma((sp-1)/2))/(2*(sp-1)); return cc*xi*(kl(xi)-kl(-xi))/2j
G = lambda t: np.exp(-t*t/2)*(1+0.5*np.sin(1.3*t))         # rho=|y|^{2-d}G(log|y|)Y
def formula(l):
    lam, wl = leggauss(200); lam = 12*lam; wl = 12*wl; xi, wx = leggauss(160); xi = 9*xi; wx = 9*wx
    tg = np.linspace(-9, 9, 3001); Gt = G(tg); Gh = lambda a: np.trapezoid(Gt*np.exp(-1j*np.outer(a, tg)), tg, axis=1)
    tot = 0
    for la, w1 in zip(lam, wl): tot += w1*c(1j*la)*np.sum(wx*beta(l, xi, kc+1j*la)*Gh(la/2+xi)*np.conj(Gh(xi-la/2)))
    return tot/(2*np.pi)
def direct(l):
    # W, V on fine log grid
    tg = np.linspace(-40, 60, 200001); wp = np.exp(lw(tg)-(s+kc)*tg); g = wp*np.exp(tg); dt = tg[1]-tg[0]
    W = -np.concatenate([np.cumsum(((g[1:]+g[:-1])/2*dt)[::-1])[::-1], [0]])-wp[-1]*np.exp(tg[-1])/(s+k2-1); V = 0.5*((1+s)*W+g)
    fW = lambda r: np.interp(np.log(r), tg, W); fV = lambda r: np.interp(np.log(r), tg, V); fWp = lambda r: np.exp(lw(np.log(r))-(s+kc)*np.log(r))
    tx, tw = leggauss(140); t1 = 7*tx; w1 = 7*tw; tot = 0
    for ti, wi in zip(t1, w1):
        p = np.exp(ti); v, wv_ = [], []
        # graded in t2 around t1 and in angle around 0
        brk = np.concatenate([[-7], ti+np.r_[-np.exp(np.linspace(np.log(1e-5), np.log(3), 14))[::-1], 0, np.exp(np.linspace(np.log(1e-5), np.log(3), 14))], [7]]); brk = np.unique(np.clip(brk, -7, 7))
        x5, w5 = leggauss(8)
        for a, b in zip(brk[:-1], brk[1:]): v.append((a+b)/2+(b-a)/2*x5); wv_.append((b-a)/2*w5)
        v = np.concatenate(v); wv_ = np.concatenate(wv_)
        thb = np.concatenate([[0], np.exp(np.linspace(np.log(1e-5), np.log(np.pi), 26))]); x6, w6 = leggauss(8); th = np.concatenate([(a+b)/2+(b-a)/2*x6 for a, b in zip(thb[:-1], thb[1:])]); wt = np.concatenate([(b-a)/2*w6 for a, b in zip(thb[:-1], thb[1:])])
        for tj, wj in zip(v, wv_):
            q = np.exp(tj); cth = np.cos(th); r = np.sqrt((p-q)**2+4*p*q*np.sin(th/2)**2); Wr = fW(r); Vr = fV(r); Wq = 0
            K = 0.5*((p*p-p*q*cth)*p**(-s-1)+(q*q-p*q*cth)*q**(-s-1))*fWp(r)/r-0.5*(p**(-s-1)*(Vr-fV(q))+q**(-s-1)*(Vr-fV(p)))
            kl = 2*np.pi*np.sum(wt*np.sin(th)*K*eval_legendre(l, cth))
            tot += wi*wj*kl*p*p*q*q*G(ti)*p**(2-d)*G(tj)*q**(2-d)*p*q         # dp=p dt, dq=q dt; Y normalized cancels
    return tot
def matrix(l, T, m):
    lam, wl = leggauss(160); lam = 6*lam/T*3; wl = wl*18/T; xi, wx = leggauss(120); xi = 12*xi/T; wx = 12*wx/T
    tg = np.linspace(-8*T, 8*T, 4001); from numpy.polynomial.hermite import hermval
    B = np.array([np.exp(-(tg/T)**2/2)*hermval(tg/T, np.eye(m)[j]) for j in range(m)]); B /= np.sqrt(np.trapezoid(B**2, tg))[:, None]
    Gh = lambda a: np.trapezoid(B[:, None, :]*np.exp(-1j*np.outer(a, tg))[None], tg, axis=2)
    M = np.zeros((m, m), complex)
    for la, w1 in zip(lam, wl):
        b = beta(l, xi, kc+1j*la); Fa = Gh(la/2+xi); Fb = np.conj(Gh(xi-la/2)); M += w1*c(1j*la)*np.einsum('x,ix,jx->ij', wx*b, Fa, Fb)
    return (M/(2*np.pi)).real

if __name__ == '__main__':
    if sys.argv[1] == 'formula':
        for l in (1, 2, 3): print('l=%d formula (3.2) %.6f  direct %.6f' % (l, formula(l).real, direct(l)), flush=True)
    else:
        for l, T in ((0, 6.), (1, 6.), (2, 8.), (5, 8.)):
            M = matrix(l, T, 8); w = np.linalg.eigvalsh((M+M.T)/2); print('l=%d T=%.0f lowest eigenvalues %s  largest %.2e' % (l, T, np.array2string(w[:3], precision=4), w[-1]), flush=True)
