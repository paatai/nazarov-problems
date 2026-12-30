# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): the conditions of Lemma 3.1(b) can be satisfied in the order R0, then r0 (kappa=1/8).
# Beurling constant: exact slit disc value P = (4/pi) atan sqrt((2R0+1/4)/(R1-1)) (upper bound up to the Moebius factor, which only helps).
from math import *
k=1/8
def P(R0): R1=R0**2; return 4/pi*atan(sqrt((2*R0+.25)/(R1-1)))
def ok_R0(R0):
    R1=R0**2; S=3*R0**-10+4*P(R0)
    return dict(tame_near=8/R0<=.25*(1+2*R0)**-k, tame_far=8/R0*(32*(1+R0))**k<=.25, wild_near=S<=(1+2*R1)**-k/8, wild_far=(32*(1+R1))**k*S<=1/8)
R0=100.
while not all(ok_R0(R0).values()): R0*=1.1
print('smallest R0 on the list: %.3e'%R0,ok_R0(R0))
R1=R0**2
def ok_r0(L):   # r0=exp(-L)
    a=4*log(16*R1)/(L/2-log(2)); b=4*exp(k*(log(4)-L/2)); c=4*exp(k*(log(16)-L))
    return a+b<=(1+2*R1)**-k/8 and c<=1/8 and L>=log(R0**10)+20
L=100.
while not ok_r0(L): L*=1.05
print('then r0=exp(-%.3e) satisfies (H2)- and far-conditions; nothing in these conditions involves l, N_2, theta, tau, K_0, eps_1'%L)
