# Curated by Paata Ivanisvili
# Test of Lemma 5.1 of constructor_A_part4.md with balls of radius 12 instead of 100 (random dense self-avoiding paths and staircases).
import random, sys, math
from collections import deque
def saw(L, seed):
    rng=random.Random(seed)
    # snake-like start then backbite moves in an N x N box with free space around
    N=int(L**0.5)+1
    P=[(x if y%2==0 else N-1-x, y) for y in range(N) for x in range(N)][:L]
    pos={u:i for i,u in enumerate(P)}
    B=int(N*1.6)
    for t in range(40*L):
        if rng.random()<0.5: P.reverse(); pos={u:i for i,u in enumerate(P)}
        x,y=P[-1]; dx,dy=rng.choice([(1,0),(-1,0),(0,1),(0,-1)]); v=(x+dx,y+dy)
        if not(-B//4<=v[0]<B and -B//4<=v[1]<B): continue
        if v in pos:
            j=pos[v]
            if j<len(P)-2:
                P[j+1:]=P[j+1:][::-1]
                for i in range(j+1,len(P)): pos[P[i]]=i
        else:
            u=P.pop(0); del pos[u]; P.append(v); pos={w:i for i,w in enumerate(P)}
    return P
def nb(z): return [(z[0]+1,z[1]),(z[0]-1,z[1]),(z[0],z[1]+1),(z[0],z[1]-1)]
def check(P, r0):
    S={u:i for i,u in enumerate(P)}
    n=len(P); cases=0; hard=0; bad=0
    xs=[p[0] for p in P]; ys=[p[1] for p in P]
    for x in range(min(xs)-r0-1,max(xs)+r0+2):
        for y in range(min(ys)-r0-1,max(ys)+r0+2):
            best=None
            for i,p in enumerate(P):
                d=(p[0]-x)**2+(p[1]-y)**2
                if best is None or d<best[0]: best=(d,[i])
                elif d==best[0]: best[1].append(i)
                if best[0]<r0*r0: break
            if best[0]<r0*r0 or best[0]>=(r0+1)**2: continue
            for m in best[1]:
                Y=P[m]
                if any(max(abs(P[e][0]-Y[0]),abs(P[e][1]-Y[1]))<=3 for e in (0,n-1)): continue
                cases+=1
                for sg in (1,-1):
                    ok=False
                    for c in nb(Y):
                        if c in S or (c[0]-x)**2+(c[1]-y)**2>=best[0]: continue
                        if any(z in S and S[z]!=m and S[z]!=m+2*sg for z in nb(c)): continue
                        # search a path from c to the centre through sites in the ball without neighbours in s
                        q=deque([c]); seen={c}
                        while q and not ok:
                            u=q.popleft()
                            if u==(x,y): ok=True; break
                            for v in nb(u):
                                if v in seen or v in S or (v[0]-x)**2+(v[1]-y)**2>=best[0]: continue
                                if any(z in S for z in nb(v)): continue
                                seen.add(v); q.append(v)
                        if ok: break
                    if not ok: bad+=1
    return cases,bad
tot=0; b=0
for seed in range(6):
    P=saw(400,seed); c,d=check(P,12); tot+=c; b+=d
print('touching positions',tot,'failures',b)
P = []
for k in range(40): P += [(k, -k), (k, -k-1)]
print('staircase', check(P, 12), 'reversed', check(P[::-1], 12))
for seed in range(5):
    rng = random.Random(seed); P = [(0, 0)]
    while len(P) < 160:
        x, y = P[-1]; P.append((x+1, y) if rng.random() < 0.5 else (x, y-1))
    print('random staircase', check(P, 12))
