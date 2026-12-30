# Curated by Paata Ivanisvili
# illustration: SQG_kappa with an imposed steady flow V=grad^perp psi_b, psi_b=-(Ab/2) sin X sin 2Y, odd in Y (wall Y=0).
# P=(0,pi/2) (not on a line of oddness) makes the front on X=0, which runs into the wall at O=(0,0).
import numpy as np, sys, scipy.fft as sf
N=int(sys.argv[1]); kap=float(sys.argv[2]); J=float(sys.argv[3]); m=float(sys.argv[4]); Ab=float(sys.argv[5]); T=float(sys.argv[6]); xp=float(sys.argv[7]); out=sys.argv[8]
x=np.arange(N)*2*np.pi/N; X,Y=np.meshgrid(x,x,indexing='ij')
k=sf.fftfreq(N,1/N); kr=np.arange(N//2+1); KX,KY=np.meshgrid(k,kr,indexing='ij'); K=np.hypot(KX,KY); Ki=np.where(K>0,1/np.maximum(K,1e-30),0)
de=(np.abs(KX)<N/3)&(KY<N/3)
F=lambda f: sf.rfft2(f,workers=1); G=lambda f: sf.irfft2(f,s=(N,N),workers=1)
V1=Ab*np.sin(X)*np.cos(2*Y); V2=-(Ab/2)*np.cos(X)*np.sin(2*Y)
S=lambda s: np.tanh(s)
SX=S(np.sin(X)/xp); Yp=S(np.sin(Y)/xp)
th=(-(J/2)*SX+m)*Yp
N0=np.hypot(G(1j*KX*F(th)),G(1j*KY*F(th))).max()
h=F(th)*de
def rhs(h):
    u=G(-1j*KY*Ki*h)+V1; v=G(1j*KX*Ki*h)+V2
    return -F(u*G(1j*KX*h)+v*G(1j*KY*h))*de, max(np.abs(u).max(),np.abs(v).max())
t=0; nxt=0; f=open(out+'.txt','w')
while t<T:
    k1,um=rhs(h); dt=min(0.45*(2*np.pi/N)/um,0.02); E=np.exp(-kap*K*dt/2)
    k2,_=rhs(E*(h+dt/2*k1)); k3,_=rhs(E*h+dt/2*k2); k4,_=rhs(E*E*h+dt*E*k3)
    h=E*E*(h+dt/6*k1)+dt/3*E*(k2+k3)+dt/6*k4; t+=dt
    if t>=nxt:
        nxt+=0.1
        # wall quantities by spectral evaluation on Y=0: u1 on wall, compression -d_Y u2 = d_X u1
        u1=G(-1j*KY*Ki*h)+V1; w=u1[:,0]; g=np.hypot(G(1j*KX*h),G(1j*KY*h)); th=G(h)
        i=np.arange(-N//6,N//6); ww=w[i]; z=np.where((ww[:-1]<=0)&(ww[1:]>0))[0]
        if len(z):
            q=z[np.argmin(np.abs(i[z]))]; i0=i[q]; Xs=(i0+(-ww[q])/(ww[q+1]-ww[q]))*2*np.pi/N; SO=(ww[q+1]-ww[q])*N/(2*np.pi)
            col=th[i0,:N//8]; dY=2*np.pi/N; p=np.argmax(np.abs(np.gradient(col))[:N//16]);
            gy=G(1j*KY*h)[i0,0]
            cont=[round(float(col[int(round(s*(kap/SO)/dY))]),3) if int(round(s*(kap/SO)/dY))<N//8 else None for s in (3,10,30)]
        else: Xs=SO=gy=np.nan; cont=None
        im=np.unravel_index(g.argmax(),g.shape)
        f.write("t=%.2f N/N0=%.2f kapN/(N0)=%.4f at (%.3f,%.3f) | O: X=%.4f strain=%.2f gradY=%.2f width/dx=%.1f content at 3,10,30 widths %s\n"%(t,g.max()/N0,kap*g.max()/N0,x[im[0]] if im[0]<N//2 else x[im[0]]-2*np.pi,x[im[1]],Xs,SO,gy,(kap/SO)/(2*np.pi/N) if SO==SO else 0,cont)); f.flush()
np.save(out+'.npy',G(h)[np.r_[-N//8:N//8]][:,:N//6].astype(np.float32))
