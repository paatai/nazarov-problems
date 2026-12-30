Curated by Paata Ivanisvili

# Paper audit 2 of `paper/dilation-averages` (N104), version 0.9

**Verdict: ACCEPT WITH FIXES.** I derived every step again and found all theorems, lemmas, propositions and remarks right as printed. Fatal 0, major 0, minor 3, cosmetic 4; the corrections concern credits, wording and two short explanations.
Text read: commit 1c98d6647, main.tex md5 243e125b6c987edb5a2ac256e0e0a284 (405 lines), main.pdf md5 1a73b7be51c014e8f8296416c9fd9955 (9 pages).
Started 30 December 2026, 06:54 AM PT; finished 30 December 2026, 07:15 AM PT. Rules: briefs/PAPER_AUDIT_BRIEF.md, OWN_VM_RULES.md. The report of the first auditor was not opened.

## 1. Verdict per item
VALID: right as printed; every step was derived again (Section 3).

| Item | Verdict |
|---|---|
| Theorem 1.1 (derivation of the sharp inequality), with measurability of A_δ | VALID |
| Theorem 1.2 = Theorem 4.1 for κ = 1/n (statement on K and C; localization, Brunn–Minkowski) | VALID |
| Theorem 4.1 (κ-concave measures, κ ≤ ½ or n = κ = 1) | VALID, given [FG] |
| Theorem 1.3 (a) (maps from large discs, error bound) | VALID, c₀ = 14 is enough |
| Theorem 1.3 (b) (limit R → ∞ for general m) | VALID |
| Theorem 1.4, Step 1 (minimax theorem, compactness of ℳ, minimum attained, \|m\| ≤ w(K)/δ) | VALID |
| Theorem 1.4, Step 2 (from functions to sets; one j for all segments and all θ), Lemma 2.2 | VALID |
| Lemma 2.1, Remark 2.3 (1)–(5), Remark 3.1 | VALID |
| Lemma 4.2 (one segment, all real κ ≤ 1, infinitely many gaps) | VALID (one word of explanation: correction 5) |
| Lemma 4.3 (compactness) | VALID; the credit covers only κ ≤ 0 (correction 2) |
| Example 4.4 (cone, equality) | VALID |
| Propositions 5.1, 5.3, Corollary 5.2, Section 6 | VALID (domain of (1.2): correction 6) |
| Quotation from [BN], p. 55 | exact |
| Section 1.4 (what (1.1) contributes) | correct, not overstated |
| Section 1.5 (literature) | incomplete: corrections 1, 3, 7 |
| Abstract | one word wrong: correction 4 |

Fatal 0, major 0, minor 3 (corrections 1, 2, 3), cosmetic 4 (corrections 4–7).

## 2. Corrections (Old/New)
No theorem and no proof is affected. Every old text occurs exactly once in main.tex. All corrections together were compiled on a copy: 10 pages (9 before), no error, no warning, all numbers unchanged, abstract 1280 characters.

**1 (minor; Section 1.5, lines 126 and 132; bibliography).** *An earlier paper on the same question is missing.* `paper/dilation-lifting` (final, N104) treats linear certificates for one gap on the line, has a weak duality for them (Proposition 7.1 there) and proves that for 0 < κ < 1 no certificate reaches the sharp bound (Theorem C). So (a) "New … are the use of duality for the operation A ↦ A_δ" is not right in this form; (b) a reader who knows that paper sees a contradiction to Theorem 1.2, and the paragraph "Earlier papers on the same question", which removes such doubts for [Obs] and [Seg], is silent. There is none: the certificates there are decompositions of w into positive measures, so each part is ≤ w. Here λ_m may exceed w, and in Lemma 4.2 it does on (δu₀,u₀], if ψ is not constant there; this is what makes the sharp bound possible.
Old (1a):
```latex
New, as far as we know, are the use of duality for the operation $A\mapsto A_\delta$ and the step from functions to sets, which has to respect the conditions on all segments at the same time.
```
New:
```latex
New, as far as we know, are Theorem~\ref{thm:dual} and the step from functions to sets, which has to respect the conditions on all segments at the same time. A weak duality for one gap on the line is in \cite[Section~7]{DL}.
```
Old (1b):
```latex
Its proof uses the definition of the core in order to find core points, the maps $T_R$ are not affine, and one needs a limit of infinitely many applications.
```
New:
```latex
Its proof uses the definition of the core in order to find core points, the maps $T_R$ are not affine, and one needs a limit of infinitely many applications. In \cite{DL} it is shown that averages of \eqref{eq:lc} over liftings give no more than \eqref{eq:lc}, and one gap on the line is studied with decompositions of $w$ into log-concave measures, a measure with a monotone density and a remainder. For $0<\kappa<1$ no such decomposition gives the sharp bound for the extremal measure \cite[Theorem~C]{DL}. This does not contradict Theorem~\ref{thm:pair}: the parts of a decomposition are at most $w$, while $\lambda_m$ in \eqref{eq:avg} may be larger than $w$ on a part of $K$. In the proof of Lemma~\ref{lem:needle} this can happen on $(\delta u_0,u_0]$.
```
Old (1c):
```latex
\bibitem[Fan]{Fan}
```
New:
```latex
\bibitem[DL]{DL} Curated by Paata Ivanisvili, \emph{Deriving dimensional dilation inequalities from the log-concave one: liftings, barriers and gap certificates}, companion preprint, 2026.

\bibitem[Fan]{Fan}
```

