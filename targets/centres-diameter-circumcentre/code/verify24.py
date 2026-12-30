# Curated by Paata Ivanisvili
"""Rigorous check for Lemma 24.  usage: ./lemma24 | python3 verify24.py   (certificates are checked by the class Op of verify3.py)"""
import sys,struct,numpy as np,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'verify3.py')).read(); exec(src.replace("\nmain()\n","\n"))
f=sys.stdin.buffer; rd=lambda k:struct.unpack('<%dd'%k,f.read(8*k)); B=[]
while True:
    t=f.read(1)
    if t in (b'',b'Z'): break
    if t==b'C': h=rd(12); n=int(h[4]); Q=h[5:11]; o=Op(n); assert Q[:3]==(0,0,0) and Q[4]==0 and Q[3]==-Q[5]==1-3e-4
    if t==b'N':
        d=rd(4); v=np.frombuffer(f.read(8*o.N*4),dtype='<f8'); nu=d[:3]; assert nu[0]==0; l=np.hypot(nu[1],nu[2]); B.append((nu[1],nu[2],o.bound([v[i*o.N:(i+1)*o.N] for i in range(4)],Q,[x/l for x in nu])*l*(1+1e-14)))
B.sort(key=lambda z:np.arctan2(z[0],z[1])); T=C4*np.cos(.01); assert B[0][0]<=.075*B[0][1] and B[-1][1]<=0; worst=0
for a,b in zip(B,B[1:]):
    w=np.linalg.solve(np.array([[a[0],a[1]],[b[0],b[1]]]),[a[2],b[2]]); worst=max(worst,np.hypot(*w)/T)
print("Lemma 24:",len(B),"directions, max |w|/T = %.6f :"%worst,"VERIFIED" if worst<1-1e-9 else "NOT VERIFIED")
