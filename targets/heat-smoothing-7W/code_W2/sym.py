# Curated by Paata Ivanisvili
import sympy as s
t,y,e,n,r,p,a=s.symbols('t y e n r p a',positive=True); E=s.exp(2*t); A=(E+1)/2; B=(E-1)/2
phi=y**2/(2*A)+e**2/(2*B)+n*s.log(A*B)/2          # y^2=|y|^2, e^2=|eta|^2
c=(1/A+1/B)/4; v2=(E/4)**2*(y**2/A**4+e**2/B**4); k=(E/8)*(1/A**2-1/B**2)
print("Gauss identity:",s.simplify(v2/c-n*k**2/(2*c**2)-s.diff(phi,t,2)/4))
phi=e**2/(2*t)+n*s.log(t)/2; c=1/(4*t); v2=e**2/(16*t**4); k=-1/(8*t**2)
print("torus identity:",s.simplify(v2/c-n*k**2/(2*c**2)-s.diff(phi,t,2)/4))
P=r/(r-1); X=s.symbols('X'); print("contraction coefficient + (p-r)(E-1)/4:",s.simplify(X*(r/2)*(1-P/2)+(P/2)*(1-r/2)+(P-r)*(X-1)/4))
