# Curated by Paata Ivanisvili
# Checks for constructor_A.md (N165, target sqg-gradient-growth-5). Parts 1 and 2 are symbolic / elementary, part 3 is numerical (illustration).
import sympy as sp, numpy as np
x,y,Z=sp.symbols('x y Z',real=True); Zp=sp.symbols('Zp',positive=True)
rho=sp.sqrt(x**2+y**2+Zp**2)
h0=1/(rho+Zp)**2; h1=(Zp+2*rho)/(rho+Zp)**2
lap=lambda f: sp.diff(f,x,2)+sp.diff(f,y,2)+sp.diff(f,Zp,2)
pts=[(0.3,1.2,1.0),(2.1,-0.7,1.0),(-1.4,0.2,3.3),(5.0,4.0,0.5)]
ev=lambda e,p: float(e.subs({x:p[0],y:p[1],Zp:p[2]}))
print('1a. Laplacian of xy*h0, xy*h1 at sample points:',[max(abs(ev(lap(x*y*h),p)) for p in pts) for h in (h0,h1)])
print('1b. d/dZ h1 + 3 h0 simplifies to:',sp.simplify(sp.diff(h1,Zp)+3*h0))
r1=sp.sqrt(1+x**2+y**2); Psi=-sp.Rational(2,3)*x*y*(1+2*r1)/(1+r1)**2
U1=sp.Rational(2,3)*x*(3+3*r1+2*x**2)/(1+r1)**3; U2=-sp.Rational(2,3)*y*(3+3*r1+2*y**2)/(1+r1)**3
print('1c. U + perp-gradient of Psi:',[max(abs(float(e.subs({x:p[0],y:p[1]}))) for p in pts) for e in (U1+sp.diff(Psi,y),U2-sp.diff(Psi,x))])
# 2. inequalities on a fine grid
X,Y=np.meshgrid(np.linspace(-1,1,801),np.linspace(1e-6,1,800)); R=np.sqrt(1+X**2+Y**2)
print('2a. max of U2/y on |x|<=1, 0<y<=1:',(-(2/3)*(3+3*R+2*Y**2)/(1+R)**3).max(),' bound -2/(1+sqrt3)^2 =',-2/(1+np.sqrt(3))**2)
X,Y=np.meshgrid(np.linspace(-1,1,401),np.linspace(2,200,4000)); R=np.sqrt(1+X**2+Y**2)
print('2b. max |U2| for y>=2:',((2/3)*Y*(3+3*R+2*Y**2)/(1+R)**3).max(),'(bound 2)')
X,Y=np.meshgrid(np.linspace(-50,50,1001),np.linspace(-50,50,1001)); R=np.sqrt(1+X**2+Y**2)
print('2c. max |G|:',np.abs(2*X*Y/(1+R)**2).max(),'(bound 1);  max |U|:',np.sqrt(((2/3)*X*(3+3*R+2*X**2)/(1+R)**3)**2+((2/3)*Y*(3+3*R+2*Y**2)/(1+R)**3)**2).max())
# 3. U2[G] from the kernel, at one point (principal value by symmetric quadrature)
def u2(px,py,n=1200,L=400.):
    # polar coordinates around z, geometric radii; G odd-odd
    rr=np.geomspace(1e-4,L,n); ph=(np.arange(720)+.5)*2*np.pi/720; RR,PH=np.meshgrid(rr,ph,indexing='ij')
    a,b=px+RR*np.cos(PH),py+RR*np.sin(PH); q=np.sqrt(1+a*a+b*b); G=-2*a*b/(1+q)**2
    f=(np.cos(PH)/(2*np.pi)*G).sum(axis=1)*(2*np.pi/720)       # -(x-x')/(2 pi r^3) G r dr = cos(ph)/(2 pi r) G dr
    return np.trapezoid(f,np.log(rr)) if hasattr(np,'trapezoid') else np.trapz(f,np.log(rr))
for p in ((0.4,0.8),(1.5,0.5),(0.2,3.0)):
    q=np.sqrt(1+p[0]**2+p[1]**2); ex=-(2/3)*p[1]*(3+3*q+2*p[1]**2)/(1+q)**3
    print('3. u2[G] at',p,': quadrature %.5f, formula %.5f'%(u2(*p),ex))
