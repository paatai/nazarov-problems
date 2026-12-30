# Curated by Paata Ivanisvili
# Check of Section 5 with the definitions of the report: identity for J_2 and the individual bounds.
import numpy as np, math
rng=np.random.default_rng(1)
def run(beta,K,R,ns=60):
    assert K>=beta>=1
    x0=2
    while 2**x0<8*K*x0: x0+=1
    Dx=lambda x: 2**math.ceil(math.log2(K*x)-1e-12)
    Lx=lambda x: 2**x//Dx(x)
    M=2**R; n=np.arange(2**x0,M)
    p=np.empty_like(n); D=np.empty_like(n)
    for x in range(x0,R):
        s=(n>=2**x)&(n<2**(x+1)); L=Lx(x); p[s]=2**x+L*((n[s]-2**x)//L); D[s]=Dx(x)
    A=(1-n**-0.5)/np.log(n); lam=n-(beta/math.pi)*np.log(p); keep=(n!=p)
    gaps=np.diff(lam[keep]); print(f"beta={beta} K={K} R={R} x0={x0}: min gap {gaps.min():.6f} max gap {gaps.max():.6f}")
    # identity f(1/2-u)=M+J-H for random u
    u=rng.uniform(0,0.5); bu=beta*(1-2*u)
    f=(((-1.0)**n*A)[keep]*np.exp(2j*np.pi*lam[keep]*(0.5-u))).sum()
    e=np.exp(-2j*np.pi*((n*u)%1))
    Mm=(A*np.exp(-1j*bu*np.log(n))*e).sum(); J=(A*(np.exp(-1j*bu*np.log(p))-np.exp(-1j*bu*np.log(n)))*e).sum(); H=(A*np.exp(-1j*bu*np.log(p))*e)[~keep].sum()
    print("  |f-(M+J-H)| =",abs(f-(Mm+J-H)))
    worst=np.zeros(5); err=0
    for i in range(1,R):
        y=x0
        while Lx(y)<2**i: y+=1
        assert 2**y>=K*y*2**i and (y==x0 or 2**y<4*K*y*2**i) and y>=max(i,x0)
        us=2.0**(-i-1)*(1+rng.random(ns)); acc=np.zeros(4)
        for u in us:
            bu=beta*(1-2*u); e=np.exp(-2j*np.pi*((n*u)%1)); P=np.exp(-1j*bu*np.log(p)); Q=np.exp(-1j*bu*np.log(n)); c=A*(P-Q)
            J1=(c*e)[n<2**y].sum(); acc[0]+=abs(J1)
            if y<R:
                i0=2**y-2**x0; J2=(c*e)[i0:].sum()
                # n from 2^y+1 .. M
                nn=np.arange(2**y+1,M+1); en=np.exp(-2j*np.pi*((nn*u)%1))
                prev=np.arange(i0,M-2**x0)       # index of n-1
                isstep=np.append(~keep[i0+1:],True)
                S1=(A[prev]*(P[prev]-Q[prev])*en)[isstep].sum()
                k=np.nonzero(~isstep)[0]; idx=i0+1+k
                S2=((A[idx]-A[idx-1])*(P[idx]-Q[idx])*en[k]).sum(); S3=(A[idx-1]*(Q[idx-1]-Q[idx])*en[k]).sum()
                w=1-np.exp(-2j*np.pi*u); err=max(err,abs(w*J2-(-S1+S2+S3)))
                acc[1]+=abs(S1/w); acc[2]+=abs(S2/w); acc[3]+=abs(S3/w)
        acc*=2.0**(-i-1)/ns; b=beta/math.sqrt(K)
        r=np.array([acc[0]*y**1.5/b, acc[1]*y/b, acc[2]*K*y*y/beta, acc[3]*y**1.5/b]); worst[:4]=np.maximum(worst[:4],r)
    print("  identity error for J2:",err); print("  worst normalised constants: J1 %.3f, S1 %.3f, S2 %.3f, S3 %.3f"%tuple(worst[:4]))
run(1.0,1.0,14); run(1.5,2.0,15); run(3.0,3.0,15); run(2.0,8.0,16)
