# Curated by Paata Ivanisvili
# Region III: F_l(eta) > 0 for all (N,eta), N = (l+De-2)/2 >= (De-2)/2, rho = |N+i eta| >= rho_a.  Series in t = 1/rho.
import sys,os,time,math
from fractions import Fraction as Fr
from flint import arb,acb,ctx,arb_mat,fmpq,fmpq_series,arb_series,fmpq_poly
from forms import load,FILES
from alg import expand
PREC=1000; ctx.prec=PREC
def A(q): q=Fr(q); return arb(fmpq(q.numerator,q.denominator))
def Q(q): q=Fr(q); return fmpq(q.numerator,q.denominator)
def up(x): return float(x.upper())*(1+1e-15) if x.is_finite() else math.inf      # upper bound as a float (all uses are positive numbers)
class Form:
    def __init__(self,f):
        self.file=f; self.m,self.d,self.K,B=load(f); self.name=os.path.basename(f)[:-5]; self.b2=expand(B); self.De=Fr(self.d,2)+1; self.H=Fr(self.m+1,2)
        self.pairs=[(u,v) for (u,v) in self.b2 if not ((u+v)%2==0 and u+v<=2)]     # 1/Gamma(u+v-1)=0 for u+v=1,0,-1,...
        self.c={(u,v):A(self.b2[u,v])*A(self.De-Fr(u+v,2)).gamma()*A(Fr(u+v,2)-1).rgamma() for (u,v) in self.pairs}
        self.us=sorted({x for p in self.pairs for x in p}); self.al={u:Fr(u,2)-(self.De-1)/2 for u in self.us}; self.Amax=max(max(abs(a),abs(1-a)) for a in self.al.values()); self.top=int(2*(self.H+self.K))
def bern_poly_vals(a,n):     # B_0(a),...,B_n(a) exactly, from the generating function
    B=[fmpq.bernoulli(j) for j in range(n+1)]; pw=[fmpq(1)]
    for _ in range(n): pw.append(pw[-1]*a)
    out=[]
    row=[1]
    for k in range(n+1):
        out.append(sum((B[j]*pw[k-j]*row[j] for j in range(k+1)),fmpq(0))); row=[1]+[row[i]+row[i+1] for i in range(k)]+[1]
    return out
def psi_coeffs(a,M):          # psi_a = sum_{n=1}^M (-1)^{n+1} B_{n+1}(a)/(n(n+1)) z^n
    b=bern_poly_vals(Q(a),M+1); return [fmpq(0)]+[(-1)**(n+1)*b[n+1]/(n*(n+1)) for n in range(1,M+1)]
def exact_cancellation(F):
    """coefficients of t^n, n<=2K, in t^{2(H+K)} F rho^{2De}/sin(phi) vanish identically (rational arithmetic, common Gamma factor removed)"""
    n0=2*F.K; ctx.cap=n0+2; g={}
    for u in F.us:
        s=fmpq_series(psi_coeffs(F.al[u],n0+1)); g[u]=s.exp()
    E={}
    for (u,v) in F.pairs:
        w2=u+v; off=F.top-w2
        if off>n0: continue
        # c = b*Gamma(De-w)/Gamma(w-1) = b * (rational) * common factor of the class (w2 mod 2)
        w=Fr(w2,2); w0=F.H+F.K if (F.top-w2)%2==0 else F.H+F.K-Fr(1,2); r=Fr(1); x=w0       # go from w0 down to w: Gamma(De-x+1)=(De-x)Gamma(De-x), 1/Gamma(x-2)=(x-2)/Gamma(x-1)
        while x>w: r*=(F.De-x)*(x-2); x-=1
        c=Q(F.b2[u,v]*r); gu=[g[u][i] for i in range(n0+2)]; gv=[g[v][i]*(-1)**i for i in range(n0+2)]; a=[sum((gu[i]*gv[k-i] for i in range(k+1)),fmpq(0)) for k in range(n0+2)]
        for i in range(n0+1):
            for j in range(i):
                n=i+j+off
                if (i+j)%2==1 and n<=n0: E[n,i-j]=E.get((n,i-j),fmpq(0))+c*a[i]*a[j]*(-1)**j
    return all(x==0 for x in E.values()),len(E)
def build(F,M):
    """E[n'][p]: P(t,phi) = t^{2(H+K)-2K-1} F rho^{2De}/sin(phi) = sum_{n'} t^{n'} sum_p E[n'][p] U_{p-1}(cos phi) + tails"""
    ctx.prec=PREC; ctx.cap=M+1; g={}
    for u in F.us: g[u]=arb_series([arb(x) for x in psi_coeffs(F.al[u],M)]).exp()
    gm={u:arb_series([g[u][i]*(-1)**i for i in range(M+1)]) for u in F.us}; byw={}
    for (u,v) in F.pairs: byw.setdefault(u+v,[]).append((u,v))
    n1=M-2*F.K; E=[[arb(0)]*(M+1) for _ in range(n1)]
    for w2,L in byw.items():
        off=F.top-w2; Mw=M-off
        if Mw<1: continue
        rows=[]
        for (u,v) in L:
            s=g[u]*gm[v]; rows.append([s[i] for i in range(Mw+1)])
        X=arb_mat(rows); Y=arb_mat([[F.c[p]*x for x in r] for p,r in zip(L,rows)]); W=X.transpose()*Y
        for i in range(1,Mw+1):
            for j in range(0,i):
                if (i+j)%2==1 and i+j<=Mw:
                    n=i+j+off-2*F.K-1
                    if n>=0: E[n][i-j]+=W[i,j]*(-2*(-1)**j)
    return E
if __name__=="__main__":
    for f in FILES:
        t=time.time(); F=Form(f); ok=exact_cancellation(F); ctx.prec=PREC; E=build(F,40)
        w0=[float(E[0][p]/abs(E[0][1])) for p in range(1,9)]
        def om(n,y):
            U=[0.0,1.0]; 
            for p in range(2,41): U.append(2*y*U[-1]-U[-2])
            return sum(float(E[n][p]/E[0][1])*U[p] for p in range(1,41))
        print(F.name,'A=%.2f pairs %d'%(float(F.Amax),len(F.pairs)),'orders <=2K vanish exactly:',ok,'| Omega_0 at cos=0,.25,.5,.75,1:',['%.3g'%om(0,y) for y in (0,.25,.5,.75,1)],'| Omega_1/Omega_0 (y=0,1): %.3g %.3g'%(om(1,0)/om(0,0),om(1,1)/om(0,1)),'Omega_2/Omega_0: %.3g %.3g'%(om(2,0)/om(0,0),om(2,1)/om(0,1)),'sign E01',float(E[0][1])>0,'%.1fs'%(time.time()-t),flush=True)
