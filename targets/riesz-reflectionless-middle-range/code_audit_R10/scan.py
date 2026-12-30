# Curated by Paata Ivanisvili
# smallest eigenvalue of the scaled matrix on fine grids (double precision, own matrix function M of direct_Q.py), and 160-digit values far down
import io,sys,contextlib,numpy as np
sys.argv=['direct_Q.py',sys.argv[1]]
src=open(__file__.replace('scan','direct_Q')).read(); pre,post=src.split('def quadrature')[0],src.split('# (B)')[2]
exec(pre); exec(post.split('def lamint')[0])
jd=s+1-e-m; cz=-2*jd-2+j0; SG={0:[-(s+1),-i0,-s-3+eta,-s-1-eta1],1:[-j0,-j0,-j0-2,cz],2:[m,m,m+2,N+eta2],3:[0]*4}
def scaled(rg,u,v):
    if rg==3: A,H=M(u,v); return A,H
    z=np.exp(u); c,q=np.cos(v),np.sin(v); a,b=(1+z*c,z*q) if rg==0 else (z*c,z*q) if rg==1 else (c/z,q/z)
    A,H=M(a,b); V=np.zeros(a.shape+(4,4)); V[...,0,0]=c;V[...,1,0]=q;V[...,0,1]=-q;V[...,1,1]=c;V[...,2,2]=1;V[...,3,3]=1
    if rg==0: V[...,0,2]=n0/z*c; V[...,1,2]=n0/z*q
    sc=np.stack([z**(-g/2) for g in SG[rg]],-1); V=V*sc[...,None,:]; return np.einsum('...ki,...kl,...lj->...ij',V,A,V),H*sc[...,1]**2
for rg,(ulo,uhi,nu,vlo,vhi,nv) in {0:(-9,-1,801,1e-4,np.pi-1e-4,316),1:(-12,-1,1101,1e-4,np.pi-1e-4,316),2:(-12,-1,1101,1e-4,np.pi-1e-4,316),3:(-2.75,2.75,2201,1e-4,2.75,1101)}.items():
    best=(9,); hm=9
    for uu in np.array_split(np.linspace(ulo,uhi,nu),max(1,nu//50)):
        U,Vv=np.meshgrid(uu,np.linspace(vlo,vhi,nv),indexing='ij')
        if rg==3:
            ok=(np.hypot(U-1,Vv)>.36)&(np.hypot(U,Vv)>.36)&(np.hypot(U,Vv)<2.75); U,Vv=U[ok],Vv[ok]
            if U.size==0: continue
        A,H=scaled(rg,U,Vv); w=np.linalg.eigvalsh(A)[...,0]; i=np.unravel_index(w.argmin(),w.shape); hm=min(hm,H.min())
        if w[i]<best[0]: best=(w[i],U[i],Vv[i])
    print('region %d: smallest eigenvalue %.4e at (%.4f,%.4f); smallest scaled H %.4e'%(rg,*best,hm))
