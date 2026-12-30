# Curated by Paata Ivanisvili
# Theorem 16 (every component of S has length >= |S|/4; q=3,4): numerical inputs.
# |S|=1, sorted gaps g1<=gam<=del (g1=0 for q=3); tau = bound for g1 (q=4).
import mpmath as mp, sys
from thm13b import Dlow
mp.mp.dps=30
M=mp.mpf
def sigma(S):
    """1-2 max u_S by hyperelliptic integrals (tanh-sinh); S = list of intervals"""
    S=[(M(a),M(b)) for a,b in S]; e=[y for s in S for y in s]; k=len(S)
    def I(m,a,b,up=None):
        oth=[y for y in e if y!=a and y!=b]; up=mp.pi if up is None else up
        def f(t):
            x=(a+b)/2-(b-a)/2*mp.cos(t); p=M(1)
            for y in oth: p*=(x-y)
            return x**m/mp.sqrt(abs(p))
        return mp.quad(f,[0,up/1000,up/50,up/8,up/2,7*up/8,49*up/50,999*up/1000,up])
    A=mp.matrix(k,k);r=mp.matrix(k,1)
    for j,(a,b) in enumerate(S):
        for m in range(k): A[j,m]=I(m,a,b)
        r[j]=-I(k,a,b)
    c=mp.lu_solve(A,r); P=lambda x:x**k+sum(c[m]*x**m for m in range(k)); H=[]
    for j,(a,b) in enumerate(S):
        lo,hi=a,b; slo=mp.sign(P(lo))
        if slo==mp.sign(P(hi)): raise ValueError('no sign change')
        for _ in range(90):
            mid=(lo+hi)/2
            if mp.sign(P(mid))==slo: lo=mid
            else: hi=mid
        x=(lo+hi)/2; up=mp.acos(((a+b)/2-x)/((b-a)/2))
        H.append(abs(I(k,a,b,up)+sum(c[m]*I(m,a,b,up) for m in range(k))))
    return 1-2*max(H)
def canon(lam,ga,de):
    "(lam | ga | 1-2 lam | de | lam)"
    lam,ga,de=M(lam),M(ga),M(de); m=1-2*lam
    return [(M(0),lam),(lam+ga,lam+ga+m),(lam+ga+m+de,2*lam+ga+m+de)]
r=lambda t:((1+2*t)/mp.pi)*mp.log(mp.cot(mp.pi*t/(2*(1+2*t))))
Th=lambda t:(2/mp.pi)*(1+t)*mp.log(mp.cot(mp.pi*t/(4*(1+t))))
tau=M('.00062')
def G(ep):
    "least del with L r(del/L)<=1-1.5 ep, L=1+ep (bisection; r is decreasing)"
    L=1+ep; lo,hi=M('.02'),M('.3')
    for _ in range(80):
        mid=(lo+hi)/2
        if L*r(mid)<=1-M('1.5')*ep: hi=mid
        else: lo=mid
    return L*hi
def best(s,e):
    n=int(400*s/(2*(1+e))); return max((Dlow(M(i)/400,s,e),M(i)/400) for i in range(4,max(n,5)))
def down(x,k): return mp.floor(x*10**k)/10**k
def up(x,k): return mp.ceil(x*10**k)/10**k
if __name__=="__main__":
    print('(i) q=4: b*Theta(tau/b), b=1/4:',mp.nstr(Th(tau*4)/4,8),' | three components, b=.50062, gap .038:',mp.nstr(M('.50062')*Th(M('.038')/M('.50062')),8))
    print('check: sigma(1/4 | .03 | 3/4)=',mp.nstr(sigma([(-.25,0),(.03,.78)]),8),'(Part VIII: .193142)')
    print('rows: gam in (g-,g+], del in (d-,d+]; e=tau+g+ + d+ ; need D>=e/(1+e)')
    gg=['0','.0002','.002','.01','.038']; worst=9
    for a,b in zip(gg[:-1],gg[1:]):
        gm,gp=M(a),M(b); top=up(G(tau+gp),4); print(' gam in (%s,%s]: G=%s'%(a,b,mp.nstr(top,5)))
        d=top
        while d>M('.0002') and d>gm:
            # largest step down such that the row still works, tried from a list
            for f in ('.3','.45','.6','.75','.85','.92','.96'):
                dm=max(down(d*M(f),4),gm) if d>M('.0004') else M('.0001')
                if gm==0:
                    L=1+tau+gp; s=sigma([(-M('.2497'),0),(dm/L,dm/L+M('.7503'))])-(tau+gp)
                else:
                    L=1+tau; s=sigma(canon('.2498',gm/L,dm/L))-tau
                s=down(s,3); e=tau+gp+d; D,v=best(s,e); q=D/(e/(1+e))
                if q>=M('1.03'): break
            worst=min(worst,q); print('   del in (%s,%s]: s=%s v=%s D=%s need %s ratio %s'%(mp.nstr(dm,5),mp.nstr(d,5),mp.nstr(s,4),mp.nstr(v,4),mp.nstr(D,5),mp.nstr(e/(1+e),5),mp.nstr(q,4)),flush=True)
            if dm>=d: print('   STUCK'); break
            d=dm
    print('smallest ratio',mp.nstr(worst,5))
