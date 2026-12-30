# Curated by Paata Ivanisvili
"""Certified enclosure of the contact chain (Section 4).
Forward map: z_0 -> (T_1,l_1), T_1=T_0*yh, l_1=Rh/yh^4 at (1,1-2 z_0;T_0); then z_j solves gh(1,1-2z;T_j)=l_j on the branch where
gh decreases in z, and T_{j+1}=T_j*yh, l_{j+1}=Rh/yh^4 at (1,1-2 z_j;T_j).
By Lemma 4.2 T_j and b_j are monotone functions of z_0 as long as the previous points stay in the sets N_j.  The program finds
z^- < z^+ with l_n(z^-) > LP and l_n(z^+) < LM; so every chain has z_0 in (z^-,z^+), and T_j, z_j (j<n) lie between the values at z^-+.
Output: table ENC[j]=(T_lo,T_hi,z_lo,z_hi)."""
from scaled import *
import scaled
from flint import arb, ctx
ctx.prec = 700
scaled.S3 = arb(3).sqrt()
LM = arb("0.09"); LP = arb("0.43")
BR = {1: (0.84, 1.1), 2: (0.79, 1.05)}      # brackets for the branch of z_j
def step(T, z):
    Y2 = 1-2*z; r = yh(arb(1), Y2, T)
    return T*r, Rh(arb(1), Y2, T)/r**4
def solve_z(T, l, br):
    a, b = arb(br[0]), arb(br[1])
    fa = gh0(arb(1), 1-2*a, T)-l; fb = gh0(arb(1), 1-2*b, T)-l
    if fa < 0: return None                        # l above the values of gh on the branch
    if not (fa > 0 and fb < 0): raise RuntimeError((T.str(10),l.str(10),fa.str(10),fb.str(10)))
    for _ in range(420):
        c = arb(((a+b)/2).mid()); fc = gh0(arb(1), 1-2*c, T)-l
        if fc > 0: a = c
        elif fc < 0: b = c
        else: break
    return a.union(b)
def shoot(z0, n):
    T = scaled.S3-1; z = z0; out = [(T, z, None)]
    for j in range(1, n+1):
        T1, l1 = step(T, z)
        if l1 > LP: return out, 1, l1
        if l1 < LM: return out, -1, l1
        z1 = solve_z(T1, l1, BR.get(j, (0.77, 1.0)))
        if z1 is None: return out, 1, l1      # l1 above the maximum of gh: l1 too large
        T, z = T1, z1; out.append((T, z, l1))
    return out, 0, None
def run(n):
    a = arb("1.12"); b = arb("1.13")
    oa, sa, _ = shoot(a, n); ob, sb, _ = shoot(b, n)
    assert sa == 1 and sb == -1
    for it in range(400):
        c = arb(((a+b)/2).mid()); o, s, l = shoot(c, n)
        if s == 0: break
        if s == 1: a = c; oa = o
        else: b = c; ob = o
        if len(oa) >= n and len(ob) >= n: break
    return a, b, oa, ob
if __name__ == "__main__":
    N = 14
    a, b, oa, ob = run(N)
    print("z_0 in", a.str(40, radius=False), b.str(40, radius=False), len(oa), len(ob))
    tab = []
    psum = arb(0)
    for j in range(min(len(oa), len(ob))):
        T = oa[j][0].union(ob[j][0]); z = oa[j][1].union(ob[j][1])
        tab.append((T, z))
        if j < 11: print(j, "T", T.str(18), "z", z.str(18))
    import json
    from fractions import Fraction
    json.dump([[t.mid().str(60, radius=False), float(t.rad().upper())*1.01+1e-55, z.mid().str(60, radius=False), float(z.rad().upper())*1.01+1e-55] for t, z in tab[:11]], open("chain_enclosures.json", "w"), indent=0)
    # V_0 and c_*.  psi_j by the closed formula for j<=6, psi_j=T_j^5*psih for 7<=j<=10; for j>=11 : 0<psi_j<=0.01 T_j^5, T_{j+1}<=0.2006 T_j
    s3 = scaled.S3
    V = arb(0)
    for j, (T, z) in enumerate(tab[:11]):
        x = s3-T; y = x+2*T*z; m = (x+y)/2/(1+(T*z)**2).sqrt()
        V += arb(2)**(j+1)*(((Phi(x)+Phi(y))/2-Phi(m)) if j < 7 else T**5*scaled.psih(arb(1), 1-2*z, T))
    assert scaled.psih(arb(1), 1-2*(arb("0.79948").union(arb("0.79949"))), arb(0).union(arb("0.0000004"))) < arb("0.01")
    T11 = tab[10][0]*arb("0.2006")
    V += arb(0).union(arb(2)**12*arb("0.01")*T11**5/(1-2*arb("0.2006")**5))
    c = 1/(2*(Phi(arb(1))-V))
    print("c_* in", c.str(35))
    # uniform enclosures: if T_j<=Tm and z_{j+1} in [w1,w2] then lambda_{j+1}/T^4=gh(1,1-2z_{j+1};T_{j+1}) lies in G, and z_j in [v1,v2]
    # because Rh/yh^4 decreases in z (Lemma 4.1), is >G at v1 and <G at v2
    ctx.prec = 160
    def tail(Tm, w1, w2, v1, v2, nT=16, nz=20):
        G = None; Tm = arb(Tm); w1 = arb(w1); w2 = arb(w2); r = None
        for q in range(nz):
            zz = (w1+(w2-w1)*q/nz).union(w1+(w2-w1)*(q+1)/nz)
            g = scaled.gh(arb(1), 1-2*zz, arb(0).union(Tm)); G = g if G is None else G.union(g)
        for q in range(nT):
            t = (Tm*q/nT).union(Tm*(q+1)/nT); f = lambda w: Rh(arb(1), 1-2*arb(w), t)/yh(arb(1), 1-2*arb(w), t)**4
            assert f(v1) > G and f(v2) < G
            y = yh(arb(1), 1-2*arb(v1).union(arb(v2)), t); r = y if r is None else r.union(y)
        return G, r
    assert tab[7][0] < arb("0.00004") and tab[10][0] < arb("0.000000306")
    G, r = tail("0.00004", "0.7965", "0.8025", "0.79947", "0.7995"); print("j>=7 : z_j in [0.79947,0.7995], T_{j+1}/T_j in", r.str(8))
    G, r = tail("0.000000306", "0.79947", "0.7995", "0.7994812", "0.7994815"); print("j>=10: z_j in [0.7994812,0.7994815], T_{j+1}/T_j in", r.str(12), lo(r) > arb("0.200517"), hi(r) < arb("0.200520"))
