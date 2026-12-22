# Curated by Paata Ivanisvili
# Notes to constructor_A2.md, 4.1: the planar form a[h]=int (K_p*h)(K_q*h)h dx, K_r(u)=sgn(u)|u|^{-r}, p=s-1, q=p+kappa (finite part for q in (1,2)).
import numpy as np
GX, GW = np.polynomial.legendre.leggauss(8)
def prim(t, r):
    a = np.abs(t)
    return a**(1-r)/(1-r), np.sign(t)*a**(2-r)/(2-r)
def conv(nodes, hf, x, r, mult=4.0):
    # int sgn(x-y)|x-y|^{-r} h(y) dy; far elements: Gauss with h exact; near elements: h linear, exact primitives (finite part)
    a, b = nodes[:-1], nodes[1:]; L = b-a; m = (a+b)/2
    Y = m[:, None]+np.outer(L/2, GX); W = np.outer(L/2, GW); HY = hf(Y)
    ha, hb = hf(a), hf(b); sl = (hb-ha)/L
    out = np.zeros_like(x)
    for i, xi in enumerate(x):
        near = np.abs(xi-m) < mult*L
        f = ~near
        T = xi-Y[f]
        s = np.sum(W[f]*HY[f]*np.sign(T)*np.abs(T)**(-r))
        t1 = xi-a[near]; t2 = xi-b[near]
        A1, B1 = prim(t1, r); A2, B2 = prim(t2, r)
        c0 = ha[near]+sl[near]*t1
        s += np.sum(c0*(A1-A2)-sl[near]*(B1-B2))
        out[i] = s
    return out
def a_form(nodes, hf, p, q, ng=6):
    gx, gw = np.polynomial.legendre.leggauss(ng)
    a, b = nodes[:-1], nodes[1:]
    x = (np.outer((b-a)/2, gx)+((a+b)/2)[:, None]).ravel(); w = np.outer((b-a)/2, gw).ravel()
    hx = hf(x)
    P = conv(nodes, hf, x, p); Q = conv(nodes, hf, x, q)
    return np.sum(w*P*Q*hx), x, P, Q, hx, w
