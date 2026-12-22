# Curated by Paata Ivanisvili
# Numerical check of formula (1), P*l + R*conj(l) = 0, on dissections of rectangles and hexagons found by exact cover
# (30-60-90 grid; pieces and reflected pieces; even numbers of pieces are allowed, so that l need not vanish).
import random, cmath, math, sys
import claim2_polydrafters as D
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
chi=lambda k: 1j**(k%4)            # direction exp(i*pi*k/6) -> i^k ; chi(-1) = i^6 = -1
assert abs(chi(6)+1)<1e-12
SQ3=math.sqrt(3)
def ell(P):
    s=0
    for a,b in D.boundary(P):
        t,k,L=D.dirlen(a,b)
        if t=='E': s+=chi(2*k)*L
        else: s+=chi(2*k+1)*L*SQ3       # the vector (1,1) has the length sqrt(3)
    return s
def placements(P):
    out={}; Q=list(P)
    for f in range(2):
        for r in range(6):
            out.setdefault(D.norm(Q),(f,r)); Q=[D.cell(*[D.rot(p) for p in c]) for c in Q]
        Q=[D.cell(*[D.ref(p) for p in c]) for c in Q]
    return out
def rho(f,r):                       # direction factor: direct exp(i pi r/3), reversed -exp(i pi r/3)
    return chi(2*r) if f==0 else chi(2*r+6)
def cover(R,orb,limit=20000):
    R=sorted(R,key=lambda c:(sum(p[1] for p in c),2*sum(p[0] for p in c)+sum(p[1] for p in c)))
    idx={c:i for i,c in enumerate(R)}; by={}
    for c in R: by.setdefault(D.home(c)[0],[]).append(D.home(c)[1])
    pl=[[] for _ in R]
    for O,fr in orb.items():
        h,v=D.home(O[0])
        for w in by.get(h,[]):
            t=(v[0]-w[0],v[1]-w[1]); m=0; f=10**9; ok=True
            for c in O:
                i=idx.get(D.shift(c,t))
                if i is None: ok=False; break
                m|=1<<i; f=min(f,i)
            if ok: pl[f].append((m,fr))
    for p in pl: random.shuffle(p)
    full=(1<<len(R))-1; cnt=[0]; seen=set()
    def rec(m,used):
        if m==full: return used
        if m in seen: return None
        cnt[0]+=1
        if cnt[0]>limit: return None
        i=(~m&(m+1)).bit_length()-1
        for q,fr in pl[i]:
            if not m&q:
                r=rec(m|q,used+[fr])
                if r is not None: return r
        seen.add(m); return None
    return rec(0,[])
def main():
    regs=[D.region_rect(k,j,x) for k,j,x in ((2,2,0),(3,2,0),(4,2,3),(3,3,0),(2,4,0),(4,3,0))]+[D.region_hex(1,1,1),D.region_hex(2,1,1),D.region_hex(2,1,0),D.region_hex(2,2,1)]
    tested=nontriv=rev=0; worst=0; PQ=set()
    for k,S in D.grow(6):
        S=[p for p in S if D.simple(p)]
        for P in S:
            orb=placements(P); l=ell(P)
            for R in regs:
                if len(R)%k: continue
                for rep in range(3 if k<=4 else 1):
                    u=cover(R,orb)
                    if u is None: break
                    p=sum(rho(f,r) for f,r in u if f==0); q=sum(rho(f,r) for f,r in u if f==1)
                    worst=max(worst,abs(p*l+q*l.conjugate())); tested+=1
                    nd=sum(1 for f,r in u if f==0)
                    # parity statement: P = number of direct pieces, R = number of reversed pieces modulo (1+i)
                    assert (round(p.real)+round(p.imag)-nd)%2==0 and (round(q.real)+round(q.imag)-(len(u)-nd))%2==0
                    if abs(l)>1e-9 and abs(p)>1e-9: nontriv+=1; PQ.add((round(abs(p),3),round(abs(q),3)))
                    if 0<nd<len(u): rev+=1
                    if len(u)%2: assert abs(l)<1e-9
    print('dissections',tested,'with direct and reversed pieces',rev,'with l != 0 and P != 0',nontriv,'largest |P l + R conj l|',worst)
    print('values of (|P|,|R|) with l != 0, P != 0:',sorted(PQ)[:20])
if __name__=='__main__': main()
