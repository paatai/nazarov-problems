"""Small-tau lemma (rigorous, arb).

Lemma S.  Let 0<lam<1, eps = lam^-2 - 1, y in [1, sqrt3], 0 < tau <= ts < 1.  With
  F(y,tau) = Phi(y/sqrt(1+eps tau^2)) - [Phi(X(y,-tau)) + Phi(X(y,tau))]/2,
  K(y,ts)  = (1-ts^2)^{-3/2} [ y cosh(y ts/(1-ts^2))/(1-ts^2) - y^3/3 ]   (>= 0 for y <= sqrt3),
one has  F(y,tau) >= phi(y) tau^2 [ y eps/(2(1+eps)) - K(y,ts) tau^2/4 ].
Hence on a strip [y0,y1] subset [1,sqrt3]: if  y0 eps/(2(1+eps)) >= Kmax ts^2/4  with
Kmax >= sup_{y in [y0,y1]} K(y,ts), then F >= 0 for all y in the strip and 0 < tau <= ts.
"""
from flint import arb, ctx
import math

ctx.prec = 128


def K_ball(yball, ts):
    ts = arb(ts)
    om = 1 - ts * ts
    return (yball * (yball * ts / om).cosh() / om - yball ** 3 / 3) / om ** arb(1.5)


def strip_tau0(y0, y1, eps, sqrt3):
    """certified ts for strip [y0, min(y1,sqrt3)] (y0,y1 floats); returns float ts (exact) or 0."""
    yb = arb(y0).union(arb(y1)) if y1 < float(sqrt3.lower()) else arb(y0).union(sqrt3)
    lhs = arb(y0) * eps / (2 * (1 + eps))
    ts = 0.3
    for _ in range(60):          # ts <- sqrt(4 lhs / K(ts)); K increasing in ts -> converges from above
        Kb = K_ball(yb, ts)
        Kh = float(Kb.upper())
        if Kh <= 0:
            break
        ts = min(0.3, math.sqrt(4 * float(lhs.lower()) / Kh))
    ts = ts * 0.995
    while ts > 1e-12:
        if lhs - K_ball(yb, ts) * arb(ts) ** 2 / 4 > 0:
            return ts
        ts *= 0.99
    return 0.0


class SmallTau:
    def __init__(self, eps, width=0.002):
        self.sqrt3 = arb(3).sqrt()
        self.width = width
        self.y = []
        self.ts = []
        y = 1.0
        while y < float(self.sqrt3.upper()):
            y1 = y + width
            t = strip_tau0(y, y1, eps, self.sqrt3)
            # re-certify independently
            yb = arb(y).union(arb(min(y1, 1.7320508075688772)))
            if y1 >= float(self.sqrt3.lower()):
                yb = arb(y).union(self.sqrt3)
            lhs = arb(y) * eps / (2 * (1 + eps))
            assert t > 0 and lhs - K_ball(yb, t) * arb(t) ** 2 / 4 > 0
            self.y.append(y)
            self.ts.append(t)
            y = y1

    def tau0(self, ylo, yhi):
        """certified tau0 valid for all y in [ylo,yhi] intersect [1,sqrt3]; 0 if none."""
        ylo = max(ylo, 1.0)
        yhi = min(yhi, 1.7320508075688773)
        if ylo > yhi:
            return 1.0
        i0 = int(math.floor((ylo - 1.0) / self.width))
        i1 = int(math.floor((yhi - 1.0) / self.width))
        i0 = max(i0 - 1, 0)          # safety against float rounding of strip boundaries
        i1 = min(i1 + 1, len(self.ts) - 1)
        # strips [y_i, y_i + width] with y_i accumulated in floats: check coverage explicitly
        while i0 > 0 and self.y[i0] > ylo:
            i0 -= 1
        while i1 < len(self.ts) - 1 and self.y[i1] + self.width < yhi:
            i1 += 1
        return min(self.ts[i0:i1 + 1])


if __name__ == '__main__':
    import sys
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    lam = 1 - arb(2) ** (-p)
    eps = 1 / lam ** 2 - 1
    st = SmallTau(eps)
    print('p=%d eps=%s strips=%d' % (p, eps.str(8), len(st.ts)))
    for i in range(0, len(st.ts), 40):
        print('  y in [%.3f,%.3f]  tau0=%.6g  (asymptotic sqrt(2eps/(1-y^2/3))=%.6g)' % (
            st.y[i], st.y[i] + st.width, st.ts[i], math.sqrt(2 * float(eps) / max(1e-300, 1 - (st.y[i] + st.width) ** 2 / 3))))
    print('  last strip y=%.4f tau0=%.6g' % (st.y[-1], st.ts[-1]))
    print('  min tau0 = %.6g' % min(st.ts))
