# Revisions — paper/dilation-transport

Reviser's report, 2026-12-07. Input: `AUDIT_paper_1.md` ("A1") and `AUDIT_paper_2.md` ("A2"), both PASS WITH MINOR
REVISIONS, no mathematical error. Revised version: `main.tex` md5 6f24414e…, `main.pdf` md5 a9f5bea7… (15 pp.).

**Line numbers.** Every edit stays inside an existing source line; `main.tex` has 642 lines before and after. So the old and
new line numbers coincide: "l. N" below is line N of both versions. (A1's "line 113" for O3 is the sentence on l. 114; l. 113
is blank.) The audit reports were not edited.

## Required changes

| Item | Lines (old = new) | Done |
|---|---|---|
| A1 R1 = A2 R1 | 422, 424 | applied |
| A1 R2 + A2 R2(a), (b), merged | 35, 93 | applied (one merged sentence at each place) |
| A2 R2(c) | 494 | applied |
| A1 R3 | 407 | applied, wording made precise (see below) |
| A1 R4 | 100, 415 | applied |
| A1 R5 | 399 | applied, with one precision (see below) |
| A1 R6 | 498 | applied |
| A1 R7 | 35, 98, 112, 399, 415 | applied, plus two small consequential edits (see below) |
| A2 R3 | 403 (and 112 for consistency) | applied |

- **A1 R1 = A2 R1 (ll. 422, 424).** `\begin{equation}…\end{equation}` → `\begin{equation*}…\end{equation*}` for the (H$_T$)
  display. After the rebuild the anchors are (H$_T$) → `AMS.1`, (7.1) → `equation.7.1`, (7.2) → `equation.7.2`; no equation
  number changed, and the duplicate-destination warning is gone from every pass (see Build).
- **A1 R2 + A2 R2(a), (b) (ll. 35, 93).** l. 35 (abstract), last sentence, now: "We also show that, for κ=0, the information
  used in Bobkov's transference-plan arguments, namely the δ-property along the segments of the plan together with
  log-concavity, does not imply the sharp inequality with μ(A_δ) replaced by the measure of the source set C of the plan, which
  is the form these arguments would need: for the exponential measure on a half-line and every δ∈(0,1) we construct sets
  A⊃C and plans that satisfy this information, while μ(A)<μ(C)^δ." l. 93 now ends: "…as condition (H_T) and show that for κ=0
  it does not imply the inequality μ(A) ≥ φ_{0,δ}(μ(C)), which is what this argument would need in order to give (1.4)
  (Theorem 1.3; other values of κ are open, Problem 9.3)." Check: Theorem 1.3 is for μ = eˣdx (κ = 0) only and gives (H_T)
  with μ(A) < μ(C)^δ = φ_{0,δ}(μ(C)); (1.4) itself holds for these sets (Theorem 1.1, §7.3(a)); §7.1 states that a sharp
  proof by the scheme needs (H_T) ⟹ μ(A) ≥ φ(μ(C)); Problem 9.3 asks for κ ≠ 0. "κ-concavity" became "log-concavity" in the
  abstract because the sentence is now restricted to κ = 0.
- **A2 R2(c) (l. 494).** "It shows that (H_T) and log-concavity do not imply (1.4)" → "… do not imply
  μ(A) ≥ φ_{0,δ}(μ(C))". The sentences at ll. 124, 429, 514 and Problem 9.2 (l. 598) are about what the scheme can give and
  were left, as A2 recommends.
