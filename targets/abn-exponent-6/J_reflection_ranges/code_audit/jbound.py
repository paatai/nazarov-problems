# Curated by Paata Ivanisvili : bound of Theorem J* for N empty (T_0=K=[-1/2,1/2]), own implementation: u_K(x1)=(1/4-x1^2)^{1/2}, exit law of K by the arctan formula; Corollary 4 if F lies on one side.
import numpy as np
def Pright(x,s):                                                       # P_x(exit of K to the right at a distance <= s)
    s=np.maximum(s,0.); return 2/np.pi*np.arctan(np.sqrt(s*(.5+x)/((1+s)*(.5-x))))
def scheme(x1,s0,A,A1,FR,FL,cor5=False):                               # value of the bound at x1>=0 ; FR,FL: (p,q,beta)
    b=lambda F,s,e:max([w for p,q,w in F if p<=e and q>=s],default=0.); B=lambda F,s:max([w for p,q,w in F if q>=s],default=0.)
    r=lambda s:max(b(FR,s,s),b(FL,s+A1,max(s,s0)+1),B(FR,s+A+A1),B(FL,s+A+2*A1)); lam=lambda u:max(b(FL,u,u),b(FR,u+A,u+1+s0),B(FL,u+A+A1),B(FR,u+2*A+A1))
    kr={0.,s0}; kl={0.}
    for p,q,w in FR: kr|={p,q,q-A-A1}; kl|={p-1-s0,q-A,q-2*A-A1}
    for p,q,w in FL: kr|={p-1,q-A1,q-A-2*A1}; kl|={p,q,q-A-A1}
    kr=sorted(k for k in kr if k>=0); kl=sorted(k for k in kl if k>=0); tot=0.
    vals=[(l,h,r((l+h)/2)) for l,h in zip(kr,kr[1:]) if h>l+1e-13]
    if cor5: vals=[(l,h,max([v]+[v2 for l2,h2,v2 in vals if l2>=l and h2<=s0+1e-12]) if h<=s0+1e-12 else v) for l,h,v in vals]
    tot+=sum(v*(Pright(x1,h)-Pright(x1,l)) for l,h,v in vals)
    tot+=sum(lam((l+h)/2)*(Pright(-x1,h)-Pright(-x1,l)) for l,h in zip(kl,kl[1:]) if h>l+1e-13)
    return np.sqrt(.25-x1*x1)+tot,tot
def bound(x,FR,FL,grid=25,cor5=False):                                 # infimum over schemes for A_x, x in K (both mirror images)
    best=9.; arg=None
    for sg in (1,-1):
        R,L,y=(FR,FL,x) if sg==1 else (FL,FR,-x)
        free=min([p for p,q,w in R],default=9.)
        for x1 in sorted(set([abs(y)]+list(np.linspace(0,.499,grid)))):
            a=.5+x1; a1=.5-x1
            for s0 in ({min(2*x1,free),0.} if not cor5 else {2*x1,min(2*x1,free),0.}):
                for A in sorted({a}|set(np.linspace(a/8,a,8))|({y+x1} if 0<y+x1<=a else set())):
                    A1=min(a1,2*a1+s0-A)
                    if A1<=0: continue
                    if cor5 and A<s0: continue
                    for AA in ({A1}|({-x1-y} if 0<-x1-y<=A1 else set())):
                        if abs(y-x1)<1e-12 or y>=max(x1,A-x1)-1e-12 or y<=-x1-AA+1e-12:
                            v=scheme(x1,s0,A,AA,R,L,cor5 and s0>free)[0]
                            if v<best: best=v; arg=(sg,round(x1,4),round(s0,4),round(A,4),round(AA,4))
    if not FL and x<0:                                                  # Corollary 4: bound at any x' with |x'|<|x|
        for z in np.linspace(x,-x,13)[1:-1]:
            v=bound(z,FR,FL,9,cor5) if z>=0 else (9.,None)
            if v[0]<best: best=v[0]; arg=('Cor4',round(z,3))+tuple(v[1] or ())
    return best,arg
if __name__=='__main__':
    # numbers of Section 3
    J=lambda x1,F,side=1:scheme(abs(x1),min(2*abs(x1),min(p for p,q,w in F)) if side==1 else 0.,.5+abs(x1),0,[],[])  if False else None
    def cost(x1,F):                                                     # F right components, beta=1 ; best over s0,A,A' at the point x1 itself
        best=9
        for A in np.linspace(.02,.5+abs(x1),60):
            for s0 in np.linspace(0,2*abs(x1),9):
                fr,fl=(F,[]) if x1>=0 else ([],F)
                if x1>=0 and s0>min(p for p,q,w in F): continue
                a1=.5-abs(x1); A1=min(a1,2*a1+s0-A)
                if A1<=0: continue
                best=min(best,scheme(abs(x1),s0,A,A1,fr,fl)[1])
        return best
    for name,F in (('q=1',[(.96,1.,1.)]),('[.6,1.06]',[(.6,1.06,1.)]),('[.6,.8]',[(.6,.8,1.)]),('[.7,1.3]',[(.7,1.3,1.)]),('q=1.5',[(1.46,1.5,1.)]),('q=2',[(1.96,2.,1.)])):
        print(name,' x1=0: %.3f ; max over 0<=x1<=.16: %.3f ; x1=1/6: %.3f ; x1=-1/6: %.3f'%(cost(0.,F),max(cost(x,F) for x in np.linspace(0,.16,9)),cost(1/6,F),cost(-1/6,F)),flush=True)
