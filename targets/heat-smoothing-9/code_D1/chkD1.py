# Curated by Paata Ivanisvili
# check of the two steps of the proof of D1: h0(u)=sgn(u)|u|^q, h1(u)=k|u|^q, k=1-1/q, p=2q
import numpy as np
rng=np.random.default_rng(1)
w1=1e9; w2=1e9; w3=1e9
for q in (1.0001,1.01,1.1,1.25,1.5,2,2.5,3,5,10,25):
    k=1-1/q; r=np.concatenate([np.linspace(0,1,200001),1-np.logspace(-6,0,2001)]); 
    G=lambda a,b:.5*np.abs(a)**(2*q)+.5*np.abs(b)**(2*q)-np.abs((a+b)/2)**(2*q)
    h=lambda u:np.sign(u)*np.abs(u)**q
    for s in (1,-1):
        d=4*G(1,s*r)-(1-h(s*r))**2-k*k*(1-r**q)**2; w1=min(w1,d.min()); assert d.min()>-1e-12,(q,s,d.min())
    c=np.linspace(0,30,3001)[1:]/q; w3=min(w3,(np.cosh(q*c)**2-k*k*np.sinh(q*c)**2-np.cosh(c)**(2*q)).min() if q<10 else 0)
    for tr in range(4000):
        m=rng.integers(2,7); u=rng.normal(size=m)*np.exp(rng.normal(size=m)*rng.choice([0,1])); p=np.exp(rng.normal(size=m)*rng.choice([.3,1,3])); p/=p.sum(); u-=(p*u).sum(); u/=np.abs(u).max(); e=(p*h(u)).sum()**2; v=(p*np.abs(u)**(2*q)).sum()-(p*np.abs(u)**q).sum()**2; w2=min(w2,(k*k*v-e)/(p*np.abs(u)**(2*q)).sum())
print("Step 1 min slack",w1,"hyperbolic form",w3,"; Step 2 min slack",w2)
