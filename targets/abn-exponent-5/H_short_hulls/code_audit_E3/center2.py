# Curated by Paata Ivanisvili : rigorous elimination (Q3), second version (region X<max(m1,m2) by boxes); every used inequality verified by interval arithmetic
import ctypes,sys,math
from fractions import Fraction as Fr
from center import Tab,up,dn
Lb=ctypes.CDLL('./libvc.so'); D=ctypes.c_double
for f in (Lb.corner_ok,Lb.region_ok): f.argtypes=[D]*5+[ctypes.c_int]; f.restype=ctypes.c_int
Lb.evals.restype=ctypes.c_long
def eliminate(M,H,tab,h,N):
    M=Fr(M);H=Fr(H);h=Fr(h); assert Fr(tab.lam)<=M/H; rho=dn(float(1/H)); assert Fr(rho)<=1/H; D0=1/M-1; f=lambda i: float(i*h); md=[dn(f(i)) if i else 0. for i in range(N+1)]
    lo=[Fr(0)]*(N+1); ub=[None]*(N+1); rs=rho*(1-1e-5); fails=set(); used=0
    for it in range(16):
        new=list(ub)
        for j in range(1,N+1):
            cand=[]
            for i in ([0] if it==0 else range(1,N+1-0)):
                if (j,i) in fails or md[i]+md[j]>.85: continue
                r=0. if i==0 else dn(float(lo[i]))
                if i and r<=0: continue
                b=4. if not cand else min(c[0] for c in cand)
                if not Lb.corner_ok(md[j],md[i],b,r,rs,0): continue
                a=1e-9
                if Lb.corner_ok(md[j],md[i],a,r,rs,0): b=a
                else:
                    for _ in range(26):
                        c=math.sqrt(a*b)
                        if Lb.corner_ok(md[j],md[i],c,r,rs,0): b=c
                        else: a=c
                cand.append((b*1.00005,i,r))
            cand.sort()
            for b,i,r in cand[:4]:
                if new[j] is not None and Fr(b)>=new[j]*(1-Fr(1,2000)): break
                if Lb.corner_ok(md[j],md[i],b,r,rho,1) and Lb.region_ok(md[j],md[i],b,r,rho,1): new[j]=Fr(b); used+=1; break
        for j in range(2,N+1):
            if new[j-1] is not None and (new[j] is None or new[j]>new[j-1]): new[j]=new[j-1]
        ub=new; l2=list(lo)
        for j in range(N+1):
            for i in range(1,N+1-j):
                if ub[i] is not None: l2[j]=max(l2[j],D0-tab.Phi((i+j)*h)-ub[i])
        for j in range(N-1,-1,-1): l2[j]=max(l2[j],l2[j+1])
        ch=max(float(a-b) for a,b in zip(l2,lo)); lo=l2
        for j in range(1,N+1):
            if ub[j] is not None and lo[j]>ub[j]: print('  round %d: contradiction at m=%.3f: lower %.5f > upper %.5f ; steps used %d, evaluations %d'%(it,f(j),float(lo[j]),float(ub[j]),used,Lb.evals())); return True
        if ch<1e-6: break
    print('  no contradiction; best gap',max([(float(lo[j]-ub[j]),f(j)) for j in range(1,N+1) if ub[j] is not None] or ['no upper bounds'])); return False
if __name__=="__main__":
    for a in sys.argv[1:]:
        t,M,H,h=a.split(','); tab=Tab(t); N=int(Fr(str(tab.mu[-1]))/Fr(h)); print('(M,H)=(%s,%s), own table %s lambda0=%.6f, grid %s:'%(M,H,t,tab.lam,h),flush=True); r=eliminate(M,H,tab,h,N); print('   ->','PROVED (interval arithmetic)' if r else 'open',flush=True)
