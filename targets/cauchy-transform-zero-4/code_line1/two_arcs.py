# Curated by Paata Ivanisvili
# N054, Line 1: from a marked plane tree (two arcs, 6 free lengths) to the solution, and the matrix test of Theorem 2.
# F = m z/sqrt(prod(z-c_j)), critical point at 0; tree data: l[0..3] (pieces of the arcs from the foot to the end point c_j), h1, h2.
import numpy as np
rng=np.random.default_rng(7)
xg,wg=np.polynomial.legendre.leggauss(200); xg=(xg+1)/2; wg=wg/2
def sq(c,z):                      # continuous branch of sqrt(prod(z-c_j)) along the sampled path z
    v=np.sqrt(np.prod([z-a for a in c],axis=0)+0j)
    for i in range(1,len(v)):
        if abs(v[i]-v[i-1])>abs(v[i]+v[i-1]): v[i:]=-v[i:]
    return v
def W(c,m,j):                     # int_{c_j}^0 F dz, sign fixed by Re > 0
    s=xg; z=c[j]*(1-s**2); dz=-2*s*c[j]
    r=np.sqrt(np.prod([z-c[k] for k in range(4) if k!=j],axis=0)*(-c[j])+0j)
    for i in range(1,len(r)):
        if abs(r[i]-r[i-1])>abs(r[i]+r[i-1]): r[i:]=-r[i:]
    I=np.sum(wg*m*z*dz/(s*r)); return I if I.real>0 else -I
def eqs(c,l,h):
    m=sum(l)/np.pi; sg=[1,-1,1,-1]; hh=[h[0],h[0],h[1],h[1]]
    return np.array([W(c,m,j)-(hh[j]+1j*sg[j]*l[j]) for j in range(4)])
c0=np.array([np.sqrt(1j-1),np.sqrt(1j+1),-np.sqrt(1j-1),-np.sqrt(1j+1)])
W0=[W(c0,1.0,j) for j in range(4)]; print("symmetric start: W =",np.round(W0,6))
sg=np.sign([w.imag for w in W0]);
def eqs(c,l,h):
    m=sum(l)/np.pi; hh=[h[0],h[0],h[1],h[1]]
    return np.array([W(c,m,j)-(hh[j]+1j*sg[j]*l[j]) for j in range(4)])
def newton(c,l,h):
    for it in range(30):
        f=eqs(c,l,h)
        if max(abs(f))<1e-12: break
        A=np.zeros((8,6)); e=1e-7
        for k in range(3):
            for q,d in enumerate((e,1j*e)):
                cc=c.copy(); cc[k+1]+=d; g=(eqs(cc,l,h)-f)/e
                A[:,2*k+q]=np.r_[g.real,g.imag]
        x=np.linalg.lstsq(A,-np.r_[f.real,f.imag],rcond=None)[0]
        c=c.copy(); c[1:]+=x[0::2]+1j*x[1::2]
    return c,max(abs(eqs(c,l,h)))
def trace(c,m,a,b,n=4000):        # arc from c_a: F dz imaginary; variable s with z-c_a ~ s^2
    f=lambda z: m*m*z*z/np.prod([z-d for d in c])
    r=f(c[a]+1e-9)*1e-9           # residue of F^2 at c_a
    best=None
    L=l_tot[a]
    # W^2 = 4 r (z-c_a)+... = -(t)^2 ; start and then dz/dt = i/F
    t=1e-3*L; z=c[a]-t*t/(4*r); F=np.sqrt(f(z)); dt=(L-2e-3*L)/n
    d=1j/F
    if abs((z-c[a])+d*(-t/2)*2/2)>abs((z-c[a])-d*(-t/2)*2/2): pass
    if ((z-c[a])*np.conj(1j/F)).real<0: F=-F
    pts=[z]; tt=t
    def rhs(z,Fp):
        F=np.sqrt(f(z)); 
        if abs(F-Fp)>abs(F+Fp): F=-F
        return 1j/F,F
    for i in range(n):
        k1,F1=rhs(z,F); k2,F2=rhs(z+dt*k1/2,F1); k3,F3=rhs(z+dt*k2/2,F2); k4,F4=rhs(z+dt*k3,F3)
        z=z+dt*(k1+2*k2+2*k3+k4)/6; F=F4; pts.append(z)
    return np.array(pts)
def M(c,arcs):                    # the 4x4 matrix of Theorem 2(b) for the polygon through the sampled points
    out=np.zeros((4,4)); vals=[]
    for p in arcs:
        z=(p[1:]+p[:-1])/2; dz=p[1:]-p[:-1]; ds=abs(dz); tau=dz/ds
        r=sq(c,z); h=1j/np.pi*tau/r; hh=[h,z*h]
        ph=np.array([hh[0].imag,hh[1].imag,hh[0].real,hh[1].real])
        out+=(ph*(abs(r)*ds)) @ ph.T
    return out
c=c0; l0=np.full(4,np.pi/4); h0=np.array([W0[0].real,W0[2].real])
for trial in range(3):
    l1=rng.uniform(.3,1.6,4); h1=rng.uniform(.05,1.2,2); c=c0; ok=True
    for t in np.linspace(0,1,41)[1:]:
        l=(1-t)*l0+t*l1; h=(1-t)*h0+t*h1; c,err=newton(c,l,h)
    l_tot=[l[0]+l[1],l[0]+l[1],l[2]+l[3],l[2]+l[3]]; m=sum(l)/np.pi
    A=trace(c,m,0,1); B=trace(c,m,2,3)
    ev=np.linalg.eigvalsh(M(c,[A,B])); 
    A2=A+0.05*(A-A[0])*(A-A[-1]); ev2=np.linalg.eigvalsh(M(c,[A2,B]))
    x=np.linalg.eigh(M(c,[A,B]))[1][:,0]; z0=-(x[0]+1j*x[2])/(x[1]+1j*x[3])
    print("trial",trial,"data l=",np.round(l1,3),"h=",np.round(h1,3)," residual %.1e"%err)
    print("   end points",np.round(c,4)," gap at the far ends %.1e %.1e"%(abs(A[-1]-c[1]),abs(B[-1]-c[3])))
    print("   eigenvalues of M(E):",["%.2e"%e for e in ev]," zero z0 from the kernel: %.1e"%abs(z0)," after bending one arc:",["%.2e"%e for e in ev2])
