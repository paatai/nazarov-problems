# Curated by Paata Ivanisvili
# Evidence only.  Q1: the functions f_1, f_2, f_3 of the report, two steps of type (B), checked on grids in high precision.  Q4: quotient of the two one-step functions.
from mpmath import mp, mpf, log, exp, sin, pi, betainc, floor, ceil, e
import random
mp.dps=60
def phi_pair(x,k,p):                       # (phi, 1-phi) for phi=q(D^2), q(t)=P(Bin(2p,t)>=p)
    if x==0: return mpf(1),mpf(0)
    s=x*x*k*(k+1)/6*(1-x*x*(3*k*k+3*k-1)/60) if abs(x)*k<mpf(10)**-8 else None                  # 1-D: two terms of the Taylor series, relative error < 1e-30
    D=sin((2*k+1)*x/2)/((2*k+1)*sin(x/2)); oneD=s if s is not None else 1-D
    u=D*D; v=oneD*(1+D)
    return betainc(p,p+1,0,u,regularized=True), betainc(p+1,p,0,v,regularized=True)
worst={'phi outside':0,'1-phi':0,'star':0,'difference':0}
for beta,fac in ((mpf(1),1),(mpf('0.5'),1),(mpf('0.5'),7),(mpf('0.05'),1),(mpf('0.05'),30)):
    n=[mpf(max(480,int(ceil(5/beta))))]; b=[mpf(1)]; ph=[]
    f=[lambda x,n1=n[0]: 2*n1*log(abs(sin(x/2)))]               # log f_1
    for step in range(2):
        rho=exp(-b[-1]); R=ceil(80*beta/rho*fac); N=n[-1]*R; k=int(ceil(2*pi/rho)); p=int(floor(N*rho/54)); bn=b[-1]+3+32*beta/rho
        assert 4*p*k<=N/2 and bn>=b[-1]+log(8)+beta*N/(2*p)
        if p>200000 or k>10**6: break    # too large for this test
        lo=f[-1]; g=lambda x,lo=lo,k=k,p=p: lo(x)+log(phi_pair(x,k,p)[1])
        for i in range(60):                                      # |x|>=rho
            x=rho*exp(log(pi/rho)*mpf(i)/59); a=phi_pair(x,k,p)[0]; worst['phi outside']=max(worst['phi outside'],float(a*mpf(4)**p)); worst['difference']=max(worst['difference'],float(a*exp(lo(x))*4*exp(beta*n[-1])))
        for i in range(60):                                      # |x|<=rho
            x=rho*exp(-(bn-b[-1])*2*mpf(i)/59); a,c=phi_pair(x,k,p)
            if x<rho/8: worst['1-phi']=max(worst['1-phi'],float((log(c)-2*p*log(8*x/rho))/p))
            worst['difference']=max(worst['difference'],float(a*exp(lo(x))*4*exp(beta*n[-1])))
            if x<=exp(-bn): worst['star']=max(worst['star'],float(exp((g(x)-log(mpf(1)/4)-beta*N/bn*log(x))/p)))
        print('beta',beta,'n',int(n[-1]),'R',int(R),'k',k,'p',p,'b_j',mp.nstr(b[-1],6),'-> b_{j+1}',mp.nstr(bn,6),'log f(rho_{j+1}) + beta n_{j+1} =',mp.nstr(g(exp(-bn))+beta*N,6))
        n.append(N); b.append(bn); f.append(g)
print('all must be <=1 (phi 4^p, difference*4e^{beta n_j}, star^(1/p)) or <=0 (1-phi):',worst)
def U(x,R,be): return min(R*x,x+3+32*be*exp(x)) if R>=80*be*exp(x) else R*x
def Lo(x,R,be): return max(be*R*x if R<=exp(x/2) else 0,be*min(R,exp(x)),be*min(R,exp(x/2))*x)      # with c=1
random.seed(1); w1=w2=0
for _ in range(40000):
    be=mpf(10)**(-random.random()*2); x=2*log(1/be)+random.random()*30; R=8*exp(random.random()*(x+6)); q=U(x,R,be)/Lo(x,R,be)
    if exp(x/2)<=R<=80*be*exp(x): w2=max(w2,q*be/log(R))
    else: w1=max(w1,q*be*be)
print('Q4 (c=1): max of beta^2 U/Lo outside the window',mp.nstr(w1,5),'  max of beta U/(Lo log R) in the window',mp.nstr(w2,5))
