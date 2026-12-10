"""Lifted inf-projection minimizers for the U(T) coefficient problem (numerical evidence only).

Lifted space: Omega = T x {fibers m} x {+,-}, rho = mu x nu x counting.  (Gamma F)(., m, +) = P_{>=m} F,
(Gamma F)(., m, -) = P_{<m} F.  For f0 in L^2(T) the lambda -> 0 partial minimizer of
    I(g) = int_Omega Phi(g) d rho   subject to   Gamma^* g = f0,   Phi(z) = |z| arctan|z| - log(1+|z|^2)/2,
is g = grad Phi^*(Gamma F), where F maximizes the concave dual
    D(F) = Re <F, f0> - int_Omega Phi^*(Gamma F) d rho,   Phi^*(w) = -log cos|w|  (|w| < pi/2).
F is a trigonometric polynomial of degree <= Np (computational truncation); fibers m = -Np..Np+1 (tails of nu merged).
The circle is discretized by M equispaced points.  Newton's method with conjugate gradients (Hessian-vector products).
"""
import numpy as np


class Lifted:
    def __init__(self, Np, M, weights):
        self.Np = Np
        self.D = 2 * Np + 1
        self.M = M
        k = np.arange(-Np, Np + 1)
        p = np.arange(M)
        self.Z = np.exp(2j * np.pi * np.outer(k, p) / M)       # D x M
        self.Zc = np.conj(self.Z).T / M                          # M x D
        w = np.asarray(weights, float)
        assert w.shape == (self.D + 1,) and abs(w.sum() - 1) < 1e-12
        self.w = w

    # ---- linear maps -------------------------------------------------------------
    def lift(self, c):
        E = c[:, None] * self.Z
        C = np.cumsum(E[::-1], axis=0)[::-1]
        A = np.vstack([C, np.zeros((1, self.M), complex)])     # A[i] = P_{>= m_i} F, m_i = i - Np
        B = C[0][None, :] - A                                    # B[i] = P_{< m_i} F
        return A, B

    def adjoint(self, UA, UB):
        VA = (self.w[:, None] * UA) @ self.Zc                    # (D+1) x D
        VB = (self.w[:, None] * UB) @ self.Zc
        cA = np.cumsum(VA, axis=0)
        cB = np.cumsum(VB, axis=0)
        idx = np.arange(self.D)
        totB = cB[-1]
        return cA[idx, idx] + (totB - cB[idx, idx])

    # ---- convex conjugate ----------------------------------------------------------
    @staticmethod
    def phistar(w):
        return -np.log(np.cos(np.abs(w)))

    @staticmethod
    def gradphistar(w):
        r = np.abs(w)
        out = np.zeros_like(w)
        nz = r > 0
        out[nz] = np.tan(r[nz]) * w[nz] / r[nz]
        return out

    @staticmethod
    def hessphistar_apply(w, dw):
        r = np.abs(w)
        out = dw.copy()
        nz = r > 1e-14
        u = np.zeros_like(w)
        u[nz] = w[nz] / r[nz]
        dot = np.real(np.conj(u) * dw)
        sec2 = 1.0 / np.cos(r) ** 2
        tr = np.ones_like(r)
        tr[nz] = np.tan(r[nz]) / r[nz]
        out = sec2 * dot * u + tr * (dw - dot * u)
        out[~nz] = dw[~nz]
        return out

    # ---- objective (to minimize) E(F) = -Re<F,f0> + pen(F) ---------------------------
    def energy(self, c, f0):
        A, B = self.lift(c)
        if max(np.abs(A).max(), np.abs(B).max()) >= np.pi / 2 - 1e-13:
            return np.inf
        pen = np.sum(self.w[:, None] * (self.phistar(A) + self.phistar(B))) / self.M
        return -np.real(np.vdot(f0, c)) + pen

    def grad(self, c, f0):
        A, B = self.lift(c)
        return -f0 + self.adjoint(self.gradphistar(A), self.gradphistar(B))

    def hessvec(self, A, B, dc):
        dA, dB = self.lift(dc)
        return self.adjoint(self.hessphistar_apply(A, dA), self.hessphistar_apply(B, dB))

    def solve(self, f0, tol=1e-11, maxit=200, verbose=False):
        c = np.zeros(self.D, complex)
        for it in range(maxit):
            A, B = self.lift(c)
            gr = -f0 + self.adjoint(self.gradphistar(A), self.gradphistar(B))
            gnorm = np.linalg.norm(gr)
            if verbose:
                print(it, gnorm, np.abs(A).max())
            if gnorm < tol:
                break
            # CG on H d = -gr (real inner product Re vdot)
            d = np.zeros_like(c)
            r = -gr.copy()
            pdir = r.copy()
            rr = np.real(np.vdot(r, r))
            for _ in range(400):
                Hp = self.hessvec(A, B, pdir)
                alpha = rr / np.real(np.vdot(pdir, Hp))
                d += alpha * pdir
                r -= alpha * Hp
                rr_new = np.real(np.vdot(r, r))
                if np.sqrt(rr_new) < 1e-3 * min(1.0, gnorm) * gnorm:
                    break
                pdir = r + (rr_new / rr) * pdir
                rr = rr_new
            e0 = self.energy(c, f0)
            t = 1.0
            slope = np.real(np.vdot(gr, d))
            while True:
                e1 = self.energy(c + t * d, f0)
                if e1 <= e0 + 1e-4 * t * slope:
                    break
                t *= 0.5
                if t < 1e-12:
                    break
            c = c + t * d
        A, B = self.lift(c)
        return c, A, B, gnorm

    def stats(self, c, A, B, f0):
        gA, gB = self.gradphistar(A), self.gradphistar(B)
        resid = np.linalg.norm(self.adjoint(gA, gB) - f0)
        W = self.w[:, None]
        def mom(fun):
            return float(np.sum(W * (fun(np.abs(gA)) + fun(np.abs(gB)))) / self.M)
        out = dict(
            resid=resid,
            L1=mom(lambda x: x),
            L2=mom(lambda x: x ** 2),
            m15=mom(lambda x: x ** 1.5),
            Ig=mom(lambda x: x * np.arctan(x) - 0.5 * np.log1p(x ** 2)),
            maxw=float(max(np.abs(A).max(), np.abs(B).max())),
            maxg=float(max(np.abs(gA).max(), np.abs(gB).max())),
        )
        # per-fiber L2 mass (unweighted) to detect concentration
        out['fiber_L2'] = (np.mean(np.abs(gA) ** 2, axis=1) + np.mean(np.abs(gB) ** 2, axis=1))
        return out


