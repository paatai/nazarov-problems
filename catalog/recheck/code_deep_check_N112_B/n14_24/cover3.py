# Curated by Paata Ivanisvili
# Rigorous check (ball arithmetic) that the verified certificates cover the whole parameter region, and of the axial lower bound b=c/R>=b0 in the balanced position.
# usage: python3 cover3.py n theta b0 axial_file prefix_cov prefix_bal   (reads prefix_P.txt, prefix_S.txt, prefix_L.txt)
import sys,re,json;
from flint import arb,ctx,fmpq
ctx.prec=160
def A(x): a,b=float(x).as_integer_ratio(); return arb(a)/arb(b)
def dn(x): return x.lower()
class Geo:
    def __init__(g,n):
        g.n=n; h=arb(n)/2; g.a0=arb.pi().sqrt()*(h+arb(1)/2).gamma()/(h+1).gamma()/2     # kappa_n/(2 kappa_(n-1))
        g.co=None; g.memoL={}; g.memoH={}
        from math import comb,factorial as F
        g.beta=[arb(comb(n-1,k))*arb(F(k+2))*arb(F(n-1-k))/arb(F(n+2)) for k in range(n)]   # C(n-1,k) B(k+3,n-k)
    def lin(g,q): # g=1-(1-q)t : int g^(n-1), int t^2 g^(n-1)
        n=g.n; I0=arb(0); I2=arb(0); p=arb(1)
        for k in range(n): I0+=p; I2+=p*g.beta[k]; p*=q
        return I0/n,I2
    def L0low(g,C):
        """lower bound of L0 at C (float), L0^2=1/((n+2) V_lin(a0/C)), V_lin increasing in the mass"""
        if C in g.memoL: return g.memoL[C]
        y=g.a0/A(C); 
        if not (y<1): r=arb(3)/(g.n+2)
        else:
            lo,hi=0.0,1.0; t=float(y.upper())
            for _ in range(60):
                m=(lo+hi)/2; s=0.0; p=1.0
                for k in range(g.n): s+=p; p*=m
                if s/g.n>=t: hi=m
                else: lo=m
            q=min(1.0,hi+1e-13); I0,I2=g.lin(A(q)); assert I0>=y, "inversion"
            r=I0/I2/(g.n+2)
        v=arb(r.sqrt().lower()); g.memoL[C]=v; return v
    def H0up(g,C):
        """upper bound of H0 at C, H0^2=1/((n+2) V_flat(a0/C)), V_flat increasing"""
        if C in g.memoH: return g.memoH[C]
        n=g.n; y=g.a0/A(C); 
        if y>=1: v=arb((arb(3)/(n+2)).sqrt().upper()); g.memoH[C]=v; return v
        y=arb(y.lower()); b=(n*y-1)/(n-1); b=b if b>=0 else arb(0)
        J=b**3/3+(1-b)*(b*b/n+2*b*(1-b)/(n*(n+1))+2*(1-b)**2/arb(n*(n+1)*(n+2))); v=arb((y/((n+2)*J)).sqrt().upper()); g.memoH[C]=v; return v
def parse(fp,fs,fl):
    P={}; 
    for l in open(fp):
        m=re.match(r"(\d+) (\w+) n=(\d+) cell=\[(\S+),(\S+),(\S+),(\S+)\] c=\[(\S+),(\S+)\] r=(\S+) R=(\S+) g=\[(\S+),(\S+)\] x=\[(\S+),(\S+)\] : P_VERIFIED",l)
        if m: P[int(m[1])]=dict(kind=m[2],n=int(m[3]),cell=[float(m[i]) for i in range(4,8)],c=(float(m[8]),float(m[9])),r=float(m[10]),R=float(m[11]),x=(float(m[14]),float(m[15])))
    S=set()
    for l in open(fs):
        m=re.match(r"(\d+) (\w+) n=(\d+) S_VERIFIED",l)
        if m: S.add(int(m[1]))
    Lv=set()
    for l in open(fl):
        m=re.match(r"(\d+) n=(\d+) L_VERIFIED",l)
        if m: Lv.add(int(m[1]))
    return [P[i] for i in sorted(P) if i in S and i in Lv]
