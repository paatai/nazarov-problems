# Curated by Paata Ivanisvili
# Evidence only: ratio Q/(M+S3) for block Jacobi matrices with symmetric off-diagonal blocks
# A_i = 1 + alpha_i, diagonal blocks B_i, m x m, finite perturbations with |entries| <= delta.
# Q = sum tr[Psi(K)-Psi(K0)]_ii - 4 sum log det(1+L_i), Psi(K) = -K^3/3+K^2+2K, computed by the exact
# formula Q = M + C + R (checked here against dense traces), S3 = sum tr S_i^3, S_i=(A_{i-1}-A_i)^2+B_i^2.
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"; os.environ["XLA_FLAGS"] = "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"
import sys, numpy as np, jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)
from scipy.optimize import minimize
m, L, delta, starts, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
pad = 6; n = L + 2 * pad; I = jnp.eye(m)
sym = lambda x: 0.5 * (x + jnp.swapaxes(x, -1, -2)); T = lambda x: jnp.swapaxes(x, -1, -2)
def build(v):
    a, b = v[: L * m * m].reshape(L, m, m), v[L * m * m:].reshape(L, m, m)
    A = jnp.tile(I, (n, 1, 1)).at[pad:pad + L].add(sym(a))
    B = jnp.zeros((n, m, m)).at[pad:pad + L].set(sym(b)); return A, B
def parts(A, B):
    Am = jnp.roll(A, 1, 0)                       # A_{i-1}; ends are free, so wrap-around is harmless
    k = 2 * I - Am @ Am - A @ A - B @ B
    sg = jnp.where(jnp.arange(n) % 2 == 0, -1.0, 1.0)[:, None, None]
    mu = sg * (B @ A + A @ jnp.roll(B, -1, 0)); Lm = A @ jnp.roll(A, -1, 0) - I
    H = Lm + T(Lm); H2 = jnp.roll(H, 2, 0)
    X = k - 0.5 * (H + H2); Y = 0.5 * (H - H2); Z = T(jnp.roll(mu, -1, 0)) - mu
    M = jnp.sum(X ** 2) + jnp.sum(Y ** 2) + jnp.sum(Z ** 2)
    mum, L2, mup = jnp.roll(mu, 1, 0), jnp.roll(Lm, 2, 0), jnp.roll(mu, -1, 0)
    tr = lambda x: jnp.trace(x, axis1=-2, axis2=-1)
    C = jnp.sum(tr(-k @ k @ k / 3 - k @ (mu @ T(mu) + T(mum) @ mum + Lm @ T(Lm) + T(L2) @ L2)
                 - 2 * mu @ mup @ T(Lm) - 4 / 3 * Lm @ Lm @ Lm))
    ld = jnp.linalg.slogdet(I + Lm)[1]
    R = -4 * jnp.sum(ld - tr(Lm - Lm @ Lm / 2 + Lm @ Lm @ Lm / 3))
    S = (Am - A) @ (Am - A) + B @ B; S3 = jnp.sum(tr(S @ S @ S))
    return M + C + R, M, S3
def dense(A, B):
    A, B = np.array(A), np.array(B); N = n * m; G = np.zeros((N, N))
    for i in range(n):
        G[i*m:(i+1)*m, i*m:(i+1)*m] = B[i]
        if i + 1 < n: G[i*m:(i+1)*m, (i+1)*m:(i+2)*m] = A[i]; G[(i+1)*m:(i+2)*m, i*m:(i+1)*m] = A[i].T
    G0 = np.kron(np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1), np.eye(m))
    Phi = lambda g: g@g@g@g@g@g / 6 - g@g@g@g / 2 - g@g
    ld = sum(np.linalg.slogdet(A[i])[1] for i in range(n - 1))
    return 2 * (np.trace(Phi(G) - Phi(G0)) - 4 * ld)      # Q = 2F
def ratio(v):
    Q, M, S3 = parts(*build(v)); return Q / (M + S3)
vg = jax.jit(jax.value_and_grad(ratio)); rng = np.random.default_rng(seed); size = 2 * L * m * m
v0 = delta * rng.uniform(-1, 1, size); Q, M, S3 = parts(*build(v0))
print("exact formula vs dense traces:", float(Q), dense(*build(v0)), flush=True)
def start(kind):
    if kind == 0: return delta * rng.uniform(-1, 1, size) * rng.uniform(0.1, 1)
    t = np.arange(L); c, w = rng.uniform(0.3, 0.7) * L, rng.uniform(3, L / 3); e = np.exp(-((t - c) / w) ** 2) * (-1.0) ** t
    P, W = (rng.normal(size=(m, m)) for _ in range(2)); P, W = P + P.T, W + W.T
    s = delta * rng.uniform(0.2, 1) / max(np.abs(P).max(), np.abs(W).max())
    return np.concatenate([(0.5 * s * e[:, None, None] * P).ravel(), (s * e[:, None, None] * W).ravel()])
lo, hi = np.inf, -np.inf
for s in range(starts):
    v = np.clip(start(s % 2), -delta, delta)
    for sign in (1, -1):
        f = lambda x: tuple(np.asarray(z, float) * sign for z in vg(jnp.array(x)))
        r = minimize(f, v, jac=True, method="L-BFGS-B", bounds=[(-delta, delta)] * size, options=dict(maxiter=600, maxfun=2000))
        val = sign * r.fun; lo, hi = min(lo, val), max(hi, val)
    print(f"m={m} L={L} delta={delta} start {s % 2}: so far inf R = {lo:.4f}, sup R = {hi:.4f}", flush=True)
