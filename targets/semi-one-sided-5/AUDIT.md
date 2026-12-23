Curated by Paata Ivanisvili

# AUDIT — target `semi-one-sided-5` (N134, fifth pass), parts A and A2; 22 December 2026, PT

**Subject.** Nazarov's question whether the factor log(ab) in his semi-one-sided uniqueness theorem (Theorem 2.4 of the 1993 paper) can be removed. Earlier passes reduced it to a lemma on H² functions h with ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ² and at most n nonzero coefficients below N: is |ĥ(N)| ≤ Cⁿρ^ϑ? (`targets/semi-one-sided/`, `-2/`, `-4/`.) This pass reduces the lemma to one inequality for an extremal problem. **The first part of this record covers `constructor_A.md`; `constructor_A2.md` (Propositions 5, 6, Corollary 5.1) is recorded in the last section, "Part A2".**

## Verdict (10:47 PT): part A VERIFIED, with one hypothesis refuted — N134 stays PARTIAL
Notation: δ_μ = exp(−2Σ_{q≥1}μ̂(q)z^q) for a finite positive measure μ on 𝕋; cost_μ(K) = min{‖v‖ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for k ∈ K}; D(M,n)² = Σ_{q≤n}E_q(M)², exp(2Mz/(1−z)) = ΣE_q(M)z^q.
1. **Reduction (Theorem 1).** If cost_μ(K) ≤ c_0exp(B|K|+Aμ(𝕋)) for all μ = l·χ_E dm with |E| = β, 0 < β ≤ ½, and one A < (1−β)/β, then the lemma holds for |F| ≥ 1−β and the question has a positive answer.
2. **Conjecture X** (open): cost_μ(K) ≤ D(μ(𝕋),|K|). It would give the question with every constant > 48log(4√2) (Corollary 1.1). It holds for K = {1,…,n} (Theorem 2) and for K = {2} (both reports).
3. **Structure of the cost (Proposition 3).** Determinant formula, bound for the sum over translates, first variation in the measure, extremal measures.
4. **Proposition 4** is a correct implication ((S) ⇒ Conjecture X), but its hypothesis (S), ∫|v|²dμ̄ ≤ Ψ_n(‖v‖²) for all minimizers, is **false** (three independent counterexamples, see below). What survives is the version for maximizers, proved in both reports.

*Not claimed:* Conjecture X, the inequality in 1 for any β, any new case of the question.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 66daa992f71c400f6029ebe323692742 | frozen; not changed by the recorder |
| `ERRATA_A.md` | b012cf6c7338f8091aab022a33e6fc2a | errata of the author of the proofs: (S) is false (E1); what is left of Proposition 4 (E2) |
| `audit_hostile_A.md` | 764dbfe644e1dd72fe5b6670e7ae6c58 | hostile audit, final 10:14 PT |
| `blind_statements_A.md` | ef7e3e96bc3b4ab90dd934cbff05c9d7 | statements for the blind reader; compared with `constructor_A.md`: the same statements |
| `blind_reconstruction_A.md` | be4e613792aaa273354d69bfeddb44a2 | blind reconstruction, level 1; final version 11:11 PT (Sections 0–7 as before; more numerical tests and a second sufficient condition for one-element K in Section 8), read again by the recorder at 11:30 PT |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical and exact tests. The only exact computations that a statement depends on are the counterexamples to (S).

## Checks
- **Hostile audit A** (09:34–10:14 PT). Theorem 1, Corollary 1.1, Theorem 2, Proposition 3 VALID, every step derived again; Proposition 4 valid as an implication; (S) false. Conjecture X not refuted (all K ⊂ {1,…,10} with |K| ≤ 4; 456 833 maximizations for |K| ≤ 12). Fixes F1–F4.
- **Blind reconstruction A** (level 1; from 09:35 PT; proofs written down before any other file on N134 was opened). All statements VALID with own complete proofs, no correction of a statement; (S) false (found at 09:43 PT, independently). Its proof of the first variation works for both signs of ε and without smooth approximation; this is the proof on the sheet.
- **Third reading** (by the recorder, who is also the hostile auditor; after both verdicts were saved). The blind report was read line by line: correct. The statements of item (9) of the sheet were tested again with a separate program (150 random cases, 40 digits; the three counterexamples to (S) reproduced; the first one also in rational arithmetic).