- **A1 R3 (l. 407).** "This class is strictly larger than the class of κ-concave measures." → "For κ=1 this class coincides
  with the class of 1-concave measures with a supporting interval, because then (6.1) says that F and G=1−F are both concave,
  so that F is affine and μ is uniform on the bounded interval K; for κ=0 it is strictly larger than the class of log-concave
  measures with a supporting interval." Differences from A1's text: "with a supporting interval" (twice), because point
  masses are κ-concave for every κ but have no density, so they are not in the class; and the step "F is affine, μ uniform
  on the bounded interval K" is written out. Check: M_1 is the arithmetic mean, so (6.1) says that G and F are concave;
  F = 1−G is then also convex, hence affine; F maps K increasingly onto (0,1), so K is bounded and F(x) = (x−α)/(β−α).
  Conversely, a 1-concave measure with a supporting interval has a constant density (Borell's description, §1.1), hence is
  uniform on a bounded interval, and its F, G are affine. For κ = 0 every log-concave measure with a supporting interval
  satisfies (6.1) ((1.2) for the intervals of R3 below), and the example that follows in the remark is not log-concave.
  A1's optional add-on (the perturbation argument for every κ < 1): **declined**, it would be a new claim whose proof is not
  in the paper, and the correction does not need it.
- **A1 R4 (ll. 100, 415).** l. 100: "in dimension one every transport between atomless measures is a monotone rearrangement
  of the line, so a one-dimensional proof by transport is …" → "in dimension one the increasing transport map between two
  atomless measures is the monotone rearrangement, which is also the Knothe map and the Brenier map, so a one-dimensional
  proof by such maps is …" (A1's text). l. 415: "every transport map between atomless measures is the monotone
  rearrangement" → "the increasing transport map between two atomless measures is the monotone rearrangement". Check: the
  nondecreasing map pushing an atomless μ to ν is unique μ-a.e. (quantile argument); in dimension one the Knothe map is this
  map by definition, and a gradient of a convex function is a nondecreasing map, so the Brenier map is this map too (as
  already stated at l. 124 and l. 429 for μ_C → μ).
- **A1 R5 (l. 399, last sentence).** Now: "Apart from the closedness of Ã (Lemma 3.1(b)), only part of the δ-property is
  used: the one-sided conditions (P_a) and (S_b) at the endpoints of the gaps, for intervals contained in the closures of the
  gaps, and, in Lemma 3.1(c), the condition for the intervals [x−r,x+r], x∈Ã, which shows that Ã∖A is a null set." The prefix
  "Apart from the closedness of Ã (Lemma 3.1(b))" is the reviser's addition: the proof of Lemma 3.1(b) uses the δ-property of
  the points x_j ∈ Ã along arbitrary intervals containing them, so without it the sentence would still not be literally
  exact. Check: Lemma 3.1(c) uses |A∩[x−r,x+r]| ≥ 2(1−δ)r for x ∈ Ã; Lemma 3.2 uses [a,x], [x,b].
- **A1 R6 (l. 498).** First sentence of §7.3(c) now: "For a point x∈C with T(x)<x₀, the transport segment [T(x),x] contains
  the piece [x₀,x]⊂C⊂A, whose length log(1+(1−m)e^{−y}), y=x₀−T(x), is about log(2−m) when the segment reaches only slightly
  beyond x₀." Check: by Step 2, x − x₀ = log(1+(1−m)e^{−y}), which tends to log(2−m) as y ↓ 0.
- **A1 R7 (ll. 35, 98, 112, 399, 415).** l. 35: "forward to μ or to normalized restrictions of μ" → "forward to μ, to
  normalized restrictions of μ, or to the reflections of these measures under x↦−x". l. 98 ((MT)): "by means of monotone maps
  between ν_κ and μ, or between ν_κ and normalized restrictions of μ to subintervals" → "by means of the increasing maps from
  ν_κ to μ, to normalized restrictions of μ to subintervals, or to the reflections of these measures". l. 112: after "the
  increasing map T that pushes ν_κ forward to μ" added "(for a gap at the right end of K, to the reflection μ̌ of μ, and the
  set is reflected as well)". l. 399, item (c): "to μ, to μ_L or to μ_R" → "to μ, to its reflection μ̌, to μ_R or to the
  reflection μ̌_L of μ_L". l. 415: "or to a normalized restriction of μ" → "to a normalized restriction of μ, or to the
  reflection of one of these measures". Consequential edits: at l. 35 and l. 415, "is transported to μ by such a map" /
  "is transported to μ, on each side of each gap, by …" lost the words "to μ", since the map may go to a restriction or a
  reflection; at l. 112, "and the set is reflected as well". Check against the proof: left boundary gap: ν_κ → μ
  (Proposition 4.4, first part); right boundary gap: ν_κ → μ̌ (symmetric part); interior gap: ν_κ → μ_R for the right half and
  ν_κ → μ̌_L for the left half (Proposition 5.1 uses the symmetric part for μ_L).
- **A2 R3 (l. 403).** "for pairs of half-lines with a common endpoint at infinity" → "for pairs of intervals (x,β),(y,β) or
  (α,x),(α,y) that share an endpoint of K=(α,β)" (A2's text). Check: t(x,β)+(1−t)(y,β) = (tx+(1−t)y,β), whose μ-measure is
  G(tx+(1−t)y), and similarly for (α,·); this is exactly (6.1). Consistency: l. 112 had the same problem ("only through (1.2)
  for pairs of half-lines"); it now reads "for pairs of intervals that share an endpoint of K". Left unchanged: ll. 201, 203,
  214, 350, where the intervals are named explicitly ("half-lines (x,β)", "(α,x)"), ll. 67 and 114 (the half-lines of [BN, §6],
  named in Lemma 2.2(d)), and ll. 116, 438 (genuine half-lines).

## Optional suggestions

| Item | Lines (old = new) | Decision |
|---|---|---|
| A1 O1 | 496 | first part applied (= A2 O3); second part declined |
| A1 O2 | 511 | applied |
| A1 O3 | 114, 312 | applied |
| A1 O4 | 594 | applied |
| A1 O5 | 614, 638 | applied |
| A1 O6 | 100 | cross-reference applied; added claim declined |
| A1 O7 | (381) | declined |
| A1 O8 | `code/p7_check.py` l. 9 | applied |
| A2 O1 | 503, 505, 511 | applied (statement change, see "Changes that strengthen a statement") |
| A2 O2 | 549 | applied |
| A2 O3 | 496 | applied |
| A2 O4 | 490 | applied |
| A2 O5 | 503, 511 | applied |

- **A1 O1 / A2 O3 (l. 496).** "which are not transport segments of the plan" → "which in general are not transport segments
  of the plan" (for an interior gap (a,b) of Ã the plan sends a and b to z ∈ (a,b), and [a,z], [z,b] are transport segments
  among the anchored ones). A1's second part ("the gap endpoints form a countable, hence μ_Ã-null, set, so (H_T) says nothing
  about them") **declined**: (H_T) is an a.e. condition, but the plan is continuous at a gap endpoint a, and if a is a limit
  of a set of points of Ã of positive measure, passing to the limit in (H_T) gives |A∩[a,T(a)]| ≥ (1−δ)|T(a)−a|; so "says
  nothing about them" is not accurate in general.
- **A1 O2 (l. 511).** "McCann \cite{McC}" → "McCann \cite[Main Theorem]{McC}".
- **A1 O3 (l. 114, l. 312).** l. 114: "the one used in [NSV, Appendix] and [BN, (4.6)–(4.7)]" → "the one written out in
  [BN, (4.6)–(4.7)] (and implicit in [NSV, Appendix])". l. 312 (Remark 4.2(a)): "is how Nazarov, Sodin and Volberg
  [NSV, Appendix] and Bobkov and Nazarov [BN, (4.6)–(4.7)] treat the regular intervals, on which p is monotone;" → "is how
  Bobkov and Nazarov [BN, (4.6)–(4.7)] treat the regular intervals, on which p is monotone, and it is implicit in the
  treatment of these intervals by Nazarov, Sodin and Volberg [NSV, Appendix];". Checked against the sources: [NSV]
  (`data/pdf/P020_arxiv.txt`, ll. 867–872) only says that the one-sided condition "together with the fact that f is
  decreasing on (a, b), is enough to ensure the desired estimate"; [BN] (`data/pdf/P051_bobkov.txt`, ll. 424–449, pp. 64–65)
  writes the integration by parts out after (4.6)–(4.7).
- **A1 O4 (l. 594, Problem 9.1).** "such a proof must use" → "such a proof must, at least for κ=0, use".
- **A1 O5 (ll. 614, 638).** [Bob07]: added "paper no. 39" (journal PDF header: "Vol. 12 (2007), Paper no. 39, pages
  1072–1100"). [Tsu]: added "no. 1, 219–253" (Crossref and OpenAlex records of DOI 10.1515/agms-2020-0128: vol. 9, issue 1,
  pp. 219–253).
- **A1 O6 (l. 100).** Applied as a cross-reference: "(two maps for an interior gap; up to reflections they are the two
  restrictions of one increasing map from a two-sided model measure, see Remark 5.2(b))". "Up to reflections" because the
  left map of the proof, Ť_L (ν_κ → μ̌_L), is conjugate by x↦−x to the restriction ξ ↦ −Ť_L(−ξ) of Remark 5.2(b). The
  additional sentence "that map is concave on (0,c_κ) and convex on (−c_κ,0)" **declined**: a new statement that the paper
  does not need.
