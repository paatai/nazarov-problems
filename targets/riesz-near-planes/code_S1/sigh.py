# Curated by Paata Ivanisvili
# M orthogonal s-planes, f(x)=1{signs of (x_1..x_j) in code} * h(|x|^2), h=sum c_l exp(-b_l |x|^2/2) (exact closed forms), 0<=h<=1
# trace/c = own + other, see constructor_S1.md (1.2); rho_own=1/(Mp)<=1
import numpy as np, sys, itertools
from scipy.optimize import linprog
from scipy.special import gammaln
def taunodes(n=16):
    segs=[(0,.03),(.03,.1),(.1,.25),(.25,.6),(.6,1.3),(1.3,3),(3,8),(8,30)]
    x,w=np.polynomial.legendre.leggauss(n); V=[];W=[]
    for a,b in segs: V.append((b-a)/2*x+(a+b)/2); W.append((b-a)/2*w)
    return np.concatenate(V),np.concatenate(W)
def codes():
    # name -> (j, list of sign vectors)
    C={}
    C['full']=(0,[()])
    C['x1x2>0']=(2,[(1,1),(-1,-1)])
    C['oct2']=(3,[(1,1,1),(-1,-1,-1)])
    C['not oct2']=(3,[v for v in itertools.product((1,-1),repeat=3) if abs(sum(v))!=3])
    C['hex2']=(4,[(1,)*4,(-1,)*4])
    C['not hex2']=(4,[v for v in itertools.product((1,-1),repeat=4) if abs(sum(v))!=4])
    C['maj4']=(4,[v for v in itertools.product((1,-1),repeat=4) if sum(v)==0])
    C['even4']=(4,[v for v in itertools.product((1,-1),repeat=4) if np.prod(v)==1])
    C['not5']=(5,[v for v in itertools.product((1,-1),repeat=5) if abs(sum(v))!=5])
    C['two pairs']=(4,[v for v in itertools.product((1,-1),repeat=4) if v[0]*v[1]==1 and v[2]*v[3]==1])
    C['or pairs']=(4,[v for v in itertools.product((1,-1),repeat=4) if v[0]*v[1]==1 or v[2]*v[3]==1])
    C['or3']=(6,[v for v in itertools.product((1,-1),repeat=6) if v[0]*v[1]==1 or v[2]*v[3]==1 or v[4]*v[5]==1])
    return C
def distdist(code,j):
    A=np.zeros(j+1); 
    for u in code:
        for v in code: A[sum(a!=b for a,b in zip(u,v))]+=1
    return A   # ordered pairs
