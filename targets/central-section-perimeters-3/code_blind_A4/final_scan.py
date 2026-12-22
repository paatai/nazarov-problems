"""Floating-point scan of the final inequalities (Proposition 4; not used in the proof), independent of certificate_check.cpp: coefficients from the formulas of Section 4,
worst function A from (7.1) with the tables planar_lower.txt and planar_upper.txt, at random points (rho,X) and 49 directions psi. Usage: final_scan.py seed points"""
import numpy as np, math, sys, os
PI=np.pi; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),''); EPS=1. # EPS=0: local part, EPS=1: with the kernel
NP=256; phi=np.arange(NP)*PI/NP; c,s=np.cos(phi),np.sin(phi); jj=np.abs(np.fft.fftfreq(NP,1/NP)); J=lambda h: np.fft.ifft(np.fft.fft(h)*jj).real/(2*PI)
cert=[(l.split()[0],int(l.split()[1]),int(l.split()[2]),float(l.split()[3])) for l in open(D+'certificate.txt') if l[0]!='#']
def F(w,X,Qee,Qex,Q22):
    rho=1+w; x=np.sqrt(X); q=x*c; p=-x*s; Z=1+q*q; det=Qee*Q22-Qex**2; Qtt=Qee*c*c+2*Qex*c*s+Q22*s*s; Quu=Qee*s*s-2*Qex*c*s+Q22*c*c; Qtu=-Qee*c*s+Qex*(c*c-s*s)+Q22*c*s
    pair=lambda h: h.mean()*w+EPS*J(h); m=lambda i:(w**i,(i*w**(i-1) if i else 0.)*rho)
    dd=1+X-Qee-(1+X)*Q22+det
    Phi=lambda F_,Fy,FX: Fy*X+2*FX*(X+X*X-X*Qee)+F_*(2+X-Qee-Q22); Psi=lambda F_,Fy,FX: (2*F_+2*X*FX)*dd-F_*X+Fy*X*(1-Q22)
    tot=pair(-rho*(Z**.5-Z**-1.5*det+3*p*p*Qtt*Z**-2.5)); g=w+w*w; gy=(1+2*w)*rho; tot+=Phi(g,gy,0)+Psi(-g/2,-gy/2,0)
    for nm,i,k,co in cert:
        a,a1=m(i)
        if nm=='lam1': t=pair(rho*Z**.5)-w
        elif nm=='fs':
            a2=((i*(i-1)*w**(i-2) if i>1 else 0.)*rho+(i*w**(i-1) if i else 0.))*rho; kf=2*a*(-Z+Z*Quu+(1+p*p)*Qtt-2*q*p*Qtu-det)+a2*q*q*p*p+4*a1*q*p*(q*p-Qtu)-a1*q*q*(1+p*p-Quu)+2*a*q*q; b,b1=m(i+1); t=a*X*(rho*(1-Q22)+w)-pair(kf)+Psi(-b,-b1,0)
        elif nm in 'GH':
            tt=q*q/Z
            if nm=='G': G=q*tt**k; Gq=tt**k*(1+2*k/Z); Gp=0*q
            else: r=k+1; G=q*p*p*Z**-r; Gq=p*p*(Z**-r-2*r*q*q*Z**(-r-1.)); Gp=2*q*p*Z**-r
            t=pair(a1*G*q+a*Gq*(Z-Qtt)+a*Gp*(q*p-Qtu))
        elif nm=='kd': b,b1=m(i+2); t=Phi(-b,-b1,0)+Psi(b/2,b1/2,0)
        elif nm=='kc': b,b1=m(i+2); t=Phi(-b,-b1,0)
        else: u=X/(1+X); tr=(a*u**k,a1*u**k,a*k*u**(k-1)/(1+X)**2); t=Phi(*tr) if nm=='Phi' else Psi(*tr)
        tot+=co*t
    return tot

LO=[list(map(float,l.split()[:4])) for l in open(D+'planar_lower.txt') if 'verified' in l]; lx=[LO[0][0]]+[r[1] for r in LO]; ly=[LO[0][2]]+[r[3] for r in LO]
HI=[list(map(float,l.split())) for l in open(D+'planar_upper.txt') if l[0]!='#']; hx=np.array([r[0] for r in HI]); H=np.array([r[1:] for r in HI])
R0=math.sqrt(PI*PI/4-1); r0=.5778
def rstar(s):
    a,b=r0,min(1,s)
    for _ in range(60):
        m=(a+b)/2
        if math.sqrt(max(0,s*s-m*m))+s*math.asin(min(1,m/s))<PI/2:a=m
        else:b=m
    return a
def Xmax(p): r2=r0 if p<1 else max(r0,rstar(math.sqrt(PI*PI/4-p*p))); return max(0,min((p/r0)**2-1,(p/r2)**2))
def osc(p,X):
    q=math.sqrt(X)*abs(c); i=min(max(np.searchsorted(hx,p)-1,0),len(hx)-2); t=(p-hx[i])/(hx[i+1]-hx[i]); k=np.minimum((q/.16).astype(int),H.shape[1]-2); u=q/.16-k
    h=(1-t)*((1-u)*H[i,k]+u*H[i,k+1])+t*((1-u)*H[i+1,k]+u*H[i+1,k+1]); return h-np.interp(p,lx,ly)
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); mn=[9,9,9]; at=[0,0,0]
def parts(w,X,*Q):
    global EPS
    EPS=0.; L=F(w,X,*Q); L=float(np.mean(L)); EPS=1.; return L,F(w,X,*Q)-L
for t in range(n):
    p=r0+(R0-r0)*rng.random(); Xm=Xmax(p); X=Xm*(rng.random()**2 if t%2 else 1-rng.random()**3*.3); 
    if X<1e-5: continue
    w=p-1; o=osc(p,X); assert o.min()>0
    z=parts(w,X,0,0,0); a=parts(w,X,1,0,0); e=parts(w,X,0,0,1); b=parts(w,X,0,1,0); d=parts(w,X,1,0,1)
    # c0, cee, c22, cdet, cex (det=-1 for Qex=1)
    c0=z; ce=(a[0]-z[0],a[1]-z[1]); c2=(e[0]-z[0],e[1]-z[1]); cd=(d[0]-a[0]-e[0]+z[0],d[1]-a[1]-e[1]+z[1]); cx=(b[0]-z[0]+cd[0],b[1]-z[1]+cd[1])
    inf=lambda L,K: L-(np.maximum(-K,0)*o).sum()*2*PI/NP
    v=[inf(*c0)/X-.002, min(inf(C*C*ce[0]+C*Z*cx[0]+Z*Z*c2[0],C*C*ce[1]+C*Z*cx[1]+Z*Z*c2[1]) for C,Z in [(math.cos(x),math.sin(x)) for x in np.linspace(0,PI,49)])/X, inf(*cd)/X]
    for k in range(3):
        if v[k]<mn[k]: mn[k]=v[k]; at[k]=(round(p,4),round(X,4))
print('points',n,'smallest (c0-tX)/X %.5f at %s, C/X %.5f at %s, c4/X %.5f at %s'%(mn[0],at[0],mn[1],at[1],mn[2],at[2]))
