# Sanity checks (evidence only) for blind_reconstruction_B2.md
# 1. formula (1.2) for the outcome of a collision in the variables (xi', q'), against direct sampling
# 2. the probability 1/160 in Lemma 7, 3. claim (G) of Lemma 8: allowed outcomes for |v_*| << |v|
import numpy as np
rng=np.random.default_rng(1)
def direct(xi,q,xs,qs,N):
    th=rng.uniform(0,2*np.pi,N)
    v=np.stack([np.full(N,xi),np.full(N,np.sqrt(q)),np.zeros(N)],1)
    w=np.stack([np.full(N,xs),np.sqrt(qs)*np.cos(th),np.sqrt(qs)*np.sin(th)],1)
    s=rng.normal(size=(N,3)); s/=np.linalg.norm(s,axis=1)[:,None]
    r=np.linalg.norm(v-w,axis=1); c=(v+w)/2
    a=c+r[:,None]*s/2; b=c-r[:,None]*s/2
    return r,a[:,0],a[:,1]**2+a[:,2]**2,b[:,0],b[:,1]**2+b[:,2]**2
def formula(xi,q,xs,qs,N):
    rm=np.sqrt((q+qs)/2+(xi-xs)**2/4)
    r=rng.uniform(-rm,rm,N); t=q+qs+2*np.sqrt(q*qs)*np.cos(rng.uniform(0,2*np.pi,N))
    S=q+qs+(xi-xs)**2/2-2*r**2; ok=t<2*S
    qp=S/2+0.5*np.sqrt(np.maximum(t*(2*S-t),0))*np.cos(rng.uniform(0,2*np.pi,N))
    V=(xi+xs)/2
    return 2*rm*ok,V+r,qp,V-r,S-qp
N=4000000
fs=[lambda a,b,c,d:1+0*a,lambda a,b,c,d:np.cos(a+2*b)*np.exp(-c*c-d),lambda a,b,c,d:abs(a)*b**1.5/(1+d)]
for z in [(0.3,1.0,-0.7,0.4),(1.2,0.0,-0.5,0.9),(0.8,0.0,-0.6,0.0),(0.1,2.0,0.15,0.02)]:
    A=direct(*z,N);B=formula(*z,N)
    print('kernel',z,[(round(float(np.mean(A[0]*f(*A[1:]))),4),round(float(np.mean(B[0]*f(*B[1:]))),4)) for f in fs])
# Lemma 7: S=q+q_*, xi^2+xi_*^2<=1e-4 S, domain |xi'|<=2R, q'<=R^2
worst=1
for k in range(400):
    R=1.0; q=R*R*rng.uniform()**0.3; qs=R*R*rng.uniform()**0.3
    if k%4==0: q=qs=R*R
    S=q+qs; ph=rng.uniform(0,2*np.pi); m=1e-2*np.sqrt(S)
    w,a,b,c,d=direct(m*np.cos(ph),q,m*np.sin(ph),qs,20000)
    ok=(abs(a)<=2*R)&(abs(c)<=2*R)&(b<=R*R)&(d<=R*R)&(abs(a)>=0.2*np.sqrt(S))&(abs(c)>=0.2*np.sqrt(S))
    worst=min(worst,ok.mean())
print('Lemma 7: smallest fraction of good outcomes',worst,'claimed',1/160)
# (G): v on the boundary or inside of [-2,2]x{|v_perp|<=1}, |v_*|<=0.02|v|
worst=1
for k in range(2000):
    if k%3==0: xi,p=2.0,rng.uniform()
    elif k%3==1: xi,p=2*rng.uniform(),1.0
    else: xi,p=2.0,1.0
    n=np.hypot(xi,p); u=rng.normal(size=3); u*=0.02*n*rng.uniform()/np.linalg.norm(u)
    w,a,b,c,d=direct(xi,p*p,u[0],u[1]**2+u[2]**2,20000)
    x=(a*a+b)/(xi*xi+p*p+u@u)
    ok=(abs(a)<=2)&(abs(c)<=2)&(b<=1)&(d<=1)&(x>0.04)&(x<0.96)
    worst=min(worst,float((w*ok).mean()/n))
print('(G): smallest rate of good outcomes / |v|',worst)
