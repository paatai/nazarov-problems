# Curated by Paata Ivanisvili
# Evidence for Section 5: exponents of S_t(eta) = sup |f^(t eta)|^2/E_t(f) over f in L^2(E) = <(1-K)^{-1} e, e>, K = P_E P_{t Sigma} P_E, e = e^{2 pi i t eta x}.
# Slopes between t = 4 and t = 5 (corrected by (1/2pi) log t, observed for intervals), against the bounds of Prop. 5.2, 5.3, 5.4.
import mpmath as mp, math, numpy as np, sys
sys.argv=['x','0']; g_={}; exec(open('geom.py').read().split("t0=time.time()")[0],g_); xi_of,height=g_['xi_of'],g_['height']
src=open('expo.py').read().split("f=lambda *a:")[0]; exec(src)
def setup(E,S,t):
    X,W=[],[]
    for a,b in E:
        n=min(44,max(12,int(9+7*t*float(b-a)*float(S[-1][1]-S[0][0]))))
        if n not in G: G[n]=gl(n)
        for u,v in zip(*G[n]): X.append((a+b)/2+(b-a)/2*u); W.append(mp.sqrt((b-a)/2*v))
    N=len(X); A=mp.matrix(N,N)
    for i in range(N):
        for j in range(N):
            d=X[i]-X[j]; s=mp.mpc(0)
            for a,b in S: L=t*(b-a); s+=(L if i==j else mp.sin(mp.pi*L*d)/(mp.pi*d))*mp.expjpi(t*(a+b)*d)
            A[i,j]=(1 if i==j else 0)-W[i]*W[j]*s
    return X,W,mp.inverse(A)
def Sv(D,t,eta):
    X,W,V=D; e=mp.matrix([w*mp.expjpi(2*t*eta*x) for x,w in zip(X,W)]); y=V*e; return mp.re(sum(mp.conj(e[i])*y[i] for i in range(len(X))))
def uu(I,x):   # Martin function of the union I at x
    a=np.array([float(p) for p,q in I]); b=np.array([float(q) for p,q in I]); xi=xi_of(a,b)
    for i in range(len(a)):
        if a[i]<=x<=b[i]: return height(a,b,xi,i,x),max(height(a,b,xi,j) for j in range(len(a)))
F=lambda *a:[(mp.mpf(str(x)),mp.mpf(str(y))) for x,y in a]
for E,S,ell in ((F((0,1)),F((0,.7),(.8,1.1)),1.0),(F((0,.6),(.65,1.05)),F((0,.7),(.8,1.1)),1.05),(F((0,.75),(.8,1.05)),F((0,.55),(.6,1.05)),1.05)):
    t1,t2=mp.mpf(4),mp.mpf(5); D1,D2=setup(E,S,t1),setup(E,S,t2); s1=float(S[0][1]-S[0][0]); A0=float(S[1][0]); B0=float(S[1][1])
    ex=lambda eta:(float(mp.log(Sv(D2,t2,mp.mpf(str(eta)))))-float(mp.log(Sv(D1,t1,mp.mpf(str(eta)))))+0*math.log(1.25))/(2*math.pi)
    et=np.linspace(A0+.02,B0-.02,7); n=max(uu(S,x)[0] for x in np.linspace(A0,B0,60)); y=[ex(x) for x in et]; print('Sigma_2: numerical exponents',np.round(y,3),' bound l n =',round(ell*n,3))
    Y=ell*n
    for x in np.linspace(.05,s1-.05,5):
        c=2*(x-s1/2)/s1; ph=math.acos(c); yy=1/math.tan(ph/2); k=A0-s1; rho=math.sqrt((B0-A0+k)/(s1+B0-A0+k)); om=2/math.pi*math.atan(rho*yy); print('   Sigma_1, eta=%.3f'%x,' numerical',round(ex(x),3),' u+Y omega =',round(s1/2*math.sin(ph)+Y*om,3))
