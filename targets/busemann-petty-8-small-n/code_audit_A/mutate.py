# Curated by Paata Ivanisvili
# sanity test of verify.cpp: damaged certificates must fail
import subprocess, random, re
L=open('cert.txt').read().split('\n'); random.seed(5)
run=lambda t: subprocess.run(['./verify'],input=t,capture_output=True,text=True).stdout.strip().split('\n')[-1][:60]
print('original:',run('\n'.join(L)))
def edit(i,j,f):
    M=list(L); w=M[i].split(); w[j]=repr(f(float(w[j]))); M[i]=' '.join(w); return '\n'.join(M)
idx=[i for i,l in enumerate(L) if l and l[0] in '-0123456789']
rows=[]
for name,(i,j,f) in {'cell 1: m x 3':(L.index([l for l in L if l.startswith('CELL')][0])+4,0,lambda t:3*t),'cell 1: N1-1 halved':(L.index([l for l in L if l.startswith('CELL')][0])+1,0,lambda t:.5*t),
  'cell 9: m x 3':(L.index([l for l in L if l.startswith('CELL')][8])+4,0,lambda t:3*t),'cell 9: v halved':(L.index([l for l in L if l.startswith('CELL')][8])+2,0,lambda t:.5*t),
  'cell 9: B x 0.8':(L.index([l for l in L if l.startswith('CELL')][8])+3,0,lambda t:.8*t),'cell 21: p8 multiplier removed':(L.index([l for l in L if l.startswith('CELL')][20])+4,8,lambda t:0*t),
  'region I: N1-1 x 0.9':(1,0,lambda t:.9*t),'empty cell 1: eta x 0.9':(L.index([l for l in L if l.startswith('NO')][0])+1,3,lambda t:.9*t)}.items():
    r=subprocess.run(['./verify'],input=edit(i,j,f),capture_output=True,text=True); print('%-32s'%name, r.stdout.strip().split('\n')[-1][:12],'|',r.stderr.strip().split('\n')[0][:70])
M=[l.replace('1.022','1.0221',1) if l.startswith('CELL 1.022') else l for l in L]; r=subprocess.run(['./verify'],input='\n'.join(M),capture_output=True,text=True).stdout; print('gap between cells               ',r.strip().split('\n')[-1][:12],'|',[x for x in r.split('\n') if 'GAP' in x][:1])
