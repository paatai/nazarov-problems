# Curated by Paata Ivanisvili
# N054, target -6, Lemma 2 and Theorem 1: start with a segment, add small arcs with free end points and masses one after the other.
# A solution is stored as F = P/sqrt(prod(z-c)), c = (a_1,b_1,a_2,b_2,...), and its arcs as points z(t), t = pi*nu(arc from a_j to z), equidistant in t.
import numpy as np
def F2(P,c,z): return np.polyval(P,z)**2/np.prod([z-d for d in c],axis=0)
def trace(P,c,j,mass,n=3000):
    a,b=c[2*j],c[2*j+1]; L=np.pi*mass; r=F2(P,c,a+1e-7*(b-a))*1e-7*(b-a)   # residue of F^2 at a
    t=2e-3*L; z=a-t*t/(4*r); F=np.sqrt(F2(P,c,z)+0j)
    if ((z-a)*np.conj(1j/F)).real<0: F=-F
    pts=[z]; dt=(L-4e-3*L)/n
    def rhs(z,Fp):
        F=np.sqrt(F2(P,c,z)+0j); F=-F if abs(F-Fp)>abs(F+Fp) else F
        return 1j/F,F
    for i in range(n):
        k1,F1=rhs(z,F); k2,F2_=rhs(z+dt*k1/2,F1); k3,F3=rhs(z+dt*k2/2,F2_); k4,F4=rhs(z+dt*k3,F3)
        z=z+dt*(k1+2*k2+2*k3+k4)/6; F=F4; pts.append(z)
    pts=np.array(pts); rb=F2(P,c,b+1e-7*(a-b))*1e-7*(a-b); zb=b-t*t/(4*rb)      # expected last point
    return pts,abs(pts[-1]-zb)/abs(b-a)
def cauchy(sol,z):                      # Cauchy transform from the arcs (trapezoidal rule in t)
    P,c,arcs,m=sol; return sum(m[j]*np.mean(1/(z-arcs[j])) for j in range(len(m)))
def add(sol,a,b,mass):
    P0,c0,arcs,m=sol; N=len(m); cc,l=(a+b)/2,(b-a)/2; rows=[]
    th=(np.arange(200)+.5)*np.pi/200; zz=cc-l*np.cos(th)
    rho0=lambda z: (z-cc)*np.sqrt(1-(l/(z-cc))**2)
    rho_w=np.polyval(P0,zz)/np.array([cauchy(sol,z) for z in zz])            # rho near w, with the right sign
    for j in range(N):
        z=arcs[j]; rows.append([m[j]*np.mean(z**k/(np.polyval(P0,z)*rho0(z))) for k in range(N,-1,-1)])
    rows.append([np.mean(zz**k/rho_w) for k in range(N,-1,-1)])
    P=np.linalg.solve(np.array(rows),np.array(list(m)+[mass],complex)); c=list(c0)+[a,b]; m2=list(m)+[mass]
    new=[trace(P,c,j,m2[j]) for j in range(N+1)]
    return (P,c,[x[0] for x in new],m2),[x[1] for x in new]
rng=np.random.default_rng(3)
t=np.linspace(0,np.pi,3001); sol=(np.array([1.0+0j]),[-1+0j,1+0j],[-np.cos(t)+0j],[1.0])
print("start: arcsine measure of [-1,1]")
for step in range(5):
    w=complex(rng.uniform(-1.2,1.2),rng.uniform(.15,.9)*rng.choice([-1,1])); mass=0.02/2**step; d=2e-3*mass/0.02*np.exp(2j*np.pi*rng.uniform())
    old=[x.copy() for x in sol[2]]; sol,err=add(sol,w-d,w+d,mass)
    move=max(np.max(abs(old[j][:3001:100]-sol[2][j][:3001:100])) for j in range(len(old)))
    print("add mass %.4f near %.2f%+.2fi: leading coefficient - total mass = %.1e; trajectories miss b_j by (relative) %.1e; old arcs move by %.1e; min|P| on the arcs %.2f"
          %(mass,w.real,w.imag,abs(sol[0][0]-sum(sol[3])),max(err),move,min(np.min(abs(np.polyval(sol[0],x))) for x in sol[2])))
