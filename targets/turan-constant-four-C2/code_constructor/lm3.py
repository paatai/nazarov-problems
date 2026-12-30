# Curated by Paata Ivanisvili
from lm2 import *
def show(s):
    S=LM(s,C1=False); ex=(np.concatenate([-S.k,[0]])[None],S.k0-np.log(4))
    r=S.lp(-S.k,extra=ex); x=r.x[:S.n];C=S.val(x);b,P=S.rem(x,C);tr=.5;d0=r.x[S.n]
    for it in range(80):
        g=((np.conj(P)/abs(P)**2)[:,None]*(-S.Gt+1j*np.pi*S.Den)).real.T @ S.wt-(1+C/(C*C+s*s/4))*S.k; d=tr*np.maximum(x,.05*S.w)
        r=S.lp(-g,extra=ex,bounds=list(zip(np.maximum(0,x-d),x+d))+[(0,1)])
        if r.status!=0: tr/=2;continue
        x2=r.x[:S.n];C2=S.val(x2);b2,P2=S.rem(x2,C2)
        if b2>b+1e-7: x,C,b,P,d0=x2,C2,b2,P2,r.x[S.n];tr=min(.5,tr*1.2)
        else: tr/=2
        if tr<1e-3: break
    D=d0+np.cumsum(x)-S.s*(S.e[1:]+0)/2/np.pi; D-= (np.cumsum(x)[np.argmin(abs(S.e[1:]))])
    print("s=%.2f b=%.4f C=%.4f D(0)=%.4f mass(0,1)=%.4f"%(s,b,C,d0,x[(S.mid>0)&(S.mid<1)].sum()))
    print(" D:",[(round(float(t),2),round(float(v),3)) for t,v in zip(S.e[1:],D) if any(abs(t-q)<.011 for q in (-6,-4.98,-3.96,-3,-2.04,-1.56,-1.08,-.6,-.4,-.2,0,.2,.4,.6,.7,.8,.9,1,1.2,1.4,1.6,2.08,2.56,3.04,4,4.96,5.92,6.88))])
    print(" density/(s/2pi):",[(round(float(t),2),round(float(v/w*2*np.pi/s),2)) for t,v,w in zip(S.mid,x,S.w) if v/w*2*np.pi/s>1.3 or abs(t)>1.6][:70])
for s in (.8,2.): show(s)
