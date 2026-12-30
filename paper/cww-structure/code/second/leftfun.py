# Curated by Paata Ivanisvili
"""Lemma 4.1 (certified part).  For a point a with T=s3-a and b=a+2Tz put (unit T, so Y1=1, Y2=1-2z)
  G(z,T)=gh(1,1-2z;T),  yh(z,T), lam'(z,T)=Rh/yh^4,
  K(z,T,r)=(-rb+Jh r)/(Mb-r(pa+rb)/sqrt d)/yh^3,   r in [0,1/K0(prev)]  (r=0 for a=1).
Checked for every listed T-range and all z in [z1,z2]:
  0.09<G<0.48 (only for j>=1), lam'(z1,T)>0.48, lam'(z2,T)<0.09, K>=K0, Mb>0, Mb-r(pa+rb)/sqrt d>0, 1+r(ra-pa)>0,
  r|rb-pb|/(Mb-r(pa+rb)/sqrt d)<1/10, |T dG/dT|<10."""
import json
from scaled import *
from flint import ctx
ctx.prec = 120
LM = arb("0.09"); LP = arb("0.48")
def load_chain():
    tab = json.load(open("chain_enclosures.json"))
    T = [arb(t[0], t[1]) for t in tab]; z = [arb(t[2], t[3]) for t in tab]
    T[0] = S3-1
    return T, z
def check(T, z1, z2, r, n):
    """returns min K, min and max of yh"""
    one = arb(1); z1 = arb(z1); z2 = arb(z2)
    def lamp(z):
        Y2 = 1-2*z; return Rh(one, Y2, T)/yh(one, Y2, T)**4
    assert lamp(z1) > LP and lamp(z2) < LM, (lamp(z1), lamp(z2))
    kmin = None
    for i in range(n):
        z = (z1+(z2-z1)*i/n).union(z1+(z2-z1)*(i+1)/n); Y2 = 1-2*z
        ra, rb, pa, pb, Jh, Ma, Mb, d = slopes(one, Y2, T)
        y = yh(one, Y2, T)
        if r is not None:
            G = gh(one, Y2, T); assert G > LM and G < LP, G
            assert abs((pa-ra)+Y2*(pb-rb)-4*G) < 10           # T*dG/dT (from the scaling rule)
            rr = arb(0).union(r); assert 1+rr*(ra-pa) > 0
        else: rr = arb(0)
        den = Mb-rr*(pa+rb)/d.sqrt(); assert den > 0 and Mb > 0
        assert rr*abs(rb-pb)/den < arb("0.1")             # |dA/dx|<1/10
        K = (-rb+Jh*rr)/den/y**3
        kl = lo(K)
        kmin = kl if kmin is None or kl < kmin else kmin
    return kmin
if __name__ == "__main__":
    T, z = load_chain()
    K0 = {}
    rows = []
    # j=0 : a=1
    k = check(T[0], "1.1221", "1.1256", None, 40); K0[1] = k
    rows.append((1, "T=sqrt3-1", k))
    for j in range(1, 6):
        nT = {1: 60, 2: 20, 3: 6}.get(j, 2); k = None
        for q in range(nT):                       # subdivision of the T-range
            TT = T[j]*I(arb("0.996")+arb("0.006")*q/nT, arb("0.996")+arb("0.006")*(q+1)/nT)
            kk = check(TT, z[j]-arb("0.003"), z[j]+arb("0.003"), 1/arb(130), 40)
            k = kk if k is None or kk < k else k
        K0[j+1] = k
        rows.append((j+1, "T in T_%d*[0.996,1.002]" % j, k))
    TT = I(0, "0.0002")
    k = check(TT, arb("0.7965"), arb("0.8025"), 1/arb(130), 40); K0[7] = k
    rows.append((7, "T in [0,0.0002] (all i>=7)", k))
    out = {}
    for i, s, k in rows:
        print("N_%d : slope constant K0 >= %s   (%s)" % (i, arb(k).str(8, radius=False), s))
        out[str(i)] = float(k)*(1-1e-12)
        assert k > 130
    json.dump(out, open("left_slopes.json", "w"))
    print("CERTIFIED")
