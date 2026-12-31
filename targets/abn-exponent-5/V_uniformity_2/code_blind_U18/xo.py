# Curated by Paata Ivanisvili
# Check of the quoted inequality  s|O| + int_{R\O} min{s, (D/2)(X_O-1)} dx <= (s(s+D))^{1/2}|O|  for random unions O of n intervals.
# X_O(x) = |prod(x-c_j)| / prod((x-a_j)(x-b_j))^{1/2} off O; c_j in (a_j,b_j) from int_{a_j}^{b_j} u_x dx = 0.
import numpy as np
from scipy.optimize import least_squares
rng=np.random.default_rng(3); gx,gw=np.polynomial.chebyshev.chebgauss(200)
def cs(a,b):
    n=len(a); mid=(a+b)/2; hl=(b-a)/2
    def res(p):
        c=mid+hl*np.tanh(p); r=[]
        for j in range(n):
            x=mid[j]+hl[j]*gx; w=np.ones_like(x)
            for i in range(n):
                w=w*(x-c[i])
                if i!=j: w=w/np.sqrt(abs((x-a[i])*(x-b[i])))
            r.append(np.sum(gw*w)/hl[j])
        return r
    s=least_squares(res,np.zeros(n),xtol=1e-14,ftol=1e-14,gtol=1e-14); return mid+hl*np.tanh(s.x), np.max(abs(s.fun))
def X(x,a,b,c):
    return np.exp(np.sum(np.log(abs(x[:,None]-c))-0.5*np.log(abs((x[:,None]-a)*(x[:,None]-b))),axis=1))
def integral(a,b,c,s,D):
    # integrate over the components of R\O, geometric grids at the end points
    tot=0; q=np.linspace(-34,34,4001); L=b[-1]-a[0]
    def piece(l,r):
        y=1/(1+np.exp(-q)); x=l+(r-l)*y; w=(r-l)*y*(1-y)*(q[1]-q[0]); ok=(x>l)&(x<r)
        return np.sum(np.minimum(s,0.5*D*(X(x[ok],a,b,c)-1))*w[ok])
    for j in range(len(a)-1): tot+=piece(b[j],a[j+1])
    for sg,e in ((1,b[-1]),(-1,a[0])):
        d=np.exp(np.linspace(np.log(1e-13*L),np.log(1e7*L),6001)); x=e+sg*d; w=d*(np.log(d[1])-np.log(d[0]))
        tot+=np.sum(np.minimum(s,0.5*D*(np.maximum(X(x,a,b,c),1)-1))*w)
    return tot
worst=0; bad=0; cnt=0
for trial in range(400):
    n=int(rng.integers(1,6)); ln=np.exp(rng.uniform(-4,1,n)); gp=np.exp(rng.uniform(-5,2,n)); e=np.cumsum(np.ravel(np.column_stack([gp,ln])))
    a=e[0::2]; b=e[1::2]; c,err=cs(a,b)
    if err>1e-8: bad+=1; continue
    for D in (1.0,30.0,1e3):
        s=0.125; m=np.sum(b-a); r=(s*m+integral(a,b,c,s,D))/(np.sqrt(s*(s+D))*m); worst=max(worst,r); cnt+=1
print("cases",cnt,"not solved",bad,"largest quotient left/right side",round(worst,5))
a=np.array([-1.]);b=np.array([1.]);c=np.array([0.]); print("one interval:",[round((0.125*2+integral(a,b,c,0.125,D))/(np.sqrt(0.125*(0.125+D))*2),5) for D in (1.,30.,1e3)])
