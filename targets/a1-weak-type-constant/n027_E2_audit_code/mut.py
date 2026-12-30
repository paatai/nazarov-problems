# Curated by Paata Ivanisvili
# Mutations of the coarse data file for Q=2 (names as in the table of the report).
import struct,sys,array,random
src='/tmp/n27/cert_Q2_coarse.bin'
raw=open(src,'rb').read(); N,L,n=struct.unpack('<iii',raw[:12]); Q,=struct.unpack('<d',raw[12:20]); o=20
x=list(struct.unpack('<%dd'%(N+1),raw[o:o+8*(N+1)])); o+=8*(N+1); p=list(struct.unpack('<%dd'%L,raw[o:o+8*L])); o+=8*L
W=array.array('d'); W.frombytes(raw[o:]); M=N+1
def idx(k,i,j): return k*M*M+i*M+j
def write(name,W2,Q2=Q,p2=p,x2=x):
    with open(name,'wb') as f: f.write(struct.pack('<iii',N,L,n)+struct.pack('<d',Q2)+struct.pack('<%dd'%(N+1),*x2)+struct.pack('<%dd'%L,*p2)); W2.tofile(f)
kind=sys.argv[1]; V=array.array('d',W)
def addall(i,j,d,ks=range(L)):
    for k in ks:
        V[idx(k,i,j)]+=d
        if i!=j: V[idx(k,j,i)]+=d
if kind=='up': addall(40,60,1e-6)
if kind=='down': addall(40,60,-1e-6)
if kind=='upd': addall(50,50,1e-6)
if kind=='downd': addall(50,50,-1e-6)
if kind=='mid': addall(30,70,-2e-5,range(5,L))
if kind=='edge': addall(60,n,-3e-5)
if kind=='lineB':
    for j in range(20,n+1): addall(n,j,3e-4)
if kind=='outer':
    for i in range(1,n):
        addall(i,n,-2e-4*min(1,x[i])*(1 if i<n-20 else 0),range(0,1))
if kind in('scale','sc2','sc3'):
    for a in range(len(V)): V[a]=W[a]
    for i in range(1,M):
        for j in range(1,M):
            g=W[idx(0,i,j)]
            for k in range(1,L):
                q=idx(k,i,j); V[q]=g-p[k]*Q+{'scale':0.98,'sc2':1.0002,'sc3':1.002}[kind]*(W[q]+p[k]*Q-g)
Q2=Q
if kind=='Q': Q2=Q*(1+1e-5)
write('/tmp/n27/mut.bin',V,Q2)
