"""Explicit robust bridge (pendant zero): g(z) = z exp(beta z), U = log|z| + beta x - |z|^2/2, beta > 0.
Critical points: saddle s = (beta - sqrt(beta^2+4))/2 < 0, maximum m = (beta + sqrt(beta^2+4))/2 > 1 (both on the
real axis, no others).  Both ascending separatrices of s end at m and enclose the zero 0 (a dual loop), so S(0) = 1
and the region enclosed (= basin of 0) has area pi.  Independent check by direct ODE integration."""
import os
import sys

sys.dont_write_bytecode = True

import json
import math
import numpy as np
from scipy.integrate import solve_ivp


def grad(z, beta):
    return np.conj(1 / z + beta) - z


def trace(z0, beta, sign, stop, smax=60.0):
    def rhs(t, y):
        g = grad(complex(y[0], y[1]), beta) * sign
        a = abs(g)
        return [g.real / a, g.imag / a]

    def ev(t, y):
        return stop(complex(y[0], y[1]))
    ev.terminal = True
    sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], events=ev, rtol=1e-11, atol=1e-12, max_step=0.01)
    return sol.y[0] + 1j * sol.y[1], sol.status


def run(beta, eps=1e-7):
    r = math.sqrt(beta ** 2 + 4)
    s, m = (beta - r) / 2, (beta + r) / 2
    hps, hpm = -1 / s ** 2, -1 / m ** 2
    res = dict(beta=beta, saddle=s, maximum=m, D_s=1 - abs(hps) ** 2, D_m=1 - abs(hpm) ** 2)
    up = []
    for sg in (1, -1):
        path, status = trace(complex(s, sg * eps), beta, +1, lambda z: abs(z - m) - 1e-4)
        up.append(path)
        res[f"asc_{'+' if sg > 0 else '-'}_end"] = [float(path[-1].real), float(path[-1].imag)]
    loop = np.concatenate([up[0], up[1][::-1]])
    x, y = loop.real, loop.imag
    res["enclosed_area"] = float(0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))
    res["winding_around_0"] = float(np.round(np.sum(np.diff(np.unwrap(np.angle(loop)))) / (2 * math.pi), 6))
    d1, _ = trace(complex(s + eps, 0), beta, -1, lambda z: abs(z) - 1e-4)
    d2, _ = trace(complex(s - eps, 0), beta, -1, lambda z: abs(z) - 8.0)
    res["desc_inner_end"] = [float(d1[-1].real), float(d1[-1].imag)]
    res["desc_outer_end"] = [float(d2[-1].real), float(d2[-1].imag)]
    return res


if __name__ == "__main__":
    out = [run(b) for b in (0.3, 0.6, 1.0, 1.5, 2.5)]
    for r in out:
        print({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()})
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "results", "pendant_model.json"), "w") as fh:
        json.dump(out, fh, indent=1)
