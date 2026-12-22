Curated by Paata Ivanisvili

# Paper audit 2 of `paper/energy-chain/main_v2.tex` (version 2, draft 1; problem N235)

"A uniform bound for Nazarov's forced energy-preserving chain", 16 pages. Audited file: md5 328c1e6c087fa19c20bbf808199a7f37 (unchanged at the end of the audit).
22 December 2026, 06:16–06:32 PT. The report of the other auditor was not opened. Read for context: `STATUS_v2.md`, `targets/energy-chain-2/AUDIT.md`, and Section 8 of the target's hostile audit (after my own check of the paper was complete).

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7** (all in the text; none concerns a proof). `code_audit2_v2/fixes.diff` contains the seven fixes; it applies with `patch -p1` (a/main_v2.tex, b/main_v2.tex) and compiles without warnings, overfull or undefined items.

I followed every proof line by line and recomputed every inequality. The proof of Theorem 1 is complete and correct as printed. The paper claims nothing beyond the sheet N235, except the points listed in Section 3, which have complete proofs in the paper.

## 2. Statements

| Statement | Proof |
|---|---|
| Theorem 1 | complete and correct |
| Corollary 2 (a), (b) | complete and correct |
| Proposition 3 | complete and correct |
| Remark 1.1 (a), (b) | correct; follows from (3.5) and Lemma 2.2 |
| Proposition 2.1 (existence, uniqueness, positivity) | complete and correct |
| Lemma 2.2 (forced end, fixed sites, the value 100 for k ≤ 6801) | complete and correct, new short proof checked |
| Proposition 3.1 and its use in the proof of Theorem 1 | correct |
| Lemma 4.1 (gradient estimates) | correct |
| Proposition 5.1 (cone estimate) | correct |
| Lemma 6.1 (pointwise inequality) | correct in all regimes |
| Lemma 7.1 (growth and lower bound of J) | correct |
| Sections 8 and 9 (main stage, last stage) | correct |

### The points named in `STATUS_v2.md`
1. **Lemma 6.1.** B3: the bound 21M²(1+λ) of ∂_bP_ξ, the completed square 184M⁵(1+λ)²/κ ≤ 200M⁵(1+λ)²/κ, M ≤ 2B, W(2) = U(2) = −½, v⁴U′ ≤ −9v²+12v−12 < 0, W ≤ 5/6−v³/6 ≤ −v³/16 for v ≥ 2, and the subcases a ≥ 2, 1.9 ≤ a < 2, a < 1.9 are all right. C2: 2b+4a ≤ 90b and the cancellation of 2a²b−2 because Λ ≥ 1. C3: 2 log(11B) ≥ 9 for κ large; b² < κ/22 if ab < κ. The regimes cover all a, b ≥ 0.
2. **Proposition 5.1.** The derivative of L (with q_m versus p_m, and the shift in ab), the identity for the bracket, Θ ≥ 0 with the double zero at a = 1, and the end points (first moments ½we^{−d/w}, ½(w+1)e^{−d/w}; growth by (5.3), which is (H2) on long windows) are right. The extension by 0 to m < 0 gives inequalities in the needed direction, also at m = 0.
3. **(7.7), (7.8), cancellation of σΦ.** Derived again; (7.7) also tested on random states. In (7.8) the negative terms are at least −2 each, which gives 2Φ; with 182 = 2·91 in σ the terms with Φ cancel exactly.
4. **Section 8.4.** (8.4): for k₁−1 and k₁ either (G1) with k′ = k₂ (the case k₂ ≥ 2ℓ) or (G2), (G5). At a jump the weights are those of the new K(s), by right-continuity. The number of jumps is at most 3T+1. Exponents: T/Λ = ℓ^{0.98}, ΛℓT/B³ = ℓ^{0.737}. **Section 9:** the slope −9 for k > Y gives φ_{k₂+1} ≤ exp(−(3ℓ−32h₁)/κ) ≤ 1, and the slack is Λh₁ = ℓ^{0.94} plus ℓ^{0.717}.
5. **(H3)** is used exactly where the status file says; (G2) needs 2v₋₁²v₀ ≤ 3/2.

### Added in this draft
- *Proof of Lemma 2.2.* (2.3) holds for all c > 0 and ½ ≤ θ < 1: expansion of q_θ, coefficient cθ of y², constant term c³(1−θ), summation by parts; also checked by computer algebra with general θ. (2.4), the threshold W* = k²/(2(k−1)), W(0) ≤ (k+1)/2 ≤ W*, (1+1/k)^k < e, (k+5)(k−1)−k² = 4k−5, and 82.5² = 6806.25 are right.
- *λ > 1.* v_j = λ^{j+2}a_j gives the factor λ^{−2}, and the constant solution blows up at time 1/((1−λ^{−2})c). So the analogue of Corollary 2(b) fails for every λ > 1. Correct.
- *Volterra lattice.* Correct. The invariant sets of finite measure should be named (fix 4). Recurrence in both time directions is needed because an orbital equivalence may reverse time; the text has it.

## 3. Beyond the sheet
Proposition 3, Lemma 2.2 and Remark 1.1 are on the sheet or in version 1. The comparison with the Volterra lattice and the remark on λ > 1 are new and have complete proofs.

