Curated by Paata Ivanisvili

# Confirmation of the merged paper — `paper/nodal-upper-tail-plane` (N095, part (a))

- **Version read:** `main.tex` md5 `28a0c036d2bf7233ec897a6a25ffd04b`, `main.pdf` md5 `475afe3786645edd7d652e75059903c7` (22 pages). Both agree with `STATUS.md`; so do the md5 values of the two audits and of the six reports in `targets/natural-upper-tail-{bf,tube}/`.
- Read by an independent reader who did not write, audit or merge the paper. Monday 21 December 2026, 17:30–17:50 PT.

## Verdict: **CONFIRMED WITH CORRECTIONS** (one small correction, C1, in the list of open problems)

All statements are correct as printed and agree with the verified reports and with items (25), (26), (29) of the N095 sheet; everything that goes beyond the reports is listed as new in `STATUS.md` (N1–N13) and I re-derived it. All proofs are complete. All twelve demanded fixes are in the text, are correct in their context and damaged nothing. The correction does not concern a theorem or a proof.

### C1 (Section 10, problem (3)). The text says less than is known.
For the fields of class (A) the sheet (item (26), second display) and both checks of the report (Theorem 4 there, with Theorem 5 for all levels and densities) have the one-cell tail P{N ≥ k} ≤ C exp(−c k^{2/m} log k). So the bound c k^{2/m} is known not to be sharp in case (A); the paper only says that this is not expected.

Old (occurs once):

```latex
Theorem~\ref{thm:joint} shows that it is at least $ck^{2/m}$; we do not expect this to be sharp, even for $m=2$.
```

New:

```latex
Theorem~\ref{thm:joint} shows that it is at least $ck^{2/m}$. This is not sharp in case (A), where a variant of the proof gives the lower bound $ck^{2/m}\log k$, $k\ge2$ (we do not prove it here), and we do not expect these bounds to be sharp, even for $m=2$.
```

`code_confirm/corrections.diff` contains this change. It applies with `patch -p0` in the paper folder; the result (md5 `78f31be78c20c52d2dabe047d8a0f328`) compiles in three passes: 22 pages, 0 errors, 0 undefined references, 0 overfull boxes.

## 1. The demanded fixes

The audited version (md5 `c3f12f6c…`) was still available outside the repository. I compared it word by word with the final version: apart from the lines of this table and the three passages of the last row nothing was changed.

| Fix | Where in the final text | In the text? | Correct in context, nothing damaged? |
|---|---|---|---|
| audit 1, M1 (credit to Sodin, Question 7) | §1.1, before (1.1); reference [Sod16] | yes, reworded: "Sodin asks in [Sod16, Question 7] whether …" | yes; "the question reads" now follows correctly; the reference has the volume title and the note on the numbering |
| audit 1, M2 = audit 2, M4 (volume and pages of Tanaka–Okayama–Sugihara) | bibliography | yes | yes; printed as [TOS17] at the place where it is cited, right alphabetical place |
| audit 1, M3 (abstract, "enclosed by too many components") | abstract, last sentence | yes | yes |
| audit 1, M4 (order of the sentences on constants) | §2.1 | yes | yes |
| audit 1, M5 (one vector field for all flows) | proof of Lemma 8.1 | yes | yes: V depends on Γ, the field ∇u/\|∇u\|² does not; an orbit through a common point is one orbit, and u = 0 on it only once |
| audit 1, M6 = audit 2, M1 (unnumbered subsection) | end of Section 10 | yes | yes |
| audit 1, M7 = audit 2, M5 (unused macro) | preamble | yes, deleted | yes, no use is left |
| audit 2, M2 (c_k, vol_k undefined) | proof of Lemma 8.3 | yes | yes: with c_k = 1/vol(unit ball of ℝ^k) the factor c_k ε^{−k} is the right one, and the integral over σ¹ is ≤ C s^k |
| audit 2, M3 (central limit theorem) | §1.4, second paragraph; reference [BMM24] | yes, reworded | yes; I compared it with arXiv:2205.09085: q(x) = q(−x), ∂^αq continuous and integrable for \|α\| ≤ 4, decay exponent β > 9d for \|α\| ≤ 2 (Assumption 1.1), normalization (volume)^{1/2} (Theorem 1.2), level sets included |
| consequence of sheet item (29) (not demanded by the audits) | abstract; §1.3 after Theorem 1.2; Section 10, (1) | — | correct: "for these fields" restricts the open case m ≥ 3 to classes (A), (B); the announced result (bounded density comparable to \|ξ\|^{−2s} at infinity, s > 3m/2, speed R^m) is exactly item (29); what is left as open in (1) is listed as open on the sheet |

## 2. Statements

| Paper | Compared with | Result |
|---|---|---|
| Hypotheses (A), (B), definition of N_S, ν(ℓ), S | items (11), (25), (26) | identical (β > m, q real and not zero, b < ∞, density bounds a.e.) |
| Theorem 1.1 | (25), (26) | same; m = 2, every ℓ, R ≥ R₀ |
| Theorem 1.2 | (25), (26) | same; every m ≥ 2, speed R², the text says that this is not the natural speed for m ≥ 3 |
| Proposition 1.3 | (11) for (B), (16) for (A) | same statement; own proof (N10) correct |
| Proposition 1.4 | (26): ¼e^{−CR^m}; (25): e^{−CR^m} | every Λ and both classes (N11): correct |
| Theorem 1.5 | (26) for (A); (25) for (B) with separated cubes | (B) without separation is N7: correct |
| Theorem 1.6 | (25), (26) | all of (A), every level is N8: correct |
| 0 < ν(ℓ) < ∞, supremum formula | (11), (26) | same (Lemma 8.3, end of Section 9) |
| Abstract, §§1.1–1.5 | the theorems | nothing stronger than the theorems; novelty only "as far as we can tell/know" |
| Section 10 | sheet, "Still open" | (1), (2), (4) and the second question of (3) are open there; first question of (3): see C1 |

