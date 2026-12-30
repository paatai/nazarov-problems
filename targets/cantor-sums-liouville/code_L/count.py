# Curated by Paata Ivanisvili
# Count distinct level-n cylinder positions of C_a + C_b for a=theta^-p, b=theta^-q,
# theta an algebraic integer (monic minimal polynomial P), exact arithmetic in Z[theta].
import sys, itertools, math
import numpy as np

def companion_mult(P):
    # P = [c0,c1,...,c_{D-1},1] monic; returns function multiplying vector by theta
    D = len(P)-1
    def mul(v):
        # v = coefficients of 1..theta^{D-1}; theta*v
        top = v[-1]
        w = [0]+list(v[:-1])
        return tuple(w[i]-top*P[i] for i in range(D))
    return mul

def power_vec(P, k):
    D=len(P)-1; mul=companion_mult(P)
    v=tuple([1]+[0]*(D-1))
    for _ in range(k): v=mul(v)
    return v

def root(P):
    r=np.roots(P[::-1]); r=[x.real for x in r if abs(x.imag)<1e-9 and x.real>1]
    return max(r)

def digits(P,p,q):
    D=len(P)-1
    pw={}
    def pv(k):
        if k not in pw: pw[k]=power_vec(P,k)
        return pw[k]
    dig=[]
    for e in itertools.product((0,1),repeat=q):
        for f in itertools.product((0,1),repeat=p):
            v=[0]*D
            for j in range(q):
                if e[j]:
                    a1=pv(p*(q-j)); a2=pv(p*(q-j-1))
                    v=[v[i]+a1[i]-a2[i] for i in range(D)]
            for i0 in range(p):
                if f[i0]:
                    b1=pv(q*(p-i0)); b2=pv(q*(p-i0-1))
                    v=[v[i]+b1[i]-b2[i] for i in range(D)]
            dig.append(tuple(v))
    return dig

def run(P,p,q,nmax=8,cap=3_000_000):
    th=root(P); D=len(P)-1
    a=th**-p; b=th**-q
    dsum=math.log(2)/math.log(1/a)+math.log(2)/math.log(1/b)
    dig=sorted(set(digits(P,p,q)))
    M=power_vec(P,p*q)
    # multiplication by theta^{pq}: use repeated companion mult
    mul=companion_mult(P)
    def mulpq(v):
        for _ in range(p*q): v=mul(v)
        return v
    X={tuple([0]*D)}
    out=[]
    for n in range(1,nmax+1):
        Y=set()
        for x in X:
            xm=mulpq(x)
            for d in dig:
                Y.add(tuple(xm[i]+d[i] for i in range(D)))
        X=Y
        N=len(X)
        out.append((n,N,N*th**(-p*q*n)))
        if N>cap: break
    return th,a,b,dsum,len(dig),out

if __name__=="__main__":
    P=[int(x) for x in sys.argv[1].split(',')]
    p=int(sys.argv[2]); q=int(sys.argv[3])
    th,a,b,ds,nd,out=run(P,p,q,int(sys.argv[4]) if len(sys.argv)>4 else 8)
    print(f"theta={th:.6f} a={a:.5f} b={b:.5f} d_a+d_b={ds:.5f} distinct digits={nd} of {2**(p+q)}")
    for n,N,ratio in out:
        print(f"  n={n} N={N} N*r^n={ratio:.4f}")
    if len(out)>=2:
        h=math.log(out[-1][1]/out[-2][1]); print(f"  growth per block ~ {math.exp(h):.4f} vs 1/r={th**(p*q):.4f}  dim~{h/(p*q*math.log(th)):.4f}")
