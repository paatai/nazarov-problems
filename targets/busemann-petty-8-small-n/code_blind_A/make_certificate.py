# Curated by Paata Ivanisvili
"""Builds certificate.json: a partition of [1/2, 0.9197] into cells with rational multipliers (floating-point search)."""
import json
from find_certificate import cell
cells=[]; R=.53; d=cell(.5,R,first=True); cells.append(d); print('first',d['t'],flush=True)
END=.9197; W=[.024,.018,.014,.011,.009,.007,.0055,.0045,.0035,.0025,.0015]; k=5
while R<END-1e-12:
    k=max(0,k-1)
    while True:
        R2=min(END,round(R+W[k],6)); d=cell(R,R2,nx=320,slopes=6)
        if d['rel']>=.035 or k==len(W)-1: break
        k+=1
    cells.append(d); print('[%.5f,%.5f] t=%.5f rel=%.3f C=%.3f ka=%.4f'%(R,R2,d['t'],d['rel'],d['J'][1],d['ka']),flush=True); R=R2
json.dump(cells,open('certificate.json','w'),indent=0); print(len(cells),'cells; smallest rel',min(c['rel'] for c in cells[1:]))
