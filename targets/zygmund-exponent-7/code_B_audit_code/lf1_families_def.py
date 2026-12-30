# Curated by Paata Ivanisvili
# Audit of N133 (constructor B): list of structured symmetric spectra used in lemma2_test.py.
import numpy as np
def sums(gens,mult):
    S={0.0}
    for g,m in zip(gens,mult): S={round(s+e*g,9) for s in S for e in range(-m,m+1)}
    return sorted(s for s in S if s>=0)
def spectra(rng,fmax):
    out=[('poly 12','poly',12),('poly 30','poly',30)]
    for n in (13,31,51):
        h=n//2
        for c in (0.25,0.5): out.append(('AP %d %.2f'%(n,c),'freq',[k*c for k in range(h+1)]))
        out.append(('random %d'%n,'freq',[0]+sorted(rng.uniform(0,min(fmax,2*n),h)))); out.append(('lacunary %d'%n,'freq',[0]+list(np.geomspace(0.2,fmax,h))))
    for b in (3,4,5): out.append(('cantor%d 27'%b,'freq',sums([0.5*b**k for k in range(3)],[1,1,1])))
    out+=[('two scale 45','freq',sums([0.5,0.5*25],[2,4])),('two scale 45b','freq',sums([0.5,0.5*25],[4,2]))]
    out+=[('blocks 5x9','blocks',([0,12,26,45,70],5)),('blocks 9x5','blocks',([0,20,50],9)),('blocks 3x15','blocks',([0]+list(np.linspace(8,90,7)),3))]
    return out
