# Curated by Paata Ivanisvili
# (A) Taylor formula  P_{T-s}|P_s f|^2(y) = sum_U z^{|U|} |d_U f(e^{-T}y)|^2, z=e^{-2s}-e^{-2T}
# (B) level step: r_a = P_{rho1-a}|P_{s+a}f|^2, rt_a = P_{rho2-L1 a}(P_{L1 a} r_a)^2 : (log rt)'' >= al (log rt)', al=max(L1*2/(e^{2rho2}-1), 2/(e^{2rho1}-1)), pointwise, any L1>=0
# (C) 4<p<=8: Phi=E(P_{l2 s}(P_{l1 s}|P_s f|^2)^2)^{p/4}: D' <= max((1+l1)2/(e^{2 l2 s}-1), 2/(e^{2 l1 s}-1)) D
import numpy as np, itertools
from mono import C
rng=np.random.default_rng(7);eA=0;mB=9;mC=9;mCD=-9
for n in (1,2,3,4):
    c=C(n);X=np.array([[1-2*((x>>i)&1) for i in range(n)] for x in range(c.N)],float);Rl=lambda t,u:np.real(c.P(t,u))
    for tr in range(400):
        f=(rng.normal(size=c.N)+1j*(tr%2)*rng.normal(size=c.N))*np.exp((tr%4)*.6*rng.normal(size=c.N));T=np.exp(rng.uniform(-3,1));s=T*rng.random();fh=c.H @ f/c.N
        if tr<20:
            y=rng.integers(c.N);z=np.exp(-2*s)-np.exp(-2*T);tot=0
            for U in range(c.N):
                S=[k for k in range(c.N) if k&U==U];val=sum(fh[k]*np.prod([np.exp(-T)*X[y,i] for i in range(n) if (k&~U)>>i&1]) for k in S);tot+=z**bin(U).count('1')*abs(val)**2
            eA=max(eA,abs(tot-Rl(T-s,abs(c.P(s,f))**2)[y])/tot)
        # analytic derivatives through truncated Taylor arithmetic (2-jets)
        def heat(j,t,t1):                                  # jet of P_{t+t1 a} applied to jet j=(u,u',u'')
            N=c.L;u,u1,u2=j;v=u,u1-t1*N(u),u2-2*t1*N(u1)+t1*t1*N(N(u));return tuple(c.P(t,q) for q in v)
        ab2=lambda j:(abs(j[0])**2,2*np.real(np.conj(j[0])*j[1]),2*abs(j[1])**2+2*np.real(np.conj(j[0])*j[2]))
        sq=lambda j:(j[0]**2,2*j[0]*j[1],2*j[1]**2+2*j[0]*j[2]);re=lambda j:tuple(np.real(q) for q in j)
        rho1,rho2=np.exp(rng.uniform(-4,1,size=2));L1=np.exp(rng.uniform(-2,4));z0=np.zeros(c.N)
        r=re(heat(ab2(heat((f,z0,z0),s,1.)),rho1,-1.));rt=re(heat(sq(re(heat(r,0.,L1))),rho2,-L1));al=max(L1*2/np.expm1(2*rho2),2/np.expm1(2*rho1))
        mB=min(mB,((rt[0]*rt[2]-rt[1]**2-al*rt[0]*rt[1])/(rt[0]*abs(rt[2])+rt[1]**2+al*rt[0]*abs(rt[1])+1e-300)).min())
        l1,l2=np.exp(rng.uniform(-1,3,size=2));q=rng.uniform(1.001,2);s=np.exp(rng.uniform(-4,0))
        R2=re(heat(sq(re(heat(ab2(heat((f,z0,z0),s,1.)),l1*s,l1))),l2*s,l2));u,u1,u2=R2;I=np.mean(u**q);I1=q*np.mean(u**(q-1)*u1);I2=q*np.mean(u**(q-1)*u2)+q*(q-1)*np.mean(u**(q-2)*u1**2);D=-I1/I;Dp=(I1/I)**2-I2/I
        al=max((1+l1)*2/np.expm1(2*l2*s),2/np.expm1(2*l1*s));mC=min(mC,(al*D-Dp)/(al*D+abs(Dp)));mCD=max(mCD,Dp/D)
print('(A) max rel. error %.1e   (B) min %.2e   (C) min %.2e, max of D\'/D %.2e'%(eA,mB,mC,mCD))