**2 (minor, credit; Lemma 4.3, line 289, and [Bor], line 381).** Theorem 2.2 of [Bor] is stated for s ∈ [−∞,0] (Definition 1.1 there). The volume needs κ = 1/n > 0. The printed proof is complete for all κ > −∞, so only the credit has to be made precise. ("as quoted in [FG]" can go: the original was compared.)
Old (2a):
```latex
\begin{lemma}[Borell \cite{Bor}]\label{lem:compact}
```
New:
```latex
\begin{lemma}[for $\kappa\le0$ Borell {\cite[Theorem~2.2]{Bor}}]\label{lem:compact}
```
Old (2b):
```latex
Ark. Mat. \textbf{12} (1974), 239--252; see Theorem~2.2, as quoted in \cite{FG}.
```
New:
```latex
Ark. Mat. \textbf{12} (1974), 239--252.
```

**3 (minor; Section 1.5, line 128).** [BN, Section 4] assumes "that μ is unimodal", with a positive continuous density; Proposition 5.1 there, too.
Old:
```latex
treat general densities on an interval, with one exceptional gap
```
New:
```latex
treat unimodal densities on an interval, with one exceptional gap
```

**4 (cosmetic; abstract, line 37).** By Remark 2.3 (4) the supremum need not be attained.
Old:
```latex
we show that the largest value of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem
```
New:
```latex
we show that the supremum of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem
```

**5 (cosmetic; proof of Lemma 4.2, line 276).** By the convention in Section 1.2 all measures in the paper are finite. For η this needs a reason: for κ < 0 a density that is unbounded at an end point would be ≥ const·u^{−1/|γ|} with γ = κ/(1−κ), |γ| < 1, and not integrable; for κ ≥ 0 boundedness is clear.
Old:
```latex
almost everywhere, with a measure $\eta$ on $(c,c']$. Hence
```
New:
```latex
almost everywhere, with a measure $\eta$ on $(c,c']$. (It is finite, because the density of a $\kappa$-concave measure on a segment is bounded.) Hence
```

**6 (cosmetic; Section 5, line 334).** (1.2) is stated in Section 1.1 only for compact K, but K′ is only convex.
Old:
```latex
$\mu'$ a log-concave probability measure on $K'$ and $\delta'\in(0,1)$. Let $D\subset K'$
```
New:
```latex
$\mu'$ a log-concave probability measure on $K'$ and $\delta'\in(0,1)$. (The set $K'$ need not be compact; \eqref{eq:lc} holds in this case, too \cite[Theorem~1.1]{BN}.) Let $D\subset K'$
```

**7 (cosmetic, credit; Section 1.5, line 128).** [BN, p. 56] itself names Payne and Weinberger as the origin of the method; so does [Seg].
Old:
```latex
The reduction to segments goes back to Lov\'asz and Simonovits \cite{LS} and Kannan, Lov\'asz and Simonovits \cite{KLS}.
```
New:
```latex
The reduction to segments originates in the bisection method of Payne and Weinberger (see \cite[p.~56]{BN}); as a localization lemma it is due to Lov\'asz and Simonovits \cite{LS} and Kannan, Lov\'asz and Simonovits \cite{KLS}.
```

