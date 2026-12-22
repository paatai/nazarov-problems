# Curated by Paata Ivanisvili
# cells of rho_0 for lower.cpp.  usage: make_cells.py table shift width1 width2 width3 output
# table: lines "rho0 L ..." (lines with # and a first line with other data are skipped); L = table - shift, linear between the nodes of the table
import sys, math
f,sh,w1,w2,w3,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
r=[]
for l in open(f):
    x=l.split()
    if l[0]=='#' or len(x)<2: continue
    if .5<float(x[0])<1.3: r.append((float(x[0]),float(x[1])-sh))
M=math.sqrt(math.pi**2/4-1); assert r[-1][0]>=M
o=[]
for (a,A),(b,B) in zip(r,r[1:]):
    w=w1 if a<1.0999 else (w2 if a<1.1299 else w3); n=math.ceil((b-a)/w-1e-9)
    o+=[(a+(b-a)*k/n,A+(B-A)*k/n) for k in range(n)]
o.append(r[-1])
open(out,'w').write('# Curated by Paata Ivanisvili\n# ends of the cells of rho_0, L = %s - %g, linear between the nodes of the table\n'%(f.split('/')[-1],sh)+''.join('%.10f %.10f\n'%x for x in o)); print(out,len(o)-1,'cells')
