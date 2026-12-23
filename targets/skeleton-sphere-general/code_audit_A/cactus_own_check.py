# Curated by Paata Ivanisvili
# Second check of the cactus theorem (blind_reconstruction_A.md, Section 12): own examples. Base: weighted points; clusters: zeros of q_{j,t}, corrected such that
# Uses cf3.cpp (g++ -O2 -std=c++17 -o cf3 cf3.cpp), which includes skelF.hpp.
# Q_h=q e^{H}(1+t^2 cbar zeta)^(-N) has a critical point of the prescribed multiplicity at c_h. The conditions are linear in q_j if the other clusters are fixed; iteration over the clusters.
import numpy as np, subprocess
from numpy.polynomial import polynomial as P
I=1j
def fromchart(a,z):      # Moebius map taking 0 to a (chart centred at a)
    return 1/z if a is None else (z+a)/(1-np.conj(a)*z)
def tochart(a,x):
    if a is None: return 1/x if x is not None else 0
    if x is None: return -1/np.conj(a) if a!=0 else None
    return (x-a)/(1+np.conj(a)*x) if abs(1+np.conj(a)*x)>1e-14 else None
def integrate(crit,mu,c0):  # monic q with q'=n prod (z-c)^mu, q(0)=c0
    d=np.array([1.+0j]); 
    for c,m in zip(crit,mu):
        for _ in range(m): d=P.polymul(d,[-c,1])
    n=len(d); q=P.polyint(n*d); q[0]=c0; return q
def solve(q0,crit,mu,t,phi,N,others):   # others: list of (position in chart or None (antipode), weight)
    n=len(q0)-1; rows=[]; rhs=[]
    def series(c,m):      # Taylor coefficients (order < m) at c of B(zeta)= t e^{i phi} H'(t e^{i phi} zeta) - N t^2 cbar/(1+t^2 cbar zeta)
        e=t*np.exp(1j*phi); B=np.zeros(m,complex)
        for z,w in others:
            if z is None: continue
            z0=e*c-z; 
            for l in range(m): B[l]+=w*e*(-e)**l/z0**(l+1)
        a=t*t*np.conj(c); 
        for l in range(m): B[l]-=N*a*(-a)**l/(1+a*c)**(l+1)
        return B
    from math import comb
    for c,m in zip(crit,mu):
        if m<2: continue
        B=series(c,m)
        for l in range(m):          # coefficient of (zeta-c)^l in q'+q B
            row=np.zeros(n+1,complex)
            for j in range(n+1):
                if j>=l+1: row[j]+=(l+1)*comb(j,l+1)*c**(j-l-1)
                for i in range(l+1):
                    if j>=i: row[j]+=comb(j,i)*c**(j-i)*B[l-i]
            rows.append(row)
    if not rows: return q0
    M=np.array(rows); r=-M@q0; dp=np.linalg.lstsq(M[:,:n],r,rcond=None)[0]; q=q0.copy(); q[:n]+=dp; return q
def run(name,base,polys,t,phis,want):
    N=sum(w for _,w in base); qs=[p[0].copy() if p else None for p in polys]
    def pts(j): 
        a,w=base[j]
        return [(a,w)] if polys[j] is None else [(fromchart(a,t*np.exp(1j*phis[j])*z),1) for z in P.polyroots(qs[j])]
    for it in range(1 if sum(p is not None for p in polys)==1 else 12):
        for j,(a,w) in enumerate(base):
            if polys[j] is None: continue
            oth=[(tochart(a,x),ww) for i in range(len(base)) if i!=j for x,ww in pts(i)]; qs[j]=solve(polys[j][0],polys[j][1],polys[j][2],t,phis[j],N,oth)
    A=[x for j in range(len(base)) for x in pts(j)]; ex=[]
    for j,(a,w) in enumerate(base):
        if polys[j] is None: continue
        q,crit,mu=polys[j]
        for c,m in zip(crit,mu):
            zs=[c]
            if m>=2:
                dq=qs[j]; 
                for _ in range(m+1): dq=P.polyder(dq)
                from math import factorial
                C=P.polyval(c,dq)/factorial(m+1)/P.polyval(c,qs[j]); k=m+1; r=(N*t*t/(k*abs(C)))**(1/(k-2)); zs+=[c+r*np.exp(1j*(-np.angle(C)+2*np.pi*i)/k) for i in range(k)]
            ex+=[fromchart(a,t*np.exp(1j*phis[j])*z) for z in zs]
    s='%d\n'%len(A)+''.join(('inf 0 %d\n'%w) if x is None else '%.19g %.19g %d\n'%(x.real,x.imag,w) for x,w in A)+'%d\n'%len(ex)+''.join('%.19g %.19g\n'%(x.real,x.imag) for x in ex)
    o=subprocess.run(['./cf3'],input=s,capture_output=True,text=True).stdout.strip(); print(f'{name} N={N} t={t}: {o}\n   expected: {want}',flush=True)
