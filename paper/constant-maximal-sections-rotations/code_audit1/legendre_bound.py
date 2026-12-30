# Curated by Paata Ivanisvili
# (4.2): sup_s |P_l'(cos s)| (1+l sin s)^(d/2) / l^2 for the Legendre polynomials in dimension d; and s_l^2 / l^(6-d)
import numpy as np
from scipy.special import eval_gegenbauer
from scipy.integrate import trapezoid
s=np.linspace(0,np.pi,200001)
for d in (3,4,5,6,7,9):
    a=[];b=[]
    for l in (5,11,25,51,101,201,401):
        lam=(d-2)/2; P1=eval_gegenbauer(l-1,lam+1,np.cos(s))/eval_gegenbauer(l-1,lam+1,1.0)*l*(l+d-2)/(d-1)
        a.append((abs(P1)*(1+l*np.sin(s))**(d/2)).max()/l**2)
        b.append(trapezoid(P1**2*np.sin(s)**(d-3),s)/l**(6-d))
    print(d,'sup',np.round(a,2),' int P_l\'^2 sin^(d-3) / l^(6-d)',np.round(b,3))
