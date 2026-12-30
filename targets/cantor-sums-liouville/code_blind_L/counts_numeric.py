# Curated by Paata Ivanisvili
# Method 3: no algebra. theta is computed to 400 binary digits, all digit words are listed as real numbers (fixed point), sorted, and clusters are counted.
# It is printed how large the gaps inside clusters and between clusters are (a wide separation confirms the count).
def root(f,lo,hi,B):
    lo<<=B; hi<<=B
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m,B)>0: hi=m
        else: lo=m
    return lo
def run(name,p,q,mon,n,claim,B=400):
    D=len(mon)
    def f(x,B):
        s=1<<B
        for c in reversed(mon): s=(s*x>>B)+(c<<B)
        return s
    th=root(f,1,3,B); inv=(1<<(2*B))//th
    pw=[1<<B]
    for _ in range(p*q*n+1): pw.append(pw[-1]*inv>>B)
    vals=[0]
    for k in range(n):
        for i in range(q): g=pw[p*q*k+p*i]-pw[p*q*k+p*(i+1)]; vals+= [v+g for v in vals]
        for i in range(p): g=pw[p*q*k+q*i]-pw[p*q*k+q*(i+1)]; vals+= [v+g for v in vals]
    vals.sort(); tol=1<<(B//2); cnt=1; small=0; big=None
    for a,b in zip(vals,vals[1:]):
        d=b-a
        if d>tol: cnt+=1; big=d if big is None else min(big,d)
        else: small=max(small,d)
    print(f"{name} clusters: {cnt}, claimed {claim}: {cnt==claim}; largest gap inside a cluster 2^{small.bit_length()-B}, smallest gap between clusters 2^{big.bit_length()-1-B}")
run("(i)  ",1,2,[1,-3],4,2145); run("(ii) ",1,2,[-1,-1,-2],6,71873); run("(iii)",3,4,[-1,0,-1],3,832499); run("(iv) ",2,5,[-1,-1],2,12249)
