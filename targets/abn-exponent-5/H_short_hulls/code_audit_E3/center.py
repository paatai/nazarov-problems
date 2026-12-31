# Curated by Paata Ivanisvili : rigorous elimination (Q3) with own table; search in double, every used inequality verified by interval arithmetic
import ctypes,sys,math
from fractions import Fraction as Fr
_A=ctypes.CDLL('./libilev.so').ilev; _A.restype=ctypes.c_double; _B=ctypes.CDLL('./their/lib3.so').lv; _B.restype=ctypes.c_double; cnt=[0]
def up(x): return math.nextafter(x,math.inf)
def dn(x): return math.nextafter(x,-math.inf)
def lev(L,G,i,iv): cnt[0]+=iv; return (_A if iv else _B)(len(L),(ctypes.c_double*len(L))(*L),(ctypes.c_double*max(1,len(G)))(*(list(G) or [0.])),i)
class Tab:
    def __init__(s,p):
        L=open(p).read().split('\n'); s.lam=float(L[0].split()[1]); s.mu=[];s.Ph=[]
        for l in L[1:]:
            t=l.split()
            if len(t)>=2: s.mu.append(float(t[0])); s.Ph.append(float(t[1]))
    def Phi(s,m):       # m Fraction; Phi(m), table value for the first mu_k>=m
        if m<=0: return Fr(0)
        for a,b in zip(s.mu,s.Ph):
            if Fr(a)>=m: return Fr(b)
        return Fr(10**9)
def pos(z): # Lemma G (close all gaps): 2u <= 2 sqrt(z(1-z)) at a point with mass <= z on one side
    z=min(z,.5); return up(up(2*math.sqrt(up(up(z)*up(1-z)))))
def W(m,g,iv): return lev([up(1-m),m],[g],0,iv)     # level of the long block of [1-m|g|m]
def Vc_ok(m2,m1,l,r,rho,iv):   # sup over y2>=m2,y1>=m1 of the middle level of [y2|>=l|X|>=r|y1] <= rho ?  (floats)
    if r<=0 or m1<=0:           # right block joined
        return W(m2,l,iv)<=rho and pos(m2)<=rho
    if lev([m2,up(1-m1-m2),m1],[l,r],1,iv)>rho: return False              # corner: all X>=max(m1,m2) (Lemma A)
    ms=max(m1,m2)
    # X<ms. (a) one outer mass can be lowered to m_i and X stays < ms: middle block near an end
    if pos(up(m1+m2))>rho: return False
    # (b) X<min(m1,m2): for every split y1<=1/2 (or y2<=1/2): W(y;gap) or the position bound
    for y0,g in ((m1,r),(m2,l)):
        ok=False
        for k in range(1,60):
            y=y0+(.5-y0)*k/60
            if pos(up(y+ms))<=rho and W(y,g,iv)<=rho: ok=True; break
        if not ok and W(y0,g,iv)>rho: return False
    return True
def eliminate(M,H,tab,h,N,verbose=True):
    M=Fr(M);H=Fr(H);h=Fr(h); assert Fr(tab.lam)<=M/H; rho=dn(float(1/H)); D0=1/M-1; assert Fr(rho)<=1/H
    lo=[Fr(0)]*(N+1); up_=[None]*(N+1); f=lambda i: float(i*h)
    # grid masses as floats rounded down are allowed for y>=m (smaller m = weaker statement): use dn for V_c and exact Fractions for Phi
    md=[dn(f(i)) if i else 0. for i in range(N+1)]; cert=[]
    for it in range(12):
        new=list(up_)
        for j in range(1,N+1):
            best=None
            for i in ([0] if it==0 else range(1,N+1)):
                r=0. if i==0 else dn(float(lo[i])); 
                if i and r<=0: continue
                a,b=1e-7,3.
                if not Vc_ok(md[j],md[i],b,r,rho*(1-2e-5),0): continue
                if best is not None and not Vc_ok(md[j],md[i],best[0],r,rho*(1-2e-5),0): continue
                b=best[0] if best else b
                if Vc_ok(md[j],md[i],a,r,rho*(1-2e-5),0): b=a
                else:
                    for _ in range(22):
                        c=math.sqrt(a*b)
                        if Vc_ok(md[j],md[i],c,r,rho*(1-2e-5),0): b=c
                        else: a=c
                best=(b,i,r)
            if best and (new[j] is None or Fr(best[0])<new[j]):
                b=best[0]*1.0001
                if Vc_ok(md[j],md[best[1]],b,best[2],rho,1): new[j]=Fr(b); cert.append((it,j,best[1],b))
        for j in range(2,N+1):
            if new[j-1] is not None and (new[j] is None or new[j]>new[j-1]): new[j]=new[j-1]
        up_=new; l2=list(lo)
        for j in range(N+1):
            for i in range(1,N+1-j):
                if up_[i] is not None: l2[j]=max(l2[j],D0-tab.Phi((i+j)*h)-up_[i])
        for j in range(N-1,-1,-1): l2[j]=max(l2[j],l2[j+1])
        ch=max(float(a-b) for a,b in zip(l2,lo)); lo=l2
        for j in range(1,N+1):
            if up_[j] is not None and lo[j]>up_[j]:
                if verbose: print('  round %d: contradiction at m=%.3f: lower %.5f > upper %.5f ; interval evaluations %d'%(it,f(j),float(lo[j]),float(up_[j]),cnt[0]))
                return True
        if ch<1e-7: break
    if verbose: print('  no contradiction; best gap',max((float(lo[j]-up_[j]),f(j)) for j in range(1,N+1) if up_[j] is not None))
    return False
if __name__=="__main__":
    tab=Tab(sys.argv[1]); 
    for a in sys.argv[2:]:
        M,H,h=a.split(','); cnt[0]=0; N=int(Fr('0.3')/Fr(h)); print('(M,H)=(%s,%s), own table lambda0=%.6f, grid %s:'%(M,H,tab.lam,h),flush=True); r=eliminate(M,H,tab,h,N); print('   ->','PROVED (interval arithmetic)' if r else 'open',flush=True)
