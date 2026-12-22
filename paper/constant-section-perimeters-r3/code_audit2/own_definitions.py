# Curated by Paata Ivanisvili
# Independent implementation of the paper's DEFINITIONS (3.4),(3.5),(3.9)-(3.12),(4.1)-(4.3); derivatives by sympy; nothing is taken from (4.5)-(4.7) or from the programs of the paper.
import os, numpy as np, sympy as sp
ANC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../anc/')
PI=np.pi
cert={}
for l in open(ANC+'certificate.txt'):
    if l[0]!='#' and l.strip():
        n,v=l.split(); cert[n]=int(v)/2**22
c2=cert['c2']
y,a,b,X=sp.symbols('y a b X',real=True); T=sp.exp(y)-1; rho=sp.exp(y); s=sp.sqrt(1+a**2)
def pol(nm): return sum(cert.get(f'{nm}_{k}',0)*T**k for k in range(4))
h={1:pol('h1'),3:pol('h3')}; hm={(m,j):pol(f'h{m}{j}') for m in (0,1,3) for j in (1,2)}; F=pol('F'); nd,nq=pol('nud'),pol('nuq')
w0=(rho*T-2*F*T-nd*T**2)/2; u0=w0+2*F*T-nq*T**2/2; P1=X/(1+X); Pj=[P1,P1**2,1-1/sp.sqrt(1+X)]
Phi=u0+sum(pol(f'phi{j+1}')*Pj[j] for j in range(3)); Th=w0+sum(pol(f'th{j+1}')*Pj[j] for j in range(3))
Gt=[-rho*a]+[h[m]*a*(s**-m-1) for m in (1,3)]+[hm[m,j]*a*s**-m*b**(2*j) for m in (0,1,3) for j in (1,2)]
Gs=sum(Gt); L=lambda e,v: sp.lambdify(v,e,'numpy',cse=True)
fG=[L(sp.diff(Gs,t),(y,a,b)) for t in (y,a,b)]; fF=[L(sp.diff(F,y,k),(y,)) for k in range(3)]
fPhi=[L(e,(y,X)) for e in (Phi,sp.diff(Phi,y),sp.diff(Phi,X))]; fTh=[L(e,(y,X)) for e in (Th,sp.diff(Th,y),sp.diff(Th,X))]; fnu=[L(e,(y,)) for e in (c2-nd-nq,nq,nd)]
def kern(yy,aa,bb,Qtt,Qnt,Qnn,dQ,trQ,Qvv,XX):
    """the function G of (4.2)"""
    r=np.exp(yy); ss=np.sqrt(1+aa*aa); E=r*(bb**2*(2+3*aa**2)/ss+(1+bb**2)/ss**3*Qtt-2*aa*bb*(1/ss+1/ss**3)*Qnt-dQ/ss**3)
    g=[f(yy,aa,bb) for f in fG]; tot=c2*(r*ss-1)-E+g[0]*aa+g[1]*(1+aa*aa-Qtt)+g[2]*(aa*bb-Qnt)
    f0,f1,f2=(f(yy) for f in fF); return tot+(f2+3*f1)*aa**2*bb**2-f1*aa**2-2*f0-4*f1*aa*bb*Qnt+f1*aa**2*Qnn+2*f0*((1+XX)*trQ-Qvv)-2*f0*dQ
def local(yy,XX,trQ,Qvv,dQ):
    """third term of (4.3) and the integrands of (3.9),(3.10)"""
    r=np.exp(yy); p,py,pX=(f(yy,XX) for f in fPhi); t,ty,tX=(f(yy,XX) for f in fTh); f0=fF[0](yy)
    return -f0*((2*r-1)*XX-r*(XX*trQ-Qvv)), py*XX+2*pX*(XX+XX**2-Qvv)+p*(2+XX-trQ), (2*t+ty+2*(1+XX)*tX)*(XX*trQ-Qvv)+t*trQ-2*(t+XX*tX)*dQ
