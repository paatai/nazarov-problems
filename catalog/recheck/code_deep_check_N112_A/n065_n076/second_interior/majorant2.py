# Curated by Paata Ivanisvili
"""(12.2): U(eta min(u,1))<=Xq^2+Y(u-q)^2+2Bq(u-q)+Cq^4+Fq^3+Jq^2(u-q) for all real q,u; U(x)=-log(1-x)-x.
Own proof: for u in a cell the polynomial in q is C q^4+g q^3+(k+Ju)q^2-2hu q+(Y-r)u^2, r>=U/u^2; matrix in (q^2,q,u): [[C,g/2,Cv],[g/2,k+(J-2Cv)u,-h],[Cv,-h,Y-r]], v rational, one for each cell; it is positive definite at both ends of the cell (its leading minors are affine in u), g=F-J, h=Y-B, k=X+Y-2B."""
from consts import *
import numpy as np
def U_(x): return -(1-x).log()-x
def proved(eta, co, top=80, depth=16):
    X, Y, B, C, F, J = co; e = arb(eta); g, h, k = F-J, Y-B, X+Y-2*B
    if not (C > 0 and Y > 0): return False
    fl = lambda z: int(z.p)/int(z.q); Cf, Yf, gf, hf, kf, Jf = map(fl, (C, Y, g, h, k, J))
    def rr(a, b):          # sup U(eta min(u,1))/u^2 on [a,b]; U(x)/x^2 increases
        if b == 0: return hi(e*e/2)
        if b <= 1: return hi(U_(e*arb(b))/arb(b)**2)
        return hi(U_(e)/arb(a)**2)
    st = [(fmpq(a), fmpq(b), 0) for a, b in ((-top, -20), (-20, -5), (-5, -2), (-2, -1), (-1, fmpq(-1, 2)), (fmpq(-1, 2), 0), (0, fmpq(1, 4)), (fmpq(1, 4), fmpq(1, 2)), (fmpq(1, 2), 1), (1, 2), (2, 5), (5, 20), (20, top))]
    def ok_cell(a, b, R, v):
        """matrix in (q^2+..): [[C,g/2,Cv],[g/2,k+(J-2Cv)u,-h],[Cv,-h,Y-R]]: value at (q^2,q,u) equals the polynomial minus R u^2"""
        for u in (a, b):
            m11, m12, m13, m22, m23, m33 = arb(C), arb(g)/2, arb(C*v), arb(k+(J-2*C*v)*u), arb(-h), arb(Y)-R
            d1 = m11*m22-m12*m12; det = m11*(m22*m33-m23**2)-m12*(m12*m33-m23*m13)+m13*(m12*m23-m22*m13)
            if not (bool(d1 > 0) and bool(det > 0)): return False
        return True
    def choose(a, b, R):
        a, b, R = fl(a), fl(b), float(R); lim = math.sqrt(max(Yf-R, 1e-12)/Cf); vs = np.linspace(-lim, lim, 401); best = None
        for u in (a, b): p = kf+(Jf-2*Cf*vs)*u; det = Cf*(p*(Yf-R)-hf*hf)-gf/2*(gf/2*(Yf-R)+hf*Cf*vs)+Cf*vs*(-gf/2*hf-p*Cf*vs); w = np.where(Cf*p > gf*gf/4, det, -1e9); best = w if best is None else np.minimum(best, w)
        i = int(best.argmax()); v0, st_ = vs[i], vs[1]-vs[0]
        def val(v):
            w = 1e9
            for u in (a, b): p = kf+(Jf-2*Cf*v)*u; w = min(w, Cf*(p*(Yf-R)-hf*hf)-gf/2*(gf/2*(Yf-R)+hf*Cf*v)+Cf*v*(-gf/2*hf-p*Cf*v) if Cf*p > gf*gf/4 else -1e9)
            return w
        for _ in range(40):          # local refinement (concave function of v near the maximum)
            v0 = max((v0-st_, v0, v0+st_), key=val); st_ *= .7
        return fmpq(int(round(v0*10**9)), 10**9)
    while st:
        a, b, dp = st.pop(); R = rr(a, b)
        if ok_cell(a, b, R, choose(a, b, R)): continue
        if dp > depth: return False
        c = (a+b)/2; st += [(a, c, dp+1), (c, b, dp+1)]
    # |u|>=top: v=J/(2C), the matrix does not depend on u; r=max(U(-eta top),U(eta))/top^2
    R = mx(U_(-e*top), U_(e))/top**2; return ok_cell(fmpq(0), fmpq(0), R, J/(2*C))
