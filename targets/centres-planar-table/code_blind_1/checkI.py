# Curated by Paata Ivanisvili
# Rigorous ball arithmetic (Arb, python-flint) for the checks C1, C2 of Part I.
# m(k)=A(k)-2k-2q(0), q(0)=F(k,c)-F(k-eta,c)+int_eta^k (k-y)/sqrt(1-y^2) dy, c=eta(k-eta), F(v,c)=(v sqrt(v^2-c^2)+c^2 arccosh(v/c))/2.
# eta is enclosed by a sign change of the strictly increasing function G (Lemma I.1, tau=0).
from flint import arb, ctx
ctx.prec=200
def S(x): return arb(x)
def acosh(x): return (x+(x*x-1).sqrt()).log()
def G(e,k):
    c=e*(k-e); return 1-(1-e*e).sqrt()-c*(acosh(k/c)-acosh(1/e))
def eta(k):
    lo,hi=k.mid()/2+arb("1e-30"),k.mid()-arb("1e-30")
    for _ in range(150):
        mid=((lo+hi)/2).mid(); g=G(mid,k)
        if g>0: hi=mid
        elif g<0: lo=mid
        else: break
    assert G(lo,k)<0 and G(hi,k)>0
    return lo.union(hi)
def F(v,c): return (v*(v*v-c*c).sqrt()+c*c*acosh(v/c))/2
def data(k):
    e=eta(k); c=e*(k-e); ak,ae=k.asin(),e.asin()
    q=F(k,c)-F(k-e,c)+k*(ak-ae)+(1-k*k).sqrt()-(1-e*e).sqrt()
    m=2*(1-k*k).sqrt()-2*k*k.acos()-2*k-2*q
    L=2*k.acos()+2+2*((k*k-c*c).sqrt()-((k-e)**2-c*c).sqrt())+2*(ak-ae)
    return e,m,L
if __name__=="__main__":
    for s in ("0.38900467694","0.38900467695"): print("C1: m(%s) ="%s, data(arb(s))[1].str(12))
    for s in ("0.77724677","0.77724678","0.78"):
        e,m,L=data(arb(s)); print("C2: phi(%s)=2m+kL ="%s,(2*m+arb(s)*L).str(12))
    lo,hi=arb("0.77724677"),arb("0.77724678")
    # C3=pi k3/(2 L_{k3}), L_k non-increasing: pi lo/(2L(lo)) <= C3 <= pi hi/(2L(hi))
    print("C3 in [",(arb.pi()*lo/(2*data(lo)[2])).str(12),",",(arb.pi()*hi/(2*data(hi)[2])).str(12),"]")
    # sharper through C(k)=pi k^2/(4|m|) >= C3 for all k (I.9): upper bound
    print("C3 <=",(arb.pi()*lo**2/(4*(-data(lo)[1]))).str(14))
    print("constants: kappa0=",arb("0.78").asin().str(10),"2arccos(0.78)=",(2*arb("0.78").acos()).str(10),"(pi+2)k4/2<",((arb.pi()+2)*arb("0.38900467695")/2).str(10))
