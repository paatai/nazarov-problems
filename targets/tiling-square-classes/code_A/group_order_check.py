# Curated by Paata Ivanisvili
# Sanity check: order of the group G_m = < g_c (c in Z/m) | g_c^m, M1, M2, M3, M4 >  (expected m^2), by coset enumeration (own Todd-Coxeter, HLT).
import sys
def todd_coxeter(ngens, rels, subgens, maxcosets=2000000):
    # generators 0..ngens-1, inverse coded as g+ngens
    inv=lambda g:(g+ngens)%(2*ngens)
    table=[[-1]*(2*ngens)]
    parent=[0]
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    queue=[]
    def merge(a,b):
        a=find(a); b=find(b)
        if a==b: return
        if a>b: a,b=b,a
        parent[b]=a; queue.append(b)
    def coincidence(a,b):
        merge(a,b)
        while queue:
            e=queue.pop()
            for g in range(2*ngens):
                f=table[e][g]
                if f==-1: continue
                table[e][g]=-1
                if table[f][inv(g)]==e: table[f][inv(g)]=-1
                e1=find(e); f1=find(f)
                if table[e1][g]!=-1: merge(f1,table[e1][g])
                elif table[f1][inv(g)]!=-1: merge(e1,table[f1][inv(g)])
                else:
                    table[e1][g]=f1; table[f1][inv(g)]=e1
    def define(c,g):
        if len(table)>=maxcosets: raise MemoryError
        n=len(table); table.append([-1]*(2*ngens)); parent.append(n)
        table[c][g]=n; table[n][inv(g)]=c
        return n
    def scan_fill(c,w):
        while True:
            c=find(c)
            f=c;i=0;b=c;j=len(w)-1
            while i<=j and table[f][w[i]]!=-1: f=find(table[f][w[i]]); i+=1
            if i>j:
                if f!=b: coincidence(f,b)
                return
            while j>=i and table[b][inv(w[j])]!=-1: b=find(table[b][inv(w[j])]); j-=1
            if j<i: coincidence(f,b); return
            if j==i:
                table[f][w[i]]=b; table[b][inv(w[i])]=f; return
            define(f,w[i])
    for w in subgens: scan_fill(0,w)
    c=0
    while c<len(table):
        if parent[c]==c:
            for w in rels:
                if parent[c]!=c: break
                scan_fill(c,w)
            if parent[c]==c:
                for g in range(2*ngens):
                    if table[c][g]==-1: define(c,g)
        c+=1
    return sum(1 for i in range(len(table)) if parent[i]==i), len(table)
def word(l,m):
    # l = list of (class, exponent)
    w=[]
    for c,e in l:
        c%=m
        w += [c]*e if e>=0 else [c+m]*(-e)
    return w
def invw(w,m): return [ (g+m)%(2*m) for g in reversed(w)]
for m in map(int,sys.argv[1:]):
    k=(m-1)//2; rels=[]
    for c in range(m): rels.append([c]*m)
    for p in range(m):
        # M3: 1 = g_p g_{p+1} g_{p+k+1}^-2
        rels.append(word([(p,1),(p+1,1),(p+k+1,-2)],m))
        # M4: g_{p+k} = g_p^2 g_{p+k+1}^-1
        rels.append(word([(p,2),(p+k+1,-1),(p+k,-1)],m))
        # M1: g_{p+1}^2..g_{p+k}^2 = g_p^2 g_{p+1}^2..g_{p+k-1}^2 g_{p+k} g_{p+k+1}^-1
        L=word([(p+i,2) for i in range(1,k+1)],m); Rr=word([(p,2)]+[(p+i,2) for i in range(1,k)]+[(p+k,1),(p+k+1,-1)],m)
        rels.append(Rr+invw(L,m))
        # M2: g_{p+1} g_{p+2}^2..g_{p+k}^2 = g_p g_{p+1}^2 .. g_{p+k}^2 g_{p+k+1}^-2
        L=word([(p+1,1)]+[(p+i,2) for i in range(2,k+1)],m); Rr=word([(p,1)]+[(p+i,2) for i in range(1,k+1)]+[(p+k+1,-2)],m)
        rels.append(Rr+invw(L,m))
    try:
        n,t=todd_coxeter(m,rels,[]); print("m=%d: |G|=%d (expected %d), table size %d"%(m,n,m*m,t))
    except MemoryError: print("m=%d: enumeration did not finish"%m)
