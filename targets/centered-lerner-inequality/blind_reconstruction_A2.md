Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): critical exponents of the centered maximal function

EARLY DRAFT, saved Monday 21 December 2026, PT. Inputs: `blind_statements_A2.md`, `blind_statements_A.md`, my own `blind_reconstruction_A.md`, published literature.

## 0. Verdicts (preliminary; proofs being written)

| Statement | Verdict |
|---|---|
| Theorem 1 | VALID |
| Proposition 2 | VALID |
| Theorem 3 | VALID |
| Theorem 4 | VALID, for all n >= 20000 as stated |
| Proposition 5 | VALID |

## Route in a few lines

1. Indicators suffice up to a factor N: ||M^N f||_p^p >= (R_N(p)-1)/(C N) ||f||_p^p (layer cake, integration in ds/s over (e^{-CN},1)). Lerner's inequality at p gives
   R_N(p) >= A^{Np}. Hence Theorem 1(a); the same estimate shows that P(K) is open. Proposition 2: iterate a weak-type version for p' < p to get exponential growth.
2. Proposition 5: f(x) 1_{TK_2}(y), T -> infinity; outside TK_2 only radii r >= dist are active.
3. Isotropic position makes every fixed point superharmonic. a_K(RS) >= a_K(R) a_K(S) gives alpha(K).
4. Harnack inequality v_K(x) <= C a_K(2||x||) by sliding paraboloids (Alexandrov-Bakelman-Pucci argument for averages over x+rK with uncontrolled r). Hence q_0 = n/alpha.
5. Improved local estimate: density delta of E in B gives M^J 1_E >= c delta^{alpha'/(alpha'+2-eps)} on B for every alpha' > alpha(K). Hence p_0 >= 1 + 2/alpha.
6. Theorem 4: in isotropic position K' = B^{n-1}(sqrt(n+1)) x [-sqrt3, sqrt3]; one step of M gains a factor >= 1.2 over |x|^{2-n} on the cone |x_n| ~ 1.2 |x|/sqrt n,
   one sphere average carries this gain to all |x| = 2n, so v >= 1.0025 |x|^{2-n} there, and alpha(K) <= n-2 - log(1.0025)/log(2n) < n-2 - 2/(n-1).
