# Curated by Paata Ivanisvili
# test of formula (5) (L6): int_b e^{tC} dz for C = sum m_i/(z-a_i) (poles play the role of E), b = circle; the integers n_j^i are computed from the ends of the ascending lines.
import numpy as np, cmath, math
def test(a,m,center,rad,phi,ts,seed=None):
    a=np.array(a,complex); m=np.array(m,float)
    C=lambda z: np.sum(m/(z-a)); C1=lambda z:-np.sum(m/(z-a)**2)
    # zeros of C'
    P=np.poly1d([0]); 
    for i in range(len(a)):
        q=np.poly1d([1])
        for j in range(len(a)):
            if j!=i: q=q*np.poly1d([1,-a[j]])*np.poly1d([1,-a[j]])
        P=P+m[i]*q
    Z=[]; 
    for z in np.roots(P.c):
        for w in Z:
            if abs(z-w[0])<1e-3: w[1]+=1; break
        else: Z.append([z,1])
    out=[]
    for z0,mult in Z:
        k=mult+1
        # leading coefficient of C-C(z0) = A (z-z0)^k
        r=1e-2; A=np.mean([ (C(z0+r*cmath.exp(2j*math.pi*s/64))-C(z0))*cmath.exp(-2j*math.pi*s*k/64) for s in range(64)])/r**k
        base=(-phi-cmath.phase(A))/k
        ends=[]
        for i in range(k):
            z=z0+0.02*cmath.exp(1j*(base+2*math.pi*i/k)); ok=None
            for it in range(200000):
                d=np.abs(z-a); j=int(np.argmin(d))
                if d[j]<2e-3: ok=j; break
                if abs(z)>60: ok=-1; break
                v=cmath.exp(-1j*phi)/C1(z); z=z+v/abs(v)*min(0.01,0.05*d[j])
            ends.append(ok)
        om=[1 if (e is not None and e>=0 and abs(a[e]-center)<rad) else 0 for e in ends]
        n=[om[(i+1)%k]-om[i] for i in range(k)]
        out.append((z0,k,A,base,ends,om,n,(cmath.exp(1j*phi)*C(z0)).real))
    mixed=[o for o in out if any(o[6])]
    M0=max(o[7] for o in mixed); top=[o for o in mixed if o[7]>M0-1e-6]
    print('mixed heights',sorted([round(o[7],4) for o in mixed],reverse=True),'top k =',[o[1] for o in top],'n =',[o[6] for o in top])
    th=np.linspace(0,2*np.pi,400001)[:-1]; zz=center+rad*np.exp(1j*th); CC=sum(m[i]/(zz-a[i]) for i in range(len(a))); dz=1j*rad*np.exp(1j*th)*(th[1]-th[0])
    for r in ts:
        t=r*cmath.exp(1j*phi); lhs=np.sum(np.exp(t*CC-r*M0)*dz)
        rhs=0
        for z0,k,A,base,ends,om,n,h in top:
            # v^i(x)-z0 ~ (x/|A|)^{1/k} exp(i(base+(2 i+1) pi/k)); int e^{-rx} dv = Gamma(1+1/k) (r|A|)^{-1/k} * direction
            s=sum(n[i]*cmath.exp(1j*(base+(2*i+1)*math.pi/k)) for i in range(k))
            rhs+=cmath.exp(t*C(z0)-r*M0)*s*math.gamma(1+1/k)*(r*abs(A))**(-1/k)
        print('  r=%g'%r,'integral',np.round(lhs,6),'saddle sum',np.round(rhs,6),'ratio',np.round(lhs/rhs,4))
print('simple zeros'); test([0,1.3+0.2j,-0.7+1.1j,0.4-1.2j,2.1-0.9j],[1,1.2,0.8,1.1,0.9],-0.35+0.55j,1.02,0.37,[10,40,160])
print('triple point (C ~ -4 z^3 at 0), circle around -1 only'); test([1,1j,-1,-1j],[1,1,1,1],-1.0,0.9,0.05,[50,400,3000])
