# Curated by Paata Ivanisvili
# Quotient LHS/RHS of (I) of constructor_A5, directly from the Legendre series (2.1); floating point, no closed formula.
import numpy as np, sys
J=int(sys.argv[1]) if len(sys.argv)>1 else 3000
def leg(nmax,x):
    P=np.empty((nmax+1,len(x))); P[0]=1; P[1]=x
    for n in range(1,nmax): P[n+1]=((2*n+1)*x*P[n]-n*P[n-1])/(n+1)
    return P
# nodes in a: composite Gauss on graded mesh
g,wg=np.polynomial.legendre.leggauss(6)
br=np.concatenate(([0],np.geomspace(2e-3,0.3,25),np.linspace(0.3,np.pi/2,40)[1:]))
a=np.concatenate([(br[i]+br[i+1])/2+(br[i+1]-br[i])/2*g for i in range(len(br)-1)])
wa=np.concatenate([(br[i+1]-br[i])/2*wg for i in range(len(br)-1)])
s=np.sin(a); om=np.cos(a)**3*(3+1/s**2)*wa
PA=leg(J,s)                                   # J+1 x K
fg=np.concatenate(([0],np.geomspace(1e-5,0.05,150),np.linspace(0.05,np.pi/2,900)[1:])); sg=np.sin(fg)
n=3*np.arange(1,J+1)+1
def Wtab(x):
    P=leg(3*J+2,x); return (P[n-1]-P[n+1])/(2*n+1)[:,None]
W0=Wtab(np.array([0.0]))
Wp=(Wtab(sg)-W0)/2; Wm=(Wtab(-sg)-W0)/2       # D_s = 1/2 sum v_j P_j(s) [w_n(sigma)-w_n(0)]/(2n+1)
def quotient(Psi,Ts):
    psi=Psi/3; X=np.cos(Psi); PX=leg(J+1,np.array([X]))[:,0]
    v=PX[0:J]-PX[2:J+2]
    M=(v[:,None]*PA[1:]).T                    # K x J
    D=np.concatenate((M @ Wp,M @ Wm),axis=1); S=np.concatenate((sg,-sg))
    b=3/16*np.sin(3*psi); be=3/(4*np.pi)*(1-.4*np.cos(6*psi)); h=(1-np.cos(3*psi))/8-3/(4*np.pi)*(psi-np.sin(6*psi)/15)
    D1=np.maximum(D[:,len(sg)-1],D[:,-1]); r=[]
    for T in Ts:
        d=np.arctan(T)
        E=(T*(D-2*h*S**2)-be*S**2+b*S**4).max(axis=1)
        E=np.maximum(E,T*(D1-4*h)-(be-b))
        Q=319/320*(1-np.cos(d))-3/320*(np.cos(6*(psi+d))-np.cos(6*psi)*np.cos(d)+6*np.sin(6*psi)*np.sin(d))
        r.append((om @ E)/(b/np.cos(d)*Q))
    return r
if __name__=='__main__':
    fr=[0.004,0.02,0.05,0.1,0.2,0.35,0.5,0.7,0.85,1.0]
    print('delta as fraction of pi/3-psi:',fr)
    for Psi in [0.02,0.05,0.1,0.2,0.4,0.7,1.0,1.3,1.6,1.9,2.1,2.3,2.5,2.7,2.8,2.9,3.0,3.08,3.12]:
        dm=(np.pi-Psi)/3
        print('%.3f'%Psi,' '.join('%.4f'%q for q in quotient(Psi,[np.tan(f*dm) for f in fr])),flush=True)
