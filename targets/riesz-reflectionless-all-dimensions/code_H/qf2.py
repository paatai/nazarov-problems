# Curated by Paata Ivanisvili
# several H terms: H = sum_i C_i (|y-a_i|^2+t_i)^(-q)
import qf
from qf import *
TERMS=[(.05,1.,1.4)]
def dst(Y,a): return (x1(Y)+1-a)**2+Y[:,2]
def Hf(P,Y): return sum(C*(( X_(Y) if a==1 else W_(Y) if a==0 else dst(Y,a))+t)**-P.q for C,a,t in P.H)
def Hstar(P,Y):
    X=X_(Y);W=W_(Y); return W**(-P.s/4)*sum(C*((X if a==1 else np.ones_like(X) if a==0 else 1-2*a*(x1(Y)+1)+a*a*W)+t*W)**-P.q for C,a,t in P.H)
def gf(P,Y): X=X_(Y); return (P.s-1)*np.expm1(.5*P.e*lW(Y))*X**-P.p+Hstar(P,Y)
class Par2(Par):
    def __init__(o,s,H): Par.__init__(o,s,0.,0.); o.H=H
def Htail(P,tau): return sum(C*((1-a)**2+tau+t)**-P.q for C,a,t in P.H)
def tailK(P,Y,T):
    q,p=P.q,P.p; X=X_(Y); a=(X+T)**-q; I=(T**(q-1)*(X**-q-a)-T*X**-p*(T**-q-a))/(2*q); J=((X+T)**(1-q)-X**(1-q))/(1-q)
    u=(GX+1)/2;w=GW/2;tau=T*u**3;dt=3*T*u*u*w; return I+(Hf(P,Y)*J+((Htail(P,tau)*dt)[None]*(X[:,None]+tau[None])**-q).sum(1))/(4*q)
def tailE(P,T):
    q=P.q; u=(GX+1)/2;w=GW/2;tau=T*u**3;dt=3*T*u*u*w; return (3-2**(2-q))/(2*q*(1-q))+(Htail(P,tau)[:,None]*dt[:,None]*dt[None]*(tau[:,None]+tau[None])**-q).sum()/(2*q)
qf.Hf=Hf; qf.gf=gf; qf.tailK=tailK; qf.tailE=tailE
