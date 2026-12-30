# Curated by Paata Ivanisvili
# The numerical facts (6.0), (6.3) and the constants of Section 8, in ball arithmetic of mpmath (iv).
from mpmath import iv, mpf
iv.dps = 40
e1 = iv.mpf(1)/125; q = iv.mpf(61)/60; rho = iv.mpf(30)/29; c1 = 9; B = iv.mpf(14000); e2 = e1/(1-e1)
two = iv.mpf(2)
print("2+log(1+8*121) < 9      :", 2+iv.log(1+8*121), (2+iv.log(1+iv.mpf(8*121))).b < 9)
print("2^e1 < rho              :", (two**e1).b < rho.a)
print("q (8 rho)^e1 < rho      :", (q*(8*rho)**e1), rho, (q*(8*rho)**e1).b < rho.a)
print("2+18*182+(8B)^e1 < B/4  :", 2+18*182+(8*B)**e1, (2+18*182+(8*B)**e1).b < (B/4).a)
print("2^(2 e1)/(2^e1-1) <= 182:", two**(2*e1)/(two**e1-1), (two**(2*e1)/(two**e1-1)).b < 182)
print("delta=1/121: (1+d)/(1-d) = 61/60:", (iv.mpf(122)/121)/(iv.mpf(120)/121))
print("log(64e/pi) < 4.02      :", iv.log(64*iv.e/iv.pi), iv.log(64*iv.e/iv.pi).b < mpf('4.02'))
print("e2 = 1/124              :", e2)
eta1 = e2/64
g = (1-8*eta1)**(1+e2)*two**e2
print("(1-8 eta1)^(1+e2) 2^e2 >= 1+e2/4:", g.a > (1+e2/4).b)
c2 = eta1*e2/8; C1 = iv.mpf(29)/4*B
A = 1+1/(1-two**(-e1)); CA = 1+(C1+4)*max(A.b, (1/c2).b)
print("C1 =", C1, " 1/c2 =", 1/c2, " C_A ~", CA)
