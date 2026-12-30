# Curated by Paata Ivanisvili
# two intervals E=[a,b]u[c,1], base 0:  G1 = g_E(0) + omega_0(E_-) * max_gap g_E  versus log(4/|E|) and arccosh(2/|E|-1)
import numpy as np
xg,wg=np.polynomial.legendre.leggauss(60)
def chebint(f,p,q): # int_p^q f(x)/sqrt((x-p)(q-x)) dx
    th=(np.arange(200)+.5)*np.pi/200; x=(p+q)/2+(q-p)/2*np.cos(th); return np.mean(f(x))*np.pi
def halfint(f,p,q,end): # int_p^q f(x)/sqrt|x-end| dx, end = p or q ; substitution x=end+-r^2
    L=np.sqrt(q-p); r=(xg+1)/2*L; x=(p+r*r) if end==p else (q-r*r); return np.sum(wg*f(x))*L  # dx=2r dr, /r ->2 dr ; weight wg*L/2*2
def data(a,b,c):
    P=lambda x:np.abs((x-1.))
    gap0=chebint(lambda x:1/np.sqrt((x-a)*(1-x)),b,c); gap1=chebint(lambda x:x/np.sqrt((x-a)*(1-x)),b,c); cs=gap1/gap0
    f=lambda x:1/np.sqrt((b-x)*(c-x)*(1-x))
    g0=halfint(lambda x:(cs-x)*f(x),0.,a,a); w0=1-halfint(f,0.,a,a)/gap0
    gm=halfint(lambda x:(cs-x)/np.sqrt((x-a)*(c-x)*(1-x)),b,cs,b)
    return g0,w0,gm
if __name__=="__main__":
    rng=np.random.default_rng(1); worst=[]
    for it in range(200000):
        e=np.sort(rng.random(3)**rng.choice([.3,1,2,4])); a,b,c=e
        if rng.random()<.3: a*=rng.random()
        if min(a,b-a,c-b,1-c)<1e-4: continue
        g0,w0,gm=data(a,b,c); d=b-a+1-c; G=g0+w0*gm; worst.append((G-np.log(4/d),G-np.arccosh(2/d-1),d,a,b,c,g0,w0,gm))
    W=np.array(worst); i=np.argsort(-W[:,0])[:8]; print("samples",len(W)," number with G1>log(4/d):",int((W[:,0]>0).sum())); print(np.round(W[i],4)); i=np.argsort(-W[:,1])[:4]; print("vs Chebyshev:"); print(np.round(W[i],4))
