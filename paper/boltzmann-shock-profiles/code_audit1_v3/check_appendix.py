# Curated by Paata Ivanisvili
# Paper audit 1 of draft 3: tests of formulas in Appendix A and Section 10 (evidence only).
import numpy as np
rng=np.random.default_rng(20261222)
gx,gw=np.polynomial.legendre.leggauss(80); gw=gw/2
Th=lambda N,z:N*z/(N+z); ph=lambda N,z:z*z/(N+z); La=lambda N,z:N*z*z/(N+z)**2
h=lambda N,z:z**1.5/(N+z)
H=lambda N,z:2*np.sqrt(z)-2*np.sqrt(N)*np.arctan(np.sqrt(z/N))      # int_0^z h dt/t
chi=lambda N,z:h(N,z)+2*H(N,z)
def dchi_z(N,z): return (1.5*z**.5*(N+z)-z**1.5)/(N+z)**2+2*z**.5/(N+z)
def dchi_N(N,z): return -z**1.5/(N+z)**2-2*(np.arctan(np.sqrt(z/N))/np.sqrt(N)-np.sqrt(z)/(N+z))
def pair():
    v=rng.normal(size=3)*10**rng.uniform(-1,2.5); u=rng.normal(size=3); u*=np.linalg.norm(v)/np.linalg.norm(u)
    w=u*10**rng.uniform(-4,0) if rng.random()<.6 else v+u*10**rng.uniform(-4,-.3)
    if np.linalg.norm(w)>np.linalg.norm(v): v,w=w,v
    return v,w
# (A.7) for the weight of A.2, (A.10)
a7=a10=np.inf
for _ in range(20000):
    v,w=pair(); N=10**rng.uniform(0,5); z=v@v; zs=w@w; S=z+zs; B=np.linalg.norm(v+w)*np.linalg.norm(v-w)/2
    Psi=lambda t:np.where(t<=N,np.maximum(t,0)**.75,N**.25*np.sqrt(np.maximum(t,0)))
    a7=min(a7,(np.sum(gw*2*Psi(S/2+B*gx))-8/7*Psi(np.array(S)))/Psi(np.array(S)))
    I=np.sum(gw*2*Th(N,S/2+B*gx))-Th(N,z)-Th(N,zs)
    a10=min(a10,(I-(La(N,z)/3-4*z*zs/(N+z)))/(La(N,z)+z*zs/(N+z)))
print('(A.7) with the weight of A.2: min of (mean - 8/7 Psi(S))/Psi(S) = %.1e (>= 0 up to quadrature)'%a7)
print('(A.10): min of (I - bound)/scale = %.1e (>= 0)'%a10)
# (A.12), (A.13)
e=0; c1=c2=0
for _ in range(4000):
    N=10**rng.uniform(0,5); z=10**rng.uniform(-3,8); t=(gx+1)/2
    I=np.sum(gw*4*t**3*z*z*chi(N,z*t**4)*t**4)   # y=z t^4
    e=max(e,abs(chi(N,z)-2*I/z**2-ph(N,z)/np.sqrt(z))/(ph(N,z)/np.sqrt(z)))
    c1=max(c1,(chi(N,z)+z*abs(dchi_z(N,z)))/h(N,z)); c2=max(c2,abs(N*dchi_N(N,z))/min(z**1.5/N,N**.5))
print('(A.12): relative error %.1e;  (A.13): constants %.2f and %.2f'%(e,c1,c2))
# (A.14), one pair
az=(np.arange(40)+.5)*2*np.pi/40; rat=0
for _ in range(15000):
    v,w=pair(); N=10**rng.uniform(0,4); M=N*10**rng.uniform(0,3); g=np.linalg.norm(v-w)
    if g==0: continue
    c=(v+w)/2; n=np.linalg.norm(c); ex=c/n if n>0 else np.array([0,0,1.])
    a=np.cross(ex,[1,0,0]) if abs(ex[0])<.9 else np.cross(ex,[0,1,0]); a/=np.linalg.norm(a); b=np.cross(ex,a)
    s=gx[:,None,None]*ex+np.sqrt(1-gx**2)[:,None,None]*(np.cos(az)[None,:,None]*a+np.sin(az)[None,:,None]*b)
    f=lambda u:u[...,0]*(chi(N,np.sum(u*u,-1))-chi(M,np.sum(u*u,-1)))
    m=np.sum(gw*np.mean(f(c+g/2*s)+f(c-g/2*s),axis=1)); z=v@v
    rat=max(rat,abs(g*(m-f(v)-f(w))+v[0]*(ph(N,z)-ph(M,z)))/(np.linalg.norm(w)*z*z/(N+z)))
