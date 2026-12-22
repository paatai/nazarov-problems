Curated by Paata Ivanisvili

# Paper audit 1 — `paper/nodal-upper-tail-plane` (problem N095, part (a))

**Version audited:** `main.tex` md5 `c3f12f6ce2e4f12e5afb8dd24059ea0e`, `main.pdf` md5 `528bca4036f27b238d3ca97362158d62` (16:31 PT, 21 pages), unchanged at the end of the audit. The file named first in the task (md5 25cb60b0…) had been replaced before the audit began.
The auditor had not seen this work before. The hostile audits of the two target folders (and the first page of one blind reconstruction) were read for context; the proofs were judged from the paper alone. The file of the second paper auditor was not opened.

## 0. Verdict: **ACCEPT WITH FIXES** — 0 FATAL, 0 MAJOR, 7 MINOR

Every line of Sections 2–9 was re-derived. The assembled proof is complete and correct for both classes of fields, every level and every m ≥ 2. All thirteen new steps N1–N13 hold. No constant depends on R, on the number of balls, on the family of cells or on the configuration of points; no union bound costs more than its gain; independence is used only where it is proved (Lemma 8.3, one point). The seven issues concern credit, one bibliography entry, wording and style. None touches a statement or a proof. If none of them were applied, the paper would still be correct.

### Verdict for every numbered statement

| statement | verdict | remark |
|---|---|---|
| Theorem 1.1 | VALID | sum of Theorem 1.2 and Proposition 1.3, m = 2 |
| Theorem 1.2 | VALID | §8.4 |
| Proposition 1.3 | VALID | §8.5; no circularity (ν(ℓ) < ∞ from Theorem 7.3, ν(ℓ) > 0 from Proposition 1.4) |
| Proposition 1.4 | VALID | Section 9 |
| Theorem 1.5 | VALID | Theorem 7.3(ii) and (P2) |
| Theorem 1.6 | VALID | all fields of (A) and (B), every level |
| Lemma 2.1 | VALID | |
| Lemma 2.2 | VALID | |
| Lemma 2.3 (a), (b), (c) | VALID | |
| Lemma 2.4 | VALID | also for dim Π = 1 |
| §2.5: (2.5), Bézout–Milnor, (2.6) | VALID | sources compared |
| Lemma 3.1, (P1), (P2) | VALID | |
| Lemma 3.2 | VALID | also d = 0 |
| Lemma 3.3 | VALID | |
| Lemma 4.1 | VALID | a₀ depends only on m |
| Corollary 4.2 | VALID | |
| Lemma 4.3 (A), (B) | VALID | |
| Proposition 5.1 (A), (B) | VALID | |
| Lemma 5.2 | VALID | known (Balkema–Tijdeman), as the paper says |
| Lemma 6.1 | VALID | |
| Proposition 6.2 | VALID | |
| Lemma 7.1 (A), (B) | VALID | |
| Lemma 7.2 | VALID | |
| Theorem 7.3 (i), (ii) | VALID | |
| Lemma 8.1, measurability | VALID | wording: M5 |
| Lemma 8.2 | VALID | |
| Lemma 8.3 | VALID | |
| Remark 8.4 | VALID | |
| Section 10 | correct | the heuristic sentences are marked as such |

### Verdict for the steps that are new in the text

