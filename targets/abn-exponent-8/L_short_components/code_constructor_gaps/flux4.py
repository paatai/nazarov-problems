# Curated by Paata Ivanisvili
# (PF'): f = ab - (l1-l2)U_S/2, l1 >= l2.  Is int_{f>s}|D|f <= 2 l2 |{f>s}| ?  [then A <= max f + (l1-l2)|S|/2 <= |S||T|/2: N = 2 complete]
import sys, time, math, numpy as np
from flux2 import gram, ratio
from flux import klog
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); t=float(sys.argv[3]); out=[]
while time.time()-T0<float(sys.argv[2]):
    M=rng.integers(1,4); L=rng.exponential(size=M)+.1; L/=L.sum(); G=rng.exponential(size=M)*.2+.02; x=0; S=[]
    for i in range(M): S.append((round(x,3),round(x+L[i],3))); x+=L[i]+G[i]
    l1=rng.uniform(.52,.85); g=np.exp(rng.uniform(np.log(.003),np.log(.6))); T=[(0,round(l1,3)),(round(l1+g,4),round(1+g,4))]; l1=T[0][1]; l2=T[1][1]-T[1][0]
    if S[-1][1]>1.8: continue
    h=.01; c=(S[0][0]+S[-1][1])/2; X=(S[-1][1]-S[0][0])*1.2; xg=c+np.arange(-X,X+h/2,h)+h/7; o,N=gram(S,T,t,xg); W1,W2,La,a=o.T; ab=La-(W1+W2)/2; k,_=klog(S,[(0,1.)],t,xg); u=(k-math.log(t))/(2*math.pi*t); f=ab-.5*(l1-l2)*u; rf=ratio(f,xg,2*l2,h,mm=.06,smin=.1); out.append((rf[0],f.max()/l2,a.max(),ratio(a,xg,1.,h)[0],l1,g,S))
out.sort(key=lambda z:-z[0]); print("t=%g, %d pairs: largest flux quotient of f %.3f; largest max f/(2 l2 |S|/2) %.3f"%(t,len(out),out[0][0],max(z[1] for z in out)))
for z in out[:5]: print("  quotient %.3f  max f/(l2|S|) %.3f  A %.3f  flux quotient of a %.3f  l1 %.3f gap %.4f S %s"%(z[:6]+([tuple(map(float,q)) for q in z[6]],)))
