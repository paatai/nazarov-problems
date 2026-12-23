Curated by Paata Ivanisvili

# Paper audit 1: `paper/lattice-lebesgue-general`, draft 1 (N223)

- Audited file: `main.tex`, md5 `63446a9d789bf26a578b7b6128eb3eff` (the same at the end), 20 pages.
- 22 December 2026, 10:10 to 10:26 PT. The file of auditor 2 and the `blind_*` files of part 2 were not opened. I had no earlier part in N223.
- Read for comparison: STATUS, sheet N223, `AUDIT.md`, `audit_hostile_A.md`, `audit_hostile_A2.md`, the statements of `constructor_A2.md`. The proofs below were checked in the paper itself, line by line.
- `paper_addition_B.diff` (Section 7.1) is not part of this audit.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 10. All fixes are in `code_audit1/fixes.diff` (`patch -p1`, tested: 20 pages, no warnings).
Every proof in the paper is complete and correct as printed, up to one trivial slip (issue 1). The other fixes concern wording, one credit and links.

## 2. Which statements come from part 2 of the target

Part 2 (`constructor_A2.md`) has a hostile audit (VALID); its blind reconstruction is still running. **Until it is finished the following statements have no second complete check on record except this audit.** I found each proof complete and correct.

| Paper | Source | My check |
|---|---|---|
| Theorem 1.4(1), (2), Lemma 2.1(2), Remark 7.1 | P1, P2, Lemma 2 and the example to P2 | correct (slip in 2.1(2): issue 1) |
| Theorem 1.4(3), (4) | Theorem Y′ | correct |
| Proposition 5.1 in the averaged form (random ω) | Section 2.4 | correct. The case without averaging is part 1 |
| Theorem 1.5 and inequality (1.4) | Theorem M, (3.1), (3.2) | correct |
| Proposition 1.6; second necessary condition in Section 9 | Proposition J(a), (b) | correct |
| Proposition 9.1 and the example after it | Lemma S | correct |
| Proposition 8.1 (connected set) | `audit_hostile_A2.md`, Section 6 (written by that auditor) | correct; this is its first independent check |

In the text this concerns Sections 1.4 to 1.6, 7, 8 and 9, the last two paragraphs of 1.7, the credits in 1.8, and in the abstract everything from "For every bounded measurable set of positive area" on. If the reconstruction finds a gap, only these places are affected, and also Section 5.2, which uses Proposition 5.1 with an average over cosets.
Theorems 1.1, 1.2, 1.3, Corollary 3.2, Lemma 4.1, Proposition 4.2 and Lemma 6.1 come from part 1 (recorded; they agree with items (x), (xi) of the sheet).

## 3. Statements that had no check before (STATUS: "please check first")

| Statement | Verdict |
|---|---|
| Theorem 5.2 (arcs in arbitrary position) | proof complete and correct |
| Corollary 5.3 (cones; sections) | proof complete and correct |
| Corollary 5.4 (arbitrary changes in discs with finite sum of radii) | proof complete and correct |
| Proposition 5.5 (corners in arbitrary position) | proof complete and correct (issue 7: ε, s, L are not introduced) |
| Proposition 6.2 (cusps without (C2)) | proof complete and correct (issue 5: closed neighbourhood) |

