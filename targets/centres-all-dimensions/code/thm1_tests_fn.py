# Curated by Paata Ivanisvili
import numpy as np
from math import factorial,sqrt
def data(P):
    d=P.shape[1]; vol=abs(np.linalg.det(P[1:]-P[0]))/factorial(d); S=0; m=np.zeros(d)
    for i in range(d+1):
        F=np.delete(P,i,0); E=F[1:]-F[0]; a=sqrt(max(np.linalg.det(E @ E.T),0))/factorial(d-1); S+=a; m+=a*F.mean(0)
    return m/S,vol/S,S
