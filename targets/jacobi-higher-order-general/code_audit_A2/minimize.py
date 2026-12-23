# Curated by Paata Ivanisvili
# Attack on the lower bound in Proposition 5: minimize  H(alpha) / N'(alpha),
#    N' = sum_k D_k (||z_k^(m_k)||_2^2 + ||z_k||_{2m_k+2}^{2m_k+2}),
# over finitely supported complex sequences with sup norm <= delta (alpha = delta w/(1+|w|^2)^{1/2}), by L-BFGS from random and
# resonant starting points.  By Lemmas 3, 4 the infimum is >= 1-o(1) as kappa, delta -> 0; if waves at different
# critical frequencies could cancel each other, values far below 1 would appear.
import os
os.environ["JAX_ENABLE_X64"] = "1"
import sys
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import minimize
from circle import weight_coeffs, D_const
from worst_case_circle import H_jax

jax.config.update("jax_enable_x64", True)


def bump(x):
    """smooth, 1 on |x|<=1/2, 0 for |x|>=1"""
    t = np.clip((1 - np.abs(x)) * 2, 1e-12, 1 - 1e-12)
    f = lambda s: np.exp(-1 / s)
    return np.where(np.abs(x) >= 1, 0, np.where(np.abs(x) <= .5, 1, f(t) / (f(t) + f(1 - t))))


def setup(pts, mult, L, kappa, delta):
    c = weight_coeffs(pts, mult)
    m = 4 * L
    ph = 2 * np.pi * np.arange(m) / m
    parts = []
    for o, mu in zip(pts, mult):
        xi = (ph - o + np.pi) % (2 * np.pi) - np.pi
        parts.append((jnp.asarray(bump(xi / kappa)), jnp.asarray(np.abs(xi)**mu * bump(xi / kappa)), D_const(c, o, mu), mu))

    def alpha(w):
        w = w[:L] + 1j * w[L:]
        return delta * w / jnp.sqrt(1 + jnp.abs(w)**2)

    def Np(al):
        F = jnp.fft.fft(al, m)
        s = 0.0
        for cut, der, D, mu in parts:
            z2 = (jnp.abs(jnp.fft.ifft(F * cut))**2)
            s = s + D * ((jnp.abs(F * der)**2).sum() / m + (z2**(mu + 1)).sum())
        return s

    f = lambda w: jnp.log(H_jax(alpha(w), c)) - jnp.log(Np(alpha(w)))
    return jax.jit(jax.value_and_grad(f)), alpha, Np, c


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    L = 400
    n = np.arange(L)
    for pts, mult in (((0.3, 1.1, 2.0, 2.8), (2, 2, 2, 2)), ((0.4, 1.3, 2.2), (2, 2, 2)), ((0.3, 1.1, 2.0, 2.8), (2, 1, 1, 2)), ((0.7,), (2,))):
        for kappa, delta in ((0.2, 0.1), (0.1, 0.05)):
            vg, alpha, Np, c = setup(pts, mult, L, kappa, delta)
            best = []
            for trial in range(4):
                w = np.zeros(L, complex)
                for o in pts:
                    lw = rng.uniform(15, 80)
                    w += rng.uniform(.2, .8) * np.exp(-((n - rng.uniform(.3, .7) * L) / lw)**2 + 1j * (o * n + rng.uniform(0, 6) + rng.normal() * n / 100))
                if trial % 2:
                    w += 0.02 * (rng.normal(size=L) + 1j * rng.normal(size=L))
                x0 = np.concatenate([w.real, w.imag])
                fun = lambda x: [np.asarray(v, float) for v in vg(jnp.asarray(x))]
                r = minimize(lambda x: (float(fun(x)[0]), fun(x)[1]), x0, jac=True, method="L-BFGS-B", options=dict(maxiter=250, maxfun=300))
                best.append((float(np.exp(fun(x0)[0])), float(np.exp(r.fun))))
            print("points", pts, "m", mult, "kappa %.2f delta %.2f: start -> minimum:" % (kappa, delta), "  ".join("%.2f->%.4f" % b for b in best), flush=True)
