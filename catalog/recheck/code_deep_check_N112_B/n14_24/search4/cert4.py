# Curated by Paata Ivanisvili
# conversion of the output of sdp11.solve11 into unscaled numbers, text format 4, and an independent floating-point evaluation
import sys; sys.path.insert(0,"/tmp/work112B/n14")
import numpy as np
from sdp6 import tri,lowf,multipliers,gegen
from sl import region,slines,slant_cell,Ival
from geo import a0,L0
from region import En,Sn
LOC=['eta','lam','gam','mu','beta','b4','zc','yu','yl']
def lamk(n,k,l):
    i=l//2
    if i>k: return 0.0
    p=1.0
    for q in range(i): p*=(2*k-2*q)/(n+2*k+2*q)
    return p
def from_prob4(P,cell):
    B=P.B; k=len(P.ex); p=len(P.vn); v=P.v; nm=P.names; sc=P.sc; vs=np.array(P.vs,float); n=B.n; m=n-1; nT=len(P.dk); ke=k-nT; R5=B.R**5; D=dict(n=n,cell=[float(q) for q in cell],c0=float(B.c0),c1=float(B.c1),r=float(B.r),R=float(B.R),lg=float(B.lg),hg=float(B.hg),hs=float(B.hs2),q0=float(1/P.F0),q1=float(1/np.sqrt(P.F0)),ex=[int(a) for a in P.ex],cen=[float(q) for q in P.cen])
    T0=np.zeros((k,k)); T1=np.zeros((k,k))
    for q,(i,j) in enumerate(tri(k)): T0[i,j]=T0[j,i]=v[nm['T0'][q]]/(sc[i]*sc[j]); T1[i,j]=T1[j,i]=v[nm['T1'][q]]
    e0=max(float(P.eps),0.0); T0=T0+5e-4*min(e0,.02)*np.diag(1/np.array(sc)**2); T1=T1+(5e-5*min(e0,.02)+max(0.0,1e-8-float(np.linalg.eigvalsh(T1)[0])))*np.eye(k); T1=T1/np.outer(sc,sc)/(m*m); T1=.5*(T1+T1.T)
    QQ=np.zeros((p,p))
    for q,(i,j) in enumerate(tri(p)): QQ[i,j]=QQ[j,i]=v[nm['QQ'][q]]/(vs[i]*vs[j])
    SG=v[nm['SG']]/sc[:,None]/vs[None,:]; SG[1,2]=0.0; lin=np.array(v[nm['lin']],float).copy(); lin[1:]/=vs[:,None]
    D.update(T0=T0,T1=T1,QQ=QQ,SG=SG,lin=lin,N=float(v[nm['N']]/(vs[0]*P.s_t)),gY=np.array(v[nm['gYc']])/(sc[1]*vs[2]),om=max(float(v[nm['om']]),0.0),kg=max(float(v[nm['kg']]),0.0)/sc[1]**2)
    # moments: k0_i>=c_i(m3_i a+m5_i b), (m3_1-m3_0)a+(m5_1-m5_0)b>=0 on the region {(A/c,E g/c)}
    C1,C2,r1,r2=cell; q,a,g=region(n,C1,C2,r1,r2,N=400); pts=[(x,r*r*y) for r in (r1,r2) for x,y in zip(a,g)]; m3,m5,k0=[np.array(v[nm[a_]],float).copy() for a_ in ('m3','m5','k0')]; sz=1+abs(m3).max()+abs(m5).max()
    viol=max(-(m3[1]-m3[0])-(m5[1]-m5[0])*(q_[1]/q_[0]) for q_ in pts)
    if viol>-1e-8*sz: m3[1]+=max(viol,0)+1e-8*sz
    for i,c_ in enumerate((D['c0'],D['c1'])): k0[i]=max(c_*(m3[i]*a_+m5[i]*b_) for a_,b_ in pts)+1e-7*(abs(m3[i])+abs(m5[i])+1e-9)
    D.update(m3=m3,m5=m5,k0=k0)
    if 'lw' in nm and P.names.get('lw') is not None:
        w=np.array(v[nm['lw']],float); w[0]=max(w[0],0); w[2]=max(w[2],0); D['pYY']=w[0]/(vs[2]**2*R5); D['pY1']=w[1]/(vs[2]*R5); D['p11']=w[2]/R5
        if D['pYY']*D['p11']<D['pY1']**2*(1+1e-12): D['p11']=D['pY1']**2/D['pYY']*(1+1e-11) if D['pYY']>0 else 0.0; D['pY1']=D['pY1'] if D['pYY']>0 else 0.0
    else: D['pYY']=D['pY1']=D['p11']=0.0
    b1,b2=B.VP[:,1].min(),B.VP[:,1].max(); e_=(n-1)/(n+2); t_=.5*(D['c0']+D['c1'])*b2; be=e_*t_**(e_-1); ga=t_**e_-be*t_; g1_,g2_=D['r']**(n+2),D['R']**(n+2); al=(g2_**e_-g1_**e_)/(g2_-g1_); de=g1_**e_-al*g1_; h_=(n+2)/2; z=1e-10; D['tj']=float(t_); D['yb']=[h_*(ga-1)+z,h_*be*b2*(1+z),h_*(de-1)-z,h_*al*b1*(1-z)]
    D['px']=[int(a) for a in P.px]; D['psi']=np.array(v[nm['psi']])/np.array(P.psc); D['psi0']=-float(sum(D['psi'])); D['pb']=[int(a) for a in P.pb]; D['bb']=np.array(v[nm['bb']],float).copy(); D['y0']=np.array(v[nm['y0']],float).copy(); xf=np.linspace(P.xg[0],P.xg[-1],3000)
    for a in ('bb','y0'):
        mn=sum(q*xf**(-e*1.0) for e,q in zip(D['pb'],D[a])).min(); amp=np.abs(D[a]).max()
        if mn<1e-7*amp: D[a][D['pb'].index(0)]+=max(0.0,-mn)+1e-7*amp
    G=len(P.xg); D['xg']=np.array(P.xg); D['xiz']=[float(q) for q in P.xz]; D['xif']=[float(q) for q in P.xf]; pos=lambda a: np.maximum(v[nm[a]],0) if a in nm else np.zeros(G)
    D['loc']={a:pos(a) for a in LOC}; D['u']=[pos(('u',j)) for j in range(len(P.xz))]; D['l']=[pos(('l',j)) for j in range(len(P.xz))]; D['fl']=[pos(('fl',j)) for j in range(len(P.xf))]
    D['dk']=list(P.dk); D['dl']=[np.array(P.dlines[i],float) for i in range(nT)]; D['W']=[]; D['T']=[]
    f=xf**(-m*1.0); w1=1+f+D['q0']*f*f
    for i in range(nT):
        cD=P.cen[ke+i]; w=np.array(v[nm['WW']][i],float)/cD; w[1:]/=sc; T=[pos(('T',i,j))/cD for j in range(len(P.dlines[i]))]
        # raise the first tau slightly where sum tau - W >=0 is violated between the nodes
        W=w[0]+sum(w[a+1]*(xf**(-e*1.0)-ce) for a,(e,ce) in enumerate(zip(D['ex'],D['cen']))); s=w1*sum(np.interp(xf,D['xg'],t) for t in T)-W; d=max(0.0,float((-s/w1).max())); T[0]=T[0]+d*1.01+1e-9*max(1e-12,np.abs(W/w1).max()); D['W'].append(w); D['T'].append(T)
    return D
