# Curated by Paata Ivanisvili
# (2) Lemma 3.7 at the end points: argument A of N_l computed from theta(x)=Im logGamma(x+iy); 0<A<pi, (3.14), (3.16); min of m_0/min(xi^2,|xi|^-d)
import mpmath as mp
mp.mp.dps=30
th_=lambda x,y: mp.im(mp.loggamma(mp.mpc(x,y)))
def A(l,y,s,d,th):
    a=(s+1)/2;p=(l-1-th)/2;q=(l+d-s+th)/2
    if p>0: return th_(p+a,y)-th_(p,y)-(th_(q+a,y)-th_(q,y)),p,q,a
    return th_(p+a,y)-th_(p+1,y)+mp.pi/2+mp.atan(abs(p)/y)-(th_(q+a,y)-th_(q,y)),p,q,a
