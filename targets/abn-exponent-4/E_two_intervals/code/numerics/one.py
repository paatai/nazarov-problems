# Curated by Paata Ivanisvili
# robust data of u_E, E=(0,s1)u(s1+h,1+h), s1+s2=1: |u'(x)| = |x-c1||x-c2|/sqrt|x(x-s1)(x-s1-h)(x-1-h)|.  y = distance to the gap, y = h sinh(v)^2, v = V-w^2.
import numpy as np
GX,GW=np.polynomial.legendre.leggauss(8)
def panels(W,n):
    e=np.linspace(0,W,n+1); H=e[1]-e[0]; x=(e[:-1,None]+H*(GX+1)/2); return e,x,np.broadcast_to(GW*H/2,x.shape)
# integration matrix of the 8 nodes (from -1 to node)
def imat():
    V=np.polynomial.legendre.legvander(GX,8); C=np.linalg.inv(V[:,:8]); I=np.zeros((8,8))
    for k in range(8):
        c=np.zeros(k+1); c[k]=1; ic=np.polynomial.legendre.legint(c,lbnd=-1); I[:,k]=np.polynomial.legendre.legval(GX,ic)
    return I @ C
IM=imat()
def one(s1,s2,h,n=60,profile=False):
    a=s1; b=s2
    def side(L,far,other):
        V=np.arcsinh(np.sqrt(L/h)); W=np.sqrt(V); e,w,wt=panels(W,n); v=V-w*w; y=h*np.sinh(v)**2
        ly=L-y; ly=np.where(w<1e-3*W, h*np.sinh(2*V-w*w)*np.sinh(w*w), h*np.sinh(V+v)*np.sinh(V-v))   # L-y = h(sinh^2V-sinh^2v)=h sinh(V+v)sinh(V-v)
        return y,ly,w,wt,V,W
    # long part: y=s1-x, weights: dy/sqrt(y(y+h)) = 2dv = 4w dw ; other factor 1/sqrt((s1-y)(y+h+s2))
    y,ly,w,wt,V,W=side(a,None,None); k1=4*w*wt/np.sqrt(ly*(y+h+b)); y1n=y
    # short part: z=x-s1-h ; factor 1/sqrt((s2-z)(z+h+s1))
    z,lz,ws,wts,Vs,Ws=side(b,None,None); k2=4*ws*wts/np.sqrt(lz*(z+h+a))
    A=[(k1*(-(y+h))**j).sum() for j in range(3)]     # coordinate t=x-s1-h = -(y+h)
    B=[(k2*z**j).sum() for j in range(3)]
    t2=b/2; 
    for it in range(200):
        t1=(A[2]-t2*A[1])/(A[1]-t2*A[0]); t2n=(B[2]-t1*B[1])/(B[1]-t1*B[0])
        if abs(t2n-t2)<1e-15*b: t2=t2n; break
        t2=t2n
    f=(-(y+h)-t1)*(t2+y+h)*4*w/np.sqrt(ly*(y+h+b))          # = u' * (sign), as a function of w: x increases as w decreases? y decreases with w -> x increases with w
    g=(z-t1)*(t2-z)*4*ws/np.sqrt(lz*(z+h+a))
    Hw=W/n; cum=np.concatenate([[0],np.cumsum((f*GW).sum(1)*Hw/2)]); U=cum[:-1,None]+(f @ IM.T)*Hw/2
    Hs=Ws/n; cus=np.concatenate([[0],np.cumsum((g*GW).sum(1)*Hs/2)]); Us=cus[:-1,None]+(g @ IM.T)*Hs/2
    U=np.abs(U); Us=np.abs(Us); x=a-y; c1=a+h+t1
    def top(L,V,yc,other,t_other,sgn):
        wc=np.sqrt(max(V-np.arcsinh(np.sqrt(yc/h)),0)); e,w,wt=panels(wc,n); v=V-w*w; y=h*np.sinh(v)**2; ly=h*np.sinh(V+v)*np.sinh(w*w)
        return abs((((y-yc)*(y+h+t_other))*4*w*wt/np.sqrt(ly*(y+h+other))).sum())
    m=top(a,V,a-c1,b,t2,1); m2=top(b,Vs,t2,a,-h-t1,1)
    if profile: return m,m2,c1,x.ravel(),U.ravel(),abs(cum[-1]),abs(cus[-1])
    return m,m2,c1
if __name__=='__main__':
    from oneset import heights
    for a,h in [(.7,.3),(.505,.4999),(.505,1e-7),(.99,.01),(.9,.2)]:
        r=one(a,1-a,h,profile=True); print(a,h,'m %.8f m2 %.8f c1 %.6f closure %.1e %.1e'%(r[0],r[1],r[2],r[5],r[6]),heights(a,h))
    for b,h in [(1e-5,.0014),(1e-5,.05),(1e-9,.3),(1e-9,1e-9),(1e-3,1e-12)]:
        r=one(1-b,b,h,profile=True); print(b,h,'m %.10f d %.4e m2/b %.6f m2 %.4e x-c %.3e closure %.1e %.1e'%(r[0],1-2*r[0],r[1]/b,r[1],r[2]-(1-b)/2,r[5],r[6]))
