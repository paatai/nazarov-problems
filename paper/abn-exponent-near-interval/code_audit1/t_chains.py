# Curated by Paata Ivanisvili
# Section 7.4, Step 3: number n(i) of the chains of S_f and T_f together for the numbers vartheta_i = (8 nu0)^(-i) vartheta_0.
# nu0 very short intervals on a line, gaps from a grid, every interval contains components of S_f, of T_f, or of both.
# Counted: configurations without an index i < nu0 (version 0.2) and without an index i < 2 nu0 (version 1.0) with n(i)=n(i+1).
import itertools
def chains(pos,idx,t):
    n=1
    for a,b in zip(idx,idx[1:]):
        if pos[b]-pos[a]>=t: n+=1
    return n if idx else 0
for nu in (1,2,3,4):
    q=1/(8*nu); th=[q**i for i in range(2*nu+1)]; grid=sorted({x*f for x in th for f in (.4,.7,.99,1.01,1.5)}|{1e-12})
    if nu==4: grid=grid[::3]
    bad1=bad2=tot=0
    for gaps in itertools.product(grid,repeat=nu-1):
        pos=[0]
        for g in gaps: pos.append(pos[-1]+g)
        for lab in itertools.product((1,2,3),repeat=nu):
            S=[i for i in range(nu) if lab[i]&1]; T=[i for i in range(nu) if lab[i]&2]
            n=[chains(pos,S,t)+chains(pos,T,t) for t in th]; tot+=1
            assert all(a<=b for a,b in zip(n,n[1:])) and n[-1]<=2*nu
            eq=[i for i in range(2*nu) if n[i]==n[i+1]]
            bad2+=not eq; bad1+=not any(i<nu for i in eq)
    print("nu0 =",nu,"cases",tot,"without i < nu0:",bad1,"without i < 2 nu0:",bad2)
