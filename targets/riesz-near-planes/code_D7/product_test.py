# Curated by Paata Ivanisvili
# The auditor's product: nu=nu_1^m, nu_1=H^2 on (JxJx0) u (0xJxJ), J={a<=|x|<=b}, b exp(-b^2/2)=a exp(-a^2/2). s=2m, d=4m.
# (1) Gaussian case: sign of the trace at (0,1) (independent check of the audit).  (2) density A_delta: where is its maximum? (By Hoelder it is attained at
# points z=(w,...,w), w in R^4.)  sign of I(nu;X_delta) at the maximum (0,t*). Units: a 2-plane has density 1.
import numpy as np, sys
from scipy.special import erf
from scipy.optimize import brentq
a=float(sys.argv[1]) if len(sys.argv)>1 else 0.3
f=lambda u:u*np.exp(-u*u/2); b=brentq(lambda u:f(u)-f(a),1,9); sq=np.sqrt
gx,gw=np.polynomial.legendre.leggauss(24); ed=a+(b-a)*(1-np.cos(np.pi*np.linspace(0,1,41)))/2
X=np.concatenate([(ed[i+1]-ed[i])/2*gx+(ed[i+1]+ed[i])/2 for i in range(40)]); W=np.concatenate([(ed[i+1]-ed[i])/2*gw for i in range(40)])
P=lambda lo,hi,m,t:.5*(erf((hi-m)/sq(2*t))-erf((lo-m)/sq(2*t)))                       # P(m+sqrt t N in [lo,hi])
G=lambda z,t:P(a,b,z,t)+P(-b,-a,z,t); E=lambda z,t:np.exp(-z*z/2/t)
def T1(w,t): return G(w[0],t)*G(w[1],t)*E(w[2],t)*E(w[3],t)+E(w[0],t)*E(w[1],t)*G(w[2],t)*G(w[3],t)   # Theta_1(w,t)
def ZN(t,tau):              # (t tau)^{-1}/(2 pi)^2 * (Z, N) for one factor; t scalar, tau array
    w=2*W*np.exp(-X*X/2/t)/sq(2*np.pi*t); T=tau[:,None]; ph=lambda u:np.exp(-u*u/2/T)/sq(2*np.pi*T)
    inn=P(a,b,X[None],T)+P(-b,-a,X[None],T); mom=T*(ph(b-X)-ph(a-X)+ph(a+X)-ph(b+X))     # int (x-y) p_tau(x-y) dy over J
    A=inn @ w; A1=mom @ (w*X); b2=2*(P(a,b,0,tau)); e=np.exp(-X[None]**2/2/T); B=(e @ w)*b2; B1=(e @ (w*X*X))*b2
    return 2*(A*A+B*B),4*(A*A1+B*B1)
ltau=np.linspace(-34,14,1201); tau=np.exp(ltau); h=ltau[1]-ltau[0]
def Ical(t,m): Z,N=ZN(t,tau); g=m*N*Z**(m-1)*tau**(-.5)*h; return g.sum()/sq(t),np.abs(g).sum()/sq(t)
if __name__=="__main__":
    print("a %.3f b %.5f Theta_1(0,1)=%.6f"%(a,b,T1((0,0,0,0),1.)))
    for m in (5,10,15,20,40): print("  Gaussian trace, m=%d (s=%d,d=%d): I/|I| = %.5f"%((m,2*m,4*m)+(lambda q:(q[0]/q[1],))(Ical(1.,m))))
    lt=np.linspace(-7,4,561); ts=np.exp(lt); dl=lt[1]-lt[0]; r=np.linspace(0,b+.3,14); cand=[(0,0,0,0)]+[(x,y,0,0) for x in r for y in r if x<=y]+[(x,y,z,z) for x in r[:7] for y in r[:7] for z in r[1:7]]
    TT=np.array([T1(c,ts) for c in cand])
    for m in (15,20,30,40,60,100,200):
        for de in (.55,.7,.8,.9,.97):
            V=TT**m; w=de*np.exp(de*lt)*dl; A=np.cumsum(V*w,1)-V*w/2+V[:,:1]*np.exp(de*lt[0]); A*=np.exp(-de*lt); i=np.unravel_index(A.argmax(),A.shape); j=A[0].argmax()
            I=[Ical(ts[q],m) for q in range(max(0,j-160),j+1,4)]; q=np.arange(max(0,j-160),j+1,4); wt=np.exp(de*(lt[q]-lt[j])); num=sum(wt*[x[0] for x in I]); den=sum(wt*[x[1] for x in I])
            print("  m %d delta %.2f: A(0,t*)=%.4f t*=%.3f; largest A %.4f at w=%s t=%.4f; I(X_delta)/|I|=%.5f"%(m,de,A[0,j],ts[j],A[i],np.round(cand[i[0]],2).tolist(),ts[i[1]],num/den),flush=True)