- **A1 O7 (Remark 5.2(c), l. 381).** **Declined**: it adds a new claim (uniqueness of the optimal split for κ < 1) to a
  remark that is not used in the proofs.
- **A1 O8 (`code/p7_check.py`, l. 9).** Docstring "condition (7.2) of the paper" → "condition (7.1) of the paper" (the
  grid-checked condition is \eqref{eq:Ncond} = (7.1), also after R1). Rerun with `taskset -c 0`: exit 0, output
  byte-identical to `code/p7_check_output.txt`.
- **A2 O1 (ll. 503, 505, 511).** Applied, with Ω instead of A2's L (L is the length parameter of Proposition 8.2): Ω is the
  open convex set on which λ is concentrated with a positive log-concave density q, and Ĉ = C×Ω, Â = A×Ω, T̂ is defined on
  (log m,0)×Ω, and the segment estimate is stated for z ∈ (log m,0)×Ω. Then Ĉ, Â ⊂ K×Ω and T̂ maps into K×Ω, so the
  corollary is literally an instance of (H_T), as used at ll. 429, 514 and in Problem 9.2. This changes the statement of
  Corollary 7.2; see "Changes that strengthen a statement" below.
- **A2 O2 (l. 549).** `\sup_{|s|\le L}` → `\sup_{0\le s\le L}` in the definition of ω(L) (only 0 ≤ s ≤ L is used in the
  Taylor remainder, and x′+s, s < 0, need not lie in U).
- **A2 O4 (l. 490).** "These numbers illustrate a proved statement and are not used in the proof." → "The numbers for the
  parameters of Theorem 1.3 illustrate a proved statement. For m=0.3 the properties established in Steps 2–6 still hold, but
  the lower bound of Step 6 no longer implies (7.2), so the inequality μ(A)<μ(C)^δ is then a numerical observation. None of
  these numbers is used in the proof." Check: Steps 2–6 are written for every m ∈ (0,½] and τ > 0; for δ = ½, m = 0.3,
  τ = 0.002 the Step 6 bound is m e^{−τ}(δ+ε_δ) ≈ 0.155157 < 1−(1−m)^δ ≈ 0.163340 (mpmath, 30 digits), so (7.2) is not
  implied.
