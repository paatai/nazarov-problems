# Curated by Paata Ivanisvili
# every step of the proof of: D' <= 2/(exp(2 lam s)-1) D, D=-(log Phi)', Phi=E(P_{lam s}|P_s f|^2)^P, 1<P<=2
import numpy as np
from mono import C
rng=np.random.default_rng(5);err=dict()
def upd(k,v):err[k]=max(err.get(k,0),v)
for n in (1,2,3,4):
    c=C(n);I=np.arange(c.N);fl=lambda u,i:u[I^(1<<i)]
    for trial in range(60):
        f=(rng.normal(size=c.N)+1j*rng.normal(size=c.N))*np.exp(.8*rng.normal(size=c.N));t=np.exp(rng.uniform(-3,.7));w=np.exp(2*rng.normal(size=c.N))*(rng.random(c.N)<.6)+1e-9;Th=np.real(c.P(t,w))
        Lf=c.L(f);LT=np.real(c.L(Th));L2T=np.real(c.L(LT));L2f=c.L(Lf);E=np.mean
        r=E(abs(f)**2*Th);r1=E(abs(f)**2*LT)-2*np.real(E(np.conj(f)*Lf*Th));r2=E(abs(f)**2*L2T)-4*np.real(E(np.conj(f)*Lf*LT))+2*E(Th*(abs(Lf)**2+np.real(np.conj(f)*L2f)))
        v=[fl(f,i)-f for i in range(n)];T=[fl(Th,i) for i in range(n)]
        upd('1 r\'=-1/2 sum E Th|v|^2',abs(r1+.5*sum(E(Th*abs(z)**2) for z in v))/r)
        upd('2 r\'\' formula',abs(r2-sum(E(Th*abs(z)**2) for z in v)-.25*sum(E(Th*abs(fl(v[i],j)-v[i])**2) for i in range(n) for j in range(n) if i!=j))/r)
        Hf=.5*sum((Th+T[i])*v[i] for i in range(n));upd('3 Hf',np.abs(Hf-(LT*f-Th*Lf-c.L(Th*f))).max()/r**.5)
        K=r2-E(abs(Hf)**2/Th);K2=sum(E(Th*abs(z)**2) for z in v)+.25*sum(E((fl(T[i],j)-T[i]*T[j]/Th)*np.real(np.conj(v[i])*v[j])) for i in range(n) for j in range(n) if i!=j)-.25*sum(E((Th+T[i])**2/Th*abs(v[i])**2) for i in range(n))
        upd('4 K identity',abs(K-K2)/r)
        vp=(1-np.exp(-t))/(1+np.exp(-t));upd('5 constant',abs((1-vp)**2/(2*vp)-2/(np.exp(2*t)-1))*vp)
        # covariance: Th_ij Th - Th_i Th_j = Th^2 Cov
        nu=lambda z:np.prod([(1-np.exp(-t))/2 if z>>k&1 else (1+np.exp(-t))/2 for k in range(n)]);NU=np.array([nu(z) for z in range(c.N)])
        x=rng.integers(c.N);mu=w[x^I]*NU;mu/=mu.sum();chi=np.array([[vp if not z>>k&1 else 1/vp for z in range(c.N)] for k in range(n)])
        for i in range(n):
            upd('6 Th_i/Th=E chi_i',abs(T[i][x]/Th[x]-chi[i] @ mu)/abs(T[i][x]/Th[x]))
            for j in range(n):
                if i!=j:upd('7 Th_ij/Th=E chi_i chi_j',abs(fl(T[i],j)[x]/Th[x]-(chi[i]*chi[j]) @ mu)*Th[x]/fl(T[i],j)[x])
        upd('8 K >= a r\' (violation)',max(0,2/(np.exp(2*t)-1)*r1-K)/r)
        # final identity: (log Phi)'' = P^2 Var_m(L psi+e)+L^2 NN + P E b (r''-e^2 R)
        P=rng.uniform(1.01,2);lam=np.exp(rng.uniform(-1,2));s=np.exp(rng.uniform(-3,0));rho=lam*s;Lc=1+lam;g=c.P(s,f);Pr=lambda u:np.real(c.P(rho,u));F=abs(g)**2;Ng=c.L(g);dF=-2*np.real(np.conj(g)*Ng);d2=2*abs(Ng)**2+2*np.real(np.conj(g)*c.L(Ng));N=lambda u:np.real(c.L(u))
        R=Pr(F);q1=Pr(dF)+N(R);q2=Pr(d2)+2*N(Pr(dF))+N(N(R));I0=E(R**P);sc=I0**(-1/P);R=R*sc;q1=q1*sc;q2=q2*sc;b=R**(P-1);e=-q1/R;m=R**P;psi=((P-1)*N(R)/R+N(b)/b)/P;var=E(m*(Lc*psi+e)**2)-E(m*(Lc*psi+e))**2
        NN=(2-P)*E(b*N(N(R)))+(P-1)*E(R**(P-2)*N(R)**2)-E(R**(2-P)*N(b)**2)
        h=1e-3;ph=lambda s:np.log(E(np.real(c.P(lam*s,abs(c.P(s,f))**2))**P));fd=(ph(s+h*s)-2*ph(s)+ph(s-h*s))/(h*s)**2
        upd('9 final identity (finite differences)',abs(fd-(P*P*var+Lc**2*NN+P*E(b*(q2-e*e*R))))/(abs(fd)+1));upd('10 NN<0',max(0,-NN));upd('11 e<0',max(0,-e.min()))
# Lemma B: the four AM-GM
A,B,Cc,D=np.exp(3*rng.normal(size=(4,20000)));k=rng.random(20000);a,b,cc,d=A**k,B**k,Cc**k,D**k
full=(1-k)*(a+d-b-cc)*(A+D-B-Cc)+k*(A**(k-1)*(A-B)*(A-Cc)+B**(k-1)*(B-A)*(B-D)+Cc**(k-1)*(Cc-A)*(Cc-D)+D**(k-1)*(D-B)*(D-Cc))-(A**(1-k)*(a-b)*(a-cc)+B**(1-k)*(b-a)*(b-d)+Cc**(1-k)*(cc-a)*(cc-d)+D**(1-k)*(d-b)*(d-cc))
am=sum((1-k)*X+k*Y-Z for X,Y,Z in ((d*A,D**(k-1)*B*Cc,A**(1-k)*b*cc),(a*D,A**(k-1)*B*Cc,D**(1-k)*b*cc),(cc*B,Cc**(k-1)*A*D,B**(1-k)*a*d),(b*Cc,B**(k-1)*A*D,Cc**(1-k)*a*d)))
sc=(A+B+Cc+D)**(1+k);upd('12 Lemma B identity',np.max(np.abs(full-am)/(np.abs(am)+sc)));upd('13 Lemma B sign',max(0,-(am/sc).min()))
for k_,v_ in err.items():print('%-45s max error %.1e'%(k_,v_))
