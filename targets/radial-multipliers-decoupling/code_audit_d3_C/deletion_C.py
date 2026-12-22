"""Curated by Paata Ivanisvili
Independent numerical test of the phase-space operator of Section 5 (formulas (5.2)-(5.6), Lemma 5.1(i), Lemma 5.2) in the plane.
The algebra of Section 5 does not depend on the dimension (J = 1/(rho <omega,theta>), d omega = J dw / A for d = 2); for d = 2 the loss of the
L^2 estimate without deletion is a power, so the test is severe.  Points: random walk along a light ray, P_n = (s n e_1 + W e_2, s n).
Checked: (1) V is an isometry (against the exact Bessel formula); (2) after deletion of the contested cells the squared norm is at most the
sum over the blocks; (3) h~ = m_P h + small error; (4) number of deleted caps per packet."""
import numpy as np
from scipy.special import j0
rng = np.random.default_rng(5)
H, A, step, N, B = 1024., 32., 4, 240, 60               # cube side, 1/cap, spacing, number of points, points per block
gap = 4                                                  # points dropped at the block ends ("bad" points of the random grid)
n = np.arange(N); keep = (n % B >= gap) & (n % B < B - gap); blk = n // B
W = np.cumsum(rng.normal(size=N)) * np.sqrt(step)
y = np.c_[step * n - H/2 + 0., W][keep]; r = (step * n - H/2 + 0.)[keep]; blk = blk[keep]; P = len(r)
bump = lambda x: np.where(np.abs(x) < 1, np.exp(1 - 1/np.maximum(1 - x**2, 1e-12)), 0.)
chi = lambda rho: bump((rho - 1) / .4)                   # rho-support (0.6, 1.4)
Nth = int(round(2*np.pi*A)); dth = 2*np.pi/Nth
eta0 = lambda x: bump(x / 1.6); nrm = lambda x: sum(eta0(x + k)**2 for k in range(-3, 4))
lam = lambda ph, k: np.where(np.abs(ph - k*dth) < 1.6*dth, eta0((ph - k*dth)/dth) / np.sqrt(np.maximum(nrm((ph - k*dth)/dth), 1e-300)), 0.)
hang = lambda ph: bump(ph / 1.7)                         # amplitude h(omega), ph = angle to the contact direction -e_1
# local grids: rho in [0,2), w in [-4,4); u-spacing 1/2 and 1/8, local window 64 x 32
M1, M2 = 128, 256; rho = np.arange(M1)*2/M1; w = (np.arange(M2) - M2//2)*8/M2
R, WW = np.meshgrid(rho, w, indexing="ij"); ok = (R > .5) & (np.abs(WW) < 3.5)
G1, G2 = 2*1300, 8*96                         # global u-grid
def packets(k):
    """(V g_P)_theta on the global grid for all P, theta = angle k*dth from -e_1; returns list of (block, i0, j0, window) and centres u"""
    a = k*dth; th = -np.array([np.cos(a), np.sin(a)]); tp = -np.array([-np.sin(a), np.cos(a)])
    s = np.where(ok, WW/(A*np.where(ok, R, 1)), 0.); c = np.sqrt(1 - s**2); ph = a + np.arcsin(s)
    J = np.where(ok, 1/(np.where(ok, R, 1)*c), 0.)
    v0 = np.sqrt(J)*lam(ph, k)*chi(R)*hang(ph)
    out, U = [], []
    for p in range(P):
        u = np.array([r[p] + y[p] @ th, (y[p] @ tp)/A]); U.append(u)
        q = R*(y[p] @ th)*(c - 1)
        i0, j0 = int(np.floor(2*u[0])), int(np.floor(8*u[1])); fr = u - np.array([i0/2, j0/8])
        v = v0*np.exp(-2j*np.pi*(q + R*fr[0] + WW*fr[1]))
        # inverse transform at u = (i/2, j/8), i in [-64,64), j in [-128,128)
        f = np.fft.ifft2(np.fft.ifftshift(v, axes=1))*(2*8)      # int v e(<z,u>) dz with dz = (2/M1)(8/M2)
        out.append((blk[p], i0, j0, np.fft.fftshift(f)/np.sqrt(A)))
    return out, np.array(U), (R, WW, ph, J, v0, c)
def fejer(width, m=6):                                    # nonnegative kernel, transform supported in |.| <= 1/width in each variable
    x1 = np.arange(-G1//2, G1//2)/2.; x2 = np.arange(-G2//2, G2//2)/8.; a = 2/(m*width)
    k1, k2 = np.sinc(a*x1)**m, np.sinc(a*x2)**m
    return np.fft.fft(np.fft.ifftshift(k1/k1.sum())), np.fft.fft(np.fft.ifftshift(k2/k2.sum()))
K, tile = 0.5, 4.                                         # smoothing scale and tile side (K^2 in the text; any tile >> K will do)
F1, F2 = fejer(K)
tot = dl = dlb = blocks = 0.; lost = np.zeros(P); caps = 0; errs = []; allsq = 0.
ks = [k for k in range(-60, 61) if abs(k)*dth < 1.7 + 2*dth]
for k in ks:
    pk, U, geo = packets(k)
    S = {}
    for b, i0, j0, f in pk:
        arr = S.setdefault(b, np.zeros((G1, G2), complex)); ii = i0 - 64 + G1//2; jj = j0 - 128 + G2//2
        arr[ii:ii+128, jj:jj+256] += f
    full = sum(S.values()); cell = 1/16.
    tot += (np.abs(full)**2).sum()*cell; blocks += sum((np.abs(a)**2).sum() for a in S.values())*cell
    # contested tiles: the 5-fold tile contains points of two blocks; delete the 3-fold tile
    t1, t2 = np.floor(U/tile).T.astype(int); Om = np.zeros((G1, G2)); seen = {}
    for p in range(P):
        for d1 in range(-2, 3):
            for d2 in range(-2, 3): seen.setdefault((t1[p]+d1, t2[p]+d2), set()).add(blk[p])
    for (i, j), bs in seen.items():
        if len(bs) > 1:
            Om[max(0, int(2*tile*(i-1)) + G1//2):max(0, int(2*tile*(i+2)) + G1//2), max(0, int(8*tile*(j-1)) + G2//2):max(0, int(8*tile*(j+2)) + G2//2)] = 1
    cth = 1 - np.fft.ifft2(np.fft.fft2(Om)*F1[:, None]*F2[None, :]).real
    dl += ((cth*np.abs(full))**2).sum()*cell; dlb += sum(((cth*np.abs(a))**2).sum() for a in S.values())*cell
    iu = (2*U[:, 0] + G1//2).astype(int); ju = (8*U[:, 1] + G2//2).astype(int); cu = cth[iu, ju]
    amp = hang(k*dth) > 1e-3; caps += amp; lost += amp*(1 - cu)
    if k in (-40, -20, 0, 20, 40):                          # Lemma 5.1(i) for one packet: |c(u_P+.) f - c(u_P) f| in L^1 bounds the error of h~
        for p in (P//3, 2*P//3):
            b, i0, j0, f = pk[p]; ii = i0 - 64 + G1//2; jj = j0 - 128 + G2//2
            errs.append((k, float(cu[p]), float((np.abs(cth[ii:ii+128, jj:jj+256] - cu[p])*np.abs(f)).sum()*cell*np.sqrt(A))))
# exact squared norm of sum g_P (d = 2, amplitude chi(rho) h(omega)): quadrature in rho and angle
def exact(idx):
    rh = np.linspace(.6, 1.4, 1001)[1:-1]; an = np.linspace(-1.7, 1.7, 8001)[1:-1]; tot = 0.
    e1 = -np.cos(an); e2 = -np.sin(an); X = r[idx][:, None] + y[idx, 0][:, None]*e1 + y[idx, 1][:, None]*e2
    for rr in rh: tot += (np.abs(np.exp(-2j*np.pi*rr*X).sum(0))**2*hang(an)**2).sum()*chi(rr)**2
    return tot*(rh[1]-rh[0])*(an[1]-an[0])
ex = exact(np.arange(P)); one = exact(np.arange(1))
print(f"points {P}, blocks {blk.max()+1}, caps {caps}; squared norm of one packet {one:.5f}")
print(f"||sum g_P||^2: phase space {tot:.4f}, direct quadrature {ex:.4f}  (isometry, relative difference {abs(tot-ex)/ex:.1e})")
print(f"per packet:  no deletion {tot/P/one:.3f}   sum over blocks {blocks/P/one:.3f}   after deletion {dl/P/one:.3f}")
print(f"ratio  (after deletion)/(sum over blocks) = {dl/blocks:.4f}   (Lemma 5.2: at most 1 + small)")
print(f"cross terms between blocks, relative to the sum over the blocks: before deletion {(tot-blocks)/blocks:+.4f}, after deletion {(dl-dlb)/dlb:+.1e}")
print(f"mean number of deleted caps per packet {lost.mean():.2f} of {caps}")
print("Lemma 5.1(i): (cap, c(u_P), bound for |h~ - m_P h|):", [(a, round(b, 3), round(c, 3)) for a, b, c in errs])
