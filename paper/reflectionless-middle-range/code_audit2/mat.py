# Curated by Paata Ivanisvili
# Own evaluation of the 4x4 matrix of the pointwise criterion (paper audit 2 of reflectionless-middle-range).
# Variables (D, W_t, W, c), D = W_r - n0 W/r, basis e_r = P/r and e_t; every power is differentiated by its logarithmic derivative.
# Input: position of p by (r, om) about x = (1,0) (mode 'x'), or by (R, om) about 0 (mode 'o').
import os; CERT = os.environ.get('CERT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', 'cert_S_1333_1400.txt'))
import numpy as np
SP, L, MM = 2.59, 0.11, 1.54
def load(f=None):
    T = {'H': [], 'A': [], 'B': [], 'C': []}
    for l in open(f or CERT).read().split('\n')[3:]:
        w = l.split()
        if len(w) == 11: T[w[0]].append([int(v) for v in w[1:]])
    return {k: np.array(v, float) for k, v in T.items()}
T = load()
def geom(mode, a, om):
    c, si = np.cos(om), np.sin(om)
    if mode == 'x':                         # P = r(c, si)
        r = a; E = 2*r*c+r*r; R2 = 1+E; R = np.sqrt(R2); Pp = r*r+r*c; pr, pt = r+c, -si; lR = .5*np.log1p(E)
    else:                                   # p = R(c, si)
        R = a; R2 = R*R; E = R2-1; r2 = 1-2*R*c+R2; r = np.sqrt(r2); Pp = R2-R*c; pr, pt = Pp/r, -R*si/r; lR = np.log(R)
    return r, R, R2, E, Pp, pr, pt, lR
def matrix(s, mode, a, om):
    """arrays s, a, om of the same length; returns matrices (n,4,4)"""
    r, R, R2, E, Pp, pr, pt, lR = geom(mode, a, om); n = len(r); n0 = 1-(SP-s)/2; N = SP+1; G = (1+R2)/2; lr, lG = np.log(r), np.log(G); d = s-1.4
    def add(tab, h0=False):
        """sum of c f X: returns the coefficients of P and p, the divergence, and for scalars the value and the gradient coefficients"""
        cP = np.zeros(n); cp = np.zeros(n); dv = np.zeros(n); val = np.zeros(n); gP = np.zeros(n); gp = np.zeros(n)
        for q, l0, l1, j0, j1, g0, g1, k, c0, c1 in tab:
            la = (l0+l1*d)/1000; mu = (j0+j1*d)/1000; nu = (g0+g1*d)/2000; co = (c0+c1*(s-1.3665)/.0335)*1e-9
            if h0: mu = -la-mu-2*nu+L-s-1             # H_0(p) = |p|^(l-s-1) H(p/|p|^2)
            b = co*np.exp(la*lr+mu*lR+nu*lG); k = int(k); f = b*E**k; aP = la*f/r**2; ap = f*(mu/R2+nu/G)+(2*k*b*E**(k-1) if k else 0)   # grad f = aP P + ap p
            val += f; gP += aP; gp += ap
            if q == 1: cP += f; dv += N*f+aP*r*r+ap*Pp
            else: cp += f; dv += N*f+aP*Pp+ap*R2
        return cP, cp, dv, val, gP, gp
    H, HP, Hp = add(T['H'])[3:]; _, H0P, H0p = add(T['H'], True)[3:]
    aP, ap, da = add(T['A'])[:3]; bP, bp, db = add(T['B'])[:3]; dc = add(T['C'])[2]
    rs = np.exp(-(s+1)*lr); Rl1 = np.expm1(L*lR)
    JP = -(s+1)*n0*Rl1*rs/r**2+H0P; Jp = n0*L*np.exp((L-2)*lR)*rs+H0p                          # grad(h_0 - n0 r^(-s-1))
    q1 = np.sqrt(1+r*r); chi = 1/q1; ch1 = -r/q1**3; beta = ch1+n0*r/(q1*(1+q1))
    vr = lambda xP, xp: xP*r+xp*pr
    Hr, Ht, Jr, Jt = vr(HP, Hp), Hp*pt, vr(JP, Jp), Jp*pt; Ar, At, Br, Bt = vr(aP, ap), ap*pt, vr(bP, bp), bp*pt
    M = np.zeros((n, 4, 4)); k = n0/r; a0 = (s+1)*rs
    # first in (W_r, W_t, W, c) without the square (D + c beta)^2
    B = np.zeros((n, 4, 4)); B[:, 0, 0] = H; B[:, 1, 1] = H; B[:, 2, 2] = da
    B[:, 0, 2] = Hr/2+Ar; B[:, 1, 2] = Ht/2+At; B[:, 0, 3] = H*ch1+chi*Hr/2-Jr/2+Br; B[:, 1, 3] = chi*Ht/2-Jt/2+Bt
    B[:, 2, 3] = Hr*ch1/2+db; B[:, 3, 3] = H*ch1**2+chi*Hr*ch1-Jr*ch1+dc
    for i in range(4):
        for j in range(i): B[:, i, j] = B[:, j, i]
    S = np.zeros((n, 4, 4)); S[:, 0, 0] = 1; S[:, 1, 1] = 1; S[:, 2, 2] = 1; S[:, 3, 3] = 1; S[:, 0, 2] = k   # W_r = D + n0 W/r
    M = np.einsum('nji,njk,nkl->nil', S, B, S); M[:, 0, 0] += a0; M[:, 0, 3] += a0*beta; M[:, 3, 0] += a0*beta; M[:, 3, 3] += a0*beta**2
    return M, H
def normal(M):
    d = np.sqrt(np.abs(np.einsum('nii->ni', M))); X = M/d[:, :, None]/d[:, None, :]; bad = (np.einsum('nii->ni', M) <= 0).any(1)
    e = np.linalg.eigvalsh(X)[:, 0]; e[bad] = -1; return e
if __name__ == '__main__':
    s = np.array([1.4, 1.35, 1.333]); M, H = matrix(s, 'o', np.array([.7, 2., .3]), np.array([1., 2., .4])); print(H); print(normal(M)); print(M[0])
    print('terms', {k: len(v) for k, v in T.items()})
