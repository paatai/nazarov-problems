# Curated by Paata Ivanisvili
# Independent arithmetic checks for paper audit 2 of sparse-loss-one-weight (no proof depends on them).
import sympy as sp, numpy as np
p,q,N,e=sp.symbols('p q N epsilon',positive=True)
S=sp.simplify; P=p/(p-1)                       # P = p'
ok=lambda name,x: print(("ok   " if S(x)==0 else "FAIL ")+name)
ok("duality of lambda_p: (p'-1)/(p'+2) = 1/(3p-2)", (P-1)/(P+2)-1/(3*p-2))
ok("proof of Thm 1(c): exponent of N cancels", sp.Rational(1,2)*2/(p+2)-(1/p)*p/(p+2))
ok("Lemma 6.1(b): 1/2+(2-p)/(2(p-1)) = 1/(2(p-1))", sp.Rational(1,2)+(2-p)/(2*(p-1))-1/(2*(p-1)))
ok("Thm 2(b), p>2: (3q/2-1)(p-1) = (p+2)/2 for q=p'", (3*P/2-1)*(p-1)-(p+2)/2)
# Section 7: powers of N; eta ~ N^(-1/2), kappa ~ N^(3q/2-1), b=2-q, beta=b/(q-1)
eta=-sp.Rational(1,2); kap=3*q/2-1; b=2-q; beta=b/(q-1)
ok("Theta ~ N^(q-1/2)", kap+eta*(b-1)+(1-q)-(q-sp.Rational(1,2)))
ok("(beta+1)(q-1) = 1", (beta+1)*(q-1)-1)
ok("Lemma 7.3: kappa N^(1-q/2) = N^q", kap+1-q/2-q)
ok("Lemma 7.3: eta^q kappa N = N^q", q*eta+kap+1-q)
ok("f_infinity: N^(1-q) kappa = N^(q/2)", 1-q+kap-q/2)
ok("local term: kappa N^(1-q) eta^(1-q) = N^(q-1/2)", kap+1-q+eta*(1-q)-(q-sp.Rational(1,2)))
ok("(iv): kappa N = N^(3q/2)", kap+1-3*q/2)
ok("(iii): [u]^(1/2) ||M||^(1-q/2) ~ N", kap/2+sp.Rational(3,2)*(1-q/2)-1)
s=0.17; print("zeros of H gamma: %.4f > %.4f = 8/49"%(0.5*(1/(1/16+s)-1/(7/16-s)),8/49), "; distance %.5f >= 1/8"%(s-1/32))
t=np.linspace(1e-9,1,2000001); print("sup t^(1/2) log2(1/t) = %.4f <= 2"%np.max(np.sqrt(t)*np.log2(1/t)), "; sum 2^(-m/2) = %.4f <= 4"%(1/(1-2**-.5)))
print("good cubes: 3/(1-2^(-1/2)) = %.3f <= 11"%(3/(1-2**-.5)))
f=sp.symbols('f',real=True); w1=sp.cos(f)**3; w2=sp.cos(f)**2*sp.sin(f)
ok("Omega_1", sp.expand_trig(w1-(3*sp.cos(f)+sp.cos(3*f))/4)); ok("Omega_2", sp.expand(sp.expand_trig(w2-(sp.sin(f)+sp.sin(3*f))/4)).subs(sp.sin(f)**3,sp.sin(f)*(1-sp.cos(f)**2)))
m=[(-1j)**k*np.pi*2/k for k in (1,3)]; print("multiplier ratio k=3 : k=1 is", np.round(m[1]/m[0],6), "(expected -1/3)")
x=np.linspace(0,2*np.pi,100001); m1=np.cos(x)*(1-np.cos(x)**2/3); m2=np.sin(x)/4-np.sin(3*x)/12; print("min(|m_1|+|m_2|)/|c| = %.4f > 0"%np.min(abs(m1)+abs(m2)))
# type 2 (new Section 9): 4eps-gamma-(eps+3gamma/2) >= eps if gamma <= eps/4; measure of F(R) in units of varrho|P|
print("type 2: separation %.4f eps >= eps; |F(R)| >= (8-1-2-1) varrho|P| = %d varrho|P|"%(4-.25-(1+1.5*.25),8-1-2-1))
