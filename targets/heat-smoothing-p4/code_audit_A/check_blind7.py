# Curated by Paata Ivanisvili.
# Audit A, second part: own check of Section 7 of blind_reconstruction_A.md ((1D_p) is false for every p>2).
import sympy as sp, numpy as np, mpmath as mp
from scipy.special import roots_genlaguerre,gammaln
from scipy.optimize import minimize_scalar
s,x,b,u,v,w=sp.symbols('s x b u v w')
Lag=lambda k: sum(sp.Rational((-1)**j*sp.binomial(k,j),sp.factorial(j))*s**j for j in range(k+1))
Es=lambda P: sum(co*sp.factorial(m[0]) for m,co in sp.Poly(sp.expand(P),s).terms())
Eg=lambda P: sp.expand(sum(co*(sp.factorial2(m[0]-1) if m[0]>0 else 1) for m,co in sp.Poly(sp.expand(P),x).terms() if m[0]%2==0))
f=Lag(2)+sp.Rational(6,25)*Lag(3); g=4*Lag(2)+6*sp.Rational(6,25)*Lag(3); print("7.1, small t: quotient of L_2+(6/25)L_3:",sp.Rational(Es(f**3*g),1)/Es(f**4),float(Es(f**3*g)/Es(f**4)))
P2=sp.expand(2*Lag(2)); P3=sp.expand(-6*Lag(3)); print("   P_2, P_3:",P2,",",P3,"; moments E P_2^(4-j)P_3^j:",[Es(P2**(4-j)*P3**j) for j in range(5)]); h=P2-sp.Rational(3,25)*P3
print("   large t: E f^4/E P_2^4 =",Es(h**4)/Es(P2**4),"= %.5f"%float(Es(h**4)/Es(P2**4)))
He=[sp.Integer(1),x]
for n in range(1,7): He.append(sp.expand(x*He[n]-n*He[n-1]))
q=sp.Poly(Eg((He[4]+b*He[6])**4)-sp.Rational(142,1000)*Eg(He[4]**4),b); print("   one variable: moments",[Eg(He[4]**(4-j)*He[6]**j) for j in range(5)],"; quartic: value at 0 >0:",q.eval(0)>0,", real roots:",q.count_roots())
# Theorem 11: numbers w_*, u_*, e_p and the derivative, symbolically
p,th=sp.symbols('p theta',positive=True); c=1+th; ws=((p-2)+sp.sqrt((p-2)**2+4*(p-1)*c))/2; us=1+c+ws+c/ws; e=us*ws**2/((ws**2-c)*(ws**2+(p-1)*c))
val=[sp.simplify(e.subs(th,0).subs(p,z)-1/(z-2)) for z in (sp.Rational(5,2),3,4,7)]; der=[sp.simplify((sp.diff(sp.log(e),th)).subs(th,0).subs(p,z)+(z-1)/z**2) for z in (sp.Rational(5,2),3,4,7)]
print("Theorem 11 (h): e_p(0)-1/(p-2):",val,"; d ln e_p/d theta at 0 + (p-1)/p^2:",der)
# the identities behind (b),(c),(d)
W,cc,TH=sp.symbols('W c T',positive=True); U=1+cc+W+cc/W; V=(1+cc/W)/U
print("(b) U V^2+(theta-U)V+1:",sp.simplify(U*V**2+(cc-1-U)*V+1),"; V-1/(1+W):",sp.simplify(V-1/(1+W)),"; (c) U(1-V)-c-W:",sp.simplify(U*(1-V)-cc-W),"; dW/dU-W^2/(W^2-c):",sp.simplify(1/sp.diff(U,W)-W**2/(W**2-cc)))
PH=(p*V+(cc-1)/U-1); print("(d) U*Phi'-[(p-2)+(p-1)c/W-W]:",sp.simplify(U*PH-((p-2)+(p-1)*cc/W-W)))
# numerical values of delta_alpha(n)
def delta(pp,n,al,N=24000):
    # || P_n - a P_{n+1} ||_p/||P_n||_p w.r.t. Gamma(al+1); integration in r=sqrt(s) with orthonormal recurrence in logarithmic scale
    smax=(np.sqrt(n*pp)+np.sqrt((n+al+1)*pp/2)+6)**2*1.3+40; r=np.linspace(0,np.sqrt(smax),N+1)[1:]; ss=r*r; lw=(2*al+1)*np.log(r)-ss-gammaln(al+1)
    a0=np.ones(N); a1=(ss-(al+1))/np.sqrt(al+1); lg=np.zeros(N)
    for k in range(1,n+1):
        a2=((ss-(2*k+al+1))*a1-np.sqrt(k*(k+al))*a0)/np.sqrt((k+1)*(k+1+al)); a0,a1=a1,a2; m=np.maximum(np.abs(a0),np.abs(a1)); m=np.maximum(m,1e-300); lg+=np.log(m); a0/=m; a1/=m
    L=lw+pp*lg; L-=L.max(); E=np.exp(L); base=(E*np.abs(a0)**pp).sum()
    F=lambda a:(E*np.abs(a0-a*a1)**pp).sum()/base
    g=np.linspace(0,3,61)/1.0; k=min(range(61),key=lambda i:F(g[i])); z=minimize_scalar(F,bounds=(g[max(k-1,0)],g[min(k+1,60)]),method='bounded',options=dict(xatol=1e-12)); return z.fun**(1/pp)
for pp in (2.2,2.5,3,4,6):
    xi=float((2**(pp/2)*mp.gamma((pp+1)/2)/mp.sqrt(mp.pi))**(1/mp.mpf(pp))); out=[]
    for n in (5,20,80,160,320): out.append("n=%d: %.5f / %.5f"%(n,n**.5*delta(pp,n,-.5),n**.5*delta(pp,n,n/2)))
    ef=float(e.subs({p:sp.nsimplify(pp),th:sp.Rational(1,2)})); print("p=%g  sqrt(n)*delta for alpha=-1/2 / alpha=n/2:  "%pp+"  ".join(out)+"   limits %.5f / %.5f"%((pp-2)**-.5*xi,ef**.5*xi))