- **5.2.** A = HO(I+F) with ‖F‖ ≤ 1/H ≤ 4/M, so T−T₀ = F T₀ and |T−T₀| ≤ (4/M)·2√2 < 12/M on [−2,2]². If k is not wrong but m is wrong for ω, then η−g(ξ) changes sign between T(m) and T₀(m); these m are at most C(1+Λ) in each column, and their number C(1+Λ)Mx is at most (C(1+Λ)/L′)M²xh, because h ≥ L′/M. The bands B(x/2,2h), B(2x,2h) are admissible in the hypothesis: x/2 ≥ N^{−1/2}, 2x ≤ s, 2h ≥ L/N, 2h ≤ (x/2)². Every k has exactly one pair (x₀,m), so the mean over x₀ costs only 1/|det A| ≤ (6/5)H^{−2}. The order ε → s, L → L′ → M₀ has no circle, and M₀ does not depend on b. ln M ≥ ½ln N gives 2.5·10⁻⁴.
- **5.3(1).** The sets F_n are closed because the open cones depend continuously on p. (5.8) holds for both signs of η−g(ξ), with c = c(κ). The discs of radius 1/(2N) lie in {x/9 ≤ ξ′ ≤ 9x, |η′−g(ξ′)| ≤ 2h}; those with |η−g(ξ)| ≥ 1/(cN) avoid F* × ℝ, and the others are at most (C/c)Nx ≤ (C/(cL))N²xh. **5.3(2).** The change of the basis at p₀ costs a factor C′ in h and 9/8 in x.
- **5.4.** Borel–Cantelli with 10rᵢ; arcsin(1/10) < 6°; the cone with κ = ½ has the half-angle 26.6° about the normal.
- **5.5.** |MT(m)−(m−q)| ≤ C′, so for |mᵢ−qᵢ| > 4L ln²N both points lie in the same quadrant with comparable coordinates. For the complement of the corner the sum over the whole square is 0 by oddness. The mean over x₀ gives one good x₀ for each b, with a bound that does not depend on b.
- **6.2.** The points of ∂D at distance ≤ ρ from a line have length ≤ C√ρ (tangent lines are the worst case). Kτ^{−A}δ^{1/2} = K√c₃. Bad points: CN^{2−ε} from short cusps and KN^{1/2}·CN from the others, ε = 1/(2A) ≤ ½. δ^{3/2} = c(ln N)^{−3A}.

## 4. The other proofs

| Place | Result |
|---|---|
| Theorem 1.1, Lemma 3.1 | correct; 16/ln²2 = 33.3 ≤ 34. The constant π^{−2} cannot be improved by this test function |
| Corollary 3.2 | recounted; correct |
| Lemma 2.1, Lemma 2.2 | correct, except issue 1 |
| Lemma 4.1 | derived again: 0.22² > 1/25; (0.999/π)ln(7/6)−13/2¹⁴ = 0.0482. All four ratios in the last step are ≥ 7/6 |
| Proposition 4.2 | correct. The open interval (8‖u‖/9, 8‖u‖/3) contains at most two powers of 2, so the overlap is ≤ 4 |
| Proposition 5.1 | correct. Number of pairs ≥ ¼(log₂M−C′)² for all parities; α ∈ [ρ,6ρ/5]; (5.6) in both cases; the trivial count is used only for 2^i ≥ 1/(8Λ²θ); Markov's inequality for each pair, without independence; 3/(3200 ln²2) = 1.95·10⁻³ |
| Lemma 6.1 | correct; (6.2) is uniform in δ ≤ ¼ because the amplitude in w has bounded derivatives. The ratio of the two sides of (6.2) is close to 2 numerically, as it should be |
| Theorem 1.3 | correct; N^{−4/2.1+1} → 0, at most one column for each cusp |
| Section 7 | correct. Order of choices in (1): K, ζ, δ, N |
| Theorem 1.5 | correct. B_{i+1} depends on θᵢ only, because the phase mM_{i+1}x₁ is linear; Step 4 needs M_{i+1} > sup\|∂₁θᵢ\|; sections: H_i(u,0) = 0, so τᵢ > 0 |
| Proposition 8.1 | correct. τᵢ has the period 1 because M₁,…,Mᵢ are integers; the horizontal segment lies in the interior because \|y+σ\| > \|u₀\| |
| Proposition 1.6, Section 9 | correct. m′+3 ≤ 4\|e\|N^{1−γ}; δ(ℤ²) = (16/3)² = 28.4; ϱ = K₀^{1/4} makes all four errors small |

Numerical tests (`code_audit1/tests.py`, no proof uses them): the integrals in Lemma 4.1 are 0.049 for quadrants, 0.162 to 0.194 for matched edges and 0.001 for κ = ⅓, 3; (6.2); the counting inequality in Lemma 2.1(2); the frame in Theorem 5.2.

