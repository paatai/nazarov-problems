"""Numerical checks for Section 1 of constructor_C.md (evidence only).

(a) Poisson-Gamma mixture formula for p_1 against the Bessel formula (mpmath, 30 digits).
(b) sqrt(mu) * sup p_1 and sup sqrt(y) p_1 on grids, mu = 12.5, 125, 1250, 12500.
"""
import numpy as np
import mpmath as mp
from scipy.special import ive, gammaln
from scipy.optimize import minimize

mp.mp.dps = 30


def p1_bessel_mp(mu, x, y):
    mu, x, y = mp.mpf(mu), mp.mpf(x), mp.mpf(y)
    return mp.mpf(1) / 2 * (x / y) ** (mu / 2) * mp.e ** (-(x + y) / 2) * mp.besseli(mu, mp.sqrt(x * y))


def p1_mixture_mp(mu, x, y, jmax=4000):
    mu, x, y = mp.mpf(mu), mp.mpf(x), mp.mpf(y)
    s = mp.mpf(0)
    for j in range(jmax):
        lt = (-y / 2 + j * mp.log(y / 2) - mp.loggamma(j + 1)
              - x / 2 + (mu + j) * mp.log(x / 2) - mp.loggamma(mu + j + 1))
        t = mp.e ** lt
        s += t
        if j > y and t < s * mp.mpf(10) ** (-35):
            break
    return s / 2


def logp1(mu, x, y):
    z = np.sqrt(x * y)
    return (np.log(0.5) + 0.5 * mu * (np.log(x) - np.log(y)) - 0.5 * (x + y)
            + np.log(ive(mu, z)) + z)


def main():
    print("(a) mixture vs Bessel formula")
    for mu, x, y in [(12.5, 3.0, 0.7), (12.5, 30.0, 25.0), (12.5, 27.0, 1e-3),
                     (125.0, 260.0, 4.0), (1250.0, 2600.0, 50.0)]:
        a = p1_bessel_mp(mu, x, y)
        b = p1_mixture_mp(mu, x, y)
        print(f"  mu={mu:8g} x={x:8g} y={y:8g}  bessel={mp.nstr(a, 15)}  mixture={mp.nstr(b, 15)}"
              f"  rel.diff={mp.nstr(abs(a - b) / a, 3)}")
    # scipy log-formula check against mpmath
    for mu, x, y in [(12500.0, 25002.0, 0.01), (12500.0, 26000.0, 300.0), (12.5, 27.0, 1e-3)]:
        a = float(mp.log(p1_bessel_mp(mu, x, y)))
        b = logp1(mu, x, y)
        print(f"  log p1 scipy vs mpmath at mu={mu}, x={x}, y={y}: {b:.10f} {a:.10f}")

    print("(b) sup checks")
    C2 = 1 / (2 * np.sqrt(2 * np.pi))
    C2p = 1 / (2 * np.sqrt(np.e))
    for mu in [12.5, 125.0, 1250.0, 12500.0]:
        # sup over all x,y of sqrt(mu) p1: grid in x around 2mu, y small to moderate
        xs = np.linspace(max(1e-3, 2 * mu - 12 * np.sqrt(2 * mu)), 2 * mu + 12 * np.sqrt(2 * mu), 1201)
        ys = np.concatenate([np.geomspace(1e-8, 1.0, 200), np.linspace(1.0, 20 * np.sqrt(mu) + 50, 600)])
        X, Y = np.meshgrid(xs, ys)
        L = logp1(mu, X, Y)
        v1 = np.sqrt(mu) * np.exp(np.nanmax(L))
        # region x > 2(mu+1)
        mask = X > 2 * (mu + 1)
        v1b = np.sqrt(mu) * np.exp(np.nanmax(np.where(mask, L, -np.inf)))
        # sup sqrt(y) p1: large grid in x and y
        xs2 = np.concatenate([np.geomspace(1e-6, 2 * mu, 300), np.linspace(2 * mu, 2 * mu + 40 * np.sqrt(mu) + 200, 900)])
        ys2 = np.concatenate([np.geomspace(1e-6, 1.0, 150), np.linspace(1.0, 4 * mu + 60 * np.sqrt(mu) + 200, 1200)])
        X2, Y2 = np.meshgrid(xs2, ys2)
        L2 = logp1(mu, X2, Y2) + 0.5 * np.log(Y2)
        i = np.nanargmax(L2)
        v2 = np.exp(L2.flat[i])

        # local refinement of sup sqrt(y) p1
        def negf(p):
            x, y = np.exp(p)
            return -(logp1(mu, x, y) + 0.5 * np.log(y))
        r = minimize(negf, np.log([X2.flat[i], Y2.flat[i]]), method="Nelder-Mead",
                     options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
        v2r = np.exp(-r.fun)
        print(f"  mu={mu:8g}: sqrt(mu)*sup p1 = {v1:.6f} (x>2(mu+1): {v1b:.6f}; bound C2={C2:.6f});"
              f" sup sqrt(y) p1 = {max(v2, v2r):.6f} at (x,y)~({np.exp(r.x[0]):.4g},{np.exp(r.x[1]):.4g}) (bound C2'={C2p:.6f})")


if __name__ == "__main__":
    main()
