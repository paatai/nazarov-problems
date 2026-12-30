# Curated by Paata Ivanisvili
"""Certificate (C2), Propositions 4.1 and 4.2: the contact chain.
Notation: T_0 = sqrt3-1, b_j = a_j + 2 T_j z_j, T_{j+1} = T_j yM(1,1-2z_j;T_j).  Boxes Z_j around approximate values (j < N) and Z_j = [0.799,0.8001] (j >= N).
Verified: for all (z_j) in the product of the boxes  Rh(1,1-2z;T_j) - gh(1,1-2z_{j+1};T_{j+1}) (T_{j+1}/T_j)^4  is > 0 at the left end and < 0 at the
right end z of Z_j, and R_b < 0 on Z_j.  So the map z -> z' of Proposition 4.1 sends the product of the boxes into itself.
Then: enclosures of T_j, z_j, Lam_j = g(a_j,b_j)/T_j^4, G_j = sum_l 2^{l+1} psi(a_{j+l},b_{j+l})/(phi(sqrt3)T_j^5), and c_* = 1/(2(Phi(1)-sum_j 2^{j+1}psi(a_j,b_j)))."""
import scaled
from scaled import *
N = 26
R_ = lambda S, z: S.RPg(ONE, 1-2*z)[0]
g_ = lambda S, z: S.RPg(ONE, 1-2*z)[2]
t_ = lambda S, z: S.yM(ONE, 1-2*z)
Rb_ = lambda S, z: S.slopes(ONE, 1-2*z)[1]
def approx():
    """floating point proposal for the chain"""
    z = [arb("1.12"), arb("0.91"), arb("0.829"), arb("0.806"), arb("0.801")]+[arb("0.79948")]*(N-4)
    for sweep in range(60):
        T = [(S3-1).mid()]; m = 0.0
        for j in range(N): T.append((T[j]*t_(Scale(T[j]), z[j])).mid())
        for j in range(N-1, -1, -1):
            S = Scale(T[j]); tg = (g_(Scale(T[j+1]), z[j+1])*(T[j+1]/T[j])**4).mid(); y = z[j]
            for _ in range(12):
                dz = ((R_(S, y)-tg)/(2*Rb_(S, y))).mid(); y = (y-dz).mid()
                if abs(float(dz)) < 1e-90: break
            m = max(m, abs(float((y-z[j]).mid()))); z[j] = y
        if m < 1e-85: return z
    return z
def run(verbose=True):
    old = scaled.ctx.prec; scaled.ctx.prec = 1200; z = approx()
    r = [arb("5e-5")*arb(30)**(-(N-1-j)) for j in range(N)]; r[2] = r[3]/6; r[1] = r[2]/3; r[0] = r[1]/12
    ZT = hull("0.799", "0.8001"); Z = [hull(z[j]-r[j], z[j]+r[j]) for j in range(N)]; T = [S3-1]; S = []
    for j in range(N): S.append(Scale(T[j])); T.append(T[j]*t_(S[j], Z[j]))
    for j in range(N):
        gn = g_(Scale(T[j+1]), Z[j+1] if j+1 < N else ZT)*t_(S[j], Z[j])**4
        assert R_(S[j], z[j]-r[j])-gn > 0 and R_(S[j], z[j]+r[j])-gn < 0 and Rb_(S[j], Z[j]) < 0
    F = Scale(T[N], True); gt = g_(F, ZT)*t_(F, ZT)**4                          # all j >= N at once, T in [0,T_N]
    assert R_(F, arb("0.799")) > gt and R_(F, arb("0.8001")) < gt and Rb_(F, ZT) < 0 and t_(F, ZT) < arb("0.2011")
    # G_j = 2 psih + 2 (T_{j+1}/T_j)^5 G_{j+1}; the bounded solution for j >= N lies in GT
    GT = hull("0.0815", "0.0825")
    for zz in cells("0.799", "0.8001", 40):
        v = 2*F.psih(ONE, 1-2*zz)+2*GT*t_(F, zz)**5; assert v > arb("0.0815") and v < arb("0.0825")
    G = [None]*N+[GT]
    for j in range(N-1, -1, -1): G[j] = 2*S[j].psih(ONE, 1-2*Z[j])+2*G[j+1]*t_(S[j], Z[j])**5
    for j in range(20, N): assert ZT.contains(Z[j])                             # used below for all j >= 20 at once
    # common enclosures for all j >= 10
    Zf = hull("0.7994812", "0.7994815"); Gf = hull("0.08197", "0.081975"); rl, ru = arb("0.200517"), arb("0.200520")
    for j in range(10, 20): assert Zf.contains(Z[j]) and Gf.contains(G[j]) and t_(S[j], Z[j]) > rl and t_(S[j], Z[j]) < ru
    F = Scale(T[20], True); zl, zu = arb("0.799"), arb("0.8001")
    for a, b in (("0.7993", "0.7996"), ("0.79947", "0.79950"), ("0.799480", "0.799483"), ("0.7994812", "0.7994815")):
        a = arb(a); b = arb(b); g = g_(F, hull(zl, zu))                        # the zero z_j of Rh - gh' ratio^4 is not in [zl,a], not in [b,zu]
        for c in cells(zl, a, 12): assert R_(F, c)-g*t_(F, c)**4 > 0
        for c in cells(b, zu, 12): assert R_(F, c)-g*t_(F, c)**4 < 0
        zl, zu = a, b
    v = 2*F.psih(ONE, 1-2*Zf)+2*GT*t_(F, Zf)**5; q = t_(F, Zf); assert v > arb("0.08197") and v < arb("0.081975") and q > rl and q < ru
    c = 1/(2*(PhiG(ONE)-G[0]*PH3*T[0]**5)); assert T[0] < 1 and c > 0
    if verbose:
        print("  j  T_j                      z_j                      Lam_j            G_j               T_{j+1}/T_j")
        for j in range(12): print("%3d  %-24s %-24s %-16s %-17s %s" % (j, T[j].str(18, radius=False), Z[j].str(18, radius=False), g_(S[j], Z[j]).str(12, radius=False), G[j].str(12, radius=False), t_(S[j], Z[j]).str(12, radius=False)))
        print("all j >= 10: z_j in [0.7994812,0.7994815], G_j in [0.08197,0.081975], T_{j+1}/T_j in [0.200517,0.200520]")
        print("c_* =", c.str(38)); print("(C2) CERTIFIED")
    scaled.ctx.prec = old
    return dict(T=T, z=Z, G=G, c=c, S=S, Lam=[g_(S[j], Z[j]) for j in range(12)], ratio=[t_(S[j], Z[j]) for j in range(12)])
if __name__ == "__main__": run()
