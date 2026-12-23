# Curated by Paata Ivanisvili
# Blind reconstruction: the lay-out of Section 5 built literally (blocks, corridors, cells) and Lemma 5 (domination) tested for all pairs (sample point of a cell, other cell). K=1 (everything scales).
import numpy as np, sys
n=int(sys.argv[1]); Gam=float(sys.argv[2]); ms=int(sys.argv[3]); q=2**.1; th=np.arctan(.25); ph=(np.pi/2-th)/ms; r17=np.sqrt(17)
m=[2.**(n-1-i) for i in range(n)]; kap=[x**.1 for x in m]; g=[Gam*x**.3 for x in m]
D=[]
for i in range(n): D.append(kap[i]*(sum(np.exp(-1j*l*ph) for l in range(1,ms))+(r17-1)*np.exp(-1j*(np.pi/2-th))))
Y=[abs(d.imag) for d in D]; Y[n-1]=0.; a=[0]*n; b=[0]*n; a[n-1]=b[n-1]=10*g[n-1]
for i in range(n-2,-1,-1): a[i]=2*b[i+1]+g[i]; b[i]=a[i+1]+2*g[i]
cells=[]; edges=[]; verts=[]; h=[0]*n; h[n-1]=10.
def edgecells(i):              # numbers of the edge from level i+1 to level i, left child, direction 1 in the frame of p
    k=kap[i]; L=b[i+1]/2-Y[i+1]+g[i]/2-D[i].real; rest=L-(2*k-kap[i+1]); nv=int(rest//k); lam=rest/(nv*k); assert 1<=lam<=1.05,(lam,nv)
    return [(1.,kap[i+1],2*k)]+[(1.,k,(1+lam)*k)]*nv+[(np.exp(-1j*l*ph),k,2*k) for l in range(1,ms)]+[(np.exp(-1j*(np.pi/2-th)),k,r17*k)]
EC=[edgecells(i) for i in range(n-1)]
for i in range(n-2,-1,-1): h[i]=h[i+1]+sum((t*t-s*s)/2 for _,s,t in EC[i])
blk=[]
def place(x,e,i,name):
    verts.append((x,i)); blk.append((x,e,i))
    if i==n-1:
        for s in (1,-1): d=e*(4+1j*s)/r17; cells.append((x-r17*kap[i]*d,d,kap[i],r17*kap[i],-h[i]+8.5*kap[i]**2,kap[i],name+'s%d'%s,'src')); 
        return
    for s in (1,-1):           # s=1: left child; direction 1 in the frame e=-i  <->  e*i ; mirror image for s=-1
        C=[(e*1j*(d if s==1 else -np.conj(d)*1) if s==1 else e*(-1j)*np.conj(d),sg,t) for d,sg,t in EC[i]]; L=sum(d*(t-sg) for d,sg,t in C); u=x-L; z=u; hh=h[i+1]
        for d,sg,t in C: cells.append((z-sg*d,d,sg,t,-hh+sg*sg/2,kap[i],name+('L' if s==1 else 'R'),'c')); z=z+(t-sg)*d; hh+=(t*t-sg*sg)/2
        assert abs(z-x)<1e-6 and abs(hh-h[i])<1e-6*h[i]; place(u,C[0][0],i+1,name+('L' if s==1 else 'R'))
place(0j,-1j,0,'')
d=-1j; k=kap[0]; cells.append((0-k*d,d,k,2*k,-h[0]+k*k/2,k,'root','c')); xa=k*d; cells.append((xa-k*d,d,k,2*k,-h[0]-1.5*k*k+k*k/2,k,'root','last'))
w=np.array([c[0] for c in cells]); e=np.array([c[1] for c in cells]); sg=np.array([c[2] for c in cells]); ta=np.array([c[3] for c in cells]); c0=np.array([c[4] for c in cells]); ks=np.array([c[5] for c in cells]); beg=w+sg*e; end=w+ta*e
print('n=%d Gamma=%g m*=%d: %d vertices, %d cells, a_0=%.0f b_0=%.0f (Gamma*sqrt(N)=%.0f), h_0/(Gamma*m_0^0.6)=%.3f, 200*C_h with this C_h: %.0f; largest c_j=%.2f'%(n,Gam,ms,len(verts),len(cells),a[0],b[0],Gam*np.sqrt(2**n),h[0]/(Gam*m[0]**.6),200*h[0]/(Gam*m[0]**.6),c0.max()))
rng=np.random.default_rng(1); J=[j for j,c in enumerate(cells) if c[7]=='c']; special=[j for j in J if ta[j]>4*ks[j] or sg[j]<ks[j]*.99 or cells[j][6]=='root']; turn=[j for j in J if abs((e[j]*np.conj(e[max(j-1,0)])).imag)>1e-6]; pick=np.unique(np.concatenate([special,turn,rng.choice(J,min(len(J),int(sys.argv[4])),replace=False)]).astype(int))
wa=(9e9,);wn=(9e9,);wf=(9e9,);tot=0
for j in pick:
    for f in (0.,.03,.3,.6,.97,1.):
        z=w[j]+(sg[j]+f*(ta[j]-sg[j]))*e[j]; U=c0-abs(z-w)**2/2; gap=U[j]-U; k=ks[j]; t=np.clip(((z-w)*np.conj(e)).real,sg,ta); dist=abs(z-w-t*e)
        adjb=(abs(beg-end[j])<1e-7*k)|((abs(end-end[j])<1e-7*k)); adja=(abs(end-beg[j])<1e-7*k)|(abs(beg-beg[j])<1e-7*k); adjb[j]=adja[j]=False; oth=~(adja|adjb); oth[j]=False; tot+=len(w)-1
        for A,x in ((adja,beg[j]),(adjb,end[j])):
            r=abs(z-x)
            if r>1e-9 and A.any(): v=(gap[A]/(k*r)).min(); wa=min(wa,(v,cells[j][6],f))
        v=(gap[oth]/k**2); i=int(np.argmin(v)); wn=min(wn,(v[i],cells[j][6],f,cells[np.flatnonzero(oth)[i]][6]))
        far=oth&(dist>=300*np.maximum(k,ks))
        if far.any(): v=gap[far]/(dist[far]**2/4); i=int(np.argmin(v)); wf=min(wf,(v[i],cells[j][6],f,cells[np.flatnonzero(far)[i]][6]))
print('pairs tested: %.2e'%tot); print('(a) adjacent cells: min gap/(kappa |z-x|) = %.4f at'%wa[0],wa[1:],' (claimed 0.4)'); print('(b) other cells: min gap/kappa^2 = %.4f at'%wn[0],wn[1:],' (claimed 0.3)'); print('    far cells (dist >= 300 kappa): min gap/(dist^2/4) = %.4f at'%wf[0],wf[1:],' (claimed 1)')
E=np.array([end[j] for j in J]); idx=rng.choice(len(E),min(len(E),3000),replace=False); dm=min(np.sort(abs(E-E[i]))[1] for i in idx); print('smallest distance of two different crossings (sample): %.3f'%dm if dm>1e-6 else 'coinciding ends at vertices (two incoming cells), next: %.3f'%min(np.sort(np.unique(np.round(abs(E-E[i]),6)))[1] for i in idx))
