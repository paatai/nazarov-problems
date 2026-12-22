# Curated by Paata Ivanisvili
"""Exact combinatorial check of Section 5 on integer grids (angles i*pi/(2N), i = 0..N).

J(i,g) = [ |i-g| , fold(i+g) ], fold(k) = k if k <= N else 2N-k, 1 <= g <= N-1 (i.e. 0 < gamma < pi/2).
(A) Lemma 6: is there a non-empty set S of {1..N-1} and a choice g(i), i in S, with J(i,g(i)) n {1..N-1} contained in S and i NOT in J(i,g(i)) for all
    i in S?  The choices for different i are independent, so the largest such S is found by deleting points until nothing changes.
(B) End of the proof: all (a,b,g0), 0 <= a < b <= N, with J(i,g0) contained in [a,b] for all i in [a,b] n {1..N-1}.  Expected: only (0,N,g0).
(C) The same as (A), (B) with g = N allowed (gamma = pi/2, i.e. lambda = 0): here both statements must fail (Radon-type solutions).
"""
def fold(k, N): return k if k <= N else 2 * N - k
def J(i, g, N): return abs(i - g), fold(i + g, N)
def lemma6(N, gmax):
    S = set(range(1, N))
    while True:
        bad = [i for i in S if not any((not (J(i, g, N)[0] <= i <= J(i, g, N)[1])) and
               all(k in S for k in range(max(1, J(i, g, N)[0]), min(N - 1, J(i, g, N)[1]) + 1)) for g in range(1, gmax + 1))]
        if not bad: return S
        S -= set(bad)
def end(N, gmax):
    out = []
    for g in range(1, gmax + 1):
        for a in range(N):
            for b in range(a + 1, N + 1):
                if all(a <= J(i, g, N)[0] and J(i, g, N)[1] <= b for i in range(max(a, 1), min(b, N - 1) + 1)): out.append((a, b, g))
    return out
if __name__ == '__main__':
    r = [len(lemma6(N, N - 1)) for N in range(2, 81)]
    print('(A) N = 2..80, gamma < pi/2: size of the largest bad set S:', set(r))
    ok = True
    for N in range(2, 61):
        e = [(a, b) for a, b, g in end(N, N - 1)]
        ok &= all(x == (0, N) for x in e)
    print('(B) N = 2..60, gamma < pi/2: only [a,b] = [0,pi/2] satisfies (5.1):', ok)
    for N in (4, 10, 20):
        e = [x for x in end(N, N) if x[:2] != (0, N)]
        print('(C) N = %d, gamma = pi/2 allowed: largest bad set has %d points; proper [a,b] with (5.1): %d (all with gamma = pi/2: %s)'
              % (N, len(lemma6(N, N)), len(e), all(x[2] == N for x in e)))
