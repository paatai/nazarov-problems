# Curated by Paata Ivanisvili
# scan: p_n(v) = b_n e^{-lam v} + B_n (1-e^{-lam v}), B_n = sum_i g_i r_i^n ; need R_n>=0 and S>=0 (m=2,n=1,i=1)
import numpy as np, itertools
r0=.75+.25j; s2=np.sqrt(2)
A1,C1=0.6767766952966369,0.030330085889910652
def K_of(al):
    b1=al*A1+(2*s2-(1+s2)*al)*C1; return .5+1j*(1.5-2*b1)
n=np.arange(0,161); vg=np.concatenate([[0],np.geomspace(.003,400,160)])
def Rmin(al,lam,g,r):
    K=K_of(al); b=np.real(2*K*r0**n); B=sum(gi*ri**n for gi,ri in zip(g,r)); h=B-b; e=np.exp(-lam*vg)[:,None]; v=vg[:,None]; N=n[1:]
    R=N*(B[:-1]-B[1:])+e*(N*(h[1:]-h[:-1])+2*lam*h[1:]-v*lam*(1+4*lam)*h[1:])
    # normalise by n(B_{n-1}-B_n)
    q=R/(N*(B[:-1]-B[1:])); i=np.unravel_index(q.argmin(),q.shape); return q.min(),N[i[1]],vg[i[0]]
ph=np.linspace(-np.pi/4,np.pi/4,41)[:,None]; rr=np.geomspace(.03,300,70)[None,:]; a=rr*np.cos(ph); bb=rr*np.sin(ph)
def Sr(rho,t): return (1-rho**2)*t*(a*a-2*rho*a*bb+bb*bb+(1-rho**2)*t*t)**(-1.5)
def Smin(al,lam,g,r):
    K=K_of(al); L=np.sqrt(1+4*lam); S=L*np.real(2*K*Sr(r0,L))+sum(gi*(Sr(ri,1.)-L*Sr(ri,L)) for gi,ri in zip(g,r)); W=(1+rr**2)**1.5*S
    i=np.unravel_index(W.argmin(),W.shape); return W.min(),float(ph[i[0],0]),float(rr[0,i[1]])
if __name__=='__main__':
    best=[]
    for al in (1.1,1.2,1.3,1.4,1.5):
        for lam in (.05,.1,.2,.3,.5,.8,1.2,2.):
            for r in ((.8,),(.85,),(.9,),(.95,),(.98,)):
                q=Rmin(al,lam,(1.,),r)
                if q[0]>-.3:
                    s=Smin(al,lam,(1.,),r); best.append((min(q[0],s[0]),al,lam,r,q,s))
    best.sort(key=lambda z:-z[0])
    for z in best[:12]: print([np.round(z[0],4)],z[1:4],'R',np.round(z[4],3),'S',np.round(z[5],3))