## 5. Issues (all MINOR; exact texts in `fixes.diff`)

| No. | Place | Issue and fix |
|---|---|---|
| 1 | Lemma 2.1(2), proof | r+1 ≤ (m′+3)/2 is false for some m′ that are not integers, and the lemma is applied with such m′ (proofs of 1.4(1), (2), 1.6). Add: we may assume that m′ is an integer, otherwise replace it by ⌊m′⌋ |
| 2 | Preamble | pdfTeX reports a duplicate link target: (N) and (1.1) have the same name, so links to (1.1) lead to (N). Option `hypertexnames=false`. (STATUS says "no warnings") |
| 3 | Abstract | the disc with cusps has constants "that grow **at least** like a power of N"; no upper bound is proved |
| 4 | Abstract; Section 1.2, "In other words"; Corollary 5.3 | the paper proves the criterion for cones about the two normal directions, one inside and one outside. Say so. In the introduction the aperture may depend on the point, in the corollary κ is fixed: one sentence after its proof |
| 5 | Proposition 6.2(1) | "closed" neighbourhood; otherwise the closures of the cusps (1.2), which are removed in W₀, are not covered |
| 6 | Section 1.3, example | "every point of the arc": no arc was defined |
| 7 | Proposition 5.5, proof | introduce ε, s, L; assume s ≤ r₀ |
| 8 | Conventions | B(p,r) (disc) is never defined, and B(x,h) is a band. One sentence |
| 9 | Section 1.5 | credit: it was known that the lattice sum can exceed the integral of the Fourier transform by a term of the order ln²N (triangles with an irrational slope: Podkorytov; Nazarov–Podkorytov 1995; survey of Liflyand, Theorems 6.3, 6.3′; read there). Asked for in `audit_hostile_A2.md`, Section 5. New reference [NP] |
| 10 | Section 1.9 | "halo" is not defined; the sentence is rewritten |

## 6. Claims, credit, literature

- Abstract and introduction claim nothing beyond the theorems after fixes 3 and 4. The conjecture is called open everywhere. The novelty sentence has "as far as we know".
- *Beyond the sheet:* everything in Sections 2 and 3 of this report. The reasons are given in STATUS. The sheet needs an update after the reconstruction of part 2.
- *Companion paper, version 4:* Theorems 1.4, 1.5, 1.8, 1.10, 1.11 and Section 1.5 exist with these numbers and contain what is used.
- *Sources opened:* Liflyand 2006 (quotation on p. 38; Theorem 1.3, Section 4.2, Lemma 4.2); Hanson, Theorems 1.2, 1.3; Nazarov–Olevskii (final remark); Kislyakov–Perstneva (introduction: any set of finite positive measure, also in ℝⁿ). Bibliographic data compared with Crossref for Hanson, Kislyakov, Kislyakov–Perstneva, Lebedev, Liflyand–Ramm–Zaslavsky (1995), Nazarov–Olevskii, McGehee–Pigno–Smith, Travaglini, Yudin: correct. Not opened: Travaglini, p. 110 (cited as in the companion paper).
- *Search,* 10:20 PT (two web queries): no result on the conjecture for irregular sets, and none like Theorem 1.5.
- House style: author line, pdfauthor, acknowledgment sentence as required.

## 7. Remark (no change required)

Corollary 5.3(1) stays true for cones with other axes, if the two cones lie on different sides of Γ and their axes are not tangent to Γ: after a countable decomposition of E the axes are almost constant, and in (5.8) one replaces dist(ξ,F*) by dist(ξ−t(η−g(ξ)),F*), where t is the slope of the axis against the normal; since |t|h ≤ Cx², the count is the same. This is one check only and is not in the diff.

## 8. Files

`code_audit1/fixes.diff` (md5 `806bb8daff8d64117e1980cc7fefba5f`), `code_audit1/tests.py`, `tests.txt`.