def evalM4(D,x):
    n=D['n']; m=n-1; r,R,c0,c1=D['r'],D['R'],D['c0'],D['c1']; x=np.asarray(x,float); ex=D['ex']; k=len(ex); f=x**(-m*1.0); F=np.array([x**(-a*1.0) for a in ex]); g=F-np.array(D['cen'])[:,None]; dg=np.array([-a*x**(-a-1.0) for a in ex]); S=n-3+2*(R*x)**2; w1=1+f+D['q0']*f*f; wl=1+f; we=1+x**(-float((n-1)//2))+D['q1']*f; gg=x**(-(n+2.0)); y4=x**(-(n+4.0)); qz=(R*x)**2-1
    J=np.minimum(R,r*r*x+np.sqrt(np.maximum(0,(R*R-r*r)*(1-(r*x)**2)))); bm=c0/J; xg=D['xg']; ip=lambda a: np.interp(x,xg,a); wt=dict(eta=we,lam=w1,gam=w1,mu=w1,beta=wl/S,b4=wl/m,zc=w1,yu=wl,yl=wl); L={a:ip(D['loc'][a])*wt[a] for a in LOC}
    psi=D['psi0']+sum(q*x**(-a*1.0) for a,q in zip(D['px'],D['psi'])); dpsi=sum(-a*q*x**(-a-1.0) for a,q in zip(D['px'],D['psi'])); b=sum(q*x**(-a*1.0) for a,q in zip(D['pb'],D['bb'])); db=sum(-a*q*x**(-a-1.0) for a,q in zip(D['pb'],D['bb'])); y=sum(q*x**(-a*1.0) for a,q in zip(D['pb'],D['y0'])); dy=sum(-a*q*x**(-a-1.0) for a,q in zip(D['pb'],D['y0']))
    T1y=np.einsum('ia,ij,ja->a',dg,D['T1'],dg); H=np.zeros_like(x); Ne=D['N']+L['zc']-2*L['b4']
    for c in (c0,c1):
        for z in (bm,c*x): H=np.maximum(H,T1y-(db*(c*x-z)+c*b+dy)+(dpsi+b+c*L['eta'])**2/(4*Ne))
    p=D['QQ'].shape[0]; out=np.zeros((2,len(x),p+1,p+1)); dgv=max(D['hg']-D['cen'][1],D['cen'][1]-D['lg'],0); nT=len(D['dk']); ke=k-nT; kap=(n+1)/(n+3)*(n+8)/(n+2)*D['hs']; nz=len(D['xiz'])
    for i,c in enumerate((c0,c1)):
        w0=c*x-1; ob=1-bm; M=np.zeros((len(x),p+1,p+1)); A=np.repeat(D['QQ'][None],len(x),axis=0); A[:,0,0]+=L['eta']-L['gam']+m*L['b4']+L['zc']*qz; A[:,0,1]+=-(D['N']+L['b4'])/2; A[:,1,0]=A[:,0,1]; A[:,2,2]-=D['om']*gg+D['pYY']*y4; M[:,1:,1:]=A
        z0=np.einsum('ia,ij,ja->a',g,D['T0'],g)+D['lin'][0,i]*(f-1)-D['m3'][i]*x**(-n*1.0)-D['m5'][i]*gg+D['k0'][i]+D['kg']*dgv**2+m*x*(b*w0+y)-L['eta']*w0+H*(r**-2-x*x)+L['lam']*w0+L['gam']*ob*w0+L['mu']*(1-c/J)+L['beta']*S+m*L['b4']+L['zc']*qz+D['p11']*(kap*gg-y4)+L['yu']*(D['yb'][0]+D['yb'][1]*c)-L['yl']*(D['yb'][2]+D['yb'][3]*c)
        e=np.array([D['SG'][:,j] @ g+D['lin'][j+1,i]/2 for j in range(p)]); e[0]+=.5*(L['gam']*(w0-ob)-m*x*b-L['eta']*(c*x-2)-L['lam']+L['mu']+L['beta']*S)+m*L['b4']+L['zc']*qz; e[1]+=.5*(psi-L['beta']-L['b4']); e[2]+=D['gY'][i]*g[1]-D['pY1']*y4+.5*(L['yl']-L['yu'])
        for j,xi in enumerate(D['xiz']): u_,l_=ip(D['u'][j])*wl,ip(D['l'][j])*wl; z0+=u_*(c*x/xi-1)+l_*(1-c/R); e[3+j]+=.5*(l_-u_)
        for j,xi in enumerate(D['xif']): t_=ip(D['fl'][j])*wl; z0+=t_*(1-lowf(x,r,np.arccos(xi),m)); e[3+nz+j]+=.5*t_
        for q in range(nT):
            iD=ke+q; w=D['W'][q]; z0-=w[0]*F[iD]+D['cen'][iD]*sum(w[a+1]*g[a] for a in range(1,k))
            for (a_,b_),t_ in zip(D['dl'][q],D['T'][q]): t_=ip(t_)*w1; z0+=t_*(a_*c+b_); e[0]+=.5*b_*t_
        M[:,0,0]=z0; M[:,0,1:]=e.T; M[:,1:,0]=e.T; out[i]=-M
    aux=np.minimum(Ne/D['N'],1.0)
    for q in range(nT): w=D['W'][q]; W=w[0]+sum(w[a+1]*g[a] for a in range(k)); s=w1*sum(ip(t) for t in D['T'][q])-W; aux=np.minimum(aux,np.where(s>=0,1.0,-1.0))
    return out,w1,aux
def margins4(D,x):
    out,w1,aux=evalM4(D,x); res=np.where(aux>0,np.inf,-1.0)
    for i in (0,1):
        M=out[i]; A=M[:,1:,1:]; e=M[:,0,1:]; dA=np.sqrt(np.maximum(np.einsum('aii->ai',A),1e-300)); As=A/dA[:,:,None]/dA[:,None,:]; es=e/dA; ev=np.linalg.eigvalsh(As)[:,0]; sol=np.linalg.solve(As,es[...,None])[...,0]; sch=M[:,0,0]-(es*sol).sum(axis=1); res=np.minimum(res,np.where((ev>0)&(np.einsum('aii->ai',A).min(axis=1)>0),sch/w1,-1.0+np.minimum(ev,0)))
    return res
def matS(D,l,mu):
    n=D['n']; m=n-1; k=len(D['ex']); r,la=mu[l]; ml=np.array([r,-la*r,1.0 if l==2 else 0.0]+[r*gegen(n,l,xi) for xi in D['xiz']]+[gegen(n,l,xi) for xi in D['xif']]); M=(D['T0']+la*D['T1']).copy(); nT=len(D['dk']); ke=k-nT
    for j in range(len(ml)): M[:,0]+=D['SG'][:,j]*ml[j]; M[0,:]+=D['SG'][:,j]*ml[j]
    M[0,0]+=ml @ D['QQ'] @ ml
    for q in range(nT):
        lk=lamk(n,D['dk'][q],l); iD=ke+q
        if lk>0: M[:,iD]+=.5*lk*D['W'][q][1:]; M[iD,:]+=.5*lk*D['W'][q][1:]
    if l==2: M[0,0]-=D['om']*D['hg']*(n+2)/2+4*(n+1)/(n+3)*D['hs']*D['hg']*D['pYY']; idx=[i for i in range(k) if i!=1]; M=M[np.ix_(idx,idx)]
    return M
def mat0(D):
    k=len(D['ex']); nT=len(D['dk']); ke=k-nT; M=D['T0'].copy(); M[1,1]+=D['kg']
    for q in range(nT): M[:,ke+q]+=.5*D['W'][q][1:]; M[ke+q,:]+=.5*D['W'][q][1:]
    return M[1:,1:]
def spectral4(D):
    mu=multipliers(D['n']); worst=(9,None)
    for l in [0]+list(range(2,82,2))+[90,100,120,150,200,300,400,600]:
        M=mat0(D) if l==0 else matS(D,l,mu); d=np.diag(M)
        if (d<=0).any(): return (-1.0,l)
        w=np.linalg.eigvalsh(M/np.sqrt(np.outer(d,d)))[0]
        if w<worst[0]: worst=(w,l)
    return worst
def text4(D):
    f=lambda a:' '.join(repr(float(q)) for q in np.ravel(a)); I_=lambda a:' '.join(str(int(q)) for q in a); k=len(D['ex']); p=D['QQ'].shape[0]; G=len(D['xg'])-1
    L=["4 %d %d %d %d %d %d %d %d %d"%(D['n'],k,p,len(D['xiz']),len(D['xif']),G,len(D['px']),len(D['pb']),len(D['dk'])),f(D['cell']),f([D['c0'],D['c1'],D['r'],D['R'],D['lg'],D['hg'],D['hs'],D['q0'],D['q1']]),I_(D['ex']),f(D['cen']),f(D['T0']),f(D['T1']),f(D['SG']),f(D['QQ']),f(D['lin']),f(D['m3']),f(D['m5']),f(D['k0']),f([D['N'],D['gY'][0],D['gY'][1],D['om'],D['kg'],D['pYY'],D['pY1'],D['p11'],D['tj']]+list(D['yb'])),I_(D['px']),f(D['psi0']),f(D['psi']),I_(D['pb']),f(D['bb']),f(D['y0']),f(D['xiz']),f(D['xif']),f(D['xg'])]
    s_=(lambda a:' '.join('%.10g'%float(q) for q in np.ravel(a))) if D.get('_short') else f      # nodal values: 10 digits are enough (older certificates keep their original text)
    L+=[s_(D['loc'][a]) for a in LOC]+[s_(q) for q in D['u']]+[s_(q) for q in D['l']]+[s_(q) for q in D['fl']]
    for q in range(len(D['dk'])): L+=["%d %d"%(D['dk'][q],len(D['dl'][q])),f(D['dl'][q]),f(D['W'][q])]+[s_(t) for t in D['T'][q]]
    return '\n'.join(L)+'\n'
