Curated by Paata Ivanisvili

# Priority check for dimension three: two manuscripts of 6 October 2026 (N157, N158, N159, N160, N219)

22 December 2026, 02:31–03:00 PT.

**Answer: no.** Neither manuscript proves an estimate without loss, the inequality Sph(p,3) for any p > 1, or any bound for cone multipliers. None of our three statements for d = 3 follows from them by known arguments. No status changes. Credit lines with the exact difference are on the five sheets.

**One correction came out of the check.** For d = 3 the manuscripts give a second source for the two inputs that we use for 4/3 ≤ p < 3/2. So the sentence "we do not know a proof that is independent of the manuscript of N158" (sheet N157, and our drafts for N159, N160, N219) was wrong for d = 3. It is corrected (Section 5). For d ≥ 4 the sheets now say that all proofs known to us use the method of that manuscript.

The third literature sweep came to the same answer independently (`sweep3_F.md`, Sections 2.4 and 3).

## 1. The two manuscripts

| | Manuscript 1 | Manuscript 2 |
|---|---|---|
| Title | *Critical local smoothing for the three-dimensional wave equation* | *Bochner–Riesz multipliers in three dimensions* |
| DOI | 10.83295/ty8r-9mmj | 10.83295/gxu2-2ny8 |
| Author | no named human author; automated generation disclosed | the same |
| Dates | dated 24 September 2026; public since 6 October 2026, 21:58 UTC; DOI registered 31 October 2026 | the same |
| Pages, versions | 165 pp., one version, not refereed | 114 pp., one version, not refereed |

Read: the full texts through the DOIs, compared with the PDF files of the release (the same main statements). For manuscript 1: the introduction, Sections 10 and 11 completely, and the list of all statements. For manuscript 2: the introduction, the main parts of Section 12, and the list of all statements. In both texts I looked at every passage with the words endpoint, lossless, critical, weak type, cone, radial. **Not checked:** the proofs (Sections 2–9 and 2–11). Nothing on our sheets rests on them.

## 2. What they state

**Manuscript 1.** U = e^{it√−Δ}, J = (1−Δ)^{1/2}.
- Theorem 1.1: for every ε > 0, ‖Uf‖_{L³(ℝ³×[1,2])} ≤ C_ε‖J^ε f‖_{L³(ℝ³)}. The introduction says: "At p = 3, the estimate holds with every positive Sobolev loss; the lossless estimate ε = 0 is not addressed."
- Proposition 10.1 (one frequency annulus |ξ| ~ 1/H): the constant is C_δ H^{−δ}, for every δ > 0.
- Corollary 10.6: ‖Uf‖_{L^p(ℝ³×[1,2])} ≤ C‖J^α f‖_p for 2 < p < ∞ and α > max{0, 1 − 3/p}. The inequality for α is strict.
- Theorem 9.1 (wave packets on the round cone): also with a power loss, which tends to 0 with a parameter η.
- Consequences: maximal half-wave operator for 3 ≤ p < ∞, s > 1 − 2/p (Corollary 10.7); maximal Bochner–Riesz means for 3 ≤ p < ∞, δ > 1 − 3/p (Theorem 11.1); Bochner–Riesz means for all p and δ > max{0, 3|1/p − 1/2| − 1/2} (Corollary 11.2); extension from the sphere, L^r → L^r for 3 < r < ∞; Kakeya maximal function on L³ with a loss h^{−ε}.
- Heo, Nazarov and Seeger are not cited. Cone multipliers occur only in the title of one reference, sums of spherical measures not at all.

**Manuscript 2.**
- Theorem 1.1: (1 − |ξ|²)₊^δ is a multiplier of L³(ℝ³) for every δ > 0.
- Corollary 12.4: the same on L^p(ℝ³), 1 ≤ p ≤ ∞, for δ > max{0, 3|1/p − 1/2| − 1/2}. "This assertion concerns the strict inequality."
- Theorem 12.1: an estimate for oscillatory integrals from L³(ℝ²) to L³(ℝ³) with a loss λ^ν, for every ν > 0.
- Nothing at the critical order, nothing of weak type, nothing on the wave equation or the cone.

## 3. The exact difference to our statements (d = 3)

