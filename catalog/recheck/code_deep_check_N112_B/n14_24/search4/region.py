# Curated by Paata Ivanisvili
# parameter region of the covariance position with the entropy bound n log s - log A <= E_n, E_n=(n/2)log(pi(n+2))-log Gamma(1+n/2)-1.2296 n
from math import log,exp,lgamma,pi,sqrt
from geo import *
def En(n): return n/2*log(pi*(n+2))-lgamma(1+n/2)-1.2296*n
def Sn(n): return exp(En(n)/(n-1))
def smax(n,A): return exp((En(n)+log(A))/n)
if __name__=="__main__":
    for n in (14,16,18,19,20,22,24,26,30,34,38,45,50,60,70,80,89,100,111):
        S=Sn(n); print("n=%d S_n=%.4f s(A=1)=%.4f"%(n,S,smax(n,1.0)),end="  ")
        for C in (.94,1.0,1.1,1.2,1.32): print("C=%.2f r=%.3f R=%.3f R/r=%.3f cmax=%.3f |"%(C,S*L0(C,n),S*H0(C,n),H0(C,n)/L0(C,n),C*S),end=" ")
        print()
