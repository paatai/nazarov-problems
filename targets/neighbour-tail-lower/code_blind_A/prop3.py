# Curated by Paata Ivanisvili
# check of the formulas used for Proposition 3
import numpy as np
from scipy.optimize import brentq
for r in (.9,.95,1.):
    g=lambda x:1+2*np.exp(3*x)*(4*np.cos(r*x)-r*np.sin(r*x)); xs=brentq(g,np.arctan(4/r)/r,np.pi/2/r); xb=brentq(lambda x:1+2*np.exp(3*x)*np.cos(r*x),np.pi/2/r,np.pi/r); E=np.exp(3*xs)*np.cos(r*xs)
    print('r=%.2f x_s=%.6f r x_s=%.5f (arctan(4/r)=%.5f) x_b=%.6f E=%.4f V_yy=%.4f y0=%.5f in [%.4f,%.4f], 1/(1+2E)=%.4f'%(r,xs,r*xs,np.arctan(4/r),xb,E,(7+(32+2*r*r)*E)/(1+2*E),-(1+8*E)/r/(1+2*E),-4/r,-1/r,1/(1+2*E)))
    M=lambda w,l=0:np.exp(w)*(1+2*np.exp(3*w)*np.cos(r*w+1j*l)); dM=lambda w,l=0:np.exp(w)*(1+2*np.exp(3*w)*(4*np.cos(r*w+1j*l)-r*np.sin(r*w+1j*l)))
    x,y=np.meshgrid(np.linspace(xs,12,1500),np.linspace(1e-4,12,1500)); w=x+1j*y; q=dM(w)/M(w); print('   min V_y/tanh(ry) on x>=x_s, y>0: %.4f'%np.min(-q.imag/np.tanh(r*y)),' min V_x/y^2.. on x=x_s: %.4f'%np.min((dM(xs+1j*y[:,0])/M(xs+1j*y[:,0])).real/np.tanh(y[:,0])**2))
    # identity for V_y |M|^2 e^{-5x}
    rng=np.random.default_rng(1); a=rng.uniform(-1,3,5); b=rng.uniform(-3,3,5); W=a+1j*b; L=-(dM(W)/M(W)).imag*abs(M(W))**2*np.exp(-5*a); RR=2*r*np.exp(3*a)*np.sinh(2*r*b)+np.cosh(r*b)*np.sin(3*b)*(2*r*np.sin(r*a)-6*np.cos(r*a))+np.sinh(r*b)*np.cos(3*b)*(6*np.sin(r*a)+2*r*np.cos(r*a)); print('   identity V_y: max rel. error %.1e'%np.max(abs(L-RR)/(1+abs(L))))
    S=lambda y,x:10*np.cosh(r*y)*np.cos(3*y)*np.cos(r*x)+10*np.sinh(r*y)*np.sin(3*y)*np.sin(r*x)+2*r*np.sinh(r*y)*np.sin(3*y)*np.cos(r*x)-2*r*np.cosh(r*y)*np.cos(3*y)*np.sin(r*x)
    L=(dM(W)/M(W)).real*abs(M(W))**2*np.exp(-2*a); RR=1+8*np.exp(6*a)*np.cosh(2*r*b)+np.exp(6*a)*(8*np.cos(2*r*a)-2*r*np.sin(2*r*a))+np.exp(3*a)*S(b,a); print('   identity V_x: max rel. error %.1e'%np.max(abs(L-RR)/(1+abs(L))))
    # y'(0) numerically
    from scipy.optimize import newton
    def yl(l):
        z=xs+0j
        for _ in range(60):
            h=1e-5; d=(dM(z+h,l)-dM(z-h,l))/(2*h); z=z-dM(z,l)/d
        return np.angle(M(z,l))
    print("   y'(0) numerically %.5f"%((yl(1e-4)-yl(-1e-4))/2e-4))
