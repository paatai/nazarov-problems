Curated by Paata Ivanisvili

# AUDIT — target `semi-one-sided-maximizers` (N134, seventh pass), report A; 22 December 2026, PT

**Subject.** Nazarov's question whether the factor log(ab) in his semi-one-sided uniqueness theorem (Theorem 2.4 of the 1993 paper) can be removed. In `targets/semi-one-sided-5` it was reduced to an upper bound for an extremal quantity cost_μ(K), μ a positive measure on the circle, K a finite set of positive integers. This pass treats the measures with the largest cost. **This record covers `constructor_A.md`.** The second report, `constructor_A2.md`, is recorded in the last section, "Part A2".

## Verdict (13:03 PT): VERIFIED — N134 stays PARTIAL
Notation: v = v_{μ,K} the minimizer, N = max K, 𝓜_K(M) the set of the measures of mass M with the largest cost, U(μ) = max_𝕋|v|²/‖v‖².
1. **Exact formula (Theorem 1).** max_{μ(𝕋)=M}cost_μ(K)² = exp(2∫_0^M(U_K^+(t)−1)dt), U_K^+(t) = max{U(μ) : μ ∈ 𝓜_K(t)}; one-sided derivatives of the maximum everywhere.
2. **Maximizers (Proposition 2).** Sums of at most N point masses at maximum points of |v|; cost² ≥ 1+4M².
3. **Reductions (Corollary 3).** The conjecture cost_μ(K) ≤ D(μ(𝕋),|K|) for a given K is equivalent to an integrated inequality for max|v| at maximizers. The question has a positive answer if, for all K, U(μ) ≤ C(1+(|K|/μ(𝕋))^{1−ε}) at all maximizers, with some C and ε > 0, or if max|v| ≤ c·exp(B|K|+Aμ(𝕋)) there.
4. **Dilation identity (Proposition 4, Corollary 5).** ∫|D|(|v|²)dμ = Σq|v̂(q)|² for every positive measure; so U ≤ max(2,(2πN/M)^{1/2}) at maximizers (with N, not |K|).

*Not claimed:* a bound for U at maximizers in terms of |K| and M only, the conjecture, a new case of the question.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 294025f1d9096a32c4ebd4f546150f43 | frozen; not changed by the recorder |
| `ERRATA_A.md` | e3f278458387bbdd1b88011202bd1b12 | fixes F1–F4 |
| `audit_hostile_A.md` | 4c813d57bcc6cc12a6799f7d53a98ebd | hostile audit, final 12:15 PT |
| `blind_statements_A.md` | b7a68af954c3d9a0072fd20a6dda79c5 | statements for the blind reader; compared: the same statements |
| `blind_reconstruction_A.md` | dcc92ccca937d8208e6f6e1dd2784050 | blind reconstruction, level 1, final 11:56 PT |

`code_A/`, `code_audit_A/`, `code_blind_A/`: tests only; no proof uses them.

## Checks
- **Hostile audit A** (11:44–12:15 PT). All claims VALID, every step derived again; formulas tested with own code (derivative 10^{−23}, dilation identity 10^{−36}). Attempts to refute the missing bound and the conjecture: none succeeded. Fixes F1–F5 (credits, numerics, sheet text).
- **Blind reconstruction A** (level 1; 11:44–11:56 PT; proofs written by 11:49 PT). All statements VALID with own complete proofs, no correction; (F1)–(F3) of the statements file proved as well. Its proof of the dilation identity is different (commutation of zd/dz with the operators T_ḡ).
- **Third reading** (by the recorder, who is also the hostile auditor; the blind report was opened only after the final version of the audit). Read line by line: correct.

| claim | hostile audit | blind reconstruction | on the sheet, item (11) |
|---|---|---|---|
| Theorem 1 | VALID | VALID | (a), proof |
| Proposition 2 | VALID | VALID | (a), proof |
| Corollary 3(i) | VALID | VALID | not stated (see (9)(d)) |
| Corollary 3(ii) | VALID | VALID | not stated |
| Corollary 3(iii) | VALID | VALID | (b), proof |
| Proposition 4, Corollary 5(ii), f ≤ N | VALID | VALID | (c), proof |

## Known and new
- *Known:* one-sided derivatives of a maximum (Danskin 1966); the notion of least favourable spectral densities (Franke 1985); at most n atoms for the n-th coefficient of zero-free bounded functions (Hummel–Scheinberg–Zalcman 1977); in this project: reduction to maximizers, number of atoms (F2).
- *New as far as we can tell:* the exact formula for this extremal problem, the sufficient condition with (|K|/M)^{1−ε}, the dilation identity and the bound with N. Low to moderate novelty; the proofs are short.

