# Curated by Paata Ivanisvili
# Independent construction of the path H of Lemma 6.4 and of the closed path Z of Lemma 4.1 (rows only), from the text.
def adj(a,b): return sum(abs(x-y) for x,y in zip(a,b))==1
U=[(0,0),(1,0),(2,0),(3,0),(4,0),(4,1),(3,1),(2,1),(2,2),(3,2),(4,2),(5,2),(6,2),(7,2),(8,2),(9,2),(10,2),(10,1),(9,1),(8,1),(8,0),(9,0),(10,0),(11,0),(12,0)]
assert all(adj(a,b) for a,b in zip(U,U[1:])) and len(set(U))==25
for K,n1 in ((378,1),(379,3),(420,5),(601,2),(1000,20)):   # k >= n1*K/7 needs (K-54)/6 >= K/7, so K >= 378
    g=(K-43)//12; m=K//2; y=lambda i:21+6*i; rows=[]; boxes=[]
    for i in range(2*g):
        if i<n1:
            R=[(22,y(i))]
            for t in range(g): R+=[(22+12*t+a,y(i)+b) for a,b in U[1:]]
            for t in range(g):
                for off in (1,7): boxes.append((22+12*t+off,y(i)-1))
        else:
            R=[(22,y(i))]
            for q,x in enumerate(range(23,12*g+21)):
                col=[(x,y(i)+h) for h in range(6)]; R+=col if q%2==0 else col[::-1]
            R+=[(12*g+21,y(i)),(12*g+22,y(i))]
        rows.append(R if i%2==0 else R[::-1])
    H=[(20,h) for h in range(m,20,-1)]+[(21,21)]
    for i,R in enumerate(rows):
        if i: a=rows[i-1][-1]; H+=[(a[0],h) for h in range(a[1]+1,y(i))]
        H+=R
    H+=[(21,y(2*g-1))]+[(20,h) for h in range(y(2*g-1),m,-1)]
    S=set(H)
    assert len(S)==len(H) and all(adj(a,b) for a,b in zip(H,H[1:])) and H[0]==(20,m) and H[-1]==(20,m+1)
    assert all(20<=a<=K-21 and 20<=b<=K-21 for a,b in H)
    seen=set()
    for (a,b) in boxes:
        N={(a+i,b+j) for i in range(5) for j in range(5)}; Rm={(a+i,b+j) for i in (1,2,3) for j in (1,2,3)}
        assert not N&seen and all(20<=u<=K-21 and 20<=v<=K-21 for u,v in N); seen|=N
        W=(N&S)-Rm; assert Rm<=S and len(W)==2
        ds=[[r for r in Rm if adj(w,r)] for w in W]; assert all(len(x)==1 for x in ds)
        p,q=ds[0][0],ds[1][0]; assert abs(p[0]-q[0])==2 and abs(p[1]-q[1])==2
    assert len(boxes)>=n1*K/7 and len(H)>=K*K-120*n1*K
    print("K",K,"n1",n1,"rooms",len(boxes),">=",round(n1*K/7,1),"|H|",len(H),">=",K*K-120*n1*K,"ok")
