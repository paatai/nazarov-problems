# Curated by Paata Ivanisvili
# Second, sharper attack on the lower bound of Proposition 5, on periodic sequences (period P, sum of h over a period):
#     R(alpha) = H(alpha) / sum_k [ int a |z_k^|^2 + D_k ||z_k||_{2m_k+2}^{2m_k+2} ],
# with the TRUE quadratic form in the denominator.  For the quadratic part alone R >= 1.  So inf R < 1 measures the largest
# possible gain by nonlinear interactions; Proposition 5 needs that this gain is small when delta is small.
# L-BFGS with a Fourier preconditioner, so that the runs converge.  Critical frequencies 2 pi h/P with h_1+h_4 = h_2+h_3.
import os
os.environ["JAX_ENABLE_X64"] = "1"
import sys
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import minimize
from circle import weight_coeffs, D_const, a_of
from minimize import bump

jax.config.update("jax_enable_x64", True)


def H_ring(al, c):
    M = (len(c) - 1) // 2
    P = al.shape[0]
    F = [jnp.zeros(P, complex)] * (M + 1)
    for i in range(M, 0, -1):
        x = jnp.roll(al, -i)
        zF = [jnp.zeros(P, complex)] + F[:-1]
        num = [zF[0] + x] + zF[1:]
        den = [jnp.conj(x) * y for y in zF]
        inv = [jnp.ones(P, complex)]
        for k in range(1, M + 1):
            inv.append(-sum(den[j] * inv[k - j] for j in range(1, k + 1)))
        F = [sum(num[j] * inv[k - j] for j in range(k + 1)) for k in range(M + 1)]
    u = [jnp.zeros(P, complex)] + [jnp.conj(al) * y for y in F[:-1]]
    lg = [jnp.zeros(P, complex)]
    for k in range(1, M + 1):
        lg.append(u[k] - sum(j * lg[j] * u[k - j] for j in range(1, k)) / k)
    h = -c[M].real * jnp.log1p(-jnp.abs(al)**2) + sum(2 * jnp.real(np.conj(c[j + M]) * lg[j]) for j in range(1, M + 1))
    return h.sum()


def attack(P, hs, mult, kappa, delta, seeds, iters=1500):
    pts = [2 * np.pi * h / P for h in hs]
    c = weight_coeffs(pts, mult)
    ph = 2 * np.pi * np.arange(P) / P
    a = np.maximum(a_of(c, ph), 0)
    cuts = []
    for o, mu in zip(pts, mult):
        xi = (ph - o + np.pi) % (2 * np.pi) - np.pi
        cuts.append((jnp.asarray(bump(xi / kappa)), D_const(c, o, mu), mu))
    D0 = min(q[1] for q in cuts)
    eta = D0 * delta**4 * 4                                        # preconditioner (a+eta)^(-1/2)
    pre = jnp.asarray(np.sqrt(eta / (a + eta)))
    aj = jnp.asarray(a)

    def alpha(w):
        y = jnp.fft.ifft(jnp.fft.fft(w[:P] + 1j * w[P:]) * pre)
        return delta * y / jnp.sqrt(1 + jnp.abs(y)**2)

    def den(al):
        F = jnp.fft.fft(al)
        s = 0.0
        for cut, D, mu in cuts:
            s = s + (aj * jnp.abs(F * cut)**2).sum() / P + D * ((jnp.abs(jnp.fft.ifft(F * cut))**2)**(mu + 1)).sum()
        return s

    f = jax.jit(jax.value_and_grad(lambda w: jnp.log(H_ring(alpha(w), c)) - jnp.log(den(alpha(w)))))
    n = np.arange(P)
    res = []
    for sd in seeds:
        rng = np.random.default_rng(sd)
        w = np.zeros(P, complex)
        for o in pts:
            env = 1 + 0.8 * np.cos(2 * np.pi * (n / P * rng.integers(1, 4) + rng.random())) + 0.5j * np.sin(2 * np.pi * (n / P * rng.integers(1, 4) + rng.random()))
            w += rng.uniform(.3, 2) * env * np.exp(1j * (o * n + rng.uniform(0, 6)))
        x = np.concatenate([w.real, w.imag])
        r = minimize(lambda y: (lambda v: (float(v[0]), np.asarray(v[1], float)))(f(jnp.asarray(y))), x, jac=True, method="L-BFGS-B",
                     options=dict(maxiter=iters, maxfun=2 * iters, ftol=1e-13, gtol=1e-9, maxcor=30))
        al = np.asarray(alpha(jnp.asarray(r.x)))
        res.append((float(np.exp(r.fun)), float(np.abs(al).max()), r.nit))
    return res


if __name__ == "__main__":
    for hs, mult in (((24, 90, 163, 229), (2, 2, 2, 2)), ((24, 90, 163, 229), (2, 1, 1, 2)), ((30, 100, 170), (2, 2, 2))):
        for P, delta in ((512, 0.2), (512, 0.1), (512, 0.05), (1024, 0.05), (1024, 0.025)):
            f = P // 512
            out = attack(P, [f * h for h in hs], mult, 0.1, delta, range(4))
            print("h/512 =", hs, "m", mult, "P=%d kappa=0.1 delta=%.3f: min R =" % (P, delta), " ".join("%.4f" % o[0] for o in out),
                  "  sup|alpha|", " ".join("%.3f" % o[1] for o in out), " iterations", [o[2] for o in out], flush=True)
