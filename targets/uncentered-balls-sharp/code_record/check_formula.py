# Independent numerical check (plane) of
#   (A)  int_U f = int_U avg_{B(a,d)} f dm(a),              m = (1/n) Laplacian of psi = (|a|^2-d(a)^2)/2,
#   (B)  s^2 int_U avg_{B(a,sd)} f dm = int_U f + (s^2-1) int_U avg_{dB(a,sd)} f da ,   s > 0,
#   (C)  int_U avg_{dB(a,sd)} f da >= (1+s)^{-1} int_U f ,
# for an irregular region U on a grid (d = exact Euclidean distance transform, m = five-point Laplacian of psi)
# and f = indicator of a disc; averages over discs and circles by the exact lens and arc formulas.
import numpy as np
from scipy.ndimage import distance_transform_edt as edt
rng=np.random.default_rng(1)
N=900; h=2.4/N
x=(np.arange(N)+.5)*h-1.2
X,Y=np.meshgrid(x,x,indexing='ij')
U=((X**2/1.0+Y**2/0.5)<1)|((np.abs(X-.35)<.45)&(np.abs(Y-.3)<.65))
U&=~(((X+.45)**2+(Y-.1)**2)<.12**2)
U&=~((np.abs(X-.4)<.05)&(np.abs(Y+.1)<.2))
d=edt(U)*h
psi=(X**2+Y**2-d**2)/2
L=np.zeros_like(psi)
L[1:-1,1:-1]=(psi[2:,1:-1]+psi[:-2,1:-1]+psi[1:-1,2:]+psi[1:-1,:-2]-4*psi[1:-1,1:-1])
print('min of the discrete Laplacian of psi on U (convexity): %.2e'%(L[U].min()/h**2),flush=True)
a1=X[U]; a2=Y[U]; da=d[U]; ma=L[U]/2; area=len(da)*h*h
print('m(U)/|U| = %.4f'%(ma.sum()/area),flush=True)
def lens(D,R,w):   # area of the intersection of discs with radii R, w and distance D of the centres
    c1=np.clip((D**2+R**2-w**2)/(2*np.maximum(D,1e-15)*R),-1,1); c2=np.clip((D**2+w**2-R**2)/(2*np.maximum(D,1e-15)*w),-1,1)
    A=R**2*np.arccos(c1)+w**2*np.arccos(c2)-.5*np.sqrt(np.maximum((-D+R+w)*(D+R-w)*(D-R+w)*(D+R+w),0))
    return np.where(D>=R+w,0,np.where(D<=np.abs(R-w),np.pi*np.minimum(R,w)**2,A))
def arc(D,R,w):    # fraction of the circle with radius R that lies in the disc with radius w, distance D
    return np.where(D>=R+w,0,np.where(D+R<=w,1,np.where(D<=np.abs(R-w),0,np.arccos(np.clip((D**2+R**2-w**2)/(2*np.maximum(D,1e-15)*R),-1,1))/np.pi)))
print('   s   y0            w     left      right     ratio   | (C): (1+s)*int avg_circle / int_U f')
for s in (.5,1.,1.25,1.6,2.5,6.):
    for y0,w in (((.1,.25),.12),((-.8,.1),.05),((.7,.85),.08),((1.0,.0),.1),((-.45,.25),.06)):
        D=np.hypot(a1-y0[0],a2-y0[1]); F=((D<w).sum())*h*h
        R=s*da
        left=s*s*(ma*lens(D,R,w)/(np.pi*R**2)).sum(); circ=arc(D,R,w).sum()*h*h
        print(' %.2f (%5.2f,%5.2f) %.2f  %.5f  %.5f  %.4f  | %.3f'%(s,*y0,w,left,F+(s*s-1)*circ,left/(F+(s*s-1)*circ),(1+s)*circ/F),flush=True)
