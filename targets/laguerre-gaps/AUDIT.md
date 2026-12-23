Curated by Paata Ivanisvili

# AUDIT — target `laguerre-gaps` (N134): part A (eighth pass) and part A2 (ninth pass); 22 December 2026, PT

Sections 1–9 are the record of part A (14:25 PT). The record of `constructor_A2.md` is Part A2 at the end.

**Verdict on part A: VERIFIED (hostile audit and blind reconstruction, all statements VALID, no correction). N134 stays PARTIAL; no new case of the question.**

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

`FOR_THE_PAPER.md`: note for the merger of the paper. `constructor_A2.md`, `NOTE_one_frequency.md`, `SKETCH.md`, `code_A2/`, `code_note/` are later and are **not** part of the record of part A (for `constructor_A2.md` see Part A2 below).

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
Audit, Section 6: for every finite set S of nonnegative integers, a ≥ 0 and f ∈ span{L_j : j ∈ S}, |f(a)|² ≤ |S|∫_a^∞|f|²e^{−(s−a)}ds. It follows from Theorem 1 in one line (expand f in the orthonormalization of the L_j). *Now verified:* it is Theorem 4(a) in Part A2.

## 8. What stays open
The question N134; Conjecture X for general measures, already for sets K with one element; the inequality cost_μ(K) ≤ c·exp(B|K|+Aμ(𝕋)) of (9)(a). The bound ∫|e_i|²dμ̄ ≤ 1, on which the case of one atom rests, is false for general measures.

## 9. Record
Sheet N134: status line (eighth pass), (9)(b), (9)(e) and its proof (the special case K = {1,…,n−1,k} is contained in (12)), new item (12) with proof, credits, "Still open", audit records, one reference; 18 pages. `catalog/openness/E1_uncertainty.md` (P005-Q5), entries for the log, for `PROGRESS.md` and for the index. Text for the paper `paper/semi-one-sided-extremal`: `FOR_THE_PAPER.md`. *Status:* partial, unchanged; literature status STILL OPEN.

---

# Part A2 (`constructor_A2.md`), ninth pass, recorded 15:50 PT

**Verdict: Theorem 4, Corollary 5 for equal atoms, Theorem 7 and Proposition 9 are VERIFIED (hostile audit; blind reconstruction of level 1; no correction of a statement). The criterion with single distances (second part of Corollary 8) is WITHDRAWN, because its hypothesis (1.2) is false. N134 stays PARTIAL; no new case of the question.**

## A2.1 What is proved
Notation of `constructor_A2.md`: ‖·‖_a, 𝒯_n(c), C_k(t), G_ii(t), 𝒫, T_t.
1. **Theorem 4.** Let 0 ≤ k_1 < … < k_n and Q = Σ_{i≤n}p_iL_{k_i}, p_i ∈ ℂ. Then |Q(a)|² ≤ n‖Q‖_a² for a ≥ 0, and ‖Q‖_a ≤ ‖𝒯_n(b−a)‖·‖Q‖_b ≤ L_{n−1}(a−b)·‖Q‖_b for 0 ≤ a < b. For {k_i} = {0,…,n−1} the constants n and ‖𝒯_n(b−a)‖ are the best possible.
2. **Corollary 5, equal atoms.** If μ has the mass M/N at each solution of z^N = ζ, |ζ| = 1, then cost_μ(K) ≤ D(M,|K|) for every K; |K| can be replaced by the number of multiples of N in K.
3. **Theorem 7.** For every probability measure μ̄, all M > 0, |K| = n ≥ 1 and ε > 0: cost_{Mμ̄}(K) ≤ (1+2/ε)ⁿe^{(1+ε)𝒫−M}, and ∫_0^tG_ii ≤ t. (The statement given to both checks has 0 < ε ≤ 1 and the additional factor (n+1)^{1/2}; see H1 in `ERRATA_A2.md`.) *Consequence* (Corollary 8, first part): if 𝒫 ≤ CM+C′|K| for one β ∈ (0,½], one C < 1/β, one C′ and all μ̄ = β^{−1}χ_Edm, |E| = β, all M and K, then N134 has a positive answer. This condition is open.
4. **Proposition 9.** If ‖T_tg‖ ≤ ce^{Bn+AM}‖T_Mg‖ for one β ∈ (0,½], 0 ≤ A < 1/β−1, B ≥ 0, c ≥ 1, all such μ̄, all 0 ≤ t ≤ M, n ≥ 1 and all polynomials g with at most n nonzero coefficients, then for every A_1 ∈ (A,1/β−1) there is c_1 = c_1(β,c,A,A_1) with cost_{Mμ̄}(K) ≤ c_1e^{B|K|+A_1M} for all such μ̄, M > 0, K ≠ ∅; so N134 has a positive answer. The condition is open. It is a reformulation: already for t = 0 it is equivalent, up to the constants, to the inequality in (9)(a) of the sheet (H2).