| Problem | Our statement | In the manuscripts | Missing there |
|---|---|---|---|
| N219 | ‖Uf‖_{L^q(ℝ³×[1,2])} ≤ C‖f‖_{L^q_σ} with σ = 1 − 3/q, 3 < q < ∞ | σ + ε in place of σ, every ε > 0 | the endpoint; already for frequencies \|ξ\| ~ N the constant is C_δN^{σ+δ} and not CN^σ |
| N160 | Sph(p,3), 1 ≤ p < 3/2, with the weight r² | only the version with the weight r^{2+ε}, by duality from local smoothing | the inequality for one dyadic interval of radii with a constant that does not depend on the interval, and the sum over the intervals |
| N159(b) | weak type (p,p) of (1 − \|ξ\|²/τ²)₊^λ on ℝ⁴ at λ = 3/p − 2, 1 < p < 3/2 | nothing on cones; Theorem 1.1 implies the L^p bounds for λ > 3/p − 2, that is N159(a) | the critical order |
| N157 | all bounded radial m, 1 < p < 3/2 | the special case m = (1 − \|ξ\|²)₊^δ, δ > 3/p − 2 | general m |
| N158 | all d ≥ 2, σ + ε | the case d = 3, public 20 days before the manuscript on the sheet (6 and 26 October), with a different proof | d ≥ 4 |

*Why N160 needs the estimate without loss.* For d = 3 the Fourier transform of the surface measure σ_r is 2r sin(2πr|ξ|)/|ξ|. The dual of Sph(p,3) for coefficients supported in 2^k ≤ r ≤ 2^{k+1} is therefore, after rescaling, an estimate for sin(2πt|D|) on the frequencies |ξ| ~ 2^k with the constant C·2^{k(1−3/q)}, q = p′, with C independent of k. This is the endpoint of N219 on one frequency annulus. Proposition 10.1, interpolated with q = ∞, gives this only with an additional factor 2^{kδ}.

## 4. Known arguments do not bridge the gap

1. **Heo–Nazarov–Seeger (2011), Section 10.** Their Theorem 10.1 (endpoint) is deduced from Proposition 10.3 and Lemma 6.2. This is an inequality for one annulus |ξ| ~ 2^k that is uniform in k and has a gain 2^{−ℓε} for functions that are controlled on cubes of side 2^{ℓ−k}, 0 ≤ ℓ ≤ k. A loss 2^{kδ} cannot be absorbed by this gain, for example for ℓ = 0.
2. **Temur.** Theorem 1 of arXiv:2610.12681 (d = 3, from manuscript 1) and Theorem 1 of arXiv:2611.07085 (all d, from the manuscript of N158) have a loss R^ε or a power of log R. In the first paper, Remark 13 says that the argument "does not give the estimate with ε = 0".
3. **The manuscript of N158.** On one annulus at q = 3 it has the loss (log N)^{2/3}. Its Section 8 shows only that the estimate without loss is false for 2 < q ≤ 3.
4. **Removal of ε.** Tao (1998) deduces the weak type estimate at the critical order for ball multipliers from the bounds above the critical order; see also D. Beltran, J. Roos, A. Seeger, *A note on endpoint Bochner–Riesz estimates* (26 November 2026, web page of A. Seeger). We know no version for the cone or for local smoothing. In the method of Heo, Nazarov and Seeger one has at most CuR parameters at distance about R, and scalar products of relative size R^{−(d−1)/2}. The sum over R converges for d ≥ 4. For d = 3 it diverges logarithmically, and the L² estimate behind it is false (example in the draft of the sheet N160).
5. **The case d = 2 shows the same.** There both inputs with a loss have been theorems since 2020 (Guth, Wang, Zhang). Nevertheless Roos and Seeger wrote on 10 May 2026 that "no such endpoint bound is currently available in dimensions two and three". Beltran, Garrigós and Seeger (note of 20 December 2026) mention the manuscript of N158 and quote for general functions only d ≥ 4, p > 2 + 4/(d−3). For d = 2 the step from "with loss" to "without loss" is the main point of Lai's preprint of 19 December 2026. For d = 3 it is done in `targets/radial-multipliers-decoupling/blind_reconstruction_d3_B.md` (two further checks are running; not yet recorded).

## 5. What does follow for d = 3

