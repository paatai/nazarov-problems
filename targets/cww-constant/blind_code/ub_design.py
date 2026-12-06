"""Design (floating point, LP) of an explicit supersolution S = min(Bt, T) giving an upper bound on c.

Bt(x) = 1 on (-inf,0], 1/(1+x^2) on [0,inf)  (Cantelli supersolution, non-computer-assisted).
T(x)  = sigma(Phi(x)) on [x_E, x*], sigma a Chebyshev polynomial in v=(u-u*)/(u_E-u*), u=Phi(x);
T(x)  = C*Phi(x) on [x*, inf).
Only the Bellman inequality at middle points where T < Bt has to be checked (elsewhere S = Bt).
"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import linprog
from explore1 import Phi


def Bt(y):
    y = np.asarray(y, float)
    return np.where(y <= 0, 1.0, 1.0 / (1.0 + y * y))


def X(x, t):
    return (x + t) / np.sqrt(1.0 - t * t)


class Design:
    def __init__(self, deg=10, xc=1.02, xE=0.80, xs=1.80, tau0=0.08):
        self.deg, self.xc, self.xE, self.xs, self.tau0 = deg, xc, xE, xs, tau0
        self.us, self.uE = Phi(xs), Phi(xE)

    def v(self, x):
        return (Phi(x) - self.us) / (self.uE - self.us)

    def basis(self, x, der=0):
        """rows: d^der sigma/du^der at u=Phi(x) as linear map of Chebyshev coeffs (in w=2v-1)."""
        w = 2.0 * self.v(np.atleast_1d(x)) - 1.0
        V = Ch.chebvander(w, self.deg)
        if der == 0:
            return V
        n = self.deg + 1
        D = np.zeros((n, n))
        for j in range(n):
            e = np.zeros(n); e[j] = 1.0
            d = Ch.chebder(e, der)
            D[:len(d), j] = d
        scale = (2.0 / (self.uE - self.us)) ** der
        return V @ D * scale

    def build(self, nx=160, nt=160, m=1e-5, kappa=0.02, kink=0.02):
        n = self.deg + 1
        nv = n + 1                      # coeffs + C
        A, b = [], []

        def add(row_coef, row_C, rhs):  # row_coef.a + row_C*C <= rhs
            A.append(np.concatenate([row_coef, [row_C]])); b.append(rhs)

        Aeq, beq = [], []
        # sigma(u*) = C u*
        Aeq.append(np.concatenate([self.basis(self.xs)[0], [-self.us]])); beq.append(0.0)
        # T(xc) = Bt(xc)
        Aeq.append(np.concatenate([self.basis(self.xc)[0], [0.0]])); beq.append(float(Bt(self.xc)))
        # sigma'(u*) <= C - kink
        add(self.basis(self.xs, 1)[0], -1.0, -kink)
        # concavity sigma'' <= -kappa on the whole design range
        xg = np.linspace(self.xE, self.xs, 400)
        for r in self.basis(xg, 2):
            add(r, 0.0, -kappa)
        # T >= Bt on [xE, xc], T <= Bt on [xc, xs]
        for x in np.linspace(self.xE, self.xc, 60)[:-1]:
            add(-self.basis(x)[0], 0.0, -float(Bt(x)))
        for x in np.linspace(self.xc, self.xs, 200)[1:]:
            add(self.basis(x)[0], 0.0, float(Bt(x)))
        # T_ext >= C Phi on [xs, xs+0.25]  (polynomial continuation beyond u*)
        for x in np.linspace(self.xs, self.xs + 0.25, 60)[1:]:
            add(-self.basis(x)[0], Phi(x), 0.0)
        # Bellman at middle x in [xc, xs], tau in [tau0, 1)
        xs_ = np.linspace(self.xc, self.xs, nx)
        ts = np.concatenate([np.linspace(self.tau0, 0.9, nt), 1 - np.geomspace(0.1, 1e-5, 40)])
        for x in xs_:
            for t in ts:
                row = -self.basis(x)[0].copy(); rC = 0.0; rhs = -m
                for y in (X(x, -t), X(x, t)):
                    if y < self.xc:
                        rhs -= 0.5 * float(Bt(y))
                    elif y <= self.xs:
                        row += 0.5 * self.basis(y)[0]
                    else:
                        rC += 0.5 * Phi(y)
                add(row, rC, rhs)
        self.A, self.b = np.array(A), np.array(b)
        self.Aeq, self.beq = np.array(Aeq), np.array(beq)

    def solve(self):
        n = self.deg + 1
        cobj = np.zeros(n + 1); cobj[-1] = 1.0
        res = linprog(cobj, A_ub=self.A, b_ub=self.b, A_eq=self.Aeq, b_eq=self.beq,
                      bounds=[(None, None)] * (n + 1), method="highs")
        self.res = res
        if res.status == 0:
            self.coef, self.C = res.x[:-1], res.x[-1]
        return res

    # ---------- evaluation ----------
    def T(self, x):
        x = np.asarray(x, float)
        out = self.C * Phi(x)
        inside = x <= self.xs
        out = np.where(inside, self.basis(np.where(inside, x, self.xs)) @ self.coef, out)
        return out

    def S(self, y):
        y = np.asarray(y, float)
        Tv = np.where(y >= self.xE, self.T(np.maximum(y, self.xE)), np.inf)
        return np.minimum(Bt(y), Tv)

    def check(self, nx=1500, nt=3000):
        xs_ = np.linspace(self.xc, self.xs, nx)
        ts = np.concatenate([np.linspace(1e-4, 0.999, nt), 1 - np.geomspace(1e-3, 1e-9, 200)])
        Xg, Tg = np.meshgrid(xs_, ts, indexing="ij")
        F = self.S(Xg) - 0.5 * (self.S(X(Xg, -Tg)) + self.S(X(Xg, Tg)))
        i = np.unravel_index(np.argmin(F / np.maximum(Tg, 1e-300) ** 2), F.shape)
        j = np.unravel_index(np.argmin(np.where(Tg >= self.tau0, F, np.inf)), F.shape)
        return F, (Xg[i], Tg[i], F[i]), (Xg[j], Tg[j], F[j])


if __name__ == "__main__":
    deg = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    xc = float(sys.argv[2]) if len(sys.argv) > 2 else 1.02
    d = Design(deg=deg, xc=xc)
    d.build()
    r = d.solve()
    print("status", r.status, r.message)
    if r.status == 0:
        print(f"deg={deg} xc={xc}: C = {d.C:.8f}")
        F, worst_rel, worst_big = d.check()
        print("worst F/tau^2:", worst_rel, " worst F (tau>=tau0):", worst_big)
        np.save(f"/tmp/ub_coef_{deg}_{xc}.npy", np.concatenate([d.coef, [d.C]]))
