# Curated by Paata Ivanisvili
# cost D(s,u) of one step on waves whose frequency is a zero of A: D ~ a^r with r = multiplicity+2 (Theorem 1.5, [II] for (x-1)^4)
from core import *
import sys
mp.dps=30
def ent(x): return [ (x[i] if i%2==0 else 1+x[i]/2) for i in range(len(x))]     # x=dj_1,dj_2,...
def run(name,W,f,r,As):
    out=[]
    for a in As:
        x=f(mpf(a)); e=ent(x); k=W.k
        try: d,A_,B_=D(W,e[:2*k],e[2*k:2*k+2],True); m=sqrt((e[2*k]-A_.psi[0])**2+(e[2*k+1]-A_.psi[1])**2)
        except RuntimeError: out.append('fail'); continue
        out.append('%s (|u-Psi|/a^%s=%s)'%(M.nstr(d/mpf(a)**r,4),M.nstr(mpf(r)/2,3),M.nstr(m/mpf(a)**(mpf(r)/2),3)))
    print('%-46s D/a^%d: %s'%(name,r,'; '.join(out)),flush=True)
AA=('0.08','0.04','0.02','0.01')
W=Weight([0]); ph=mpf('0.7')
run('x^2, wave of frequency pi/2',W,lambda a:[a*M.cos(M.pi*j/2+ph) for j in range(1,5)],4,AA)
W=Weight([2])
run('(2-x)^2, dj=+a',W,lambda a:[a]*4,4,AA); run('(2-x)^2, dj=-a',W,lambda a:[-a]*4,4,AA)
W=Weight([2,-2])
run('(4-x^2)^2, dj=+a',W,lambda a:[a]*6,4,AA); run('(4-x^2)^2, dj=(-1)^j a',W,lambda a:[(-1)**j*a for j in range(1,7)],4,AA)
W=Weight([1,1]); c=mpf(1)/2; C1=(1+c*c)/(4*(1-c*c)**2); C2=c/(2*(1-c*c)**2)
y=lambda a:[a*M.cos(M.pi*j/3+ph) for j in range(1,7)]
def corr(sign):
    def f(a):
        v=y(a); x=[]
        for j in range(1,7):
            if j%2==0: q=v[j] if j<6 else a*M.cos(M.pi*7/3+ph); x.append(v[j-1]-sign*C1*(q-c*v[j-1])**2)     # q_n=dj_{2n+1}, 2(p_n-1)=dj_{2n}
            else: p=v[j] if j<6 else a*M.cos(M.pi*7/3+ph); x.append(v[j-1]-sign*C2*(p-c*v[j-1])**2)
        return x
    return f
run('(x-1)^4, wave without correction',W,corr(0),4,AA)
run('(x-1)^4, corrected wave of [II]',W,corr(1),6,AA)
run('(x-1)^4, correction with the wrong sign',W,corr(-1),4,AA)
W=Weight([2,2])
run('(2-x)^4, dj=+a',W,lambda a:[a]*6,6,AA); run('(2-x)^4, dj=-a',W,lambda a:[-a]*6,6,AA)
