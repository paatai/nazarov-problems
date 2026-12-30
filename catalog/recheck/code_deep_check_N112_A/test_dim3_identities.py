# Curated by Paata Ivanisvili
# Deep check N112 (reader A): floating-point test of the identities and inequalities of Sections 7-10 (n = 3) on a non-ellipsoidal smooth body
#   h(u) = |Q1^{1/2}u| + |Q2^{1/2}u|  (Minkowski sum of two ellipsoids, no common axes).  Usage: python3 test_dim3_identities.py
import numpy as np
rng = np.random.default_rng(3)
def rot(): 
    q, r = np.linalg.qr(rng.standard_normal((3, 3))); return q
U1, U2 = rot(), rot(); Q1 = U1 @ np.diag([.30, .42, .55])**2 @ U1.T; Q2 = U2 @ np.diag([.7, .45, .4])**2 @ U2.T
def H(p):  # value, gradient (R^3), Hessian (R^3) of the 1-homogeneous extension
    v = 0; g = 0; HH = 0
    for Q in (Q1, Q2):
        Qp = p @ Q; r = np.sqrt((Qp*p).sum(1)); v = v+r; g = g+Qp/r[:, None]
        HH = HH+Q[None]/r[:, None, None]-np.einsum('ni,nj->nij', Qp, Qp)/r[:, None, None]**3
    return v, g, HH
def sphere(n):
    t, w = np.polynomial.legendre.leggauss(n); ph = 2*np.pi*np.arange(2*n)/(2*n); T, P = np.meshgrid(t, ph, indexing='ij'); s = np.sqrt(1-T**2)
    return np.stack([s*np.cos(P), s*np.sin(P), T], -1).reshape(-1, 3), np.repeat(w/2, 2*n)/(2*n)
def rho_of(u):  # radial function and the normal at the point rho(u)u : maximize  u.phi/h(phi)
    ph = u.copy()
    for _ in range(200):   # solve grad H(phi) parallel to u, fixed point with Newton on F(phi)=gradH(phi)-R u, R=u.gradH
        v, g, HH = H(ph); R = (g*u).sum(1); res = g-R[:, None]*u
        # move phi in its tangent plane: solve HH dphi = -res (HH has kernel phi)
        A = HH+np.einsum('ni,nj->nij', ph, ph); 
        # res must be corrected for change of R: solve in the plane orthogonal to u
        M = A-np.einsum('ni,nj->nij', u, np.einsum('nij,nj->ni', A, u)); M = M+np.einsum('ni,nj->nij', u, u)
        d = np.linalg.solve(M, -res[..., None])[..., 0]; ph = ph+d; ph /= np.linalg.norm(ph, axis=1)[:, None]
        if np.abs(res).max() < 1e-13: break
    v, g, HH = H(ph); return np.linalg.norm(g, axis=1), ph
u, w = sphere(60); av = lambda f: (w*f).sum()
h, g, HH = H(u); b = g-h[:, None]*u; proj = np.eye(3)[None]-np.einsum('ni,nj->nij', u, u)
Ah = HH  # on the tangent plane A_h = Hessian of the extension
trA = np.trace(Ah, axis1=1, axis2=2); detA = .5*(trA**2-np.einsum('nij,nji->n', Ah, Ah)); cofA = trA[:, None, None]*proj-Ah
rho, nrm = rho_of(u); x = 1/rho; vn, gn, HHn = H(nrm)
# support function x of the polar: boundary point of K° in the direction ... gradient of the extension of x at u is nrm/h(nrm)
gx = nrm/vn[:, None]; a = gx-x[:, None]*u; print('check gauge gradient: |g_x.u-x| max', np.abs((gx*u).sum(1)-x).max())
# A_x from the formula A_{F'} = inverse of dT ... : numerically by the inverse relation: A_x(u) with F'=x at u, theta=nrm, R=rho:  M A M  relations -> build in frames
def Ax():
    R = np.linalg.norm(gn, axis=1); hh = vn; v = gn-hh[:, None]*nrm; av_ = np.linalg.norm(v, axis=1); e1 = v/av_[:, None]; e2 = np.cross(nrm, e1); e1p = (-av_[:, None]*nrm+hh[:, None]*e1)/R[:, None]
    A2 = np.empty((len(u), 2, 2)); E = [e1, e2]
    for i in range(2):
        for j in range(2): A2[:, i, j] = np.einsum('ni,nij,nj->n', E[i], HHn, E[j])
    Mi = np.zeros_like(A2); Mi[:, 0, 0] = R/hh; Mi[:, 1, 1] = 1
    Ap = (R/hh)[:, None, None]*Mi @ np.linalg.inv(A2) @ Mi; Ep = [e1p, e2]
    return sum(Ap[:, i, j][:, None, None]*np.einsum('ni,nj->nij', Ep[i], Ep[j]) for i in range(2) for j in range(2))
