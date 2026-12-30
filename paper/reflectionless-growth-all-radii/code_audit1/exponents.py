# Curated by Paata Ivanisvili
# The exponents of Sections 6 and 9 as linear programs in log_T(M, a, a_2). Check of (6.7), (9.5), (9.12), Table 1.
import numpy as np
from scipy.optimize import linprog
def nonint(s,A):   # variables m,x : x<=-1, tau=(m-x)/(s+1); x+tau+A(2tau-1)>=0
    c=1/(s+1); r=linprog([1,0],A_ub=[[-(1+2*A)*c,-1+(1+2*A)*c]],b_ub=[-A],bounds=[(None,None),(None,-1)]); return r.fun
def regD(s,A):     # variables m,x,y; tau3=(m+1-x)/(s+2); S<=t2 ; x-1+(2+A)tau3>=0
    c=1/(s+2); d=1/(s+1)
    A_ub=[[-(2+A)*c,-1+(2+A)*c,0],[-d,-1,1+d],[0,-1,1]]; b=[-1+(2+A)*c,-1,0]
    r=linprog([1,0,0],A_ub=A_ub,b_ub=b,bounds=[(None,None),(None,-1),(None,None)]); return r.fun
def regF(s,A):     # y+tau2+A(2 tau2-sig)>=0, sig=y-x+1>=tau2=(m-y)/(s+1), y<=x
    d=1/(s+1)
    A_ub=[[-(1+2*A)*d,-A,-1+(1+2*A)*d+A],[d,1,-1-d],[0,-1,1]]; b=[-A,1,0]
    r=linprog([1,0,0],A_ub=A_ub,b_ub=b,bounds=[(None,None),(None,-1),(None,None)]); return r.fun
g=lambda s,A:(s+A*(s-1))/(1+2*A); g2=lambda s,A:2*(s-A)/(2+A)
print("non-integer: LP, g(s,A), g_1 formula")
for s in (1.4,1.7,1.95,2.1,2.5,2.9,3.2,3.6,4.2):
    k=int(np.ceil(s)); A=(3*s-2*k)/3; f=(3*s*s-4*s+4)/(6*s-5) if s<2 else (s*s-2*s+2)/(2*s-3) if s<3 else float('nan')
    print(s,round(nonint(s,A),6),round(g(s,A),6),round(f,6),"> s/2:",g(s,A)>s/2,"; A=1:",(round(nonint(s,1.0),6) if s>2 else None),round((2*s-1)/3,6))
print("integer: LP regime (D), LP regime (F), G_s, s/2")
for s in range(2,9):
    A=min(s/3,1); print(s,round(regD(s,A),6),round(regF(s,A),6),round(g2(s,A),6),s/2)
