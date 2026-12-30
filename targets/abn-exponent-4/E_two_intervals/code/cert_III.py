# Curated by Paata Ivanisvili
# Case III of the Main Theorem (Section 9.9): 0<k<=1/20, 0<q<=k/2, two levels. Variables tau=q/k in [0,1/2], u=sqrt(k) in [0,.2237].
# On each box: n <= nu*q/sb (closed form), H_N >= h*q/sb, R=h/nu; verified: (alpha) 2 L tau nu M2(R-1) >= sb   or   (beta) 2 L M2(R-1)/(1+k) >= (R-sb/nu)/(1-q).
from ivlib import *
def closed(tau,u):
    """returns sb, nu_hat = sb*n/q (upper bound for the second height), all regular at tau=0, u=0"""
    k=u*u; sb=u/(1+2*k).sqrt(); cb=((1+k)/(1+2*k)).sqrt(); T=(1+tau).sqrt(); C=(1-sb*sb*T*T).sqrt(); E=cb*T+C
    sp=sb*tau/E; cp=(1-sp*sp).sqrt(); XH=(C-sb)*(1-sb*E).sqrt()/(2*C*E).sqrt(); ZH=(tau/(T+1))/(2*T).sqrt()*(tau/E)/((1+cp)*cp).sqrt(); D=1-XH*ZH
    if not D>0: return sb,None,T,cb
    return sb,(sb+(1+sb*ZH)/D*(1-sb*E)/E)/2,T,cb
def hhat(tau,u,sb,T,cb):   # lower bound of sb*H_N/q for q<=.06
    y=sb*T/cb; y2=y*y; q=tau*u*u; return PI/4*(cb/T)/(1-y2/3+y2*y2/5)*(1-arb('1.022')*q/(1-q))
def check(t1,t2,u1,u2):
    tau=iv(t1,t2); u=iv(u1,u2); sb,nu,T,cb=closed(tau,u)
    if nu is None: return None
    nu=hi(nu); h=lo(hhat(tau,u,sb,T,cb)); R=h/nu*(1-1e-15); k2=u2*u2*(1+1e-15); d=k2/(1+k2); L=1-2.6*d-20*d*d; M=M2(R-1)
    if 2*L*t1*nu*M>hi(sb)*(1+1e-12): return 'N',2*L*t1*nu*M/hi(sb)
    r=(2*L*M/(1+k2))/((R-lo(sb)/nu)/(1-t2*k2)); return ('B',r) if r>1+1e-9 else None
if __name__=='__main__':
    U=math.sqrt(.05)*(1+1e-12); st=[(i/40,(i+1)/40,U*j/16,U*(j+1)/16) for i in range(20) for j in range(16)]; n=0; mb=9; cnt={'N':0,'B':0}
    while st:
        b=st.pop(); r=check(*b); n+=1
        if r: cnt[r[0]]+=1; mb=min(mb,r[1]) if r[0]=='B' else mb; continue
        t1,t2,u1,u2=b; assert t2-t1>1e-6,b
        if (t2-t1)*.9>(u2-u1): m=(t1+t2)/2; st+=[(t1,m,u1,u2),(m,t2,u1,u2)]
        else: m=(u1+u2)/2; st+=[(t1,t2,u1,m),(t1,t2,m,u2)]
    print('Case III verified on',n,'boxes',cnt,'smallest ratio in (beta) %.4f'%mb)
