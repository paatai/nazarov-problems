# Curated by Paata Ivanisvili
# (W3) circle: alpha = X + V, X slow waves at critical frequencies with exact resonances, V the cubic correction of
# Lemma 4.  The best further perturbation v at distance > kappa/2 from the critical frequencies lowers H by at most
# (1/4)(1/2pi) int |G^|^2/a dphi (second order in v), G = 2 dH/d(conj alpha).  Proposition 5 needs: this is o(H).
import os
os.environ["JAX_ENABLE_X64"] = "1"
import numpy as np
import jax
import jax.numpy as jnp
from circle import weight_coeffs, a_of, H_local
from scaling import envelope

jax.config.update("jax_enable_x64", True)


def H_jax(al, c):
    M = (len(c) - 1) // 2
    z = jnp.zeros(M, complex)
    A = jnp.concatenate([z, al, z])
    L = A.shape[0] - M
    F = [jnp.zeros(L, complex)] * (M + 1)
    for i in range(M, 0, -1):
        x = A[i:i + L]
        zF = [jnp.zeros(L, complex)] + F[:-1]
        num = [zF[0] + x] + zF[1:]
        den = [jnp.conj(x) * y for y in zF]
        inv = [jnp.ones(L, complex)]
        for k in range(1, M + 1):
            inv.append(-sum(den[j] * inv[k - j] for j in range(1, k + 1)))
        F = [sum(num[j] * inv[k - j] for j in range(k + 1)) for k in range(M + 1)]
    x = A[:L]
    u = [jnp.zeros(L, complex)] + [jnp.conj(x) * y for y in F[:-1]]
    lg = [jnp.zeros(L, complex)]
    for k in range(1, M + 1):
        lg.append(u[k] - sum(j * lg[j] * u[k - j] for j in range(1, k)) / k)
    h = -c[M].real * jnp.log1p(-jnp.abs(x)**2) + sum(2 * jnp.real(np.conj(c[j + M]) * lg[j]) for j in range(1, M + 1))
    return h.sum()


if __name__ == "__main__":
    for pts, mult in (((0.3, 1.1, 2.0, 2.8), (2, 2, 2, 2)), ((0.4, 1.3, 2.2), (2, 2, 2)), ((0.3, 1.1, 2.0, 2.8), (2, 1, 1, 2)), ((0.0, 2.0), (2, 2))):
        c = weight_coeffs(pts, mult)
        K = len(pts)
        res = []
        for eps in (0.02, 0.01, 0.005):
            am = [eps if m == 2 else eps**(5 / 3) for m in mult]
            L = int(9 / min(am))
            n = np.arange(-L, L + 1)
            Z = [am[k] * envelope(40 + k)(am[k] * n) for k in range(K)]
            al = sum(Z[k] * np.exp(1j * pts[k] * n) for k in range(K))
            for a in range(K):
                for b in range(K):
                    for d in range(K):
                        s = pts[a] - pts[b] + pts[d]
                        if min(abs(np.sin((s - o) / 2)) for o in pts) > 1e-9:
                            f = 0.5 * (1 + 1 / np.tan((s - pts[a]) / 2) / np.tan((s - pts[d]) / 2))
                            al = al - 0.5 * f * Z[a] * np.conj(Z[b]) * Z[d] * np.exp(1j * s * n)
            H0 = H_local(al, c)
            G = np.conj(np.array(jax.grad(H_jax)(jnp.asarray(al), c)))
            m = 2**int(np.ceil(np.log2(2 * len(G))))
            F = np.fft.fft(G, m)
            ph = 2 * np.pi * np.arange(m) / m
            dist = np.min([np.abs(2 * np.arcsin(np.sin((ph - o) / 2))) for o in pts], axis=0)
            out = []
            for kap in (0.4, 0.2):
                far = dist > kap / 2
                out.append(0.25 * (np.abs(F[far])**2 / a_of(c, ph[far])).sum() / m / H0)
            res.append(out)
        print("critical", pts, "m", mult, " gain/H for kappa = 0.4, 0.2; eps = .02, .01, .005:", " | ".join("%.1e %.1e" % tuple(r) for r in res))
