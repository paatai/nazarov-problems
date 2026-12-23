# Curated by Paata Ivanisvili
# Circle: expansion of Proposition 3 for multiplicities 3, 1, 2; order of the quartic symbol; the example of Section 8. Evidence only.
import numpy as np
from lib3 import *
rng=np.random.default_rng(4)
def H_direct(al,c,n=8192):
    z=np.exp(2j*np.pi*np.arange(n)/n); f=np.zeros(n,complex); s=np.zeros(n)
    for x in al[::-1]: d=1+np.conj(x)*z*f; s+=2*np.log(abs(d))-np.log(1-abs(x)**2); f=(x+z*f)/d
    return np.mean(Wval(c,2*np.pi*np.arange(n)/n)*s)
c=weight([.3,1.7,4.],[3,1,2]); al=.25*(rng.normal(size=12)+1j*rng.normal(size=12)); al/=max(1,1.6*abs(al).max()); print('H: local terms %.10f, integral over the circle %.10f'%(H(al,c),H_direct(al,c)))
def kap(c,a,b,cc,d):
    W=[Wval(c,x) for x in (a,b,cc,d)]; ct=lambda x:1/np.tan(x/2); return (W[0]*(1+ct(a-cc)*ct(a-d))+W[1]*(1+ct(b-cc)*ct(b-d))+W[2]*(1+ct(cc-a)*ct(cc-b))+W[3]*(1+ct(d-a)*ct(d-b)))/8
th=[.5,2.,.5+np.pi]
for m in ([1,1,1],[2,1,1],[3,1,1],[4,1,1]):
    c=weight(th,m); X=np.array([.7,-.4,.55]); X=np.append(X,X[0]+X[1]-X[2]); v=[kap(c,*(.5+e*X)) for e in (.08,.04)]
    Y=np.array([.6,.3,-.5]); Y=np.append(Y,Y[0]+Y[1]-Y[2]); w=[kap(c,.5+e*Y[0],2.+e*Y[1],.5+e*Y[2],2.+e*Y[3]) for e in (.08,.04)]
    print('m_1 = %d: four equal points: kappa_4 = %.3e at scale .04, observed order %.2f (Lemma 2: %d); pair (1,2;1,2): observed order %.2f (Lemma 2: at least %d)'%(m[0],v[1],np.log2(abs(v[0]/v[1])),2*m[0]-2,np.log2(abs(w[0]/w[1])),1))
# Proposition 3: slow waves with fixed l^6 norm at points of multiplicity 3, 1, 2; the difference must stay bounded while the scale L grows
th=[.4,1.9,.4+np.pi,5.2]; m=[3,1,2,1]; c=weight(th,m); W2=[(Wval(c,t+1e-3)+Wval(c,t-1e-3)-2*Wval(c,t))/1e-6 for t in th]
for L in (50,200,800,3200):
    n=np.arange(8*L); s=(n-4*L)/L; al=np.zeros(8*L,complex); q=0
    for k,(t,mk) in enumerate(zip(th,m)):
        b=.45*L**(-1/6)*np.exp(-(s-.2*k)**2+1j*(.7-.4*k)*s)*np.exp(-1j*t*n); al+=b
        if mk==1: q+=.5*W2[k]*np.sum(abs(b)**4)
    N=2**int(np.ceil(np.log2(16*L))); h=np.fft.fft(al,N); quad=np.mean(Wval(c,-2*np.pi*np.arange(N)/N)*abs(h)**2); v=H(al,c)
    print('L = %4d: H = %.4f, quadratic part %.4f, sum of (1/2)W"|b|_4^4 %.4f, difference %.4f'%(L,v,quad,q,v-quad-q))
# Section 8: A = (x-sqrt2)^6, alpha_n = 2 c_0 (n+1)^(-1/6) cos(pi n/4)
A=P.polyfromroots([2**.5]*6); c=np.convolve(WA(A),[.25]).astype(complex); W3=Wval(c,3*np.pi/4); print('W(3pi/4) = %.4f (= 256), W(pi/4) = %.1e'%(W3,Wval(c,np.pi/4)))
def mean(a,v): n=np.arange(64); al=2*a*np.cos(np.pi*n/4)+2*a**3*v*np.cos(3*np.pi*n/4); return dens(al,c)[16:24].mean()
for a in (.1,.05,.025): print('a = %.3f: mean/a^6 for v = 0: %.4f (Section 8: at least W_3/2 = %.1f), for v = -1/2: %.4f (>= 0)'%(a,mean(a,0)/a**6,W3/2,mean(a,-.5)/a**6))
N=2**19; n=np.arange(N+64); c0=.3; al=2*c0*(n+1.)**(-1/6)*np.cos(np.pi*n/4); d=dens(al,c)[:N]; S=np.cumsum(d[64:]); v=[S[2**k-65] for k in range(9,20)]; inc=np.diff(v); r=2**(1/3)
print('partial sums of the local terms from n_0 = 64 to N = 2^9,...,2^19:',' '.join('%.4f'%x for x in v)); print('increments per doubling:',' '.join('%.4f'%x for x in inc))
print('after removal of a boundary term const*a_N^2 (Richardson with the factor 2^(1/3)):',' '.join('%.4f'%x for x in (r*inc[1:]-inc[:-1])/(r-1)),'; predicted k_6 c_0^6 log 2 with k_6 = W_3/2: %.4f'%(W3/2*c0**6*np.log(2)))
