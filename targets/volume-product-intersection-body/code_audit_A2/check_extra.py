"""(a) By-product H^1 stability: the smallest D(K)/||grad phi||^2 in the position E phi = 0, phi_2 = 0 (from check_nonsmooth.txt).
(b) Order of Corollary 2(i): polygonal meridians with facets of size s about the ball in R^3: D(K) and log(C2/C1) are both of the order s^2,
    so a bound linear in log(C2/C1) cannot be improved in order without smoothness; for smooth bodies D(K) ~ t^2, log(C2/C1) ~ t."""
import numpy as np
from check_cor2 import run
import check_nonsmooth as cn
from zonal import legendre_n
from scipy.special import roots_jacobi


def case_i(n, beta, lh, NA=1200, NT=2400):
    """log(max h A/min h A) for a polygonal meridian"""
    th, lr = cn.body(n, beta, lh)
    al = (np.arange(NA) + .5) / NA * np.pi / 2; tt = (np.arange(NT) + .5) / NT * np.pi / 2
    ws = np.sin(tt) ** (n - 3); ws /= ws.sum()
    ang = np.arccos(np.clip(np.sin(al)[:, None] * np.cos(tt), -1, 1)).ravel()
    k = np.clip(np.searchsorted(th, ang) - 1, 0, len(beta) - 1)
    a = np.log(np.exp((n - 1) * (lh[k] - np.log(np.cos(ang - beta[k])))).reshape(NA, NT) @ ws)
    j = np.clip(np.searchsorted(beta, al), 0, len(beta))
    psi = lr[j] + np.log(np.cos(al - th[j]))
    H = psi + a
    return H.max() - H.min()


if __name__ == "__main__":
    print("(b) balls of R^3 with polygonal meridian, equal facets of half size s")
    for M in (8, 16, 32, 64):
        beta = (np.arange(M) + .5) / M * np.pi / 2; s = np.pi / 4 / M; lh = np.zeros(M)
        P2 = legendre_n(3, 8)[2]
        be, l = cn.normalized(3, beta, lh, P2)
        q = cn.quantities(3, be, l, P2); o = case_i(3, be, l)
        print(f"   s={s:.4f}: D(K)/s^2 = {q['DK']/s**2:.4f}, log(C2/C1)/s^2 = {o/s**2:.4f}, D(IK)/D(K) = {q['DI']/q['DK']:.4f}")
    print("    smooth bodies log h = t P_4 (R^3)")
    for t in (.04, .02, .01, .005):
        r = run(3, {4: t})
        print(f"   t={t}: D(K)/t^2 = {r['D']/t**2:.4f}, log(C2/C1)/t: (i) {r['i']/3/t:.4f}, (ii) {r['ii']/3/t:.4f}")
