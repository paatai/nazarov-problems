# Curated by Paata Ivanisvili
# n=2 in 60 digits: K_Lambda(a,b)/kappa_2(a,b) for Lambda=(0,l), E=[a,b]=[0.65,1]; exact formula (b-a)K = 2(1-S cos(l c))/(1-S^2), S=sinc(l(b-a)/2), c=(a+b)/2.
# (The double precision search for Theorem 6(b) returned 1+1.1e-11 near the confluent limit l -> 0; this shows it is rounding.)
import mpmath as mp
mp.mp.dps=60
print("Curated by Paata Ivanisvili")
a,b=mp.mpf('0.65'),mp.mpf(1); L=b-a; c=(a+b)/2; kap=(1+3*((a+b)/L)**2)/L
for e in range(0,9):
    l=mp.mpf(10)**(-e); S=mp.sin(l*L/2)/(l*L/2); K=2*(1-S*mp.cos(l*c))/(1-S**2)/L
    print("l=1e-%d"%e," 1-K/kappa_2 =",mp.nstr(1-K/kap,8))
m=max(2*(1-mp.sin(l*L/2)/(l*L/2)*mp.cos(l*c))/(1-(mp.sin(l*L/2)/(l*L/2))**2)/L/kap for l in [mp.mpf(k)/50 for k in range(1,5001)])
print("max over l=0.02..100 of K/kappa_2:",mp.nstr(m,12))
