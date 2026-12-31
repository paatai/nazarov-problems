# Curated by Paata Ivanisvili
# B13 analogue: K_0 = closed disc (kept with its interior) u spine [-Rs,0] u arcs A_lam: prescribed landscape B with wells, charge density nu with potential B+const, total N,
# zeros of w at the quantiles of nu on every edge.  Output for lab_run.cpp.
import numpy as np, sys
src=open('corridor.py').read().split('print("   p')[0]; exec(src)
X,al,M,p,N0,D,C2,s,seed=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]),float(sys.argv[8]),int(sys.argv[9]); Rs=1.3; out=sys.argv[10]
lX=np.log(X); r=X**(np.arange(M)-M*1.0); b=np.cos(al/2); t=2*np.arccos(b*np.cos(np.pi*(np.arange(p)+.5)/p)); L1=np.exp(1j*t); sites=[rl*L1 for rl in r]
lP=lambda z,l: np.log(np.abs(1-z[...,None]/sites[l])).sum(-1); q0=p*lX
mu_=lambda z: np.log(np.maximum(np.abs(z),r[0])/r[0])/lX; Psi=lambda z: C2+q0/2*(mu_(z)**2+mu_(z))-D*mu_(z)
beta=np.array([[-D*l+sum(lP(np.array([c]),i)[0] for i in range(l)) for c in sites[l]] for l in range(M)]); Dc=np.array([Psi(sites[l])-beta[l] for l in range(M)]); print("well depths",Dc.min().round(2),Dc.max().round(2))
def B(z,lab):                                                  # lab: layer of the arc or >=100 on the spine
    v=Psi(z).copy(); th=np.angle(z)%(2*np.pi)
    for l in range(M):
        k=lab==l
        v[k]-=(Dc[l][None,:]*np.exp(-((th[k][:,None]-t[None,:])/s)**2)).sum(1)
    return v
# edges: (kind, parametrisation v in [0,1] -> z).  Square-root coordinate at free ends, so that the density with respect to v is smooth.
tip=lambda v: np.sin(np.pi*v/2)**2                              # quadratic at both ends (free ends and junctions)
edges=[]
for l in range(M):
    for sg in (1,-1): edges.append((l,lambda v,l=l,sg=sg: r[l]*np.exp(1j*sg*(np.pi+(al-np.pi)*tip(v)))))
e=np.concatenate([[0],r,[Rs]])
for i in range(M+1):
    h=tip; edges.append((100+i,lambda v,i=i,h=h: -(e[i]+(e[i+1]-e[i])*h(v))+0j))
rd=0.5; edges.append((200,lambda v: -(Rs+rd)+rd*np.exp(2j*np.pi*tip(v))))                    # boundary circle of the old set, both ends of the edge at -Rs
K=6; lab=[];eid=[];V0=[];V1=[]
for k,(lb,f) in enumerate(edges):
    na=(800 if lb<100 else (1200 if lb==200 else 400)); v=np.linspace(0,1,na+1); lab+=[lb]*na; eid+=[k]*na; V0.append(v[:-1]); V1.append(v[1:])
V0,V1=np.concatenate(V0),np.concatenate(V1); lab,eid=np.array(lab),np.array(eid); n=len(V0); ne=len(edges)
pt=lambda k,v: edges[k][1](v)
def evalall(fr): 
    z=np.zeros(n,complex)
    for k in range(ne): q=eid==k; z[q]=pt(k,V0[q]+(V1[q]-V0[q])*fr)
    return z
sub=[evalall(q/K) for q in range(K+1)]; m=evalall(.5)
def pot(z,nu_):                                                # sum_j nu_j * mean log|z-w| (mass uniform in v on each panel)
    o=np.zeros(len(z))
    for c0 in range(0,len(z),2000): o[c0:c0+2000]=sum(seglog(z[c0:c0+2000],sub[q],sub[q+1]) @ nu_ for q in range(K))/K
    return o
