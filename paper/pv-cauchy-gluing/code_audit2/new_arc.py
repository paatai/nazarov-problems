# Curated by Paata Ivanisvili
# Test of Lemma 2.4 (new small arc): nu = arcsine measure of [-1,1], mass 1; new arc with the end points a,b near w, mass M.
# C nu' = (1+M)(z-c)/(sqrt(z^2-1) sqrt((z-a)(z-b))). The number c comes from the circuit integral 2 pi i M around the new arc.
# On an arc from z0 to z1 put t = (z0+z1)/2-(z1-z0)/2 cos(phi); then int F dz = -+ i int g(t(phi)) dphi, g = F sqrt((t-z0)(t-z1)),
# and the point with the part s of the mass solves int_0^phi g dphi = pi s mass (a smooth equation, also at the ends).
import numpy as np
xg,wg=np.polynomial.legendre.leggauss(60); xg=(xg+1)/2; wg=wg/2
r1=lambda z: np.sqrt(z-1+0j)*np.sqrt(z+1+0j)
def run(w,M,a,b,N=201):
    def circ(c,R=3.0,n=400):
        ze=R*np.exp(2j*np.pi*np.arange(n)/n); z=(a+b)/2+(b-a)/2*ze
        return np.sum((1+M)*(z-c)/r1(z)/(np.sqrt(ze-1)*np.sqrt(ze+1))*1j*ze)*2*np.pi/n
    c0=circ(0.0); c=(2j*np.pi*M-c0)/(circ(1.0)-c0)
    def arc(g,z0,z1,mass):
        t=lambda p:(z0+z1)/2-(z1-z0)/2*np.cos(p)
        J=lambda p:np.sum(wg*p*g(t(p*xg)))
        tot=J(np.pi+0j); sg=1 if tot.real>0 else -1; dev=abs(sg*tot/np.pi-mass)/mass
        s=np.linspace(0,1,N); p=0j; out=[]
        for q in s:
            for _ in range(50):
                st=(sg*J(p)-np.pi*q*mass)/(sg*g(t(p))); p-=st
                if abs(st)<1e-14: break
            out.append(p)
        out=np.array(out); return t(out),np.array([t(x) for x in np.pi*s]),dev
    gn=lambda t:(1+M)*(t-c)/r1(t)
    m=(a+b)/2; d=(b-a)/2
    go=lambda t:(1+M)*(t-c)/((t-m)*np.sqrt(1-(d/(t-m))**2))
    new,_,dn=arc(gn,a,b,M); old,ref,do=arc(go,-1+0j,1+0j,1.0)
    D=np.diff(old)/np.diff(ref)-1; pair=0
    idx=np.arange(0,N,8); A=old[idx]-ref[idx]; R=ref[idx]
    for i in range(len(idx)): 
        for j in range(i): pair=max(pair,abs(A[i]-A[j])/abs(R[i]-R[j]))
    return c,np.sum(abs(np.diff(new)))/abs(a-b),max(abs(new-w)),max(abs(old-ref)),max(max(abs(D)),pair),dn,do
print("w M delta | |c-w| len/|a-b| max|z-w|/delta | shift Lip(S-id on the old arc) | relative errors of the two masses")
for w in (0.3+0.8j,0.05+0.15j,2.0+0j,1.02+0.02j):
    di=abs(w-max(min(w.real,1),-1))
    for M in (0.1,0.02,0.004,0.0008):
        for f in (1e-2,1e-4):
            de=f*di; a=w+de*np.exp(1j*1.0)*0.9; b=w+de*np.exp(1j*4.4)*0.8
            c,l,mx,mv,lip,dn,do=run(w,M,a,b)
            print(f"{w} {M} {de:.0e} | {abs(c-w):.1e} {l:.4f} {mx/de:.3f} | {mv:.1e} {lip:.1e} | {dn:.0e} {do:.0e}")
