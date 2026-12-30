# Curated by Paata Ivanisvili
# Exact check (integers only): the edgewise signal form (E_4) with constant 1/2 is FALSE.
# sigma -> Bad(sigma) (coordinates 1..4), lambda_j(sigma) = 1 if j in Bad(sigma), 0 otherwise; a_j(s) = table/46.
TAB = {
 '++++':('1',   (12, 46, 26, 46)), '-+++':('13',  (-5, 46, 13, 25)),
 '+-++':('123', (9, -46, 24, 46)), '--++':('1234',(5, 4, -5, -8)),
 '++-+':('1',   (6, 46, -14, 26)), '-+-+':('34',  (2, 2, 1, 1)),
 '+--+':('2',   (-2, -2, -1, -1)), '---+':('2',   (46, 6, 26, -14)),
 '+++-':('1',   (4, 33, 8, -17)),  '-++-':('13',  (4, 4, -3, -3)),
 '+-+-':('12',  (-7, -7, -4, -4)), '--+-':('13',  (33, 4, -17, 8)),
 '++--':('1',   (4, 5, -8, -5)),   '-+--':('24',  (46, -5, 25, 13)),
 '+---':('1',   (-46, 9, 46, 24)), '----':('2',   (46, 12, 46, 26))}
flip = lambda s, j: s[:j] + ('-' if s[j] == '+' else '+') + s[j+1:]
nu = {(s, j): TAB[s][1][j] + TAB[flip(s, j)][1][j] for s in TAB for j in range(4)}
assert min(nu.values()) >= 0
total = 0
for s in TAB:                      # 4*Phi(s,sigma) = sum_{j in Bad(sigma)} ( +-4 a_j(s) - nu_j(s) ), + iff sigma_j = s_j
    total += max(sum((4 if q[int(d)-1] == s[int(d)-1] else -4) * TAB[s][1][int(d)-1] - nu[s, int(d)-1] for d in TAB[q][0]) for q in TAB)
print('46*4*sum_s max_sigma Phi =', total, '  (negative => no kappa exists)')
