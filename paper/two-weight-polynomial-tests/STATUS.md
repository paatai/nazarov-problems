Curated by Paata Ivanisvili

# Status of the paper "Two-weight inequalities for homogeneous kernels: when tests on polynomials are not enough"

**Status: DRAFT, version 0.9 (Wednesday 30 December 2026, 12:08 PT). Two paper audits pending.** main.tex md5 9f81508944641ad7a35aa5f49ea7a895, 8 pages (references included). No version is published.

## 1. Sources and checks

Sources: constructor_B4.md (md5 222c5c42556ec90f5f89048dfadb6e36), constructor_B5.md (md5 0b49557c400ec1790b2324b41d70d37e). Hostile audit of both: exchange/n017_B45_audit_hostile.md. Companion papers: [IT] = two-weight-indicator-tests, [DC] = two-weight-doubling-cotlar-sadosky, [GK] = two-weight-general-kernels.

| Paper | Source | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1.3 (flat zeros) | B5, Theorem B12 | valid | proved, level 1 (n = 2, p = 2) |
| Theorem 1.4 (zeros of finite order) | B5, Theorem B13 | valid | proved, level 1, in the case of Corollary 1.7(b) |
| Corollary 1.5 (Riesz transforms of every order) | B4, Theorem B10 for order one; for higher orders new, by the integrator (Hopf's lemma) | order one: valid | order one: proved, level 1 |
| Proposition 1.6 (p = 2: linear functions cannot be omitted) | B4, Proposition B11 | valid | proved, level 1 (for tests on indicators) |
| Corollary 1.7 (two dichotomies) | B5, Corollary B14 | valid; references corrected (I3) | proved, level 1 |
| Lemma 5.1 (definable functions) | B5, remark after B14 | valid with fixes (I2), carried out | not among the statements |

The integrator derived every step of B4 and B5 again (30 December 2026, 11:33 to 11:36 PT) and found no error.

## 2. Where the paper differs from the sources

1. *One block for all theorems.* Lemma 2.2 (block) and Lemma 2.3 (superposition) are used for Theorems 1.3 and 1.4. The example for one Riesz transform and p different from 2 is the case m = 1 of Theorem 1.4 and not a separate proof.
2. *Corollary 1.5* is stated for all Riesz transforms of every order: the kernel of such an operator has a zero of order one on some great circle (Hopf's lemma). This is new; please check it.
3. *Lemma 5.1* is stated for the structure R_an,exp, where sin and cos on bounded intervals, exp and log are definable; for other structures see the remark after its proof.
4. *Remark 2.4:* the tests hold also for q 1_E with E convex.
5. *Section 1.4:* the quadratic A_p condition is not necessary if Omega has a zero (two half-lines).

## 3. Quoted, not proved

[IT, Theorem 1.1] (kernels without zeros) and [IT, Corollary 1.6] (p = 2, polynomial factor): the positive halves of Corollaries 1.5 and 1.7. Hopf's lemma. The o-minimality of R_an,exp (van den Dries and Miller) and the theorem of Speissegger: only Lemma 5.1 and the remark after it. Only in comments: [IT, Theorem 1.2, Corollary 1.5, Proposition 12.4], [DC, Corollary 1.2], [GK, Theorem 1.4]. Theorems 1.3, 1.4 and Proposition 1.6 are proved completely.

## 4. Points to attack

(1) Lemma 2.1: the constant does not depend on the interval. (2) Lemma 2.2: reduction to p >= 2 by duality; the powers of K. (3) Lemma 2.3: the measures do not depend on D. (4) Section 3: the duality that replaces m(p-1) by m/(p-1); the angle t = arctan tau. (5) Lemma 4.1: the iteration and the limit z_0 -> 0. (6) Corollary 1.5: the point x_0 is not 0.
