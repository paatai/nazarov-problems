# Curated by Paata Ivanisvili
# Audit 1: Theorem 1.2 against a lattice solution. Finite trees: g(z) >= X_p[g](z) for p = max of g/Q on the two lines through z
# (Lemma 2.3 (iii)); iteration from below; comparison with g*(a,b) = Q-(a+b)/2+h(a,b) computed from r.
import numpy as np, sys
exec(open('cstar.py').read().split("for Q in (1.5,2,5)")[0])
Q=float(sys.argv[1]); m=int(sys.argv[2]); B=float(sys.argv[3]); L=int(sys.argv[4]); h=1/m; N=int(round(B*m))
def env_rows(F):
    # least concave majorant along axis 0 for every column (vectorised by columns with the upper hull)
    G=F.copy()
    for j in range(F.shape[1]):
        f=F[:,j]; st=[]
        for k in range(len(f)):
            while len(st)>=2 and (f[st[-1]]-f[st[-2]])*(k-st[-2])<=(f[k]-f[st[-2]])*(st[-1]-st[-2]): st.pop()
            st.append(k)
        G[:,j]=np.interp(np.arange(len(f)),st,f[st])
    return G
def X(f,p):
    F=f.copy(); i=np.arange(1,N+1); F[i,i]=np.maximum(F[i,i],p*(Q-1))
    for it in range(2000):
        G=env_rows(F); G=np.maximum(G,G.T); d=(G-F).max(); F=G
        if d<1e-9: break
    return F
ij=np.arange(N+1)*h; A,Bb=np.meshgrid(ij,ij,indexing='ij')
f=np.where(np.minimum(A,Bb)==0,Q-abs(A-Bb)/2,-1e9); np.fill_diagonal(f,0.0); f[0,0]=Q
f=X(f,0)
for it in range(60):
    Xs=np.array([X(f,k/L) for k in range(L+1)])
    mx=np.maximum(f.max(axis=0)[None,:],f.max(axis=0)[:,None])       # f symmetric: max over the line b=const and a=const (inside the box)
    q=np.clip(np.floor(mx/Q*L+1e-9).astype(int),0,L)
    g=np.maximum(f,np.take_along_axis(Xs,q[None],0)[0]); g[0,:]=f[0,:]; g[:,0]=f[:,0]; g=X(g,0); d=(g-f).max(); f=g
    if d<1e-7: break
c,M,r=cstar(Q,J=22,per=60); M=np.array(M); r=np.array(r)
rf=lambda x: np.interp(x,M,r); k=1-1/Q
R=lambda x: rf(1+k*x)
Ainv=lambda a: np.interp(a,r[M>=1],M[M>=1])
def S(a,b):
    n=Ainv(a) if a<c else Q; T=(Ainv(b)-1)/k if b<c else Q
    if n<=T:
        x=np.linspace(0,n,4001); y=1/(b-rf(x)); return 1-((y[1:]+y[:-1])/2*np.diff(x)).sum()
    x=np.linspace(T,n,2001); y=(b-rf(x))/(R(x)-rf(x))**2; return 0.5-((y[1:]+y[:-1])/2*np.diff(x)).sum()
def gs(a,b):
    a,b=min(a,b),max(a,b); t=np.linspace(0,a,201); y=np.array([S(u,b) for u in t]); return Q-(a+b)/2+((y[1:]+y[:-1])/2*np.diff(t)).sum()
print('Q',Q,'h',h,'levels',L,'iterations',it,'C* from r: %.4f'%c)
D=np.diag(f); z=np.argmax(D<=1e-6); print('lattice zero on the diagonal: between',(z-1)*h,'and',z*h)
worst=-1
for a,b in [(1,1),(1,3),(2,2),(2,4),(3,3),(3,5),(4,4),(4,6),(5,5),(1,7),(3,8),(5,7)]:
    if max(a,b)<=B*0.8:
        v=f[int(a*m),int(b*m)]; w=gs(a,b); worst=max(worst,v-w); print((a,b),'lattice %.4f'%v,' formula %.4f'%w,' diff %.4f'%(w-v))
print('largest lattice - formula: %.4f (must be <= 0 up to quadrature)'%worst)