| claim | hostile audit | blind reconstruction | on the sheet, item (9) |
|---|---|---|---|
| Theorem 1 | VALID | VALID | (a), complete proof |
| Corollary 1.1 | VALID | VALID | (b), complete proof |
| Theorem 2 | VALID | VALID | (b), complete proof |
| Conjecture X for K = {2} | proved (case k = 2 of Proposition A there) | proved (Section 8.3(b)(ii)) | (b), short proof |
| Equality for K = d{1,…,n}, equal masses at d-th roots of a point | proved (Section 5, no. 1) | proved (Section 8.3(b)(iv)) | (b) |
| K = {k}: inequality for zero-free functions, relation to Krzyż's conjecture | Section 6 | Section 8.3(a) | (b) |
| Proposition 3 (a)–(d) | VALID | VALID | (c), complete proof |
| Proposition 4 as stated | VALID, hypothesis false | VALID, hypothesis false | only the counterexample |
| Proposition 4 for maximizers | Proposition 4′, proved | Proposition 8, proved | (d), complete proof |

**Counterexamples to (S)**, found independently: K = {3}, masses 21/4 at 1 and 11/4 at −1 (audit; ‖v‖² = 107002/1377 = 77.70…, ∫|v|²dμ̄ = 95.70… > 95.22… = Ψ_1(‖v‖²)); K = {3}, M = 35, μ̄ = (81/140)δ_1+(59/140)δ_{−1} (blind reconstruction); K = {6}, three atoms, M = 11.934 (`ERRATA_A.md`). None of them contradicts Conjecture X. The failure grows with the mass: for |K| = 1 the ratio (∫|v|²dμ̄−‖v‖²)/(Ψ_1(‖v‖²)−‖v‖²) is not bounded (audit, Section 2).

## Fixes (errata to `constructor_A.md`)
| Fix | Content | Status |
|---|---|---|
| F1 | (S) is false: the abstract ("numerical evidence for both is strong"), the ledger, Sections 7, 8(i) and the last sentence of Section 11 | `ERRATA_A.md` E1; here; sheet written accordingly |
| F2 | more equality cases of Conjecture X: K = d{1,…,n} | here; on the sheet |
| F3 | relation of the case of one-element sets K to Krzyż's conjecture; preprints arXiv:1803.09718, 2605.03949, 2612.21364 | here; on the sheet |
| F4 | sheet text | item (9) is written from Section 8 of the audit, with proofs |

The file `constructor_A.md` itself was left unchanged, because it is frozen (`MAIN_READY.txt`) and the second report, which is not yet checked, builds on it.

