# Curated by Paata Ivanisvili
"""Certified existence and enclosure of the contact chain 1 = a_0 < a_1 < a_2 < ... -> sqrt 3:
     a_{j+1} = M(a_j,b_j),  b_j = a_j + 2 T_j z_j,  T_j = sqrt3 - a_j,  R(a_j,b_j) = g(a_{j+1},b_{j+1})  for all j >= 0.
Method: boxes Z_j around approximate values (j < N) and Z_j = [0.799, 0.8001] (j >= N).  The map that replaces z_j by the
solution z of  Rhat(T_j,z) = ghat(T_{j+1},z_{j+1}) (T_{j+1}/T_j)^4  sends the product of the boxes into itself (sign tests at
the end points, monotonicity of R in b on the boxes); the Schauder-Tychonoff theorem gives a fixed point.
Also: V_j = sum_{l>=0} 2^{l+1} psi(a_{j+l},b_{j+l}) and c_* = 1/(2(Phi(1)-V_0)).
"""
import sys
import zonelib as zl
from zonelib import *
N = 24            # tight boxes for j < N
ONE = arb(1)

def Rz(T, z):
    return RP(T, ONE, 1 - 2 * z)[0]

def gz(T, z):
    """ghat(T,z); mean value form in z for small balls"""
    z = arb(z); zc = z.mid()
    r, p = RP(T, ONE, 1 - 2 * zc)
    D = derivs(T, ONE, 1 - 2 * z)
    return r - p + 2 * (D[1] - D[3]) * (z - zc)

def tz(T, z):
    return thm(T, ONE, 1 - 2 * z)

def Rbz(T, z):
    return derivs(T, ONE, 1 - 2 * z)[1]

def approx_chain(sweeps=26):
    z = [arb("0.79948132645435")] * (N + 1)
    z[0] = arb("1.1227705739155690189"); z[1] = arb("0.91168106329160818315"); z[2] = arb("0.82895303216851505811")
    z[3] = arb("0.80590818149518289207"); z[4] = arb("0.80079521158534236444"); z[5] = arb("0.79974584317771720321")
    for it in range(sweeps):
        T = [(zl.S3 - 1).mid()]
        for i in range(N):
            T.append((T[i] * tz(T[i], z[i])).mid())
        mx = 0
        for i in range(N - 1, -1, -1):
            target = (gz(T[i + 1], z[i + 1]) * (T[i + 1] / T[i]) ** 4).mid()
            zi = z[i]
            for k in range(8):
                dz = ((Rz(T[i], zi) - target) / (2 * Rbz(T[i], zi))).mid()
                zi = (zi - dz).mid()
                if abs(float(dz)) < 1e-70: break
            mx = max(mx, abs(float(zi - z[i])))
            z[i] = zi
        if mx < 1e-62: break
    return z

def tail_intervals(TN, verbose=True):
    """for all j >= N1 at once (T in [0,TN]): refined enclosures of z_j and of V_j/(phi(sqrt3)T_j^5)"""
    zlo, zhi = arb("0.799"), arb("0.8001")
    ok = True
    for (a, b) in (("0.79940", "0.79956"), ("0.799481", "0.799482"), ("0.7994812", "0.7994815")):
        Zo = hull(zlo, zhi); a = arb(a); b = arb(b)
        ra = tz(TN, Zo)
        gt = gz(TN, Zo)
        # R(T,z) = g(T',z') (T'/T)^4 with z' in Zo; ratio^4 evaluated at the end points of the new interval, monotone cells
        def f(z):
            return Rz(TN, z) - gt * tz(TN, z) ** 4
        good = bool(f(a) > 0) and bool(f(b) < 0)
        for k in range(8):       # no root outside [a,b] in the old interval
            z1 = zlo + (a - zlo) * k / 8; z2 = zlo + (a - zlo) * (k + 1) / 8
            good = good and bool(Rz(TN, z2) - gt * tz(TN, z1) ** 4 > 0)
            z1 = b + (zhi - b) * k / 8; z2 = b + (zhi - b) * (k + 1) / 8
            good = good and bool(Rz(TN, z1) - gt * tz(TN, z2) ** 4 < 0)
        ok = ok and good
        zlo, zhi = a, b
    Zf = hull(zlo, zhi)
    v0, v1 = arb("0.0818"), arb("0.0822")
    for (a, b) in (("0.08197", "0.081975"),):
        v = 2 * psi(TN, ONE, 1 - 2 * Zf) + 2 * hull(v0, v1) * tz(TN, Zf) ** 5
        a = arb(a); b = arb(b)
        ok = ok and bool(v > a) and bool(v < b)
    rat = tz(TN, Zf)
    ok = ok and bool(rat > arb("0.200517")) and bool(rat < arb("0.200520"))
    if verbose:
        print("tail j >= 18: z_j in [0.7994812,0.7994815], V_j/(phi T_j^5) in [0.08197,0.081975], T_{j+1}/T_j in [0.200517,0.200520]:", ok)
    return ok

