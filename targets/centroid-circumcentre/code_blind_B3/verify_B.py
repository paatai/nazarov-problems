"""Curated by Paata Ivanisvili
Rigorous verification of certificate B (d = 3, gamma = c_3, tilts alpha >= 3/25), see blind_reconstruction_B3.md, Section 5.
eta = eta1 u + eta2 v with polynomials eta1 = sum c rho^(2i+1) t^j (list E1), eta2 = sum c rho^(2i) t^j (list E2); psi = eta^(n)/(n+2) on the part of degree n, so NN = Sym D psi + (h-t)/4 I.
Checked on the half disc: there is beta >= 0 with NN - beta (v v^T - (3/25) I) > |eta| I. Same interval code as verify_A.py.
"""
import json, os
import numpy as np
from verify_A import HERE, FLC, IVC, iv, jet, Jet, IV, sq, ones, dn, up, variables, horner, of_arb, arb, al, al1c, fl
B = json.load(open(os.path.join(HERE, "certB.json"))); c = [float(q) for q in B["c"]]; E1, E2 = B["E1"], B["E2"]; n1 = len(E1)
def powers(x, n):
    p = [ones(x)]
    for _ in range(n): p.append(p[-1]*x)
    return p
FR = {n: of_arb(1/arb(n)) for n in range(2, 12)}
def field(K, y, t):
    Y, T = powers(y, 6), powers(t, 6); z = 0.*ones(y); e1 = z; e2 = z; uu = z; uv = z; vv = z; pp = z; f = (lambda n: FR[n]) if not K.f else (lambda n: 1./n)
    con = (lambda a, k: iv(np.float64(a))*iv(np.float64(k))) if not K.f else (lambda a, k: a*k)
    for (i, j), a in zip(E1, c[:n1]):
        n = 2*i+1+j; g = f(n+2); e1 = e1+Y[2*i+1]*T[j]*con(a, 1); uu = uu+Y[2*i]*T[j]*(con(a, 2*i+1)*g); pp = pp+Y[2*i]*T[j]*(con(a, 1)*g)
        if j: uv = uv+Y[2*i+1]*T[j-1]*(con(a, j)*g*.5)
    for (i, j), a in zip(E2, c[n1:]):
        n = 2*i+j; g = f(n+2); e2 = e2+Y[2*i]*T[j]*con(a, 1)
        if i: uv = uv+Y[2*i-1]*T[j]*(con(a, 2*i)*g*.5)
        if j: vv = vv+Y[2*i]*T[j-1]*(con(a, j)*g)
    T0 = (K.h-t)*.25; return uu+T0, uv, vv+T0, pp+T0, e1, e2, sq(y)+sq(t)-1.
def run(n0=48, depth=8):
    g1, g2 = np.linspace(0, 1, n0+1), np.linspace(-1, 1, 2*n0+1); c1, c2 = [q.ravel() for q in np.meshgrid((g1[1:]+g1[:-1])/2, (g2[1:]+g2[:-1])/2)]; r1 = np.full(len(c1), .5/n0); r2 = r1.copy(); tot = 0; al_, ac_ = fl(al), fl(al1c); worst = 9.
    for lev in range(depth+1):
        s1, s2 = r1*(1+1e-12)+1e-15, r2*(1+1e-12)+1e-15; F = lambda p, q: (lambda u: np.hypot(u[4], u[5]))(field(FLC, p, q)); u, w, v, p, e1, e2, o = field(FLC, c1, c2); ta = np.hypot(e1, e2); e = 1e-6
        tx, ty = (F(c1+e, c2)-F(c1-e, c2))/(2*e), (F(c1, c2+e)-F(c1, c2-e))/(2*e); ta = np.maximum(ta, np.abs(tx)*s1*1.001+np.abs(ty)*s2*1.001)+1e-6
        J1, J2 = variables(c1, s1, c2, s2); Q = field(IVC, J1, J2); L = lambda q: q.enc(s1, s2).lo; S = sq(Q[4])+sq(Q[5])
        aff = lambda ta: Jet(IV(dn(dn(ta-np.abs(tx)*s1*1.0001-np.abs(ty)*s2*1.0001)), up(up(ta+np.abs(tx)*s1*1.0001+np.abs(ty)*s2*1.0001))), iv(ta), iv(tx), iv(ty))
        for _ in range(4): low = L(sq(aff(ta))-S); ta = np.where(low < 0, ta+1.3*np.maximum(-low, 0)/np.maximum(2*ta, 1e-3)+1e-9, ta)
        k = L(sq(aff(ta))-S) < 0; ta = np.where(k, np.sqrt(np.maximum(-L(-S), 0))*1.000001+1e-9, ta); tx, ty = np.where(k, 0., tx), np.where(k, 0., ty); T = aff(ta)
        G = lambda b: np.minimum(np.minimum(u-ta+al_*b, v-ta-ac_*b)-0*b, ((u-ta+al_*b)*(v-ta-ac_*b)-w*w)/np.maximum(np.abs(u-ta+al_*b)+np.abs(v-ta-ac_*b), 1e-9)); bs = np.linspace(0, 1, 201); val = np.array([np.minimum(G(b), p-ta+al_*b) for b in bs]); be = bs[np.argmax(val, 0)]
        b = jet(iv(be)); X = Q[0]-T+b*al; Yy = Q[2]-T-b*al1c; D = X*Yy-sq(Q[1]); P = Q[3]-T+b*al; ok = (T.v.lo > 0) & (L(sq(T)-S) >= 0) & (L(X) > 0) & (L(Yy) > 0) & (L(D) > 0) & (L(P) > 0); worst = min(worst, float(L(D)[ok].min()) if ok.any() else 9); ok |= L(Q[6]) > 0
        tot += len(c1); f = ~ok
        if not f.any(): print("half disc VERIFIED: %d boxes, depth %d, smallest lower bound of det %.1e" % (tot, lev, worst)); return True
        h1, h2 = r1[f]/2, r2[f]/2; c1, c2 = np.concatenate([c1[f]+a*h1 for a in (1, 1, -1, -1)]), np.concatenate([c2[f]+a*h2 for a in (1, -1, 1, -1)]); r1, r2 = np.tile(h1, 4), np.tile(h2, 4)
    print("FAILED: %d boxes left" % len(c1), list(zip(c1[:5], c2[:5]))); return False
if __name__ == "__main__": print("ALL VERIFIED" if run() else "NOT COMPLETE")
