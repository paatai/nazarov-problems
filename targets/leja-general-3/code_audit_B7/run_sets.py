# Curated by Paata Ivanisvili
import numpy as np
def cantor(level,r=3.0):
    x=np.array([0.0])
    for _ in range(level): x=np.concatenate([x/r,x/r+1-1/r])
    X,Y=np.meshgrid(x,x); return (X+1j*Y).ravel()/np.sqrt(2)
def sets(rng):
    circle=np.exp(2j*np.pi*np.arange(4000)/4000)/2
    geo=np.concatenate([[0],*[2.0**-k*np.exp(2j*np.pi*np.arange(7)/7) for k in range(1,48)]])     # accumulates at 0, L_N large
    z=rng.normal(size=1500)+1j*rng.normal(size=1500); seg=np.linspace(0,1,4000)+0j
    return {"circle":circle,"segment":seg,"cantor3":cantor(5),"cantor20":cantor(5,20.0),"geometric":geo,"random":z/(2*np.abs(z).max())}