def weights(kind, Np, theta=0.9):
    m = np.arange(-Np, Np + 2)
    if kind == 'uniform':
        w = np.ones(len(m))
    elif kind == 'geometric':
        # nu_m proportional to theta^{|m - 1/2|} on Z, tails merged into the end fibers
        mm = np.arange(-Np - 2000, Np + 2002)
        full = theta ** np.abs(mm - 0.5)
        full /= full.sum()
        w = np.zeros(len(m))
        for j, mj in enumerate(mm):
            i = min(max(mj, -Np), Np + 1) + Np
            w[i] += full[j]
        return w
    elif kind == 'cauchy':
        mm = np.arange(-Np - 200000, Np + 200002)
        full = 1.0 / (1.0 + (mm - 0.5) ** 2)
        full /= full.sum()
        w = np.zeros(len(m))
        lo = np.clip(mm, -Np, Np + 1) + Np
        np.add.at(w, lo, full)
        return w
    else:
        raise ValueError(kind)
    return w / w.sum()


def test_function(kind, N, Np, rng=None, K=0):
    """Real f0 with ||f0||_2 = 1 and spectrum in [-N, N] (optionally modulated by 2cos(K theta))."""
    D = 2 * Np + 1
    c = np.zeros(D, complex)
    k = np.arange(-N, N + 1)
    if kind == 'dirichlet':
        v = np.ones(len(k), complex)
    elif kind == 'random':
        a = rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)
        a[0] = a[0].real
        v = np.concatenate([np.conj(a[:0:-1]), a])
    elif kind == 'sgn':
        v = np.zeros(len(k), complex)
        odd = (k % 2 != 0)
        v[odd] = 2.0 / (1j * np.pi * k[odd])
    elif kind == 'fejer':
        v = (1 - np.abs(k) / (N + 1)).astype(complex)
    else:
        raise ValueError(kind)
    c[k + Np] = v
    if K:
        c2 = np.zeros(D, complex)
        c2[:-K] += c[K:]
        c2[K:] += c[:-K]
        c = c2
    return c / np.linalg.norm(c)
