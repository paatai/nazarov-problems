"""Pure sign-count model for odd n (evidence only).

Model: Psi = I^nu phi on (0,1), nu = k + 1/2 (n = 2k+3), Gamma-normalised Riemann-Liouville integral.
For piecewise-constant phi = sum_i c_i 1_[a_i, a_{i+1}) the integral is explicit:
    Gamma(nu+1) Psi(t) = sum_i c_i [ (t-a_i)_+^nu - (t-a_{i+1})_+^nu ].
Question: is there phi with S^-(phi) = S^-(Psi) = m, Psi(1) = 0, and the interlacing
    {phi(1-t) > 0} subset {Psi(t) < 0},  {Psi(t) > 0} subset {phi(1-t) < 0}
(the sign information that convexity gives: rho <= h at the same angle)?
For integer nu this is impossible (Rolle chain, Theorem C1).  Here we search for nu = 3/2.
"""
import numpy as np
from scipy.optimize import brentq


def psi_pc(t, a, c, nu):
    """Gamma(nu+1)*Psi(t) for phi = c_i on [a_i, a_{i+1}), a = breakpoints incl. 0 and 1."""
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    for i, ci in enumerate(c):
        out += ci * (np.clip(t - a[i], 0, None) ** nu - np.clip(t - a[i + 1], 0, None) ** nu)
    return out


def sign_changes(v, tol=0.0):
    s = np.sign(v[np.abs(v) > tol])
    return int(np.sum(s[1:] != s[:-1])), s


def search_m1(nu=1.5, ngrid=200001, seed=0):
    """phi = 1 on [0,a), -c on [a,b), -d on [b,1). Tune d so that Psi(1) = 0."""
    t = np.linspace(1e-9, 1, ngrid)
    found = []
    for a in np.linspace(0.05, 0.45, 41):
        for b in np.linspace(a + 0.02, 0.98, 49):
            for c in [0.5, 1, 2, 3, 5, 8, 12, 20, 40]:
                # Psi(1) linear in d: Psi1(d) = A - d*B
                A = psi_pc(np.array([1.0]), [0, a, b, 1], [1, -c, 0], nu)[0]
                B = psi_pc(np.array([1.0]), [0, a, b, 1], [0, 0, 1], nu)[0]
                if B <= 0:
                    continue
                d = A / B
                if d <= 0:
                    continue
                P = psi_pc(t, [0, a, b, 1], [1, -c, -d], nu)
                m, s = sign_changes(P[:-1], tol=1e-13)
                if m == 1:
                    # location of the sign change
                    idx = np.where(np.sign(P[:-1][1:]) != np.sign(P[:-1][:-1]))[0][0]
                    t1 = t[idx]
                    found.append((a, b, c, d, t1, t1 <= 1 - a, P[:-1].min()))
    return found


if __name__ == "__main__":
    for nu in (1.5,):
        f = search_m1(nu)
        print(f"nu={nu}: {len(f)} configurations with S^-(phi)=S^-(Psi)=1 and Psi(1)=0")
        inter = [x for x in f if x[5]]
        print(f"   of which {len(inter)} satisfy the interlacing t1 <= 1 - tau1")
        for x in inter[:10]:
            print("   a=%.3f b=%.3f c=%.2f d=%.5f t1=%.4f minPsi=%.3e" % (x[0], x[1], x[2], x[3], x[4], x[6]))
