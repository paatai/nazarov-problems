"""Check of the sentence in the statement: (n,d) good iff Psi(n/2)+Psi((d-n)/2) <= Psi(3/2)+Psi((d+1)/2);
claimed: true for all n if d<=11, and for every d if min(n,d-n)<=3.  Also lists the good pairs for d<=40."""
from mpmath import mp, digamma as Psi
mp.dps = 30
def good(n, d): return Psi(mp.mpf(n)/2)+Psi(mp.mpf(d-n)/2) <= Psi(mp.mpf(3)/2)+Psi(mp.mpf(d+1)/2)
bad = [(n, d) for d in range(3, 41) for n in range(2, d) if not good(n, d)]
print("pairs with d<=11 that are not good:", [p for p in bad if p[1] <= 11])
print("pairs with min(n,d-n)<=3 that are not good:", [p for p in bad if min(p[0], p[1]-p[0]) <= 3])
print("good pairs with min(n,d-n)>=4, d<=40:", [(n, d) for d in range(12, 41) for n in range(4, d-3) if good(n, d)])
print("first bad pairs:", bad[:12])
