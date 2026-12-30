# Curated by Paata Ivanisvili
# joint maximisation of min(D, cost) over real zero densities with the count constraint, E=[a,1], b=0, functional = canonical (arcsine) measure
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix, vstack, hstack
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(12)
def setup(a,s,L=None,nE=80,no=60):
    d=1-a
    if L is None: L=max(12*np.pi/s,12.)
    th=np.linspace(np.pi,0,nE+1); xE=(1+a)/2+d/2*np.cos(th)
    r=np.concatenate([[0],np.geomspace(d*(np.pi/nE)**2/8,L-1,no)]); right=1+r[1:]
    if a>0:
        m=a/2; q=np.concatenate([[0],np.geomspace(min(d*(np.pi/nE)**2/8,a/50),m,24)]); g1=a-q[1:]          # from a down to a/2
        q2=np.geomspace(a/400,m,16)                                                    # near 0+
        mid=np.unique(np.concatenate([q2,g1[::-1]])); 
        left=-np.geomspace(a/400,L,no); nodes=np.unique(np.concatenate([left,mid,xE,right]))
    else:
        left=-np.geomspace(d*(np.pi/nE)**2/8,L,no); nodes=np.unique(np.concatenate([left,xE,right]))
    return nodes,xE,th
def gE(t,a):
    z=np.abs((2*t-1-a)/(1-a)); z=np.maximum(z,1); return np.arccosh(z)
def K(t,a): return np.log(np.abs(t))-np.log((1-a)/4)-gE(t,a)
def build(a,s,**kw):
    t,xE,th=setup(a,s,**kw); n=len(t)-1; d=np.diff(t); 
    # mean of K on the cells
    Kb=np.zeros(n)
    for j in range(n):
        if t[j]<0<t[j+1] or t[j]==0 or t[j+1]==0:
            f=lambda u:u*np.log(np.abs(u))-u if u!=0 else 0
            Il=(f(t[j+1])-f(t[j]))/d[j]; x=(t[j]+t[j+1])/2+d[j]/2*gx; Kb[j]=Il-np.log((1-a)/4)-(gw/2*gE(x,a)).sum()
        else:
            # sqrt-type endpoint: substitute if cell touches a or 1
            x=(t[j]+t[j+1])/2+d[j]/2*gx; w=gw/2
            if abs(t[j]-1)<1e-15: u=(gx+1)/2; x=t[j]+d[j]*u**2; w=gw/2*2*u
            elif abs(t[j+1]-a)<1e-15: u=(gx+1)/2; x=t[j+1]-d[j]*u**2; w=gw/2*2*u
            Kb[j]=(w*K(x,a)).sum()
    iE=[j for j in range(n) if t[j]>=a-1e-15 and t[j+1]<=1+1e-15]; iE=np.array(iE)
    thm=(th[:-1]+th[1:])/2; xm=(1+a)/2+(1-a)/2*np.cos(thm); wm=np.full(len(xm),1/len(xm))
    A=np.log(np.abs((xm[:,None]-t[None,:-1])/(xm[:,None]-t[None,1:])))/d[None,:]      # h'(x_i)=sum A_ij*(S_{j+1}-S_j)
    if a>0 or True:
        A0=np.log(np.abs(t[:-1]/np.where(t[1:]==0,1e-300,t[1:])))/d
        A0=np.where(np.isfinite(A0),A0,0)
        for j in range(n):
            if t[j]==0 or t[j+1]==0: A0[j]=0
    return dict(a=a,s=s,t=t,n=n,d=d,Kb=Kb,iE=iE,xm=xm,wm=wm,A=A,A0=A0)
def evalu(P,dS,rho=None):
    s=P['s']; h=P['A'] @ dS; om=s/2/np.pi+dS[P['iE']]/P['d'][P['iE']]; B=np.pi*om+s/2; q=h*h+B*B
    F0=P['A0'] @ dS; D=P['Kb'] @ dS; c1=(P['wm']*np.log(q)/2).sum(); r=-F0 if rho is None else rho; c=c1-0.5*np.log(r*r+s*s/4)
    g=(P['wm']*h/q) @ P['A']; g[P['iE']]+=P['wm']*B/q*np.pi/P['d'][P['iE']]
    g0=np.zeros(P['n']) if rho is not None else (-F0/(F0*F0+s*s/4))*P['A0']
    return D,c,F0,g+g0,c1
