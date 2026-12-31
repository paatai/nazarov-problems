# Curated by Paata Ivanisvili
# Issue 1: three intervals I_1, I_2, I_3 of length 18c; components of S_f in all three, components of T_f in I_1 and I_3.
# n(i) = number of chains for S_f + number of chains for T_f, joining distance theta_i = (8 nu0)^(-i) theta_0.
# With nu0 = 3 (all intervals together) there is no i < nu0 with n(i) = n(i+1).
from fractions import Fraction as Fr
def chains(I,th):
    I=sorted(I); n=1
    for a,b in zip(I,I[1:]):
        if b[0]-a[1]>=th: n+=1
    return n if I else 0
def test(nu0,c,d12,d23):
    L=18*c; th=[Fr(1,(8*nu0)**i) for i in range(nu0+1)]
    I1=(Fr(0),L); I2=(L+d12,2*L+d12); I3=(2*L+d12+d23,3*L+d12+d23)
    n=[chains([I1,I2,I3],t)+chains([I1,I3],t) for t in th]
    return n,[i for i in range(nu0) if n[i]==n[i+1]]
c=Fr(1,10**9); d12=Fr(1,2000); d23=Fr(83,2000)
print("nu0=3: n(i) =",*test(3,c,d12,d23)[0]," indices with n(i)=n(i+1):",test(3,c,d12,d23)[1])
print("nu0=5 (the intervals are counted for each set): n(i) =",*test(5,c,Fr(1,2000),Fr(83,2000))[0]," indices:",test(5,c,Fr(1,2000),Fr(83,2000))[1])
