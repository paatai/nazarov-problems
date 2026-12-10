"""Numerical checks for constructor G (evidence only).

(1) The differentiated equation (E'') used in Theorem G1:
      psi'(1-s) = -( W(s) * int u(x) x psi'(sx) dx + U(s) * int w(x) x psi'(sx) dx ),
    checked on the sign-changing solutions S1, S2, S3 (Chebyshev data of the second blind reconstruction,
    code_blind_B/r8_hp_sol*_cheb.txt, read only).
(2) Sharpness of the positivity hypothesis in Theorem G1: S1 is monotone on [0, 1/2] but U(1/2) < 0.
(3) Values at the self-dual point t = 1/2 for each solution.

Gauss-Jacobi quadrature on [0,1] for the weights w(x) = (2/pi) sqrt((1-x)/x) and u(x) = (2/pi) sqrt(x/(1-x)).
"""
import json
import os

import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.special import roots_jacobi

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'code_blind_B')


def load(k):
    vals = []
    with open(os.path.join(SRC, f'r8_hp_sol{k}_cheb.txt')) as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith('#'):
                vals.append(float(line))
    return np.array(vals)


def gj01(n, a, b):
    # weight (1-y)^a (1+y)^b on [-1,1]; x = (1+y)/2 gives x^b (1-x)^a up to constants
    y, wt = roots_jacobi(n, a, b)
    return (1 + y) / 2, wt / wt.sum()


NQ = 200
xW, wW = gj01(NQ, 0.5, -0.5)   # density prop. to x^{-1/2} (1-x)^{1/2}, normalized: this is w(x) dx
xU, wU = gj01(NQ, -0.5, 0.5)   # density prop. to x^{1/2} (1-x)^{-1/2}: this is u(x) dx


def make(c):
    dc = C.chebder(c)
    psi = lambda t: C.chebval(2 * np.asarray(t) - 1, c)
    dpsi = lambda t: 2 * C.chebval(2 * np.asarray(t) - 1, dc)
    return psi, dpsi


def UW(psi, s):
    s = np.atleast_1d(s)
    W = np.array([np.dot(wW, psi(si * xW)) for si in s])
    U = np.array([np.dot(wU, psi(si * xU)) for si in s])
    return U, W


def dUW(dpsi, s):
    s = np.atleast_1d(s)
    dW = np.array([np.dot(wW, xW * dpsi(si * xW)) for si in s])
    dU = np.array([np.dot(wU, xU * dpsi(si * xU)) for si in s])
    return dU, dW


def main():
    out = {}
    s = np.linspace(0, 1, 2001)
    for k in (1, 2, 3):
        c = load(k)
        psi, dpsi = make(c)
        U, W = UW(psi, s)
        dU, dW = dUW(dpsi, s)
        scale = max(1.0, np.max(np.abs(psi(s))) ** 2)
        resE = np.max(np.abs(psi(1 - s) - U * W)) / scale
        resD = np.max(np.abs(dpsi(1 - s) + W * dU + U * dW)) / max(1.0, np.max(np.abs(dpsi(s))) * np.max(np.abs(psi(s))))
        half = np.linspace(0, 0.5, 5001)
        dp_half = dpsi(half)
        U12, W12 = UW(psi, 0.5)
        dU12, dW12 = dUW(dpsi, 0.5)
        p0 = float(psi(0.0))
        label = {5: 'S1', -1: 'S2', -10: 'S3'}[int(p0)]  # labels of Paper 94, Table tab:signed
        out[f'{label} (file r8_hp_sol{k}_cheb.txt)'] = {
            'psi0': p0,
            'max_rel_residual_E': float(resE),
            'max_rel_residual_differentiated_E': float(resD),
            'min_dpsi_on_[0,1/2]': float(dp_half.min()),
            'max_dpsi_on_[0,1/2]': float(dp_half.max()),
            'monotone_on_[0,1/2]': bool(dp_half.max() <= 0 or dp_half.min() >= 0),
            'U(1/2)': float(U12[0]), 'W(1/2)': float(W12[0]),
            "U'(1/2)": float(dU12[0]), "W'(1/2)": float(dW12[0]),
            "psi'(1/2)": float(dpsi(0.5)),
            "identity_at_1/2: psi'(1/2)+W U'+U W'": float(dpsi(0.5) + W12[0] * dU12[0] + U12[0] * dW12[0]),
        }
    # the ball
    one = lambda t: np.ones_like(np.asarray(t, float))
    zero = lambda t: np.zeros_like(np.asarray(t, float))
    U, W = UW(one, s)
    out['ball'] = {'max_residual_E': float(np.max(np.abs(1 - U * W)))}
    print(json.dumps(out, indent=2))
    with open(os.path.join(HERE, 'reflection_check.json'), 'w') as fh:
        json.dump(out, fh, indent=2)


if __name__ == '__main__':
    main()