## 3. Derivations
**Section 1.2.** (1.4): both halves of a segment through x have density ≤ δ if and only if all segments starting at x have it; for x = y it says x ∈ A. (1.6): correct.
**Lemma 2.1.** Continuity, infimum of continuous functions, λ-system over the closed sets: correct.
**Lemma 2.2.** |{|φ′| < a^{2/3}}| = a^{−1/3}; on a full period P: |P| ≤ a^{−2/3}, φ′ changes by ≤ 2a^{1/3}, ratio of the density between 1/(1+η) and 1+η; at most four incomplete periods. Sum a^{−1/3}+2a^{−1/3}+4a^{−2/3} ≤ 7a^{−1/3} for a ≥ 1: correct, also for λ = 0, 1.
**Theorem 1.4, Step 1.** 𝒢 is convex, ℳ is convex and weak* compact, L is affine in both variables and weak* continuous in m: the hypotheses of the minimax theorem hold (no topology is needed on 𝒢). Left side: Hahn set, F compact in H∖C, G open with closure disjoint from C: correct. Right side: g/r is admissible because r ≥ 1; bδ = w(K) ≥ v is used: correct. The minimum over ℳ exists (Λ_w is lower semicontinuous) and has |m| ≤ w(K)/δ.
**Theorem 1.4, Step 2.** For |x−y| ≤ d nothing is removed; otherwise a = j|x−y|² > jd². The error N·7a^{−1/3} and ω_N do not depend on J and θ, so one j serves all segments and all θ: correct. Fubini in θ: correct. The set j depends on g, ε, δ only, not on w.
**Remark 2.3** (1)–(5): correct ((4): equality for all h contradicts the density theorem).
**Theorem 1.3 (a).** For 4δq ≥ 1 trivial. Otherwise R > 16k²δ^{−2}, ℓ ≤ 0.36R. (3.1): correct. (i) tσ ≤ 3/2, sσ ≥ 3/(2δ): correct. (ii) τ(ϱ) is concave, layer-cake formula: correct. (iii) A connected set of directions that is not in one half-open arc contains an end point; |z−p| < t/δ ≤ ℓ; 3π(2+1/R)^{1/2} ≤ 17: correct. X ≤ 0.29, even X ≤ 1.2q; 1/(2R)+17q/(2π) ≤ 2.9q; so 1+14q is correct (c₀ = 14).
**Theorem 1.3 (b).** Compactness for η by upper semicontinuity; for x = y, δ_x(F_η) < δ+ε < 1 gives x ∈ Ã; weak convergence on the interior of F_η: correct.
**Lemma 4.2.** Gaps: ψ = ∫1_{(c,h)}dη, ν on the gap = ∫(h−c)μ_{[c,h]}dη; countably many gaps, total mass Y−Z. Before u₀: δu₀ψ(δu₀)+∫(ψ−ψ(δu₀))₊ = 1−N(δu₀). (δu₀,l] = δ(u₀,l]+(1−δ)(0,l]; Φ_κ concave with Φ_κ′(1) = δ, so Φ_κ(r)−δr is nondecreasing: correct, also u₀ = 0, κ < 0, κ = 1. (η is finite, because a κ-concave density on a segment is bounded; the text does not say it.)
**Lemma 4.3.** Portmanteau for open and closed neighbourhoods; ν(H_ε) → ν(H): correct.
**Theorem 4.1.** n = κ = 1: G concave on {G > 0}, 1−G(·−) concave: uniform measure: correct. κ ≤ ½: 𝒫 is compact (ν ↦ ν(C) is upper semicontinuous); Milman gives ext 𝒬 ⊂ 𝒫, and such points are extreme in conv 𝒫, which is what [FG] needs; in kind (2) ν(C) = z and the density is monotone: correct. Theorem 1.2 is the case κ = 1/n (n = 1: κ = 1).
**Example 4.4.** δ(1−s) = 1−u, u ≥ s; A = {|x| < u} is in 𝒜(C), because |x+t(y−x)| ≤ (1−t)s+t < u for t < 1−δ: correct.
**Theorem 1.1.** A∖A_δ is a projection of a Borel set, so measurable; |C| → |A_δ| by inner regularity; m = 0 is covered: correct.
**Propositions 5.1, 5.3, Corollary 5.2.** (a) β ≥ 0 from A = K; (b) i(z) is Borel, {z ∈ D¹ : T¹(z) ∉ A} ⊂ ∪T_i^{−1}(K∖A)∖M′; 5.3(a) is Theorem 4.1 with κ = 0, 5.3(b) is Theorem 1.4 for the image measure: correct.
**Section 6.** For ½ < κ < 1 the support has dimension ≤ 1: correct; existence of m by Theorem 1.4 and [BN]: correct.

