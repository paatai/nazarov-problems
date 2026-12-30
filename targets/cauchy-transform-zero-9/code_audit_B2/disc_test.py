# Curated by Paata Ivanisvili
# X = unit disc (the surface of a comb as in (M)(c) of the sheet is conformally a disc without one point, the end at oo). The canonical embeddings of 3.3 are explicit:
#   q(z) = (z-x1)(1-conj(x1)z)/((z-x2)(1-conj(x2)z)),   q = |z-x1|^2/|z-x2|^2 > 0 on |z| = 1 (radial slit).
# Tests: (i) injectivity (one preimage of random values), full area; (ii) (3.5): int grad log|q| . grad w = 0 for w supported away from x1, x2;
# (iii) q_x = L o q_y with a Moebius map L if and only if q_y(x1), q_y(x2) are on the line that contains the slit of q_y.
import numpy as np
rng=np.random.default_rng(2)
def q(z,x1,x2): return (z-x1)*(1-np.conj(x1)*z)/((z-x2)*(1-np.conj(x2)*z))
def rd(): return np.sqrt(rng.uniform(0,.8))*np.exp(2j*np.pi*rng.uniform())
def pre(v,x1,x2):      # solutions of q(z)=v in the disc: quadratic equation
    # (z-x1)(1-c1 z)-v (z-x2)(1-c2 z)=0
    c1,c2=np.conj(x1),np.conj(x2); r=np.roots([-c1+v*c2,1+abs(x1)**2-v*(1+abs(x2)**2),-x1+v*x2]); return r
cnt=[]
for _ in range(2000):
    x1,x2=rd(),rd(); v=np.exp(rng.normal()+2j*np.pi*rng.uniform()); r=pre(v,x1,x2); cnt.append((abs(r)<1).sum())
print('(i) number of preimages in the disc of random values: min %d, max %d'%(min(cnt),max(cnt)))
# (ii) quadrature in polar coordinates
R,wr=np.polynomial.legendre.leggauss(400); R=(R+1)/2; wr=wr/2; T=np.arange(1200)*2*np.pi/1200; z=R[:,None]*np.exp(1j*T)[None,:]; dA=(wr*R)[:,None]*2*np.pi/1200
res=[]
for _ in range(20):
    x1,x2=.5*rd(),.5*rd(); dlq=1/(z-x1)-np.conj(x1)/(1-np.conj(x1)*z)-1/(z-x2)+np.conj(x2)/(1-np.conj(x2)*z)   # (log q)'
    c=rng.normal(size=6); s=abs(z)**2; cut=np.where(s>.45,((s-.45)/.55)**3,0.); dcut=np.where(s>.45,3*((s-.45)/.55)**2/.55,0.)
    p=c[0]+c[1]*z.real+c[2]*z.imag+c[3]*z.real*z.imag+c[4]*z.real**2+c[5]*z.imag**3; px=c[1]+c[3]*z.imag+2*c[4]*z.real; py=c[2]+c[3]*z.real+3*c[5]*z.imag**2
    wx=cut*px+p*dcut*2*z.real; wy=cut*py+p*dcut*2*z.imag     # w = cut*p is not 0 on the boundary circle
    I=((dlq.real*wx-dlq.imag*wy)*dA).sum(); N=((abs(dlq)*np.hypot(wx,wy))*dA).sum(); res.append(abs(I)/N)
print('(ii) |int grad U . grad w| / int |grad U||grad w|, largest of 20: %.1e'%max(res))
def cross(a): return (a[0]-a[2])*(a[1]-a[3])/((a[0]-a[3])*(a[1]-a[2]))
def moeb(x,y,n=40):    # is q_x o q_y^{-1} a Moebius map? compare cross ratios
    d=0
    for _ in range(n):
        p=np.array([rd() for _ in range(4)]); d=max(d,abs(cross(q(p,*x))/cross(q(p,*y))-1))
    return d
gen=[];spec=[]
for _ in range(200):
    y=(rd(),rd()); x=(rd(),rd()); gen.append(moeb(x,y)); b=q(np.exp(1j*T),*y).real; m,M=b.min(),b.max(); a=[]
    while len(a)<2:
        t=rng.normal()*3*M
        if t<m or t>M: a.append(t)
    x=[]
    for t in a: r=pre(t,*y); x.append(r[abs(r).argmin()])
    spec.append(moeb(tuple(x),y))
print('(iii) deviation from a Moebius map: random pairs, smallest %.2e; pairs with a1, a2 on the line of the slit, largest %.1e'%(min(gen),max(spec)))
