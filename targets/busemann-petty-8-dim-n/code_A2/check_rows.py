# Curated by Paata Ivanisvili
# all fixed rows on bodies of revolution: ellipsoids (solutions) and h = 1 + eps*zonal harmonic (not solutions, s = density of S_K, A = s^{1/(n+1)})
from p8_transport import *
def zonal(n,t,k):
    P0,P1=np.ones_like(t),t; 
    if k==0: return P0
    for j in range(1,k): P0,P1=P1,((2*j+n-2)*t*P1-j*P0)/(j+n-2)
    return P1
def body(n,kind,par,M=400001):
    th=(np.arange(M)+.5)*np.pi/2/M; t=np.cos(th); w=np.sin(th)**(n-2); w/=w.sum()
    if kind=='ell': a,b=par; h=np.sqrt(a*a*t*t+b*b*(1-t*t)); h1=(b*b-a*a)*np.sin(th)*t/h; R1=(a*b)**2/h**3; R2=b*b/h
    else:
        eps,k=par; h=1+eps*zonal(n,t,k); dt=th[1]-th[0]; h1=np.gradient(h,dt,edge_order=2); R1=h+np.gradient(h1,dt,edge_order=2); R2=h+h1*t/np.sin(th)
    s=R1*R2**(n-2); V=(w*s*h).sum(); c=V**(-1/n); h,h1,s=h*c,h1*c,s*c**(n-1); return th,w,h,np.sqrt(h*h+h1*h1),s,min(R1.min(),R2.min())
for n in (6,7,8):
    G,S,fk=Geo(n),Sph(n),FK(n)
    for kind,par in (('ell',(1.15,1.)),('ell',(.8,1.)),('ell',(1.5,1.)),('har',(.02,4)),('har',(-.02,4)),('har',(.008,6))):
        th,w,h,x,s,mr=body(n,kind,par); A=s**(1/(n+1)); J=s*h*x**(-float(n))*w; x0=1.3; W=x**(n+2.); mm=(J*x**(n-1.)).sum(); ee=(w*A).sum(); lh=(J*np.minimum(x,x0)**(n+2.)).sum(); T=(J*np.maximum(W-x0**(n+2),0)).sum()
        q=CellH.__new__(CellH); d=1e-6; q.__dict__.update(n=n,G=G,S=S,fk=fk,l=(lh-d,lh+d),T=(max(T-d,0),T+d),mm=(mm-d,mm+d),ee=(ee-d,ee+d),x0=x0,eps=(.12,.5),hh=(.8,.9,1.,1.1,1.25,1.5),xh=(.8,.95,1.1,1.4,1.8),x1s=(1.42,1.6,1.8),x2s=(1.36,1.5,1.65,1.8,1.95,2.1),ths=(.25,.45,.65),rs=('I','III','II'),ks=[n-1,n,n+2],nu2=1/(n-1),nu4=3/((n-1)*(n+1)))
        q.r,q.R=h.min(),x.max(); R_,b,g=q.rowf(h,x,A); v=np.array([(w*f).sum() for f in R_])-np.array(b); g=np.array(g); fixed=g[:,0]==0
        print('n',n,kind,par,'E J %.6f E_w y %.4f  m %.4f e %.4f lh %.4f T %.4f min radius %.2f | largest violation of the %d rows without S1: %.2e'%(J.sum(),(J*(x*x/h/h-1)).sum(),mm,ee,lh,T,mr,fixed.sum(),v[fixed].max()),'at',[int(i) for i in np.where(v*fixed>1e-4)[0]][:8])
