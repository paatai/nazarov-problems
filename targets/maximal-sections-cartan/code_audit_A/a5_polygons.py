# Curated by Paata Ivanisvili
# Fifth report, bodies without smoothness (S_3-invariant convex polygons): relation of order 8, Lemma 30, expansion of the maximum, and every inequality of Sections 4-7.
import numpy as np, sympy as sp, pickle, os, tempfile      # run a5_exact.py first
from numpy.polynomial.legendre import leggauss
from scipy.spatial import ConvexHull
from math import comb
z,h,tau,v=sp.symbols('z h tau v'); D=pickle.load(open(os.path.join(tempfile.gettempdir(),'a5_exact.pkl'),'rb')); loc={'z':z,'h':h,'tau':tau,'v':v}
psi=[sp.Poly(sp.sympify(p,locals=loc),z,h,tau) for p in D['psi'][1:]]; Lk=[float(sp.sympify(p)) for p in D['L'][1:]]
Apol=[[(m,float(c)) for m,c in sp.Poly(sp.sympify(p,locals=loc),z,h).terms()] for p in D['Apol']]
phi=[[float(c) for c in sp.Poly(sp.sympify(p,locals=loc),v).all_coeffs()[::-1]] for p in D['phi']]
psi=[[(m,float(c)) for m,c in p.terms()] for p in psi]; UoC=5/2048.; U=1.0; CW=U/UoC
G,wG=leggauss(30); rng=np.random.default_rng(23)
def clip(p0,p1):
    lo,hi=0.0,1.0
    for sg in (1,-1):
        f0=p0[0]-sg*np.sqrt(3)*p0[1]; f1=p1[0]-sg*np.sqrt(3)*p1[1]
        if f0<=1e-13 and f1<=1e-13: return None
        if f0<-1e-13 and f1>0: lo=max(lo,f0/(f0-f1))
        if f1<-1e-13 and f0>0: hi=min(hi,f0/(f0-f1))
    return (p0+(p1-p0)*lo,p0+(p1-p0)*hi) if hi-lo>1e-13 else None
def body(amp,k):
    ps=np.pi/6*(2*rng.random(k)-1); r=1+amp*(rng.random(k)-0.5); P=[]
    for q,rr in zip(ps,r):
        for j in range(3):
            for ang in (q,np.pi/3-q): P.append((rr*np.cos(ang+2*np.pi*j/3),rr*np.sin(ang+2*np.pi*j/3)))
    P=np.array(P); V=P[ConvexHull(P).vertices]; X=[];E=[];d=[];sl=[];seg=[]
    for i in range(len(V)):
        s=clip(V[i],V[(i+1)%len(V)])
        if s is None or s[0][0]<0 or s[1][0]<0 or np.hypot(*(s[1]-s[0]))<1e-12: continue
        A,B=s; X.append(A[0]+(B[0]-A[0])*(G+1)/2); E.append(A[1]+(B[1]-A[1])*(G+1)/2); d.append((B[1]-A[1])/2*wG); sl.append(np.full(len(G),(B[0]-A[0])/(B[1]-A[1])))
    return [np.concatenate(q) for q in (X,E,d,sl)]
