"""Lemma 3.2, Step 1: explicit g_0 = -u + lambda k with a negative loop through the saddle 0, and its truncated Bessel expansion.
Checked on a grid: for g+tau the component D of {g<0} containing the centre of the square S_0 stays in a small disc and does not reach the
opposite sector at 0; for g-tau it is joined to the opposite sector.  This is the jump of N at the special saddle."""
import numpy as np
from scipy.ndimage import label
from scipy.special import jv
s=2**.5; q=[(s*np.pi,0),(0,s*np.pi),(s*np.pi,s*np.pi)]
ang=2*np.pi*np.arange(12)/12+.1; W=[(np.cos(a),np.sin(a)) for a in ang[:6]]                 # plane waves cos<w,y>, sin<w,y>
rows=[[1.]*6+[0.]*6,[0.]*6+[w[0] for w in W],[0.]*6+[w[1] for w in W]]+[[np.cos(w[0]*a+w[1]*b) for w in W]+[np.sin(w[0]*a+w[1]*b) for w in W] for a,b in q]
A=np.array(rows); co=np.linalg.lstsq(A,np.array([0,0,0,1.,1.,1.]),rcond=None)[0]; print("singular values of the six functionals:",np.round(np.linalg.svd(A)[1],3)," residual",np.abs(A@co-[0,0,0,1,1,1]).max())
lam=.15
def g0(x,y):
    k=sum(co[i]*np.cos(w[0]*x+w[1]*y)+co[6+i]*np.sin(w[0]*x+w[1]*y) for i,w in enumerate(W)); return -2*np.sin(x/s)*np.sin(y/s)+lam*k
th=2*np.pi*np.arange(256)/256
def coeff(m,r=1.7): return (g0(r*np.cos(th),r*np.sin(th))*np.exp(-1j*m*th)).mean()/jv(m,r)
b=np.array([coeff(m) for m in range(9)]); print("b_0,b_1 =",abs(b[0]),abs(b[1])); print("|b_m|, m=2..8:",np.round(abs(b[2:]),4))
h=.05; X=np.arange(-9,9+h/2,h); xx,yy=np.meshgrid(X,X,indexing='ij'); R=np.hypot(xx,yy); TH=np.arctan2(yy,xx); disc=R<=9
def coeffR(m):
    r=max(1.,.9*m); return (g0(r*np.cos(th),r*np.sin(th))*np.exp(-1j*m*th)).mean()/jv(m,r)
TERM={m:(coeffR(m)*np.exp(1j*m*TH)).real*2*jv(m,R) for m in range(2,21)}
def trunc(M): return sum(TERM[m] for m in range(2,M+1))
i0=int(round(9/h)); c=int(round((9+s*np.pi/2)/h)); o=i0-int(.5/h)                                 # 0, centre of S_0, point in the opposite sector
def test(g,name):
    out=[]
    for tau in (.02,-.02):
        L,_=label((g+tau<0)&disc); D=L==L[c,c]; out.append((round(float(R[D].max()),2),bool(L[o,o]==L[c,c])))
    print(name,"| tau=+0.02: max|y| on D, joined to the opposite sector:",out[0],"| tau=-0.02:",out[1])
G=g0(xx,yy); test(G,"g_0       ")
for M in (6,9,12,14,16,20): T=trunc(M); print("M=%d sup|g_M-g_0| on B(0,9): %.1e"%(M,abs(T-G)[disc].max()),end="  "); test(T,"g_M")
