# Curated by Paata Ivanisvili
# Test of Section 3 (evidence only), d = 4: f from beta, relation (3.3) between h_+ and h_-, and the derivative of N_eps against formula (3.4).
import sys; s=open('exact_solution.py').read(); pre,loop=s.split("Sg=np.linspace(Sa,Sd,260)"); exec(pre)
eps=.01; g=-start(); kap=4*np.pi/3; bet=lambda t: 1e-3*step((t-.4)/.15)*(1-step((t-.6)/.15)); xs=x; B=CubicSpline(xs,bet(xs)); K=Body(4,eps,g); (X1,P1,R1),(X2,P2,R2)=K.half
L=P1(x)**2*(B(x)-x*B.derivative()(x)); xx=np.maximum(x,.05); f=-L/xx-CubicSpline(x,L/xx**2).antiderivative()(x); print("max f",np.abs(f).max(),"max f'",np.abs(CubicSpline(x,f).derivative()(x)).max(),"f at .1,.5,.7,.9",f[[240,1200,1680,2160]])
lam=1e-2; Kp=Body(4,eps,g+lam*f); Km=Body(4,eps,g-lam*f)
def hh(K,i): XS,P,R=K.half[i]; return x*XS(x)+(1-x*x)*P(x)                       # h = xi X+sqrt(1-xi^2) r (even combination)
dp=(hh(Kp,0)-hh(Km,0))/(2*lam*eps); dm=(hh(Kp,1)-hh(Km,1))/(2*lam*eps); print("h_+ dot/eps - beta:",np.abs(dp-B(x)).max(),"  h_- dot/eps + beta:",np.abs(dm+B(x)).max(),np.abs(B(x)).max())
w=(P1(x)/P2(x))**2; q1=P1(x)*R1(x); q2=P2(x)*R2(x); J=x*CubicSpline(x,CubicSpline(x,w).derivative()(x)*B(x)/np.maximum(x,.01)).antiderivative()(x); F1=CubicSpline(x,q1*B(x)).antiderivative(); F2=CubicSpline(x,q2*(w*B(x)-J)).antiderivative()
for S in (.5,.6,.7,.8):
    v,T=Mt(K,S); e1,e2=ends(K,S,T); act=-(Mt(Kp,S)[0]-Mt(Km,S)[0])/(2*lam)*2/(4*np.pi*eps**2); print("S=%.1f: derivative of N: %.6f, from (3.4): %.6f"%(S,act,(F1(e1)-F2(e2))/(-eps*S)))
