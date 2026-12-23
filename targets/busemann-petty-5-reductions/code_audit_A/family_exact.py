# Curated by Paata Ivanisvili
# Exact test of Section 4 for the whole family P_{p,q} (Lemmas 3 and 4, formulas (4.4), (4.5)) at several rational parameters, with the routines of polytope_exact.py:
# facets of conv(points of Lemma 3) against the inequalities (4.1), volume 16-8p^2 q, values at (1,1,0) and (1,m,0), minimum over facet normals.
from fractions import Fraction as F
from itertools import permutations, product
import contextlib, io
src=open('polytope_exact.py').read().split('# ---- cross-check of Lemma 5')[0].split('\n')
src='\n'.join("V=VV" if l.startswith('V=sorted') else l for l in src)
src=src.replace("assert len(V)==38 and all(","assert all(").replace(" and vol==vol2==965680"," and vol==vol2").replace("assert m==F(2191455,2921182)>F(3,4)","")
orbit=lambda p:{tuple(s*c for s,c in zip(sg,q)) for q in permutations(p) for sg in product((1,-1),repeat=3)}
for p,q in ((F(27,40),F(1,4)),(F(2,3),F(1,5)),(F(7,10),F(1,3)),(F(3,4),F(1,2)),(F(1,2),F(1,4)),(F(9,10),F(1,10))):
    m=1-q/p; a=2-q; g={'VV':sorted(orbit((F(1),F(1),F(1)))|orbit((a,F(0),F(0)))|orbit((2-p,p,p)))}
    with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
    ineq={tuple(c/2 for c in n) for n in orbit((1,1,0))}|{tuple(c/a for c in n) for n in orbit((F(1),m,F(0)))}
    assert set(g['fac'])==ineq and g['vol']==16-8*p*p*q
    Y=min(2/(1+m),a/(1+m*m)); v1=(3-p*q)/(4-2*p*p*q); v2=(2-q)*(4*Y-Y*Y-p*q)/(8-4*p*p*q) if p<=Y<=2-p else None
    assert g['q']((1,1,0))==v1 and (v2 is None or g['q']((1,m,0))==v2)
    print('p=%s q=%s: facets %d = (4.1), |P| = %s, value at (1,1,0) = %s = %.6f (>3/4: %s, p>2/3: %s), value at (1,m,0) = %s, min over facet normals = %.6f'%(p,q,len(g['fac']),g['vol'],v1,float(v1),v1>F(3,4),p>F(2,3),('%.6f'%float(v2) if v2 is not None else 'case Y outside [p,2-p]: %.6f'%float(g['q']((1,m,0)))),float(min(g['res']))))
