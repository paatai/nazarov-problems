# Curated by Paata Ivanisvili
# Random test of the corner family of Section 7 (Lemma 11 of constructor_S.md) with exact piecewise linear S (so F[S,0] is an explicit algebraic function).
import random, sys, bisect
from mpmath import mp, mpf, log, sqrt
E=int(sys.argv[1]); mp.dps=int(sys.argv[2]); n=int(sys.argv[3]); seed=int(sys.argv[4]); UM=mpf(sys.argv[5]) if len(sys.argv)>5 else None
kap=mpf(2)**(-E); lg2=log(mpf(2)); Lam=mpf(E)
for _ in range(300): Lam=E-log(Lam)/lg2
dl=kap*Lam; l=log(Lam); r=kap/l**3; K=(1+5*dl)/lg2; L=log(1/r); CM=mpf(4); M=2*L+CM; Er=4*kap*K*L*r; C1=mpf(60); C9=mpf(12)
d=dl*Lam; A=lambda t:t*(1-t); Sf=lambda t: Lam*A(t)+C9*t*(1-t)*(l+log(2/t)/lg2)
nodes=[d]; q=mpf(2)**(mpf(1)/8)
while nodes[-1]*q<mpf(1)/2: nodes.append(nodes[-1]*q)
m=24
nodes+= [mpf(1)/2+mpf(j)/(2*m) for j in range(0 if nodes[-1]<mpf(1)/2 else 1,m+1)]
S=[Sf(t) for t in nodes]; S[-1]=mpf(0)
sl=[(S[i+1]-S[i])/(nodes[i+1]-nodes[i]) for i in range(len(nodes)-1)]
assert all(sl[i]>=sl[i+1] for i in range(len(sl)-1))
Ph=[sqrt(1+kap*s) for s in sl]
Phi1=1-sum(Ph[i]*(nodes[i+1]-nodes[i]) for i in range(len(sl))); tau1=nodes[0]+kap*S[0]
ue=nodes[0]-Phi1**2/tau1; q0=Phi1/(nodes[0]-ue)
print("E",E,"Lam",mp.nstr(Lam,7),"l",mp.nstr(l,5),"uf",mp.nstr(l**-3,5),"x_c/(delta^2/12)",mp.nstr(-ue/(dl**2/12),8),"slope order at d ok:",q0>=Ph[0], "tau check",mp.nstr(q0**2*(nodes[0]-ue)-tau1,3))
T=[ue]+nodes; P=[q0]+Ph   # Phi' on [T[i],T[i+1]]
PH=[mpf(0)]; TA=[mpf(0)]
for i in range(len(P)): h=T[i+1]-T[i]; PH.append(PH[-1]+P[i]*h); TA.append(TA[-1]+P[i]**2*h)
print("Phi(1)-1",mp.nstr(PH[-1]-1,3),"tau(1)-1",mp.nstr(TA[-1]-1,3))
vB=[T[i]-PH[i]/P[i] for i in range(len(P))]  # v_B on segment i (constant, nonincreasing in i)
xc=-ue
def seg(u):
    i=bisect.bisect_right(T,u)-1; return min(max(i,0),len(P)-1)
def F0(u,v):
    if u<v: u,v=v,u
    if u>=1: return 1-(u-v)
    if u>ue:
        i=seg(u)
        if v>=vB[i]:
            ph=PH[i]+P[i]*(u-T[i]); ta=TA[i]+P[i]**2*(u-T[i]); return ph*ph-(u-v)*ta
    # zone a: find node j with vB[j]<=v<=vB[j-1] -> u_A=T[j]
    if v>=ue: return mpf(0) if u==v else None
    lo,hi=0,len(P)
    while lo<hi:
        mid=(lo+hi)//2
        if vB[mid]<=v: hi=mid
        else: lo=mid+1
    j=lo  # first segment with vB[j]<=v
    if j>=len(P): uA=mpf(1); val=v
    else: uA=T[j]; val=PH[j]**2-(uA-v)*TA[j]
    return val*(u-v)/(uA-v)
