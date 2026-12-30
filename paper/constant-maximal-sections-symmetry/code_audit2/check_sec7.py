# Curated by Paata Ivanisvili. Independent check of Section 7 (SO(3)): identities, ODEs, elliptic formulas, Monte Carlo.
import sympy as sp, numpy as np, mpmath as mp
la,s,c=sp.symbols('la s c'); r6=sp.sqrt(6)
p=la**3-la/2+s/(3*r6); dp=sp.diff(p,la)
Q1=(r6*la**2+s*la-r6/3)/c; Q2=(r6*s*la**2+la-r6*s/3)/c
e1=-c/(2*r6)-((s-r6*la)/(2*c)*p+sp.diff(Q1,la)*p-Q1*dp/2)
e2=-c*la/2-((1-r6*s*la)/(2*c)*p+sp.diff(Q2,la)*p-Q2*dp/2)
sub=lambda e: sp.simplify(sp.expand(sp.numer(sp.together(e))).subs(c**2,1-s**2).expand())
print('identities:',sub(e1),sub(e2))
mp.mp.dps=30
def ell(th):
    k2=mp.sin(mp.pi/6+th)/mp.cos(th); return 2*mp.ellipk(k2)*mp.ellipk(1-k2)/(mp.pi**2*mp.cos(th))
def IJ(th):
    x=[mp.cos(th)/mp.sqrt(2)-mp.sin(th)/mp.sqrt(6),2*mp.sin(th)/mp.sqrt(6),-mp.cos(th)/mp.sqrt(2)-mp.sin(th)/mp.sqrt(6)]
    f=lambda a,b,o,n: mp.quad(lambda ph:(lambda l:2*l**n/mp.sqrt(abs(l-o)))(a+(b-a)*mp.sin(ph)**2),[0,mp.pi/2])
    return f(x[1],x[0],x[2],0),mp.sqrt(6)*f(x[1],x[0],x[2],1),f(x[2],x[1],x[0],0),mp.sqrt(6)*f(x[2],x[1],x[0],1)
def fun(th):
    Ip,Jp,Im,Jm=IJ(th); C0=mp.sqrt(2)/(2*mp.pi**2)
    return C0*Ip*Im,-C0*(Jp*Im+Ip*Jm)/2,C0*(Ip*Im-Jp*Jm)/3,C0*(Ip*Im+Jp*Jm)/2,Jp*Im-Ip*Jm
for th in (mp.mpf('0.1'),mp.mpf('-0.31'),mp.mpf('0.45')):
    A,Ps,mu,Xi,L=fun(th); d=lambda i,n=1: mp.diff(lambda t:fun(t)[i],th,n)
    S,Cc=mp.sin(3*th),mp.cos(3*th); h=lambda t:fun(t)[3]-fun(t)[2]/2
    res=[A-ell(th),L-2*mp.pi*mp.sqrt(6),3*A*mu-A**2+Ps**2-3/mp.pi**2,d(0)-(S*A+Ps)/Cc,d(1)+3*mu/(2*Cc),d(2)-(mp.mpf(2)/3*d(0)-S/Cc*mu),h(th)-(A-2*mu),mp.diff(h,th,2)+h(th)-9*mu/(2*Cc**2)]
    print('theta',mp.nstr(th,3),'max residual',mp.nstr(max(abs(t) for t in res),3))
# Monte Carlo: E|X_0| and the finite difference of E[1_{X>tau}] in tau and eps
rng=np.random.default_rng(7); n=4*10**6
z=rng.normal(size=(n,4)); z/=np.linalg.norm(z,axis=1)[:,None]; a,b,cc,dd=z.T
R=np.empty((n,3,3)); R[:,0]=np.stack([1-2*(cc*cc+dd*dd),2*(b*cc-a*dd),2*(b*dd+a*cc)],1); R[:,1]=np.stack([2*(b*cc+a*dd),1-2*(b*b+dd*dd),2*(cc*dd-a*b)],1); R[:,2]=np.stack([2*(b*dd-a*cc),2*(cc*dd+a*b),1-2*(b*b+cc*cc)],1)
dg=lambda t: np.array([np.cos(t)/2**.5-np.sin(t)/6**.5,2*np.sin(t)/6**.5,-np.cos(t)/2**.5-np.sin(t)/6**.5])
th=0.3; q=dg(0); q1=np.array([-1,2,-1])/6**.5; xx=dg(th); R2=R*R
X0=np.einsum('i,nij,j->n',xx,R2,q); X1=np.einsum('i,nij,j->n',xx,R2,q1)
A,Ps,mu,Xi,L=[float(t) for t in fun(mp.mpf('0.3'))]; w=0.02; near=np.abs(X0)<w
print('MC mu',np.abs(X0).mean(),mu,' A',near.mean()/(2*w),A,' Psi',(X1*near).mean()/(2*w),Ps,' Xi',(X1**2*near).mean()/(2*w),Xi)
