# Paper audit 2 (evidence only). Monte Carlo test of the discretized decoupling inequality of Proposition 4.1 for two blocks
# with several points each, so that the complex phases of K(z,w) = exp(z conj(w) - (|z|^2+|w|^2)/2) matter:
#   D = log E prod_p (|V_p|^2+eps^2)^{al_p} - log E prod_{p in A} ... - log E prod_{p in B} ...,   al_p = mu w_p / 2,
#   |D| <= (1/(2 eps^2)) sum_{p in A, q in B} |al_p al_q| |K(z_p,z_q)|      (= mu^2/(16 eps^2) * sum over ordered cross pairs).
# The block marginals of the true field are exact, so all three expectations are estimated from the same samples.
# Single-threaded; run: OMP_NUM_THREADS=1 python3 decoupling_mc.py
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np


def Kmat(z):
    z = np.asarray(z)
    return np.exp(z[:, None] * np.conj(z)[None, :] - (np.abs(z)[:, None] ** 2 + np.abs(z)[None, :] ** 2) / 2)


def test(zA, zB, alA, alB, eps, n=2_000_000, nb=20, seed=0):
    rng = np.random.default_rng(seed)
    z = np.array(list(zA) + list(zB))
    al = np.array(list(alA) + list(alB))
    K = Kmat(z)
    Lc = np.linalg.cholesky(K + 1e-13 * np.eye(len(z)))
    nA = len(zA)
    Ds = []
    for b in range(nb):
        g = (rng.standard_normal((n // nb, len(z))) + 1j * rng.standard_normal((n // nb, len(z)))) / np.sqrt(2)
        V = g @ Lc.T
        lw = np.log(np.abs(V) ** 2 + eps ** 2) * al[None, :]
        fA, fB = lw[:, :nA].sum(1), lw[:, nA:].sum(1)
        lse = lambda x: np.log(np.mean(np.exp(x - x.max()))) + x.max()
        Ds.append(lse(fA + fB) - lse(fA) - lse(fB))
    Ds = np.array(Ds)
    bound = sum(abs(alA[i] * alB[j]) * abs(K[i, nA + j]) for i in range(nA) for j in range(len(zB))) / (2 * eps ** 2)
    return Ds.mean(), Ds.std(ddof=1) / np.sqrt(nb), bound


if __name__ == "__main__":
    cases = [
        ("2x2, al=+1/2, eps=0.5", [0, 0.6 + 0.3j], [0.9 + 0.1j, 1.2 + 0.8j], [0.5, 0.5], [0.5, 0.5], 0.5),
        ("2x2, mixed signs, eps=0.5", [0, 0.6 + 0.3j], [0.9 + 0.1j, 1.2 + 0.8j], [0.5, -0.5], [0.5, 0.5], 0.5),
        ("3x3, al=1, eps=1", [0, 0.7j, 0.5 + 0.4j], [1.1, 1.0 + 0.9j, 1.6 + 0.3j], [1, 1, 1], [1, 1, 1], 1.0),
        ("3x3, al=-0.4, eps=0.3", [0, 0.7j, 0.5 + 0.4j], [1.1, 1.0 + 0.9j, 1.6 + 0.3j], [-.4, -.4, -.4], [-.4, -.4, -.4], 0.3),
        ("1x1, rho=0.99, al=(2,2), eps=1 (paper's worst case)", [0], [np.sqrt(-2 * np.log(0.99))], [2], [2], 1.0),
        ("2x2 far apart (|z-z'|~3), al=1, eps=0.1", [0, 0.5], [3.0, 3.4 + 0.5j], [1, 1], [1, 1], 0.1),
    ]
    for name, zA, zB, aA, aB, e in cases:
        D, se, bd = test(zA, zB, aA, aB, e)
        print("%-52s D = %+.4e (s.e. %.1e)  bound = %.4e  |D|/bound = %.3f" % (name, D, se, bd, abs(D) / bd))
