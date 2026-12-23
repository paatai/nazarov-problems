# Curated by Paata Ivanisvili
# Numerical evidence (not used in any proof): Leja sequences on smooth Jordan curves
# x = Phi(e^{i theta}), Phi(w) = w + a1/w + a2/w^2 (capacity 1, theta = equilibrium parameter).
# Prints max_{m<=n} M_m, M_m = log||w_m|| (= excess over cap^m), against log n, and the
# constants needed in the balanced-reference inequality and in the comparison inequality.
import sys
import numpy as np

def Phi(w, a1, a2):
    return w + a1 / w + a2 / w**2

def leja(a1, a2, n, G, rng, x0=None):
    th = 2 * np.pi * np.arange(G) / G
    z = Phi(np.exp(1j * th), a1, a2)
    U = np.zeros(G)
    thetas = np.empty(n)
    M = np.empty(n)
    h = 2 * np.pi / G
    pts = []
    for m in range(n):
        if m == 0:
            t = 0.0 if x0 is None else x0
            M[0] = 0.0
        else:
            i = int(np.argmax(U))
            # parabolic refinement between grid neighbours
            u0, u1, u2 = U[i - 1], U[i], U[(i + 1) % G]
            den = u0 - 2 * u1 + u2
            s = 0.5 * (u0 - u2) / den if den < 0 else 0.0
            s = min(max(s, -0.5), 0.5)
            t = th[i] + s * h
            M[m] = np.sum(np.log(np.abs(Phi(np.exp(1j * t), a1, a2) - np.array(pts))))
        p = Phi(np.exp(1j * t), a1, a2)
        pts.append(p)
        thetas[m] = t % (2 * np.pi)
        U += np.log(np.abs(z - p) + 1e-300)
    return th, z, U, thetas, M, np.array(pts)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2048
    G = int(sys.argv[2]) if len(sys.argv) > 2 else 2**17
    curves = [("circle", 0.0, 0.0), ("ellipse a=0.5", 0.5, 0.0), ("ellipse a=0.9", 0.9, 0.0),
              ("w+0.3/w+0.2/w^2", 0.3, 0.2)]
    rng = np.random.default_rng(1)
    for name, a1, a2 in curves:
        th, z, U, thetas, M, pts = leja(a1, a2, n, G, rng)
        out = []
        k = 4
        while k <= n:
            out.append(f"n={k}: maxM={M[:k].max():.3f} ratio={M[:k].max()/np.log(k):.3f}")
            k *= 2
        print(name)
        print("   " + "; ".join(out))
        sys.stdout.flush()
