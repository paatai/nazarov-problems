# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b): checks of the one-variable functions in the proof of Theorem 9(a), d=1..5:
# convexity of y0, phi; Y[phi]>=y0; (Y1) on (0,2]; (Y2); phi(b)=(1-w)y0(rho b); bound (a^2 w)''>=-8 delta^2, |(a^2w)'|<=4a;
# the recursion Lambda(b)=(1-w)[rho b/8-(rho b/16)^2/Lambda(rho b)] of my own derivation gives q_d(b_n).
import numpy as np
for d in range(1,6):
    w=2.0**-d; rho=1/(1-w); NB=400
    b=np.array([2*(1-w)**n for n in range(NB)])             # b_0=2,...
    y0n=np.array([b[n]/(16*(n+1)) for n in range(NB)]); phn=np.array([b[n]/(16*n) if n else np.nan for n in range(NB)]); qn=np.array([b[n]/16*(1+1/n) if n else np.nan for n in range(NB)])
    xs=b[::-1]; Y0=lambda t:np.interp(t,np.r_[0,xs],np.r_[0,y0n[::-1]]); PH=lambda t:np.interp(t,np.r_[0,b[1:][::-1]],np.r_[0,phn[1:][::-1]])
    sl=(y0n[:-1]-y0n[1:])/(b[:-1]-b[1:]); assert np.all(np.diff(sl)<0)     # slopes decrease with n: y0 convex, strictly different slopes
    t=np.exp(np.random.uniform(np.log(1e-3),np.log(b[1]),200000)); assert np.max(np.abs(PH(t)-(1-w)*Y0(rho*t)))<1e-14
    cb=lambda t:np.where(t<=2,t/16,1/(4*t)); YY=lambda f,t:cb(t)*f/(cb(t)+f)
    assert np.min(YY(PH(t),t)-Y0(t))>-1e-15
    for eps in (0.3*Y0(b[1]),0.03*Y0(b[1])):
        K=(1/(64*eps)-(phn[1]-eps))/(2-b[1])*1.01+1; f2=lambda t:np.where(t<=b[1],np.maximum(PH(t)-eps,0),phn[1]-eps+K*(t-b[1])); y3=lambda t:np.maximum(Y0(t)-eps,0)
        s=np.random.uniform(1e-4,2,400000); m1=np.min(YY(f2(s),s)-y3(s)); s2=t[PH(t)>=eps]; m2=np.max(np.abs((1-w)*y3(rho*s2)-(f2(s2)+w*eps))); assert m1>-1e-15 and m2<1e-14
    lam=[np.inf,b[1]/8]
    for n in range(1,60): lam.append((1-w)*(b[n]/8-(b[n]/16)**2/lam[n]))
    assert np.max(np.abs(np.array(lam[1:60])/qn[1:60]-1))<1e-12
    print("d",d,"ok: convexity, Y[phi]>=y0, (Y1), (Y2), recursion = q_d(b_n); min(Y1 margin) %.2e"%m1)
xi=np.linspace(0,1,2000001)
for dl in (0.3,0.1,0.01):
    s2=2*(1-xi)**2-6*dl*xi*(1-xi)-2*dl**2*xi*(1-2*xi); s1=2*(1-xi)*((1-xi)-dl*xi); print("delta",dl,"min (a^2w)''/delta^2 = %.3f (claimed >= -8), max|(a^2w)'|/a = %.3f (claimed <= 4)"%(s2.min()/dl**2,abs(s1).max()))
