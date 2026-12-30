# Curated by Paata Ivanisvili
# (a) numbers of Remark 7.2; (b) number of steps in Section 5 for random sets E (own implementation)
import numpy as np, math
print('e^-pi',math.exp(-math.pi),' lower bound',1-math.exp(-2*math.pi)-4*math.exp(-math.pi))
for a in (2,3,5):
    M=math.pi/4*a*a; tail=math.erfc(math.sqrt(2*math.pi)*a/2); print('a=b=',a,'tail',tail,'<= e^{-2M}',math.exp(-2*M),tail<=math.exp(-2*M))
rng=np.random.default_rng(1); worst=0
for tr in range(400):
    # integer grid model: E = set of cells of length 1 in (-n,0); density 1/16 replaced by q=1/3 to see many dense intervals
    n=400; q=1/3; E=(rng.random(n)<rng.choice([0.02,0.08,0.2]))*1; 
    if rng.random()<.5: i=rng.integers(0,n-40); E[i:i+rng.integers(1,40)]=1
    P=np.concatenate([[0],np.cumsum(E)]); x=np.arange(-n,1); phi=P/q-x
    run=np.minimum.accumulate(phi); good=np.where(phi<=run+1e-12)[0]; tot=P[-1]
    if tot==0: continue
    star=good[-1]; c=rng.choice([1,2,5,10]); pos=0; N=0   # threshold c in place of c5/b ; pos=0 means -infinity (E has nothing on the left)
    first=True
    while pos!=star or first:
        Y=[g for g in good if (g>pos or (first and g>=pos)) and g<=star and P[g]-P[pos]<=c]
        if Y: new=max(Y)
        else: new=min(g for g in good if g>pos); assert P[new]-P[pos]>c and new-pos<=tot/q+1e-9
        N+=1; pos=new; first=False
    worst=max(worst,N/(1+2*tot/c)); assert N<=1+2*tot/c and -x[star]<=tot/q+1
print('steps / (1+2|E|/c), max over 400 random sets:',round(worst,3))
