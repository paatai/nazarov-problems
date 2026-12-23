# Curated by Paata Ivanisvili
# Side test for the labellings of pent_fixed.cpp: unknown lengths of all edges (> 0) and side lengths s_1..s_5 > 0 of the closed pentagon.  usage: python3 pent_fixed.py file
# A labelling is discarded by an exact rational argument if possible: the equations "side = sum of its edges" and "the three sides of the triangle are equal" imply a relation
# between s_1..s_5 that is impossible for positive numbers, or has no solution among the closed pentagons (floating point, margin printed).
import sys, math, numpy as np
from scipy.optimize import linprog
ORD=[[8,4,4,10,10],[4,6,8,10,8],[4,6,10,8,8],[2,6,9,11,8],[2,6,11,9,8],[2,6,11,8,9],[2,6,9,8,11]]
for line in open(sys.argv[1]):
    w=line.split(); o=int(w[0]); R=[[ord(c)-97 for c in x] for x in w[1].split('|')[:-1]]; N=len(R)
    lab={ord(x[0])-97:x[2:] for x in w[2:]}
    def face(a,b):                                     # canonical name of the face to the left of a->b
        cyc=[];
        while (a,b) not in cyc:
            cyc.append((a,b)); r=R[b]; c=r[(r.index(a)-1)%len(r)]; a,b=b,c
        return min(cyc)
    third=[x for x in R[1] if x in R[0] and face(0,1)==face(1,x)][0]; out={0,1,third}
    E={}; 
    for u in range(N):
        for v in R[u]:
            if u<v and not (u in out and v in out): E[(u,v)]=len(E)
    nv=len(E)+5+1; A=[]; b=[]
    for u in range(N):
        if u in out: continue
        d=len(R[u]); L=lab[u]; cor=[i for i in range(d) if L[i]!='-']; fc=[face(u,y) for y in R[u]]
        # corner i lies between the edges to nb i and nb i+1 (counterclockwise); the side from corner i to the next corner i' consists of the edges to nb i+1..i'
        for t in range(5):
            i,i2=cor[t],cor[(t+1)%5]; p,q=int(L[i])-1,int(L[i2])-1; side=p if (p+1)%5==q else q; assert (p+1)%5==q or (q+1)%5==p
            row=np.zeros(nv); j=i
            while j!=i2:
                j=(j+1)%d; y=R[u][j]; row[E[(min(u,y),max(u,y))]]+=1
            row[len(E)+side]-=1; A.append(row); b.append(0)
    tot=[]
    for x in (0,1,third):
        row=np.zeros(nv)
        for y in R[x]:
            if y not in out: row[E[(min(x,y),max(x,y))]]+=1
        tot.append(row)
    A.append(tot[0]-tot[1]); A.append(tot[0]-tot[2]); b+=[0,0]
    al=ORD[o]; th=[0]
    for j in range(1,5): th.append(th[-1]+12-al[j])
    def solve(closed):
        AA=list(A); bb=list(b)
        if closed:
            for f in (math.cos,math.sin):
                row=np.zeros(nv)
                for j in range(5): row[len(E)+j]=f(math.pi*th[j]/12)
                AA.append(row); bb.append(0)
        row=np.zeros(nv); row[len(E):len(E)+5]=1; AA.append(row); bb.append(1)
        G=np.zeros((nv-1,nv)); G[:,:nv-1]=-np.eye(nv-1); G[:,nv-1]=1
        r=linprog(-np.eye(nv)[nv-1],A_ub=G,b_ub=np.zeros(nv-1),A_eq=np.array(AA),b_eq=np.array(bb),bounds=[(-1,2)]*nv,method='highs')
        return (-r.fun, r.x) if r.status==0 else (None,None)
    m0,x0=solve(False); m1,x1=solve(True)
    print('order',o,'largest possible minimum of the lengths: without closing equation',None if m0 is None else round(m0,5),' with',None if m1 is None else round(m1,5))
