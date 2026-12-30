# Curated by Paata Ivanisvili
# worst cases of trop22 with finer grids
import numpy as np, trop22 as T
C=[((.001,1.466,.999),(.997,1.603,.003)),((.021,.049,.979),(.955,.053,.045)),((.002,1.658,.998),(.005,1.986,.995)),((.057,.091,.943),(.06,.12,.94)),((.947,.013,.053),(.973,.796,.027)),((.01,.02,.99),(.99,.02,.01)),((.05,.02,.95),(.05,.02,.95))]
for S,G in C:
    for n0 in (50,100,200):
        r=T.bounds(S,G,n0); print(S,G,n0,'min',round(min(r['B1'],r['B2'],r['B3'],r['B4']),4),{k:round(float(v),4) for k,v in r.items()},flush=True)