## 4. Fixes (all MINOR; exact texts in `fixes.diff`)
1. Section 1.2: ℓ₀ "is larger than 2^{275}": the requirement gives ℓ₀ ≥ 2^{275}. Write "is at least".
2. Section 1.3: "No functional of the solution has to be monotone in time, and none is." The second half is not proved and is wrong as it stands: Q_k(s) and G(−1,s) are monotone in s, and on a ring Σu_k is. Write "The proof uses no Lyapunov functional."
3. Section 1.4, credit: Panov's proof uses the Hamilton–Jacobi equation too (Krupa and Vasseur say so in their abstract). The text attributes this only to De Lellis, Otto and Westdickenberg.
4. Section 1.2, Volterra lattice: name the compact invariant sets {Σa_k ≤ E, Πa_k ≥ p}; without them Poincaré's theorem does not apply, because the invariant measure is infinite.
5. Section 1.3 (i): the sentence "If a window that ends at X has an average above 1 …" does not describe the use of the cone estimate; no such assumption is made in (8.2). Replacement text in the diff.
6. Section 1.4, credit: in the terminology of Tadmor (Math. Comp. 49 (1987)) the chain is a conservative semi-discrete scheme that is entropy stable for the entropy −w^{1/2} (entropy flux −(3/2)w, consistent). One sentence and one reference.
7. Remark 7.2: the sites with v_{k+1} ≥ B carry a small part of Φ only up to a boundary term, by (7.8).

## 5. Optional additions (separate diffs, to be applied after `fixes.diff`; tested)
- **`optional_windows.diff`: sharp leading term for long windows.** Σ_{k=i+1}^{i+n}u_k(t)² ≤ n + Cn^{99/100} for all n ≥ 1, i ≥ −1, t ≥ 0, instead of 2n + Cn^{99/100}. The source is Section 8 of the target's hostile audit, "checked only once". **I checked it independently; it is correct:** with H = ½Σ(−½)^ku_k + Σ2^{−k}(u_k−1)² one has H′ ≤ 1−fu₀ (cancellation of the constant and linear terms, R ≤ (¼+2^{−1/2}−1)N ≤ 0, and −(5/4)(1−x)²−¼ < 0 in the case u₀ < ½), so ∫_s^tfu₀ ≤ t−s+7. This replaces (H3) by an average condition; (G2) becomes G(−1,s′) ≥ G(−1,s)−14. In version 2, (H3) enters only through v₋₁ ≤ 1 and (G2), so the main proof changes in constants only. The diff adds Proposition 4, a subsection 9.1 with Lemma 9.1 and complete proofs, and one sentence in the abstract. The lemma now has two independent checks; its transfer to the frame of version 2 was written by me. I recommend to include it.
- **`optional_constant_forcing.diff`: one sentence from version 1.** For f ≡ c², 0 < c ≤ 1: |u_k(t)−c| ≤ 2^{(k+1)/2}e^{−ct/2}, two lines from (2.3) with θ = ½ (audited in version 1, checked again).
- `optional_both.diff` contains both.

**On "not carried over from version 1".** The bound of order √t in time is superseded by Theorem 1 as a qualitative statement; its explicit constant and the structural facts are of interest only next to the open question on the value 100. It is enough that they stay in `version_1/`.

## 6. Checks by computer (`code_audit2_v2/`, own programs)
- `identities.py`: all algebraic identities of Sections 1, 2, 5 and 6, residual 0; exponents of Sections 5, 8, 9; 6801.25 and 2^{275}.
- `pointwise.py`: Lemma 6.1 on dense grids for κ = 10¹⁰, 10¹⁶, 10²⁴, 10⁴⁰: ΛF₁ ≤ 4.8 for b < B (proved: 200), F ≤ 2.02 Λ𝒦b for b ≥ B (proved: 91), F₋₉ ≤ 113Λ for b < B. (7.7) on 3000 random states with all boundary terms: relative residual ≤ 3·10⁻¹⁴.
- `simulate.py`: the cone estimate on computed solutions (three choices of data and forcing, 10 ≤ τ ≤ 300): Q_X(t)−Q_y(s)−(X−y)³/(27τ²) < 1. The numbers of Section 11 are reproduced: peak 1.4007; window averages 1.246, 1.132, 1.066, 1.033; 1.44614 at j = 10, t = 5.118 is in `code/chain_numerics_output.txt`.
- `inflow.py`: the lemma behind `optional_windows.diff`, symbolically and on random and optimized states.

## 7. Literature and citations
- All 25 references were compared with Crossref or the publisher's data; no error found.
- Opened: De Lellis–Otto–Westdickenberg (Proposition 3.2 is the fourth-moment inequality; Section 4 is the proof of Theorem 2.3 with the subsolution and the supersolution part, as described), the abstract of Krupa–Vasseur, Dai–Yang (X_k′ = λ^{k−1}X_{k−1}X_k − λ^kX_{k+1}², so u_k = λ^kX_k gives the quoted form with a = λ^{−2}). The quotations from Nazarov's note and from Tao, and the identity in the proof of Theorem 2.1 of Barbato–Flandoli–Morandin, were verified in the audits of version 1.
- The question is quoted as on the sheet. No proof in the paper depends on a cited theorem, apart from the Arzelà–Ascoli and Poincaré theorems.
- arXiv listing of 22 December 2026 (dyadic, shell and Obukhov models): nothing on a uniform bound at λ = 1.

## 8. House style
Author line, pdfauthor, title and the Acknowledgments sentence are as required; no other mention of tools; no e-mail address; no internal names. Abstract and introduction say clearly that the constant is not explicit and that the value 100 is not proved. Three runs of pdflatex: no warning.