## Known and new
- *Known:* the duality behind Theorem 1 and the determinant formula (prediction with missing observations: Nakazi 1984, Bondon 2002, Pourahmadi–Inoue–Kasahara 2007); the bound for K = {1,…,n} (majorant principle; Rogosinski's theorem on subordinate functions, 1943).
- *New as far as we can tell:* the reduction to one inequality for all heads (moderate; it is a reduction); Conjecture X; the condition for maximizers. The inequality |a_k|² ≤ 4log²(1/|a_0|)Σ_{i<k}|a_i|² for zero-free functions bounded by 1, to which Conjecture X reduces for K = {k}, was not found in the literature by either check (looked at again by the recorder in arXiv:1311.7668 and arXiv:math/9404221: not there). Krzyż's conjecture is claimed proved in arXiv:2612.21364 (version 2, 15 December 2026); not checked by us, and no implication in either direction is known to us.

## Additions that are not part of the verified record
(i) `audit_hostile_A.md`, Proposition A: Conjecture X for K = {k}, k ≤ 7, all measures, with the equality cases. One proof, needs a second reader. (ii) `audit_hostile_A.md`, Proposition 4″ (a uniform gain when ‖v‖ ≥ e^{B|K|}): *corrected at 11:30 PT.* The implication is right, but its hypothesis is false for one-element K and large mass; the correct form has e^{B|K|+A′μ(𝕋)} in the hypothesis and is a reformulation of the inequality in 1 (`audit_hostile_A2.md`, Section 5). (iii) `blind_reconstruction_A.md`, 8.3(b)(iii): Conjecture X for K = {k}, all k, and point masses (a Laguerre inequality). Read by the recorder: correct. (iv) Both reports: a maximizing measure has at most max K atoms. (v) Both reports: for K = {k} it is enough that ∫|σ_k|²dμ̄ ≤ Σ_{j<k}|δ̂_μ(j)|², σ_k = Σ_{j<k}(1−j/k)δ̂_μ(j)z^j; numerically true, open for k ≥ 8; it would follow from Σ_{i≤k}∫|Σ_{j<i}δ̂_μ(j)ζ^j|²dμ̄ ≤ kΣ_{j<k}|δ̂_μ(j)|² (`blind_reconstruction_A.md`, 8.4; numerically true, open). (vi) `constructor_A2.md`: recorded below (Part A2).

## What stays open
The question; the lemma for heads with several terms in each of many scales; the inequality in 1 for any β; Conjecture X, already for K = {k}; whether maximizers satisfy max|v|² ≤ Ψ_n(‖v‖²).

## Record
Sheet N134: status line (fifth pass; "version 4" of the paper instead of the outdated "version 3"), item (9) with proof, credits, "Still open", audit records, references (Rogosinski; Martín–Sawyer–Uriarte-Tuero–Vukotić; Zhang). Openness file `catalog/openness/E1_uncertainty.md` (P005-Q5), index entry, log and progress entries handed over. *Status:* partial, unchanged; literature status STILL OPEN. The paper `paper/semi-one-sided` (version 4) does not contain this pass; nothing in it becomes false (its Section 13, question 1, is the lemma, which stays open).

---

# Part A2 (`constructor_A2.md`), recorded 11:50 PT

## Verdict: Proposition 5 and Corollary 5.1 VERIFIED; Proposition 6 is a correct implication, but the hypothesis of its ray version is false — N134 stays PARTIAL
Notation: φ = 1/δ_μ, C_k = Σ_{i≤k}conj(δ̂_μ(k−i))z^i, e_0,…,e_n the orthonormalization of 1, C_{k_1},…,C_{k_n}; α_i the coefficients of the minimizer in this basis; μ = Mμ̄, μ̄(𝕋) = 1, G_{im} = ∫ē_ie_mdμ̄; Λ(M,n) = Σ_{q≤n}E_q(M) = L_n(−2M).
1. **Proposition 5 (flow).** cost_μ({k_1,…,k_j})² = Σ_{i≤j}|α_i|²; dα_i/dM = (G_ii−1)α_i+2Σ_{m<i}G_{im}α_m; if G_ii ≤ 1 for i ≤ n on [0,M], then |α_i| ≤ E_i(M) and cost ≤ D(M,j).
2. **Corollary 5.1 (one atom).** For a point mass Conjecture X for K follows from |q_i(a)| ≤ 1, 0 ≤ a ≤ 2M, where q_0,…,q_n is the orthonormalization of the Laguerre polynomials L_0, L_{k_1},…,L_{k_n} in L²([a,∞),e^{−(s−a)}ds) ("Lemma P", open for general K).
3. **Proposition 6.** Correct as an implication. Its hypothesis along rays, (Z′) ∫|v|²dμ̄ ≤ Λ(M,|K|)², is **false**, already for one-element sets K. The version along paths of measures is not refuted, and no path is known for which its hypothesis can be checked.
4. **Counterexamples** of Section 5 there: confirmed by both reports (∫|e_1|²dμ̄ = 1.1287…; max|v|/Λ = 1.267…).

*Not claimed:* Conjecture X, Lemma P, any new case of the question.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | a0df0bdf77ca7076fa0b05fe0dec267e | frozen; not changed by the recorder |
| `ERRATA_A2.md` | e4044737b2d4f64b31582c7afcf72ac9 | errata G1–G4 |
| `audit_hostile_A2.md` | 1e9f1633b28a4806a4261e62a3d61fda | hostile audit, final 11:29 PT |
| `blind_statements_A2.md` | a911f786c215630374527d3123f9757f | compared: the same statements |
| `blind_reconstruction_A2.md` | 987506c4ae3339746231fc06ea9d7d39 | blind reconstruction, level 1, final 11:08 PT |
| `code_record/third_reading_A2.py`, `.txt` | 0124a1b4839222dbd44a6795925a4229, 6e45d08fab3333e2932620af3508e4a7 | third reading |

## Checks
- **Hostile audit A2** (10:49–11:29 PT). Proposition 5, Corollary 5.1 VALID; Proposition 6 valid as an implication; (Z′) refuted in ball arithmetic: K = {600}, M = 4, 588 atoms, 90.0627… > 81; K = {300}, M = 3.7, 294 atoms, 71.2352… > 70.56. Conjecture X and Lemma P not refuted (more than 20 000 sets for Lemma P). Fixes G1–G4.
- **Blind reconstruction A2** (level 1; 11:01–11:08 PT). All seven statements VALID with own proofs; the two counterexamples in Statement 7 certified in ball arithmetic. Statement 6 is an implication; the blind reader did not test its hypothesis for large K.
- **Third reading** (by the recorder, 11:41–11:50 PT). Both reports read line by line: correct. Own program: both counterexamples to (Z′) recomputed from the description of the measures (60 digits); Proposition 5(a), (b) and e_i(1) = q_i(a) for 40 random cases; the identity behind Proposition C below exactly for m ≤ 25.

| claim | hostile audit | blind reconstruction | on the sheet, item (9) |
|---|---|---|---|
| Proposition 5 | VALID | VALID | in the proof of (e) |
| Corollary 5.1 | VALID | VALID | (e) |
| Proposition 6 | VALID, hypothesis along rays false | VALID as an implication | (f), as a statement that fails |
| the bound max_𝕋 \|v\| ≤ Λ for all μ is false | confirmed | certified | (f) |
| Proposition C: Lemma P for K = {1,…,n−1,k} | proved | — (n = 1: part A, 8.3(b)(iii)) | (e); second reading by the recorder |
| Proposition 6′: the condition max_𝕋 \|v\| ≤ Λ(M,n) for one maximizer of every mass is sufficient | proved | — | (d); second reading by the recorder |

## Known and new
Statement on E_q and Λ: classical generating functions. Differentiation of an orthonormalized family: standard. The flow for the cost, the reduction for one atom, Proposition C and the counterexamples: new as far as we can tell; elementary.

## Not part of the verified record (one reader)
Proposition B of `audit_hostile_A2.md` (for every M > 0 the integral ∫|v|²dμ̄ is unbounded over μ̄ and one-element K, so no inequality of the form of (Z′) with another function of M and |K| can hold); the differential equation (6.1) there for general sets; (W′), a reformulation of the inequality in item 1 of part A.

## What stays open
Conjecture X, already for one-element K and general μ, and for one atom and general K (Lemma P); the inequality cost_μ(K) ≤ c_0exp(B|K|+Aμ(𝕋)) of Theorem 1 for any β; whether maximizers satisfy one of the two conditions in (d) of the sheet. The later report on maximizers (`targets/semi-one-sided-maximizers/`) has its own record (`AUDIT.md` there, 13:03 PT).

## Record
Sheet N134: item (9), second condition in (d), new parts (e) and (f), proofs, "Limits", credit, "Still open". Status unchanged.
