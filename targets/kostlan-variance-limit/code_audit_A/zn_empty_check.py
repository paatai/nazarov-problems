"""Numerical cross-check of constructor_A.md v2, section 2.1: Z_n is empty for n >= 3 (evidence only).

1. The cubic family a + alpha.x + x1^2 (c1 + c2 x1) + x1 delta.(x2..xm) has a jet map
   (value, gradient at 0 and at e1) with determinant +-1 (exact integer matrix).
2. For Kostlan's covariance (x.y)^n on the unit sphere, S = I - B^T B (normalised 1-jets at p and q)
   is computed on a grid of angles theta in (0, pi); its smallest eigenvalue should stay positive.

Usage: python3 zn_empty_check.py OUTFILE
"""
import json
import sys

import numpy as np


def cubic_jet_det(m):
    # parameters: a, alpha_1..alpha_m, c1, c2, delta_2..delta_m  (2m+2 in total)
    npar = 2 * m + 2
    M = np.zeros((2 * m + 2, npar))
    ia, ial, ic1, ic2, idl = 0, 1, m + 1, m + 2, m + 3
    M[0, ia] = 1
    for i in range(m):
        M[1 + i, ial + i] = 1
    r = m + 1
    M[r, ia] = 1
    M[r, ial] = 1
    M[r, ic1] = 1
    M[r, ic2] = 1
    M[r + 1, ial] = 1
    M[r + 1, ic1] = 2
    M[r + 1, ic2] = 3
    for j in range(2, m + 1):
        M[r + j, ial + j - 1] = 1
        M[r + j, idl + j - 2] = 1
    return round(float(np.linalg.det(M)))


def jet_cov(n, m, theta):
    d = m + 1
    p = np.zeros(d)
    p[0] = 1.0
    q = np.zeros(d)
    q[0], q[1] = np.cos(theta), np.sin(theta)
    fp = [np.eye(d)[i] for i in range(1, d)]
    fq = [np.array([-np.sin(theta), np.cos(theta)] + [0.0] * (d - 2))] + [np.eye(d)[i] for i in range(2, d)]

    def cov(x, u, y, v):
        # Cov(D_u f(x), D_v f(y)) for k(x,y)=(x.y)^n; u or v None means the value
        s = x @ y
        if u is None and v is None:
            return s ** n
        if u is None:
            return n * s ** (n - 1) * (x @ v)
        if v is None:
            return n * s ** (n - 1) * (u @ y)
        return n * s ** (n - 1) * (u @ v) + n * (n - 1) * s ** (n - 2) * (u @ y) * (x @ v)

    pts = [(p, None)] + [(p, u) for u in fp] + [(q, None)] + [(q, u) for u in fq]
    C = np.array([[cov(x, u, y, v) for (y, v) in pts] for (x, u) in pts])
    scale = np.array([1.0] + [1 / np.sqrt(n)] * m + [1.0] + [1 / np.sqrt(n)] * m)
    return C * np.outer(scale, scale)


def scan(n, m, num=4000, eps=0.02):
    thetas = np.linspace(eps, np.pi - eps, num)
    lam = []
    for th in thetas:
        C = jet_cov(n, m, th)
        d = m + 1
        B = C[:d, d:]
        S = np.eye(d) - B.T @ B
        lam.append(np.linalg.eigvalsh((S + S.T) / 2)[0])
    lam = np.array(lam)
    k = int(np.argmin(lam))
    inner = (thetas >= 0.1) & (thetas <= np.pi - 0.1)
    ki = int(np.argmin(np.where(inner, lam, np.inf)))
    return {'n': n, 'm': m, 'theta_range': [eps, np.pi - eps], 'grid': num,
            'min_lambda_S': float(lam[k]), 'argmin_theta': float(thetas[k]),
            'all_positive': bool((lam > 0).all()),
            'min_lambda_S_on_[0.1,pi-0.1]': float(lam[ki]), 'argmin_theta_inner': float(thetas[ki]),
            'max_lambda_S': float(lam.max()),
            'id_check': float(np.abs(jet_cov(n, m, 0.7)[:m + 1, :m + 1] - np.eye(m + 1)).max())}


def main(outfile):
    res = {'cubic_jet_det': {m: cubic_jet_det(m) for m in range(2, 7)}, 'kostlan_scan': []}
    for m in (2, 3, 4):
        for n in (3, 4, 5, 6, 8, 12):
            res['kostlan_scan'].append(scan(n, m))
    with open(outfile, 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main(sys.argv[1])