- **N159(a)**, by the implication that is proved on the sheet N159 (it needs only local smoothing with a loss).
- **A second source for the inputs in the range 4/3 ≤ p < 3/2.** In `constructor_B.md`, Section 1, both are stated with an arbitrarily small power loss.
  - (LS)₃: ‖e^{2πit|D|}χ₀(D)g‖_{L³(ℝ³×[R,2R])} ≤ C_ε R^{1/3+ε}‖g‖₃. This is Proposition 10.1 of manuscript 1 after the dilation by R = 1/H.
  - (RS)₃: the reverse square function estimate for the cone in ℝ⁴ with sectors of angular width 1/D and thickness 1/D², loss D^ε. This is Theorem 1 of Temur's arXiv:2610.12681 with R = D² (fixed changes of the radial interval and fixed enlargements of the sectors are allowed there). It is deduced from Theorems 1.1 and 9.1 of manuscript 1 and a theorem of Di Plinio and Parissis.
  - Neither text uses the manuscript of N158. Neither was checked by this project. Our theorem still rests on the texts that were checked (manuscript of N158; arXiv:2611.07085). For p < 4/3 it needs refereed theorems only.
- **Bochner–Riesz in ℝ³ above the critical order** (both manuscripts), a special case of N157.

## 6. Search for work on N159(b), N160, N219 after 20 December 2026

Nothing found for d = 3.
- **arXiv:** all 204 papers in math.CA, math.AP, math.FA submitted from 20 December to 02:40 PT today (this contains the listing of 22 December), title and abstract; the 2,662 papers in five sections since 1 November; queries by words and by 17 authors. No new version of 2611.07085, 2610.12681, 2502.05973, 2511.11283 or 2611.30274.
- **Hexagon:** all 6,064 works in 16 sections, and the works posted until 02:36 PT; Lai's preprints 2612.04146 and 2612.04130 are still in version 2. 2612.02023 (D. Goel) has the cone multipliers above the critical order only.
- **DOI registry:** the prefix 10.83295 (734 records) and all prefixes by words. Records of 20 December: J. Chen, 10.5281/zenodo.25443653, 25443677, 25443721 (half-waves on sets of times; Bochner–Riesz means); D. Goel, 10.5281/zenodo.25444071 (reverse square function estimates for curved cones, with a power loss). None treats an endpoint of local smoothing or cone multipliers. Known since the first sweep, now cited on N158: X. Chen, 10.5281/zenodo.23965051 (4 November 2026, 63 pp.), critical local smoothing in all dimensions for more general homogeneous phases, with the loss (log N)^{(d−1)/d} or N^ε. It extends the construction of the manuscript of N158 without using its theorems; no estimate without loss.
- **Release collection of the two manuscripts:** the titles of all 787 texts, until 19 December. None on cone multipliers, radial multipliers or the endpoint of local smoothing.
- **Others:** the index of Z. He's public repository (12,384 titles); the web page of A. Seeger (newest file: the note of 20 December on radial functions, known); three web searches.

## 7. Changes

Repository:
- `problems/N157-*/problem.tex`, `.pdf`: credit for the special case; corrected sentence on independence; three references.
- `problems/N158-*/problem.tex`, `.pdf`: manuscript 1 as an older proof for d = 3 (head, previous results, consequences); X. Chen's extension of the method; the sentence on the range that was open is dated; four references.
- `problems/N159-*/problem.tex`, `.pdf`: manuscript 1 gives (a) but not (b) for d = 3; manuscript 2 is about ball multipliers; two references.
- `problems/N160-*/problem.tex`, `.pdf`: manuscript 1 gives the version with the weight r^{2+ε} and Sph(p,3) for no p > 1; one reference.
- `problems/N219-*/problem.tex`, `.pdf`: manuscript 1 has σ + ε, not σ; one reference.
- `catalog/recheck/check_d3_priority.md` (this file).

All five sheets: 0 overfull lines, 0 undefined references.

For the coordinator (already taken over at 02:54–02:56 PT): the index entry N158 (`our_status`, `status_refs`) and the log lines N157, N158, N159, N160, N219. The credit for N158 proposed in `sweep3_F.md`, Section 2.4, is done with this.

Drafts of the record for d = 3 (`/tmp/coord/drafts_d3/`): adapted to the new sheets and to Section 5; built, and the filing script tested again on a copy. Not filed.
