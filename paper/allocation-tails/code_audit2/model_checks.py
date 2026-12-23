# checks for Section 5.2 (Lemma 5.2, Lemma 5.3) of the paper; evidence only
import numpy as np, mpmath as mp
r=2**(-0.1)
u0=lambda x:1+2*mp.e**(3*x)*mp.cos(r*x)
u1=lambda x:1+mp.e**(3*x)*(8*mp.cos(r*x)-2*r*mp.sin(r*x))
xs=mp.findroot(u1,1.5); xb=mp.findroot(u0,2.0)
b0=mp.e**(3*xs)*mp.cos(r*xs)
nu=(7+(32+2*r*r)*b0)/(1+2*b0); yp=-(1+8*b0)/(r*(1+2*b0))
print("r",r,"x_s",mp.nstr(xs,8),"pi/2r",mp.nstr(mp.pi/(2*r),6),"x_b",mp.nstr(xb,8),"pi/r",mp.nstr(mp.pi/r,6))
print("nu",mp.nstr(nu,8),"in [7,17];  y'(0)",mp.nstr(yp,8),"in",[-4/r,-1/r])
P=lambda w,l: np.exp(w)+np.exp(l)*np.exp((4-1j*r)*w)+np.exp(-l)*np.exp((4+1j*r)*w)
dP=lambda w,l: np.exp(w)+(4-1j*r)*np.exp(l)*np.exp((4-1j*r)*w)+(4+1j*r)*np.exp(-l)*np.exp((4+1j*r)*w)
def grad(w,l,ig2=0.0):
    q=dP(w,l)/P(w,l); return np.real(q)-1j*np.imag(q)-2j*np.imag(w)*ig2
# (ii): dyV >= .7 tanh(ry) for x>=xs ; dxV(xs+iy)>0
X=np.linspace(float(xs),12,1500); Y=np.linspace(1e-3,8,1500)
XX,YY=np.meshgrid(X,Y); W=XX+1j*YY
g=grad(W,0.0); print("min (dyV-0.7tanh ry) on x>=x_s:",np.min(np.imag(g)-0.7*np.tanh(r*YY)))
c=np.cos(r*(float(xs)+1j*Y)); q=np.exp(-3*(float(xs)+1j*Y))
Q=np.abs(2*c+q)**2*np.real(grad(float(xs)+1j*Y,0.0)); print("min Q/(14 sinh^2 ry):",np.min(Q/(14*np.sinh(r*Y)**2)))
# saddle s(l), y(l)=arg P_l(s(l)) continuous branch
def saddle(l,ig2=0.0,w0=float(xs)+0j):
    w=w0
    for _ in range(60):
        F=grad(w,l,ig2); h=1e-6
        Fx=(grad(w+h,l,ig2)-grad(w-h,l,ig2))/(2*h); Fy=(grad(w+1j*h,l,ig2)-grad(w-1j*h,l,ig2))/(2*h)
        J=np.array([[Fx.real,Fy.real],[Fx.imag,Fy.imag]]); d=np.linalg.solve(J,[-F.real,-F.imag]); w=w+d[0]+1j*d[1]
    return w
for l in (0.01,0.005,-0.01):
    s=saddle(l); print("lambda",l,"s",s,"y/lambda",np.angle(P(s,l))/l)