S=np.ones((n+1,n+1)); S[:n,:n]=sum(seglog(m,sub[q],sub[q+1]) for q in range(K))/K; S[n,n]=0
import scipy.linalg as sl
lu=sl.lu_factor(S); mu0=sl.lu_solve(lu,np.append(np.zeros(n),1.0))[:n]; nuB=sl.lu_solve(lu,np.append(-B(m,lab),0.0))[:n]
import subprocess,os
def place(nu):
    gr=[];lam=[]
    for k in range(ne):
        j=np.where(eid==k)[0]; cm=np.concatenate([[0],np.cumsum(np.maximum(nu[j],1e-9))]); Ne=Nedge[k]; cm*=Ne/cm[-1]; q=np.arange(4*Ne+1)/4; gr.append(pt(k,np.interp(q,cm,np.append(V0[j],1.0)))); lam.append(np.full(4*Ne+1,edges[k][0]))
    return gr,lam
def direct(z,zer):                                             # exact -sum log|z-x_l| with a small C++ helper
    np.concatenate([[len(z)*1.0,len(zer)*1.0],z.real,z.imag,zer.real,zer.imag]).tofile('/tmp/ds_in.bin'); subprocess.check_call(['/tmp/dsum']); return np.fromfile('/tmp/ds_out.bin')
def choose(N0,width):
    me=np.array([mu0[eid==k].sum() for k in range(ne)]); mB=np.array([nuB[eid==k].sum() for k in range(ne)]); cand=np.arange(N0,N0+width); x=cand[:,None]*me+mB; fr=np.abs(x-np.round(x)).max(1); N=int(cand[fr.argmin()]); return N,np.round(N*me+mB).astype(int),fr.min()
for it in range(1):   # iterations 1..5 (mass corrections) did not improve the residual and are switched off
    N,Nedge,frac=choose(N0,8000); assert Nedge.sum()==N; nu=N*mu0+nuB
    gr,lam=place(nu); isz=np.concatenate([np.arange(len(x))%4==2 for x in gr]); mid=np.where(np.concatenate([np.arange(len(x))%4==0 for x in gr]))[0]; g=np.concatenate(gr); lam=np.concatenate(lam); zer=g[isz]
    val=direct(g[mid],zer)+np.log(2)-B(g[mid],lam[mid]); med=np.median(val); dif=val-med
    res=np.zeros(n); o=0; em=[]
    for k in range(ne):
        L=Nedge[k]+1; q=np.where(eid==k)[0]; cm=np.concatenate([[0],np.cumsum(np.maximum(nu[q],1e-9))]); cm*=Nedge[k]/cm[-1]; qm=(cm[1:]+cm[:-1])/2; d=dif[o:o+L].copy(); em.append(np.median(d)); w=3; d[:w]=d[w]; d[-1:]=d[-2]; res[q]=np.interp(qm,np.arange(L),d); o+=L
    dn=sl.lu_solve(lu,np.append(res,0.0))[:n]; dm=np.array([dn[eid==k].sum() for k in range(ne)])
    print("it",it,"N",N,"rounding %.3f"%frac,"nodes per edge",Nedge,"residual quantiles 1,5,95,99%%:",np.quantile(dif,[.01,.05,.95,.99]).round(3),"worst dip %.2f"%dif.min(),"median per edge",np.round(em,2),"mass correction",np.abs(dm).max().round(3),flush=True)
    if it==0: break
    mu0=mu0+(dn+0.0)/N if it>=0 else mu0
cp=[]
for l in range(M):
    for c in sites[l]:
        k=mid[np.where(lam[mid]==l)[0]]; cp.append(k[np.argmin(np.abs(g[k]-c))])
ii=np.log(np.maximum(np.abs(g),r[0])/r[0])/lX
with open(out,'w') as f:
    f.write("%d %d %d %.17g\n"%(len(g),M*p,p,med))
    for z,i,x in zip(g,isz,ii): f.write("%.17g %.17g %d %.6f\n"%(z.real,z.imag,i,x))
    f.write(" ".join(map(str,cp))+"\n")
print("spacing at 0: %.2e, r_0=%.3f, log N=%.2f"%(np.abs(zer[np.argsort(np.abs(zer))[:2]]).min(),r[0],np.log(N)))
