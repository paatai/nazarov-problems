# Remark 4.2 on the two-scale truncation of the example of Theorem 1: means of V2^n V1^-n - V2^-n V1^n over 0<=n<N_j.
from multiscale import *
rule = lambda lmax: (mp.pi / 6, mp.ceil(mp.pi / 6 / lmax))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    R = run([block_star()] * 2, rule, "Theorem 1", None)
P = R['P']; th = R['th']; blocks = R['blocks']; ell = R['ell']
# rebuild X as a matrix [out,in] on L^2(P) (orthonormal basis: point masses normalized)
def Xmat():
    m = 1; J = 2; w = R['w']; eta = [mp.sqrt(ell[j] / w[j]) for j in range(J)]
    be = []; ga = []; de = []
    for om in R['Om']:
        b = mp.mpf(0); d = mp.mpf(0); g = mp.mpf(0)
        for k in range(J):
            d += eta[k] ** 2 * blocks[k][3][om[k]] - eta[k] * b * blocks[k][2][0][om[k]]
            g += eta[k] * blocks[k][2][0][om[k]]; b += eta[k] * blocks[k][1][0][om[k]]
        be.append(b); ga.append(g); de.append(d)
    ze = [mp.expjpi(t / mp.pi) for t in th]
    return np.array([[complex((be[p] * (ga[q] - ga[p]) + de[q] - de[p]) / (ze[p] - ze[q])) if p != q else 0 for p in range(P)] for q in range(P)]) / P
X = Xmat(); O = np.zeros((P, P)); E = np.eye(2 * P)
A = np.block([[O, X], [X.conj().T, O]]); t2 = th + th
U = np.diag([complex(mp.expjpi(t / mp.pi)) for t in th])
VV = -9 / (2 * np.pi) * np.block([[O, U.conj()], [U, O]])
for j in (0, 1):
    N = mp.nint(mp.pi / 6 / ell[j])
    mult = np.zeros((2 * P, 2 * P), complex)          # mean over n<N of (z_out/z_in)^n - (z_out/z_in)^-n
    for o in range(2 * P):
        for i in range(2 * P):
            y = t2[o] - t2[i]
            if y == 0: continue
            D = lambda yy: (mp.expjpi(N * yy / mp.pi) - 1) / (mp.expjpi(yy / mp.pi) - 1) / N
            mult[o, i] = complex(D(y) - D(-y))
    u = np.ones(2 * P) / np.sqrt(2 * P)
    print("N_%d: (mean of V1^n A V1^-n - V1^-n A V1^n) tested on the constant vectors of the two blocks:" % (j + 1),
          np.round([(mult * A)[:P, P:].sum() / P, (mult * A)[P:, :P].sum() / P], 5), " target", round(-9 / (2 * np.pi), 5))
    for s in (0.05, 0.01, 0.002):
        Q = np.linalg.inv(E - 1j * s * A); W = (E + 1j * s * A) @ Q
        L = W @ (mult * W.conj().T)
        # weak limit is tested on vectors that do not depend on the last digit
        pj = np.kron(np.eye(2), np.kron(np.eye(4), np.ones((4, 4)) / 4)) if j == 1 else np.kron(np.eye(2), np.ones((P, P)) / P)
        d = pj @ (W.conj().T @ L + 2j * s * VV) @ pj
        print("   s=%.3f  ||compression of W*(means) + 2is V|| / s^2 = %.3f,  ||2sV|| = %.4f" % (s, np.linalg.norm(d, 2) / s ** 2, np.linalg.norm(2 * s * VV, 2)))
