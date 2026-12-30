# Curated by Paata Ivanisvili
# Is S(Pi K) <= S(K) for ALL K in K_+^3 ?  Test: f_K = rho + narrow bump of mass w and width eps at the two poles (bodies of revolution, d=3).
# All integrals are one-dimensional; Gauss-Legendre on graded panels.
import numpy as np
gl_x,gl_w=np.polynomial.legendre.leggauss(40)
def panels(pts):
    X=[];W=[]
    for a,b in zip(pts[:-1],pts[1:]):
        X.append((b-a)/2*gl_x+(a+b)/2);W.append((b-a)/2*gl_w)
    return np.concatenate(X),np.concatenate(W)
def graded(a,b,c,eps,n=12):
    # panels on [a,b] refined at c (an end point) with first scale eps
    L=b-a; s=[0]+[eps*k/3 for k in (1,2,3)]+list(eps*np.geomspace(1.5,L/eps,n*max(1,int(np.log10(L/eps)))))
    s=np.array(s); s=s[s<=L*(1+1e-12)]; s[-1]=L
    return a+s if c==a else np.sort(b-s)
def bump(phi,eps): return np.where(phi<eps,2/(np.pi*eps**2)*(1-(phi/eps)**2),0.0)
def line(eta,eps):  # integral of the bump along a line at distance eta
    return np.where(np.abs(eta)<eps,8/(3*np.pi)*np.maximum(eps**2-eta**2,0)**1.5/eps**4,0.0)
def line2(eta,eps): # with weight s^2
    a2=np.maximum(eps**2-eta**2,0); return np.where(np.abs(eta)<eps,2/(np.pi*eps**4)*(2*a2**2.5*(1/3-1/5)),0.0)
def profile(phi,w,f):
    # nodes phi increasing on (0,pi/2) with weights w, density f: returns r,z,h
    # r^2/2=int_0^phi f sin cos ; z=int_phi^{pi/2} f sin^2/r ; cumulative sums at nodes by panelwise spectral integration
    m=len(gl_x);P=len(phi)//m
    V=np.polynomial.legendre.legvander(gl_x,m-1)
    inv=np.linalg.inv(V)
    # integration matrix from -1 to node
    I=np.zeros((m,m))
    for k in range(m):
        c=np.zeros(m);c[k]=1
        ci=np.polynomial.legendre.legint(c,lbnd=-1)
        I[:,k]=np.polynomial.legendre.legval(gl_x,ci)
    I=I @ inv
    def cum(y):
        out=np.empty_like(y);acc=0
        for p in range(P):
            sl=slice(p*m,(p+1)*m);h=w[sl].sum()/2
            out[sl]=acc+h*(I @ y[sl]);acc+=(w[sl]*y[sl]).sum()
        return out,acc
    c1,tot=cum(f*np.sin(phi)*np.cos(phi));r=np.sqrt(2*c1)
    c2,tot2=cum(f*np.sin(phi)**2/r);z=tot2-c2
    return r,z,r*np.sin(phi)+z*np.cos(phi)
def Sval(phi,w,f,h):
    W=w*np.sin(phi)*4*np.pi   # both half spheres
    v=(W*f*h).sum()/3
    return (W*f*h*np.log(f*h**4)).sum()/(3*v)-2*np.log(v),v
def run(rho,mass,eps,verbose=False):
    phi,w=panels(np.unique(np.concatenate([graded(0,np.pi/4,0,eps),np.linspace(np.pi/4,np.pi/2,12)])))
    f=rho(np.cos(phi))+mass*bump(phi,eps)
    r,z,h=profile(phi,w,f);SK,vK=Sval(phi,w,f,h)
    W=w*np.sin(phi)*4*np.pi; q1=(W*mass*bump(phi,eps)*h).sum()/(3*vK)
    # L=Pi K
    al,wa=panels(np.unique(np.concatenate([np.linspace(0,np.pi/4,12),graded(np.pi/4,np.pi/2,np.pi/2,eps)])))
    tau,wt=panels(np.linspace(0,np.pi/2,14))
    c=np.abs(np.sin(tau)[None,:]*np.sin(al)[:,None])
    fr=rho(c)
    M1=4*(fr*np.cos(tau)**2*wt).sum(1);M2=4*(fr*np.sin(tau)**2*wt).sum(1)
    eta=np.pi/2-al
    M1b=2*mass*line2(eta,eps);M2b=2*mass*line(eta,eps)
    g=(M1+M1b)*(M2+M2b)
    rl,zl,k=profile(al,wa,g);SL,vL=Sval(al,wa,g,k)
    # check h_L from Cauchy at the pole: k(0)=1/2 int |x3| f
    k0=0.5*(W*np.cos(phi)*f).sum()
    # m1: P(X1 in bump)= mass*2*h_{Pi L}(e3)/(3|L|), h_{Pi L}(e3)=1/2 int |a.e3| g
    hPL=0.5*(wa*np.sin(al)*4*np.pi*np.cos(al)*g).sum(); m1=2*mass*hPL/(3*vL)
    return SK,SL,q1,m1,k0,(k[0],zl[0])
if __name__=='__main__':
    ball=lambda t:1+0*t
    a=run(ball,0.0,0.05);print('ball: S(K),S(PiK)',a[0],a[1],'exact',-2*np.log(4*np.pi/3))
    print('check h_L(pole):',run(ball,2.0,0.01)[4:])
    for name,rho in (('rho=1',ball),('rho=.05+(1-t^2)^4',lambda t:.05+(1-t*t)**4),('rho=.05+exp(-((t-.6)/.1)^2)',lambda t:.05+np.exp(-((np.abs(t)-.6)/.1)**2)),('rho=.05+exp(-((t-.8)/.1)^2)',lambda t:.05+np.exp(-((np.abs(t)-.8)/.1)**2)),('rho=.02+exp(-((t-.3)/.1)^2)',lambda t:.02+np.exp(-((np.abs(t)-.3)/.1)**2))):
        for mass in (0.1,0.5,1,2,4,8):
            r1=run(rho,mass,1e-3)
            print('%-30s mass %.1f q1 %.4f m1 %.4f  m1-q1 %+.4f  S(K)-S(PiK) at eps=1e-3: %.4f'%(name,mass,r1[2],r1[3],r1[3]-r1[2],r1[0]-r1[1]))
