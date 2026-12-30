# Curated by Paata Ivanisvili
# one-point version: constants C(Y), R(Y) and the resulting absolute constant
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
def ellx(r): return np.log(.5+r) if r>.5 else 0.
def Jcost(a,b):   # J=[a,b] in coordinates x; base point 0: mean >= -v - cost
    if a>=0: return np.log(b/(b-a)) if a>0 else 0.
    if b<=0: return np.log(-a/(b-a)) if b<0 else 0.
    return 0.
def layer(w,rs,side):  # weight w(r) on r>0 (unimodal), lower bound of int w u : -(v*mass + extra); return extra via superlevel sets
    W=w(rs); top=W.max(); lv=np.linspace(0,top,4001)[1:]; ex=0.
    k=W.argmax()
    for L in (lv[1:]+lv[:-1])/2:
        i=np.nonzero(W>=L)[0]; r1,r2=rs[i[0]],rs[i[-1]]
        if side=='sym': a,b=.5-r2,.5+r2
        elif side=='left': a,b=.5-r2,.5-r1
        else: a,b=.5+r1,.5+r2
        ex+=(b-a)*max(0,Jcost(a,b))*(lv[1]-lv[0])
    return ex
def consts(Y):
    k=lambda r:(r*r-Y*Y)/(r*r+Y*Y)**2/np.pi
    O=2*quad(lambda r:k(r)*ellx(r),max(Y,.5),np.inf,limit=300)[0]*Y
    rs=np.linspace(0,Y,6001); In=layer(lambda r:np.maximum(-k(r),0),rs,'sym')*Y
    w=lambda r:2*Y*r/(r*r+Y*Y)**2/np.pi
    O1=quad(lambda r:w(r)*ellx(r),.5,np.inf,limit=300)[0]*Y
    rs=np.concatenate([np.linspace(0,5*Y,12001),np.geomspace(5*Y,400,3000)[1:]])
    I1=max(layer(w,rs,'left'),layer(w,rs,'right'))*Y
    return O,In,O1,I1
if __name__=="__main__":
    for Y in (.5,.6,.7,.8,.9,1.,1.2,1.5): print("Y=%.2f  O=%.4f In=%.4f | O1=%.4f I1=%.4f | C=v/pi+%.4f  R=v/pi+%.4f"%((Y,)+tuple(consts(Y))+(sum(consts(Y)[:2]),sum(consts(Y)[2:]))))
