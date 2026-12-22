"""Check of Section 2.5 on finite trees (not part of any proof).

On the ball of radius r in T_d with random labels:
 (a) compute all messages Z(u->v) from the recursion Z(u->v) = Psi(U_v,pi_v; {Z(v->w): w~v, w!=u});
 (b) compute phi(v) = Psi(U_v,pi_v; {Z(v->w): w~v}) and test that phi is a proper colouring;
 (c) run the sequential rule (vertices in the order of U; random free colour; forced vertices at once)
     with the same labels and test that it gives the same colouring and the same colouring times.
"""
import random, sys
def ball(d,r):
    adj=[[]]; layer=[0]
    for h in range(r):
        new=[]
        for v in layer:
            for _ in range(d-len(adj[v])):
                w=len(adj); adj.append([v]); adj[v].append(w); new.append(w)
        layer=new
    return adj
def psi(U,pi,ev,k):
    N=set()
    for t,c in sorted(ev):
        if t>U: break
        N.add(c)
        if len(N)==k-1: return (t,(set(range(k))-N).pop())
    for c in pi:
        if c not in N: return (U,c)
def run(d,k,r,rng,adj):
    n=len(adj); U=[rng.random() for _ in range(n)]; pi=[rng.sample(range(k),k) for _ in range(n)]
    order=[0]; par=[-1]*n
    for v in order:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; order.append(w)
    Z={}
    for v in reversed(order[1:]): Z[(par[v],v)]=psi(U[v],pi[v],[Z[(v,w)] for w in adj[v] if w!=par[v]],k)
    for v in order:
        for w in adj[v]:
            if w!=par[v]: Z[(w,v)]=psi(U[v],pi[v],[Z[(v,z)] for z in adj[v] if z!=w],k)
    phi=[psi(U[v],pi[v],[Z[(v,w)] for w in adj[v]],k) for v in range(n)]
    proper=all(phi[v][1]!=phi[w][1] for v in range(n) for w in adj[v])
    col=[None]*n; free=[set(range(k)) for _ in range(n)]
    for s in sorted(range(n),key=lambda v:U[v]):
        if col[s] is not None: continue
        t=U[s]; col[s]=(t,next(c for c in pi[s] if c in free[s])); st=[s]
        while st:
            v=st.pop()
            for w in adj[v]:
                if col[w] is None:
                    free[w].discard(col[v][1]); assert free[w]
                    if len(free[w])==1: col[w]=(t,next(iter(free[w]))); st.append(w)
    return proper, col==phi
rng=random.Random(20261221)
for d,k,r,m in ((4,3,6,200),(6,4,4,200),(5,4,5,100),(5,3,5,100),(6,3,4,100),(3,3,8,100)):
    adj=ball(d,r); res=[run(d,k,r,rng,adj) for _ in range(m)]
    print(f"d={d} k={k} ball of radius {r} ({len(adj)} vertices), {m} samples: proper {sum(a for a,b in res)}/{m}, equal to the sequential rule {sum(b for a,b in res)}/{m}")
