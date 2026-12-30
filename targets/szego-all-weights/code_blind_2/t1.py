# Curated by Paata Ivanisvili
import sympy as sp, mpmath as mp
from hA import *
a,b,c=sp.symbols('a b c')
q=(1-b)*c-(1+b)*a
m=(a+c)/2-b-b*(c-a)/2
print('identity:',sp.expand((1-a)*(1-b**2)*(1+c)-((1+q/2)**2-m**2)))
def run(A,t,corr,scale=1):
    t=mp.mpf(t)
    J=int(7/t)//2*2
    xs=[]
    for j in range(-J,J+1):
        X=t*j
        u=scale*mp.e**(-X*X); up=-2*X*u
        v=t**2*u
        if corr: v+= -t**6*(-1)**(j%2)*up**2/32
        xs.append(v)
    return HA(xs,-J,A)
A6=poly_from_factors([[2,-1]]*6)
for t in ['0.2','0.1','0.05','0.03']:
    h=run(A6,t,False); hc=run(A6,t,True)
    T=mp.mpf(t)
    print(t,'(2-y)^6: H/t^11=',mp.nstr(h/T**11,10),' corrected:',mp.nstr(hc/T**11,10), ' corrected/t^15=',mp.nstr(hc/T**15,8))
print('prediction 2*int u\'^4 =', mp.nstr(2*mp.mpf(12)/32*mp.sqrt(mp.pi),10))
