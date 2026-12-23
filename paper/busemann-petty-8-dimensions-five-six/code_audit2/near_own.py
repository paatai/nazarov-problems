# Curated by Paata Ivanisvili
# Proposition 6.3 (bodies close to the ball), own evaluation of F from the text; the numbers of (6.3) by primal linear programs
import json
from lpcore import *
from scipy.integrate import quad
from scipy.special import jn_zeros, jv
from scipy.optimize import brentq
R5=json.load(open('../code/p8_n5_certificates.json'))[0]['region']; R6=json.load(open('../code/region_n6.json'))['region']
for n,l1,r in ((5,1.01,R5),(6,1.003,R6)):
    D=Dim(n); x0=r['x0']; P=CellLP(D,1.,l1,1.,sqrt(l1),breaks=[x0,1.0],G=4001); x,y,Q=P.x,P.y,P.Q; r1=P.r0
    f=(lambda x: sqrt(r1)*(2/3*(x+r1)**1.5-2*r1*(x+r1)**.5)) if n==5 else (lambda x: sqrt(r1)*(np.sqrt(x*(x+r1))*(x/2-3*r1/4)+3*r1**2/4*np.log((np.sqrt(x)+np.sqrt(x+r1))/sqrt(r1))))
    om=lambda x:f(x)-f(1.0); w=om(x); xm=np.minimum(x,x0); hat=lambda g: g(xm); yh,Qh,wh=xm**(n-1)-1,xm**(n+2)-1,om(xm); yt,Qt,wt=y-yh,Q-Qh,w-wh
    C,(g1,g2),e1,e2,c,cp=r['C'],r['g'],r['s'],r['sj'],r['c'],r['cq']
    N1=P.maxE(x**n); b=P.maxE(-w); BQ=P.maxE(Qt); By=P.maxE(yt); Bs=P.maxE((x>x0)*1.); T1=C*P.maxE(D.nu4**2*y*y+(D.nu2**2-D.nu4**2)*(y-cp*Q)**2)
    j=3.8317059702 if n==5 else brentq(lambda t: np.tan(t)-t,4.4,4.6); be=D.capr(Bs); Lam=j*j/be**2-(n-1)*(n-2)/6
    Jn=quad(lambda t:np.sin(t)**(n-2),0,pi)[0]; Jm=quad(lambda t:np.sin(t)**(n-3),0,pi)[0]; m=P.R0**(n-1)-x0**(n-1)
    kap=min(Jn/Jm*(By/sin0+2*m/Jn*quad(lambda t:(1/np.sin(t)-1/sin0)*np.sin(t)**(n-2),0,b0)[0]) for b0 in np.linspace(.02,1.5,150) for sin0 in [np.sin(b0)])
    d=sqrt(r1/(r1+1))/(n-1); b1=b+d*By; L=(n-1)/n*log(N1)+T1; th=L/(exp:=math.exp(L)-1) if L>0 else 1
    Ew=(1+e1)*(wh-c*Qh)**2+(1+1/e1)*c*c*D.d2*BQ*Qt; Ey=(1+e1)*(yh-cp*Qh)**2+(1+1/e1)*cp*cp*D.d2*BQ*Qt; gam=lambda t: g1*np.maximum(t-1,0)**2/(1+g2*np.maximum(t-1,0))
    F=th*(4*(n+2)*(wh**2-b1*(d*y-wh))-(2*n+8)*Ew+Lam*wt**2)-C*((1+e2)*(D.nu4**2*yh**2+(D.nu2**2-D.nu4**2)*Ey)+(1+1/e2)*kap*yt)+gam(x/P.sb)-((n-1)*(x**n-1)-n*(x**(n-1)-1))/n
    q=np.abs(x-1)>2e-3; rat=(F/(x-1)**2)[q]; print('n=%d J=[%.4f,%.4f] N1 %.6f b %.6f BQ %.5f By %.6f Bs %.6f Lambda %.1f kappa %.5f theta %.5f: min F/(x-1)^2 = %.4f at x=%.3f (needed 0.25); min(d y-omega_hat)=%.1e'%(n,P.r0,P.R0,N1,b,BQ,By,Bs,Lam,kap,th,rat.min(),x[q][rat.argmin()],(d*y-wh).min()))
    # (6.2)
    v=np.linspace(D.Y/P.smax,D.M,4001); v=np.unique(np.r_[v,np.linspace(.97,1.03,2001)]); X=np.unique(np.r_[np.linspace(P.r0/P.sb,P.R0,2500),1+np.linspace(-.03,.03,1201)]); hh=sqrt(1/(n+2))*D.chistar(v*(1+1e-9))/P.sb; V,XX=np.meshgrid(v,X); lhs=V**(n+1)*(1-XX)+(1-XX**-n)/n; rhs=C*(V-1)**2-gam(XX); ok=XX>=hh[None,:]; print('   (6.2): min of right minus left on the grid %.2e'%((rhs-lhs)[ok].min()))
