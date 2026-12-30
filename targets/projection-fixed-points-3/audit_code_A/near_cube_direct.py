# Curated by Paata Ivanisvili
# Direct test of the sign in Theorem C(ii), d = 3, WITHOUT the identity: A(N) = h(a_1) - h(X_1) is computed from the
# one-point densities only,  X_1 ~ f h_{Pi L}/(3|L|),  a_1 ~ f_L h_L/(3|L|),  L = Z(N).
# N = sum_i w_i (image of |z| gamma_i(dz)) with z = e_i + xi, xi centred Gaussian with standard deviations s[i][k], k != i.
# Then h_L (folded normals) and f_L (Gaussians restricted to lines) are explicit; no small-scale quadrature is needed.
import sys
import numpy as np
from scipy.special import erf

rng = np.random.default_rng(4)
SQ = np.sqrt(2 / np.pi)
OTH = [[1, 2], [0, 2], [0, 1]]


def folded(m, s):
    s = np.maximum(s, 1e-300)
    return s * SQ * np.exp(-m**2 / (2 * s**2)) + m * erf(m / (s * np.sqrt(2)))


def k_L(v, s, w):                       # homogeneous of degree 1
    out = 0
    for i in range(3):
        a, b = OTH[i]
        out = out + 0.5 * w[i] * folded(v[..., i], np.sqrt((v[..., a] * s[i][a])**2 + (v[..., b] * s[i][b])**2))
    return out


def log_f(x, s, w):                     # density of N at unit vectors x
    t = []
    for i in range(3):
        a, b = OTH[i]
        xi = np.where(np.abs(x[:, i]) < 1e-12, 1e-12, x[:, i])
        q = -0.5 * ((x[:, a] / xi / s[i][a])**2 + (x[:, b] / xi / s[i][b])**2)
        t.append(np.log(0.5 * w[i] / (2 * np.pi * s[i][a] * s[i][b])) + q - 4 * np.log(np.abs(xi)))
    return np.logaddexp(np.logaddexp(t[0], t[1]), t[2])


def log_g(a, s, w):                     # curvature density of L at unit vectors a
    n = len(a)
    S = np.zeros((3, n, 3, 3))
    lr = np.zeros((3, n))
    for i in range(3):
        p, q = OTH[i]
        al = np.zeros((n, 3)); al[:, p] = a[:, p]; al[:, q] = a[:, q]
        sd = np.zeros(3); sd[p], sd[q] = s[i][p]**2, s[i][q]**2
        su2 = np.maximum((al**2 * sd).sum(1), 1e-300)
        lr[i] = np.log(w[i]) - 0.5 * np.log(2 * np.pi * su2) - a[:, i]**2 / (2 * su2)
        Sa = al * sd
        z = -Sa * (a[:, i] / su2)[:, None]
        z[:, i] = 1.0
        # conditional covariance on the line: rank one, direction tau perpendicular to alpha, variance s_p^2 s_q^2 |alpha|^2/su2
        tau = np.zeros((n, 3)); tau[:, p] = -a[:, q]; tau[:, q] = a[:, p]
        var = sd[p] * sd[q] / su2
        S[i] = z[:, :, None] * z[:, None, :] + var[:, None, None] * tau[:, :, None] * tau[:, None, :]
        # store vectors for an exact second symmetric function
        if i == 0:
            vec = []
        vec += [(i, z), (i, np.sqrt(var)[:, None] * tau)]
    # e_2 of sum_j c_j v_j v_j^T = sum_{j<l} c_j c_l |v_j x v_l|^2
    out = np.full(n, -np.inf)
    for j in range(6):
        for l in range(j + 1, 6):
            i1, v1 = vec[j]; i2, v2 = vec[l]
            c = np.linalg.norm(np.cross(v1, v2), axis=1)
            with np.errstate(divide='ignore'):
                out = np.logaddexp(out, lr[i1] + lr[i2] + 2 * np.log(c))
    return out


def A_of(s, w, M=40000, NX=400, NQ=1500):
    comb = np.array([(i, j, k) for i in range(3) for j in range(3) for k in range(3)])
    p = np.array([3.0 if len(set(c)) == 3 else (1.0 if len(set(c)) == 2 else 0.3) for c in comb])
    p /= p.sum()
    c = comb[rng.choice(27, size=M, p=p)]
    pw = p[(c * [9, 3, 1]).sum(1)]
    z = rng.normal(size=(M, 3, 3)) * s[c]
    z[np.arange(M)[:, None], np.arange(3)[None, :], c] = 1.0
    det = np.abs(np.einsum('ij,ij->i', np.cross(z[:, 0], z[:, 1]), z[:, 2]))
    wt = det * w[c].prod(1) / pw
    lead = np.log(w.prod() / w)
    tot = np.zeros(M)
    for v in range(3):
        x = z[:, v] / np.linalg.norm(z[:, v], axis=1, keepdims=True)
        a = np.cross(z[:, (v + 1) % 3], z[:, (v + 2) % 3])
        a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-300)
        # lead: value of log h_{Pi L} at the axis of the cap; it is split off to reduce the variance
        tot += (log_f(x, s, w) + lead[c[:, v]] - log_g(a, s, w) - np.log(k_L(a, s, w))) / 3
    main = (wt * tot).sum() / wt.sum()
    e1 = np.sqrt((wt**2 * (tot - main)**2).sum()) / wt.sum()
    # E log h_{Pi L}(X_1),  h_{Pi L}(X) = sum_i w_i E k_L(X x z_i)
    sel = rng.choice(M, NX, p=wt / wt.sum())
    x = z[sel, 0] / np.linalg.norm(z[sel, 0], axis=1, keepdims=True)
    H = np.zeros(NX)
    for i in range(3):
        y = rng.normal(size=(NQ, 3)) * s[i]
        y[:, i] = 1.0
        for r in range(0, NX, 100):
            H[r:r + 100] += w[i] * k_L(np.cross(x[r:r + 100, None, :], y[None, :, :]), s, w).mean(1)
    lh = np.log(H) - lead[c[sel, 0]]
    Adev = sum(w[i] * SQ * (s[i][OTH[i][0]] + s[i][OTH[i][1]]) for i in range(3))
    return main + lh.mean(), np.hypot(e1, lh.std() / np.sqrt(NX)), Adev


def S(s12, s13, s21, s23, s31, s32):
    return np.array([[0, s12, s13], [s21, 0, s23], [s31, s32, 0]], float)


if __name__ == "__main__":
    one = np.ones(3)
    fam = {
        'isotropic, all eps': lambda e: S(e, e, e, e, e, e),
        'spread in plane e1,e2, heights eps^2': lambda e: S(e, e**2, e, e**2, e**2, e**2),
        'only xi_2 in cap 1 is eps, rest eps^3': lambda e: S(e, e**3, e**3, e**3, e**3, e**3),
        'heights matched: s13=e^3.5, s23=e^3, cap 3 e^3.5,e^4': lambda e: S(e, e**3.5, e**3, e**3, e**3.5, e**4),
        'six different speeds': lambda e: S(e, e**1.5, e**2, e**2.5, e**1.2, e**3),
    }
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    for name, fn in list(fam.items())[first:]:
        for w in (one, np.array([1.0, 0.4, 2.0])):
            row = []
            for e in (0.1, 0.03, 0.01, 0.003):
                a, er, dv = A_of(fn(e), w)
                row.append("%.3f(%.3f)" % (a / dv, er / dv))
            print(name, '| w =', w, '| A/dev for eps = .1,.03,.01,.003:', '  '.join(row), flush=True)