## 4. Quotations, credits, abstract and introduction
| Source | How compared | Result |
|---|---|---|
| [BN], pp. 54–57 | published text on Bobkov's page | the quotation (p. 55) is exact, also "opposit"; definition of A_δ, (1.1), (1.3), Theorem 1.1 (κ-concave, Borel sets, δ ∈ [0,1]) agree |
| [BN], Sections 4, 5 | same | exceptional gap and decreasing rearrangement: right; but the densities are **unimodal**, not general (correction 3) |
| [Fra] | arXiv:0807.0080 | Theorem 1 (s ≤ 1, Borel sets), "simultaneously and independently" (his words), Section 4 (reduction with [FG], integration by parts, first gap by s-concavity, only monotonicity is used): right |
| [FG], Theorem 1 | not accessible; the form "maximum of a convex functional" is quoted in [Fra, Section 4], and as [FG, Theorem 2] in [Obs] | s ≤ ½, compact K, upper semicontinuous f, the two kinds of measures: agree with the use here |
| [Bor], Theorem 2.2 | scan of the paper | **only for s ∈ [−∞,0]** (Definition 1.1 there); the paper needs κ = 1/n > 0. The proof printed in the paper covers it (correction 2) |
| [Kne], [Fan] | not accessible; quoted as Theorem 4.2′ in M. Sion, Pacific J. Math. 8 (1958), 171–176 | compactness and semicontinuity are needed in one variable only: right |
| [NSV] | arXiv:math/0108212 | closed sets, log-concave measures on convex sets, remark on end points: right |
| [Obs], [Seg] | repository | described correctly; [Seg, Remark 6.1] is the insertion of a ball |
| [DL] (`paper/dilation-lifting`) | repository | **not cited** (correction 1) |

*Abstract and introduction.* Every sentence follows from the theorems, except "the largest value" (correction 4): by Remark 2.3 (4) the supremum need not be attained. Section 1.4 describes the role of (1.1) correctly, neither too much nor too little: (1.1) gives only (1.5), which is the definition averaged; the exponent comes from Theorem 1.2; Theorem 1.4 is about bounds, not about proofs. The remark of Bobkov and Nazarov is quoted verbatim, and the paper says that it is answered "only formally".

## 5. Numerical tests
Own programs with outputs in `n104_AUDIT_paper_2_code/`; evidence only.
1. `check_lemmas.py`. Lemma 2.2: exact lengths in 40,000 cases, a up to 3·10⁴; the largest error is 0.65a^{−1/3} (the lemma has 7). Lemma 4.2: the measure m of the proof for random monotone κ-concave densities and random C with up to six components, 13 values κ ∈ [−9,1], 1,500 cases each: Λ_ν(m) ≤ 1−Φ_κ(Z) always, up to the grid error (4·10^{−6}). (For Z = 0 and κ > 0 the inequality is false; the hypothesis w(C) > 0 is needed.)
2. `check_discs.py`. Section 3.1 with saturated random gap patterns, δ from 0.2 to 0.8, k ≤ 6, R > 16k²δ^{−2}, exact lengths: of 96,000 segments 50 violate the core condition, and all 50 start in Q_R. For z outside of Q_R the largest quotient is 1 up to rounding. |Q_R| ≤ 0.62·17qR.
3. `check_dual_plane.py`. K = [0,1]², 12 × 12 cells, seven sets C (square, strip, cross, frame, …), δ = 0.25 and 0.6: the value of the linear program equals Λ_w of the dual measure and is below the bound of Theorem 1.2 in all 14 cases; in the two equality cases the difference is 0.002 to 0.005. Step 2 of Theorem 1.4 in the disc, j up to 10⁵: μ_J(G) < δ on all tested segments, and w(G) agrees with (1−ε)∫g dw to 10^{−3}.

## 6. Sheet N104 and formal points
**Sheet** (md5 d462206818bb2a71d40f7278a4c56d8e). Theorems 1–4 there are Theorems 1.1, 1.2, 1.3, 1.4 of the paper, with the same hypotheses and the same proofs; the verbatim statement agrees with [BN], pp. 54–55; "What is answered, and what remains open" agrees with Sections 1.4 and 6 of the paper; item (v) describes `dilation-lifting` correctly. The sheet has no own proof of the compactness of the κ-concave measures and cites [Bor74] for it, also for κ > 0. So correction 2 is needed there (tested on a copy, 11 pages as before):

