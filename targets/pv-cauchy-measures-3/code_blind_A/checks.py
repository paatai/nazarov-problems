"""Curated by Paata Ivanisvili.
Sanity checks for the blind reconstruction (evidence only, no proof uses them).
1. ||psi||_4 <= sqrt(6) ||H psi||_{L^4(A)} for real psi supported in A (random sets A of the line).
2. Theorem 3(a),(c): the density from (m,E,F) equals the density of the finite-gap solution, and its integral is m.
3. Theorem 3(b): boundary function H of the image of Phi for a two-interval solution: piecewise constant, isolated higher values.
4. Theorem 4: g = (1/pi) exp(b_pv/2) G on a graph for an elementary solution on two arcs, against (i/pi) P/rho_+ ; p.v. of the solution = 0."""
import numpy as np
rng=np.random.default_rng(1)
# ---------- 1
N=2**16; worst=0
for trial in range(300):
    x=np.arange(N); A=np.zeros(N,bool)
    for _ in range(rng.integers(1,40)):
        a=rng.integers(N//4,3*N//4); A[a:a+int(10**rng.uniform(0.7,3.5))]=True
    A[:N//8]=False; A[7*N//8:]=False
    k=np.fft.fftfreq(N); psi=np.fft.ifft(np.fft.fft(rng.standard_normal(N))*np.exp(-(k*10**rng.uniform(0.5,3))**2)).real*A
    if rng.random()<.5:   # try to make H psi small on A: project a bounded function
        psi=psi*np.abs(psi)
    H=np.fft.ifft(-1j*np.sign(k)*np.fft.fft(psi)).real
    worst=max(worst,(np.sum(psi**4)/np.sum(H[A]**4))**.25)
print("1. largest ratio ||psi||_4/||H psi||_{L4(A)} = %.3f  (bound sqrt(6)=%.3f)"%(worst,6**.5))
# ---------- 2
def finite_gap(a,b,l,m,x):            # density (i/pi) f_+ on E
    f=m*np.ones_like(x,dtype=complex); z=x+0j
    for lj in l: f*=(z-lj)
    for aj,bj in zip(a,b):
        inside=(x>aj)&(x<bj); r=np.where(inside,1j*np.sqrt(np.abs((x-aj)*(x-bj))),np.where(x>=bj,1,-1)*np.sqrt(np.abs((x-aj)*(x-bj)))); f=f/r
    return f
for trial in range(3):
    k=3; p=np.sort(rng.uniform(-3,3,2*k)); a,b=p[::2],p[1::2]; l=[rng.uniform(b[j],a[j+1]) for j in range(k-1)]; m=rng.uniform(.5,2)
    # d = 1/2 1_E + 1_F - 1_(0,inf): step function; p.v. int d/(t-x) = sum d_i log|(t_{i+1}-x)/(t_i-x)|
    brk=np.sort(np.concatenate([a,b,l,[0.]])); mid=(brk[1:]+brk[:-1])/2
    def d(t): 
        E=any(aj<t<bj for aj,bj in zip(a,b)); F=t>b[-1] or any(b[j]<t<l[j] for j in range(k-1)); return .5*E+F-(t>0)
    th=np.linspace(0,np.pi,20001)[1:-1]; tot=0; err=0
    for aj,bj in zip(a,b):
        x=(aj+bj)/2+(bj-aj)/2*np.cos(th); x=x+1e-13
        e=sum(d(t)*np.log(np.abs((brk[i+1]-x)/(brk[i]-x))) for i,t in enumerate(mid)); g1=m/(np.pi*np.abs(x))*np.exp(e); g2=(1j/np.pi*finite_gap(a,b,l,m,x)).real
        err=max(err,np.max(np.abs(g1/g2-1))); tot+=np.sum(g1*(bj-aj)/2*np.sin(th))*(th[1]-th[0])
    print("2. max relative difference of the two densities %.1e, integral/m = %.6f"%(err,tot/m))
# ---------- 3
a,b,l,m=[-2.,.5],[-1.,3.],[0.1],1.0
f=lambda z: m*(z-l[0])/np.prod([np.sqrt(z-aj)*np.sqrt(z-bj) for aj,bj in zip(a,b)],axis=0)
def Phi(z,n=4000):                    # path i*50 -> z
    t=np.linspace(0,1,n)**2; w=z+(50j-z)*t; g=f(w); return -np.sum((g[1:]+g[:-1])/2*np.diff(w))
base=Phi(3.0+20j)
for x in (-1.9,-1.5,-1.1,-.5,.1,.3,1.,2.,2.9): w=Phi(x+1e-7j); print("3. x=%5.2f  Phi: Re=%.4f Im/pi=%.4f"%(x,w.real,(w.imag-Phi(2e4+1e-7j).imag)/np.pi))
# ---------- 4
gam=lambda t:0.3*np.sin(2*t)+.1*t; dg=lambda t:.6*np.cos(2*t)+.1
arcs=[(-1.0,0.2),(0.7,1.9)]; Z=lambda t:t+1j*gam(t)
P=lambda z:(1.3-.4j)*z+.5+.2j
def cont_log(f,ts):                   # continuous branch of log along the points
    v=f(ts); return np.log(np.abs(v))+1j*np.unwrap(np.angle(v))
def b_off(z):                         # b(z)=int_E dw/(z-w) = sum log((z-A)/(z-B)), branch by integration
    s=0
    for u,v in arcs:
        t=(u+v)/2+(v-u)/2*np.cos(np.linspace(np.pi,0,200001)); w=Z(t); s+=np.sum(np.diff(w)/(z-(w[1:]+w[:-1])/2))
    return s
def pvC(gfun,t0):                     # p.v. int g dw/(x-w): subtract the singularity with circular truncation (interior point of a C^1 arc)
    x=Z(t0); s=0
    for u,v in arcs:
        th=np.linspace(0,np.pi,400001)[1:-1]; t=(u+v)/2-(v-u)/2*np.cos(th); w=Z(t); dw=(1+1j*dg(t))*(v-u)/2*np.sin(th)*(th[1]-th[0]); g=gfun(t)
        if u<t0<v:
            g0=gfun(np.array([t0]))[0]; k=(g-g0)/(x-w); k[np.abs(t-t0)<1e-9]=0; s+=np.sum(k*dw)
            s+=g0*(-(np.log(np.abs(Z(v)-x))-np.log(np.abs(Z(u)-x)))-1j*(np.angle((Z(v)-x)/(1+1j*dg(t0)))-np.angle(-(Z(u)-x)/(1+1j*dg(t0)))))
        else: s+=np.sum(g/(x-w)*dw)
    return s
eps=1e-6
for t0 in (-.6,-.1,1.0,1.6):
    x=Z(t0); nrm=1j*(1+1j*dg(t0))/abs(1+1j*dg(t0))
    bp=[pvC(lambda t:np.ones_like(t)+0j,t0)][0]
    G=P(x)/np.prod([x-Z(u) for u,v in arcs]); g4=np.exp(bp/2)*G/np.pi
    zp=x+1e-3*nrm; s_=np.exp(b_off(zp)/2); u_plus=s_*P(zp)/np.prod([zp-Z(u) for u,v in arcs])
    print("4. t=%.1f  g (Theorem 4) = %s   (i/pi)u_+ at distance 1e-3 = %s"%(t0,np.round(g4,4),np.round(1j/np.pi*u_plus,4)))
def gE(t):                            # density of the elementary solution on the graph, continuous branch on each arc
    out=np.zeros(t.shape,complex); x=Z(t)
    for i,(u,v) in enumerate(arcs):
        J=(t>u)&(t<v)
        if J.any():
            tr=np.concatenate([[(u+v)/2],t[J]]); xr=Z(tr); r=np.ones(tr.shape,complex)
            for j,(uu,vv) in enumerate(arcs):
                # sqrt((x-A)(x-B)) continuous along the arc: factor by the chord direction
                A,B=Z(uu),Z(vv)
                if j==i: q=1j*np.sqrt((xr-A)/(1+1j*.2))*np.sqrt((B-xr)/(1+1j*.2))*(1+1j*.2)
                else: q=(np.sqrt(xr-A)*np.sqrt(xr-B)) if u>vv else -(np.sqrt(A-xr)*np.sqrt(B-xr))
                r=r*q
            out[J]=(1j/np.pi*P(xr)/r)[1:]
    return out
for t0 in (-.6,-.1,1.0,1.6): print("4. t=%.1f  g_E=%s  |p.v. C(nu)| = %.2e  (compare |g|=%.2f)"%(t0,np.round(gE(np.array([t0]))[0],4),abs(pvC(gE,t0)),abs(gE(np.array([t0]))[0])))