- **A2 O5 (ll. 503, 511).** (i) The log-concave density q now comes with its source, in the statement: "[Bor75] (see
  [BN, Lemma 3.1])"; the proof says that μ̂ is concentrated on K×Ω with the positive log-concave density eˣq(y), hence
  log-concave by the same theorem. (ii) The Brenier step now uses Ψ(x) = ∫_{x₁}^x T for log m ≤ x ≤ 0 (the integral
  converges at log m), Ψ = +∞ on (−∞, log m), Ψ = Ψ(0) on (0,∞); Ψ is convex because T is increasing and T(0−) = 0, so
  Φ(x,y) = Ψ(x) + ½|y|² is convex on ℝⁿ with ∇Φ = T̂ on (log m,0)×Ω, and McCann's Main Theorem applies.

## Changes that strengthen a statement (both referees: please re-check)

1. **Corollary 7.2 (ll. 503, 505, 511; A2 O1 and O5).** The statement now (a) introduces Ω, (b) uses Ĉ = C×Ω, Â = A×Ω, T̂ on
   (log m,0)×Ω and the segment estimate for z ∈ (log m,0)×Ω (previously ℝ^{n−1} throughout), and (c) asserts in addition that
   the supporting convex set of μ̂ is K×Ω. Only (c) is a new assertion; (a) and (b) make the corollary an instance of (H_T).
   Points to check: Ω exists and is unique ([BN, Lemma 3.1] for κ = 0 on ℝ^{n−1}; an open convex set of full measure with
   positive density is the interior of the support); μ̂ is concentrated on the open convex set K×Ω with the positive
   log-concave density eˣq(y), so (c) and the log-concavity follow from the converse half of [BN, Lemma 3.1];
   μ̂_Ĉ = μ_C⊗λ because λ(Ω) = 1; μ̂(Â) = μ(A)λ(Ω) = μ(A); T(x) ≥ log(m/(1−m)) + log(x − log m) near log m, so T is
   integrable there; the Knothe and Brenier arguments are unchanged in substance.
2. For information (required change, not optional): Remark 6.2's new κ = 1 sentence (A1 R3) is a new statement replacing a
   false one; its proof is in the A1 R3 entry above.

No other change adds a claim; A1 R5's prefix, A1 O4 and A2 O4 make statements weaker or more precise.

## Build

- Three `pdflatex` passes in `paper/dilation-transport/` from a clean directory (pdfTeX 3.141592653-2.6-1.40.25, TeX Live
  2023), each exit 0. The third pass and the final `main.log` contain no warning of any kind: no LaTeX, package or pdfTeX
  warning, no undefined reference or citation, no over- or underfull box. The pdfTeX warning `destination with the same
  identifier (name{equation.7.1}) has been already used, duplicate ignored` appears in none of the three passes (with the old
  source it appears in every pass; reproduced in /tmp). As in any clean build, pass 1 reports the not-yet-defined citations
  and references and pass 2 reports "Label(s) may have changed"; both are gone in pass 3.
- `latexmk -c`: auxiliary files removed; the directory contains only `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`,
  the two audit reports, `code/` and `code_audit1/`.
- `pdfinfo`: Title unchanged; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; 15 pages. Author line on p. 1
  and the running heads: "Curated by Paata Ivanisvili". The acknowledgment line (l. 606) is unchanged character for
  character, and no other company or product names occur in `main.tex`.

## md5 sums

| File | old md5 | new md5 |
|---|---|---|
| `main.tex` | 6f24414e7b71a8e40f8cc98910e6951e | 1cb4b446291fb7ff155a27298c0f71fb |
| `main.pdf` | a9f5bea754e6f686de9204cd40b48072 | 2fae769811e112e16974f1b6c09cbb2c |
| `code/p7_check.py` | 3888340a050c2cbda984cb2b595a7459 | 34141ee7ff0ebd1397929d0877293715 |
| `code/p7_check_output.txt` | d2e4dc7728a5e6b1c1455cfdaaf879b1 | d2e4dc7728a5e6b1c1455cfdaaf879b1 (unchanged; rerun byte-identical) |

Pages: 15 → 15.