def axial(n,fn,b0):
    """certificate: d_i, xi_i, A0, B0 with sum d_i k_xi(y)-A0+B0 y>=0 on [0,1)"""
    J=json.loads(''.join(l for l in open(fn) if not l.startswith('#'))); d=[A(q) for q in J['d']]; xi=[A(q) for q in J['xi']]; A0,B0=A(J['A0']),A(J['B0'])
    aj=lambda j: arb.pi().sqrt()*(arb(j+1)/2).gamma()/(arb(j)/2+1).gamma()/2; ct=aj(n-2)/aj(n-3)
    def k(x,y):
        t=1-x-y
        if t<=0: return arb(0)
        if not t>0: t=arb(0).union(t.upper()) if True else t
        v=(t.sqrt())**(n-4) if n%2 else t**((n-4)//2)
        e=(1-x)*(1-y); w=e**((n-3)//2) if n%2 else e.sqrt()**(n-3); return ct*v/w
    nb=0; st=[(arb(0),arb(1))]; top=max(1-dn(x) for x in xi)
    def F(Y,dv):
        # value: d_i>0 decreasing kernels handled by plain ball evaluation
        return sum((di*k(x,Y) for di,x in zip(d,xi)),arb(0))-A0+B0*Y
    from fractions import Fraction as Fr
    st=[(Fr(0),Fr(1))]
    while st:
        lo,hi=st.pop(); nb+=1
        a=arb(fmpq(lo.numerator,lo.denominator)); b=arb(fmpq(hi.numerator,hi.denominator)); Y=a.union(b)
        if a>top:
            if (-A0+B0*a>0) and (B0>=0): continue
        # kernels are decreasing in y for xi>=1/(n-3); use endpoint values
        s=-A0+B0*(a if B0>=0 else b)
        for di,x in zip(d,xi):
            assert x*(n-3)>=1; s=s+(di*k(x,b if b<1 else arb(1)-arb(2)**-60) if di>0 else di*k(x,a))
        if s>0: continue
        if hi-lo<Fr(1,2**40): print("axial fails near",float(lo)); return False
        m=(lo+hi)/2; st+= [(lo,m),(m,hi)]
    den=sum((di/x.sqrt() if di>0 else di for di,x in zip(d,xi)),arb(0)); 
    if not den>0: return False
    val=(A0-B0/n)/den; print("axial test: b>=%s (needed %.6f), %d intervals"%(val.str(8),b0,nb)); return bool(val>=A(b0))
def check_cov(n,th,L,g):
    ok=[]; 
    for D in L:
        C1,C2,u,v=D['cell']; c0,c1=D['c']; r=A(u)*g.L0low(C1); R=A(v)*g.H0up(C2)
        good=D['kind']=='cov' and D['n']==n and r>=A(D['r']) and R<=A(D['R']) and A(D['x'][0])*R<=1 and A(D['x'][1])*r>=1 and c0<=max(th,C1) and A(c1)>=A(C2)*A(v) and C1<C2 and u<v
        # if r>1 on part of the cell the x-interval needs only cover [1/R,1/r]
        if not good and D['kind']=='cov' and D['n']==n: print("  certificate not usable",D['cell'],D['c'],D['r'],r.str(10),D['R'],R.str(10),D['x'])
        if good: ok.append((C1,C2,u,v))
    # region: C in [a0, n a0], s in [1,1/L0(C)], c in [max(theta,C), C s]
    cnt=[0,0]; 
    def empty(C1,C2,u,v):
        c0=max(th,C1)
        if A(C2)*A(v)<A(c0): return True
        if A(u)*g.L0low(C1)>1: return True
        if A(v)*g.H0up(C2)<A(c0): return True
        return False
    miss=[]
    def cov(C1,C2,u,v,S,dep):
        S=[q for q in S if q[0]<C2 and q[1]>C1 and q[2]<v and q[3]>u]
        for q in S:
            if q[0]<=C1 and q[1]>=C2 and q[2]<=u and q[3]>=v: cnt[0]+=1; return True
        if empty(C1,C2,u,v): cnt[1]+=1; return True
        # split at an edge of a certificate, else bisect
        e=[('C',t) for q in S for t in q[:2] if C1<t<C2]+[('s',t) for q in S for t in q[2:] if u<t<v]
        if e: 
            e.sort(key=lambda a: abs((a[1]-(C1+C2)/2)/(C2-C1)) if a[0]=='C' else abs((a[1]-(u+v)/2)/(v-u))); w,t=e[0]
        else:
            if dep>40 or ((C2-C1)<1e-6 and (v-u)<1e-6): miss.append((C1,C2,u,v)); return False
            w,t=('C',(C1+C2)/2) if (C2-C1)>=(v-u) else ('s',(u+v)/2)
        if w=='C': return cov(C1,t,u,v,S,dep+1) and cov(t,C2,u,v,S,dep+1)
        return cov(C1,C2,u,t,S,dep+1) and cov(C1,C2,t,v,S,dep+1)
    a=float(g.a0.lower())*(1-1e-12); b=float((g.a0*n).upper())*(1+1e-12); smax=float((1/arb(g.L0low(a))).upper())*(1+1e-12) # L0 is increasing in C
    res=cov(a,b,1.0,smax,ok,0); print("covariance position, c>=%.6f: %d usable certificates, %d pieces covered by certificates, %d empty pieces: %s"%(th,len(ok),cnt[0],cnt[1],"ALL COVERED" if res else "NOT COVERED "+str(miss[:3]))); return res
def supc(g,C1,C2,r2,N=40):
    """upper bound of C r2/L0(C) on [C1,C2] (L0 increasing)"""
    Cs=[C1+(C2-C1)*i/N for i in range(N)]+[C2]; m=arb(0)
    for a,b in zip(Cs[:-1],Cs[1:]):
        t=A(b)*A(r2)/g.L0low(a)
        if not t<=m: m=arb(t.upper()) if t.upper()>m.upper() else m
    return arb(m.upper())
def supR(g,C1,C2,r2,N=40):
    Cs=[C1+(C2-C1)*i/N for i in range(N)]+[C2]; m=arb(0)
    for a,b in zip(Cs[:-1],Cs[1:]):
        t=A(r2)*g.H0up(b)/g.L0low(a)
        if t.upper()>m.upper(): m=arb(t.upper())
    return m
def check_sl(n,th,L,g):
    """slanted cells: rectangles in the coordinates C, r0=s L0(C)"""
    ok=[]
    for D in L:
        C1,C2,r1,r2=D['cell']; c0,c1=D['c']; R=supR(g,C1,C2,r2); cm=supc(g,C1,C2,r2)
        good=D['kind']=='sl' and D['n']==n and D['r']<=r1 and R<=A(D['R']) and A(D['x'][0])*R<=1 and A(D['x'][1])*A(r1)>=1 and c0<=max(th,C1) and A(c1)>=cm and C1<C2 and r1<r2
        if not good: print("  certificate not usable",D['cell'],D['c'],D['r'],D['R'],R.str(12),cm.str(12),D['x'])
        else: ok.append((C1,C2,r1,r2))
    cnt=[0,0]; miss=[]
    def empty(C1,C2,r1,r2):
        if A(r2)<g.L0low(C1): return True                       # s<1
        if supc(g,C1,C2,r2,8)<A(max(th,C1)): return True        # c<=C s is below theta
        return False
    def cov(C1,C2,u,v,S,dep):
        S=[q for q in S if q[0]<C2 and q[1]>C1 and q[2]<v and q[3]>u]
        for q in S:
            if q[0]<=C1 and q[1]>=C2 and q[2]<=u and q[3]>=v: cnt[0]+=1; return True
        if empty(C1,C2,u,v): cnt[1]+=1; return True
        e=[('C',t) for q in S for t in q[:2] if C1<t<C2]+[('r',t) for q in S for t in q[2:] if u<t<v]
        if e:
            e.sort(key=lambda a: abs((a[1]-(C1+C2)/2)/(C2-C1)) if a[0]=='C' else abs((a[1]-(u+v)/2)/(v-u))); w,t=e[0]
        else:
            if dep>60 or ((C2-C1)<1e-7 and (v-u)<1e-7): miss.append((C1,C2,u,v)); return False
            w,t=('C',(C1+C2)/2) if (C2-C1)>=(v-u)*4 else ('r',(u+v)/2)
        if w=='C': return cov(C1,t,u,v,S,dep+1) and cov(t,C2,u,v,S,dep+1)
        return cov(C1,C2,u,t,S,dep+1) and cov(C1,C2,t,v,S,dep+1)
    a=float(g.a0.lower())*(1-1e-12); b=float((g.a0*n).upper())*(1+1e-12); sys.setrecursionlimit(10000)
    res=cov(a,b,0.0,1.0,ok,0); print("covariance position (slanted cells), c>=%.6f: %d usable certificates, %d pieces covered by certificates, %d empty pieces: %s"%(th,len(ok),cnt[0],cnt[1],"ALL COVERED" if res else "NOT COVERED "+str(miss[:3]))); return res
def check_bal(n,th,b0,L,g):
    ok=[]; amax=float((1/A(b0)).upper())*(1+1e-13)
    for D in L:
        al1,al2=D['cell'][:2]; c0,c1=D['c']; r=arb((g.L0low(float((1/A(al2)).lower())*(1-1e-15))/(A(al2)*A(c1)).sqrt()).lower()); R=arb((A(c1)/A(b0)).upper())
        good=D['kind'] in ('bal','near') and D['n']==n and r>=A(D['r']) and R<=A(D['R']) and A(D['x'][0])*R<=1 and A(D['x'][1])*r>=1
        if D['kind']=='near': good=good and c0==1.0 and A(al1)*A(c1)<=1
        if not good: print("  certificate not usable",D['cell'],D['c'],D['r'],r.str(10),D['R'],R.str(10),D['x'])
        else: ok.append((c0,c1,al1,al2))
    cs=sorted(set([1.0,th]+[q[0] for q in ok]+[q[1] for q in ok])); cs=[c for c in cs if 1.0<=c<=th]; res=True
    for c0,c1 in zip(cs[:-1],cs[1:]):
        S=sorted([q for q in ok if q[0]<=c0 and q[1]>=c1],key=lambda q:q[2]); pos=arb((1/A(c1)).lower()); 
        for q in S:
            if A(q[2])<=pos: pos=pos.max(A(q[3])) if hasattr(pos,'max') else (A(q[3]) if A(q[3])>pos else pos)
        if not pos>=1/A(b0): res=False; print("  balanced: c in [%.5f,%.5f] covered only for A/c<=%s"%(c0,c1,pos.str(8)))
    print("balanced position, 1<=c<=%.6f: %d usable certificates: %s"%(th,len(ok),"ALL COVERED" if res else "NOT COVERED")); return res
if __name__=="__main__":
    # usage: python3 cover3.py n theta b0 axial_file prefix_cov prefix_bal   (files prefix_P.txt, prefix_S.txt, prefix_L.txt)
    print("# Curated by Paata Ivanisvili"); n=int(sys.argv[1]); th=float(sys.argv[2]); b0=float(sys.argv[3]); g=Geo(n); pc,pb=sys.argv[5],sys.argv[6]
    r1=axial(n,sys.argv[4],b0); r2=check_bal(n,th,b0,parse(pb+'_P.txt',pb+'_S.txt',pb+'_L.txt'),g); L=parse(pc+'_P.txt',pc+'_S.txt',pc+'_L.txt'); r3=check_sl(n,th,L,g) if L and L[0]['kind']=='sl' else check_cov(n,th,L,g); print("RESULT n=%d: %s"%(n,"PROVED" if (r1 and r2 and r3) else "INCOMPLETE"))