def run(verbose=True, prec=260):
    zl.init(prec)
    z = approx_chain()
    ZT = hull("0.799", "0.8001")
    dl = [arb("1e-4") * arb(30) ** (-(N - 1 - j)) for j in range(N)]
    dl[2] = dl[3] / 6; dl[1] = dl[2] / 3; dl[0] = dl[1] / 12
    Z = [hull(z[j].mid() - dl[j], z[j].mid() + dl[j]) for j in range(N)]
    T = [zl.S3 - 1]
    for j in range(N):
        T.append(T[j] * tz(T[j], Z[j]))
    ok = True
    for j in range(N):
        zn = Z[j + 1] if j + 1 < N else ZT
        rat = tz(T[j], Z[j])
        gn = gz(T[j + 1], zn) * rat ** 4
        a = Rz(T[j], z[j].mid() - dl[j]) - gn
        b = Rz(T[j], z[j].mid() + dl[j]) - gn
        good = bool(a > 0) and bool(b < 0) and bool(Rbz(T[j], Z[j]) < 0)
        ok = ok and good
        if verbose and (j < 11 or not good):
            print("j=%2d  z=%s  T=%s  radius of the box %s  %s" % (j, z[j].str(22, radius=False), T[j].str(18, radius=False), dl[j].str(3, radius=False), good))
    TN = hull(0, T[N].upper())
    gt = gz(TN, ZT) * tz(TN, ZT) ** 4
    tail = bool(Rz(TN, arb("0.799")) > gt) and bool(Rz(TN, arb("0.8001")) < gt) and bool(Rbz(TN, ZT) < 0) \
        and bool(tz(TN, ZT) < arb("0.2011")) and bool(tz(TN, ZT) > arb("0.1998"))
    ok = ok and tail
    # V_j/(phi(sqrt3) T_j^5) in [0.0818,0.0822] for j >= N
    VT = hull("0.0818", "0.0822"); vt = True
    for k in range(22):
        zz = hull(arb("0.799") + arb("0.00005") * k, arb("0.799") + arb("0.00005") * (k + 1))
        v = 2 * psi(TN, ONE, 1 - 2 * zz) + 2 * VT * tz(TN, zz) ** 5
        vt = vt and bool(v > arb("0.0818")) and bool(v < arb("0.0822"))
    ok = ok and vt
    N1 = 18                                   # j >= N1: all Z_j lie in [0.799,0.8001]
    ok = ok and all(ZT.contains(Z[j]) for j in range(N1, N))
    ok = tail_intervals(hull(0, T[N1].upper()), verbose) and ok
    V = [None] * (N + 1); V[N] = VT          # scaled values V_j/(phi(sqrt3)T_j^5)
    for j in range(N - 1, -1, -1):
        V[j] = 2 * psi(T[j], ONE, 1 - 2 * Z[j]) + 2 * V[j + 1] * tz(T[j], Z[j]) ** 5
    # the enclosures for 10 <= j < N1 lie in the same intervals
    Zf = hull("0.7994812", "0.7994815"); Vf = hull("0.08197", "0.081975")
    for j in range(10, N1):
        ok = ok and Zf.contains(Z[j]) and Vf.contains(V[j]) and bool(tz(T[j], Z[j]) > arb("0.200517")) and bool(tz(T[j], Z[j]) < arb("0.200520"))
    cstar = 1 / (2 * (Phi(ONE) - V[0] * zl.PH3 * T[0] ** 5))
    if verbose:
        print("tail boxes j >= %d (T_%d <= %s): %s;  V tail: %s" % (N, N, T[N].upper().str(4), tail, vt))
        print("c_* =", cstar.str(45))
        print("CHAIN CERTIFIED:", ok)
    return dict(ok=ok, Z=Z, T=T, V=V, c=cstar)

if __name__ == "__main__":
    d = run()
    for j in range(0, 13):
        print("T_%-2d = %s   ratio T_{j+1}/T_j = %s   V_j/(phi(sqrt3)T_j^5) = %s   lambda(a_j)/T_j^4 = %s" % (j, d['T'][j].str(20),
              (d['T'][j + 1] / d['T'][j]).str(12), d['V'][j].str(12), gz(d['T'][j], d['Z'][j]).str(12)))
