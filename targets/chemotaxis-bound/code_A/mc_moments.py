"""Monte Carlo check of the arrival-time identities used in constructor_A.md (Lemma 2):
  E T_1 = 2(l^2-1)/(gamma-8),  Var T_1 <= 32(l^4-1)/((gamma-16)(gamma-8)^2),
  E int_0^{T_1} ds/R^2 = (2/gamma) log l^2.
The radial process for r >= 1 is dR = (1-gamma/4)/R dt + sqrt2 dW; we simulate Z=R^2,
dZ = -(gamma/2-4) dt + 2 sqrt(2 Z) dW, with Euler steps and exact-at-boundary linear interpolation.
Evidence only."""
import numpy as np
import numba as nb


@nb.njit(cache=True)
def run(gamma, ell, npaths, dt, seed):
    np.random.seed(seed)
    a = gamma / 2.0 - 4.0
    T = np.empty(npaths)
    V = np.empty(npaths)
    for p in range(npaths):
        z = ell * ell
        t = 0.0
        iv = 0.0
        while True:
            dW = np.sqrt(dt) * np.random.randn()
            znew = z - a * dt + 2.0 * np.sqrt(2.0 * z) * dW
            if znew <= 1.0:
                frac = (z - 1.0) / (z - znew)
                t += frac * dt
                iv += frac * dt / z
                break
            iv += dt / z
            z = znew
            t += dt
        T[p] = t
        V[p] = iv
    return T, V


if __name__ == "__main__":
    for gamma in [100.0, 400.0, 1600.0]:
        ell2 = 1.0 + (gamma - 8.0) / 2.0  # E T_1 = 1
        ell = np.sqrt(ell2)
        T, V = run(gamma, ell, 20000, 2e-5, 1)
        ET = 2 * (ell2 - 1) / (gamma - 8)
        varb = 32 * (ell2**2 - 1) / ((gamma - 16) * (gamma - 8) ** 2)
        EV = 2 / gamma * np.log(ell2)
        print(f"gamma={gamma:7.0f}  E T: MC {T.mean():.4f} exact {ET:.4f} | Var T: MC {T.var():.3e} bound {varb:.3e}"
              f" | E int 1/R^2: MC {V.mean():.4e} exact {EV:.4e}")
