# Curated by Paata Ivanisvili
# Independent test of (2.2) in [R2, Lemma 2.2] for non-radial measures: nu = sum of Gaussian clusters N(p_i,tau^2), weights w_i.
# Left side B(nu) = int X.(K*nu) dnu by Gaussian integrals (two-dimensional quadrature); right side: sum over l of the Mellin form.
import numpy as np
from scipy.special import gamma, loggamma, ive, gegenbauer
rng = np.random.default_rng(5)
def lhs(d, s, P, w, tau):
    lam = (s-1)/2; ca = 1/gamma(lam)
    x, wx = np.polynomial.legendre.leggauss(160)
    L = 16.0; U = L*x; WU = L*wx               # log variables
    t = np.exp(U)[:, None]; u = np.exp(U)[None, :]
    b = t/(1+2*t*tau**2)
    pref = ca*u**lam*(2*ca/(s-1))*t**(lam+1)*(1+2*t*tau**2)**(-d/2-1)*WU[:, None]*WU[None, :]
    tot = 0.0; g = 1/(2*tau**2)
    for i in range(len(w)):
        for j in range(len(w)):
            pi, pj = P[i], P[j]
            A = u+b+g
            # int exp(-u|x|^2-b|x-pj|^2-g|x-pi|^2) x.(x-pj) dx (g/pi)^{d/2}
            dpi, dpj, dij = pi @ pi, pj @ pj, pi @ pj
            m2 = (b*b*dpj+g*g*dpi+2*b*g*dij)/A**2; mpj = (b*dpj+g*dij)/A
            ex = -(b*dpj+g*dpi)+A*m2
            val = (g/A)**(d/2)*np.exp(ex)*(d/(2*A)+m2-mpj)
            tot += w[i]*w[j]*np.sum(pref*val)
    return tot
def rhs(d, s, P, w, tau, lmax=60):
    c0 = np.pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2); area = 2*np.pi**(d/2)/gamma(d/2)
    xi = np.linspace(-60, 60, 4801); dx = xi[1]-xi[0]
    lr = np.linspace(-14, 4, 6001); rho = np.exp(lr); dl = lr[1]-lr[0]
    n = [np.linalg.norm(p) for p in P]
    tot = 0.0; parts = []
    E = np.exp(-1j*np.outer(xi, lr))
    for l in range(lmax+1):
        z = s-1+1j*xi
        eta = xi/2; a = l/2; M = (s-1)/2; N = (d-s+1)/2
        aa = a if l > 0 else 0.0
        if l == 0:   # xi * Gamma(-i eta) = 2 i Gamma(1-i eta)
            G = 2j*np.exp(loggamma(M+1j*eta)+loggamma(1-1j*eta)-loggamma(N-1j*eta)-loggamma(M+N+1j*eta)); bl = (-1j*G).real
        else:
            G = np.exp(loggamma(aa+M+1j*eta)+loggamma(aa-1j*eta)-loggamma(aa+N-1j*eta)-loggamma(aa+M+N+1j*eta)); bl = (-1j*xi*G).real
        h = []
        for p in n:
            k = rho*p/tau**2
            f = tau**(-d)*rho**(d-(s-1))*np.exp(-(rho-p)**2/(2*tau**2))*k**(1-d/2)*ive(l+d/2-1, k)
            h.append(E @ f*dl)
        geg = gegenbauer(l, d/2-1)
        S = np.zeros(len(xi))
        for i in range(len(w)):
            for j in range(len(w)):
                c = np.clip(P[i] @ P[j]/(n[i]*n[j]), -1, 1)
                S += w[i]*w[j]*(h[i]*np.conj(h[j])).real*(2*l+d-2)/(d-2)*geg(c)/area
        v = np.sum(bl*S)*dx*c0/(2*np.pi*(s-1)); parts.append(v); tot += v
    return tot, parts
for d, s in [(7, 5.5), (8, 5.0), (6, 4.5), (12, 6.5), (15, 8.2)]:
    k = 4
    P = [v/np.linalg.norm(v)*np.exp(rng.uniform(-0.7, 0.7)) for v in rng.normal(size=(k, d))]
    w = rng.uniform(0.3, 1.5, size=k)
    if d in (8, 15): w = w*np.array([1, -1, 1, -1])       # also a signed density
    a = lhs(d, s, P, w, 0.35); r, parts = rhs(d, s, P, w, 0.35)
    print(d, s, "left %.8f right %.8f  l=0 part %.5f, l=1 %.5f, l=2 %.5f, last %.1e" % (a, r, parts[0], parts[1], parts[2], parts[-1]))
