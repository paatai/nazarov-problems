Curated by Paata Ivanisvili

# AUDIT — target `projection-fixed-points-petty` (problem N108; follow-up of `projection-body-fixed-points-3d`; 22 December 2026, PT)

The first part (claims C1–C4, dimension three) was recorded at 09:04 PT. The additions at the end (reports 2 and 3, claims D1–D4 and E1–E4) were recorded at 15:07 PT.

**Question.** Fish, Nazarov, Ryabogin and Zvavitch (Adv. Math. 2011, §1) on the projection body operator Π: "Still the general question of the description of all fixed points remains open." In ℝ³ one question was left: is every strictly convex solution of Π²K = cK an ellipsoid? This target asks (1) whether the proof of Petty's inequality in ℝ³ in an unrefereed preprint of August 2026 answers it (it does not), and (2) what is true near the prisms.

A *solution* is a convex body K ⊂ ℝ³ with Π²K = cK, c > 0; a *prism* is a linear image of C×[−1,1], C = −C ⊂ ℝ² a convex body. P(K) = |ΠK|/|K|².

**Claims** (numbers of `blind_statements_A.md`).
- C1 (Theorem 1). If C is not a parallelogram, there is ε > 0 such that every solution whose Banach–Mazur distance to C×[−1,1] is less than 1+ε is a prism.
- Corollary. If there are solutions that are neither ellipsoids nor prisms, then every limit of such solutions modulo GL(3) is again one of them or a parallelepiped. (Uses claim 7 of `targets/projection-body-fixed-points-3d`.)
- C2. The four-fold formulas for |K| and h_{Π²K} of a zonoid, and 8|K|h_K(x) − h_{Π²K}(x) = (16/3)∫⁴m dN⁴, m = min|q_i| for the sign pattern (+,+,−,−) and 0 otherwise.
- C3. h_{Π²K}(x) = 4V₂(∫K_x(t)dt) for K = −K.
- C4 (Proposition 2). If every strictly convex solution attracts a neighbourhood in the space of zonoids modulo GL(3) under the iteration of Π², then every strictly convex solution is an ellipsoid.

## Files
| File | md5 | Time (PT, 22 Dec) |
|---|---|---|
| `constructor_A.md` (audited version) | ded19f5e5720f7132f991b876c6dcf06 | 08:27 |
| `constructor_A.md` (with errata) | 3a934d9bcae250bc785d8400cfbd5428 | 09:01 |
| `NOTE.md` (audited version) | 59f970203d37520777ece460ec9ff8da | 08:27 |
| `NOTE.md` (changed by its author; the changes were read, nothing in them is used) | 980d640b7444099bc081df7532f7f735 | 08:46 |
| `blind_statements_A.md` | 943d508381b6bc6f173f81944313095c | 08:19 |
| `audit_hostile_A.md` | 744fb20c460c0779bd02ac5563808f26 | first version 08:54, final 08:58 |
| `blind_reconstruction_A.md` (as read at the first record) | 1fa9f41849a70189de63cdd1d022dc17 | 08:53 |
| `blind_reconstruction_A.md` (final version; the proofs of C1–C4 are unchanged; added: a partial result for parallelograms (its Proposition 6, not recorded), tests, literature, a second disclosure) | ac43469dd05097c35681a87f7cef2b8b | 09:24 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: evidence only. No computation is used in the proofs.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| C1 | VALID | PROVED, different proof |
| Corollary | VALID | PROVED (its Section 6, up to the case of ellipsoids, which is claim 7 of the earlier target) |
| C2 | VALID; credit F3 | PROVED |
| C3 | VALID | PROVED |
| C4 | VALID; F5 | PROVED, same idea, shorter path (from the ball to a solution) |
| C1 for parallelograms | not claimed | OPEN; both proofs break at the same place. See D1(b) below |

