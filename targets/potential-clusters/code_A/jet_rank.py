# Curated by Paata Ivanisvili
"""
jet_rank.py -- rank of the 2-jet map H_n^V -> J^2_p (value, gradient, Hessian at p; dimension 6)
for the n-th cluster of P_V = -Delta + V on the round S^2 (evidence for Remark 6.4 of constructor_A.md).

For V = 0 the image is 5-dimensional at every point (trace Hess f(p) = Delta f(p) = -n(n+1) f(p)).
The script computes the singular values s_1 >= ... >= s_6 of the normalised 6 x (2n+1) jet matrix
  rows: f(p)/sigma_n, grad f(p)/(sigma_n n), Hess f(p)/(sigma_n n^2)   (sigma_n^2 = (2n+1)/(4 pi)),
over an orthonormal basis of H_n^V, at the six points +-e_1, +-e_2, +-e_3.

Method: the 2-jet at the north pole in the projection chart w -> (w_1, w_2, sqrt(1-|w|^2)) is an exact linear
functional of the coefficients in the real spherical-harmonic basis of cluster_numerics.py (only |m| <= 2 contribute):
  Y_{l,0}  = N_l (1 - l(l+1)|w|^2/4) + O(|w|^4),          N_l   = sqrt((2l+1)/(4 pi)),
  Y_{l,+-1} = sqrt2 c1_l w_{1,2} + O(|w|^3),               c1_l  = N_l sqrt(l(l+1))/2,
  Y_{l,2}  = sqrt2 c2_l (w_1^2 - w_2^2) + O(|w|^4),  Y_{l,-2} = sqrt2 c2_l 2 w_1 w_2 + O(|w|^4),
                                                           c2_l  = N_l sqrt((l+2)(l+1)l(l-1))/8.
Other points p = R(north pole) are handled by the rotated potential V(R x), whose cluster is {f o R}.
The leading coefficients are checked against legendre_table at small theta.

Usage: python3 jet_rank.py [--ns 10,20,40] [--pots V0,V1,V2]
Needs cluster_numerics.py (same directory).
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cluster_numerics as cn  # noqa: E402

ROT = {  # p: x -> R x with R(0,0,1) = p
    '+e3': lambda x, y, z: (x, y, z),
    '-e3': lambda x, y, z: (x, -y, -z),
    '+e1': lambda x, y, z: (z, x, y),
    '-e1': lambda x, y, z: (-z, x, -y),
    '+e2': lambda x, y, z: (y, z, x),
    '-e2': lambda x, y, z: (-y, -z, x),
}


def pole_functionals(B):
    """6 x dim matrix: f, f_1, f_2, f_11, f_12, f_22 at the north pole (projection chart)."""
    L = np.zeros((6, B.dim))
    for l in range(B.K + 1):
        Nl = np.sqrt((2 * l + 1) / (4 * np.pi))
        i0 = l * l + l
        L[0, i0] = Nl
        L[3, i0] = L[5, i0] = -Nl * l * (l + 1) / 2.0
        if l >= 1:
            c1 = Nl * np.sqrt(l * (l + 1.0)) / 2.0
            L[1, i0 + 1] = cn.SQ2 * c1
            L[2, i0 - 1] = cn.SQ2 * c1
        if l >= 2:
            c2 = Nl * np.sqrt((l + 2.0) * (l + 1) * l * (l - 1)) / 8.0
            L[3, i0 + 2] += 2 * cn.SQ2 * c2
            L[5, i0 + 2] -= 2 * cn.SQ2 * c2
            L[4, i0 - 2] = 2 * cn.SQ2 * c2
    return L


def check_coefficients(K=60, th=1e-4):
    P = cn.legendre_table(K, np.array([np.cos(th)]))
    err = 0.0
    for l in range(2, K + 1):
        Nl = np.sqrt((2 * l + 1) / (4 * np.pi))
        c1 = Nl * np.sqrt(l * (l + 1.0)) / 2.0
        c2 = Nl * np.sqrt((l + 2.0) * (l + 1) * l * (l - 1)) / 8.0
        e0 = abs(P[0][0, l] / Nl - (1 - l * (l + 1) * np.sin(th) ** 2 / 4)) / (l * th) ** 2
        e1 = abs(P[1][0, l - 1] / (c1 * np.sin(th)) - 1)
        e2 = abs(P[2][0, l - 2] / (c2 * np.sin(th) ** 2) - 1)
        err = max(err, e0, e1, e2)
    return err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ns', default='10,20,40')
    ap.add_argument('--pots', default='V0,V1,V2')
    args = ap.parse_args()
    ns = [int(s) for s in args.ns.split(',')]
    pots = args.pots.split(',')
    cn.out('# jet_rank.py start', cn.pt_stamp())
    cn.out(f'# leading-coefficient check (theta = 1e-4, l <= 60): max relative error {check_coefficients():.1e}'
           ' (expected O(theta^2 l^2) <= 4e-5)')
    cn.out('# columns: potential, n, point p, singular values s1..s6 of the normalised jet matrix, s6/s1')
    summary = {}
    for pot in pots:
        deg, Vf = cn.POTS[pot]
        for n in ns:
            sig = np.sqrt((2 * n + 1) / (4 * np.pi))
            scale = np.array([1.0, n, n, n * n, n * n, n * n]) * sig
            for p, R in ROT.items():
                if pot == 'V0':
                    key = 'V0'
                else:
                    key = f'{pot}_{p}'
                    cn.POTS[key] = (deg, (lambda Vf_, R_: (lambda x, y, z: Vf_(*R_(x, y, z))))(Vf, R))
                r = cn.cluster(n, key)
                J = (pole_functionals(r['B']) @ r['U']) / scale[:, None]
                s = np.linalg.svd(J, compute_uv=False)
                summary.setdefault((pot, n), []).append(s[5] / s[0])
                cn.out(f'{pot} n={n:3d} p={p}: s = ' + ' '.join(f'{v:.3e}' for v in s) + f'   s6/s1 = {s[5] / s[0]:.2e}')
                if pot != 'V0':
                    del cn.POTS[key]
    cn.out('# summary: min and max of s6/s1 over the six points')
    for (pot, n), v in summary.items():
        cn.out(f'{pot} n={n:3d}: min {min(v):.2e}  max {max(v):.2e}')
    cn.out('# jet_rank.py end', cn.pt_stamp())


if __name__ == '__main__':
    main()
