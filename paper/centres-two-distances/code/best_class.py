# Curated by Paata Ivanisvili
# Paper audit 1: the table in Section 7.1 (numerical, not rigorous): height of b for conv({+-e} u {|x|=1, theta<=alpha, |x_e|<=cos psi(theta)}),
# psi an even polynomial of degree 6; checked against the formula (4.3) for constant sin psi = eta.
import numpy as np
from scipy.optimize import minimize
gx,gw=np.polynomial.legendre.leggauss(60); X=(gx+1)/2; Wt=gw/2
def height(d,al,co):
    y=X; p=np.polyval(co[::-1],y*y); dp=sum(2*k*c*y**(2*k-1) for k,c in enumerate(co) if k)/al; th=al*y; w=al*Wt
    if al<=0 or al>=1.5 or p.min()<=.02 or p.max()>=1.55: return -1
    st=np.sin(th)**(d-3); ph=(np.pi/2-p)[:,None]*X[None,:]; cw=(np.pi/2-p)[:,None]*Wt[None,:]          # half range of phi
    A0=2*(np.cos(ph)**(d-2)*cw).sum(1); A1=2*(np.cos(ph)**(d-1)*cw).sum(1)
    S,C=np.sin(p),np.cos(p); g=np.sqrt((1-C)**2*S**2+dp**2*(1-C)**2+S**4)*S**(d-3)
    area=(w*st*(A0+2*g/(d-1))).sum(); mom=(w*st*np.cos(th)*(A1+2*g*S/d)).sum()
    eta=np.sin(np.polyval(co[::-1],1.)); q=np.sqrt(1-eta**2); t=eta*X; f=1-(1-q)*t/eta; a=np.arcsin(eta); u=a+(np.pi/2-a)*X
    I=lambda k:(eta*Wt*t**k*f).sum()+((np.pi/2-a)*Wt*np.sin(u)**k*np.cos(u)**2).sum()
    s=np.sin(al)**(d-3); return (mom+2*s*np.cos(al)*I(d-2))/(area+2*s*I(d-3))
for d,e,ep,ref in ((3,.72,.51,.52573107),(4,.82,.32,.64215114),(5,.87,.23,.71570912),(6,.90,.19,.76517065)):
    h0=height(d,ep,[np.arcsin(e),0,0,0]); best=None
    for tr in range(4):
        x=np.array([ep*(1+.1*tr),np.arcsin(e),0,0,0]); 
        for _ in range(3): r=minimize(lambda z:-height(d,z[0],list(z[1:])),x,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-7,fatol=1e-11,initial_simplex=x+np.vstack([np.zeros(5),np.eye(5)*.05]))); x=r.x
        if best is None or r.fun<best.fun: best=r
    print('d=%d: wedge %.6f (formula %.6f); best in the class %.5f at alpha=%.3f, sin psi(0)=%.3f, sin psi(alpha)=%.3f'%(d,h0,ref,-best.fun,best.x[0],np.sin(best.x[1]),np.sin(best.x[1:].sum())))
