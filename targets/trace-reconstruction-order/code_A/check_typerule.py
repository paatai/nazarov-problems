# Curated by Paata Ivanisvili
# Check of the type rule for the hierarchical words of the size-k SQ construction.
# U_0^+ = '0', U_0^- = '1'; U_j^tau = (U_{j-1}^+)^{P_j} U_{j-1}^{tau*sigma_0} ... U_{j-1}^{tau*sigma_{L-1}} (U_{j-1}^+)^{P_j},
# where sigma_c = 0 means the plus word. Claim: bit at address (m_b..m_1) equals (chi(c_1) - sigma(c_1) t_1)/2 with
# t_b = tau, t_{j-1} = 1 - chi(c_j) + sigma(c_j) t_j, c_j = m_j - P_j.
import random
def build(b, K, sigma):
    L = len(sigma)
    U = {(0, 1): '0', (0, -1): '1'}
    S = [1]; P = [None]
    for j in range(1, b + 1):
        Pj = K * S[j - 1]; P.append(Pj)
        for tau in (1, -1):
            mid = ''.join(U[(j - 1, 1)] if sg == 0 else U[(j - 1, tau * sg)] for sg in sigma)
            U[(j, tau)] = U[(j - 1, 1)] * Pj + mid + U[(j - 1, 1)] * Pj
        S.append(len(U[(j, 1)]))
    return U, S, P
def formula_bit(a, b, S, P, sigma, tau):
    L = len(sigma)
    t = tau
    for j in range(b, 0, -1):
        m = a // S[j - 1]; a = a % S[j - 1]
        c = m - P[j]
        sg = sigma[c] if 0 <= c < L else 0
        ch = abs(sg)
        if j == 1:
            return (ch - sg * t) // 2
        t = 1 - ch + sg * t
for trial in range(30):
    b = random.randint(1, 3); K = random.randint(1, 3); L = random.randint(1, 5)
    sigma = [random.choice((-1, 0, 1)) for _ in range(L)]
    U, S, P = build(b, K, sigma)
    for tau in (1, -1):
        w = U[(b, tau)]
        assert len(w) == S[b]
        for a in range(len(w)):
            assert int(w[a]) == formula_bit(a, b, S, P, sigma, tau), (b, K, sigma, tau, a)
print('type rule verified on 30 random instances; example lengths', S)