tri=(integrate([0],[2],1),[0],[2])
bow=(integrate([1,-1],[2,2],1j),[1,-1],[2,2])
c4=(integrate([0],[3],1),[0],[3])
tp=(integrate([0,1.5+.4j],[2,1],1+.3j),[0,1.5+.4j],[2,1])
c4t=(integrate([1,-1.2+.2j],[3,2],.7j+.2),[1,-1.2+.2j],[3,2])
t3=(integrate([1,np.exp(2.1j),np.exp(4.0j)],[2,2,2],.3+.9j),[1,np.exp(2.1j),np.exp(4.0j)],[2,2,2])
c5p=(integrate([0,1.3-.5j,-1.1+1j],[4,1,1],1+.2j),[0,1.3-.5j,-1.1+1j],[4,1,1])
if __name__=='__main__':
    a0=.3+.2j
    for t in (.1,.03):
        run('one point, triangle',[(a0,3)],[tri],t,[.4],'M=2, S=3, degG 2,2,2, degK 3,3')
        run('one point, 4-cycle',[(a0,4)],[c4],t,[.4],'M=2, S=4, degK 4,4')
        run('one point, triangle+edge',[(a0,4)],[tp],t,[.4],'M=2, S=4, degG 1,2,2,3, degK 3,5')
        run('one point, bow-tie',[(a0,5)],[bow],t,[1.],'M=3, S=6, degG 2,2,2,2,4, degK 3,3,6')
        run('one point, 4-cycle and triangle',[(a0,6)],[c4t],t,[1.],'M=3, S=7, one vertex of degree 4, degK 3,4,7')
        run('one point, three triangles',[(a0,7)],[t3],t,[1.],'M=4, S=9, degK 3,3,3,9')
        run('one point, 5-cycle and two edges',[(a0,7)],[c5p],t,[1.],'M=2, S=7, degK 5,9')
        run('weights 3,1: triangle + pendant edge',[(a0,3),(-1.1+.4j,1)],[tri,None],t,[.7,0],'M=2, S=4, degG 1,2,2,3, degK 3,5')
        run('weights 5,1: bow-tie + pendant edge',[(a0,5),(-1.1+.4j,1)],[bow,None],t,[.7,0],'M=3, S=7')
    print('--- several clusters (nonlinear conditions, solved by iteration)')
    for t in (.1,.05,.02):
        run('weights 3,3: two triangles joined by an edge',[(a0,3),(-.9+.5j,3)],[tri,tri],t,[.7,2.1],'M=3, S=7, degG 2,2,2,2,3,3, degK 3,3,8')
        run('weights 5,4,1: bow-tie, 4-cycle, point; collinear-type base',[(a0,5),(-.9+.5j,4),(2.1-.3j,1)],[bow,c4,None],t,[.7,2.1,0],'M=1+3=4 if the base has one maximum, S=N+M-2=12, degK contains 3,3,4')
        run('weights 3,3,3 (equilateral): three triangles on a cycle',[(1.1+0j,3),(1.1*np.exp(2j*np.pi/3),3),(1.1*np.exp(-2j*np.pi/3),3)],[tri,tri,tri],t,[.31,1.27,2.43],'M=2+3=5, S=12, degK contains 3,3,3')
