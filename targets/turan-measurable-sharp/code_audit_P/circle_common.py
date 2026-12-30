# Curated by Paata Ivanisvili
import numpy as np
def TN(N,y): return .5*((y+np.sqrt(y*y-1))**N+(y-np.sqrt(max(y*y-1,0)))**N)
def basis(N,t):
    w=[N/2-j for j in range(N//2+1)]; c=[]
    for o in w: c+= [np.ones_like(t)] if o==0 else [np.cos(o*t),np.sin(o*t)]
    return np.array(c).T