def ev(c,x): return sum(a*x**(2*j) for j,a in enumerate(c[::2]))
L31=[0.]*8; worst=dict(rel=0,lem30=0,R=0,chain=0,L30q=9,exp=0); n=0; t0m=t1m=0
S_=lambda I,Z,E: I(421*Z**11+2257.2*Z**10*E**2+3168*Z**9*E**4)
for it in range(3000):
    X,E,d,sl=body([0.01,0.1,0.4,0.8,1.3][it%5],int(rng.integers(1,8))); Z=np.maximum(X*X-3*E*E,0); I=lambda f:float((f*d).sum())
    w=-sl; vv=E/X; Lam=X*sl+E; r=E*E/np.maximum(Z,1e-300)
    # P_K(u_eps): 1/2 C_W int pi^8 f_(k)(N) ds, N ds = (1,-xi') d eta, f_(k)(N) = N_xi phi_k(w); pi = xi z
    Pk=[0.5*CW*I((X*Z)**8*ev(p,w)) for p in phi]; Ak=[U*sum(c*I(Z**a*E**b) for (a,b),c in p) for p in Apol]
    W=[p-a for p,a in zip(Pk,Ak)]; rel=W[0]-sum(l*x for l,x in zip(Lk,W[1:]))
    ph=[c*float(1/UoC) for c in phi[0]]; dph=lambda x: sum(2*j*a*x**(2*j-1) for j,a in enumerate(ph[::2]) if j)
    PA=U/2*I((X*Z)**8*(ev(ph,w)-ev(ph,vv)-dph(vv)*(w-vv)))
    if PA<1e-9*Ak[0]: continue
    n+=1; worst['rel']=max(worst['rel'],abs(rel)/Ak[0]*1.0); worst['lem30']=max(worst['lem30'],abs(PA-W[0])/Ak[0])
    Eps=I(X**6*Z**8*Lam**2/(1+r)); 
    pt=[np.zeros(9) for _ in range(4)]
    for k in range(4):
        for (a,b,j),c in psi[k]: pt[k][j]+=c*I(Z**a*E**b)
    f=lambda k,x,m=0: np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(pt[k],m)) if m else np.polynomial.polynomial.polyval(x,pt[k])
    S=-pt[0][2]; J=-pt[0][1]; T0=-J/(2*S); T1=f(1,T0,1)/(2*S)
    N=[f(0,T0),f(1,T0),f(2,T0)+S*T1**2,f(3,T0)+f(2,T0,1)*T1+.5*f(1,T0,2)*T1**2]
    H=sum(Lk[k]*f(k,T0) for k in range(4)); tot=sum(l*x for l,x in zip(Lk,N))*U
    assert H<=8*Eps*(1+1e-9)+1e-15 and PA>=14*U*Eps*(1-1e-9) and abs(T0)<=2.61*(Eps/S)**.5*(1+1e-9) and abs(T1)<=14.7*(Eps/S)**.5*(1+1e-9) and tot<=13.04*U*Eps*(1+1e-9),(H/Eps,PA/Eps,T0*(S/Eps)**.5,T1*(S/Eps)**.5,tot/Eps)
    M=[I(Z**(11-j)*E**(2*j)) for j in range(5)]
    zm=Z.max(); i10,i9,i92=I(Z**10),I(Z**9),I(Z**9*E*E)          # z_m from below (nodes); (b) and (c) are tested with it
    qs=[M[1]/M[0]*231/17,M[2]/M[1]*15/2,M[3]/M[2]*63/13,M[4]/M[3]*84/25,i92/i10*105/8,zm*i10/M[0]*21/23,zm*i9/i10*19/21,T0**2*40/zm]; L31=[max(p,q) for p,q in zip(L31,qs)]
    worst['R']=max(worst['R'],tot/PA); worst['L30q']=min(worst['L30q'],PA/(14*U*Eps)); worst['chain']=max(worst['chain'],tot/(13.04*U*Eps)); t0m=max(t0m,abs(T0)*(S/Eps)**.5); t1m=max(t1m,abs(T1)*(S/Eps)**.5)
    if it%300==0:      # expansion of the maximum, polynomials in tau of degree 8
        out=[]
        for sg in (1e-2,5e-3,2.5e-3):
            c=sum(pt[k]*sg**k for k in range(4)); x=T0
            for _ in range(60): x-=np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(c))/np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(c,2))
            out.append((np.polynomial.polynomial.polyval(x,c)-sum(N[k]*sg**k for k in range(4)))/sg**4)
        print('body %4d: [max - sum_{k<=4} N_k sigma^k]/sigma^5 / N_1 at sigma = .01,.005,.0025:'%it,[float('%.5g'%(o/N[0])) for o in out],' tot/(P-A)(q) = %.4f'%(tot/PA))
print('polygons:',n); print('relation of order 8: largest |l_8(P_K-A_K)|/A_K(q) =',worst['rel'],'; (P_K-A_K)(q) from the law of t against (U/2) int xi^6 z^8 Lambda^2 B:',worst['lem30'])
print('largest sum L_k N_k U/(P_K-A_K)(q) =',round(worst['R'],4),'(0.94 proved, 1 needed); smallest (P-A)/(14 U E) =',round(worst['L30q'],4),'; largest total/13.04 =',round(worst['chain'],4),'; |tau0|,|tau1| in units (E/S)^(1/2) at most',round(t0m,3),round(t1m,3),'(2.61, 14.7)')
print('Lemma 31, largest left side/right side: (a)',[round(q,4) for q in L31[:5]],'(b)',[round(q,4) for q in L31[5:7]],'(c)',round(L31[7],4)); assert max(L31)<=1+1e-9
