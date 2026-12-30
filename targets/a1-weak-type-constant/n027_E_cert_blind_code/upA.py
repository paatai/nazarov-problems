# Curated by Paata Ivanisvili
# Rigorous upper bounds for C(Q), reading A (arbitrary averages): columns f_k(b) >= U(t_k,b,Q), t_k=k*h, integers in units 1/S, rounded up.
# Usage: python3 upA.py Qnum Qden H nmax       (h=1/H, nodes b=i*h, i<=nmax)
import sys
from fractions import Fraction as Fr
S=5**6*(1<<50)
def ceil(a,b): return -((-a)//b)
def hull(v,i0,n):                      # concave nonincreasing majorant with integer nodes: floor of the slopes of the hull
    m=max(v[i0:n+1]); v[i0]=m; st=[]
    for i in range(i0,n+1):
        while len(st)>=2 and (v[st[-1]]-v[st[-2]])*(i-st[-2])<=(v[i]-v[st[-2]])*(st[-1]-st[-2]): st.pop()
        st.append(i)
    w=[0]*(n+1); w[i0]=m
    for a,b in zip(st,st[1:]):
        d=max(0,(v[a]-v[b])//(b-a))
        for i in range(a,b): w[i+1]=w[i]-d
    return w
def check(v,i0,n,H):                   # concave, nonincreasing, slopes >= -1/2
    d=[v[i]-v[i+1] for i in range(i0,n)]
    assert d[0]>=0 and all(x<=y for x,y in zip(d,d[1:])) and 2*H*d[-1]<=S
def run(Qn,Qd,H,n):
    Q=Fr(Qn,Qd)
    assert S%(2*H*Qd)==0
    f=[ (2*H*Qn-i*Qd)*(S//(2*H*Qd)) for i in range(n+1)]
    cols=[f[:]]; rm=f[:]; Lold=None; best=None; k=0
    f=hull(f,0,n)
    while k<n-3:
        L=ceil(rm[k]*(Qn-Qd),Qn)
        if Lold is not None: assert L<=Lold
        Lold=L; check(f,k,n,H)
        if f[k]<L or f[k]<=S>>17: break
        j=k
        while f[j+1]>=L: j+=1
        if not j>k+1: print("fail",k,k/H,f[k]/S,L/S,rm[k]/S,[float(Fr(x,S)) for x in f[k:k+6]]); return Q,H,n,k,cols
        g=[0]*(n+1); r=f[j]-L; d=f[j]-f[j+1]; m=j-k
        T=(r*d)//(m*(m*d+r))
        g[j]=f[j]-m*T
        for i in range(j-1,k,-1):
            T+=(f[i]-f[i+1])//((i-k)*(i+1-k)); g[i]=f[i]-(i-k)*T
        e=0
        for i in range(j,n):
            if i>j: g[i]=f[i]+ceil(L-f[i],i-k)
            c=f[i]+(f[i]-f[i+1])*(i-k)-L     # value at b=t of the line through the cell, minus L
            e=max(e,ceil(c,4*(i-k)**3))
        g[n]=f[n]+ceil(L-f[n],n-k)
        for i in range(j,n+1): g[i]+=e
        g=hull(g,k+1,n)
        f=g; k+=1; cols.append(f[:])
        for i in range(k,n+1):
            if f[i]>rm[i]: rm[i]=f[i]
    return Q,H,n,k,cols

def close(Q,H,n,cols,K):               # best bound from the scaled form of E2 at c_1=t_K
    f=cols; eta=Fr(f[K][K],S); g=None
    num,den=None,None
    for j in range(K+1):
        fj=f[j]
        for i in range(max(K,j+1),n+1):
            a=2*H*(fj[i]-f[K][K]); b=(i-j)
            if num is None or a*den>num*b: num,den=a,b
    g=Fr(num,den*S); assert g>=-1
    best=None
    gg=max(g,Fr(0))
    for m in range(1,400):
        q=Fr(m,1000); kap=1-q; th=q-kap*gg
        if th<=0 or th>1: continue
        rho=eta/(Q*th)
        if rho>=1: continue
        c=Fr(K,H)/(kap*(1-rho))
        if best is None or c<best[0]: best=(c,q)
    return eta,g,best
if __name__=='__main__':
    Qn,Qd,H,nm=map(int,sys.argv[1:5])
    Q,H,n,k,cols=run(Qn,Qd,H,nm*H)
    print('Q',Q,'h=1/%d'%H,'columns',k,'D(t_k)=%.3e'%(cols[k][k]/S),'t=',k/H)
    bb=None
    for K in sorted(set(range(int(k*0.96),k+1,max(1,k//80)))|{k,k-1,k-2,k-4,k-8}):
        eta,g,b=close(Q,H,n,cols,K)
        if b and (bb is None or b[0]<bb[1][0]): bb=(K,b,eta,g)
    K,b,eta,g=bb
    print('best: K=%d c1=%.4f eta=%.3e g=%.5f t=%s  =>  C(%s) <= %.5f'%(K,K/H,float(eta),float(g),b[1],Q,float(b[0])))
