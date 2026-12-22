Curated by Paata Ivanisvili

# Paper audit 2 — paper/nodal-upper-tail-plane

Audited: `main.tex` md5 c3f12f6ce2e4f12e5afb8dd24059ea0e (unchanged from start to end), `main.pdf` md5 528bca4036f27b238d3ca97362158d62, 21 pages.
Monday 21 December 2026, 16:31–16:59 PT. The PDF text is identical to my own build; the log has no warnings, no overfull or underfull boxes.

**Overall verdict: ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 5 MINOR.** All theorems are correct as printed and all proofs are complete. None of the five points touches a proof.
All replacements are in `code_audit2/fixes.diff` (`patch -p1` inside the paper folder); the patched file compiles without warnings (22 pages).

## 1. Verdict for every numbered statement

| Statement | New item | Verdict | What was re-derived |
|---|---|---|---|
| Theorem 1.1 | – | CORRECT | sum of Theorem 1.2 and Proposition 1.3 for m = 2 |
| Theorem 1.2 | N9 | CORRECT | see the row for Section 8.4 |
| Proposition 1.3 | N10 | CORRECT | see the row for Section 8.5 |
| Proposition 1.4 | N11 | CORRECT | see the row for Section 9 |
| Theorem 1.5 | N7 | CORRECT | from Theorem 7.3(ii); N_u is measurable by 8.1 |
| Theorem 1.6 | N8 | CORRECT | components, zeros on edges, Hölder over the classes |
| Lemma 2.1 | – | CORRECT | both transforms; b = 5 suffices; semigroup property of the Poisson kernel for the last kernel |
| Lemma 2.2 | N1 | CORRECT | (A) the exponent is b\|ξ\|²/2 < b\|ξ\|²; (B) 6r₀ ≤ 3τ/4 < τ |
| (2.2) | N2 | CORRECT | a real orthonormal basis of the Hermitian functions is a complex one of L² |
| Lemma 2.3, (2.3), (2.4) | N1 | CORRECT | trace = vol(V)∫P, norm ≤ (2π)^m sup P; 3r₀ ≤ 3τ/8 < τ/2, so (2.4) stays inside D |
| Lemma 2.4 | – | CORRECT | volumes ε^k and ε^{k−1/2} against ε^{k+1} and ε^k, also for k = 1 |
| Section 2.5 | – | CORRECT | statements compared with the sources |
| Lemmas 3.1, 3.2, 3.3, (P1), (P2) | – | CORRECT | nesting, injectivity, Bézout count (d+1)^m for each sign |
| Lemma 4.1, Corollary 4.2 | N3 | CORRECT | all five steps with the threshold max(2, e^{−t/2}K); ϑ = (m−1)/(2m), p_* = 2m/(m+1) > 1 for every m ≥ 2 |
| Lemma 4.3 | N4 | CORRECT | both cases, n ∈ {2,3} and n ≥ 4; every constant also checked by a program |
| Proposition 5.1 | N5 | CORRECT | (B) and all four steps of (A); the exponent 2(m+1) |
| Lemma 5.2 | N5 | CORRECT | divided differences; the sum over j < n gives the form of [BT73] |
| Lemma 6.1 | – | CORRECT | change of variables, Fatou, Fubini |
| Proposition 6.2 | N6 | CORRECT | see below |
| Lemma 7.1 | N7 | CORRECT | the radius is a function of κ_u, so there is no union over radii; C₅ and P do not depend on T |
| Lemma 7.2 | N7 | CORRECT | truncation at x; outer expectation needs only subadditivity |
| Theorem 7.3 | N7 | CORRECT | ε₀(T) → 0 because c_T T^{2/m} ≥ c T^{1/m} |
| Lemma 8.1 | – | CORRECT | including k = 1 (zeros on edges) |
| Lemma 8.2 | – | CORRECT | at most one component surrounds the tile; faces of all dimensions 1,…,m−1 |
| Lemma 8.3 | N9, N12 | CORRECT | superadditivity; finiteness from Theorem 7.3(ii) for one cell |
| Remark 8.4 | – | CORRECT | Lemma 7.2 with ϑ = 1, after a change of the constant c |
| Section 8.4, proof of Theorem 1.2 | N9 | CORRECT | P(𝒜) ≥ 1 − (1 − 4q₁) − 2q₁ = 2q₁; \|J₁\| ≤ δ\|J\|; the sum is ≤ (ν + 2η + η + 4δM/s^m)s^m\|J\| = (ν + 4η)s^m\|J\|; the peaks add η, the boundary tiles η; 6η < ε |
| Section 8.5, proof of Proposition 1.3 | N10 | CORRECT | first moment gives 2δ, the bad tiles cost δ/2; the loss is 2δM = ηs^m; the 1-neighbourhood of Q⁻ lies in the open tile |
| Section 9, proof of Proposition 1.4 | N11 | CORRECT | signs of w at x_k and on ∂P_k; n_R ≥ 4Λ vol(RS); ĥ is supported where p ≥ c; Cameron–Martin and Cauchy–Schwarz give ¼e^{−‖h‖²} |
| 0 < ν(ℓ) < ∞ | N12 | CORRECT | finiteness from Theorem 7.3(ii), positivity from Proposition 1.4 with Λ = 1 |
| Sections 1.1, 1.4, 1.5, 10 (texts) | N13 | CORRECT, with M3 | see Section 4 of this report |