A_x = Ax(); trx = np.trace(A_x, axis1=1, axis2=2); detx = .5*(trx**2-np.einsum('nij,nji->n', A_x, A_x)); cofx = trx[:, None, None]*proj-A_x
qf = lambda M, p, q: np.einsum('ni,nij,nj->n', p, M, q); y = 1/h; q = -b/h[:, None]**2
n2 = lambda p: (p*p).sum(1); err = {}
# trace test: <psi tr A> = <psi(Lap F+2F)>, check A_x by <tr A_x> = 2<x>
err['<trA_x>-2<x>'] = av(trx)-2*av(x); err['<trA_h>-2<h>'] = av(trA)-2*av(h)
def grad_rho(): return -rho[:, None]**2*a
gr = n2(grad_rho())
err['area (h,rho)'] = av(h**2-rho**2)-(.5*av(n2(b))+av(gr/(1+np.sqrt(1+gr/rho**2))))
err['area (x,y)'] = av(x**2-y**2)-(.5*av(n2(a))+av(n2(q)/(1+np.sqrt(1+n2(q)/y**2))))
def divtests(F, v, A, name):
    w2 = n2(v); R = np.sqrt(F**2+w2); tr = np.trace(A, axis1=1, axis2=2); cof = tr[:, None, None]*proj-A; det = .5*(tr**2-np.einsum('nij,nji->n', A, A)); S, P, D = det, qf(cof, v, v), qf(A, v, v)
    phi = F**3*R**2+np.sin(F*R); p1 = 3*F**2*R**2+R*np.cos(F*R); p2 = 2*F**3*R+F*np.cos(F*R)
    err['div1 '+name] = av((2*F**2-w2)*phi-F*w2*p1)-av((2*phi+w2*p2/R)*S+p1*P+F*p2/R*D)
    err['div2 '+name] = av(4*F*w2*phi-w2**2*p1)-av(phi*P+(3*phi+w2*p2/R)*D); return S, P, D, R
Sh, Ph, Dh, Rh = divtests(h, b, Ah, 'h'); Sx, Px, Dx, Rx = divtests(x, a, A_x, 'x')
phi = lambda F, R: np.exp(F)*R**2
err['swap P_x'] = av(phi(x, Rx)*Px)-av(phi(1/Rh, 1/h)*Dh/(h**2*Rh**4)); err['swap D_x'] = av(phi(x, Rx)*Dx)-av(phi(1/Rh, 1/h)*Ph/(h**4*Rh**2))
err['Schange'] = av(phi(h, Rh)*Sh)-av(Rx/x**3*phi(1/Rx, 1/x))
PP, P2, Q, Q2, D1 = av(Px), av(Px/x**2), av(Ph), av(Ph/h**2), av(Dh); al, be = av(x*n2(a)), av(h*n2(b))
err['P'] = PP-2*av(x**3-y**3-x*n2(a)); err['P2'] = P2-2*av(y-x+h*n2(q)); err['Q'] = Q-2*av(h**3-rho**3-h*n2(b)); err['Q2'] = Q2-2*av(rho-h+rho**3*n2(a)); err['D1'] = D1-(4*be-Q)/3
for k, v in err.items(): print('%-18s %.2e' % (k, v))
L, Hm = min(h.min(), rho.min()), max(h.max(), rho.max()); print('L=%.4f H=%.4f' % (L, Hm))
print('pressureineq:', L**2*PP <= P2 <= Hm**2*PP, Q/Hm**2 <= Q2 <= Q/L**2, L**4*P2 <= D1 <= Hm**4*P2, ' P=%.4g P2=%.4g Q=%.4g Q2=%.4g D1=%.4g' % (PP, P2, Q, Q2, D1))
ab = (a*b).sum(1); A1, B1, I1, J1 = av(h*n2(a)), av(x*n2(b)), av(x*ab), av(h*ab)
i_d, i_k, j_d, j_k = av(qf(A_x, a, b)), av(qf(cofx, a, b)), av(qf(Ah, a, b)), av(qf(cofA, a, b))
print('Gram identities: %.1e %.1e %.1e %.1e' % (av(qf(Ah, a, a))-(A1+3*I1-2*i_d-i_k), av(qf(cofA, a, a))-(A1-I1+i_k), av(qf(A_x, b, b))-(B1+3*J1-2*j_d-j_k), av(qf(cofx, b, b))-(B1-J1+j_k)))
L1 = 2*av(x*h**2-rho-rho**3*n2(a))-B1-J1; L2 = 2*av(h*x**2-y-h*n2(q))-A1-I1
print('mixed: L1>=j_k %s (%.4g>=%.4g)  L2>=i_k %s (%.4g>=%.4g)' % (L1 >= j_k, L1, j_k, L2 >= i_k, L2, i_k))
worst = np.inf; cnt = 0
for _ in range(400000):
    s, t, u_, v, e, f, g_, k = rng.exponential(size=8)**2; d1, d2 = rng.exponential(size=2)*rng.integers(0, 2, 2)
    if s*t < e*e or 4*u_*v < (e-g_+d2)**2 or 4*e*f < 4*t*t or 4*g_*k < (t-v+d1)**2: continue
    cnt += 1; val = s*(4*al-PP)/3+t*(B1+3*J1)+u_*PP+v*(B1-J1)+e*(A1+3*I1)+f*D1+g_*(A1-I1)+k*Q+d1*L1+d2*L2; worst = min(worst, val/(s+t+u_+v+e+f+g_+k+d1+d2))