def run(P,rho=1.0,mode='eq',iters=60,seed=None,obj='min',verbose=False):
    n=P['n']; s=P['s']; t=P['t']; d=P['d']; bg=s/2/np.pi
    # start: jump 1 at t=1 region, descent around 0
    rng=np.random.default_rng(seed)
    N=n+1; iv=N+2 # S_0..S_n, c, tau
    G=lil_matrix((n,iv)); 
    for j in range(n): G[j,j]=1; G[j,j+1]=-1           # S_j-S_{j+1} <= bg d_j
    G=csr_matrix(G); hG=bg*d
    up=lil_matrix((2*N,iv)); hu=np.zeros(2*N)
    for j in range(N): up[j,j]=1; up[j,N]=-1; hu[j]=1; up[N+j,j]=-1; up[N+j,N]=1
    up=csr_matrix(up)
    Diff=lil_matrix((n,iv))
    for j in range(n): Diff[j,j]=-1; Diff[j,j+1]=1
    Diff=csr_matrix(Diff)
    def lp(c_lin,c_val,dS0,rad):
        rows=[G,up]; h=[hG,hu]
        r1=csr_matrix(-(P['Kb'][None,:])) @ Diff; r1=r1.tolil(); r1[0,N+1]=1; rows.append(csr_matrix(r1)); h.append([0.0])
        if c_lin is not None:
            r2=csr_matrix(-(c_lin[None,:])) @ Diff; r2=r2.tolil(); r2[0,N+1]=1; rows.append(csr_matrix(r2)); h.append([c_val-c_lin @ dS0])
        if rad is not None:
            rows.append(Diff); h.append(dS0+rad); rows.append(-Diff); h.append(-dS0+rad)
        Aeq=None; beq=None
        if mode=='eq': Aeq=csr_matrix(P['A0'][None,:]) @ Diff; beq=[-rho]
        elif mode=='le': r3=csr_matrix(-(P['A0'][None,:])) @ Diff; rows.append(csr_matrix(r3)); h.append([1.0])   # -F0<=1
        ob=np.zeros(iv); ob[N+1]=-1
        bnds=[(None,None)]*iv; bnds[0]=(0,0)
        r=linprog(ob,A_ub=vstack(rows),b_ub=np.concatenate(h),A_eq=Aeq,b_eq=beq,bounds=bnds,method='highs')
        return r
    r=lp(None,None,None,None)
    if r.status!=0: return None
    dS=np.diff(r.x[:N]); D0=P['Kb'] @ dS
    if seed is not None and seed>0:
        w=rng.random(n); 
    rh=rho if mode=='eq' else None
    D,c,F0,g,c1=evalu(P,dS,rh); best=(min(D,c),D,c,F0,dS.copy()); rad=0.2
    for k in range(iters):
        r=lp(g,c,dS,rad)
        if r.status!=0: rad/=2; continue
        dn=np.diff(r.x[:N]); Dn,cn,Fn,gn,_=evalu(P,dn,rh)
        if min(Dn,cn)>best[0]+1e-9:
            dS=dn; D,c,F0,g=Dn,cn,Fn,gn; best=(min(D,c),D,c,F0,dS.copy()); rad=min(rad*1.5,0.5)
        else: rad/=2.5
        if rad<1e-7: break
    return D0,best
if __name__=="__main__":
    a=float(sys.argv[1]); 
    for s in [float(x) for x in sys.argv[2].split(',')]:
        P=build(a,s); mode=sys.argv[3] if len(sys.argv)>3 else 'eq'
        out=run(P,mode=mode)
        if out is None: print(a,s,'infeasible'); continue
        D0,b=out; l4=np.log(4/(1-a)); print(f"delta={1-a:.3f} s={s:6.3f}  log(4/d)={l4:.4f}  LP D-log4/d={D0-l4:+.4f}  joint min(D,cost)-log4/d={b[0]-l4:+.4f}  (D {b[1]-l4:+.4f}, cost {b[2]-l4:+.4f}, rho {-b[3]:.3f})",flush=True)
