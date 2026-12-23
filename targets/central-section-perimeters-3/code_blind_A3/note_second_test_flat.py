"""Floating-point examples for NOTE_B_general.md, Section 7, limit of many small facets. Not a proof.
V=|x|^2/2+W convex on R^2, W periodic. T=-<det D^2V-1,|grad|^{-1}W>, H=<|grad|W,W>. V=smoothed maximum of affine functions (Laguerre cells)."""
import numpy as np
n=160; x=np.arange(n)/n; X,Y=np.meshgrid(x,x,indexing='ij'); k=np.fft.fftfreq(n,1/n)*2*np.pi; KX,KY=np.meshgrid(k,k,indexing='ij'); K=np.hypot(KX,KY); Ki=np.divide(1,K,out=np.zeros_like(K),where=K>0)
def ratio(p,c,eps):
    E=np.array([(cj-.5*((X-a%1-i)**2+(Y-b%1-j)**2))/eps for (a,b),cj in zip(p,c) for i in (-1,0,1) for j in (-1,0,1)]); M=E.max(0); W=eps*(M+np.log(np.exp(E-M).sum(0))); W-=W.mean(); F=np.fft.fft2(W); d=lambda m: np.fft.ifft2(m*F).real
    a,b,c_=d(-KX*KX),d(-KY*KY),d(-KX*KY); H=(d(K)*W).mean(); return 1-((a*b-c_**2)*d(Ki)).mean()/H,(1+.5*(a+b)-np.hypot(.5*(a-b),c_)).min()
print('T/H and min eigenvalue of D^2V'); print('  one square cell           %.4f %.3f'%ratio([(.5,.5)],[0],.006))
print('  minimiser, 6 cells        %.4f %.3f'%ratio([[.886,.894],[.657,.784],[.725,.117],[.196,.465],[.531,.965],[.795,.62]],[-.0509,-.05,-.0478,.0605,-.0509,-.1062],.0058))
print('  minimiser, 5 cells        %.4f %.3f'%ratio([[.06,.38],[.576,.678],[.075,.97],[.894,.16],[.238,.18]],[.0017,.1123,-.0048,0,.0027],.0069))
rng=np.random.default_rng(0); q=[]
for _ in range(40): m=int(rng.integers(2,12)); q.append(ratio(rng.random((m,2)),.02*rng.normal(size=m),.004)[0])
print('  40 random configurations  T/H between %.4f and %.4f'%(min(q),max(q)))