print('(A.14), error for one pair divided by |v_*| z^2/(N+z): max %.2f (bounded)'%rat)
# A.4: |v'|^2 <= ((1+mu)/2+3 lambda) z
bad=-np.inf
for _ in range(20000):
    v,w=pair(); lam=np.linalg.norm(w)/np.linalg.norm(v); z=v@v; S=z+w@w; B=np.linalg.norm(v+w)*np.linalg.norm(v-w)/2
    bad=max(bad,np.max(S/2+B*gx-((1+gx)/2+3*lam)*z)/z)
print("A.4: max of |v'|^2/z - ((1+mu)/2+3 lambda) = %.1e (<= 0)"%bad)
# A.4 (4): the recursion with C3=C4-type constants
C3=3.;k=np.arange(1,400.);C4=max(np.sum(1/(np.arange(1,n)**2*(n-np.arange(1,n))**2))*n*n for n in range(2,400)); w0=1/(2*C3*C4); K0=max(8*C3,5/w0)
B=[0,w0*K0,w0*K0**2/4]
lB=[None,np.log(B[1]),np.log(B[2])]; ok=True
for n in range(3,300):
    t=[lB[i]+lB[n-i] for i in range(1,n)]; mx=max(t); val=np.log(C3)+mx+np.log(np.sum(np.exp(np.array(t)-mx))); val=np.logaddexp(val,np.log(C3)+lB[n-1]); lB.append(val)
    ok&=val<=np.log(w0)+n*np.log(K0)-2*np.log(n)+1e-9
print('A.4 (4): C4 = %.2f, bound omega_0 K_0^k/k^2 for k < 300:'%C4,ok)
# Lemma 9.2 as used in (A.20)
r=0
for _ in range(3000):
    v,w=pair(); g=np.linalg.norm(v-w); tau=10**rng.uniform(-4,1.3); s=rng.normal(size=(20000,3)); s/=np.linalg.norm(s,axis=1)[:,None]
    u=(v+w)/2+g/2*s; x=np.abs(u[:,0]); val=g*np.mean(np.exp(-tau*np.linalg.norm(u,axis=1)/(2*x))/x); r=max(r,val/((1+tau**-.5)*np.exp(-tau/4)))
print('Lemma 9.2: max quotient %.2f (Monte Carlo)'%r)
# optional_2: production of |xi| for symmetric discrete densities with int xi F = int xi^2 F = 1
mn=np.inf; mr=np.inf
for _ in range(4000):
    n=rng.integers(2,7); x=rng.normal(size=n)*10**rng.uniform(-1.5,1,size=n); x[0]=abs(x[0])
    w=10**rng.uniform(-2,1.7,size=n)*(rng.random(n)<.8); F=rng.random(n)*10**rng.uniform(-2,2,size=n)
    a=np.sum(x*F); b=np.sum(x*x*F)
    if a<=0: continue
    x*=a/b; w*=a/b; F*=b/a**2                    # now int xi F = int xi^2 F = 1
    rho=F.sum(); m2=np.sum((x*x+w*w)*F); ph=(np.arange(24)+.5)*2*np.pi/24; tot=0
    for i in range(n):
        for k in range(n):
            g=np.sqrt((x[i]-x[k])**2+w[i]**2+w[k]**2-2*w[i]*w[k]*np.cos(ph)); m=(x[i]+x[k])/2; r=g/2+1e-300
            lo,up=m-r,m+r; E=np.where(np.abs(m)>=r,np.abs(m),(lo*lo+up*up)/(4*r))   # mean of |xi'| (= mean of |xi_*'|)
            tot+=F[i]*F[k]*np.mean(g*(2*E-abs(x[i])-abs(x[k])))
    mn=min(mn,tot/(2*rho)-(m2/2-.5-np.sqrt(2*m2))); mr=min(mr,tot/(2*rho)-(m2/4-3))
print('optional_2, (vi): min of production - (m2/2 - 1/2 - (2 m2)^(1/2)) = %.2f, - (m2/4 - 3) = %.2f (>= 0)'%(mn,mr))