- **Hostile audit A** (08:36–08:58 PT): every step derived again. Own programs: C2, C3 and P ≤ 8 on random polytopes and zonotopes; the two lemmas behind C1 for random base measures; Π² on random polytopes near prisms, where the deviation from the prisms grew in one step by factors between 1.07 and 1.37 for hexagonal bases, while a solution would have a factor of at most 1.
- **Blind reconstruction A** (started 08:36 PT, from the statements and the sheet; no search before the proofs were written). *Disclosure of the blind reader:* he listed the target folder once and saw file names, sizes and times, no contents.
- *Third reading.* The recorder is the hostile auditor. He opened the blind reconstruction after his own report was final and recomputed all of it: the exact formulas (3.4), Lemmas 1–3, the isotropic position, Lemma 5, the centre o_R, the four cases of (5.4), the conclusion, and Section 8. No error found.

## The two proofs of C1
| | Constructor | Blind reconstruction |
|---|---|---|
| Input | only the equation for the generating measure and c ≤ 8\|K\| | the theorem that solutions which are not strictly convex are prisms, so the generating measures have no atoms; c → 8\|K₀\| |
| Where one looks | everywhere, with the test function min(\|v₃\|,H(v′)), which vanishes on the plane of the base and on the axis | only near the poles ±e₃, rescaled so that the limit law α is not a point mass |
| Limit equation | first moments: a law ω on ℝ² invariant under mixing of two coordinates is a point mass (Lemma 4.1) | the same invariance α = 𝒯α without a moment condition; truncated second moments (Proposition 4) |
| Mass that escapes | a single vector off the prism gains a factor 1+κ₁ > 1 (Lemma 3.2) | balance of the directions of the escaping mass (Lemma 3) |
| Where "not a parallelogram" is used | weights of the atoms < ½; at least three directions | the same |

The sheet describes the second proof and mentions the first one.

## Fixes
F1 (title: every solution close to such a prism is a prism), F3 (credit to Saroglou, Lemma 4.1) and F5 (P < 8 from the exact remainder): "Errata after the audit" at the end of `constructor_A.md`, and on the sheet. F2 and F4 concern `NOTE.md`, which was not changed: in its Section 1 read "at least one inequality of the proof is strict" instead of "all inequalities of the proof are strict"; the text of its Section 7 was rewritten for the sheet.

## The preprint on Petty's inequality in ℝ³
Chen, Feng, Li, Xi, Xu, version of 7 August 2026 (DOI 10.5281/zenodo.21828435), unrefereed; automated assistance disclosed by its authors. The proof of the inequality P(K) ≥ 3π²/4 and of its case of equality (Sections 1–4 and the appendix) was read completely by two readers of this project (the author of `NOTE.md` and the hostile auditor, who recomputed every step and the three narrow margins). No gap found. Its Section 5 (P ≤ 18) was not checked. For solutions it gives c ≥ (3π²/4)|K| with equality only for ellipsoids, and nothing more.

## Known and new
Known: Π²K ⊂ 8|K|K for zonoids in ℝ³ with equality only for prisms, the reduction to four vectors, and h_{Π²K}(x) ≥ 4(∫V₂(K_x(t))^{1/2}dt)² (Saroglou 2015); P(ΠK) ≤ P(K) with its case of equality (Schneider 1987); local results near the ball (Saroglou–Zvavitch 2017, Ivaki 2018, this project).
New as far as we can tell (searches of 22 December 2026 by the constructor and the auditor: arXiv, citing works, web): C1 and the corollary; the exact remainder in C2 (elementary). C3 is a short proof of a known inequality. C4 is an elementary argument; not found stated.

## Status word
**Partial** (literature status unchanged, STILL OPEN).

## Open
- Is every strictly convex solution in ℝ³ an ellipsoid?
- C1 for parallelepipeds: can strictly convex solutions converge to a cube modulo linear maps? (D1(b) below: not recorded.)
- d ≥ 4: the classification beyond polytopes and bodies of revolution. The first proof of C1 uses Π²K ⊂ 2^d|K|^{d−2}K for zonoids, which is open for d ≥ 4 (Saroglou, Conjecture 1.3); the proofs of E1 below do not need it.

Recorded on the sheet N108 on 22 December 2026, 09:04 PT.

# Additions: reports 2 and 3 (recorded 15:07 PT)

