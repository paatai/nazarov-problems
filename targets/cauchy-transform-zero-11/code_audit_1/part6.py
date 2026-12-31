# Curated by Paata Ivanisvili
# own test of 6.2, 6.3: the conformal map g of the half-plane with the folded hole I = [-1,1] (rho = 1). v = Im g minimizes the Dirichlet integral:
# v = y + harmonic extension of v0, v0 = 0 on R\I and on C_I, v0(x) = v0(x*) for folded pairs; energy (1/2)<v0,|D|v0> - int v0. Then g(z) = z - (1/pi) int v0(x)dx/(z-x).
import numpy as np, sys
def cantor(m,lev):   # boolean on 3^m cells of [0,1]: cells of (C+i)/3, i=0,1,2, C the middle third Cantor set cut off at level lev
    ok=np.ones(3**m,bool); idx=np.arange(3**m)
    for l in range(1,lev+1): ok&=((idx//3**(m-1-l))%3!=1)      # digit number l+1 is not 1; digit 1 is free
    return ok
def run(m,N):       # total 3^m cells in the variable s (V-coordinate of the hole), N = 3^k periods
    k=round(np.log(N)/np.log(3)); per=cantor(m-k,m-k-1); C=np.tile(per,N); n=3**m; s=np.linspace(0,1,n+1)
    al=np.linspace(0,np.pi,200001); S=(2*al-np.sin(al))/(2*np.pi); x=-np.cos(np.interp(s,S,al)); x[0]=-1; x[-1]=1        # dV = const (2-cos al) d al, x = -cos al
    # nodes 0..n; v0 = 0 at the end points of the cells in C; components of the complement: runs of cells not in C, folded by the reflection in s
    zero=np.zeros(n+1,bool); zero[:-1]|=C; zero[1:]|=C; lab=-np.ones(n+1,int); c=0; j=0
    while j<=n:
        if zero[j]: j+=1; continue
        e=j
        while not zero[e+1]: e+=1
        for q in range((e-j)//2+1): lab[j+q]=lab[e-q]=c; c+=1
        j=e+1
    h=np.diff(x); G=lambda t: np.where(t==0,0,t*t*np.log(np.maximum(abs(t),1e-300))/2-3*t*t/4)     # second primitive of log|t|
    X=x[:-1];Y=x[1:]; K=G(Y[:,None]-X[None,:])+G(X[:,None]-Y[None,:])-G(Y[:,None]-Y[None,:])-G(X[:,None]-X[None,:])     # int int log|x-y| over cells
    A=-K/np.pi/(h[:,None]*h[None,:])      # energy form in the differences of the node values
    D=np.zeros((n,c)); f=np.zeros(c)
    for i in range(n):
        if lab[i]>=0: D[i,lab[i]]-=1
        if lab[i+1]>=0: D[i,lab[i+1]]+=1
        for q in (i,i+1):
            if lab[q]>=0: f[lab[q]]+=h[i]/2
    u=np.linalg.solve(D.T @ A @ D,f); v=np.where(lab>=0,u[np.maximum(lab,0)],0.)
    I1=np.sum(h*(v[1:]+v[:-1])/2); I2=np.sum(h*(v[1:]**2+v[1:]*v[:-1]+v[:-1]**2)/3)
    mid=(x[1:]+x[:-1])/2; vm=(v[1:]+v[:-1])/2; Na=np.sum(vm*h/(mid+1))/np.pi; Nb=np.sum(vm*h/(1-mid))/np.pi
    return I1/np.pi,I2,Na,Nb,v.max()
m=int(sys.argv[1]) if len(sys.argv)>1 else 7
print(' N    sigma(I)   int v0^2   g(a-)-P(a)  P(b)-g(b+)  max v0    N*sigma  N^2*int v0^2')
for N in (1,3,9,27,81):
    if 3**(m-1)<=N*3: break
    r=run(m,N); print('%3d  %.3e  %.3e  %.3e   %.3e  %.3e  %.3f  %.3f'%(N,*r,N*r[0],N*N*r[1]))
