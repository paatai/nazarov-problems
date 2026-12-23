# Curated by Paata Ivanisvili
# Two-point odd arrays of a motif against a constant background (QLB setting):
# g_D(a) = s_a*1[a+D not in I] + 1[a not in I]*s_{a+D},  I = support hull [0,L).
# Print the zeroth and first moments for the Prouhet-Thue-Morse signs of order s, D = 1..L-1.
import itertools
def ptm(s):
    c=[1]
    for v in range(s):
        k=2**v; new=[0]*(len(c)+k)
        for i,x in enumerate(c): new[i]+=x; new[i+k]-=x
        c=new
    return c
for s in (2,3,4,5,6):
    sg=ptm(s); L=len(sg)
    def g(D):
        f={}
        for a in range(L):
            if not (0<=a+D<L): f[a]=f.get(a,0)+sg[a]
        for a in range(-D,L-D):
            if not (0<=a<L) and 0<=a+D<L: f[a]=f.get(a,0)+sg[a+D]
        return f
    bad0=[D for D in range(1,L) if sum(g(D).values())!=0]
    both=[D for D in range(1,L) if sum(g(D).values())==0 and sum(a*v for a,v in g(D).items())==0]
    print('s=%d L=%d antisymmetric=%s  D with M0!=0: %d of %d;  D with M0=M1=0: %s' % (s,L,all(sg[L-1-a]==-sg[a] for a in range(L)),len(bad0),L-1,both[:10]))
