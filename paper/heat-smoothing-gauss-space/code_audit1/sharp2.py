# Curated by Paata Ivanisvili
# n = 1: are the constants 2d/p in |Nf|_p >= (2d/p)|f|_p and (2d/(p(p-1)))^(1/2) in |f'|_p >= ... also asymptotically sharp?
# f = projection of the exponential exp(tau x), pX = p tau, to the d-tails (functions of Cortooms), in the variable g = f gamma^(1/p)
import numpy as np, math
def test(p,d,shift,m=30000):
    pp=p/(p-1); a=math.sqrt(2/pp); s=p/(2*(p-1)); X=2*math.sqrt(s)*(math.sqrt(d)+shift)
    R=max(X+9*math.sqrt(p),(math.sqrt(4*d)+8)/a); x=np.linspace(-R,R,m); h=x[1]-x[0]; u=a*x
    G=np.exp(-(x-X)**2/(2*p)); dG=-(x-X)/p*G; ddG=(((x-X)/p)**2-1/p)*G
    lg=-u*u/4+math.log((2*math.pi)**-.25*math.sqrt(a))      # scaled recurrence: psi_k = P*exp(lg)
    g=G.copy(); dg=dG.copy(); ddg=ddG.copy()
    Pm,P=np.zeros(m),np.ones(m)
    for k in range(d):
        Pn=(u*P-math.sqrt(k)*Pm)/math.sqrt(k+1)
        e=np.exp(np.clip(lg,-745,None))*(lg>-740); Q=P*e
        dP=a*(math.sqrt(k)*Pm-math.sqrt(k+1)*Pn)/2*e; ddP=a*a*(u*u/4-k-.5)*Q
        c=np.sum(G*Q)*h; g-=c*Q; dg-=c*dP; ddg-=c*ddP; Pm,P=P,Pn
        big=np.maximum(np.abs(P),np.abs(Pm)); f=np.where(big>1e60,big,1.0); P=P/f; Pm=Pm/f; lg=lg+np.log(f)
    # f = g e^{x^2/2p}: f' -> g'+xg/p ; Nf = -f''+xf' -> -(g''+2xg'/p+(1/p+x^2/p^2)g)+x(g'+xg/p)
    f1=dg+x*g/p; Nf=-(ddg+2*x*dg/p+(1/p+x*x/p**2)*g)+x*f1
    n=lambda v:(np.sum(np.abs(v)**p)*h)**(1/p)
    return n(Nf)/n(g)/d*p/2, n(f1)/n(g)/math.sqrt(2*d/(p*(p-1)))
for p in (3.,4.,6.):
    for d in (16,64,256,1024,2500):
        best=min((test(p,d,sh) for sh in (0,.3,.6,1.,1.5)),key=lambda t:t[0]); b2=min(test(p,d,sh)[1] for sh in (0,.3,.6,1.,1.5))
        print('p=%g d=%d  |Nf|/((2d/p)|f|)=%.4f   |f\'|/(const |f|)=%.4f'%(p,d,best[0],b2),flush=True)
