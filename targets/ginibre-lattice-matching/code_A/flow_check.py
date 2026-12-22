# Curated by Paata Ivanisvili
# Section 14, first test: the rounded flux g is integer valued and has divergence n-1 (one 900x900 Ginibre matrix).
import numpy as np
rng=np.random.default_rng(1)
N=900
A=(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))/np.sqrt(2)
a=np.linalg.eigvals(A)
s=np.sqrt(np.pi)
K=7
# field E(x)=sum 1/(x-a) - conj(x) (finite N, bulk)
xg,wg=np.polynomial.legendre.leggauss(400)
def I(v1,v2):
    # (1/2pi) Im int_{v1}^{v2} E dz ; exact: args for points + polygon part
    # exact increments of arg(z-a) along segment
    inc=np.angle((v2-a)/(v1-a)).sum()
    # int conj(z) dz exact on a segment
    m=(v1+v2)/2; J=np.conj(m)*(v2-v1)
    return (inc-J.imag)/(2*np.pi)
lam=lambda i,j: s*(i+1j*j)
ver=lambda i,j: s*(i+0.5+1j*(j+0.5))
# potential
Theta=rng.random()
h={}
v0=(-K,-K)
val=Theta
for i in range(-K,K+1):
    if i>-K: val+=I(ver(i-1,-K),ver(i,-K))
    v=val
    for j in range(-K,K+1):
        if j>-K: v+=I(ver(i,j-1),ver(i,j))
        h[i,j]=v%1.0
maxint=0;maxdiv=0;G=[]
for i in range(-K+1,K+1):
    for j in range(-K+1,K+1):
        # cell lam(i,j): corners ver(i-1,j-1), ver(i,j-1), ver(i,j), ver(i-1,j)
        cs=[(i-1,j-1),(i,j-1),(i,j),(i-1,j)]
        tot=0
        for q in range(4):
            c1=cs[q];c2=cs[(q+1)%4]
            f=I(ver(*c1),ver(*c2)); g=f-h[c2]+h[c1]
            maxint=max(maxint,abs(g-round(g))); G.append(abs(round(g))); tot+=round(g)
        L=lam(i,j); n=np.sum((np.abs((a-L).real)<s/2)&(np.abs((a-L).imag)<s/2))
        maxdiv=max(maxdiv,abs(tot-(n-1)))
print('max dist to integer',maxint,'max divergence error',maxdiv,'mean|g|',np.mean(G),'max|g|',max(G))
