# Curated by Paata Ivanisvili
# A real test of Lemmas 11.4 and 11.5: w = w0 - dw with dw having poles 0.25 below the strips, so that alpha_l = O(m) at the boundary
import numpy as np, time, sys
from fractions import Fraction as F
from formal import formal
from onestep import *
from wbar import Wbar
def run(eps,M,mm,rho=0.5,K=7,J=32,Q=26,usez=True,Xw=8.0,ups=True,only=None):
    s=Setup(eps,M); nu=s.nu; X=int(Xw/nu); H={1:s.H1,2:s.H2}; wb=Wbar(s.X,eps,M+7)
    gx,gw=np.polynomial.legendre.leggauss(Q); gt=(gx+1)/2; gw=gw/2
    fr=np.concatenate([np.arange(J)/J,gt]); u=slice(0,J); g=slice(J,J+Q)
    n=np.arange(-X,X+1)[:,None]; om=1/np.cosh(nu*(n+fr)); core=(abs(n[:,0])*nu<4.0)
    n1=int(round(xi1/nu)); d0=0.25
    # poles of dw : S_1^0(n1+0.3 - i(H1+d0)), S_2^0(0.7 - i(H2+d0))
    c1=Theta(s.xi0(1,np.array([0.3]),H[1]+d0,X)[X+n1,0]); c2=Theta(s.xi0(2,np.array([0.7]),H[2]+d0,X)[X,0])
    amp={1:1.0+0.4j,2:-0.7+0.9j}
    if only==1: amp[2]=0
    if only==2: amp[1]=0
    def dw(th,s2):
        r=0
        for c,A in ((c1,amp[1]),(c2,amp[2])):
            A=A/np.sin(c)**2
            r=r+A/np.tan(th-c)+np.conj(A)/np.tan(th-np.conj(c))-A/np.tan(-th-c)-np.conj(A)/np.tan(-th-np.conj(c))
        return mm*nu*0.5*s2*r       # size about mm on the boundary lines
    lines={}
    def ups_f(i,x): return nu**2*0.5*np.tanh(nu*x)*np.cos(2*np.pi*x)*np.exp(-2*np.pi*H[i])*2 if ups else 0*x
    def ups_d(i,x):
        if not ups: return 0*x
        e=nu**2*np.exp(-2*np.pi*H[i])
        return e*(nu/np.cosh(nu*x)**2*np.cos(2*np.pi*x)-2*np.pi*np.tanh(nu*x)*np.sin(2*np.pi*x))
    def get(i,h):       # xi and dxi/dx for S_i=S_i^0(x+ups_i(x))
        k=(i,round(h,9))
        if k not in lines:
            x=n+fr-1j*h; y=s.flowxi(s.xi0(i,fr,h,X),ups_f(i,x),i,n=1); lines[k]=(y,s.ratio(y,i)*(1+ups_d(i,x)))
        return lines[k]
    up=lambda A: np.vstack([A[1:],A[-1:]]); dn=lambda A: np.vstack([A[:1],A[:-1]])
    def E(i,h):
        x,_=get(i,h); th=Theta(x); s2=1/np.cosh(x)**2
        if not ups: return (1 if i==1 else -1)*wb(th,s2)+dw(th,s2)
        e=ee[i](up(th)-th)-ee[i](th-dn(th))-s.w0(th)+dw(th,s2); e[:2]=0; e[-2:]=0; return e
    def dS(i,h): x,d=get(i,h); return d/np.cosh(x)
    m=max((abs(E(i,H[i]))/om**2)[core].max() for i in (1,2))
    hh={i:H[i]-rho/2 for i in (1,2)}
    node={1:Theta(get(1,hh[1])[0][X+n1,g]),2:Theta(get(2,hh[2])[0][X,g])}
    hl={i:H[i]-0.875*rho for i in (1,2)}; k=np.arange(1,K+1)
    def coef(v,l): c=np.fft.fft(v)/J; return np.array([c[kk]*np.exp(2*np.pi*kk*(hh[l]-hl[l])) for kk in k])
    al={l:(dS(l,hl[l])*E(l,hl[l])).sum(0)[u] for l in (1,2)}
    rhs={l:coef(al[l],l) for l in (1,2)}
    def zfun(a):
        dens={i:(a[i][None,:]*np.exp(2j*np.pi*gt[:,None]*k[None,:])).sum(1) for i in (1,2)}
        def z(th,s2):
            r=0
            for i in (1,2):
                for q in range(Q):
                    c=node[i][q]; A=gw[q]*dens[i][q]*1j/(2*np.pi)/np.sin(c)**2
                    r=r+A/np.tan(th-c)+np.conj(A)/np.tan(th-np.conj(c))-A/np.tan(-th-c)-np.conj(A)/np.tan(-th-np.conj(c))
            return 0.5*s2*r
        return z
    a={i:rhs[i].copy() for i in (1,2)}; hist=[]; nrm=max(abs(rhs[l]).sum() for l in (1,2))
    for it in range(7):
        z=zfun(a); r={}
        for l in (1,2):
            x,d=get(l,hl[l]); x=x[:,u]; v=(d[:,u]/np.cosh(x)*z(Theta(x),1/np.cosh(x)**2)).sum(0); r[l]=rhs[l]-coef(v,l)
        hist.append(max(abs(r[l]).sum() for l in (1,2))/nrm)
        for l in (1,2): a[l]=a[l]+r[l]
    z=zfun(a); zz=z if usez else (lambda th,s2:0*th)
    zmax=max((abs(zz(Theta(get(i,hl[i])[0]),1/np.cosh(get(i,hl[i])[0])**2))/om**2)[core].max() for i in (1,2))
    out={}
    for i in (1,2):
        h=H[i]-rho; x,d=get(i,h); th=Theta(x); sp=d/np.cosh(x); G=sp*(zz(th,1/np.cosh(x)**2)-E(i,h))
        tot=G.sum(0); mism=abs(tot).max()/abs(G).sum(0).max()
        left=np.cumsum(G,0); p=np.where(n<=0,left,left-left[-1])
        b=eep[i](up(th)-th)*sp*up(sp); q=p/b; q[-3:]=0; q[:2]=0
        cs=np.cumsum(q,0); left2=cs-q; tau=0.5*left2-0.5*(cs[-1]-left2)
        # S(x+tau): Taylor with the exact flow of S_i^0 in the variable x+ups
        X0=n+fr-1j*h; y0=s.xi0(i,fr,h,X); y=s.flowxi(y0,ups_f(i,X0+tau)+tau,i,n=1); thn=Theta(y); s2=1/np.cosh(y)**2
        err=ee[i](up(thn)-thn)-ee[i](thn-dn(thn))-s.w0(thn)+dw(thn,s2)-zz(thn,s2)
        old=ee[i](up(th)-th)-ee[i](th-dn(th))-s.w0(th)+dw(th,1/np.cosh(x)**2)
        out[i]=dict(old=(abs(old)/om**2)[core].max(),tau=abs(tau).max(),mism=mism,new=(abs(err)/om**2)[core].max(),odd=abs(tau[:,0]+np.conj(tau[::-1,0])).max()/abs(tau).max())
    return dict(m=m,hist=hist,zmax=zmax,nu=nu,out=out,alpha=max(abs(al[l]).max() for l in (1,2)))
def show(r,rho=.5):
    nu=r['nu']; m=r['m']
    print('  m=%.2e residual of a->coeff: %s'%(m,' '.join('%.0e'%x for x in r['hist'][:4])),' '.join('| fam %d: old %.2e new %.2e new/old^2 %.1e defect %.0e tau %.1e'%(i,r['out'][i]['old'],r['out'][i]['new'],r['out'][i]['new']/r['out'][i]['old']**2,r['out'][i]['mism'],r['out'][i]['tau']) for i in (1,2)))
    sys.stdout.flush()
if __name__=='__main__':
    for eps,M in ((0.03,7),):
        for mm in (1e-5,1e-6,1e-7):
            print('eps',eps,'M',M,'amplitude',mm); show(run(eps,M,mm,ups=False))
    print('ups'); show(run(0.03,7,1e-6,ups=True))
    print('without z'); show(run(0.03,7,1e-6,ups=False,usez=False))
