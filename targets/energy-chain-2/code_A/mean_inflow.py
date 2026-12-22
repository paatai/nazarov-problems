"""Curated by Paata Ivanisvili.
Evidence only: long-time average of the energy input f u_0 for periodic bang-bang forcing (period P, duty d) and for some feedback rules."""
import numpy as np
# time average of f u_0 for periodic bang-bang f with period P, duty d, vectorized over parameters; 80 sites, outflow end
Ps=np.array([0.5,1,1.5,2,2.5,3,3.5,4,5,6,7,8,10,14,20]); ds=np.array([.5,.6,.7,.8,.85,.9,.95,.98])
P,D=[x.ravel() for x in np.meshgrid(Ps,ds,indexing='ij')]
N=80; dt=0.02; T=600.
u=np.ones((N+1,P.size))
def rhs(u,f):
    d=np.empty_like(u); d[0]=f-u[0]*u[1]; d[1:-1]=u[:-2]**2-u[1:-1]*u[2:]; d[-1]=u[-2]**2-u[-1]**2; return d
acc=np.zeros(P.size); cnt=0; E=np.zeros(P.size)
for s in range(int(T/dt)):
    t=s*dt; f=((t/P)%1<D)*1.0
    k1=rhs(u,f); k2=rhs(u+.5*dt*k1,f); k3=rhs(u+.5*dt*k2,f); k4=rhs(u+dt*k3,f); un=u+dt/6*(k1+2*k2+2*k3+k4)
    if t>200: acc+=f*.5*(u[0]+un[0]); cnt+=1; E+=(u[40:60]**2).mean(0)
    u=un
acc/=cnt; E/=cnt
o=np.argsort(-acc)[:12]
for i in o: print("P=%5.1f d=%.2f  <f u0>=%.4f  mean energy far=%.4f"%(P[i],D[i],acc[i],E[i]))
# feedback strategies
def fb(name,rule):
    u=np.ones((N+1,1)); acc=0; cnt=0; ff=0
    for s in range(int(T/dt)):
        f=float(rule(u[:,0],s*dt)); k1=rhs(u,f); k2=rhs(u+.5*dt*k1,f); k3=rhs(u+.5*dt*k2,f); k4=rhs(u+dt*k3,f); un=u+dt/6*(k1+2*k2+2*k3+k4)
        if s*dt>200: acc+=f*.5*(u[0,0]+un[0,0]); ff+=f; cnt+=1
        u=un
    print("%-28s <f u0>=%.4f  <f>=%.3f"%(name,acc/cnt,ff/cnt))
for c in (.6,.8,.9,1.0,1.1): fb("f=1{u1<%.1f u0}"%c,lambda u,t,c=c:u[1]<c*u[0])
for c in (.8,.9,1.0,1.05,1.1): fb("f=1{u1<%.2f}"%c,lambda u,t,c=c:u[1]<c)
for c in (.8,.9,1.0,1.05,1.1): fb("f=1{u2<%.2f}"%c,lambda u,t,c=c:u[2]<c)
