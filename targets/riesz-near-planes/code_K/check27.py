# Curated by Paata Ivanisvili
exec(open('check53.py').read().split("z=0.3\n")[0])
from scipy.integrate import quad
z=0.3
for r,dW,rh in ((0.70,1.790369,7.569221),(1.60,0.978253,1.654823)):
    f=lambda x:(x-z)*dV(x)*(1+mu(x))
    J=quad(f,z-r,z+r,limit=100)[0]
    print("r=%.2f  dW/dr-(2.7)=%.6f   2 c0 r^(-k-al-1) int (x-z).grad V dlambda = %.6f"%(r,dW-rh,2*c0*r**(-k-al-1)*J))
