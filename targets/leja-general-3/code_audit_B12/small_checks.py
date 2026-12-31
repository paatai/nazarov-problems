# Curated by Paata Ivanisvili
# (1) B12, 1.1(d): Psi-C_2 at the end point r_0*exp(i*alpha) of A_0 (state (0,empty), index 0): exact value / p^2 against (log(p/4)^2-pi^2)/(8 P_0).
# (2) sharpness of B11, Lemma 1: Y = log|z^n-1|+log(Theta/n): Y(0) = log(Theta/n), regularised values 0, minimum of Y outside the discs B(x_k,1/Theta).
import numpy as np
P0=24
print("(1) p, exact/p^2, formula, (log p)^2/(8P_0)")
for p in [32,64,128,256,512,2048,8192,2**17]:
    h=np.log(1+P0/p); q0=p*h; al=2/np.sqrt(p); L=np.log(1-np.exp(1j*al))/h
    v=((q0/2)*(L*L+L)-2*L).real
    print("%7d %8.4f %8.4f %8.4f"%(p,v/p**2,(np.log(p/4)**2-np.pi**2)/(8*P0),np.log(p)**2/(8*P0)))
print("(2) n, Theta, Y(0)/log Theta, 1-log n/log Theta, min of Y outside the discs")
for n,T in [(10,1e4),(100,1e4),(40,1e8),(3000,1e8)]:
    u=np.concatenate([np.logspace(-np.log10(T),np.log10(np.pi/n),4000)]); m=9e9
    for ph in np.linspace(0,np.pi,181):
        z=1+u*np.exp(1j*ph)
        w=np.expm1(n*np.log1p(u*np.exp(1j*ph)))          # z^n-1 without cancellation
        m=min(m,(np.log(np.abs(w))+np.log(T/n)).min())
    print("%5d %.0e %.4f %.4f  min %.2e"%(n,T,np.log(T/n)/np.log(T),1-np.log(n)/np.log(T),m))
