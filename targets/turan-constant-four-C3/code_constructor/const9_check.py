# Curated by Paata Ivanisvili
# check of the elementary inequality (6.13) of constructor_C3.md on a grid of cells (upper bounds on every cell):
# min( halves bound , linear bound ) <= log 9
import numpy as np
A1,Y,q,k0=2.7,5.0,3.98,1.15
def bA(mu,B,s): return 1+.5*np.log((np.sqrt(4*mu*mu+s*s/12)+B/4)*(np.sqrt(4*mu*mu+7*s*s/12)+3*B/4))
def bL(mu,B,s):
    a=2*mu+1e-300; b=s+B; return ((a+b)*np.log(a+b)-a*np.log(a))/b
hs=0.004; worst=-9; arg=None; split=-9
for a in np.arange(0,8,hs):
    b=a+hs; top=1+3*b/(4*np.pi); n=int(np.ceil(top/hs)); e0=np.arange(n)*hs; e1=e0+hs
    mu=np.maximum(top-e0,0); B=(A1+mu)/Y+q*e1+k0*b
    r=np.minimum(bA(mu,B,b),bL(mu,B,b))-.5*np.log(1+a*a/4); i=r.argmax()
    if r[i]>worst: worst=r[i]; arg=(round(a,3),round(e0[i],3))
print("largest cell value on 0<=s<=8: %.5f at"%worst,arg," log 9 = %.5f"%np.log(9))
s=8.; top=1/s+3/(4*np.pi); ee=np.arange(0,top,5e-5); m_=top-ee; Bb=A1/(Y*s)+m_/Y+q*(ee+5e-5)+k0
print("s>=8: %.5f"%(np.minimum(bA(m_,Bb,1.),bL(m_,Bb,1.)).max()+np.log(2)))
# where is each bound needed (s=1,2,3,5)
for s in (.5,1,2,3,5,8):
    top=1+3*s/4/np.pi; e=np.linspace(0,top,2001); mu=top-e; B=(A1+mu)/Y+q*e+k0*s; g=.5*np.log(1+s*s/4)
    okA=bA(mu,B,s)-g<=np.log(9); okL=bL(mu,B,s)-g<=np.log(9)
    print("s=%.1f A ok for e in [0,%.3f], L ok for e >= %.3f (top %.3f), values at e=0: %.4f %.4f"%(s,e[okA].max() if okA.all() else e[~okA].min(),e[okL].min(),top,bA(mu[0],B[0],s)-g,bL(mu[0],B[0],s)-g))
