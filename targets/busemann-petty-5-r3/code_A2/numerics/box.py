# Curated by Paata Ivanisvili
import sys
sys.argv_box=sys.argv[6:]
exec(open('run_final.py').read().split("if __name__=='__main__':")[0])
def boxrows(lo,hi,box):
    """box: dict mode-index -> (a,b) for z_k=E[g^-2 Z_k]"""
    U0,Ug,L0,Lg=zrows(lo,hi);ex=[]
    for k,(a,b) in box.items(): ex.append((Lg[k],b-L0[k]));ex.append((-Ug[k],U0[k]-a))
    return ex
def treat(box,lo,hi,rt=2,verbose=True):
    for r in range(rt):
        x=tighten(lo,hi,boxrows(lo,hi,box))
        if x is None: return 'infeasible',lo,hi,None
        w0=(hi-lo).mean();lo,hi=x
        if w0-(hi-lo).mean()<.0007: break
    v,inf=attempt(lo,hi,boxrows(lo,hi,box))
    if v=='inf': return 'infeasible',lo,hi,None
    return v,lo,hi,inf
if __name__=='__main__':
    for a,b in [tuple(float(q) for q in s.split(':')) for s in sys.argv_box]:
        t0=time.time();v,l2,h2,inf=treat({0:(a,b)},lo,hi)
        print('z_%d in [%.3f,%.3f]:'%(ks[0],a,b),v if isinstance(v,str) else 'max(D-e)<=%.5f e_min %.5f secant %.5f H2 %.3f g[%.3f,%.3f] width %.4f'%(v,inf['emin'],inf['sec'],inf['H2'],l2.min(),h2.max(),(h2-l2).mean()),'time %.1f'%(time.time()-t0),flush=True)
        if inf: print('    ',' '.join('z%d[%.3f,%.3f]'%(ks[k],inf['zl'][k],inf['zu'][k]) for k in range(min(9,len(ks)))),flush=True)
