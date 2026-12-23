# (i) E_A(J) = mean over a period of the local density  =  (1/pi) int_{-2}^2 gamma A sqrt(4-x^2) + int_{outside} F_A dk   for periodic J
# (ii) E_A(J_X) compared with |E_+ -2|^{mu(2)+2} + |E_- +2|^{mu(-2)+2} + sum_l g_l^2 (g_l+d_l)^{mu(x_l)}
import numpy as np
from common import *
from scipy.integrate import quad
rng=np.random.default_rng(7)

def band_edges(p,q):
    """p[1..N], q[0..N-1]->sites n=1..N use p[n],q[n]; returns sorted eigenvalues for periodic (+) and antiperiodic (-) conditions"""
    N=len(p); out={}
    for s in (1,-1):
        M=np.zeros((N,N))
        for i in range(N):
            M[i,i]+=q[i]
            j=(i-1)%N; w=p[i]*(s if i==0 else 1)
            M[i,j]+=w; M[j,i]+=w
        if N==2:   # both couplings connect the same two sites: already added
            pass
        out[s]=np.sort(np.linalg.eigvalsh(M))
    return out

def spectrum(p,q):
    N=len(p); e=band_edges(p,q); allv=np.sort(np.concatenate([e[1],e[-1]]))
    # allv[0]=E_-, allv[-1]=E_+, gaps (allv[1],allv[2]),(allv[3],allv[4]),...
    gaps=[(allv[2*i+1],allv[2*i+2]) for i in range(N-1)]
    return allv[0],allv[-1],gaps

def transfer_disc(x,p,q):
    N=len(p); a11=np.ones_like(x);a12=np.zeros_like(x);a21=np.zeros_like(x);a22=np.ones_like(x)
    for i in range(N):
        pn=p[i]; pn1=p[(i+1)%N]
        t11=(x-q[i])/pn1; t12=-pn/pn1
        a11,a12,a21,a22=t11*a11+t12*a21,t11*a12+t12*a22,a11,a12
    return a11+a22

def energy_local(A,p,q):
    Phi,a=phi_a(A); N=len(p); L=len(Phi); reps=(4*L)//N+4
    P=np.tile(p,reps);Q=np.tile(q,reps); D=diag_poly(Phi,P,Q)
    s=(reps//2)*N; return np.mean(D[s:s+N])-free_diag(Phi)-a*np.mean(np.log(p))

def energy_spec(A,p,q):
    N=len(p); Em,Ep,gaps=spectrum(p,q); A=np.array(A,float)
    gam=lambda x: np.arccosh(np.maximum(np.abs(transfer_disc(np.array(x),p,q))/2,1.0))/N
    pts=[]
    tot=0.0
    f=lambda x: gam(x)*Pn.polyval(x,A)*np.sqrt(4-x*x)/pi
    # substitution to remove square root singularities at both ends
    def I(a,b):
        if b<=a: return 0.0
        return quad(lambda t: f((a+b)/2+(b-a)/2*np.sin(t))*(b-a)/2*np.cos(t),-pi/2,pi/2,limit=400,epsabs=1e-15,epsrel=1e-11)[0]
    if Ep<2: tot+=I(max(Ep,-2),2)
    if Em>-2: tot+=I(-2,min(Em,2))
    for a_,b_ in gaps: tot+=I(max(a_,-2),min(b_,2))
    # outside [-2,2]
    FA=lambda x: quad(lambda s:Pn.polyval(np.sign(x)*(2+s*s),A)*np.sqrt((2+s*s)**2-4)*2*s,0,np.sqrt(abs(x)-2),epsabs=1e-15)[0]
    def dk(x):
        h=1e-6; D=transfer_disc(np.array(x),p,q); Dp=(transfer_disc(np.array(x+h),p,q)-transfer_disc(np.array(x-h),p,q))/(2*h)
        return abs(Dp)/(pi*N)
    bands=[]; e=[Em]+[y for g in gaps for y in g]+[Ep]
    for i in range(0,len(e),2): bands.append((e[i],e[i+1]))
    for (l,r) in bands:
        for (u,v) in ((max(l,2.0),r),(l,min(r,-2.0))):
            if v>u+1e-15:
                g=lambda t:(lambda x: FA(x)*dk(x)/np.sqrt(max(4-transfer_disc(np.array(x),p,q)**2,1e-300)))( (u+v)/2+(v-u)/2*np.sin(t))*(v-u)/2*np.cos(t)
                tot+=quad(g,-pi/2,pi/2,limit=200,epsrel=1e-8)[0]
    return tot

if __name__=='__main__':
    W={'1':[1.0],'x^4':[0,0,0,0,1.0],'x^4(4-x^2)^2':pmul([0,0,0,0,1.0],[4,0,-1],[4,0,-1]),'(x-2)^2(x+1)^2(1+x^2)':pmul([-2,1],[-2,1],[1,1],[1,1],[1,0,1])}
    print('(i) local mean versus spectral formula')
    for name,A in W.items():
        for N in (1,2,3,4):
            p=1+rng.uniform(-.3,.3,N); q=rng.uniform(-.5,.5,N)
            print(f'  {name:24s} N={N}  {energy_local(A,p,q):.10f}  {energy_spec(A,p,q):.10f}')
    print('(ii) ratio E_A / comparison quantity, random small periodic perturbations (mpmath-free, sizes 0.1..0.01)')
    def comp(A_mult,p,q):
        N=len(p); Em,Ep,gaps=spectrum(p,q); s=abs(Ep-2)**(A_mult[0]+2)+abs(Em+2)**(A_mult[N]+2)
        for l in range(1,N):
            a_,b_=gaps[N-1-l]; x=2*np.cos(pi*l/N); g=b_-a_; d=max(a_-x,x-b_,0.0)
            s+=g*g*(g+d)**A_mult[l]
        return s
    tests=[(2,'x^4(4-x^2)^2',pmul([0,0,0,0,1.0],[4,0,-1],[4,0,-1]),[2,4,2]),
           (3,'(x-1)^2(x+1)^4',pmul([-1,1],[-1,1],[1,1],[1,1],[1,1],[1,1]),[0,2,4,0]),
           (4,'(x^2-2)^2 x^2',pmul([-2,0,1],[-2,0,1],[0,0,1.0]),[0,2,2,2,0])]
    for N,name,A,mult in tests:
        for size in (0.1,0.03,0.01):
            r=[]
            for t in range(60):
                dirs=rng.normal(size=2*N)*rng.choice([1,1e-1,1e-2,0],size=2*N); 
                if np.abs(dirs).max()==0: continue
                dirs/=np.abs(dirs).max()
                p=1+size*dirs[:N]; q=size*dirs[N:]
                r.append(energy_spec(A,p,q)/comp(mult,p,q))
            print(f'  N={N} {name:18s} size {size:5.2f}: ratio in [{min(r):.3f}, {max(r):.3f}]')
