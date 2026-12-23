# Audit A, own program: second reading of the preprint on Petty's inequality in R^3 (Section 3 and the appendix); exact algebra with sympy, margins with mpmath
import sympy as sp, mpmath as mp, numpy as np
s,z,u,c,y,r,p,t,D,a,b=sp.symbols('s z u c y r p t D a b',positive=True); pi=sp.pi; q=sp.Rational; ok=lambda e: sp.simplify(e)==0
Psi=-3*pi**2/16*s*z+pi/8*s**3*z-pi/12*s*z**3
print('(3.6): Psi from the layer cake formula',ok(Psi-(-3*pi**2/32*2*s*z+pi/32*(4*s**3*z-4*q(2,3)*s*z**3))))
W=pi/2-3*pi**2/16*s+pi/8*s**3-pi/4*s*(1-s**2)
print('(3.10): alpha^3-beta^3',sp.expand(a**3-b**3-3*b**2*(a-b)-(a-b)**2*(a+2*b))==0,' (3.14)',ok(pi**2/192*D+D**2-pi*sp.sqrt(3)/12*D**q(3,2)-D*(sp.sqrt(D)-pi*sp.sqrt(3)/24)**2))
s0=sp.sqrt(pi/6+q(2,9)); print('Lemma 3.2: W\'(s0)=0',ok(sp.diff(W,s).subs(s,s0)),' min W - pi^2/192 =',sp.N(W.subs(s,s0)-pi**2/192,20))
L0=sp.integrate(t*(1-t),(t,u,1)); m=sp.integrate(t**3*(1-t),(t,u,1))/L0; g=sp.integrate(t*(1-t)**2*(1+2*t),(t,u,1))**2/L0**3
print('(3.17), (3.22):',ok(m-3*(4*u**3+3*u**2+2*u+1)/(10*(2*u+1))),ok(g-27*(8*u**2+9*u+3)**2/(50*(2*u+1)**3)))
pol=sp.Poly(sp.expand(250*(4*u**3+3*u**2+2*u+1)*(2*u+1)**5-3*(8*u**2+9*u+3)**4),u); print('(3.18): polynomial',pol.all_coeffs(),' zeros in [0,1]:',pol.count_roots(0,1))
x=sp.symbols('x'); f=sp.Poly(sp.expand((1+x**2/2+3*x**4/8)**3-3*x),x); print('(3.19): zeros of phi(x^2)^3-3x on [0,oo):',f.count_roots(0,sp.oo),' value at 1/2:',f.eval(q(1,2)))
k=(c-z)**2*(c+2*z); print('(3.26): derivatives in c',ok(sp.diff(k,c)-3*(c**2-z**2)),ok(sp.diff(k,c,2)-6*c),' (3.27): 2c(c+2z)-(c+z)^2, which is >= 0 for z <= c:',sp.factor(sp.expand(2*c*(c+2*z)-(c+z)**2)))
Th=pi/8*y**3+y*(2*c-3*pi**2/16-pi/12*c**2)+sp.acos(c)-c*sp.sqrt(1-c**2); T0=pi/2-3*pi**2/16*y+pi/8*y**3; E=2*c-pi/12*c**2-sp.asin(c)-c*sp.sqrt(1-c**2)
print('(3.32):',ok((Th-T0-(2*c-pi/12*c**2)*(y-1)-E).rewrite(sp.asin)) or abs(sp.N((Th-T0-(2*c-pi/12*c**2)*(y-1)-E).subs({c:q(3,7),y:q(5,3)}),40))<1e-35)
y0=sp.sqrt(pi/2); c0=2*(pi/12)/(1+(pi/12)**2); print('(3.34): Theta_0(y0)-pi/128 =',sp.N(T0.subs(y,y0)-pi/128,20),' (3.35): E(c*)+1/45 =',sp.N(E.subs(c,c0)+q(1,45),20),' E\'(c*) =',sp.N(sp.diff(E,c).subs(c,c0),15),' (3.29): pi/128-1/45 =',sp.N(pi/128-q(1,45),12))
mp.mp.dps=20; print('grid control: min W-pi^2/192 on [0,1]: %.6f; min Theta_0-pi/128 on [1,4]: %.2e; min E+1/45 on [0,1]: %.2e'%tuple(min(fn(v) for v in rg)-w for fn,rg,w in ((sp.lambdify(s,W,'math'),np.linspace(0,1,20001),np.pi**2/192),(sp.lambdify(y,T0,'math'),np.linspace(1,4,20001),np.pi/128),(sp.lambdify(c,E,'math'),np.linspace(0,1,20001),-1/45))))
# the one-dimensional inequality itself: (int q)^2 - 3pi^2/32 int q^2 + pi/32 int(q^4-4t^2q^2) >= 0 for random non-increasing step functions q >= sqrt(1-t^2)
rng=np.random.default_rng(3); n=2000; tt=(np.arange(n)+.5)/n; base=np.sqrt(1-(np.arange(n)/n)**2); mn=9
for _ in range(20000):
    k_=rng.integers(1,8); e=np.sort(rng.choice(np.arange(1,n),k_,replace=False)); idx=np.r_[0,e]; v=base[idx]*(1+rng.choice([0,1],k_+1)*rng.exponential(.3,k_+1)*rng.choice([1,.1,.01])); v=np.maximum.accumulate(v[::-1])[::-1]; Q=np.repeat(v,np.diff(np.r_[idx,n]))
    mn=min(mn,(Q.mean()**2-3*np.pi**2/32*(Q**2).mean()+np.pi/32*(Q**4-4*tt**2*Q**2).mean())/max((Q-np.sqrt(1-tt**2)).mean(),1e-9))
print('smallest value of the left side of (3.2) divided by the excess mass, 20000 random step functions: %.5f'%mn)
