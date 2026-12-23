# Curated by Paata Ivanisvili
# Evidence only; no proof in the paper uses this program.
# Random tests of the exponents and of the kernel bound in the proof of Lemma 4.1;
# the numbers in Corollary 4; the middle term of (3.6) for d=3,...,13.
import math, random
random.seed(1)
bad=0
for _ in range(200000):
    k=random.choice([2,3,4,5,6]); s=k-1+random.random()*0.999+0.0005
    kc=2*(k-s); kap=kc*random.random(); g=(s+1-k)/2
    assert abs(g-(2-kc)/4)<1e-12 and 0<g<0.5
    assert 1-kap/2>=2*g-1e-12
    X=random.random()*30; Y=random.random()*30   # t=e^X, r=e^Y, eps=1
    lk=-X+kap/2*(X-Y)+min(0,X-Y)
    c0=min(1.5*g,0.5)
    if lk>-g/2*(X+Y)-c0*abs(X-Y)+1e-9: bad+=1
    # exponent in (a)
    b=(2-kap)/(s+1)
    assert abs((kap+s*b)/(1+b)-(kap+2*s)/(s+3-kap))<1e-9
    G=2*k/3
    assert abs(3*G-2*s-kc)<1e-9 and abs(G+2*(G-k))<1e-9
    assert (3*s*s+(3-2*k)*s-4*k<0)==(2*k/(3*s+3-2*k)>s/2)
print('kernel bound violated:',bad)
print((1+97**.5)/6,(1+17**.5)/2,(5+217**.5)/6)
print('g(11)=',4*math.log(2)-math.pi+199/420)
from scipy.special import digamma
for d in range(3,14): print(d, round(digamma(1.5)+digamma((d+1)/2)-2*digamma(d/4),4),end=' | ')
print()
