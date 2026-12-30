# Curated by Paata Ivanisvili
# Part C. (1) field of the half-line measure t_+^{beta/2} dt; (2) weighted half-sphere eigenvalues (d = 2) with a
# Dirichlet arc on the equator: lambda_2(E) >= lambda_2(empty) = 1+d-alpha, lambda_1(half circle) = a(a+d-alpha), a = alpha/2.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from mpmath import mp, mpf, quad, inf, sign

def halfline():
    mp.dps = 20
    for beta in (mpf('0.3'), mpf('0.5'), mpf('0.8')):
        k = lambda t: sign(t)*abs(t)**(-beta)
        def diff(t):
            g = lambda u: (k(t-u)+u**(-beta))*u**(beta/2)
            pts = [0, 1, 2, 10] if t > 0 else [0, 1, 10]
            # tail: substitute u = 1/v
            return quad(g, pts) + quad(lambda v: g(1/v)/v**2, [0, mpf(1)/100, mpf(1)/10])
        print("beta =", beta, " f(1)-f(0) =", mp.nstr(diff(mpf(1)), 8), "  f(-1)-f(0) =", mp.nstr(diff(mpf(-1)), 8))

def eig(alpha, frac, Ny=70, Nphi=128, nev=4):
    """d = 2, half sphere S^2_+, y = z^alpha; form alpha(1-z^2)u_y^2 + z^{2-2alpha}/(alpha(1-z^2)) u_phi^2, mass z^{2-2alpha}/alpha."""
    y = (np.linspace(0, 1, Ny+1))**2
    y = y/ y[-1]*(1-1e-6)
    gx, gw = np.polynomial.legendre.leggauss(12)
    K1 = np.zeros((Ny+1, Ny+1)); K2 = np.zeros_like(K1); M = np.zeros_like(K1)
    for i in range(Ny):
        a, b = y[i], y[i+1]; h = b-a
        # quadrature in t with y = a + h t^2 on the first element (integrable singularity), linear otherwise
        if i == 0:
            t = (gx+1)/2; q = a+h*t**8; w = gw/2*8*t**7*h
        else:
            q = a+h*(gx+1)/2; w = gw/2*h
        z = q**(1/alpha); W = z**(2-2*alpha)/alpha
        N = np.array([(b-q)/h, (q-a)/h]); dN = np.array([-1/h, 1/h])
        for r in range(2):
            for s in range(2):
                K1[i+r, i+s] += np.sum(w*alpha*(1-z**2))*dN[r]*dN[s]
                K2[i+r, i+s] += np.sum(w*W/(1-z**2)*N[r]*N[s])
                M[i+r, i+s] += np.sum(w*W*N[r]*N[s])
    hp = 2*np.pi/Nphi
    I = np.arange(Nphi); J = (I+1) % Nphi
    Mp = sp.coo_matrix((np.r_[np.full(Nphi, 2*hp/3), np.full(Nphi, hp/6), np.full(Nphi, hp/6)], (np.r_[I, I, J], np.r_[I, J, I]))).tocsr()
    Kp = sp.coo_matrix((np.r_[np.full(Nphi, 2/hp), np.full(Nphi, -1/hp), np.full(Nphi, -1/hp)], (np.r_[I, I, J], np.r_[I, J, I]))).tocsr()
    A = sp.kron(sp.csr_matrix(K1), Mp)+sp.kron(sp.csr_matrix(K2), Kp); B = sp.kron(sp.csr_matrix(M), Mp)
    ndir = int(round(frac*Nphi)) + (1 if 0 < frac < 1 else 0)
    keep = np.ones((Ny+1)*Nphi, bool); keep[:min(ndir, Nphi)] = False if ndir > 0 else True
    A = A.tocsr()[keep][:, keep].tocsc(); B = B.tocsr()[keep][:, keep].tocsc()
    lam = sla.eigsh(A, k=nev, M=B, sigma=-0.05, which='LM', return_eigenvectors=False)
    return np.sort(lam)

if __name__ == "__main__":
    halfline()
    d = 2
    for alpha in (1.2, 1.5, 1.8):
        print(f"alpha={alpha}: 1+d-alpha = {1+d-alpha:.4f}, (alpha/2)(alpha/2+d-alpha) = {alpha/2*(alpha/2+d-alpha):.4f}, 2 alpha = {2*alpha:.4f}")
        for frac in (0, 1/16, 1/8, 1/4, 1/2, 3/4, 1):
            print("   Dirichlet fraction %.4f:" % frac, np.round(eig(alpha, frac), 4))
