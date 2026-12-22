Curated by Paata Ivanisvili

# AUDIT — target `laguerre-gaps`, part A (N134, eighth pass); 22 December 2026, PT

**Verdict: VERIFIED (hostile audit and blind reconstruction, all statements VALID, no correction). N134 stays PARTIAL; no new case of the question.**

## 1. What is proved
L_m are the Laguerre polynomials, L_m(0) = 1; ⟨f,g⟩_a = ∫_a^∞f g e^{−(s−a)}ds, ‖f‖_a² = ⟨f,f⟩_a.
1. **Theorem 1.** Let a ≥ 0, J ⊂ {0,…,k−1}, and let r be the residual of L_k with respect to span{L_j : j ∈ J} in ⟨·,·⟩_a. Then r(a)² ≤ ‖r‖_a², strictly if a > 0 and J ≠ {0,…,k−1}. Equivalently, the distance from L_k to this span does not decrease when a increases. In particular **Lemma P** of `semi-one-sided-5/constructor_A2.md`: the orthonormalization q_0,…,q_n of L_0,L_{k_1},…,L_{k_n} satisfies |q_i(a)| ≤ 1.
2. **Theorem 2.** L_m/L_m(−a) ↦ L_{m+1}/L_{m+1}(−a) is a contraction in L²((−a,∞),e^{−s}ds), strict on nonzero finite sums if a > 0.
3. **Corollary 3.** Conjecture X of `semi-one-sided-5/constructor_A.md`, cost_μ(K) ≤ D(μ(𝕋),|K|), holds for every point mass μ and every finite K; for μ ≠ 0 there is equality exactly for K = {1,…,|K|}.

*Not claimed:* Conjecture X for two or more atoms, any case of N134.

## 2. Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | b117950ad11ea557760e5fde55499992 | frozen, not changed |
| `ERRATA_A.md` | 2c46139c8e88d2c6cd5a286d08360065 | F1–F3 of the audit (text for the sheet, credits) |
| `audit_hostile_A.md` | 11377f253edac85724e40a3772974952 | hostile audit, final 13:56 PT; code in `code_audit_A/` |
| `blind_statements_A.md` | 2eff1e6574fe85b328155c0866221392 | Statements 1, 1′, 2, 3; compared with `constructor_A.md`: the same statements |
| `blind_reconstruction_A.md` | 1e3be457f1be084d90441774b078b740 | blind reconstruction, 13:33–14:16 PT |
| `code_record/third_reading_A.py`, `.txt` | 2cf334ad7dbef5f2af0cdfa25b1739a8, 168c99ffe6ad923f4ab06780fec87ff6 | third reading |

`FOR_THE_PAPER.md`: note for the merger of the paper. `constructor_A2.md`, `NOTE_one_frequency.md`, `SKETCH.md`, `code_A2/`, `code_note/` are later and are **not** part of this record.

## 3. Checks
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 1 with strictness; Lemma P | VALID | VALID: implication from Theorem 2 at level 1 | (12)(a), complete proof |
| Theorem 2 with strictness | VALID | VALID at level 2 (after 30 minutes the hints were opened; all details are the reader's own) | (12)(b), complete proof |
| Corollary 3 with equality | VALID | VALID: implication from Theorem 1 at level 1, own proof without Corollary 5.1 | (12)(c), complete proof with (9)(e) |

*Level.* For Theorem 2 the idea (the function N of the index) came from the hints, so for this statement the blind check is a check of the proof, not of the idea. *Persons.* The hostile auditor and the recorder are the same reader; the blind reader worked independently of both and of the author of the proof.

*Third reading* (14:18–14:23 PT): the blind report was read line by line; no gap. Its formula (6.8) is (5.2) of `constructor_A.md` after the substitution 2ξ+1 = coth p. The reduction from Theorem 2 to Theorem 1 as it is printed on the sheet was checked in exact arithmetic for 60 random cases.

*Corollary 5.1 of `semi-one-sided-5/constructor_A2.md`* (used by the author for Corollary 3) is verified (`semi-one-sided-5/AUDIT.md`, Part A2); the blind reader does not use it.

## 4. The two proofs
Common: the matrix of Theorem 2 consists of the divided differences at 1, 2, 3, … of N(z) = W(z)−W(z+1), W = (aU′+Λ)/U, where U is the second solution of Laguerre's equation; N = −∫_0^ae^tU(z;t)U(z+1;t)dt/(e^aU(z;a)U(z+1;a)); √t e^t|U(x;t)|² increases for real x; so Im N ≥ 0 on the real line, and then in the upper half plane.
Different: (i) *Theorem 2 ⟹ Theorem 1.* Author: derivative in a, duality, monotone Gram matrices. Blind reader: a diagonal multiplier w with ‖r‖_a²−r(a)² = xᵀ(G+wG+Gw−ℓℓᵀ)x; shorter, and an exact identity. (ii) *The formula for |U|².* Author: change of variables in a double integral and analytic continuation. Blind reader: a differential equation of third order and a Mellin transform. (iii) *Real line.* Author: alternating areas. Blind reader: integration by parts, ∫(1−cos)dF. (iv) *Growth:* means with the weight sin ϑ, or bounds on rays.
The sheet uses (i) and (iii) of the blind reader, (ii) and (iv) of the author.

## 5. Fixes
F1–F3 of the audit: `ERRATA_A.md`; F1, F2 applied on the sheet. The blind reader asks for no correction.

## 6. Known and new
Known: Laguerre's equation and its second solution; formulas of Nicholson type for products of Whittaker functions; Nevanlinna functions and Pick matrices. New as far as we can tell (short searches by the author, the auditor and the blind reader; no complete review): Theorems 1 and 2, Corollary 3.

## 7. Not part of the verified record (one reader)
Audit, Section 6: for every finite set S of nonnegative integers, a ≥ 0 and f ∈ span{L_j : j ∈ S}, |f(a)|² ≤ |S|∫_a^∞|f|²e^{−(s−a)}ds. It follows from Theorem 1 in one line (expand f in the orthonormalization of the L_j).

## 8. What stays open
The question N134; Conjecture X for general measures, already for sets K with one element; the inequality cost_μ(K) ≤ c·exp(B|K|+Aμ(𝕋)) of (9)(a). The bound ∫|e_i|²dμ̄ ≤ 1, on which the case of one atom rests, is false for general measures.

## 9. Record
Sheet N134: status line (eighth pass), (9)(b), (9)(e) and its proof (the special case K = {1,…,n−1,k} is contained in (12)), new item (12) with proof, credits, "Still open", audit records, one reference; 18 pages. `catalog/openness/E1_uncertainty.md` (P005-Q5), entries for the log, for `PROGRESS.md` and for the index. Text for the paper `paper/semi-one-sided-extremal`: `FOR_THE_PAPER.md`. *Status:* partial, unchanged; literature status STILL OPEN.
