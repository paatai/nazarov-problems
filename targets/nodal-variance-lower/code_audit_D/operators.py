# Curated by Paata Ivanisvili
# Audit: numerical checks of the operator estimates (Lemma 3.1, Lemma 5.3, Theorem F Steps 2-3).
import numpy as np
from math import e, pi, exp
rng = np.random.default_rng(2)
# --- Lemma 3.1: E L^2 = prod (1-sigma_i^2)^(-1/2) <= exp(5 ||B||_HS^2) for ||B||_op <= 1/8, sigma_i the eigenvalues of B+B*+B*B
worst = 0
for t in range(4000):
    n = rng.integers(1, 30); B = rng.normal(size=(n, n))*rng.random((n, 1))**3
    B *= .125*rng.random()**.3/np.linalg.norm(B, 2); s = np.linalg.eigvalsh(B+B.T+B.T@B); assert abs(s).max() < .3
    worst = max(worst, -.5*np.log1p(-s**2).sum()/(5*(B**2).sum()))
print(f"Lemma 3.1: largest log E L^2 / (5 ||B||_HS^2) = {worst:.4f} (must be <= 1)")
# --- Lemma 5.3: a = 1+0.5cos2t+0.3 sin4t, beta = 0.12*(...) ; HS norm of B = P beta P on the real space H, and sup_{|x|<=R} of the truncation errors
K = 2048; th = np.arange(K)*2*pi/K; a = 1+.5*np.cos(2*th)+.3*np.sin(4*th); beta = .12*np.cos(2*th+.7)*np.exp(.3*np.sin(4*th))/np.exp(.3)
k = np.fft.fftfreq(K, 1/K).astype(int)
def hs_real(M):                                    # orthonormal basis of H = {h(t+pi) = conj h(t)}: even k: (e_k+e_-k)/sqrt2, i(e_k-e_-k)/sqrt2; odd k: (e_k-e_-k)/sqrt2, i(e_k+e_-k)/sqrt2
    bc = np.fft.fft(beta)/K; tot = 0
    for j in range(0, M+1):
        for typ in ((0, 1) if j else (0,)):
            c = np.zeros(K, complex); s = 1 if j % 2 == 0 else -1
            if j == 0: c[0] = 1
            elif typ == 0: c[j] = 1/2**.5; c[-j] = s/2**.5
            else: c[j] = 1j/2**.5; c[-j] = -s*1j/2**.5
            h = np.fft.ifft(c)*K; assert abs(np.roll(h, -K//2)-h.conj()).max() < 1e-9
            g = np.fft.fft(beta*h)/K; g[abs(k) > M] = 0; tot += (abs(g)**2).sum()
    return tot
for R in (3, 6, 12, 24):
    M = int(np.ceil(3*R)); hs = hs_real(M); err = 0
    for r in np.linspace(0, R, 7):
        for al in (0, 1, 2):                       # derivatives of order <= 2 in the direction x_1
            c0 = np.sqrt(a)*np.exp(-1j*r*np.cos(th))*(-1j*np.cos(th))**al
            P = lambda f: np.fft.ifft(np.where(abs(k) <= M, np.fft.fft(f), 0))
            d = beta*c0-P(beta*P(c0)); err = max(err, np.sqrt((abs(d)**2).mean()))
    print(f"Lemma 5.3: R={R:3d} M={M:3d}: ||B||_HS^2 = {hs:.4f}, (2M+1) mean(beta^2) = {(2*M+1)*(beta**2).mean():.4f}, bound 9R sup^2 = {9*R*(beta**2).max():.4f}; sup error of F'-F_a' (L2, order<=2) = {err:.2e}, R^-4 = {R**-4.:.1e}")
# --- Theorem F, Steps 2-3 for the Bargmann-Fock field: g = exp(-|xi|^2/4), hat g = (1-|xi|^2/2) g.  Discrete Fourier transform on a torus of side Lx
def bump(t):                                       # smooth, 1 for t<=2, 0 for t>=3
    u = np.clip(t-2, 1e-12, 1-1e-12); A, Bb = np.exp(-1/u), np.exp(-1/(1-u)); return np.where(t <= 2, 1., np.where(t >= 3, 0., Bb/(A+Bb)))
for R in (8, 16, 32):
    n = 1024; Lx = 8.*R; dx = Lx/n; q = (np.arange(n)-n//2)*dx; xi = np.fft.fftfreq(n, dx)*2*pi; X, Y = np.meshgrid(q, q, indexing='ij'); XX, YY = np.meshgrid(xi, xi, indexing='ij')
    r2 = XX**2+YY**2; dxi = (2*pi/Lx)**2; nrm = lambda f: np.sqrt((abs(f)**2).sum()*dxi)
    g = np.exp(-r2/4); gh = (1-r2/2)*g; lam = 1+2/R; gl = np.exp(-r2/lam**2/4)/lam; phi = bump(np.hypot(X, Y)/R)
    # T_R: multiplication by phi(y/R) in physical space (centre of the torus = origin)
    sh = np.exp(-1j*(XX+YY)*(n//2)*dx); T = lambda f: np.fft.fft2(np.fft.ifft2(f*np.conj(sh))*phi)*sh
    for L in (3, 10, 30):
        EL = (g > 1/L) & (abs(gh) <= L) & (r2 <= L*L); aL = -np.divide(gh, g, out=np.zeros_like(g), where=EL); rL = nrm(np.where(EL, 0, gh)); m = 0
        for x0 in ((0., 0.), (R*1., 0.), (R*.6, R*.8)):
            ph = np.exp(-1j*(XX*x0[0]+YY*x0[1])); m = max(m, nrm((gl-g)*ph-2/R*T(aL*g*ph)))
        hs2 = 4*(2*pi)**-2*(phi**2).sum()*dx*dx/R**2*nrm(aL)**2
        print(f"Theorem F: R={R:2d} L={L:2d}: (R/2) sup_x ||h^lam_x-(1+B)h_x|| = {R/2*m:.4f}, r_L = {rL:.4f}, ||B||_HS^2 = {hs2:.1f}")
