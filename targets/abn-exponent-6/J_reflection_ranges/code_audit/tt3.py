# Curated by Paata Ivanisvili : (3.1) with true exponents: S=S_0 u C, S_0=[-1/2,1/2] (a_0=1/2), beta = true content of C for the given T (the smallest admissible), |T|=1, b free.
# Also the two steps: A_x(S,T) <= H v + A_x(S,P) and |P+[-g/2,g/2]| <= v/(v-g/4).
import numpy as np,time
from scipy.special import ellipk,ellipe
from contents import expo
from jbound import Pright
from tt1 import Mart
def J(c,b): k=1-c*c/b/b; return b*(ellipk(k)-ellipe(k))
def psi(y,c,b,g,be):
    y=np.abs(y); out=np.where(y<=c,be,0.); th=(np.arange(400)+.5)/400*np.pi/2
    for i,yy in enumerate(y):
        if c<yy<b:                                                      # s^2=c^2+(b^2-c^2) sin^2 a, a from a0 to pi/2 : ds sqrt(..)= (b^2-c^2) cos^2 a / s da
            a0=np.arcsin(np.sqrt((yy*yy-c*c)/(b*b-c*c))); a=a0+(np.pi/2-a0)*th/(np.pi/2); s=np.sqrt(c*c+(b*b-c*c)*np.sin(a)**2); out[i]=g*((b*b-c*c)*np.cos(a)**2/s).mean()*(np.pi/2-a0)
    return out
def rhs(x,C,be,H,b,a0=.5):
    m=(C[0]+C[1])/2; c=(C[1]-C[0])/2; g=be/J(c,b); s=np.concatenate([np.linspace(0,m-.5+b,1500)]); s=np.unique(np.concatenate([s,(np.linspace(0,1,400)**3)*.05])); mid=(s[1:]+s[:-1])/2; w=np.diff(Pright(x,s)); E=(psi(.5+mid-m,c,b,g,be)*w).sum()
    lo=m-b                                                              # left of K (only if b is very large)
    if lo<-.5: u=np.linspace(0,-.5-lo,400); mu=(u[1:]+u[:-1])/2; E+=(psi(-.5-mu-m,c,b,g,be)*np.diff(Pright(-x,u))).sum()
    ux=np.sqrt(.25-x*x); return a0+np.sqrt(a0*H*g)+H*g/4+E-g*ux,g,E
if __name__=='__main__':
    xs=[-.4,-.2,0.,.2,.4]
    for name,C,T,t1,t2 in (('C=[1,1.1], T interval',(1.,1.1),[(0,1.)],10,20),('C=[.6,.65], T=.5+.5 gap .1',(.6,.65),[(0,.5),(.6,1.1)],10,20),('C=[.8,.82], T=.4+.3+.2+.1',(.8,.82),[(0,.4),(.5,.8),(1.,1.2),(1.6,1.7)],8,16),('C=[.7,.75], T=8 pieces of 1/8, gaps .35 (P empty)',(.7,.75),[(j*.475,j*.475+.125) for j in range(8)],5,10)):
        t0=time.time(); S=[(-.5,.5),C]; H=C[1]+.5; pc=[C[0]+f*(C[1]-C[0]) for f in (.2,.5,.8)]; e1=expo(S,T,t1,xs+pc); e2=expo(S,T,t2,xs+pc); s=np.maximum((t2*e2-t1*e1)/(t2-t1),0*e2); be=max(float(np.maximum(s,e2)[len(xs):].max()),1e-3)
        res=[min((rhs(x,C,be,H,b)+(b,) for b in np.geomspace((C[1]-C[0])/2*1.05,4.,40)),key=lambda q:q[0] if q[1]<=2 else 9) for x in xs]; M=Mart(T); tops=[max(M.u(y) for y in np.linspace(a,b,31)[1:-1]) for a,b in T]
        print(name,': beta=%.4f, H=%.2f'%(be,H)); print('   x',xs); print('   A_x(S,T) slope',np.round(s[:len(xs)],3)); print('   (3.1)         ',[round(float(r[0]),3) for r in res],' gamma',[round(float(r[1]),4) for r in res]); g=res[2][1]; v=g/4+.5*np.sqrt(.5*g/H); print('   v=%.4f, max u_T on the components of T:'%v,np.round(tops,3),' P empty' if max(tops)<v else '','  %.0fs'%(time.time()-t0),flush=True)
        for g in (.5,1.,2.):                                            # larger types: smaller b
            bs=np.geomspace((C[1]-C[0])/2*1.0000001,4.,4000); b=bs[np.argmin(np.abs(be/J((C[1]-C[0])/2,bs)-g))]; q=[rhs(x,C,be,H,b) for x in xs]; v=q[2][1]/4+.5*np.sqrt(.5*q[2][1]/H); print('      gamma=%.3f: (3.1) - A_x ='%q[2][1],[round(float(a[0]-w),3) for a,w in zip(q,s)],' v=%.3f'%v,'P empty' if max(tops)<v else 'P not empty')
    for a,K in ((60.,31),(400.,61),(4000.,61)):
        w=.552; c=[(j*a,j*a+a-2*w) for j in range(K)]; M=Mart(c); j=K//2; p=c[j][1]-(1-w); print('comb, %d periods, period/delta %d, w=.552: %.4f'%(K,a,M.u(p)*(2*w*(K-1))/sum(y-x for x,y in c)))
