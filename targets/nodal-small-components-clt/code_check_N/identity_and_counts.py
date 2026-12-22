# Curated by Paata Ivanisvili
# Second check of Proposition N.
# (1) exact identity  <X_I> = -2(Ve^2+2VeVo-Vo^2) + Var(P^2+R^2) + 4(Ve-Vo)<R^2>  for every rotation invariant law of the form
#     (weight homogeneous of degree 2) x (event that depends on a/a0) x (Gaussian); X_I is the polynomial of the fourth derivative in T.
# (2) which way the sign goes: frozen sets with given (Ve,Vo): negative iff Vo < (1+sqrt2) Ve + O(1).
# (3) counts limited by length (<= 2 pi j + d) or enclosed area (<= pi j^2 + d): model law = Gaussian on an ellipsoidal cone sum c_k|a_k|^2 <= d a_0^2.
import numpy as np
from scipy.special import jv, jvp, jn_zeros
rng = np.random.default_rng(3); j = jn_zeros(0, 1)[0]; J1 = jv(1, j)
sg = lambda k: -1.0 if (k // 2) % 2 else 1.0


def XPR(a0, a, ks, na=24):
    """rotation averages of X, P^2+R^2, (P^2+R^2)^2, R^2"""
    ev = ks % 2 == 0; Ve, Vo = 1 + 2 * ev.sum(), 2 + 2 * (~ev).sum(); out = np.zeros((4, len(a0)))
    for q in range(na):
        c = 2 * (a * np.exp(2j * np.pi * ks * q / na)).real * np.array([sg(k) for k in ks])
        P2, R2 = (a0 + c[:, ev].sum(1)) ** 2, c[:, ~ev].sum(1) ** 2
        X = P2**2 - 6*Ve*P2 + 3*Ve**2 + R2**2 - 6*Vo*R2 + 3*Vo**2 + 2*(P2 - Ve)*(R2 - Vo)
        out += np.array([X, P2 + R2, (P2 + R2) ** 2, R2]) / na
    return out, Ve, Vo


def report(name, w, a0, a, ks):
    o, Ve, Vo = XPR(a0, a, ks); m = (o * w).sum(1) / w.sum(); err = np.sqrt((w**2 * (o[0] - m[0]) ** 2).sum()) / w.sum()
    Mk = (np.abs(a) ** 2 * w[:, None]).sum(0) / w.sum(); ev = ks % 2 == 0; ve, vo = 1 + 2 * (1 - Mk[ev]).sum(), 2 + 2 * (1 - Mk[~ev]).sum()
    ident = -2 * (Ve**2 + 2*Ve*Vo - Vo**2) + m[2] - m[1] ** 2 + 4 * (Ve - Vo) * m[3]
    print(f'{name}: <X>={m[0]:.2f}({err:.2f}), identity {ident:.2f}, <P^2+R^2>/V={m[1]/(Ve+Vo):.4f}; effective Ve={ve:.2f}, Vo={vo:.2f}, -2(Ve^2+2VeVo-Vo^2-Ve-Vo)={-2*(ve**2+2*ve*vo-vo**2-ve-vo):.1f}')


def gauss(n, m):
    return rng.standard_normal(n), (rng.standard_normal((n, m)) + 1j * rng.standard_normal((n, m))) / np.sqrt(2)


ks = np.arange(2, 8)
a0, a = gauss(1000000, len(ks)); u = np.abs(a) / np.abs(a0)[:, None]; W = np.abs(a0**2 - np.abs(a[:, 0]) ** 2) / 4      # weight of degree 2, as |det Hess|
report('(1) weight W, event max|u_k|<0.8 ', (u.max(1) < .8) * W, a0, a, ks)
report('(1) weight W, event with phases  ', ((np.abs(a[:, 0] ** 2 * a[:, 2].conj() + a[:, 1] * a[:, 3] * a[:, 0].conj()) / np.abs(a0) ** 3 < .3) & (u[:, 1] < 1)) * W, a0, a, ks)
# (1') Phi = 1: all critical points.  By quadrature (s = a0^2, t = |a_2|^2, X averaged over the phase): <X> = 24 b/nu.
#      Cammarota-Wigman (SPA 2017): Var N^c = l^2 log l /(27 pi^2) + O(l^2), and nu = 1/(2 sqrt3 pi); with Var = 576 b^2 l^2 log l this needs |<X>| = 2/3.
from scipy.integrate import dblquad
f = lambda g: dblquad(lambda t, x: 2 * np.exp(-x * x / 2) / np.sqrt(2 * np.pi) * np.exp(-t) * abs(x * x - t) / 4 * g(x * x, t), 0, 12, lambda x: 0, lambda x: x * x, epsabs=1e-12)[0] \
    + dblquad(lambda t, x: 2 * np.exp(-x * x / 2) / np.sqrt(2 * np.pi) * np.exp(-t) * abs(x * x - t) / 4 * g(x * x, t), 0, 12, lambda x: x * x, lambda x: x * x + 60, epsabs=1e-12)[0]
w1 = f(lambda s, t: 1.0); wx = f(lambda s, t: s * s + 12 * s * t + 6 * t * t - 22 * s - 44 * t + 51)
print(f"(1') all critical points: nu = {w1/np.pi:.8f} (exact {1/(2*np.sqrt(3)*np.pi):.8f}), <X> = 24 b/nu = {wx/w1:.8f}, 576 b^2 * 27 pi^2 = {576*(wx/24/np.pi)**2*27*np.pi**2:.8f} (theorem: 1)")
print('(2) exactly frozen modes, value of X: ' + ', '.join(f'(Ve,Vo)=({e},{o}): {-2*(e*e+2*e*o-o*o-e-o)}' for e, o in ((11, 6), (11, 12), (11, 26), (11, 28), (3, 12))))

# (3) direct sampling of the ellipsoidal model by exponential tilting is not needed for these d: plain rejection in blocks
def ellipsoid(name, ck, ds, ks, n=4000000, blocks=6):
    for d in ds:
        A0, A = [], []
        for _ in range(blocks):
            a0 = np.abs(rng.standard_normal(n)); r2 = np.full(n, d) * a0**2; keep = np.arange(n); E = np.zeros((n, len(ks)))
            for i in range(len(ks)):
                e = rng.exponential(size=len(keep)); r2 = r2[:len(keep)] - ck[i] * e; ok = r2 > 0; E[keep, i] = e; keep = keep[ok]; r2 = r2[ok]
            A0.append(a0[keep]); A.append(np.sqrt(E[keep]) * np.exp(2j * np.pi * rng.random((len(keep), len(ks)))))
        A0, A = np.concatenate(A0), np.concatenate(A)
        report(f'(3) {name}, d={d:.4f} ({len(A0)} samples)', A0**2, A0, A, ks)


ks = np.arange(2, 9); ka = jv(ks, j) / J1; de = jvp(ks, j) / jv(ks, j)
ellipsoid('length <= 2 pi j(1+e), e=0.05,0.02,0.005', 2 * np.pi * ka**2 * ((1 + ks**2) / j + 2 * de), [2 * np.pi * j * e for e in (0.05, 0.02, 0.005)], ks)
ellipsoid('area <= pi j^2(1+e),  e=0.05,0.02,0.005', 4 * np.pi * ka**2 * (1 + j * de), [np.pi * j * j * e for e in (0.05, 0.02, 0.005)], ks)
