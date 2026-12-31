# Curated by Paata Ivanisvili
# U13: one long piece and isolated short pieces in both sets; S = [0,1] + q pieces of total length 1 at distances 1, Sigma = [0,w] + N pieces of total length w at distances w, w = 3; |S||Sigma| = 12.
from combs import E
def tail(L, q): X = [(0., L)]; [X.append((X[-1][1]+L, X[-1][1]+L+L/q)) for _ in range(q)]; return X
w = 3.; print('E([0,1],[0,3]) =', round(E([(0., 1.)], [(0., w)]), 3), '; with tails (q,N):', {(q, N): round(E(tail(1., q), tail(w, N)), 3) for q, N in ((3, 3), (4, 4), (6, 3))}, '; pi|S||Sigma| =', 37.7)
