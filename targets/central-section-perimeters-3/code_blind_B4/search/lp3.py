from lp2 import *
import sys
rt=np.array([.57,.6,.7,.8,.9,.95,1.,1.03,1.06,1.1,1.13,1.16,1.2,1.21,1.2114]); dt=np.array([.026,.02,-.02,-.069,-.128,-.161,-.196,-.218,-.24,-.258,-.222,-.17,-.083,-.024,-.01])
lowL=lambda r:-np.interp(r,rt,dt)
rT=np.array([.57,1.,1.05,1.1,1.15,1.2,1.2114]); dT=np.array([0,0,-.10,-.22,-.133,-.015,0]); lowT=lambda r:-np.interp(r,rT,dT)
def active(B,pts,bx,r,top=25):
    t,z,data=r; out=[]
    for ip,(rho,x) in enumerate(pts):
        loc,ker,lo,hi=data[ip]; L=z@loc; K=np.tensordot(z,ker,1); val=L+np.where(K>0,K*lo,K*hi).sum(-1); nl=np.abs(K).sum(-1)*(hi-lo)[0]/2
        val[0]-=t*x*x; sc=(x*x+(rho-1)**2+1e-3)
        out.append((val[0]/sc,rho,x,'C0',val[0],nl[0]))
        for i,o in enumerate(B.oms): out.append((val[1+i],rho,x,f'Q{np.degrees(o):.0f}',val[1+i],nl[1+i]))
        out.append((val[-1],rho,x,'det',val[-1],nl[-1]))
    out.sort(key=lambda q:q[0]); return out[:top]
if __name__=='__main__':
    B=Basis(TD,F,Phi,Th,np.linspace(0,np.pi/2,7))
    for H in (.57,.62):
        pts=points(H0=H)
        for name,bx in (('lagr',box(True,lowL)),('true-ish',box(True,lowT))):
            r=solve(B,pts,bx,rounds=10,verbose=False); print('H0',H,name,'t=',round(r[0],4),flush=True)
            if H==.57:
                for q in active(B,pts,bx,r,22): print('    rho %.3f x %.2f %s val %.5f nonlocal %.4f'%(q[1],q[2],q[3],q[4],q[5]))