## A2.2 Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | 87b4bc9e371249798c66dcccaacbd4da | not changed |
| `ERRATA_A2.md` | 81cf6e45f0da929cb1d6fd2bb28bc343 | F1 (withdrawal), F2 (credit), H1–H3 |
| `audit_hostile_A2.md` | e02c0864de6d5aab4a9eac552f48e417 | hostile audit, final 14:45 PT; code in `code_audit_A2/` |
| `blind_statements_A2.md` | 62747b817b5e8b0ddbe46987e2b1b329 | Statements 4, 5, 7, 9; compared with `constructor_A2.md`: the same statements, Corollary 5 only for equal atoms; Corollary 8 is not among them |
| `blind_reconstruction_A2.md` | 645873e2262fd8f767fab1c1616edc90 | blind reconstruction, level 1; proofs 15:00–15:05 PT, literature 15:06–15:07 PT; unchanged at 15:50 PT; code in `code_blind_A2/` |
| `code_record/third_reading_A2.py`, `.txt` | 02b0cdf68d8e56b0c2da3621a1450325, 1425a43db978cde5dfa8d468d3d4effd | third reading |

Corrected notes: `SKETCH.md` (new item 12), `READY_A2.txt` (last line), `FOR_THE_PAPER.md`.

## A2.3 Checks
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 4 | VALID | VALID, level 1, with Theorem 1 of part A as input | (13)(a), proof |
| Corollary 5, equal atoms | VALID | VALID, level 1, same input | (13)(b), proof |
| Theorem 7 | VALID | VALID, level 1, by another method and with a better constant | (13)(c), proof |
| Corollary 8, first part | VALID | not among the statements | (13)(c); one line from Theorem 7 and (9)(a) |
| Proposition 9 | VALID | VALID, level 1 | (13)(d); proof with c_1 = ce^B. For c_1 independent of B: `blind_reconstruction_A2.md`, Section 5; `constructor_A2.md`, Section 4 |
| Corollary 8, second part, condition (1.2) | implication VALID, hypothesis FALSE | not among the statements | never on the sheet; withdrawn |

*Persons.* The hostile auditor and the recorder are the same reader; the blind reader worked independently of both and of the author. The blind reader knew the sheet N134, which contains the case N = 1 of Corollary 5; the report says so.

*Third reading* (from 15:22 PT). The blind report was read line by line; no gap. Tests of item (13) as printed (`third_reading_A2.py`): (a) for 80 random (K,a,b); (b) cost_μ(K) is equal to the cost of the point mass for {k/N : k ∈ K, N | k} in 300 cases; (c) for 64 measures, with 𝒫−M up to 1.55; (d) the formula for cost² and both directions of H2. No violation. Proposition N of the audit was read again; no gap.

*Two proofs of Theorem 7.* Author: energy estimate with the weights ρ^ie^{𝒱_i}, 𝒱_i a value function (on the sheet). Blind reader: iterated integrals over chains of indices and the Cauchy–Schwarz inequality.

## A2.4 Fixes
F1 and F2 of the audit: `ERRATA_A2.md`. F2 is applied on the sheet. (1.2) was never on the sheet and is in neither paper, so nothing had to be corrected there.

## A2.5 Known and new
*Known.* R. Zhang, arXiv:2607.10501: the sharp inequality |F(−r)|² ≤ Σ_{m<n}L_m(−r)²∫_0^∞|F|²e^{−u}du for sums F of n exponentials with real frequencies. Theorem 4 is an analogue for Laguerre polynomials with gaps (F2). Without gaps the first inequality in Theorem 4 is elementary; the blind reader refers to S. Rafalson, J. Approx. Theory 143 (2006), 201–218, Theorem 3, for inequalities of this kind with the degree in place of the number of terms (not opened by the recorder). The duality in Proposition 9 is standard in prediction theory.
*New as far as we can tell* (short searches by the author and the blind reader): Theorem 4 for sets with gaps, Corollary 5, Theorem 7.

## A2.6 Not part of the verified record (one reader)
1. Proposition N of the audit: (1.2) is false for every β ≤ ½, C < 1/β, C′. (Auditor and recorder are the same reader.)
2. Proposition L of the audit: 𝒫 ≤ M+n·log(c₀+2M/n), c₀ = 2−log 2, in the limit of very lacunary K. The inequality 𝒫 ≤ M+C₁n·log(2+M/n) for all K, formula (4.1) there, would answer the question; it is open.
3. Corollary 5 for Poisson kernels in z^N and with an added constant (audit only).
4. The converse in H2. It is on the sheet, with its proof of two lines.
5. (Recorder.) |Q(a)|² ≤ Σ_{l<n}L_l(a−b)²‖Q‖_b² for Q as in Theorem 4 and 0 ≤ a ≤ b, with equality for a suitable Q if {k_i} = {0,…,n−1}: the exact analogue of Zhang's inequality. By the proof of Theorem 4(b), |Q(a)| ≤ Σ_m|ξ_m(a)| ≤ Σ_iL_{i−1}(a−b)|ξ_i(b)|; use the Cauchy–Schwarz inequality.

## A2.7 What stays open
The question N134 itself; in particular the condition on 𝒫 is not known for any β.

## A2.8 Record
Sheet N134: status line (ninth pass), (9)(b), "Limits" of (12), new item (13) with proof (together one page), credits, "Still open", audit records, one reference; 20 pages. `catalog/openness/E1_uncertainty.md` (P005-Q5), entries for the log, for `PROGRESS.md` and for the index. *Status:* partial, unchanged; literature status STILL OPEN.
*For the paper* `semi-one-sided-extremal` (final, not changed): no sentence is false and none uses (1.2). Two places are weaker than what is known now: `main.tex`, line 46 (abstract) and line 191 (Theorem 5); see `FOR_THE_PAPER.md`.
