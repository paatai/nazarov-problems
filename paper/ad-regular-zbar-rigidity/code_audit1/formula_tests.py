# Curated by Paata Ivanisvili
"""Paper audit 1, notes (a)-(c): formula of Lemma 10.5 for p_K, partial fractions (10.2) with j^2=0,
and three concurrent lines at 60 degrees (u_+ + u_- = 0 on every ray).  A few seconds."""
import numpy as np
rng=np.random.default_rng(0); K=lambda w:np.conj(w)/w**2
m1=0;mn=9;mx=9
for _ in range(20000):
    x=rng.normal(size=3)+1j*rng.normal(size=3); S=0;c2=0;co=1
    for i in range(3):
        k,l=[q for q in range(3) if q!=i]; a,b=x[i]-x[k],x[i]-x[l]; S+=2*(K(a)*np.conj(K(b))).real; c2+=2*(1/(a*np.conj(b))).real; co*=(a*np.conj(b)).real/abs(a)/abs(b)
    ang=[np.arccos(np.clip(((x[(i+1)%3]-x[i])*np.conj(x[(i+2)%3]-x[i])).real/abs(x[(i+1)%3]-x[i])/abs(x[(i+2)%3]-x[i]),-1,1)) for i in range(3)]
    if c2<1e-6: continue
    m1=max(m1,abs(S/c2+1+8*co)); mn=min(mn,S/c2); 
    if max(ang)>=.75*np.pi: mx=min(mx,S/c2)
print("p_K formula error %.1e, min p_K/c^2 = %.4f (>= -2), min for angle >= 3pi/4: %.4f (>= 3)"%(m1,mn,mx))
class D:
    def __init__(s,a,b): s.a,s.b=a,b
    def __mul__(s,o): return D(s.a*o.a,s.a*o.b+s.b*o.a)
    def __sub__(s,o): return D(s.a-o.a,s.b-o.b)
kap=lambda w:D(1/w,K(w)); e=0
for _ in range(1000):
    z,a,b=rng.normal(size=3)+1j*rng.normal(size=3); L=kap(z-a)*kap(z-b); R=kap(a-b)*(kap(z-a)-kap(z-b)); e=max(e,abs(L.a-R.a)/abs(L.a),abs(L.b-R.b)/(abs(L.b)+abs(L.a)))
print("partial fractions (10.2) error %.1e"%e)
al=np.arange(3)*np.pi/3
for th in [0.0,np.pi/3,2*np.pi/3,np.pi]:
    s=[sum(-1j*np.pi*np.sign((np.exp(-1j*a)*np.exp(1j*(th+d))).imag)*np.exp(-3j*a) for a in al) for d in(1e-6,-1e-6)]; print("ray %.2f: u_+ + u_- = %.1e"%(th,abs(s[0]+s[1])))
