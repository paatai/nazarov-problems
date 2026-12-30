# Curated by Paata Ivanisvili
# Case 1 of Lemma P: numerical check of the elementary inequality for sample constants (not part of the proof)
import math,random
random.seed(3)
for C10 in (1,10,1000,1e6):
    X0=7.0
    while not(2.4*C10*math.exp(-.077*X0)<=.01 and 2.4*C10*X0*math.exp(-.077*X0)<=10 and X0>13): X0+=.5
    worst=-9
    for _ in range(200000):
        eps=10**random.uniform(-8,-2); X=X0*10**random.uniform(0,6)
        f=C10*math.exp(-.1*X)
        la=eps*(math.log(2)/10-.11*X); lb=eps*(math.log(2)/10+2.29*X)
        s=(1-f)*math.exp(la)+math.exp(lb-.1*X)*C10
        th=max(.5,1-.05*eps*X0); worst=max(worst,s-th)
    print(C10,'X0=',X0,'max(sum-theta1)=',worst)
