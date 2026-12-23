# Lemma 2.2: Lambda' u G(p) is a B_s-set; exact integer arithmetic, all multisets of size s.
import itertools, random, sys
from sympy import nextprime, isprime
random.seed(12345)

def G(p, s):
    b = 8*s*p
    L = s*b**(s-1)
    h = b**(s-1)//4
    assert 4*h == b**(s-1)
    out = {}
    for a in range(-(p-1)//2, (p-1)//2+1):
        rho = sum((pow(a, j, p) if a >= 0 else (a**j) % p) * b**(s-j) for j in range(2, s+1))
        assert 0 <= rho <= b**(s-1)//(8*s)
        assert b**(s-1) <= 4*(h+rho) and 16*(h+rho) <= 5*b**(s-1) and 32*(h+rho) <= 5*L
        out[a] = L*a + h + rho
    return out

def is_Bs(S, s):
    S = sorted(S)
    seen = set()
    for t in itertools.combinations_with_replacement(S, s):
        v = sum(t)
        if v in seen:
            return False
        seen.add(v)
    return True

def rand_Bs(D, s, tries=60):
    S = []
    for _ in range(tries):
        x = random.randint(-D, D)
        if x in S:
            continue
        if is_Bs(S+[x], s):
            S.append(x)
    return S

def test(s, Dlist, reps, sub=None):
    n = 0
    for D in Dlist:
        for _ in range(reps):
            Lp = rand_Bs(D, s)
            if random.random() < 0.3 and D >= 1:
                # force the extreme elements
                Lp = [x for x in Lp if x not in (-D, D)]
                for x in (-D, D):
                    if is_Bs(Lp+[x], s):
                        Lp.append(x)
            p = nextprime(max(s, 2*D))       # smallest admissible prime p > max(s,2D)
            g = list(G(p, s).values())
            if sub and len(g) > sub:
                g = random.sample(g, sub)
            assert not set(g) & set(Lp)
            assert is_Bs(list(Lp)+g, s), (s, D, p, Lp)
            n += 1
    return n

print("s=2:", test(2, [1, 2, 3, 5, 8, 13, 20, 30, 41], 25))
print("s=3:", test(3, [1, 2, 3, 5, 8, 11, 14], 12, sub=26))
print("s=4:", test(4, [1, 2, 3, 5, 7], 6, sub=17))
print("s=5:", test(5, [1, 2, 3, 5, 8], 6, sub=13))
print("s=6:", test(6, [1, 2, 4], 4, sub=11))

# Is the shift h needed?
def G0(p, s):
    b = 8*s*p; L = s*b**(s-1)
    return [L*a + sum(((a**j) % p)*b**(s-j) for j in range(2, s+1)) for a in range(-(p-1)//2, (p-1)//2+1)]
bad = 0; tot = 0
for D in [5, 8, 13, 20]:
    for _ in range(20):
        Lp = rand_Bs(D, 2); p = nextprime(2*D); tot += 1
        if not is_Bs(set(Lp) | set(G0(p, 2)), 2) or set(Lp) & set(G0(p, 2)):
            bad += 1
print("without shift, s=2: failures", bad, "of", tot)
