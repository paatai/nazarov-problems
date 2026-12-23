# Curated by Paata Ivanisvili
# Independent check (quadrature) of the identity l_m(Psi) = 0 for Psi(u) = mean over C_u of (d_u phi)^2, phi = P(F), F the Cartan cubic on S^{3m+1}.
# u in the plane of diagonal matrices, F(u) = s; the great subsphere u^perp is parametrized by the diagonal part and the three off-diagonal entries.
import numpy as np
from scipy.special import roots_jacobi
def setup(m, Q=34):
    y, wy = roots_jacobi(Q, 1.5*m-1, 1.5*m-1); wy = wy/wy.sum()
    def beta(a, b, n): x, w = roots_jacobi(n, b-1, a-1); return (1+x)/2, w/w.sum()
    b2, w2 = beta(m/2, m, Q*3//4); b3, w3 = beta(m/2, m/2, Q*3//4)
    if m == 1: rh, wr = np.array([-1., 1.]), np.array([.5, .5])
    else: rh, wr = roots_jacobi(Q//2, (m-3)/2, (m-3)/2); wr = wr/wr.sum()
    Y, B2, B3, R = np.meshgrid(y, b2, b3, rh, indexing='ij'); W = np.einsum('i,j,k,l->ijkl', wy, w2, w3, wr).ravel()
    Y, B2, B3, R = Y.ravel(), B2.ravel(), B3.ravel(), R.ravel(); S = 1-Y**2
    r2 = np.array([S*B2, S*(1-B2)*B3, S*(1-B2)*(1-B3)])/2
    return Y, r2, np.sqrt(r2[0]*r2[1]*r2[2])*R, W
c = 3*np.sqrt(6)
def dirs(t): return np.sqrt(2/3)*np.array([np.cos(t), np.cos(t-2*np.pi/3), np.cos(t+2*np.pi/3)])
def fields(data, s):
    Y, r2, prod, W = data; tau = np.arccos(s)/3; u = dirs(tau); e = dirs(tau+np.pi/2)
    F = Y**3*np.sin(3*tau)-c*Y*(e[0]*r2[0]+e[1]*r2[1]+e[2]*r2[2])+2*c*prod
    dF = c*(Y**2*(u*e*e).sum()-(u[0]*r2[0]+u[1]*r2[1]+u[2]*r2[2]))
    return F, dF, W
poly = lambda t: 1-0.7*t**2+2.0*t**4              # P' (even), so phi = P(F) is odd
for m in (1, 2, 4, 8):
    data = setup(m)
    # Psi is an even polynomial in s of degree 10: interpolate it exactly
    sv = np.cos(np.pi*(np.arange(6)+.5)/12); Psi = []; Mu = []
    for s in sv:
        F, dF, W = fields(data, s); q = poly(F)*dF; Psi.append((W*q*q).sum()); Mu.append((W*q).sum())
    co = np.linalg.solve(np.vander(sv**2, 6, increasing=True), np.array(Psi))
    l = [1.0]
    for k in range(5): l.append(l[-1]*(-m/2+k)/(0.5+k))
    print('m=%d  l_m(Psi)=%.2e   (l_m of the absolute values: %.2e)   l_m on 1, s^2, s^4, ...: %s' % (m, np.dot(l, co), np.dot(np.abs(l), np.abs(co)), ' '.join('%.4f' % x for x in l)))