class SH:
    def __init__(self,s,name,bs):
        self.s=s; self.b=np.array(bs); j,code=codes()[name]; self.j=j; self.ps=len(code)/2**j; A=distdist(code,j) if j>0 else np.array([1.0])
        V,W=taunodes(); L=len(bs); b=self.b[:,None]; bp=self.b[None,:]; Q=np.zeros((L,L)); 
        C1=np.zeros((len(V),L));C2=np.zeros((len(V),L))
        for it,(v,w) in enumerate(zip(V,W)):
            t=v*v
            g=bp/(1+bp*t); P=1+b+g
            T0=(1+bp*t)**-0.5*P**-0.5; D0=-g/P*T0          # free coordinate: E[..], E[x d/dx ..]
            a11=1+b+1/t; a22=bp+1/t; det=a11*a22-1/t**2; r=(1/t)/np.sqrt(a11*a22); K=t**-0.5*det**-0.5
            s11=a22/det; s22=a11/det; s12=(1/t)/det
            pp=0.25+np.arcsin(r)/(2*np.pi); pm=0.25-np.arcsin(r)/(2*np.pi)
            exyp=(np.sqrt(1-r*r)+r*(np.pi/2+np.arcsin(r)))/(2*np.pi); ex2p=(np.pi/2+np.arcsin(r)+r*np.sqrt(1-r*r))/(2*np.pi)
            exym=-(np.sqrt(1-r*r)-r*(np.pi/2-np.arcsin(r)))/(2*np.pi); ex2m=(np.pi/2-np.arcsin(r)-r*np.sqrt(1-r*r))/(2*np.pi)
            sd=np.sqrt(s11*s22)
            Tp=K*pp;Tm=K*pm; Dp=K*(sd*exyp-s11*ex2p)/t; Dm=K*(sd*exym-s11*ex2m)/t   # one sign given for x: orthants (+,+),(+,-)
            for h in range(j+1):
                if A[h]==0: continue
                tot=(s-j)*D0*T0**(s-j-1)*Tp**(j-h)*Tm**h
                if j-h>0: tot=tot+(j-h)*Dp*Tp**(j-h-1)*Tm**h*T0**(s-j)
                if h>0: tot=tot+h*Dm*Tm**(h-1)*Tp**(j-h)*T0**(s-j)
                Q+=2*w*A[h]*tot
            vv=1/(1+self.b+1/t); C1[it]=self.ps*s/t*vv**(s/2+1); C2[it]=(1+self.b*t)**(-s/2)*self.ps
        self.Q=(Q+Q.T)/2; C=np.einsum('t,tl,tm->lm',2*W,C1,C2); self.C=(C+C.T)/2
        self.e=self.ps*(1+self.b)**(-s/2)                     # E f
        self.dt=self.ps*(-s*self.b*(1+self.b)**(-s/2-1))      # derivative in log t of E f(sqrt t N) *2
        ts=np.concatenate([np.linspace(0.02,0.9,30),[0.93,0.96,0.98,0.99,1.01,1.02,1.04,1.07],np.exp(np.linspace(np.log(1.1),np.log(40),40))]); self.Lt=self.ps*(1+self.b*ts[:,None])**(-s/2)
        r2=np.concatenate([np.linspace(0,3*s,240),np.linspace(3*s,12*s,80),np.exp(np.linspace(np.log(12*s),np.log(1e4*s),60))]); self.r2=r2; self.H=np.exp(-self.b*r2[:,None]/2)
    def opt(self,M,p,iters=60,starts=6,seed=0):
        rho=1/(M*p)
        if rho>1+1e-9: return None
        # Theta normalized: own = -(rho/p) c'Qc , other = (M-1)rho/p... : Theta_j = e^{-|x|^2/2tau}E f(sqrt tau N)/(Mp)
        H=-self.Q*rho/p+(M-1)/(M*p)*self.C/p
        Aeq=np.array([self.e/p,self.dt/p]); beq=[1.0,0.0]; Aub=np.concatenate([self.Lt/p,self.H,-self.H]); bub=np.concatenate([np.ones(len(self.Lt)),np.ones(len(self.r2)),np.zeros(len(self.r2))])
        rng=np.random.default_rng(seed); best=None; L=len(self.b)
        for st in range(starts):
            g=rng.standard_normal(len(self.r2)) @ self.H if st else np.ones(L)
            res=linprog(g/np.abs(g).max(),A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=(None,None),method='highs')
            if res.status!=0: return None
            c=res.x; val=c @ H @ c
            for it in range(iters):
                g=2*H @ c; res=linprog(g/np.abs(g).max(),A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=(None,None),method='highs')
                if res.status!=0: break
                d=res.x-c; a=d @ H @ d; bb=g @ d
                if bb>-1e-9: break
                c=c+(1.0 if a<=0 else min(1.0,-bb/(2*a)))*d; val=c @ H @ c
            if best is None or val<best[0]: best=(val,c,-(c @ self.Q @ c)*rho/p,(M-1)/(M*p*p)*(c @ self.C @ c))
        return best
if __name__=="__main__":
    s=int(sys.argv[1]); Ms=[int(v) for v in sys.argv[2].split(',')]; bs=np.array([0,.03,.07,.12,.2,.3,.45,.65,.9,1.3])
    for name in codes():
        S=SH(s,name,bs)
        for M in Ms:
            out=[]
            for eta in (0.97,0.9,0.8,0.7,0.6,0.5,0.4,0.3):
                p=S.ps*eta
                if M*p<1-1e-9: continue
                r=S.opt(M,p)
                if r is not None: out.append((r[0],eta,r[2],r[3],1/(M*p)))
            if out:
                b=min(out); print('s=%d M=%d d=%d %-9s T=%.5f eta=%.2f own=%.4f other=%.4f rho=%.3f'%(s,M,s*M,name,*b),flush=True)