## Version 2, revision 1 (2026-12-09 07:19 PT, coordinator)
Merged the required fixes of `AUDIT_paper_1_v2.md` (R1–R6) and `AUDIT_paper_2_v2.md` (R1–R4), with their exact texts:
- Remark 8.12 (needlesK): audit 1 R1 (Tsuji's guiding function fixes the dilated set K∖A, not the core; Klartag via Tsuji's Remark 4.2); audit 2 R3 (introduce A ⊃ C Borel).
- 'Only information about A': abstract — audit 1 R2(a); §1.6 and the proof of Corollary R′ — audit 2 R1b, R1a (= audit 1 R2(b), (c), in audit 2's wording, naming Lemma core).
- Variable-time obstruction: abstract — audit 1 R3(a) (= audit 2 R4, with κ = 0 and locally bounded variation); §1.6 — audit 1 R3(b); Remark 8.5(c) — audit 1 R3(c).
- Whole-segment insufficiency only for κ = 0: audit 1 R4(a)–(c).
- Abstract: audit 1 R5 (half-line restriction or its reflection). §1.7: audit 1 R6 (Remark 8.8 among the illustrations).
- Problem highdim: audit 2 R2 (positive results under (I2) at every point for products, and under (H_T) at boundary points for K2's class).
No other change. Clean build, 24 pp.

## Version 3 (22 December 2026, PT): the case of dimension at least two

Input: version 2 (`main.tex` md5 001e140df6081f847c3ef6f132bc2916, 24 pp.); `targets/dilation-transport-2/` (`AUDIT.md`, `constructor_A.md` with errata, `audit_hostile_A.md`,
`blind_reconstruction_A.md`); sheet N105. Version 3: 31 pp. Not yet read by a paper auditor.

**New results**
- Theorem 1.5 (n ≥ 2: the density of A on all initial pieces of all transport segments does not imply the sharp inequality; Knothe map on the cube; Brenier map on the cube, on the disc, on a disc times a cube)
  and Corollary 1.6, with the new Section 9 (complete proofs, no other file needed).
- Proposition 9.6: hypothesis (b) of Proposition 8.10 (old K2) cannot be dropped, even if (I_T) is required at all points of C.
- These two results answer Problems 10.1 and 10.2 of version 2 in the negative. Since (I_T) implies (H_T), the second half of Problem 10.3 of version 2 (Knothe map of the uniform measure on a convex body in ℝⁿ) is
  answered too, for the cube, n ≥ 2 and κ ≤ 1/n; this is one sentence in Sections 1.5, 7.4 and Problem 11.3.

**Rewritten**
- Abstract; Section 1. New order: the question, the two conditions (H_T) and (I_T) for all n (Section 1.3; before: Sections 1.6 and 7.1), dimension one (Theorem 1.2, Corollary 1.3, Theorem 1.4), dimension at least two
  (Theorem 1.5, Corollary 1.6, what it does not say, idea of the proof), the second proof in dimension one (Theorem 1.7), further results, credits and novelty.
- The quotation from Bobkov–Nazarov is shortened to its second paragraph (verbatim); the invitation of Nazarov, Sodin and Volberg is no longer quoted.
- The paragraph on how the results were checked is removed from the paper (it is in `STATUS_v2.md`); "new as far as we know" is said once, in Section 1.8.
- Section 11 (open problems): new texts of all three problems.
- Acknowledgment: the sentence prescribed for new versions.

**Numbers**

| version 2 | version 3 |
|---|---|
| Theorem 1.2 (model transport) | Theorem 1.7 |
| Theorem 1.3 (whole segments do not suffice) | Theorem 1.4 |
| Theorem 1.4, Corollary 1.5 (one plan suffices) | Theorem 1.2, Corollary 1.3 |
| (1.5), (1.6) | (1.5), (1.7); (1.6) is now the implication (I_T) ⟹ μ(A) ≥ φ(μ(C)) |
| Sections 2–8 and everything in them | unchanged |
| Section 9 (further remarks), Propositions 9.1, 9.2, Corollary 9.3, Remark 9.4, (9.1) | Section 10, 10.1, 10.2, 10.3, 10.4, (10.1) |
| Section 10 (open problems), Problems 10.1–10.3 | Section 11, Problems 11.1–11.3 |

**Edits in the old Sections 2–9** (all proofs are unchanged; a line-by-line comparison of the two files shows only these differences)
- Section 7.1: shortened, because (H_T) is now defined in Section 1.3. Section 7.4, last sentences: "We have not tried to extend …" replaced by the new facts. Section 7.3(b): one cross-reference.
- Section 8, first paragraph: the notation Δ_{x,y} and the one-dimensional form of (I_T) moved here from Section 1. After Proposition 8.7: "in dimension one" added.
- Section 8.6: first sentence shortened; reference to Proposition 9.6 before Proposition 8.10.
- Remark 8.12: "both checks of the second pass carried them out" replaced by the reason why the approximation steps are not written out (the inequality is Theorem 1.1; the remark is not used); the last sentence adapted.
- References: [CGS] added (data checked in Crossref and arXiv); the others were compared with Crossref, no change.

**Code.** `p7_check.py`: "Theorem 1.3" → "Theorem 1.4" in the docstring and in one printed line; rerun. New: `h7_plane_check.py` with its output, a numerical illustration of Section 9 (the paper does not refer to it).

## Version 3, final (22 December 2026, 03:40 PT): fixes of the two paper audits

Input: `main.tex` md5 edcae6a4830b5f27ff35aaf742467f41 (31 pp.), `AUDIT_paper_3.md` (first auditor, called A here) and `AUDIT_paper_2_v3.md` (second auditor, called B). Both: ACCEPT WITH FIXES,
0 fatal, 0 major, 6 minor. Every proof of version 3 is unchanged. 32 pp.

**Findings of A**

| No. | Finding | Answer |
|---|---|---|
| 1 | Abstract: *gap* not defined; too long for arXiv | A's wording ("by increasing maps from an extremal measure"); 1918 characters after all changes (limit 1920) |
| 2 | Reference to Bobkov–Melbourne 2016 | added in Section 1.1. Checked in the source: the paragraph after their Theorem 1.3 says that all proofs reduce the inequality to dimension one by the localization theorem or its modifications |
| 3 | (9.5): N depends on δ | done |
| 4 | *cell* used without a definition (Section 9.4) | defined |
| 5 | "wave length" | "wavelength" |
| 6 | Problem 11.3 has a short answer | new Section 7.5 with Proposition 7.3 (see below); the problem and the reference to it in Section 7.4 are deleted |

**Findings of B**

| No. | Finding | Answer |
|---|---|---|
| F1 | Section 1.3 speaks of Borel sets C, Theorem 1.2 of relatively closed ones | Section 1.4 says after Theorem 1.2 that the hypothesis can be dropped, with a proof at the end of Section 8.2 (B's optional diff, see below); Section 1.3: "for all Borel sets C", "even for compact C" |
| F2 | Section 1.5 describes Proposition 8.10 inexactly | B's wording |
| F3 | Problem 11.1: "Two possibilities remain" is too exclusive | "This leaves at least the following two possibilities" |
| F4 | Section 8.6: segments "lie on lines" | "are parallel" |
| F5 | "The known proofs use localization" | "All proofs … that we know"; merged with A 2 in one sentence |
| F6 | A map for which (1.6) holds exists for n ≥ 2 (needles); say so | B's two sentences in Section 1.5 and Remark 8.12 |

**Optional changes that were made**
1. *Proposition 7.3 (answer to Problem 11.3): on the line the density of A on the whole transport segments never suffices.* Both auditors found an answer independently, with different constructions. The paper has A's version, because it is
   stronger: it holds for every value s of μ(C) and gives μ(A) < max{s, 1−δ}+ε, where B's version has μ(C) close to 1. B checked A's proof line by line: VALID (`SECOND_CHECK_problem_11_3.md`, 03:20 PT);
   the text printed is the one prepared there, `code_audit2_v3/problem_11_3_insert.py` (A's text with small corrections of wording).
   The writer of this version also checked the proof line by line and tested the construction with a program of his own in exact arithmetic. One remark is added to A's proof: at the largest point of C the image T(x) can be infinite.
   Adapted: abstract, Sections 1.4, 1.8, 7.1, 7.4, 8.4. Theorem 1.4 stays, because it needs one gap only.
2. *Theorem 1.2 for all Borel sets C* (`code_audit2_v3/optional_borel_C.diff`): one paragraph at the end of Section 8.2 and one sentence after Theorem 1.2. Proof by B; checked line by line by the writer of this version
   (continuity of T on K; density points; F_C−F has the derivative −p almost everywhere on K∖C; the three cases of the proof of Theorem 1.2 for the gaps of the closure).

**Optional changes that were not made**
1. `code_audit3/optional_2.diff` (Proposition 8.10: hypothesis (a) reduced to injectivity). A gives it low priority. It would change a proposition that has been checked four times in its present form, and Proposition 9.6 and Problem 11.2, which refer to (a).
2. A, Section 5(c) (one gap suffices for every κ < 1) and B's remark on products after his proposition: not needed, and checked by one reader only.
3. A, Section 5(d) (drop Theorem 1.4): not done, see above.

## Version 4 (22 December 2026, PT): Monge's map in every dimension

Input: version 3 (`main.tex` md5 2cc9a5ce357e019d58ff7f80274c8571, 32 pp.); `targets/dilation-needle-plan/` (`constructor_A.md` with errata, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md`). Version 4, draft of 07:30 PT (`main.tex` md5 612149d660355a602bbb15f22b837a21): 37 pp. The fixes of the two paper audits are listed in the next section.

**New results**
- Theorem 1.7 and Corollary 1.8 (new Section 1.6), with complete proofs in the new Section 11: for every κ-concave probability measure on ℝⁿ, κ ≤ 1, and every Borel set C the density of A on the initial pieces of the segments of Monge's map (cost |x−y|, monotone on transport rays) implies the sharp inequality. No smoothness, no moments, supports of every dimension.
- Proposition 11.5: uniqueness of the potential and of the map, without a moment condition.
- Remark 11.6: an example with equality; for Monge's map, too, the density on whole segments does not suffice (from Corollary 7.2). Remark 11.7: relation to localization, and credits.

**Changed**
- Abstract: the question is asked for three maps; the numbers of Theorem 1.5 and the clause on Proposition 9.6 are left out (length). A version line and a note on version 4 (end of Section 1.9).
- Section 1.1: Klartag states the sharp inequality on manifolds himself (memoir, Section 5.3, (2)); checked in the published version on the author's page, the passage is not in the arXiv version.
- Section 1.3: last sentence, and one sentence on the third map. Section 1.5: "Whether (1.4) has a proof by transference plans for n ≥ 2 remains open … it is a localization argument" is replaced by a reference to Theorem 1.7; what stays open is said in Section 1.6.
- Section 1.8: one clause. Section 1.9: a paragraph on Monge's map (credits of Section 5 of the hostile audit); Theorem 1.7(b) in the list of new results.
- Remark 8.12: before, the needle argument for smooth densities with a finite first moment and the discussion of Tsuji's work; now four sentences that refer to Section 11. The discussion is in Remark 11.7.
- Remark 10.4: refers to Section 11.
- Problem 12.1 (before: 11.1): asks for a proof without needles; part (a) unchanged; part (b): Theorem 1.7(b) without needles, and other maps.
- References: Amb, CFM, EG, FM, TW, Vil added (data from the sheet N105, where they were compared with Crossref; Vil, Theorem 1.14: checked in the text of the book). Kla: the note on the numbering names the published version for Section 5.3.

**Numbers**

| version 3 | version 4 |
|---|---|
| Theorem 1.7 (model transport) | Theorem 1.9 |
| Sections 1.6, 1.7, 1.8 | Sections 1.7, 1.8, 1.9 |
| Section 11, Problems 11.1, 11.2 | Section 12, Problems 12.1, 12.2 |
| everything else, also (1.1)–(1.8) and Sections 2–10 | unchanged |

All proofs of version 3 are unchanged.

## Version 4, final (22 December 2026, 07:55 PT): fixes of the two paper audits

Input: `main.tex` md5 612149d660355a602bbb15f22b837a21 (37 pp.), `AUDIT_v4_1.md` (first auditor, F1–F11) and `AUDIT_v4_2.md` (second auditor, nos. 1–9). Both: ACCEPT WITH FIXES, 0 fatal, 0 major, 11 and 9 minor. No theorem, no proof step and no number of a statement or formula has changed; Proposition 11.5(b) has a slightly weaker hypothesis (F2). 37 pp. The merger is the second auditor.

| No. | Finding | Answer |
|---|---|---|
| F1, 5 | Means with exponents above 1 are used but not defined; ∞-concave functions are constant only on relatively open sets | Section 1.1 defines M_κ for all κ in [−∞,∞]; Section 11.1: "on a relatively open convex set" |
| F2 | The map of Theorem 1.7 is monotone on a ray only outside a null set; Proposition 11.5(b) must allow this | done in Section 11.5, in Proposition 11.5(b), in the text after it, and in the last lines of its proof |
| F3 | Section 1.3 announces the result on Monge's map without saying that its proof is a localization argument | one sentence at the end of Section 1.3 |
| F4 | Section 1.3: "Two of them are classical" | "Two classical examples are the following" |
| F5, 3 | Remark 10.4: the map depends on C | "for every source set C they are the transport rays of one map from μ_C to μ, and this map satisfies the implication (1.6)" |
| F6, 2 | Remark 8.12: probability measures, disjoint segments | "κ-concave probability measures on pairwise disjoint segments" |
| F7 | Problem 12.1(b): "in this way" is unclear | "without such a decomposition" |
| F8, 7 | Remark 11.6: why the maps are Monge's maps | reference to Proposition 11.5 in (a) and in (b) |
| F9, 1 | Section 1.1: class CD(0,N); "in this way" is our understanding only | "Klartag states the sharp inequality also on weighted Riemannian manifolds of class CD(0,N) [§5.3, (2)]; see Remark 11.7(c)" |
| F10 | Lemma 11.2(c): λ_I(B) is defined almost everywhere only (so in Theorem 1.4 of the memoir); proof of Theorem 1.7 for μ(C) = 1: part (a) not mentioned | done |
| F11 | Section 1.5: "this information" is ambiguous | "the density on the initial pieces is sufficient" |
| 4 | Section 11: the exponents α, β are not the end points of K | said in the first paragraph |
| 6 | Proof of Lemma 11.4(b): "(a)" is ambiguous | "part (a)" |
| 8 | Remark 11.6(b), last sentence: reason missing | "So, by Corollary 7.2, for no n ≥ 2 …, already for κ = 0" |
| 9 | Section 1.9: Sudakov's work on the decomposition of measures along the segments | one clause and the reference [Sud] |

**Optional changes that were not made** (first auditor): deleting Remark 8.12; the new Remark 11.8 on weighted manifolds (`code_audit_v4_1/optional_manifolds.diff`), because it has one check only.

**Sheet N105:** the sentence on the paper names version 4; "up to null sets" is added to the sentence on monotone maps (F2).

## Version 5 (29 December 2026, PT): which segments suffice

Curated by Paata Ivanisvili. Input: version 4 (`main.tex` md5 ed7e60a7cc77145d660262e88ac3e284, 37 pp.) and `targets/dilation-needles-forced/` (`constructor_A.md` md5 8c08cbb1df79e2a5e71480e417b9ae20, `audit_hostile_A.md` md5 f27fafa1247b9d47555f24d6343e6258, `blind_reconstruction_A.md` md5 ca23b62ac03ec97e8589ef9e0642b060). Result: 49 pp., md5 in `STATUS.md`. Status: draft, paper audit of the new parts pending.

**New: Section 13** (pp. 37–48), after the open problems, so that all old numbers stay. Contents: `STATUS.md`. The proofs are complete, with the fixes F1–F6 of the hostile audit built in (table in `targets/dilation-needles-forced/AUDIT.md`).

**Changed places**

| Place | Before | Now |
|---|---|---|
| Abstract | "A proof without needles remains open." | the duality for closed families of segments, the forced needles in the strictly convex extremal cases, and: "This does not exclude a proof that never mentions needles; whether there is one for n ≥ 2 remains open." To keep the length below 1920 characters these clauses were shortened or left out: the words on smoothness and moments for Monge's map, the remark that one plan suffices in every dimension, the class of Knothe maps in the plane, the words "for any κ-concave measure with a density" |
| Section 1.6, end | last sentence: a proof without needles remains open | new paragraph "Which segments suffice?"; it says what Theorems 13.1 and 13.4 show, that they are about the information and not about proofs, and what stays open |
| Section 1.8 | – | one sentence on Section 13 |
| Section 1.9 | – | paragraph "Which segments suffice" (credits), three additions to the list of new results, note on version 5 |
| Problem 12.1 | – | three sentences: Section 13 does not answer the question; in (a) two sentences: the criterion of Theorem 13.1 and what it does not say |
| References | – | [AHKM], [AS], [Kel], [Tsu24]; opened on 29 December 2026 (data from Crossref, the publisher's page and arXiv) |
| Preamble | – | macros \cF, \cN; keywords; date |

**Unchanged:** all other text, all proofs and all numbers of version 4 (157 labels compared). The Acknowledgments sentence is the one of version 4.

**Where the text of Section 13 differs from the audited text**

1. Words: "superposition of needles" in place of "needle decomposition"; γ in place of π for plans, as in Section 11; "needle" is said to have a wider meaning here.
2. Theorem 13.1 is stated for every Borel probability measure (remark in Section 5 of the audit). The rounding step uses the sets of the blind reconstruction with a random shift; so neither random cubes nor a density are needed.
3. Theorem 13.4 is proved in the order of the blind reconstruction: (c), then (a), then (b). The direct proof of the necessity is Remark 13.15.
4. One formula for the three extremal pairs: μ({h ≤ λ}) = M_κ(u,1;1−λ), u = μ(C).
5. Corollary 1 of the target: the sentence "In particular, … needles which decompose μ" is left out; its content is in Section 13.4(a).
6. The example E1 is stated for a plan and not for a pair (μ,C): for every pair the plan of Monge's map is sufficient, and its needles do not cross. (F2 of the audit says "for some pairs they must"; "for some sufficient plans" is meant and proved.)

## Version 5, final (29 December 2026, 17:42 PT): fixes of the two paper audits

Curated by Paata Ivanisvili. Input: `main.tex` md5 cbb6b07102099aa45d44afae49049a4a (49 pp.), `AUDIT_v5_1.md` (first auditor, issues 1–9; "A") and `AUDIT_v5_2.md` (second auditor, issues 1–7; "B"). Both: ACCEPT WITH FIXES, 0 fatal, 0 major; A: 4 minor and 5 cosmetic, B: 4 minor and 3 cosmetic. No equation, no proof step and no number has changed. 49 pp., abstract 1917 characters. The merger is the first auditor. Exact texts: `code_audit_v5_1/fixes.diff`.

| Place | Audited draft | Final text | Nos. |
|---|---|---|---|
| Abstract | "true for Monge's map for the cost \|x−y\|"; "a proof that never mentions needles"; "In the strictly convex extremal cases" | "true for Monge's map, the optimal map for the cost \|x−y\| that is monotone on transport rays"; "a proof by transference plans that never mentions needles"; "In some strictly convex extremal cases"; seven shortenings without change of the content | B1, A1 = B2 |
| Section 1.6, end | "In the extremal pairs (μ,C) that are strictly convex, the needles are those of localization" | "three classes of strictly convex extremal pairs … (§13.3). There the needles are the parts outside C of the needles of localization" | A1 = B2, A2 = B3 |
| Problem 12.1 | "carry a superposition of needles, so for such a plan there is also a proof by needles; … the plan contains the needles" | "carry, up to closure, a superposition of needles whose cost is small enough"; the wider sense of "needle"; "the bound also follows by integration"; "the support of the plan contains the needles" | A3, B4, A1 |
| Section 13, title and first paragraph | "in the strictly convex extremal cases"; "has to carry a superposition of needles" | "in strictly convex extremal cases"; "… whose cost is small enough"; "For three classes of strictly convex cases of equality …" with a reference to 13.3 | A1 = B2, A3 |
| Section 13.1 | "for other families it does" | "for other families it can make a difference" | A6 |
| Section 13.3, title and text | "so they are the needles of the localization argument" | "Three classes of …"; the segments of 𝒩 are the parts of these needles outside C; new paragraph: the list is not complete, example c·e^{t−V(y)} | A2 = B3, A1 = B2 |
| after Theorem 13.4 | – | one sentence: why (1.4) is an equality for A₀ | A8 |
| Corollary 13.6 | K not introduced | "There are a closed convex set K ⊂ ℝⁿ, …" | A5 = B5 |
| Section 13.4(a) | "the density of A on the segments of a plan"; "So by Corollary 13.3 …" | "on the initial pieces of the segments"; the value; "Its existence is deduced from the bound"; "By Corollary 13.3 …" | A9, A3, B7 |
| Section 13.4(c) | "then the needles are not forced" | "then the needles need not be forced" | A4 |
| Remark 13.16 | "the equivalence of (i) and (ii) is true for closed families only" | "the implication from (i) to (ii) is in general false for families that are not closed" | A6 = B6 |
| Proof of Proposition 13.17 | – | two short sentences: V(x) ∈ K; C is the disjoint union of N₀, S₁, S₂, S₃ and F | A7 |
| Remark 13.19 | – | one half-sentence: 2ε < 1, and (v,λ) are coordinates on G | B(iv) |

**Optional changes that were not made:** B(i), B(ii), B(iii), A(O1), A(O2); the reasons are in `STATUS.md`.

**Sheet N105:** only the sentence on the paper audits.