## Additions that are not part of the verified record (one reader each; `audit_hostile_A.md`)
(i) Section 3: all maximizers of mass M have the same max|v|, except for countably many M; so it is enough that the bound in 3 holds for one maximizer of almost every mass. (ii) Section 5, no. 1: the exponent ½ cannot be lowered (sets K = {1,…,n}). (iii) Section 5, no. 2: if the support of a maximizer contains J points with mutual distances ≥ δ, then U ≤ (N+1/δ)/J (large sieve). (iv) Section 4, no. 4, numerical: in 123 666 cases U ≤ 1.006(1+(|K|/M)^{1/2}) at *all* measures with |v| = max|v| on the support, not only at maximizers. This suggests a cleaner form of the missing lemma.

## What stays open
The question; the bound U ≤ C(1+(|K|/M)^{1−ε}) for maximizers; the conjecture, already for sets K with one element.

## Record
Sheet N134: status line (seventh pass), item (11) with proof, credit, "Still open", audit records, references (Danskin; Franke; Hummel–Scheinberg–Zalcman). Openness file `catalog/openness/E1_uncertainty.md` (P005-Q5), index entry, log and progress entries handed over. *Status:* partial, unchanged; literature status STILL OPEN. The paper `paper/semi-one-sided` (version 4) does not contain this pass; nothing in it becomes false.

---

# Part A2 (`constructor_A2.md`), recorded 13:03 PT

## Verdict: all proofs VERIFIED; the hypothesis of Proposition 6(a) is false for general measures — N134 stays PARTIAL
1. **Proposition 6.** Correct implication: if for every measure |v|² ≤ Ψ_n(‖v‖²) at some point of the support (S-min), the conjecture holds for K, n = |K|. (S-min) is **false** for K = {2,3} (H1; two independent certified examples). For the measures with the largest cost it is the condition of item (9)(d) of the sheet.
2. **Proposition 7 (one-element K).** The conjecture for K = {k} follows from (m_k): for every μ ≠ 0, |p_k|² ≤ ‖p_k‖² at some point of the support, p_k = Σ_{i<k}δ̂_μ(i)z^i. True for k ≤ 2 (Remark 8) and for point masses (Proposition 9); open for k ≥ 3.
3. **Proposition 9.** An identity for Laguerre polynomials with positive terms, which gives (m_k) and the conjecture for K = {k} and one atom.
4. **Remark 10.** (m_k) holds for some multiple tμ, 0 < t ≤ 1; ∫|D|(|p_k|²)dμ = −Σ_{i<k}i|δ̂_μ(i)|².

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | 1f855cd8f7175a50efd41a9535328387 | frozen; not changed by the recorder |
| `ERRATA_A2.md` | 793a5146a7b4a1429cb57fca396480e5 | fixes H1–H4 |
| `audit_hostile_A2.md` | df952f26bc77f20d10c432e9e2f78203 | hostile audit, final 12:35 PT |
| `blind_statements_A2.md` | d3f134c704b4a9372ad07595da3440e7 | compared: the same statements |
| `blind_reconstruction_A2.md` | 799301bb5627b67e5d535c637e1d5bc9 | blind reconstruction, final 13:02 PT |

## Checks
- **Hostile audit A2** (12:16–12:35 PT). All proofs VALID; (S-min) refuted in ball arithmetic; (m_k) not refuted (two equal atoms on a fine grid, 12 233 climbs, measures with up to 600 atoms); the identity of Proposition 9 checked exactly for k ≤ 24.
- **Blind reconstruction A2.** Level 1 (12:41–13:02 PT; the proofs of all statements were written by 12:56 PT, before the audit was opened). All statements VALID with own complete proofs; one correction required, the same as H1: Proposition 6(a) with the hypothesis for the maximizers only. (S-min) refuted by an own example in rational arithmetic and for a whole family of measures. *Not fully blind in this point:* the task message had said that (S-min) fails for K = {2,3} and {2,5}, without an example. Afterwards the examples of the audit were confirmed with own code.
- **Third reading** (by the recorder, who is also the hostile auditor; the blind report was opened only after the final version of the audit). Read line by line: correct.

*Addition of the blind reconstruction (Section 11 there), second reading by the recorder: correct.* (S-min) fails for every K = {2,…,n}, n ≥ 3, and for its multiples dK: two equal atoms near ±i, large mass; the deviation grows like a power of the mass.

*On the sheet:* item (11)(d) with proof. *Open:* (m_k) for k ≥ 3 and several atoms.
