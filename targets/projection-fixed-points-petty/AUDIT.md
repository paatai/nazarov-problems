Curated by Paata Ivanisvili

# AUDIT — target `projection-fixed-points-petty` (problem N108, dimension three; follow-up of `projection-body-fixed-points-3d`; 22 December 2026, PT)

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
| `blind_reconstruction_A.md` (as read by the recorder) | 1fa9f41849a70189de63cdd1d022dc17 | 08:53 |

`code_A/`, `code_audit_A/`, `code_blind_A/`: evidence only. No computation is used in the proofs.

## Verdicts: VERIFIED
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| C1 | VALID | PROVED, different proof |
| Corollary | VALID | PROVED (its Section 6, up to the case of ellipsoids, which is claim 7 of the earlier target) |
| C2 | VALID; credit F3 | PROVED |
| C3 | VALID | PROVED |
| C4 | VALID; F5 | PROVED, same idea, shorter path (from the ball to a solution) |
| C1 for parallelograms | not claimed | OPEN; both proofs break at the same place |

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
- C1 for parallelepipeds: can strictly convex solutions converge to a cube modulo linear maps?
- d ≥ 4: the classification beyond polytopes and bodies of revolution. The first proof of C1 uses Π²K ⊂ 2^d|K|^{d−2}K for zonoids, which is open for d ≥ 4 (Saroglou, Conjecture 1.3).

Recorded on the sheet N108 on 22 December 2026, 09:04 PT.
