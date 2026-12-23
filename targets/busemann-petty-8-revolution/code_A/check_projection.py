# Curated by Paata Ivanisvili
"""Numerical test (evidence only) for Section 8 of constructor_A.md: projection bodies of bodies of revolution in R^3.
g = x/(z tan phi).  Expected: [min g_{Pi K}, max g_{Pi K}] lies in [1/max g_K, 1/min g_K] (order reversal), strictly unless K is an ellipsoid.
h_{Pi K}(phi) = (1/2) int |<theta_phi,v>| f_K(v) d sigma(v); the integral over each latitude is explicit, the rest is Gauss quadrature."""
import numpy as np
rng=np.random.default_rng(4)
J=7; m=2*np.arange(J+1)
gl,wl=np.polynomial.legendre.leggauss(60)
phi=np.linspace(0,np.pi/2,82)[1:-1]
def H(c,p):
    e=p[...,None]*m; return np.cos(e)@c,-np.sin(e)@(m*c),-np.cos(e)@(m*m*c)
def dens(c,al):
    h,h1,h2=H(c,al); return (h+h2)*(h+h1/np.tan(al))
def proj(c):
    out=[];der=[]
    for p in phi:
        tot=0;dt=0
        for a,b in ((0,np.pi/2-p),(np.pi/2-p,np.pi/2)):
            # quadratic substitution at the kink
            u=(gl+1)/2
            if a==0: al=b-(b-a)*u**2
            else: al=a+(b-a)*u**2
            w=wl/2*2*u*(b-a)
            A=np.sin(p)*np.sin(al);B=np.cos(p)*np.cos(al);Ap=np.cos(p)*np.sin(al);Bp=-np.sin(p)*np.cos(al)
            if a==0: F=2*np.pi*B; D=2*np.pi*Bp
            else:
                r=np.sqrt(np.maximum(A*A-B*B,0)); q=np.arcsin(np.clip(B/A,-1,1)); F=4*(r+B*q); D=4*(Ap*r/A+Bp*q)
            f=dens(c,al)*np.sin(al)
            tot+=(F*f*w).sum(); dt+=(D*f*w).sum()
        out.append(tot); der.append(dt)
    return np.array(out),np.array(der)   # factor 1/2*2 = 1
def grange(h,h1,p):
    x=h*np.sin(p)+h1*np.cos(p); z=h*np.cos(p)-h1*np.sin(p); return x/(z*np.tan(p))
# ball check
h,h1=proj(np.eye(J+1)[0]); print('ball: shadow',h.min(),h.max(),'pi=',np.pi)
viol=0;cnt=0;worst=-9;rat=0
while cnt<300:
    c=np.zeros(J+1);c[0]=1;q=rng.integers(1,J+1)
    c[1:q+1]=rng.normal(size=q)*10**rng.uniform(-2,-0.1)/(1+np.arange(1,q+1)**2)
    t=np.linspace(0,np.pi/2,500); a,b,d=H(c,t)
    if a.min()<0.15 or (a+d).min()<0.01: continue
    tt=t[1:-1]; g=grange(a[1:-1],b[1:-1],tt); g=np.concatenate([[(a[0]+d[0])/a[0]],g,[a[-1]/(a[-1]+d[-1])]])
    L=np.log(g.max()/g.min())
    if L<1e-2: continue
    cnt+=1
    hp,hp1=proj(c); gp=grange(hp,hp1,phi)
    e=max(np.log(gp.max()*g.min()),-np.log(gp.min()*g.max()))/L
    viol+=e>1e-6; worst=max(worst,e); rat=max(rat,np.log(gp.max()/gp.min())/L)
print('projection body, n=3: %d bodies, violations of order reversal %d, largest excess %.4f of L, worst ratio of lengths %.3f'%(cnt,viol,worst,rat))
