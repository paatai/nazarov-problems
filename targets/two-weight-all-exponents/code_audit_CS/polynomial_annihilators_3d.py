# Curated by Paata Ivanisvili
# n = 3: Riesz vector (expected 10 = dim of the Killing fields of R^4), one operator, and the second order Riesz system (CS.6 (2): many annihilators)
from polynomial_annihilators import nullity,R
import numpy as np
P=dict(n=3,X=10,G=90,w=(.6,.9),cen=(3.5,5.5))
for d in (0,1,2): nullity(d=d,symbols=[R(0),R(1),R(2)],name='Riesz vector n=3 (expected 4,10,10)',**P)
for d in (1,2):
    nullity(d=d,symbols=[R(0)],name='one Riesz transform n=3 (C1(ii): 1)',**P)
    nullity(d=d,symbols=[lambda om:np.exp(1j*(1.1*om[0]+.6*om[1]*om[2]*om[0]))],name='unimodular n=3 (C1(iii): 1)',**P)
S=[lambda om:-om[0]**2,lambda om:-om[1]**2,lambda om:-om[0]*om[1],lambda om:-om[0]*om[2],lambda om:-om[1]*om[2]]
for d in (0,1,2): nullity(d=d,symbols=S,name='second order Riesz system n=3 (>= 6, 24, 54)',**P)
S2=[lambda om:-om[0]**2,lambda om:-om[0]*om[1]]
