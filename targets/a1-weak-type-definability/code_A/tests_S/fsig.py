# Curated by Paata Ivanisvili : numerical test of Lemma lem:Fsig (biconcavity) and of the expansion eq:expand
import gmpy2, random, sys
from gmpy2 import mpfr as R, sqrt, log
gmpy2.get_context().precision=900
random.seed(int(sys.argv[1])); two=R(2)
def build(Lam,p_rho,n,kfun,d0):
    de=two**(-Lam); ka=de/Lam; kp=ka*p_rho*de
    us=[d0+(1-d0)*R(i)/n for i in range(n+1)]; us[-1]=R(1)
    Sg=[Lam*u*(1-u)+kfun(u) for u in us]; Sg[-1]=R(0)
    # tau, phi at the nodes
    sl=[(Sg[i+1]-Sg[i])/(us[i+1]-us[i]) for i in range(n)]
    for i in range(1,n): assert sl[i]<=sl[i-1]
    ph=[None]*(n+1); ph[n]=sqrt(1-kp)
    for i in range(n-1,-1,-1): ph[i]=ph[i+1]-(us[i+1]-us[i])*sqrt(1+ka*sl[i])
    ta=[us[i]+ka*Sg[i] for i in range(n+1)]
    ue=us[0]-ph[0]**2/ta[0]; s0=(ta[0]**2/ph[0]**2-1)/ka
    assert s0>=sl[0],(float(s0),float(sl[0]))
    U=[ue]+us; PH=[R(0)]+ph; TA=[R(0)]+ta; DP=[sqrt(1+ka*s0)]+[sqrt(1+ka*x) for x in sl]
    return dict(U=U,PH=PH,TA=TA,DP=DP,kp=kp,ka=ka,de=de,ue=ue,Sg=Sg,us=us)
def F(S,u,v):
    if v>u: u,v=v,u
    if u>=1: return 1-(u-v)
    U,PH,TA,DP,kp=S['U'],S['PH'],S['TA'],S['DP'],S['kp']
    def L(x):
        i=0
        while i<len(DP)-1 and U[i+1]<=x: i+=1
        ph=PH[i]+DP[i]*(x-U[i]); ta=TA[i]+DP[i]**2*(x-U[i]); return kp+ph*ph-(x-v)*ta, i
    # v_B on the interval i: U_i-PH_i/DP_i
    if u>=S['ue']:
        l,i=L(u)
        if v>=U[i]-PH[i]/DP[i]: return l
    # zone a: first node i with v_B(U_i +)<=v
    for i in range(len(DP)):
        if U[i]-PH[i]/DP[i]<=v and i>0:
            x=U[i]; return kp+(u-v)*(L(x)[0]-kp)/(x-v)
    x=R(1); return kp+(u-v)*(v-kp)/(1-v)
bad=0
for rep in range(6):
    Lam=random.choice([20,40,80]); rho=R(random.choice([0,0.7,5,40])); a=random.random()*3-0.5; c=random.random()*1.5
    kf=lambda u:(1-u)*(a+c*u*u)+(0.005/(u+0.05)-0.005/1.05)
    S=build(Lam,rho,60,kf,R('0.05')); de=S['de']
    def rv():
        k=random.random()
        if k<.3: return de*R(random.random()*2-1.2)
        if k<.5: return R(random.random())
        if k<.7: return -two**(-random.random()*Lam*1.5)
        if k<.8: return S['ue']*R(random.random()*2)
        if k<.9: return 1-two**(-random.random()*Lam)
        return two**(-random.random()*Lam*1.5)
    for t in range(6000):
        a1,c1,e=rv(),rv(),rv(); s=R(random.random()); m=s*a1+(1-s)*c1
        d=F(S,m,e)-s*F(S,a1,e)-(1-s)*F(S,c1,e)
        if d<-two**(-800): bad+=1; print('conc',Lam,float(rho),a1.__format__('.4e'),c1.__format__('.4e'),e.__format__('.4e'),(d/S['ka']/de).__format__('.3e'))
        w=rv(); w=min(w,R(1)); 
        if F(S,w,w)<S['kp']-two**(-800): bad+=1; print('diag')
        if bad>10: break
print('biconcavity: bad',bad)
# expansion
for Lam in [40,80,160]:
    n=4000; a,c=2.0,1.5; kf=lambda u:(1-u)*(a+c*u*u); rho=R('2.3'); S=build(Lam,rho,n,kf,R('0.05')); de=S['de'];ka=S['ka']
    g1=lambda u:(u-u**4)/12
    mx=0
    for i in range(0,n,200):
        u=S['us'][i]
        for eta in [R(0),R('0.3'),R(1),R(5)]:
            v=de*(eta-u*u/2); ph,ta=S['PH'][i+1],S['TA'][i+1]; L=S['kp']+ph*ph-(u-v)*ta
            Nb=u*v+de**2*g1(u)+de*u*(1-u)*v
            K=lambda x:a*(1-x)**2/2+c*((1-x**3)/3-(1-x**4)/4); kd=lambda x:-(a+c*x*x)+(1-x)*2*c*x
            m=400; q=sum(kd(u+(1-u)*(R(j)+R('.5'))/m)**2 for j in range(m))*(1-u)/m/(4*Lam)
            f=rho*(1-u)+u*(K(u)+q)+kf(u)*eta
            r=(L-Nb)/(ka*de)-f; mx=max(mx,abs(float(r))/float(1-u))
    print('expansion: Lam',Lam,'max |error|/(1-u) =',mx,' times Lam =',mx*Lam)
