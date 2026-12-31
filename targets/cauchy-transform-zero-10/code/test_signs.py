# Curated by Paata Ivanisvili
# Tests of signs for constructor_C1: holes H_u on R, f_y = z + (1/2) sum y_u (S_u(z)-(z-h_u)).
import numpy as np
def S(z,h,rho):
    X=z-h; return X*np.sqrt(1-(rho/X)**2+0j)            # branch ~ X at infinity
def f(z,H,y,d=0):
    w = z if d==0 else (1.0+0*z if d==1 else 0*z)
    for (h,rho),t in zip(H,y):
        X=z-h; s=S(z,h,rho)
        w = w + t/2*((s-X) if d==0 else (X/s-1) if d==1 else (-rho**2/s**3))
    return w
def small_rho(L,r):                                      # rho^2/(4 (r^2-rho^2)^(3/2)) = L
    lo,hi=0.0,r*0.999
    for _ in range(200):
        m=(lo+hi)/2
        if m*m/(4*(r*r-m*m)**1.5)<L: lo=m
        else: hi=m
    return lo
# (1) a root z=0 with L=20 and children at r1>r2>r3; child 1 has a child
L0=20.; K=30.; nodes=[]                                  # (name, z, h, rho, L)
def child(zp,Lp,r):
    rho=small_rho(Lp,r); h=zp+r; d=K*rho; z=h+d
    return z,h,rho,rho**2/(4*(d*d-rho*rho)**1.5)
r=[1e-5,1e-8,1e-11]; ch=[child(0.,L0,x) for x in r]
gc=child(ch[0][0],ch[0][3],1e-13)
allH=[(c[1],c[2]) for c in ch]+[(gc[1],gc[2])]
rng=np.random.default_rng(1)
mn=9
for _ in range(400):
    y=rng.uniform(0,1.5,4); h,rho=allH[rng.integers(4)]
    z=h+rho*10**rng.uniform(-3,3,200)*np.exp(1j*rng.uniform(0,np.pi,200))
    mn=min(mn,f(z,allH,y,1).real.min())
print("min Re f_y' in the upper half-plane:",mn)
# (2) influences at the root and at child 1: f''/2
e=np.eye(4)
print("f''/2 at root per unit y:",[float(f(np.array([0j]),allH,e[i],2)[0].real/2) for i in range(4)],' L0=',L0)
print("f''/2 at z_c1 / L_c1   :",[float(f(np.array([ch[0][0]+0j]),allH,e[i],2)[0].real/2/ch[0][3]) for i in range(4)])
print('b_c1/L_c1 = ',-1/ch[0][0]/ch[0][3],' (error e = (O-b)/L > 0)')
# (3) balance: F = m(1/zeta+b) near a; C = (1/2 pi i) oint F dz/(f-f(a)) should be m (b-B)/f'(a)
a=0.3; b=1.7; H=[(0.9,0.2),(-0.5,0.1)]; y=[0.8,1.2]
t=np.exp(2j*np.pi*np.arange(4000)/4000)*0.05; z=a+t; F=1/t+b
fa=f(np.array([a+0j]),H,y)[0]; f1=f(np.array([a+0j]),H,y,1)[0]; f2=f(np.array([a+0j]),H,y,2)[0]
print('balance:',np.mean(F*t/(f(z,H,y)-fa)),' predicted',(b-f2/(2*f1))/f1)
# (4) ring of cuts around H=[-1,1], field F=1: charges (i/pi) int F_+ dz on the cuts
for s,N in [(1.05,400),(1.01,2000)]:
    X=1+3*np.sin(np.linspace(0,np.pi/2,4001))**2; Xm=(X[1:]+X[:-1])/2; sg=s*Xm**(1/N); dsg=np.diff(s*X**(1/N))
    psi=np.sqrt((Xm-1)/(4-Xm)); th=np.pi*(2*np.arange(N)+1)/N
    q=[(1j/np.pi)*1j*np.sum(psi*0.5*(np.exp(1j*tt)-sg**-2*np.exp(-1j*tt))*dsg) for tt in th]
    q=np.array(q); print('ring s=%g N=%d: sum|q|=%.4f  sum|Re q|=%.5f  |sum q|=%.2e'%(s,N,abs(q).sum(),abs(q.real).sum(),abs(q.sum())))
