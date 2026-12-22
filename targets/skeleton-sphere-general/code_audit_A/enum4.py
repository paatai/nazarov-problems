# Curated by Paata Ivanisvili
# Audit: connected maps G on the sphere with V vertices and E edges, all faces of length >= 2, up to homeomorphism (reflections included).
# Every such map is a plane tree plus edges that split a face. Darts 2i,2i+1; rotation nxt (counterclockwise successor).
import sys
def canon(nxt):
    n=len(nxt); prv=[0]*n
    for i,j in enumerate(nxt): prv[j]=i
    best=None
    for R in (nxt,prv):
        for st in range(n):
            id={st:0}; q=[st]; out=[]
            for d in q:
                for t in (R[d],d^1):
                    if t not in id: id[t]=len(q); q.append(t)
                    out.append(id[t])
            out=tuple(out)
            if best is None or out<best: best=out
    return best
def faces(nxt):
    n=len(nxt); seen=[0]*n; F=[]
    for i in range(n):
        if not seen[i]:
            c=[]; j=i
            while not seen[j]: seen[j]=1; c.append(j); j=nxt[j^1]
            F.append(c)
    return F
def dec(code): return [code[2*i] for i in range(len(code)//2)],[code[2*i+1] for i in range(len(code)//2)]
def relabel(code):            # canonical code -> nxt with alpha = xor 1
    s,a=dec(code); n=len(s); lab=[-1]*n; k=0
    for i in range(n):
        if lab[i]<0: lab[i]=k; lab[a[i]]=k+1; k+=2
    nxt=[0]*n
    for i in range(n): nxt[lab[i]]=lab[s[i]]
    return nxt
def verts(nxt):
    n=len(nxt); v=[-1]*n; k=0
    for i in range(n):
        if v[i]<0:
            j=i
            while v[j]<0: v[j]=k; j=nxt[j]
            k+=1
    return v,k
def insert_after(nxt,d,new):  # new dart directly after d in the rotation
    nxt[new]=nxt[d]; nxt[d]=new
def trees(V):
    S={canon([0,1])}
    for _ in range(V-2):
        T=set()
        for c in S:
            nx=relabel(c)
            for d in range(len(nx)):
                m=nx+[0,0]; a=len(nx); m[a+1]=a+1; insert_after(m,d,a); T.add(canon(m))
        S=T
    return S
# corners: the corner after dart d (between d and nxt[d]). Walking a face with j -> nxt[j^1] visits the corners after j^1.
def addedges(S):
    T=set()
    for c in S:
        nx=relabel(c)
        for f in faces(nx):
            cor=[j^1 for j in f]                     # corner after dart cor[i]
            for x in range(len(cor)):
                for y in range(x,len(cor)):
                    a=len(nx)
                    if x!=y:
                        m=nx+[0,0]; insert_after(m,cor[x],a); insert_after(m,cor[y],a+1); T.add(canon(m))
                    else:
                        m=nx+[0,0]; insert_after(m,cor[x],a); insert_after(m,a,a+1); T.add(canon(m))
                        m=nx+[0,0]; insert_after(m,cor[x],a+1); insert_after(m,a+1,a); T.add(canon(m))
    return T
if __name__=='__main__':
    V=int(sys.argv[1]); S=trees(V); tot=0; totn=0
    for M in range(1,2*V-3):
        ok=[]; no=0; simple=0
        for c in S:
            nx=relabel(c); v,k=verts(nx); assert k==V and len(faces(nx))==M
            if min(len(f) for f in faces(nx))<2: continue
            ed=[tuple(sorted((v[2*i],v[2*i+1]))) for i in range(len(nx)//2)]; lo=any(a==b for a,b in ed); ok.append(c); no+=not lo; simple+=(not lo and len(set(ed))==len(ed))
        print(f'N={V} M={M}: all maps {len(S)}, with all degrees of K >= 2: {len(ok)}, without isthmus {no}, G simple {simple}'); tot+=len(ok); totn+=no
        S=addedges(S)
    print('sum',tot,totn)