phi=lambda x:x*log(x)-x+1
def Phiw(p2,w):
    x=p2/r**2
    return r**2*phi(x) if x>=w else r**2*(phi(w)+log(w)*(x-w))
def w_of_p(p):
    if p<=0: return mpf(1)
    t=p/((1-C1*kap)*K*r**2); w=1+t+sqrt(2*t)
    for _ in range(400):
        f=w-1-log(w)-t; de=1-1/w; wn=w-f/de
        if wn<=1: wn=(1+w)/2
        if abs(wn-w)<=mpf(10)**(-mp.dps+20)*w: w=wn; break
        w=wn
    return w
iU=lambda U:F0(U-xc,-xc)
def Y(U,V,w):
    if U<V: U,V=V,U
    if V>=0: return U*V+iU(U)+iU(V)+kap*K*(1-U)*(1-V)*(M*U*V-Phiw((U+r)*(V+r),w))-Er*(U*U+V*V)
    if U>=0: return F0(U-xc,V-xc)-kap*K*(1-U)*Phiw(r*(U+r),w)-Er*U*U
    return F0(U-xc,V-xc)+kap*K*r*r*(w-1-log(w))
if UM is None: UM=3*l**-3
rnd=random.Random(seed)
def coord():
    k=rnd.random()
    if k<0.2: x=UM*mpf(rnd.random())
    elif k<0.6: x=UM*mpf(2)**(-rnd.uniform(0,1.3*E))
    elif k<0.8: x=dl*mpf(2)**(rnd.uniform(-12,12))
    elif k<0.9: x=dl*dl*mpf(2)**(rnd.uniform(-12,12))
    else: x=xc*mpf(2)**(rnd.uniform(-3,3))
    if rnd.random()<0.4: x=-x*(1 if rnd.random()<.8 else 20)
    return min(x,UM)
tol=mpf(10)**(-mp.dps+40); bad=[0]*6; wor=[mpf(0)]*6
# (f3)
for i in range(400):
    U=UM*mpf(2)**(-rnd.uniform(0,1.2*E)); u=U-xc; j=seg(u); ta=TA[j]+P[j]**2*(u-T[j])
    if ta<U+kap*K*(1-U)*U*(M-(1-r)*log(1+U/r)): bad[5]+=1
for it in range(n):
    u=coord(); a=coord(); b=coord()
    if rnd.random()<0.5: b=a*(1+mpf(2)**(-rnd.uniform(0,30)))
    b=min(b,UM)
    w=mpf(1) if rnd.random()<0.4 else w_of_p(mpf(2)**(-rnd.uniform(0,2.4*E)))
    if a!=b:
        t=mpf(rnd.random()); d1=Y(u,t*a+(1-t)*b,w)-t*Y(u,a,w)-(1-t)*Y(u,b,w)
        if d1<-tol: bad[0]+=1; wor[0]=min(wor[0],d1)
    t=coord(); p=mpf(2)**(-rnd.uniform(0,2.4*E)); d2=Y(t,t,w_of_p(p))-kap*p
    if d2<-tol: bad[1]+=1; wor[1]=min(wor[1],d2)
    a=coord(); b=-abs(coord())
    if Y(a,b,mpf(1))>tol: bad[2]+=1
    v=coord(); up=coord(); um=coord()
    if rnd.random()<0.5: um=up*(1-mpf(2)**(-rnd.uniform(0,20)))
    q1=Y(up,v,mpf(1))
    if q1>0:
        bad[4]+=1; d3=Y((up+um)/2,v,mpf(1))-(q1+Y(um,v,w_of_p(q1)))/2
        if d3<-tol: bad[3]+=1; wor[3]=min(wor[3],d3); print("jump",[mp.nstr(z,5) for z in (up,um,v,d3/q1)])
print("violations: concavity %d, diagonal %d, sign %d, jumps %d (of %d), slope (f3) %d"%tuple(bad),[mp.nstr(x,5) for x in wor])
