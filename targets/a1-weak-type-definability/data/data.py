# Curated by Paata Ivanisvili
# Lossless packing of three data files of this target.   python3 data.py unpack   writes h96.bin, gT128.bin (constructors) and Z14.bin (blind reader) into the current folder
# and compares the sha256 sums with those of the original files;   python3 data.py unpack Z14   writes only this one;   python3 data.py pack   makes the .xz files from the .bin files.
# The table h64.bin of the constructors is not here: it is in paper/a1-weak-type-definability/certificates/.
# The files contain symmetric tables of double numbers.  Stored are the header, and for one half of the table the differences of the
# 64-bit patterns of neighbouring numbers, sorted by bytes and compressed with xz.  Nothing is rounded.  Needs numpy.
import hashlib,lzma,os,struct,sys
import numpy as np
SUM={'h96':'60666d69c561d828f1f402bca5c7676376e73c0929388c3c9fd5a584f758d383',
     'gT128':'c5c665fa05c7a7d36be3ed2bb69c0076315e9e2b20b0b99073234525b6955c05',
     'Z14':'7f982e15e7917b13698c2003966bb63c8991a0c2011f67565d48815b861b0b2c'}
HERE=os.path.dirname(os.path.abspath(__file__))
def enc(a):
    u=np.ascontiguousarray(a).view(np.uint64); d=u.copy(); d[1:]=u[1:]-u[:-1]
    return np.frombuffer(d.tobytes(),np.uint8).reshape(-1,8).T.tobytes()
def dec(z):
    d=np.frombuffer(np.frombuffer(z,np.uint8).reshape(8,-1).T.tobytes(),np.uint64)
    return np.cumsum(d,dtype=np.uint64).view(np.float64)
def shape(name,b):          # (length of the header, rows, columns, True if the row i is stored up to the diagonal, False if from the diagonal on)
    if name[0] in 'hZ': n=struct.unpack('<i',b[:4])[0]; return 8+8*n,n,n,True
    h=struct.unpack('<8i',b[:32]); return 32+16*h[5],h[2]+1,h[6],False
def pack(name):
    b=open(name+'.bin','rb').read(); assert hashlib.sha256(b).hexdigest()==SUM[name]
    o,r,c,low=shape(name,b); B=np.frombuffer(b[o:o+8*r*c]).reshape(r,c); rest=b[o+8*r*c:]; assert np.array_equal(B[:r,:r],B[:r,:r].T)
    half=enc(np.concatenate([B[i,:i+1] if low else B[i,i:] for i in range(r)]))
    open(os.path.join(HERE,name+'.packed.xz'),'wb').write(lzma.compress(struct.pack('<qq',o,len(rest))+b[:o]+rest+half,preset=9))
def unpack(name):
    z=lzma.decompress(open(os.path.join(HERE,name+'.packed.xz'),'rb').read()); o,l=struct.unpack('<qq',z[:16]); head,rest,t=z[16:16+o],z[16+o:16+o+l],dec(z[16+o+l:])
    o,r,c,low=shape(name,head); B=np.zeros((r,c)); k=0
    for i in range(r):
        m=i+1 if low else c-i; row=t[k:k+m]; k+=m
        if low: B[i,:i+1]=row; B[:i+1,i]=row
        else: B[i,i:]=row; B[i:r,i]=row[:r-i]
    b=head+B.tobytes()+rest; ok=hashlib.sha256(b).hexdigest()==SUM[name]; open(name+'.bin','wb').write(b); print(name+'.bin',len(b),'bytes, sha256','correct' if ok else 'WRONG')
for name in sys.argv[2:] or SUM: (pack if sys.argv[1]=='pack' else unpack)(name)
