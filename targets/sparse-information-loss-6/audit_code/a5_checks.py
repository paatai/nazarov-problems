# Curated by Paata Ivanisvili
# Independent checks for n028_A5: (1) the splitting (2.3) for general symmetric D (exact, symbolic, n=2,3); (2) Lemma 1 (b), (c) for Phi by exact
# second derivatives on a fine grid of angles, m = 2,...,40; (3) Lemma 5 for the flat weight prod(1+eta cos 4^j x), n = 1, m = 2:
# sup t|DF|/P for small t is proportional to eta, uniformly in the number J of factors.
import sympy as sp, numpy as np
for n in (2,3):
    r=range(n); D=sp.Matrix(n,n,lambda i,j: sp.Symbol('d%d%d'%(min(i,j),max(i,j)))); pi=sp.Matrix(sp.symbols('g1:%d'%(n+1))); Pt,Q=sp.symbols('Pt Q')
    a=sp.Symbol('a'); M=sp.Matrix(n,n,lambda i,j: sp.Symbol('m%d%d'%(min(i,j),max(i,j)))); w=sp.Matrix(sp.symbols('w1:%d'%(n+1)))
    tr=D.trace(); D2=D*D; Q0=a*(pi.dot(pi)-Pt*tr)+sum(M[i,j]*(pi[i]*pi[j]-Pt*D[i,j]) for i in r for j in r)+w.dot(D*pi-tr*pi)
    Nn=tr*D-D2; L=D*pi-tr*pi
    Qp=a*(pi.dot(pi)+sum(D[i,j]**2 for i in r for j in r))+sum(M[i,j]*(pi[i]*pi[j]+D2[i,j]) for i in r for j in r)
    NN=sum(((a if i==j else 0)+M[i,j])*Nn[i,j] for i in r for j in r)+w.dot(L)
    print('n',n,'(2.3):',sp.expand((Q0-Qp-Q*(a*tr+sum(M[i,j]*D[i,j] for i in r for j in r))-NN).subs(Pt,-tr-Q))==0)
worst=9e9; wP=9e9
for m in list(range(2,13))+[20,40]:
    q=1/m; th=np.linspace(1e-6,np.pi/2,20001); z=np.exp(1j*th); P=np.cos(th); rh=np.sin(th)
    # Phi=|F|^q+Re z^q; derivatives of Re z^q through the analytic function z^q
    d1=q*z**(q-1); d2=q*(q-1)*z**(q-2)
    PP=q+q*(q-2)*P**2+d2.real; rr=q+q*(q-2)*rh**2-d2.real; r1=q*rh-d1.imag; Ph=q*P+d1.real
    A=PP+rr; B=PP+r1/rh; worst=min(worst,(A/q**2).min(),(B/q**2).min()); wP=min(wP,(Ph/(q*np.sin(q*np.pi/2))).min())
print('Lemma 1: min A/q^2, B/q^2 = %.6f (must be >= 1), min Phi_P/(q sin(q pi/2)) = %.6f (>= 1)'%(worst,wP))
def flat(eta,J,m=2):
    # periodic Riesz product; u(x,s) by Fourier; data by the heat formula at many x and t
    Kmax=int(4**J*1.4)+1; Nn=2*Kmax+2; x=np.arange(Nn)*2*np.pi/Nn; f=np.ones(Nn)
    for j in range(J+1): f=f*(1+eta*np.cos(4**j*x))
    fh=np.fft.rfft(f)/Nn; k=np.arange(len(fh)); xs=np.linspace(0,2*np.pi,37)[:-1]+.013; E=np.exp(1j*np.outer(xs,k)); mult=np.where(k==0,1,2)
    out=0
    for t in np.exp(np.linspace(np.log(.3/4**J),np.log(1.5),14)):
        ls=np.linspace(np.log(t*t)-7,np.log(t*t)+16,900); s=np.exp(ls); w=s*(ls[1]-ls[0]); G=np.exp(-np.outer(k**2,s))
        c=(fh*mult)[:,None]*G; u=(E @ c).real; ux=(E @ (1j*k[:,None]*c)).real; uxx=(E @ (-(k**2)[:,None]*c)).real
        kk=.5*t*s**-1.5*np.exp(-t*t/(4*s)); gg=s**-.5*np.exp(-t*t/(4*s)); dk=kk*(1/t-t/(2*s))
        P=(kk*u**m*w).sum(1); Pt=(dk*u**m*w).sum(1); Px=(kk*m*u**(m-1)*ux*w).sum(1); Dd=-(gg*(m*(m-1)*u**(m-2)*ux**2+m*u**(m-1)*uxx)*w).sum(1)
        out=max(out,(t*np.sqrt(Pt**2+Px**2+Dd**2)/P).max())
    return out,(f.mean()*(1/f).mean())
for eta in (.4,.2,.1,.05): print('eta',eta,[('J=%d'%J,'sup t|DF|/P = %.3f'%flat(eta,J)[0],'<f><1/f> = %.3f'%flat(eta,J)[1]) for J in (1,3,5)])