| step | verdict | what decides it |
|---|---|---|
| N1 growth without decay | **HOLDS** | (2.4): ϖ(Im z) ≠ 0 implies B(z, r₀) ⊂ D, because 2r₀ + r₀ ≤ 3τ/8 < τ/2 in (B). Operator norm: ≤ (2π)^m sup P with P(ξ) = p(ξ)∫e^{−2ξ·y}ϖ^♯(y)²dy, **independent of V**; trace = vol(V)∫P ≤ C\|U\|. In (A) ∫e^{−2ξ·y−ϰ\|y\|²}dy = Ce^{b\|ξ\|²/2} against p ≤ C₀e^{−b\|ξ\|²}; in (B) 6r₀ ≤ 3τ/4 < τ. The exchange of integrals in E\|⟨G,φ⟩\|² is absolutely convergent (bound \|V\|^{1/2}‖e_n‖_H(∫P)^{1/2}) |
| N2 series (2.2) | **HOLDS** | {φ : φ(−ξ) = conj φ(ξ)} is a real form of complex L², so (ê_n/√p) is a complex orthonormal basis; Σ\|e_n(z)\|² is locally bounded in D |
| N3 one property (H) | **HOLDS** | Step 2: η_t ≥ e^{−t/2} gives n_t ≥ η_tK ≥ e^{−t/2}K and n_t ≥ 2. Step 3: n′/K ≥ (n′−1)/(K−1). Step 4: p_* = 2m/(m+1), 1 + p_*ϑ = p_*, w_t ≤ 2w_{t+1}, factor 1 + A^ϑe^{1/2} ≤ 1 + 2A^ϑ, and ϑ < 1 closes the induction. Step 5 needs p_* > 1, i.e. m ≥ 2 |
| N4 peaks in case (B) | **HOLDS** | ρ/r₀ = 2^{−t}/16; (d+1)log(r₀/ρ) − log 4 ≥ ½(d+1)log(r₀/ρ); d+1 ≥ ¼n^{1/m} uses 4^{1/m} ≤ 2. The balls B°(x,ρ_t) may leave B(x_*,r); this is harmless, since Lemma 3.2 bounds all tall peaks in the ball. n ∈ {2,3} by Lemma 3.3 |
| N5 one density bound | **HOLDS** | (B): m+1 test functions per point, each with a square: exponent 2(m+1) per pair; pairs in different balls cost CΣk_i² because Σ_j e^{−α\|x_i−x_j\|} ≤ C for 1-separated centres. (A), general a: Gaussian factor e^{−\|w\|²/(2a)} after the weight; C₂ depends on a and m only, then L² ≥ 32aC₂; det(I+E) ≥ 2^{−Σn_i}, n_i ≤ (m+1)k_i |
| N6 core estimate | **HOLDS** | b₀/2 = 2(m+1) cancels the pair sum exactly, with the same l_{r_i}. Budget in units of Y_i: −1/2 + 1/16 (M_i) + 1/16 (C_Dk_i²) + 1/16 (positions) = −5/16 ≤ −1/4. **Sets I_u:** \|x_i − u\| ≤ A₂K_i^{1/(2m)} + √m ≤ CK_{i(u)}^{1/(2m)} and 1-separation give \|I_u\| ≤ CK_{i(u)}^{1/2}; with Y_i ≤ K_i^{2/m} ≤ K_i the whole group costs ≤ C″K_{i(u)}^{3/2}, against λ₁e^{2κ₀K_{i(u)}^{1/m}}/4; the constant enters as C′^{\|U\|−\|I\|} ≤ 1 |
| N7 (B) without separation | **HOLDS** | the 2^m n_B^m classes are never multiplied: some class carries ≥ x/P of the sum, and Lemma 7.2 is applied to it. The bound (7.2) is needed, and proved, for all subsets of a class |
| N8 Lemma U for all of (A), all levels | **HOLDS** | for m = 2 the exponent 2/m is 1, so Theorem 7.3(ii) factorizes; midpoints of one class 2L- (1-) separated, k_i = 1 ≤ 2r_i²; joint density ≤ Cⁿ; Hölder over P′ classes, P′ independent of I |
| N9 bulk | **HOLDS** | (ν+η)/(ν+2η) = 1 − 4q₁, so P(A) ≥ 1 − (1−4q₁) − 2q₁ = 2q₁. Independence of ∇F(x), D²F(x) from the evenness of p. The face counts enter only through min(b_j, M) ≤ b_j¹(g): they run at speed R^m. M_η does not depend on s |
| N10 lower tail | **HOLDS** | mean ≤ (ν−3η)s^m\|J\| + M\|J\|·P(first condition) gives P ≥ ηs^m/M = 2δ; bad tiles ≤ (δ²/2)/δ; δ ≤ 1/2 because M ≥ ηs^m |
| N11 lower bound | **HOLDS** | on ∂P_k: w ≤ −1/2 + (m−1/2)/(8m) ≤ −3/8; n_R ≥ (θ_m/4)(ω/2π)^m vol(RS) ≥ 4Λ vol(RS); frequencies of h_R within ε/R of ±ξ_i ∈ G_p, G_p open, symmetric, dense; ‖h_R‖² ≤ CR^m |
| N12 0 < ν(ℓ) < ∞ | **HOLDS** | E*N*(Q_u) ≤ ΣCe^{−cκ^{2/m}} < ∞; positivity at the end of Section 9: Proposition 1.4 with Λ = 1 and the supremum formula of Lemma 8.3 |
| N13 introduction | **HOLDS** | one credit is missing (M1) |

