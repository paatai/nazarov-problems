# Curated by Paata Ivanisvili
# own floating point evaluation of (Q0),(Q1),(Q2), from the text of NOTE_A4 Sections 4, 5
import numpy as np
D='/agent/repos/nazarov-problems/targets/central-section-perimeters-3/code_A4/'
def load(fn=D+'certificate.txt'):
    v=np.loadtxt(fn); mu=v[0]; h=v[1:5]; g=v[5:17].reshape(3,4); P=v[17:29].reshape(3,4); e=v[29:41].reshape(3,4)
    return mu,h,g,P,e
NP=128; psi=np.arange(NP)*np.pi/NP; c=np.cos(psi); s=np.sin(psi)
def hatmat(phi):
    m=np.arange(1,NP//2); # cos/sin coefficients by trapezoid
    Cm=2/NP*np.cos(2*np.outer(m,psi)); Sm=2/NP*np.sin(2*np.outer(m,psi))
    return (np.cos(2*np.outer(phi,m))*m)@Cm+(np.sin(2*np.outer(phi,m))*m)@Sm
def funcs(cert,y,X):
    mu,h_,g_,P_,e_=cert; r=np.exp(y); w=r-1
    h=np.polyval(h_[::-1],y); hp=np.polyval((h_[1:]*[1,2,3])[::-1],y)
    g=[g_[0,j]+g_[1,j]*y+g_[2,j]*y*y for j in range(4)]; gp=[g_[1,j]+2*g_[2,j]*y for j in range(4)]
    x_=X/(1+X); Y=np.array([1,y,y*y]); Yp=np.array([0,1,2*y]); K=np.array([1,x_,x_**2,x_**3]); Kp=np.array([0,1,2*x_,3*x_**2])/(1+X)**2
    F=Y@P_@K; Fy=Yp@P_@K; FX=Y@P_@Kp; e=Y@e_@K; ey=Yp@e_@K; eX=Y@e_@Kp
    C=np.sqrt(1+X*c*c); xi2=X*c*c; m=np.mean
    gam=[c*c*xi2**(j-1)*((2*j+1)*C**(-2*j)-2*j*xi2*C**(-2*j-2)) for j in (1,2,3,4)]
    Sg=sum(g[j]*gam[j] for j in range(4))
    z0n=-r*s*s/C+mu*r*c*c/(1+C)+sum(gp[j-1]*c*c*xi2**j*C**(-2*j) for j in (1,2,3,4))+Sg*C*C
    z0=z0n+.5*hp*X*s*s*c*c+2*h*X*s*s*c*c-.5*h*c*c*(1+X*s*s)
    z11=-1.5*h*s*s*c*c-Sg*c*c
    z22=-2*r*s*s*C**-3+h*(2*s*s*c*c+.5*c**4)-Sg*s*s
    z12=-2*r*s*c*C**-3+h*(2*s*c*(c*c-s*s)-c**3*s)-2*Sg*c*s
    zd=-r*c*c*(1+C+C*C)/(C**3*(1+C))
    l0=w*m(z0n)+w/16*(hp*X+h*(4+3*X))+.5*r*(2*r-1)+.5*r*w+X*Fy+(2+X)*F+2*(1+X)*(F+X*FX)
    k1=m(c*c*(C+2)/(C*(1+C)**2))
    l11=-.5*r*w*k1-3/16*w*h-w*m(Sg*c*c)+.5*e-3*F-2*X*FX
    l22=-.5*r*w*k1+.5*r*(4*r-3)*m(2/(C*(1+C)))-(1+X)*r*w*m(c*c*(2*C+1)/(C**3*(1+C)**2))-2*r*w*m(s*s*C**-3)-w*h/16-w*m(Sg*s*s)+.5*e+.5*X*(2*e+ey)+(1+X)*(e+X*eX)-F
    ld=-2*e-X*eX
    return l0,l11,l22,ld,z0,z11,z22,z12,zd
Lt=np.loadtxt(D+'lower_table.txt')
def L(y,EO=.04): return np.interp(y,Lt[:,0],Lt[:,1])-EO
from closed import sigf_v
def U(r,x,EU=0.): return sigf_v(r,x)+EU
NPH=1024; phi=(np.arange(NPH)+.5)*np.pi/NPH; HM=hatmat(phi)
def Nf(z,Uv,Lv):
    zh=HM@z; return np.mean(np.minimum((Uv-Lv)*zh,0))    # constants do not matter: use A-L in [0,U-L]
def margins(cert,y,X,EU=0.,EO=.04,nb=60,Ufun=None):
    r=np.exp(y); l0,l11,l22,ld,z0,z11,z22,z12,zd=funcs(cert,y,X); mu=cert[0]
    Uv=(Ufun or U)(r,np.sqrt(X)*np.abs(np.cos(phi)),EU); Lv=L(y,EO)
    q0=l0+Nf(z0,Uv,Lv); q2=ld+Nf(zd,Uv,Lv); q1=[]
    for b in np.arange(nb)*np.pi/nb:
        cb,sb=np.cos(b),np.sin(b); q1.append(l11*cb*cb+l22*sb*sb+Nf(z11*cb*cb+z22*sb*sb+z12*sb*cb,Uv,Lv))
    return q0,(1+mu)*(r-1)**2,min(q1),q2
