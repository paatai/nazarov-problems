# Curated by Paata Ivanisvili
# usage: growth12.py datafile...   Exact check (fractions) of all growth conditions and parameter inequalities of (D1) resp. (F1), and of the hypotheses on the
# parameters of Theorem R, for all s of the interval. All quantities are linear in s, so the two end points suffice (products do not occur).
import sys
from fractions import Fraction as Fr
def run(fn):
    L=open(fn).read().splitlines(); hd=[int(v) for v in L[1].split()]; b=[int(v) for v in L[2].split()]; q=10**5 if hd[0]>10**5 else 10**4
    sm,s1,e=[Fr(v,q) for v in hd]; hm=Fr(b[1],10**6); assert sm==Fr(b[0],10**6); T=[l.split() for l in L[3:]]; T=[(w[0],int(w[1]),Fr(int(w[2]),q),Fr(int(w[3]),q),Fr(int(w[4]),q),int(w[5])) for w in T]; assert len(T)==b[2]
    mode=any(t[0]=='G' for t in T); print(fn.split('/')[-1],'s in [%s,%s]'%(sm-hm,sm+hm)); res=[]
    for s in (sm-hm,sm+hm*(Fr(105,100) if mode else 1)):
        sg=s-sm; N=s1+1; kap=s1-s; vec=lambda t: t[0] in 'ABF'
        ox=lambda t: t[2]-sg+t[5]+(1 if vec(t) and t[1]==1 else 0); o0=lambda t: t[3]-sg+(1 if vec(t) and t[1]==0 else 0); oi=lambda t: t[2]+t[3]+t[4]+2*t[5]+(1 if vec(t) else 0)
        X={k:[t for t in T if t[0]==k] for k in 'HABGF'}; mx={k:(min(map(ox,X[k])),min(map(o0,X[k])),max(map(oi,X[k]))) for k in X if X[k]}
        i0,j0,m=-mx['H'][0],-mx['H'][1],-mx['H'][2]; jd=s+1-e-m
        d=min(mx['A'][0]+s+2, mx['B'][0]+s+1+kap/2, -(N+m)/2-mx['B'][2])          # the largest admissible delta
        ck={"1<s<2":1<s<2,"2<s'<4-s":2<s1<4-s,"e>0":e>0,"0<=j0<s'-1":0<=j0<s1-1,"0<m<s'-1":0<m<s1-1,"0<jd<s'-1":0<jd<s1-1,"e+j0<s+1":e+j0<s+1,"delta>0":d>0,
            "H at x":i0<=s+1,"H-H0 at x":-i0+1>=-s,"F_a at 0":mx['A'][1]>=-j0-1,"F_a at inf":mx['A'][2]<=-m-1,"F_b at 0":mx['B'][1]>=-jd-1,"H without (P^2-1)^k":all(t[5]==0 for t in X['H'])}
        if mode: ck.update({"G_m at x":mx['G'][0]+2>=Fr(8,10)-s,"G_m at 0":mx['G'][1]+2>=-Fr(4,10),"G_m at inf":mx['G'][2]+2<=1-(N+m)/2-Fr(5,100),"F at x":mx['F'][0]>=-s-1,"F at 0":mx['F'][1]>=-Fr(16,10),"F at inf":mx['F'][2]<=-(N+m)/2-Fr(5,100)})
        A=2*e+s+s1; sig=(s+s1)/2; th=s1+e-1; tau=e+max(j0,jd); e0=s1-1
        ck.update({"R: s<sigma<2":s<sig<2,"R: s<D<(2+2s)/3":s<A/3<(2+2*s)/3,"R: s<=e0<sigma":s<=e0<sig,"R: 0<=tau<A-2s":0<=tau<A-2*s,"R: theta>s":th>s,"R: theta<=exponents":th<=min(s+1,s+1-j0,s+s1-jd,s1+e,s1+e-1),"R: eta=1-kappa/2>0":1-kap/2>0})
        bad=[k for k,v in ck.items() if not v]; print('  s=%-9s'%float(s),'i0=%.4f j0=%.4f m=%.4f jd=%.4f delta=%.4f | orders'%tuple(map(float,(i0,j0,m,jd,d))),{k:tuple(float(x) for x in v) for k,v in mx.items()}); print('     Theorem R: A=%.4f D=%.5f sigma=%.5f b0=%.4f e0=%.4f tau=%.4f theta=%.4f eta=%.4f'%tuple(map(float,(A,A/3,sig,A-2*sig,e0,tau,th,1-kap/2))),'| failed checks:',bad); res.append(not bad)
    return all(res)
print('ALL CONDITIONS HOLD' if all([run(f) for f in sys.argv[1:]]) else 'SOME CONDITION FAILS')