**S1 (necessary, line 236).** Old:
```latex
form a weak* compact set \cite{Bor74} and $\nu\mapsto\nu(C)$ is upper semicontinuous.
```
New:
```latex
form a weak* compact set (\cite{Bor74} for $\kappa\le0$; the proof is the same for $\kappa>0$, see Lemma~4.3 of the paper) and $\nu\mapsto\nu(C)$ is upper semicontinuous.
```

**S2 (necessary, line 336).** Old:
```latex
\textbf{12} (1974), 239--252, Theorem~2.2 (quoted here from \cite{FG04}).
```
New:
```latex
\textbf{12} (1974), 239--252, Theorem~2.2 (for $\kappa\le0$).
```

"draft, paper audit pending" (line 316) is right until the merger.

**Formal points.** Own build: 9 pages, no error, no warning, no overfull box; the text of the committed PDF is identical. 38 labels, none doubled, no undefined reference; 12 references, all cited; the data of [BN], [Bor], [Fan], [FG], [Fra], [KLS], [Kla], [LS] agree with Crossref. Author line, `pdfauthor` and acknowledgments sentence as prescribed; no other product or company name, no e-mail address. Not opened: [Kne], [Fan], [FG], [KLS], [LS], [Kla].

## 7. Optional improvements
O1 and O2 were compiled together with the corrections (10 pages, no warning).

**O1 (proof of Theorem 4.1, lines 305 and 310).** [FG, Theorem 2] says that a convex upper semicontinuous functional attains its maximum on 𝒫 at a measure of kind (1) or (2) (quoted in [Fra, Section 4] for s ≤ ½). Applied to ν ↦ ∫g dν it makes Choquet's theorem, Milman's theorem and Lemma 4.3 superfluous. I could not open [FG]; the number is that of [Obs, Theorem 2.1].
Old:
```latex
By Lemma~\ref{lem:compact} and because $\nu\mapsto\nu(C)$ is upper semicontinuous, $\cP$ is weak* compact. Let $\mathcal Q$ be its closed convex hull, a compact convex set in a metrizable topology. As $w\in\cP$, Choquet's theorem gives a probability measure $P$ on the set of the extreme points of $\mathcal Q$ with $w=\int\nu\,dP(\nu)$. By Milman's theorem the extreme points of $\mathcal Q$ belong to $\cP$; so they are extreme points of the convex hull of $\cP$. By the theorem of Fradelizi and Gu\'edon \cite[Theorem~1]{FG} each extreme point $\nu$ of the convex hull of $\cP$ is of one of the following two kinds.
```
New:
```latex
So $w\in\cP$. Let $g$ be admissible in \eqref{eq:psi}. The function $\nu\mapsto\int g\,d\nu$ is affine and weak* continuous. By the theorem of Fradelizi and Gu\'edon \cite[Theorem~2]{FG}, see also \cite[Section~4]{Fra}, its maximum on $\cP$ is attained at a measure $\nu$ of one of the following two kinds.
```
Old:
```latex
Let $g$ be admissible in \eqref{eq:psi}. In case (1) $\int g\,d\nu=0$, because $g=0$ on $C$. In case (2) the density is monotone, and Lemma~\ref{lem:needle} gives $\int g\,d\nu\le\Psi(\nu)\le1-\Phi_\kappa(z)$. We integrate over $P$ and get $\int g\,dw\le1-\Phi_\kappa(z)$ for every admissible $g$.
```
New:
```latex
In case (1) $\int g\,d\nu=0$, because $g=0$ on $C$. In case (2) the density is monotone, and Lemma~\ref{lem:needle} gives $\int g\,d\nu\le\Psi(\nu)\le1-\Phi_\kappa(z)$. So $\int g\,dw\le1-\Phi_\kappa(z)$ for every admissible $g$.
```

**O2 (Theorem 1.3 (a), line 107).** The proof gives the constant.
Old:
```latex
with an absolute constant $c_0$. \textup{(b)}
```
New:
```latex
with the constant $c_0=14$. \textup{(b)}
```

**O3 (no text).** The quotation in Section 1.1 is on p. 55 of [BN]; "p. 55" is more helpful than "Section 1".
