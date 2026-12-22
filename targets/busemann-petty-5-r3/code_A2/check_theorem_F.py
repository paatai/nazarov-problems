# Curated by Paata Ivanisvili
# constants of Theorem F of constructor_A2.md: F_k(w)>0 for all even k>=4, w=log(R/r)
from mpmath import mp, iv, mpf, quad, legendre, polyroots
import math
iv.dps=30
def P0(k):                       # P_k(0) as an exact fraction -> interval
    v=iv.mpf(1)
    for j in range(2,k+1,2): v=v*(-(iv.mpf(j)-1)/j)
    return v
# int_0^1 |P_6| : P_6=(231x^6-315x^4+105x^2-5)/16
from numpy.polynomial import polynomial as Pn
def absP6(x,w):
    return None
def EP6():
    f=lambda x:(231*x**6-315*x**4+105*x**2-5)/16
    F=lambda x:(33*x**7-63*x**5+35*x**3-5*x)/16
    mp.dps=30
    r=sorted([mp.sqrt(t) for t in polyroots([231,-315,105,-5])])
    pts=[mpf(0)]+r+[mpf(1)]
    return sum(abs(F(b)-F(a)) for a,b in zip(pts[:-1],pts[1:]))
e6=EP6();print('E|P_6| =',mp.nstr(e6,8))
E6=iv.mpf([str(e6-mpf(10)**-20),str(e6+mpf(10)**-20)])
def F(k,w,be,f,tau):
    w=iv.mpf(w);be=iv.mpf(be);f=iv.mpf(f);tau=iv.mpf(tau);ex=lambda a: iv.exp(a*w)
    m=2*P0(k);mi=1/m
    fp=(2+be)*f
    s6=iv.mpf('0.3125')*13*(ex(2)-1)/2*E6
    v=((1+be*(1-w))*ex(-4)-be*tau*(ex(3)-1)/2)*mi**2+be*mi-be*(ex(3)-1)/(2*tau)-(1+2*ex(1)+2*be)*ex(2)
    v=v-42*fp*s6*(iv.mpf('0.15')*ex(2)+ex(4))-ex(5)/(2+be)*fp**2*78*s6
    if k==6: v=v+2*fp-ex(4)/(2+be)*fp**2
    return v
if __name__=='__main__':
    w,be,f,tau='0.00295',2,'0.65','0.65'
    print('w=log(R/r)=%s beta=%s f=%s (f\'=%s) tau=%s'%(w,be,f,2.6,tau))
    for k in (4,6,8,10,12,14):
        v=F(k,w,be,f,tau);print('F_%d in [%.5f, %.5f]'%(k,float(v.a),float(v.b)))
    for k in (4,6,8,10): print('w=0: F_%d ='%k,round(float(F(k,'0',be,f,tau).mid),4))
    # monotonicity for k>=10: coefficient a of mu^2, mu=1/|m_k|, and 2 a mu_10-beta>0
    W=iv.mpf(w);ex=lambda q: iv.exp(q*W);aa=(1+be*(1-W))*ex(-4)-be*iv.mpf(tau)*(ex(3)-1)/2
    print('a >=',float(aa.a),' 2a*mu_10-beta >=',float((2*aa/abs(2*P0(10))-be).a))
    # Lemma 5: eps=1e-3, s0=9.72e-4 ; the condition is 15/4*q*(6.1 s0^2 + e^{2 s0}(eps+eps^2/2)) <= s0
    eps=iv.mpf('0.001');sg=iv.mpf('0.000972');q=iv.mpf(4)/(9*iv.sqrt(iv.mpf(3)))
    lhs=iv.mpf(15)/4*q*(iv.mpf('6.1')*sg**2+iv.exp(2*sg)*(eps+eps**2/2))
    print('Lemma 5: left side <=',float(lhs.b),'< s0 =',float(sg.a),'; log(1+eps)+2 s0 <=',float((iv.log(1+eps)+2*sg).b),'< 0.00295')
