# End-to-end check of Sections 8 and 9: for the long bodies with exact spherical ends (profile of longbody_B.py) the zero of the 2x2 determinant of the
# pole conditions is compared with the change of sign of the determinant of the full mode-4 block on the sphere (Galerkin method of pairs_B.py, no
# condition at the pole is used). The bodies are only C^{1,1}, so the Galerkin method converges algebraically.
import numpy as np
from scipy.special import erf
from scipy.optimize import brentq
import pairs_B as pb

sp = np.sqrt(np.pi)


class Capsule(pb.Problem):
    c = 6.0

    def gamma(self, w):
        c = self.c
        z, dz, r, dr = self.y3 / pb.ETA, self.dy3 / pb.ETA, self.rho, self.dr
        sg, z = np.sign(z), np.abs(z)
        dz = dz * sg
        p0, p1 = (1 - w) * sp / 2 + w * sp / 4, 0.5
        nu, th = 1 - p1 / c ** 2, p0 / c ** 2
        h = np.hypot(nu, th)
        Rc = (1 - th * c) / h
        vc = (c + Rc * th / h) / (Rc * nu / h)
        v = z / r
        E = np.exp(-v * v)
        q = (1 - w) * (v * sp / 2 * erf(v) - (1 - E) / 2) + w * (v * (sp / 4 * erf(v) - v / 2 * E) - (1 - (1 + v * v) * E) / 2)
        q1 = (1 - w) * sp / 2 * erf(v) + w * (sp / 4 * erf(v) - v / 2 * E)
        G, G1 = 1 + q / c ** 2, q1 / c ** 2
        A, As = r * G, (G - v * G1) * dr + G1 * dz
        n2 = r * r + z * z
        with np.errstate(invalid='ignore'):
            t = (c * z + np.sqrt(Rc ** 2 * n2 - (c * r) ** 2)) / n2          # t x lies on the sphere with centre (0,0,c)
        nr, nz = t * r, t * z - c                                            # normal (times Rc); grad Gamma = n/(n.X), X = t x
        d = nr * t * r + nz * t * z
        S, Ss = 1 / t, (nr * dr + nz * dz) / d
        s = v > vc
        return np.where(s, S, A), np.where(s, Ss, As)


if __name__ == '__main__':
    for c, eta, target in ((6.0, 0.35, 0.6087), (12.0, 0.2, 0.8587)):
        Capsule.c, pb.ETA = c, eta
        for lmax in (40, 60, 80, 120, 160):
            P = Capsule(1., 1., [4], lmax, nz=lmax + 40, M=12 * lmax + 400, single=True)
            f = lambda w: (lambda A: np.linalg.slogdet(A)[0] * np.linalg.svd(A)[1][-1])(P.linear(w))
            print('c = %4.1f lmax = %3d: determinant changes sign at w = %.4f   (pole conditions: %.4f);  sign(det)*smallest singular value at w = 0.4, 1.1: %+.4f %+.4f'
                  % (c, lmax, brentq(f, 0.4, 1.1, xtol=1e-6), target, f(0.4), f(1.1)), flush=True)
