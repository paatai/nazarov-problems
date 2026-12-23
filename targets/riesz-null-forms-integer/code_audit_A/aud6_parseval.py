# Hostile audit A: numerical test (evidence only) of Lemma 3 of constructor_A2.md together with (D2):
#   lim_{eps->0} sum_l N(l) int bhat_l psihat_l exp(-eps(tau^2+l(l+d-2))) dtau  against  2 pi |S| c_B psihat_1(0),
# bhat_l from (2.9) of constructor_A.md, psihat_l from (2.1) of constructor_A2.md; Richardson extrapolation in eps with the exponents of the singularities at (0,e).
import json, numpy as np
from math import pi, lgamma, exp, gamma
from scipy.special import loggamma
from numpy.polynomial.legendre import leggauss
A=json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../code_A/forms_alldim.json'))
xg,wg=leggauss(16)
def lG(u,x,D,e): return loggamma(x+u+1j*e)-loggamma(x+D-u-1j*e)
def bhat(beta,d,x,e,tau):
    D=d/2+1; us=sorted(set(w for k in beta for w in k)); g={u:lG(u,x,D,e) for u in us}; r=g[us[0]].real; g={u:np.exp(g[u]-r) for u in us}; S=0.
    for (u,v),b in beta.items():
        if u+v>=2: S=S+b*gamma(D-u-v)/gamma(u+v-1)*(np.conj(g[v])*g[u]).imag
    return 2*pi**(d/2)*tau*S*np.exp(2*r)
def psihat(a,d,x,e):
    de=sum(a); D=d/2+1; u=[(de+1)/2-z for z in a]; g=[np.exp(lG(w,x,D,e)) for w in u]; c=lambda n: gamma(D-n)/gamma(n-1)
    return 2*pi**(d/2)*sum(c(u[i]+u[j])*(np.conj(g[i])*g[j]).real for i,j in ((0,1),(1,2),(2,0)))
def test(name,beta,cB,s,d,a):
    N=lambda l: (2*l+d-2)*np.exp(lgamma(l+d-2)-lgamma(l+1)-lgamma(d-1))
    area=2*pi**(d/2)/gamma(d/2); eps=[.004/2.**k for k in range(9)]; S=np.zeros(len(eps)); Lm=int(6.2/np.sqrt(eps[-1]))
    for l in range(0,Lm):
        T=6.2/np.sqrt(eps[-1]); ed=[0,.25,.5,1,2,3.5,6]; w=(l+1)*.35+2.
        while ed[-1]<T: ed.append(ed[-1]+max(w,.25*ed[-1]))
        ed=np.array(ed); t=(ed[:-1,None]+ed[1:,None])/2+(ed[1:,None]-ed[:-1,None])/2*xg[None,:]; W=(ed[1:,None]-ed[:-1,None])/2*wg[None,:]
        t=t.ravel(); W=W.ravel(); x=(l-1)/2; f=bhat(beta,d,x,t/2,t)*psihat(a,d,x,t/2)*W*N(l)*2
        for k,ep in enumerate(eps): S[k]+=np.sum(f*np.exp(-ep*(t*t+l*(l+d-2))))
    target=2*pi*area*cB*psihat(a,d,0.,np.array([0.]))[0]
    # terms eps^kappa, kappa=(d+1-s-2a_j)/2+integers (singularity r^{1-s-2a_j} at (0,e)), and integers
    base=sorted(set([round((d+1-s-2*z)/2+m,6) for z in a for m in range(4)]+[1.,2.]))[:6]
    M=np.array([[1.]+[ep**k for k in base] for ep in eps]); sol=np.linalg.lstsq(M*np.array(1/np.array(eps)**0)[:,None],S,rcond=None)[0]
    print(f'  {name} (s,d)=({s},{d}) a={a}: raw ratio at smallest eps {S[-1]/target-1:+.1e}; extrapolated ratio-1 = {sol[0]/target-1:+.1e}',flush=True)
b5={tuple(map(int,k.split(','))):float(eval(v)) for k,v in A['5']['beta'].items()}
b3={(2,0):1.,(1,0):-1.}; b50={(3,0):1.,(1,0):-1.}
test('kernel of [I]   ',b3,4.,3,6,(1.2,0.8,1.0))
test('kernel of [I]   ',b3,4.,3,7,(1.7,0.9,1.4))
test('kernel of [I]   ',b50,8.,5,12,(2.9,1.5,2.6))
if A['5']['K']==0:
    test('form of order 5 ',b5,8.,5,9,(1.7,0.9,1.4)); test('form of order 5 ',b5,8.,5,12,(2.9,1.5,2.6))
