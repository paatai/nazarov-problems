"""Family (e) of random_configs.py rerun with a numerically stable potential of the reflected measure near x = 0.
(The first version evaluated arccosh(tau(1/x)) with 1/x overflowing for x < 1e-308, which produced a spurious
sublevel component of length ~e^-709 when the atom is moved off 0; that output is superseded by this file.)
For 0 < x < b: log x + U^{lambda_[1,1/b]}(1/x) = log((2 - x(1+1/b))/4) + log(1 + sqrt(1 - 1/tau^2)), tau = tau(1/x) > 1."""
import numpy as np
from random_configs import Config, evaluate, arcsine_pot


def make_G_endpoint_stable(b, mp_):
    al, be = 1.0, 1.0 / b
    U0 = arcsine_pot(0.0, al, be)

    def G(x):
        x = np.asarray(x, dtype=float)
        out = np.empty_like(x)
        inside = x < b
        xi = x[inside]
        tau = (2.0 / xi - al - be) / (be - al)
        logx_plus = np.log((2.0 - xi * (al + be)) / 4.0) + np.log1p(np.sqrt(np.maximum(0.0, 1.0 - 1.0 / tau ** 2)))
        out[inside] = arcsine_pot(xi, b, 1.0) - mp_ * (logx_plus - U0)
        xo = x[~inside]
        out[~inside] = arcsine_pot(xo, b, 1.0) - mp_ * (np.log(np.abs(xo)) + arcsine_pot(1.0 / xo, al, be) - U0)
        return out
    return G


if __name__ == "__main__":
    deltas = [0.5, 1.0, 2.0]
    cs = [0.25, 0.5, 0.75]
    rec = {}
    rows = []
    for m in [0.2, 0.1, 0.05]:
        a = m * m
        for p0f in [0.0, -1e-3, -0.1, 0.1, 0.5]:
            cfg = Config([p0f * a], [m], G=make_G_endpoint_stable(a, m), name=f"e:p0={p0f}*m^2 m={m}")
            evaluate(cfg, deltas, cs, rec)
            r1 = {}
            evaluate(cfg, [1.0], [0.5], r1)
            rows.append((cfg.name, r1.get((1.0, 0.5), (np.nan,))[0], cfg.log_sublevel(1.0)))
        for bf in [0.5, 0.8, 1.25, 2.0]:
            b = bf * a
            mp_ = np.sqrt(b)
            mm = min(m, mp_)
            cfg = Config([0.0], [mm], G=make_G_endpoint_stable(b, mp_), name=f"e:b={bf}*m^2 m={mm:.4f} m'={mp_:.4f}")
            evaluate(cfg, deltas, cs, rec)
            r1 = {}
            evaluate(cfg, [1.0], [0.5], r1)
            rows.append((cfg.name, r1.get((1.0, 0.5), (np.nan,))[0], cfg.log_sublevel(1.0)))
    print("delta = 1, c = 1/2, each configuration: |F|/phi(|E|)  (exact endpoint example: m=0.2 -> 1.486, 0.1 -> 1.197, 0.05 -> 1.016 with log(e/|E|);")
    print("  with log(1/|E|) as here the values are slightly smaller)")
    for name, r, lE in rows:
        print(f"   {name:<40} ratio={r:8.4f}   log|E|={lE:9.3f}")
    print("\nminimum over the perturbed family:")
    for key in sorted(rec):
        r, name, lE, rk = rec[key]
        print(f"   delta={key[0]:<4} c={key[1]:<5} min ratio={r:9.4f}  at [{name}], log|E|={lE:9.3f}; ratio/kappa2={rk:10.1f}")