**Claims** (numbers of `blind_statements_A2.md` and `blind_statements_A3.md`). A solution in ℝ^m is a convex body Q with Π²Q = cQ, c > 0; for m = 1 every segment [−s,s] is one. Q *has a segment summand* if it is a segment or a linear image of M⊕[−1,1].
- D1. For every prism L there is ε > 0 such that every solution K ⊂ ℝ³ whose Banach–Mazur distance to L is less than 1+ε is a prism: (a) bases that are not parallelograms (this is C1); (b) parallelepipeds.
- D2. There are absolute ε₀, δ₀ > 0 such that every solution K ⊂ ℝ³ that is not a prism has distance at least 1+ε₀ to all prisms, and c ≤ (8−δ₀)|K|.
- D3. 8|K|²−|ΠK| = (64/9)W(N) for every zonoid K ⊂ ℝ³ with generating measure N, W(N) = ∫⁶m dN⁶, m as in C2 with x = v₅×v₆.
- D4. If K ⊂ ℝ³ is a solution that is not a prism and N_t is a variation of N (∫ΦdN_t = ∫Φ(v+tξ(v))(1+tρ(v))dN, ξ odd, ρ even, both bounded and Borel), then |K_t| and W(N_t) are differentiable at t = 0 and dW/dt = (9/32)(8|K|−c)·d|K_t|/dt. With D3 this says: the derivative of |ΠK_t||K_t|^(−2) at t = 0 is 0.
- E1. Let Q_a ⊂ ℝ^(m_a), a = 1,…,s, be solutions, at most one of which has a segment summand, and L = Q₁⊕…⊕Q_s ⊂ ℝ^d. There is ε > 0 such that every solution K ⊂ ℝ^d whose distance to L is less than 1+ε is a linear image of Q'₁⊕…⊕Q'_s with solutions Q'_a ⊂ ℝ^(m_a).
- E2, E3. The two inequalities for one block behind E1: strict growth of the first moment under mixing, and the uniform gain 1+κ₁ for one vector (Lemmas 2 and 1 of `constructor_A3.md`).
- E4. L = C₁⊕…⊕C_k⊕E₁⊕…⊕E_t⊕[−1,1]^r, C_i = −C_i ⊂ ℝ² not parallelograms, E_i three-dimensional ellipsoids: every solution close to L is a linear image of a direct sum of planar bodies, three-dimensional ellipsoids and segments. Claimed for r ≤ 3.

## Files
| File | md5 | Time (PT, 22 Dec) |
|---|---|---|
| `constructor_A2.md` (audited version) | a6840e797ab2e42f4f05b40ed6965c6c | 09:49 |
| `constructor_A2.md` (with errata) | 85e6a08f4f733bb3b0a4d97d2ba8d6dc | 15:05 |
| `constructor_A3.md` (audited version) | 4dcd9d9a5722ca79e1506e6515248b08 | 10:05 |
| `constructor_A3.md` (with errata) | 93f656a9375fe6c1255f2d208f8e8137 | 15:05 |
| `blind_statements_A2.md` | 41446eab4cee3fcee13bb52d81468c77 | 09:49 |
| `blind_statements_A3.md` | 1110a67b0e85b3aadec9eac73c5677e0 | 10:04 |
| `audit_hostile_A2.md` | d0be24780604ab643bf153c3dc49d272 | 10:46 |
| `audit_hostile_A3.md` | 0868cfe725bd7b7d4e98e6c89c22781d | 10:41 |
| `blind_reconstruction_A2.md` | e3b87ab2cb239a33687b491be56c45a5 | 14:24 |
| `blind_reconstruction_A3.md` | 4d80f416b717dda3c9a23264ac9f9aae | 10:30 |

`code_audit_A2/`, `code_audit_A3/`, `code_blind_A2/`, `code_blind_A3/`: evidence only. No computation is used in the proofs.

