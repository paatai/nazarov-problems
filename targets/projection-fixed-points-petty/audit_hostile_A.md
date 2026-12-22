Curated by Paata Ivanisvili

# Hostile audit A of `projection-fixed-points-petty` (N108, d = 3)

22 December 2026. FINAL, 08:57 PT (work from 08:36 PT). Audited: `constructor_A.md` md5 ded19f5e5720f7132f991b876c6dcf06, `NOTE.md` md5 59f970203d37520777ece460ec9ff8da. The author changed `NOTE.md` at 08:46 PT (md5 980d640b7444099bc081df7532f7f735); I read the difference: a number of numerical runs (750 instead of 800) and the last sentence of the item "Open". Neither is used below. `blind_statements_A.md` (statements only) was read; the blind reconstruction was not opened before this report was final.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (solutions near C×[−1,1], C not a parallelogram, are prisms) | **VALID** |
| Corollary 1′ (limit points outside the set: only the cube) | **VALID** |
| Proposition 2 (local attraction implies uniqueness) | **VALID**; F5 makes it independent of a quoted equality case |
| Formulas (1.1)–(1.4), exact remainder 8\|K\|h_K − h_{Π²K} = (16/3)∫m dN⁴ | **VALID**; credit F3 |
| `NOTE.md`, Section 3: h_{Π²K}(x) = 4V₂(∫K_x(t)dt); Section 1, (1) and (2) | **VALID**; one sentence, F2 |
| `NOTE.md`: the preprint on Petty's inequality in R³ gives no classification of the solutions | **VALID** |
| Proposed text for the sheet (`NOTE.md`, Section 7) | to be changed: F1, F4 |

No error in a statement or in a proof of `constructor_A.md`. All fixes are in wording and credits.

## 1. The proof of Theorem 1

Every line was derived again.