## 2. The places where I expected an error

- **Union bounds.** Lemma 6.1 is applied once to the whole tuple of selected points; there is no union over subsets of peaks. In Proposition 6.2 the factor is 2 for each ball. The |𝒲_i| choices in Step 2
  are paid by a doubly exponential tail, also when several balls share the cell u: |I_u| ≤ C K_{i(u)}^{1/2}, because the centres are 1-separated.
- **Exact cancellation.** The set of values has volume ≤ ∏(8M_i)^{k_i} exp(−Y_i/2 − ½·4(m+1)Σl), and ½·4(m+1) = 2(m+1) is the exponent of Proposition 5.1. The budget is −½ + 3/16 = −5/16 ≤ −¼.
- **m ≥ 3.** The exponents K^{1/m}, K^{2/m}, |𝒲_i| ≤ CK^{1/2}, r^m ≤ K^{1/2} and Y_i ≤ K_i are right for every m ≥ 2. m ≥ 2 is essential for p_* > 1 (Lemma 4.1) and for 2/m ≤ 1 (Lemma 7.2).
- **Level ℓ ≠ 0.** ℓ enters through M_i ≥ 2|ℓ| (K₀ depends on ℓ), a translation of the density, and 𝒜 + ℓ in the isoperimetric step. All levels are covered.
- **Independence.** It is used only for F₀ + F₁ in 5.2 and for F(x), ∇F(x), D²F(x) at one point (p is even). No mixing is used.
- **Constants and R.** In 8.4 the order s, M, δ, μ depends on ε and the law only; t² is proportional to |J|. A closed cube meets the closed 1-neighbourhoods of at most 2^m tiles for s ≥ 6 (checked by a program).
- **P(𝒜) ≥ 2q₁ and P(𝒜) ≥ δ.** (ν+η)/(ν+2η) = 1 − 4q₁. In 8.5, M ≥ ηs^m gives δ ≤ ½, and ε < ν makes ν − 3η positive, which the first-moment argument needs.
- **Measurability.** Peaks appear only under outer probability; counts of components are lower semicontinuous on the nondegenerate functions; inner measure is used in (2.5). No gap.
- **Case (B) with zeros of p (N11).** G_p is open, symmetric and dense, which suffices for ξ₀ ≠ 0 small and ξ_i near ωe_i. The proof does not use ν(ℓ), so N12 is not circular.

## 3. Issues

All MINOR. Each old text occurs exactly once in `main.tex`; `code_audit2/make_fixes.py` checks this.

**M1 (house style).** The acknowledgment must be an unnumbered *subsection*.
Old: `\section*{Acknowledgments}`. New: `\subsection*{Acknowledgments}`.

**M2 (undefined symbols, proof of Lemma 8.3).** c_k and vol_k are not defined.
Old: `As in the proof of Lemma~\ref{lem:KR} the expectation of this number is at most` (before the display with c_k).
New: ``Let $c_k$ be the reciprocal of the volume of the unit ball of $\R^k$. As in the proof of Lemma~\ref{lem:KR} the expectation of this number is at most``.
Old: `the expression is at most $C\vol_k(\sigma^1)\le Cs^k$.` New: `the expression is at most $Cs^k$.`

