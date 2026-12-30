Curated by Paata Ivanisvili

# Status of the paper "The condition of Cotlar and Sadosky in higher dimensions: finitely many auxiliary operators do not help"

**Status: DRAFT, version 0.9 (Wednesday 30 December 2026, 12:08 PT). Two paper audits pending.** main.tex md5 f6f29bbbcc492bd1411623af73547705, 8 pages (references included). No version is published.

## 1. Sources and checks

Source: constructor_CS2.md (md5 39ff3a4dc1e9da0aa4c2f15cab1f851a). Hostile audit: exchange/n017_B45_audit_hostile.md. Companion paper: [DC] = two-weight-doubling-cotlar-sadosky.

| Paper | Source | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1.2, Corollary 1.3 (any finite number of auxiliary operators) | CS2, Theorem C6 | valid | proved, level 1 (T = R_1, any auxiliary operators, u = v = |x|^{-a}) |
| Theorem 1.5 (one operator, every p, every local expression) | CS2, Theorem C7 | valid | proved, level 1 (T = R_1, 1 < p < infinity) |
| Theorem 1.6 (the version for p > 2) | hostile audit, R1 | found there, not checked by another reader | - |
| Remark 1.4(a) (H_1 H_2) and (b) (complex operators), Remark 2.1 | hostile audit, 3.4, R3, R2 | found there | - |

The integrator derived every step of CS2 and of the additions again (30 December 2026, 11:45 to 11:56 PT) and found no error.

## 2. Where the paper differs from the sources

1. *Theorem 1.2* is stated for general weights; the weights |x|^{-a} are in Corollary 1.3. In the corollary each auxiliary symbol is smooth on an open dense set.
2. *Theorem 1.5* is stated for u|s|^p and v|t|^p; the general form is in the remark at the end of Section 3.
3. *Lemma 3.1:* the error term is estimated only in absolute value with weights (it is not bounded in the Schwartz space).
4. *Theorem 1.6* is from the hostile audit; please check it completely.
5. *Section 1.1* quotes Nazarov, Treil and Volberg (arXiv:math/9711209, Section 8): compared by the integrator with the arXiv version.

## 3. Quoted, not proved

T is bounded on L^2 and on L^p with an A_2 weight if its symbol is smooth (Corollary 1.3 and the comment after Theorem 1.6). The theorem of Cotlar and Sadosky (motivation, Remark 1.4(a)). [DC, Proposition 6.1, Remark 6.2, Theorem 1.5]: comments. The factorization theorem of Maurey and Rubio de Francia: only a comment on the line. Theorems 1.2, 1.5 and 1.6 are proved completely.

## 4. Points to attack

(1) Section 2.1: linear independence over R. (2) (2.1) for all A, and (2.2). (3) Section 2.3: the error term. (4) Lemma 2.2: the expansion in 1/lambda, and the points eta_0 with eta_0 . tau(phi) = 0. (5) Lemma 3.1: equidistribution for a function that is only measurable in x. (6) Section 3.3, Case 2: q has a zero. (7) Proof of Theorem 1.6: the choice of g.

## 5. What the paper does not claim

It does not say that there is no criterion of another kind; see Section 1.5.
