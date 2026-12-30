Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

Title: Polynomial Lebesgue constants for Leja points on plane graphs, smooth curves and Cantor sets
Version 1.0, 30 December 2026, 04:08 PT. 30 pages. md5 of main.tex: 12496bf448767ff1901c1f524d093f58. Problem N162 (partial).

## Main results

- Theorem 1: outer boundary contained in a finite plane graph with C^4 edges and without cusps (re-entrant corners, letter T, crosses, all finite unions of segments). Theorem 2: disjoint C^{1,alpha} curves and arcs. Theorem 3: all uniformly perfect and uniformly disconnected sets. In all cases Lambda_n <= C n^C, |w_n'(x_k)| >= n^{-C}||w_n||/C, ||w_n|| <= C n^C cap(K)^n, x_0 arbitrary.
- Theorem 4 and Corollary 5: criterion ("hitting property"). Corollary 6: the Key Lemma of the source for all sets with this property. Proposition 5.18: the stronger supermartingale condition fails at re-entrant corners.

## Checks before the paper audits

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1, straight edges | VALID WITH FIXES, all fixes built in | PROVED, main claim at level 2, operator at level 1 |
| Theorem 1, curved edges (C^4) | VALID WITH FIXES, all fixes built in | **none** (the blind statements exclude curved sides) |
| Theorems 2 and 3 | VALID; VALID WITH FIXES | PROVED, level 1 |
| Corollary 6 | **none** | **none**; one reader (the integrator) and a numerical test |

Details: targets/leja-general-3/AUDIT.md.

## Sources (md5)

constructor_B.md 8be16ca37ccda69edfbaddc5ba146178; constructor_B2.md 134ccfba01b170d33c3c72be92546fcd; constructor_B2_curved.md 409a17240423a9b9ebc7d6951756bb65; constructor_B3.md e1d005530bc9dfb24c96eea1d362048c; constructor_B4.md c1e47ae129c50de89a364a228b4651d0.
Blind reconstructions: of B a2137c02e320e2d6c3be17b208f86bbd; of B2 179ea28112b70756b664573befae3136; of B3 f1d80aa4860c022d5fe7ea97e4236a48; of B4 b15f898c04f8a3c8e8e5951bf43e1a1e.
Hostile audits: of B a9c91aca505984f2c01d255bc32d4469; of B2 d3874c8f5891d6503f4a76e2d94511cc; of B3 4b505205b6a05778a1adf2942a5612e2; of B4 f40d5946bc1883aff2b3d02f192ba54e.

## New in this text, points for the paper auditors

1. **Corollary 6 (Key Lemma) has only one reader.** Attack it first: the chain defined by a path of Z, and the case |x_q-x_0| < Delta.
2. **Curved edges have only one of the two checks.** Places: Lemma 5.4 (conformal map of a curved sector), Lemma 5.5(b), (f), formula (5.5), the function N in Lemma 5.7, the arc length in Section 5.7.
3. Section 2: the reduction with the rule "add a node only if its cost is positive" (Lemmas 2.2, 2.3), and Lemma 2.5 for x_0 not on Gamma.
4. Section 3 (curves) and Section 4 (Cantor sets) follow the proofs of the blind readers. Critical: Lemma 4.6 (flux), Lemma 4.10 (positivity of J for small s), Lemmas 4.15 and 4.16 (costs); the use of [BGHH, Corollary 2.13(c)] and [CK, Theorem 1.1].
5. Section 5 follows constructor_B2.md and its addendum, with all fixes of the hostile audit. Critical: Lemma 5.7 (compensating kernel), Lemma 5.9 and the treatment of re-entrances in Lemmas 5.10 and 5.12, Lemma 5.16 (T_{F_i} in place of T_{F_{i+1}}), Lemma 5.17 (attempts). The blind reader has a second, different proof for straight edges.
6. Proposition 5.18 is from the hostile audit of B4 (Section 4 there), written for processes.

## Code

code/key_lemma_test.py (exact evaluation of I_tau, output in key_lemma_test.txt), code/check_formulas.py (formula (3.3) and an elementary inequality). Evidence only.