## 3. Proofs

I read Sections 2–9 completely and re-derived the main line. Points where I expected an error and found none:

1. *Lemma 4.1.* Step 2 needs η_t ≤ 1 for n_t ≥ η_tK; Step 3 gives max η_{t+1} ≤ g(t)^{1/2} because n′/K ≥ (n′−1)/(K−1); Step 4 closes since w_t ≤ 2w_{t+1}, 1 + p_*ϑ = p_* and ϑ < 1; Step 5 needs p_* > 1, that is m ≥ 2, and s ≥ c from Step 1.
2. *Lemma 4.3.* (B): log(r₀/ρ) ≥ 2 log 4 absorbs −log 4; (A): A₃ ≥ 8eϰ·4⁸ absorbs it, and ρ ≤ s/2 because A₃ ≥ 32ϰ. The bound M is used only at |Re z − x_*| ≤ A₂K^{1/(2m)}.
3. *Proposition 5.1.* The exponent 2(m+1) per pair is right in both cases (m+1 test functions, each with the square of the linear factor). In (B) |tanh| ≤ 1 for |Im| ≤ π/4 and αb/2 = π/4. In (A) the weight splits as e^{−|Im z|²/(2a)}·e^{−|Im z|²/(2a)} in Step 4, the constant C₂ does not depend on L, and k ≤ 2r² is used in Steps 1 and 3 only.
4. *Proposition 6.2.* b₀/2 = 2(m+1) cancels the pair sum with the same function l_{r_i}; the budget is −1/2 + 3/16 = −5/16, the remaining 1/16 absorbs the factor 2 in J.
5. *Lemma 7.1, case (A).* r_u is determined by κ_u, so there is no union over radii; k_u ≤ 2r_u², A₁r_u² ≤ κ_u^{1/m} and k_u ≤ θκ_u^{1/m} hold for large T; c_T T^{2/m} = (a₀/144)T^{1/m}, so ε₀(T) → 0.
6. *§8.4.* P(𝒜) ≥ 1 − (1 − 4q₁) − 2q₁ = 2q₁ with a bound independent of R; losses 2η + η + η, peaks η, boundary tiles η, total 6η < ε. The order s, M, δ, μ, R₀ is not circular.
7. *§8.5.* The first condition holds with probability ≥ ηs^m/M = 2δ, the second fails with probability ≤ δ/2.
8. *Section 9.* w(x_k) ≥ ½, w ≤ −3/8 on ∂P_k, at least 4Λ vol(RS) good indices, ‖h_R‖² ≤ CR^m. The argument does not use ν(ℓ).

No step was found that I cannot justify.

Own numerical check (evidence only, no step depends on it): the chain of constants in Lemma 4.3, case (A), for m ≤ 12, ϰ from 0.02 to 20, n up to 10⁶, λ up to 200: no violation.

## 4. Quotations between the papers

- [Iva26a] is `paper/nodal-concentration-bf`; title exact. Theorem 1.1 with its hypotheses (W1)–(W3) (quoted after Proposition 1.3), Proposition 1.2 (optimality for the Bargmann–Fock field), Proposition 1.3 (finite range), Problem 1.4 = Lemma U with the same T_u, the implication "Lemma U ⇒ speed R²" (Theorem 1.5 there) and Lemma 3.1 (stability): numbers and content correct.
- [Iva26b] is `paper/nodal-upper-tail-ensembles`; title exact, description (spheres and tori) correct.

## 5. Credit and form

- Credits agree with the sheet (items (25), (26)): duality in one variable, Blaschke products of a strip, Cauchy's determinant, Balkema–Tijdeman, low-degree approximation, isoperimetry with stability, polynomial systems.
- Sources opened by me (arXiv versions): the quotation from Nazarov–Sodin 2016, §1.6.3; Rivera–Vanneuville Theorem 1.4 and the quoted remark; Beliaev–Muirhead–Rivera Corollary 1.6; Beliaev–McAuley–Muirhead Theorem 1.2; Lakshmi Priya Theorems 1.6, 1.8; McAuley Corollary 2.5; Karvonen–Suzuki Theorem 4.1. All are used correctly. For the other citations I rely on the two paper audits.
- Author line as required; the prescribed acknowledgment sentence occurs exactly once; no other mention of tools, companies or addresses; Creator and Producer empty.
- Own build of a copy, three passes: 22 pages, 0 errors, 0 undefined references, 0 overfull, 0 underfull boxes; its text is identical to that of `main.pdf`. No double labels, every item of the bibliography is cited, alphabetical order correct.

## 6. Observation (no change needed)

- The weaker upper tails of the sheet for these classes (speed R, items (5), (9), (12)) are not mentioned; the companion paper mentions its analogues. Nothing in the text is wrong because of this, since they are superseded.