**M3 (earlier work missing in Section 1.4).** The central limit theorem for the same count is not mentioned.
Old: `(in dimension $m\ge3$ under an additional hypothesis on the decay of connection probabilities).`
New: the same, followed by ``Beliaev, McAuley and Muirhead \cite[Theorem~1.2]{BMM24} proved a central limit theorem with the normalization $R^{m/2}$ for $F=q*W$ with an even smooth kernel $q$ that is, with its derivatives up to order two, $O(|x|^{-\beta})$ for some $\beta>9m$.``
New item before `\bibitem[BMR20]{BMR20}`: ``\bibitem[BMM24]{BMM24} D.~Beliaev, M.~McAuley, and S.~Muirhead, \emph{A central limit theorem for the number of excursion set components of Gaussian fields}, Ann. Probab. \textbf{52} (2024), no.~3, 882--922; arXiv:2205.09085.``

**M4 (bibliography).** [TOS16] has a volume and pages.
Old: `IMA J. Numer. Anal., published online 2016, doi:10.1093/imanum/drw022; arXiv:1511.04530.` New: `IMA J. Numer. Anal. \textbf{37} (2017), 861--904; arXiv:1511.04530.`

**M5 (source).** The macro `\bnorm` is defined and never used. Delete its line.

Optional, not in the diff: the bounds of arbitrary polynomial order for the number of critical points in RS in arXiv:2501.10226 (Corollary 1.11) could be cited next to [GS24, AL25].

## 4. Introduction, quotations, citations (N13)

- **Quotations** compared word by word with the sources, all exact: [NS16, §1.6.3]; [BDFZ20, p. 4] (two pieces); [RV19] (it stands at the start of Section 5, before the proof of Theorem 1.4).
- **Statements** compared with the text of the sources, all correct, with the right numbers: [NS16, Theorem 1], [NS09, Theorem 1.1, Claim 4.2], [BDFZ20, Theorem 1.1] with its two covariances (Remark 1.2 there), [Roz17, Theorem 1.3],
  [LP26, Theorems 1.6, 1.8], [RV19, Theorem 1.4], [BMR20, Corollary 1.6], [McA26, Corollary 2.5], [LP23, Theorem 1.2], [KS26, Theorem 4.1], [TOS16, (1.5)], [GS24], [AL25], [DL22], [Anc24], [GW11], [TCT24, Theorem 1.1],
  [Bor75, Theorem 3.1], [Mil64, Lemma 1], [Iva26a] (Theorem 1.1, Propositions 1.2, 1.3, Problem 1.4, Lemma 3.1). The inequality of [BT73] agrees with the slides [Wal03].
- **Not opened:** [BT73] itself (the paper says so and proves the inequality) and [Lim88] (standard theorem; data checked). [TCT24] was seen as page text in which the m-th root is lost; a poster of the authors shows the root.
- **Bibliographic data** compared with publisher metadata for the journal papers, and for [Roz17] (volume, pages) and [NS16] with the reference lists of other papers. Only [TOS16] was incomplete; its volume and pages (M4)
  come from a bibliographic database, and the year 2017 from the volume number (volume 46 is 2026).
- **Novelty.** Searches for exponential or large-deviation upper bounds for nodal, excursion-set and critical-point counts found nothing that contradicts "as far as we know". The bounds of [RV19] and [BMR20] are for the lower tail only,
  [McA26] is polynomial, and the rarefaction results concern numbers far above the mean.
- **Abstract and introduction** claim nothing beyond the theorems. The restriction to two classes, the weaker speed for m ≥ 3 and the open case are stated.
- Author line, metadata and acknowledgment sentence are as required; no other mention of tools, companies or addresses. All bibliography items are cited.

## 5. Programs (evidence only; no step of the paper depends on them)

| File in `code_audit2/` | Result |
|---|---|
| `check_constants.py` | constants of Lemma 4.3 (m ≤ 8, n up to 10⁹), 8.4, 9 and Step 4 of Lemma 4.1: 0 violations |
| `check_averaging.py` | Lemma 4.1: a proved lower bound for avg G for each set, over hostile sets (nested clusters at the threshold, trees, tight clusters), K ≤ 1800, m = 2, 3, 5: the quotient stays above 0.016 and levels off as K grows |
| `check_select.py` | Lemma 5.2: 0 violations, largest quotient 0.995; the one-variable step of Lemma 7.2: 185 cases, 0 violations. Its part (i) gives only an upper bound for the minimum in Lemma 4.1 |
| `check_density.py` | Proposition 5.1 against exact determinants for (1+\|x\|²)^{−3/2} and e^{−\|x\|²/2}, m = 2: the bounds hold |
| `check_localization.py` | (5.6) with the exact extremal functions, r ≤ 3, 2r² points on a line, in a cluster, at the edge: the constant stays between 0.2 and 3.4 and does not grow with r |
| `make_fixes.py`, `fixes.diff` | the replacements of Section 3 |
