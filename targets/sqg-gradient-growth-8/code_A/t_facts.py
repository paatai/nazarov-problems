# Curated by Paata Ivanisvili
# test of (F2), (F3): U_R.e >= 0.72 and 0 <= int_{Q_R}(d_x'+d_y')G dz' <= 0.03 for |z| <= R/8; and of K_s >= 0
import numpy as np
R=8.0; rng=np.random.default_rng(3)
def der(x,y,X,Y):
    a=((x-X)**2+(y-Y)**2)**-1.5; b=((x+X)**2+(y-Y)**2)**-1.5; c=((x-X)**2+(y+Y)**2)**-1.5; d=((x+X)**2+(y+Y)**2)**-1.5
    Gx=(-(x-X)*a+(x+X)*b+(x-X)*c-(x+X)*d)/(2*np.pi); Gy=(-(y-Y)*a+(y-Y)*b+(y+Y)*c-(y+Y)*d)/(2*np.pi)
    GX=((x-X)*a+(x+X)*b-(x-X)*c-(x+X)*d)/(2*np.pi); GY=((y-Y)*a-(y-Y)*b+(y+Y)*c-(y+Y)*d)/(2*np.pi)
    return Gx,Gy,GX,GY
# polar grid around z for the principal value, cut to Q_R
def ints(x,y):
    r=np.exp(np.linspace(np.log(1e-4),np.log(2.2*R),3000)); th=(np.arange(720)+.5)*2*np.pi/720
    rr,tt=np.meshgrid(r,th,indexing='ij'); X=x+rr*np.cos(tt); Y=y+rr*np.sin(tt)
    m=(X>0)&(Y>0)&(X*X+Y*Y<R*R); Gx,Gy,GX,GY=der(x,y,X,Y); w=rr*rr*(2*np.pi/720)*(np.log(2.2*R)-np.log(1e-4))/2999
    return ((Gx+Gy)*m*w).sum(),((GX+GY)*m*w).sum()
lo=9;hi=(9,-9)
for k in range(60):
    t=rng.uniform(0.02,np.pi/2-0.02); s=R/8*rng.uniform(.05,1); a,b=ints(s*np.cos(t),s*np.sin(t)); lo=min(lo,a); hi=(min(hi[0],b),max(hi[1],b))
print("min U_R.e =%.3f (need 0.72);  range of (F3): %.4f .. %.4f (need [0,0.03])"%(lo,*hi))
x,y,X,Y=rng.uniform(0,3,(4,10**6)); Gx,Gy,GX,GY=der(x,y,X,Y); K=Gx+Gy+GX+GY; print("min K_s on 10^6 random pairs: %.2e"%K.min())
