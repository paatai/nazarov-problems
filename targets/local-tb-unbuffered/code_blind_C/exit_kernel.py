# Discretized check of the exit kernel (K3) and of the absorbing kernel (K4) on two balls B, B' (1-D grid, 4 sub-balls each).
import numpy as np
rng=np.random.default_rng(1); n=200; h=1/n                       # grid cells of B u B' (first half B, second half B')
x=(np.arange(2*n)+.5)*h
def sub(ball,j): lo=ball+(j-.5)/4*.9+.02; return lo,lo+.15        # four disjoint sub-intervals in ball [ball, ball+1)
def ind(ball,j): a,b=sub(ball,j); return ((x>a)&(x<b)).astype(float)
def bump(ball,j): a,b=sub(ball,j); t=(x-(a+b)/2)/((b-a)/2); return np.where(abs(t)<1,(1-t*t)**2,0.)
I=lambda f:f.sum()*h
Phi=1.; worst=0
for trial in range(200):
    E,Ep=np.exp(rng.uniform(0,6,2)); g,a=rng.normal(size=2)*np.exp(rng.uniform(-8,8,2)); t=abs(g)+abs(a); gh,ah=g/t,a/t
    e1=lambda b,E:E*(ind(b,1)-ind(b,2)); e2=lambda b,E:E*(ind(b,3)-ind(b,4)); v=lambda b,E:Phi*bump(b,1)/(E*I(bump(b,1)))
    f1,f2=e1(0,E)+e1(1,E),e2(0,E)+e2(1,E); f3=gh*e1(0,E)+ah*e2(0,E); F1,F2=e1(0,Ep)+e1(1,Ep),e2(0,Ep)+e2(1,Ep); F3=gh*e1(0,Ep)+ah*e2(0,Ep)
    b2=-v(0,Ep)+v(1,Ep); b3=-ah*v(0,Ep)+ah*v(1,Ep)-gh*Phi*bump(1,3)/(Ep*I(bump(1,3)))
    B2=-v(0,E)+v(1,E); B3=-ah*v(0,E)+ah*v(1,E)-gh*Phi*bump(1,3)/(E*I(bump(1,3)))
    p1=lambda b,E:bump(b,1)/(E*I(bump(b,1))); p2=lambda b,E:bump(b,3)/(E*I(bump(b,3)))
    X,Y=(1/gh,0) if abs(gh)>=.5 else (0,1/ah)
    psi=[p1(1,E),p2(1,E),X*(p1(0,E)-p1(1,E))+Y*(p2(0,E)-p2(1,E))]; PSI=[p1(1,Ep),p2(1,Ep),X*(p1(0,Ep)-p1(1,Ep))+Y*(p2(0,Ep)-p2(1,Ep))]
    beta=[0*x,b2,b3]; BETA=[0*x,B2,B3]; f=[f1,f2,f3]; F=[F1,F2,F3]
    G=np.array([[I(beta[i]*F[j]) for j in range(3)] for i in range(3)]); G2=np.array([[I(f[i]*BETA[j]) for j in range(3)] for i in range(3)])
    K=sum(np.outer(beta[i],psi[i]) for i in range(3))+sum(np.outer(PSI[j],BETA[j]) for j in range(3))-sum(G[i,j]*np.outer(PSI[j],psi[i]) for i in range(3) for j in range(3))
    errs=[abs(G-G2).max()/(1+abs(G).max())]
    for i in range(3): errs+= [abs(K@f[i]*h-beta[i]).max()/(1+abs(beta[i]).max()), abs(K.T@F[i]*h-BETA[i]).max()/(1+abs(BETA[i]).max())]
    # the cut function of Q itself, the full function of a larger cube with other coefficients
    c=rng.normal(size=2); full=c[0]*f1+c[1]*f2; errs.append(abs(K@full*h-c[1]*b2).max()/(1+abs(c[1]*b2).max()))
    cut=g*e1(0,E)+a*e2(0,E); out=(K@cut*h)[:n]; errs.append(abs(out+a*v(0,Ep)[:n]).max()/(1+abs(a*v(0,Ep)).max()))
    worst=max(worst,max(errs))
    size=abs(K).max()*E*Ep/Phi
print('largest relative error over 200 random cases: %.1e'%worst); print('kernel size times E E\'/Phi (last case): %.1f'%size)