## 1. Issues (all MINOR) with exact replacement text

Every old text below occurs exactly once in `main.tex`. All replacements together are in `code_audit1/fixes.diff` (`patch -p1` inside the paper folder); the patched file (md5 e4e36a5de9189b57cee9f2ebe2f6f771) compiles in three passes without errors, warnings, overfull or underfull boxes, and has 21 pages.

- **M1 (credit, §1.1).** Sodin asks exactly this question in print: *"Question 7. Is it possible to extend the exponential concentration result to random functions that do not solve the Helmholtz equation? … The principal obstacle are small nodal domains"* (Lectures on random nodal portraits, §4.3; compared with the author's web version). The companion paper cites it, this one does not.
  Old: `For stationary fields the question reads: under which conditions on $F$ is it true that for every $\eps>0$`
  New: `Sodin asks the same question in \cite[Question~7]{Sod16}. For stationary fields it reads: under which conditions on $F$ is it true that for every $\eps>0$`
  and before `\bibitem[TCT24]{TCT24}` insert
  `\bibitem[Sod16]{Sod16}`
  `M.~Sodin, \emph{Lectures on random nodal portraits}, Proc. Sympos. Pure Math. \textbf{91}, Amer. Math. Soc., Providence, RI, 2016, 395--422; numbering of the version on the author's web page.`
- **M2 (bibliography, [TOS16]).** The volume and pages, which `STATUS.md` reports as not found, are on the publisher's page.
  Old: `IMA J. Numer. Anal., published online 2016, doi:10.1093/imanum/drw022; arXiv:1511.04530.`
  New: `IMA J. Numer. Anal. \textbf{37} (2017), no.~2, 861--904; arXiv:1511.04530.`
  and, to match the year, old `\bibitem[TOS16]{TOS16}`, new `\bibitem[TOS17]{TOS16}`.
- **M3 (abstract).** "the critical points enclosed by too many components" reads as "points that lie inside too many components", which is not what is meant.
  Old: `The proof selects, among the critical points enclosed by too many components, a few points at which`
  New: `If there are too many components, the proof selects, among the critical points that they enclose, a few points at which`
- **M4 (§2.1).** The sentence on ℕ separates "they" from "the letters C, c".
  Old: `they may change from line to line. We write $\N=\{1,2,\dots\}$. In Sections~\ref{sec:bulk} and~\ref{sec:lowerbound} they may also depend on $\eps$, $S$ and $\Lambda$, but never on $R$.`
  New: `they may change from line to line. In Sections~\ref{sec:bulk} and~\ref{sec:lowerbound} they may also depend on $\eps$, $S$ and $\Lambda$, but never on $R$. We write $\N=\{1,2,\dots\}$.`
- **M5 (proof of Lemma 8.1).** The disjointness of A_Γ and A_Γ′ uses that both flows belong to *one* vector field; V depends on Γ, so this should be said.
  Old: `By the same argument $A_\Gamma\cap A_{\Gamma'}=\varnothing$ if`
  New: `All these flows are restrictions of the flow of one vector field, $\nabla u/|\nabla u|^2$ on $\{\nabla u\ne0\}$. So, by the same argument, $A_\Gamma\cap A_{\Gamma'}=\varnothing$ if`
- **M6 (house style).** The rules ask for an unnumbered *subsection*. Old: `\section*{Acknowledgments}`. New: `\subsection*{Acknowledgments}`. The sentence itself is exactly the prescribed one and occurs once.
- **M7 (cosmetic).** The macro `\bnorm` is never used; delete the line `\newcommand{\bnorm}[1]{\bigl\lVert#1\bigr\rVert}`.

## 2. Line-by-line notes ("ok" = re-derived)

**§2.2.** Lemma 2.1: Re(1+z·z) ≥ (1−τ²)(1+|x|²) ok; the exponent t + |ξ|²/(4t) ≤ |ξ| + 1 on the chosen interval ok; b = 5 ok; sech: |cosh|² = sinh² + cos² ok; the transform of (1/4+|x|²)^{−(m+1)/2} is a multiple of e^{−|ξ|/2}, whose square is that of (1+|x|²)^{−(m+1)/2} ok. Lemma 2.2: e^{−ϰ|y|²} ≤ e^{ϰ}e^{−ϰ|y′|²/2} ok; ∇I = 0 by holomorphy ok.
**§2.3.** H is real, the representers have real covariances ok. (2.3): overlap 3^m twice ok. In (c) r₀ ≤ 1, so only the 3^m neighbours are met ok.
**§2.4.** (ii) volume ≥ cε^k against C(Kε)^{k+1}; (iii) ≥ cε^{k−1/2} against C(Kε)^k; both events lie in measurable ones; first ε → 0, then K → ∞ ok. Needed for faces of tiles: corners in ℤ^m, ok.
**§3.** Lemma 3.1: the nested case Γ′ ⊂ D_Γ is the one to watch; "Γ ∪ Ω_Γ ⊂ E_Γ′" is what makes Γ ↦ Ω_Γ injective and what Lemma 8.2 uses. ok. Lemma 3.2: ∂V_i lies in {σP = t} or on the sphere, so φ = 0 there; degrees ≤ d+1; two signs ok.
**§4.1.** (4.1): exchange of sums by symmetry of |x−y| < ρ_t, weights 1/n_t(x) by the covering; factor ½·(1/16) ok; at t = 0 all n₀ = K because ρ₀ > diam Y′. Average of l over unordered and ordered pairs agree ok.
**§4.2.** (A): λ ≥ 1 + t(log 4 − 1/(2m)); ρ² ≤ 4(d+1)/A₃ ≤ s²/4 because A₃ ≥ 32ϰ; log(A₃/(8eϰ)) ≥ 8 log 4 absorbs −log 4 since n^{1/m} ≥ 1; growth used at distance ≤ r + s ≤ (1+ϰ^{−1/2})K^{1/(2m)}, resp. ≤ r + 1 ok. All these chains were also run on a grid of 29100 parameter values (m ≤ 12, ϰ from 0.02 to 20): no violation, least ratio G/(needed) 1.63.
**§5.1.** Contour shift up to b/2 < b′; weight e^{−b|ξ|}/p is exactly (1.2) ok; |tanh| ≤ 1 on |Im| ≤ π/4 and αb/2 = π/4 ok: no loss in n. The vanishing at y_i is on a hyperplane, which is allowed. The width b of the test functions may exceed the width τ/2 of D; nothing compares them.
**§5.2.** ⟨·,·⟩₀ and (5.4) ok; 1+|w|/d ≤ (1+3r/d)max(1,|w|/(3r)) ok; 4k/(9r²) ≤ 8/9 ok, the only use of k ≤ 2r² in Step 1; Step 3: order n = 2|X′| ≤ 4r², |μ| ≤ r/a ok; shells (2n+3)^m ok.
**§6.** Lemma 6.1: only {Z_ε ≥ 1 for small ε} is used, so no measurability of the selected tuple is needed; the bound for fixed x holds for every ε ok. Proposition 6.2: hypotheses of Lemma 4.3 hold with K = K_i, M = M_i; strict inequality in V from k_i log 2; Step 3: min(a,b) ≤ √(ab) ok.
**§7.** (A): the smallest admissible radius √m works since Tm^m = T(√m)^{2m}; r_u is a function of κ_u because (v/3, v] contains exactly one element of R; selected centres are pairwise L(r_u+r_u′)-separated whatever C is; k_u ≤ 2r_u² ≤ 2(κ_u/T)^{1/m} ≤ θκ_u^{1/m} for T ≥ (2/θ)^m ok. ε₀(T) → 0 although c_T → 0, since c_TT^{2/m} ≥ c₇T^{1/m} ok. Theorem 7.3(ii): |C′| ≤ k ok.
**§8.** A closed cube u+[0,1]^m meets the closed 1-neighbourhoods of at most 2 tiles in each direction as soon as s ≥ 4 ok. (8.2): 4δM = ηs^m ok. Total ν+5η, then (8.1) ok. The set A depends on R, the lower bound 2q₁ (δ in §8.5) does not, so (2.5) applies for large R ok. The stability lemma is used in the right direction in both proofs (f → g for the upper tail, g → f for the lower tail) ok.
**§9.** ok, see N11. For S general only boundedness, openness, convexity and 0 ∈ S are used.

**Order of the constants (no circle):** r₀, ϰ, C_P, λ₁ → A₁, A₂, a₀(m) → C₂ → L → C_D → b₀, κ₀ → θ → K₀ → T₀, C₅, P → T(η) → M_η → s → M = s^mM_η → δ → μ → R₀.

## 3. Attempts to break the theorem

1. *Entropy of the selection in case (A).* Positions, radii and loads of the selected balls are paid by the factor (1+λε₀)^{|C|} of Lemma 7.2; since r_u is determined by κ_u, no extra choice is made. L does not depend on T, because at most 2r² points of a ball are used, however large the load is.
2. *Dependence on m ≥ 3.* The exponents that could fail are Y_i ≤ K_i, |W_i| ≤ CK_i^{1/2}, r_i^m ≤ K_i^{1/2}, 1/(2m) in the growth radius, ϑ = 2/m ≤ 1: all correct for every m ≥ 2. The face terms do not enter the slow part.
3. *Levels ℓ ≠ 0.* ℓ enters through K₀ (M_i ≥ 2|ℓ|), μ, 𝗍 and R₀ only; Lemma 2.4 is stated for f = F−ℓ; the density of F−ℓ is a translate.
4. *Clusters at tiny distances.* Pairs at distance e^{−S}: (H) at n = 2 forces G ≥ cS, the pair average is S/K². Nested chains with the critical profile: the ratio avg G/(K^{1/m} max(1, avg l)) levels off as the depth grows to 10⁵ for m = 2, 3, 6 (0.012, 0.015, 0.019) and keeps decaying for m = 1, where the lemma must fail (`checks.py`, T1, T1b). Extrema of T_D(x/s)T_D(y/s), T_D the Chebyshev polynomial, s down to 10^{−8}, and products of up to 8 such factors at different places and scales, with a lower bound for G, up to 841 points: (H) holds with a factor ≥ 27 (`peaks.py`).
5. *Singular configurations in the density bound.* (F, ∇F) on lines, geometric sequences, clusters of size 10^{−4}, close pairs, m = 2, 3: the bounds hold with room in (B), and in (A) for a = 0.1, 0.5, 4; for three balls of different radii det(I+E) → 1 from L = 4 (a = 0.5) and L = 8 (a = 4) on, so L must depend on a, as in the paper (T2, T3).
6. *Growth estimate for many cells.* Largest eigenvalue of the restricted covariance for |U| = 1, 4, 16, 48: 2.75, 3.46, 4.20, 4.51, below the bound (2π)^m sup P = 4.71; trace proportional to |U| (T5, one variable). Lemma 5.2: worst ratio 0.89 in 3000 random examples (T4).
7. *Slow decay.* In (B) β is only used through q̂ ∈ L^∞ and the shift of contours; in (A) no decay is used. The dangerous scenario (raising F by a constant on RS, which changes the density to ν(ℓ−t)) costs ≍ R^m because p is bounded: consistent with the theorem.
8. *Consistency.* Theorem 1.5 with κ_u constant is compatible with Proposition 1.4; the one-cell exponent κ^{2/m} is below the expected κ^{1+1/m}.

The numerics are evidence only; no verdict depends on them.

## 4. Citations

*Bibliographic data:* all journal entries were compared with Crossref or (for [Roz17], [TOS16]) with the publisher's page; correct, except M2.
*Statements compared at the source:* [NS16] Theorem 1 with (ρ1)–(ρ3) and the quotation in §1.6.3 (verbatim); [NS09] Theorem 1.1, Claim 4.2; [BDFZ20] Theorem 1.1, Remark 1.2 (both covariances) and the two quotations on p. 4 (verbatim); [Roz17] Theorem 1.3; [LP26] Theorems 1.6, 1.8; [RV19] Theorem 1.4 and the sentence "seems to require some control…" (§5, before the proof); [BMR20] Corollary 1.6; [McA26] Theorem 2.4, Corollary 2.5 (arm-decay hypothesis for m ≥ 3); [GS24] Theorem 1.2; [AL25] Theorem 1.10; [LP23] Theorem 1.2; [KS26] Theorem 4.1 and its proof (window times ∏(x−x_k)); [TOS16] (1.5); [Mil64] Lemma 1; [Bor75] Theorem 3.1 (closed unit ball, inner measure); [DL22], [Anc24], [GW11] (abstracts and methods); [Wal03] (the inequality of Balkema and Tijdeman, as printed in the paper); [Iva26a] Theorem 1.1, Propositions 1.2, 1.3, Problem 1.4, Lemma 3.1; [Iva26b] title and abstract. All are used within their hypotheses, and the numbering is right.
*[TCT24]* Theorem 1.1: seen as text; the m-th root is explicit on a poster of the authors ("P(ⁿ√#Z ≥ t) ≤ exp(−t/(Cn log²D))"), so the exponent 1/m is right.
*Not opened:* [BT73] (as the paper says) and [Lim88].
*Novelty:* six arXiv queries and one web search of today found no exponential bound for the upper tail for a stationary field with m ≥ 2 outside the eigenfunction case. This is a light check; the broad searches are those of the target audits, with the same result. The formulation "as far as we know" is appropriate.

## 5. Abstract, introduction, writing

The abstract and §§1.1–1.5 claim nothing beyond the theorems. "The order R² is exact" is covered by Proposition 1.4 for all fields and levels; "a positive answer to a problem posed in an earlier paper" is Theorem 1.6 for the Bargmann–Fock field at level 0. In §1.5 the sentence that a quantitative lower bound for the spectral density is used only in Section 5 is true for the proof of Theorem 1.2. All symbols are defined, all references and labels resolve, every bibliography item is cited, no repeated words, no overfull lines. Author line, PDF metadata and the acknowledgment sentence are as required; there is no other mention of tools, companies or addresses.

## 6. Files

`code_audit1/fixes.diff` (M1–M7), `code_audit1/checks.py` and `checks.out` (T1–T6, T1b), `code_audit1/peaks.py` and `peaks.out`. One core, `nice -n 10`. No git command that writes; nothing else in the repository was changed.
