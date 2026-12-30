# Curated by Paata Ivanisvili
# Rigorous check (ball arithmetic) that verified certificates of format 4 cover the covariance region with the entropy bound, and that verified balanced certificates (format 3) cover the balanced region A/c<=S_n; axial bound b=c/R>=b0.
# region: C in [a0,n a0], 1<=s<=S_n, r0=s L0(C)<=1, c=C A in [theta,C s], A>=max(1,s^n exp(-E_n)), E_n=(n/2)log(pi(n+2))-log Gamma(1+n/2)-1.2296 n, S_n=exp(E_n/(n-1)).
# usage: python3 cover4.py n theta b0 axial_file prefix_cov prefix_bal    (files prefix_P.txt, prefix_S.txt, prefix_L.txt)
import sys,re,os; _d=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_d,os.path.dirname(_d)]
from cover3 import *
def entropy(n):
    h=arb(n)/2; E=h*(arb.pi()*(n+2)).log()-(1+h).lgamma()-arb(12296)/10000*n; return E,(E/(n-1)).exp()
def parse4(fp,fs,fl):
    P={}
    for l in open(fp):
        m=re.match(r"(\d+) sl4 n=(\d+) cell=\[(\S+),(\S+),(\S+),(\S+)\] c=\[(\S+),(\S+)\] r=(\S+) R=(\S+) g=\[(\S+),(\S+)\] hs=(\S+) x=\[(\S+),(\S+)\] : P_VERIFIED",l)
        if m: P[int(m[1])]=dict(n=int(m[2]),cell=[float(m[i]) for i in range(3,7)],c=(float(m[7]),float(m[8])),r=float(m[9]),R=float(m[10]),hs=float(m[13]),x=(float(m[14]),float(m[15])))
    S=set(int(m[1]) for m in (re.match(r"(\d+) sl4 n=(\d+) S_VERIFIED",l) for l in open(fs)) if m); L=set(int(m[1]) for m in (re.match(r"(\d+) n=(\d+) L_VERIFIED",l) for l in open(fl)) if m)
    return [P[i] for i in sorted(P) if i in S and i in L]
def crange(g,n,E,Sm,C1,C2,r1,r2,N):
    """enclosure of c=C A over the admissible part of the rectangle (None if empty): A>=max(1,s^n e^-E), A<=s<=S_n"""
    Cs=[C1+(C2-C1)*i/N for i in range(N)]+[C2]; lo=None; hi=None
    for a,b in zip(Cs[:-1],Cs[1:]):
        smin=A(r1)/L0up(g,b); smax=A(r2)/g.L0low(a)
        if smax<1 or smin>Sm: continue
        s1=smin if smin>1 else arb(1); s2=smax if smax<Sm else Sm
        am=(n*s1.log()-E).exp(); am=am if am>1 else arb(1); l_=(A(a)*am).lower(); h_=(A(b)*s2).upper(); lo=l_ if lo is None or l_<lo else lo; hi=h_ if hi is None or h_>hi else hi
    return None if lo is None else (arb(lo),arb(hi))
_up={}
def L0up(g,C):
    """upper bound of L0 at C"""
    if C in _up: return _up[C]
    y=g.a0/A(C)
    if not (y<1): r=arb(3)/(g.n+2)
    else:
        lo,hi=0.0,1.0; t=float(y.lower())
        for _ in range(60):
            m=(lo+hi)/2; s=0.0; p=1.0
            for k in range(g.n): s+=p; p*=m
            if s/g.n>=t: hi=m
            else: lo=m
        q=max(0.0,lo-1e-13); I0,I2=g.lin(A(q)); 
        if q>0: assert I0<=y, "inversion"
        r=I0/I2/(g.n+2)
    v=arb(r.sqrt().upper()); _up[C]=v; return v