- **(1.1)–(1.4).** ΠK has the generating measure 2∬Φ(v₁×v₂)dN², so 8∫⁴ for Π²K. Cramer's rule gives Σz_i = 0 and (v₁×v₂)×(v₃×v₄) = −(z₁+z₂). (1.3) checked in all sign cases. The constants 8/3, 3|K|, 16/3 are right.
- **(2.2), Lemma 3.1.** The four vectors z for (w,u,u',e₃) and the three pairings are right; the third pairing lies in P.
- **Lemma 3.2.** The atom weight ϖ(θ) = ν({±θ})H(θ)/Z is < ½ for every direction if ν is not carried by two directions, and only finitely many directions have ϖ ≥ ¼; so ϖ₀ < ½. Cases (a), (b): the factor at the zero set is 2(1−ϖ₀) > 1; the limits use lower semicontinuity on open sets, as they must, because ν_j can move atoms. Case (c): equality forces (3.1), and (3.1) forces two directions. The constant κ₁ comes from compactness.
- **Lemma 4.1.** The sum over the pairs of η₁, η₂, η₃ is right also for triples with a parallel pair. The equality case is complete: two-valued laws, then symmetric ones, then a two-point measure, which is excluded.
- **Section 5.** (5.1) uses that the minimiser is taken in a fixed ball that contains the shifted parameters for large j. Tightness of β_j, γ_j, the choice of R_j, and N_j(𝓔_j) → 0 are correct. In Step 3 only one distribution of the four vectors among band and cap contributes, since |T'| (in (b): |T₃|) is continuous and vanishes for all others in the limit; the numbers of positions, 4 and 4, are right, and c_j → 32Z. In Step 5 there are 12 positions, the right side is at most (12Z+o(1))F_j because κ_j ≤ 1, and the bracket is uniform in w because Lemma 3.2 is stated for arbitrary sequences w_j, ν_j.

**The points named in the task.**
1. *Uniformity, regularity.* The K_j are arbitrary solutions with d(K_j,K₀) → 1; the only tools are weak convergence of the generating measures and compactness. No smoothness enters.
2. *Which C?* Every C = −C with interior points is the zonoid of an even measure ν that is not carried by one direction; atoms, arcs and Cantor parts are allowed. C is a parallelogram if and only if ν is carried by two directions. So nothing is missing.
3. *Bases near a parallelogram.* ε depends on C and must tend to 0 in this proof (κ₁ → 0; numerically inf r/Z − 1 ≈ 0.65e for a third direction of mass e). It is uniform on compact sets of non-parallelograms (Remark 2 there, correct).
4. *Corollary 1′.* A symmetric body has a linear image between B and √3B, and zonoids are closed under limits; so the space is compact and no solution degenerates modulo GL(3). Limits of solutions are solutions. Near ellipsoids the ninth pass (Theorem 7(b), verified) needs only the Banach–Mazur distance.
5. *Proposition 2.* A fixed point of Π² in the space modulo GL(3) satisfies Π²K = TK; then P(Π²K) = P(K), and Schneider's equality case gives Π²K = cK. The basins are open, disjoint and cover {P < 8}, because P is constant on the limit set of an orbit. {P < 8} is connected by K ↦ (1−t)K+tB. Correct.
6. *Numerics* (`code_audit_A/`, own programs, evidence only): Section 4.

## 2. Required fixes (wording and credits)

- **F1 (sheet text; title of `constructor_A.md`).** "Every prism over a base that is not a parallelogram … is isolated from all other solutions" is false as written: prisms over neighbouring bases are solutions. Say: every solution close to such a prism is a prism.
- **F2 (`NOTE.md`, Section 1).** "all inequalities of the proof are strict": only "at least one" is proved. h_{Π²K}(e) = 4(∫A_e^{1/2})² is possible in a direction e with homothetic sections.
- **F3 (credit).** The reduction of Π²K ⊂ 8|K|K to an inequality for four vectors, and the four-fold formula behind it, are in Saroglou, arXiv:1409.4347, Lemma 4.1, (12), (15). Not found there or elsewhere: that the inequality for four vectors is Hlawka's inequality for the vectors z_i, and the exact remainder.
- **F4 (sheet text).** H must be defined; "a few vectors carry the deviation" should read "a set of vectors of small total mass"; "contains no path" is not understandable for a reader of the sheet.
- **F5 (Proposition 2, recommended).** The equality case of Saroglou's Theorem A (Mathematika 2011, known to us only through a quotation) is not needed. |ΠK| = ⅓∫h_{Π²K}dS_K and the exact remainder give 8 − P(K) = (16/(9|K|²))∫∫m(x·z₁,…,x·z₄)dN⁴dS_K(x). If N has full support, so has S_K, and m > 0 on a non-empty open set; so P(K) < 8. This applies to (1−t)K+tB for t > 0, and to strictly convex solutions by part (b) of the theorem of the eighth pass.

## 3. The preprint on Petty's inequality in R³

Chen, Feng, Li, Xi, Xu, version of 7 August 2026 (unrefereed; automated assistance disclosed by the authors). I read Sections 1–4 and the appendix completely and derived every step: class reduction, Proposition 2.2 (also by formula (3) of `NOTE.md`, which needs no symmetrization), (2.16)–(2.19), (3.2)–(3.10), extreme points, Lemmas 3.2–3.4, Proposition 3.5, Lemma 3.6, approximation, equality case. **No gap.** All algebra and the three narrow margins were recomputed (`check_petty_preprint.py`): 0.00177, 3.8·10⁻⁵, 1.3·10⁻⁴. With the author of `NOTE.md` this makes two independent readers; Section 5 (upper bound 18) was not checked.
*For the question.* The proof uses only bodies that minimise P. For a solution K it gives c ≥ (3π²/4)|K| with equality only for ellipsoids, and nothing more. The preprint on the dimensions n ≥ 4 (September 2026) does not treat other solutions of Π²K = cK either.

## 4. Numerical tests

| Test | Result |
|---|---|
| h_{Π²K}(x) from the facets of 40 random symmetric polytopes against 4V₂(∫K_x(t)dt) | agree up to 8·10⁻⁴ (720 directions) |
| Volume, h_{Π²K}, remainder for 60 random zonotopes against values from the facets | agree up to 4·10⁻⁷ |
| The formula for 8 − P(K) in F5, 10 random zonotopes | agrees up to 10⁻⁶ |
| P for random zonotopes | 8 for 5 segments and for prism + segment; < 8 for 6 and more segments and for prism + 2 segments |
| inf_w r(w)/Z (Lemma 3.2), 60 random base measures with 3, 4, 6 directions | > 1 in all cases, smallest value 1.013; parallelograms 1.000000 |
| First moment under the mixing map (Lemma 4.1), 300 random laws for each number of directions | ratio > 1.02 for 3, 4, 6 directions; exactly 1 for 2 |
| Π² on random polytopes at distance 10⁻² to 10⁻⁴ from a prism: factor by which the deviation from the prisms grows in one step (a solution would have a factor ≤ 1) | regular hexagon 1.21–1.37, irregular hexagons 1.07–1.35, regular octagon 1.41–1.42, perturbed cube 1.04–1.19 |

## 5. Novelty

Searched: arXiv (projection body operator, second projection body, fixed points, zonoids, Petty), citing works of Saroglou 2015 and of Saroglou–Zvavitch 2017, web. Local results are known only near the ball. Theorem 1 and Corollary 1′ are **new as far as we can tell**. Proposition 2 is an elementary argument; not found stated. The formula h_{Π²K}(x) = 4V₂(∫K_x(t)dt) is a short proof of a known inequality (Saroglou, Corollary 5.5).
The literature status of N108 stays STILL OPEN; the project status stays partial.

## 6. Wording accepted for the sheet

*Status line, add:* "Every solution close to a prism whose base is not a parallelogram is a prism."
*Our progress:* "Let C = −C ⊂ R² be a convex body that is not a parallelogram. There is ε > 0 such that every convex body K with Π²K = cK whose Banach–Mazur distance to C×[−1,1] is less than 1+ε is a prism. … If there are solutions that are neither ellipsoids nor prisms, then every limit of such solutions modulo linear maps is again one of them, or a parallelepiped. The case of parallelepipeds is open."
*Proposition 2:* "If every strictly convex solution K has a neighbourhood, in the space of zonoids modulo linear maps, whose points converge to K under the iteration of Π², then the ellipsoids are the only strictly convex solutions."
*Petty's inequality for n = 3:* "unrefereed; the proof of the inequality and of the case of equality was checked by two of our readers, who found no gap; it gives c ≥ (3π²/4)|K| for every solution, with equality only for ellipsoids, and no further information on the solutions."