print('gram3: %d admissible random weights, smallest normalized value %.3e (must be >=0)' % (cnt, worst))
# Lemma 10.1 (areagain) with z=c/h
m1 = L/Hm; bs = .096 if m1 <= 5/6 else .09; bst = .71*(1-m1)/(1+m1); T = np.linspace(m1, 1, 2001)
cond = ((1-T)/(1+T)+bs*(4*T*(T-m1)-(4*m1-3*T)*(1-T**2)/T)).max() <= bst and m1/(1+m1)**2 > bs
dz = n2(b)/h**4; print('Lemma 10.1: hypothesis %s, ratio 2<|q|^2/D>/<|q|^2> = %.5f >= 1-beta* = %.5f' % (cond, 2*av(dz/(1+np.sqrt(1+n2(b)/h**2)))/av(dz), 1-bst))
# contact inequality and Lemma 9.1 for x (harmonic energies up to degree 24)
print('contact: min(grad x.grad y - y(x-y)) = %.2e' % ((a*q).sum(1)-y*(x-y)).min(), ' max of L^2(|grad x|^2+x^2)-1 = %.1e (grid minimum L, true value 0)' % (L**2*(n2(a)+x**2)-1).max())
from numpy.polynomial import legendre as Lg
Nmax = 24
# exact energies through full matrix in blocks
def energies(f):
    out = np.zeros(Nmax+1)
    for s in range(0, len(u), 900):
        C = u[s:s+900] @ u.T; Pm, Pc = np.ones_like(C), C.copy()
        for j in range(Nmax+1):
            cur = Pm if j == 0 else Pc if j == 1 else ((2*j-1)*C*Pc-(j-1)*Pm)/j
            if j >= 2: Pm, Pc = Pc, cur
            out[j] += (w[s:s+900]*f[s:s+900]*(cur @ (w*f))).sum()*(2*j+1)
    return out
E = energies(x); ts, tw = np.polynomial.legendre.leggauss(80)
def Lop(c):
    p = Lg.Legendre(c); d1_, d2_ = p.deriv(1), p.deriv(2); return p-Lg.Legendre([0, 1])*d1_+(1-Lg.Legendre([0, 1])**2)*d2_
for d in (-.9, -.3, 0., .4, .8):
    W = (1-ts**2)**2*(sum(np.cos(i*np.arccos(ts))*np.cos(i*np.arccos(d)) for i in range(1, 9))*2+1)**2; m = []
    for j in range(Nmax+1):
        cj = np.zeros(j+1); cj[j] = 1; p = Lop(Lop(cj).coef if hasattr(Lop(cj), 'coef') else cj); m.append((tw*W*p(ts)).sum()/(tw*W).sum())
    print('Lemma 9.1, kernel centred at %.1f: sum m_j |Pi_j x|^2 = %.6f (>=0), m_0=%.6f' % (d, np.dot(m, E), m[0]))