def check_cov4(n,th,L,g):
    E,Sm=entropy(n); ok=[]
    for D in L:
        C1,C2,r1,r2=D['cell']; c0,c1=D['c']; cr=crange(g,n,E,Sm,C1,C2,r1,r2,12); R=supR(g,C1,C2,r2); s2=A(r2)/g.L0low(C1); s2=s2 if s2<Sm else Sm
        good=D['n']==n and C1<C2 and r1<r2 and D['r']<=r1 and R<=A(D['R']) and A(D['x'][0])*R<=1 and A(D['x'][1])*A(r1)>=1 and A(D['hs'])>=s2**2 and cr is not None and (c0<=th or A(c0)<=cr[0]) and A(c1)>=cr[1]
        if not good: print("  certificate not usable",D['cell'],D['c'],[q.str(12) for q in cr] if cr else None,D['r'],D['R'],R.str(12),D['hs'],s2.str(12))
        else: ok.append((C1,C2,r1,r2))
    cnt=[0,0]; miss=[]
    def empty(C1,C2,r1,r2):
        if A(r1)>1: return True
        cr=crange(g,n,E,Sm,C1,C2,r1,r2,4); return cr is None or bool(cr[1]<A(th))
    def cov(C1,C2,u,v,S,dep):
        S=[q for q in S if q[0]<C2 and q[1]>C1 and q[2]<v and q[3]>u]
        for q in S:
            if q[0]<=C1 and q[1]>=C2 and q[2]<=u and q[3]>=v: cnt[0]+=1; return True
        if empty(C1,C2,u,v): cnt[1]+=1; return True
        e=[('C',t) for q in S for t in q[:2] if C1<t<C2]+[('r',t) for q in S for t in q[2:] if u<t<v]
        if e: e.sort(key=lambda a: abs((a[1]-(C1+C2)/2)/(C2-C1)) if a[0]=='C' else abs((a[1]-(u+v)/2)/(v-u))); w,t=e[0]
        else:
            if dep>80 or ((C2-C1)<1e-7 and (v-u)<1e-7): miss.append((C1,C2,u,v)); return False
            w,t=('C',(C1+C2)/2) if (C2-C1)>=(v-u)*2 else ('r',(u+v)/2)
        if w=='C': return cov(C1,t,u,v,S,dep+1) and cov(t,C2,u,v,S,dep+1)
        return cov(C1,C2,u,t,S,dep+1) and cov(C1,C2,t,v,S,dep+1)
    a=float(g.a0.lower())*(1-1e-12); b=float((g.a0*n).upper())*(1+1e-12); sys.setrecursionlimit(10000)
    res=cov(a,b,0.0,1.0+1e-12,ok,0); print("covariance position, c>=%.6f, s<=S_n=%s: %d usable certificates, %d pieces covered by certificates, %d empty pieces: %s"%(th,Sm.str(8),len(ok),cnt[0],cnt[1],"ALL COVERED" if res else "NOT COVERED "+str(miss[:3]))); return res
def check_bal4(n,th,b0,L,g):
    """as check_bal of cover3.py, but only A/c<=S_n is needed: A/c is invariant under linear maps, and in the covariance position c>=1, A<=s<=S_n"""
    E,Sm=entropy(n); ok=[]
    for D in L:
        al1,al2=D['cell'][:2]; c0,c1=D['c']; r=arb((g.L0low(float((1/A(al2)).lower())*(1-1e-15))/(A(al2)*A(c1)).sqrt()).lower()); R=arb((A(c1)/A(b0)).upper())
        good=D['kind'] in ('bal','near') and D['n']==n and r>=A(D['r']) and R<=A(D['R']) and A(D['x'][0])*R<=1 and A(D['x'][1])*r>=1
        if D['kind']=='near': good=good and c0==1.0 and A(al1)*A(c1)<=1
        if not good: print("  certificate not usable",D['cell'],D['c'],D['r'],r.str(10),D['R'],R.str(10),D['x'])
        else: ok.append((c0,c1,al1,al2))
    cs=sorted(set([1.0,th]+[q[0] for q in ok]+[q[1] for q in ok])); cs=[c for c in cs if 1.0<=c<=th]; res=True
    for c0,c1 in zip(cs[:-1],cs[1:]):
        S=sorted([q for q in ok if q[0]<=c0 and q[1]>=c1],key=lambda q:q[2]); pos=arb((1/A(c1)).lower())
        for q in S:
            if A(q[2])<=pos and A(q[3])>pos: pos=A(q[3])
        if not pos>=Sm: res=False; print("  balanced: c in [%.5f,%.5f] covered only for A/c<=%s"%(c0,c1,pos.str(8)))
    print("balanced position, 1<=c<=%.6f, A/c<=S_n: %d usable certificates: %s"%(th,len(ok),"ALL COVERED" if res else "NOT COVERED")); return res
if __name__=="__main__":
    print("# Curated by Paata Ivanisvili"); n=int(sys.argv[1]); th=float(sys.argv[2]); b0=float(sys.argv[3]); g=Geo(n); pc,pb=sys.argv[5],sys.argv[6]
    r1=axial(n,sys.argv[4],b0); r2=check_bal4(n,th,b0,parse(pb+'_P.txt',pb+'_S.txt',pb+'_L.txt'),g); r3=check_cov4(n,th,parse4(pc+'_P.txt',pc+'_S.txt',pc+'_L.txt'),g); print("RESULT n=%d: %s"%(n,"PROVED (given the quadratic variance theorem and the entropy bound 1.2296)" if (r1 and r2 and r3) else "INCOMPLETE"))