## Verdicts, and what is on record
| Claim | Hostile audit | Blind reconstruction (level 1) | Record |
|---|---|---|---|
| D1(a) | VALID | PROVED, a third proof | VERIFIED; on record as C1 since 09:04 PT |
| D1(b) | VALID | OPEN; gap in its Section 5.4 | **audit valid, no complete blind reconstruction, not recorded** |
| D2 | VALID | OPEN; proved only as a consequence of D1, and away from parallelepipeds (its 5.5) | **audit valid, no complete blind reconstruction, not recorded** |
| D3 | VALID | PROVED | VERIFIED |
| D4 | VALID | PROVED | VERIFIED |
| E1 | VALID; the addition "Q'_a is close to Q_a" with fix F2 | PROVED, with this addition | VERIFIED, with this addition |
| E2 | VALID | PROVED | VERIFIED |
| E3 | VALID | PROVED | VERIFIED |
| E4, r ≤ 2 | VALID | PROVED | VERIFIED; for t ≥ 1 it uses claim 7(b) of `targets/projection-body-fixed-points-3d` |
| E4, r = 3 | VALID, conditional on D1(b) | PROVED only relative to D1(b) | **not recorded**, because D1(b) is not |
| Compactness of the set of all other solutions (corollary in `constructor_A2.md`) | VALID | not asked; depends on D1(b) | **not recorded** |

- **Hostile audits.** A2: 10:09–10:46 PT, by the recorder. A3: 10:10–10:41 PT, by another auditor. Both found no error in a proof; the fixes are in wording and credits.
- **Blind reconstruction A2** (13:55–14:24 PT). *Disclosure of the blind reader:* the sheet N108, which he was allowed to read, contains an outline of a proof of C1; so his verdict on D1(a) is not blind in the strict sense. His proof is different from the two others: the law near one pole in a compactified plane, a spectral inequality for the kernel |det(w,w')|^(1/2), and the characteristic function of the limit law. *The gap for D1(b):* he has an exact identity and a lemma on typical deviations; what is missing is a bound for integrals over rare large deviations and over points outside the three clusters.
- **Blind reconstruction A3** (10:10–10:30 PT). No hint was used; the sheet was read only after the proofs were written. The fact on parallelepipeds that the statements file allowed for E4 is D1(b); he notes that he found it in neither of his two sources and needs it only for r = 3.
- *Third reading.* The recorder opened both blind reconstructions and `audit_hostile_A3.md` only after his report A2 was final. He recomputed Sections 1, 2, 4 and 5.5 of `blind_reconstruction_A2.md`, Sections 2–6 of `blind_reconstruction_A3.md`, and Sections 1–6 of `constructor_A3.md` with the constants (1.2) and Lemma 4. No error found.

## The two proofs of E1
Both normalise a sequence of solutions K_j → L by a linear map such that the deviation D_j of the generating measure from the blocks is minimal, and rescale by D_j. Near the blocks the limit is given by a random linear map with an invariant law; E2 shows that it is constant. So this part can be removed by a linear map, and D_j is carried by vectors far from the blocks compared with D_j; for one such vector E3 gives a factor larger than 1.

| | Constructor | Blind reconstruction |
|---|---|---|
| Blocks | all s at once | two blocks, then induction |
| Limit law | all classes of vectors that do not contribute are estimated | only a lower bound by Fatou's lemma; equality because the masses agree |
| Equality in E2 | symmetric two-valued laws; sum of three numbers ±e | two independent variables with S = 0 on one event |
| Equality in E3 | m+1 random vectors and their linear relation | exchange of basis vectors in the support |

## Fixes
`audit_hostile_A2.md`, F1 and F2, and `audit_hostile_A3.md`, F1–F7: "Errata after the audit" at the end of `constructor_A2.md` and `constructor_A3.md`, and on the sheet.

## Known and new
Known: for polytopes E1 follows from Weil's theorem (1971) and the uniqueness of the decomposition into directly indecomposable summands; near the ball B^m the solutions are known under regularity assumptions (Saroglou–Zvavitch 2017, Ivaki 2018). New as far as we can tell: E1 and E4 (searches of 22 December 2026 by the auditor and by the blind reader of report 3); D3 (elementary; search of the first part). D4 is an elementary computation. E2 and E3 were not found stated.

## Status word
Unchanged: **partial** (literature status STILL OPEN).

## Open after the additions
- ℝ³: is every strictly convex solution an ellipsoid? Not on record: solutions close to a parallelepiped (D1(b)), and D2.
- d ≥ 4: solutions close to a cube of dimension at least 3, to a ball of dimension at least 4 (Banach–Mazur distance), or to other solutions of dimension at least 3 that are not direct sums; the classification beyond polytopes and bodies of revolution.

Recorded on the sheet N108 on 22 December 2026, 15:07 PT.
