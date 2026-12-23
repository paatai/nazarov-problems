# Curated by Paata Ivanisvili
# Radon curve near the disc (non-elliptic, K=-K): is there any lambda for which every chord tangent to lambda*K is bisected by the tangency point?
import numpy as np
# Build a Radon curve: choose h on [0,pi/2] quarter, second quarter by polarity+rotation: rho(phi+pi/2)=c/h(phi)
N=20000; q=np.linspace(0,np.pi/2,N+1); e=0.03
h=1+e*(np.sin(2*q)**4)*np.cos(2*q+0.4); h1=np.gradient(h,q,edge_order=2)
X1=np.stack([h*np.cos(q)-h1*np.sin(q),h*np.sin(q)+h1*np.cos(q)],1)           # quarter of the curve with normals in [0,pi/2]
c=1.0; r2=c/h; X2=np.stack([r2*np.cos(q+np.pi/2),r2*np.sin(q+np.pi/2)],1)      # quarter given by its radial function
P=np.vstack([X1[:-1],X2[:-1]]); P=np.vstack([P,-P]); print('closing gaps',np.abs(X1[-1]-X2[0]).max(),np.abs(X2[-1]+X1[0]).max())
ang=np.unwrap(np.arctan2(P[:,1],P[:,0])); rad=np.hypot(P[:,0],P[:,1])
def rho(b): return np.interp((b-ang[0])%(2*np.pi)+ang[0],np.append(ang,ang[0]+2*np.pi),np.append(rad,rad[0]))
f=np.linspace(0,2*np.pi,721)[:-1]; T=np.stack([np.cos(f),np.sin(f)],1); V=P@T.T; k=V.argmax(0); H=V.max(0); X=P[k]
print('Radon check h(phi)rho(phi+pi/2): spread',np.ptp(H*rho(f+np.pi/2)))
for lam in (0.02,0.1,0.3,0.5,1/np.sqrt(2),0.9):
    m=lam*X; t=np.stack([-np.sin(f),np.cos(f)],1)
    def end(s):
        lo=np.zeros(len(f)); hi=np.full(len(f),3.0)
        for _ in range(50):
            mid=(lo+hi)/2; y=m+s*mid[:,None]*t; ins=np.hypot(y[:,0],y[:,1])<rho(np.arctan2(y[:,1],y[:,0])); lo=np.where(ins,mid,lo); hi=np.where(ins,hi,mid)
        return lo
    a,b=end(1),end(-1); print('lambda=%.4f  max |right half - left half| = %.5f'%(lam,np.abs(a-b).max()))
