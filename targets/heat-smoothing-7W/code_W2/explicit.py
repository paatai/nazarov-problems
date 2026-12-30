# Curated by Paata Ivanisvili
# rate of ||e^{-tN} f_{a,d}||_p at t = 0, divided by d, for f_{a,d} = H_d(x/sqrt a) exp((1-1/a)x^2/2); expected limit 1-(1-a)/(r-a)
import numpy as np
def lognorm(a,d,p):
    r=p/(p-1); k=1-a/r; u=np.linspace(-7*np.sqrt(d)-12,7*np.sqrt(d)+12,40001); du=u[1]-u[0]
    h0=np.ones_like(u); h1=u.copy(); ls=np.zeros_like(u)                    # H_d = h1*exp(ls)
    for j in range(1,d):
        h0,h1=h1,u*h1-j*h0; m=np.maximum(np.abs(h0),np.abs(h1))+1e-300; h0/=m; h1/=m; ls+=np.log(m)
    L=p*(np.log(np.abs(h1)+1e-300)+ls)-p*k*u*u/2; M=L.max()
    return ((0.5-p*(d+1)/2)*np.log(a)+M+np.log(np.sum(np.exp(L-M))*du))/p
for p in (3,4,6):
    r=p/(p-1)
    for a in (0.505*r,0.52*r):
        out=[]
        for d in (50,200,800):
            e=1e-5; out.append(round(1-2*(1-a)*(lognorm(a+e,d,p)-lognorm(a-e,d,p))/(2*e)/d,4))
        print("p",p,"a/r",round(a/r,3),"rate/d for d=50,200,800:",out,"limit",round(1-(1-a)/(r-a),4),"2/p",round(2/p,4))
