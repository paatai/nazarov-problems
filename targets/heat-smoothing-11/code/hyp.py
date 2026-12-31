# Curated by Paata Ivanisvili
# birth-death chain on {0..M}, pi_j ~ q^j (constant outward drift, reflecting ends), rates up = q, down = 1.  T_D = span of eigenfunctions with eigenvalue >= D.
# minimise U(f) = [E f_p N f + C E|f|^{p/2} N |f|^{p/2}] / (D E|f|^p) over real f in T_D.  gauge u = pi^{1/p} f.
import numpy as np, sys, math, time
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize
LD=np.longdouble
def setup(M,q,D,p):
    j=np.arange(M+1);lp=j*math.log(q);lp=lp-np.log(np.exp(lp-lp.max()).sum())-lp.max()
    up=np.full(M+1,q);up[-1]=0;dn=np.ones(M+1);dn[0]=0
    dia=up+dn;off=-np.sqrt(up[:-1]*dn[1:]);ev,psi=eigh_tridiagonal(dia,off);low=ev<D
    w=np.exp((j-j[-1])*math.log(q)*(.5-1/p)).astype(LD);V=[]
    for k in np.nonzero(low)[0]:
        v=psi[:,k].astype(LD)*w
        for _ in range(3):
            for b in V:v=v-b*(b @ v)
        V.append(v/np.sqrt(v @ v))
    V=np.array(V).astype(float) if len(V) else np.zeros((0,M+1))
    return dict(M=M,q=q,D=D,p=p,V=V,ev=ev,L=int((~low).sum()),low=int(low.sum()),r=math.exp(-math.log(q)/p),W=np.full(M,q),lp=lp)      # f_{j+1} in the gauge of j: u_{j+1} r ; edge weight pi_j*up_j
def J(w,S,C):
    p,V,D=S['p'],S['V'],S['D'];u=w-V.T @ (V @ w);m=np.abs(u).max();u=u/m;a=np.abs(u)+1e-300;I=(a**p).sum();A=u[:-1];B=u[1:]*S['r'];pa=np.abs(A)+1e-300;pb=np.abs(B)+1e-300;W=S['W']
    fa=pa**(p-2)*A;fb=pb**(p-2)*B;E=(W*(fa-fb)*(A-B)).sum();ga=W*((p-1)*pa**(p-2)*(A-B)+(fa-fb));gb=-W*((p-1)*pb**(p-2)*(A-B)+(fa-fb))
    if C:
        h=pa**(p/2)-pb**(p/2);E+=C*(W*h*h).sum();ga=ga+C*W*h*p*pa**(p/2-1)*np.sign(A);gb=gb-C*W*h*p*pb**(p/2-1)*np.sign(B)
    g=np.zeros(len(u));g[:-1]+=ga;g[1:]+=gb*S['r'];val=E/(D*I);G=(g-val*D*p*a**(p-2)*u)/(D*I*m);return val,G-V.T @ (V @ G)
def best(S,C,T=14,seed=0):
    rng=np.random.default_rng(seed);M=S['M'];j=np.arange(M+1);res=(9,None)
    for it in range(T):
        if it<10:w=np.exp(-((j-rng.choice([0,0,1,3,.2*M,.5*M]))/rng.choice([1,2,4,8]))**2/2)
        else:w=rng.normal(size=M+1)
        q=minimize(J,w,args=(S,C),jac=True,method='L-BFGS-B',options=dict(maxiter=6000,maxfun=9000,ftol=1e-14,gtol=1e-11,maxcor=40))
        if q.fun<res[0]:u=q.x-S['V'].T @ (S['V'] @ q.x);res=(q.fun,u/np.abs(u).max())
    return res
if __name__=="__main__":
    p=float(sys.argv[1])
    for q in (1.2,1.5,2.):
        bot=(math.sqrt(q)-1)**2;top=(math.sqrt(q)+1)**2;kp=q+1-q**(1/p)-q**(1-1/p)
        for fr in (.25,.5):
            D=bot+fr*(top-bot);out=[]
            for M in (10,20,40,80,160):
                S=setup(M,q,D,p);v,u=best(S,0.);v2,_=best(S,.75);out.append('M=%d(L=%d,low %d): %.3f/%.3f'%(M,S['L'],S['low'],v,v2))
            print('p %g q %.2f D=%.3f (spectrum %.3f..%.3f; limit k_p/D = %.4f): U with C=0 / C=.75:  %s'%(p,q,D,bot,top,kp/D,'  '.join(out)),flush=True)
