# Second check: N079 (catalog/recheck)

Curated by Paata Ivanisvili.

This is an independent second check of the first-pass proposal in `catalog/recheck/C.md` (section "N079 (P090-Q1)"). The proposal is to move N079 from UNCLEAR to SOLVED (preprint) on the strength of A. Nishry and E. Paquette, arXiv:2403.19380. The check was done read-only on Dec 20, 2026. The preprint (PDF and TeX source of v2), the TeX source of the source paper (arXiv:1301.0529) and the TeX source of Nishry's thesis (arXiv:1310.7542) were downloaded to `/tmp` only. Below, **NNS** is the source paper (Nazarov–Nishry–Sodin) and **NP** is the preprint.

**Result: CONFIRMED SOLVED (preprint).** NP, Theorem 1.4, answers "yes" to the sheet's precise restatement for every sequence in the class it names, both endpoints β = ½ and β = 1 included. This is a complete answer under the reading "decaying regularly = critical-regular (NP, Definition 1.3)". The sheet should state that reading explicitly instead of "for instance" (see Verdict).

## Match

### What is asked
- **NNS, Question 1.4 (Section 1.3).** The non-random sequence {a_k} is "decaying regularly" and satisfies (1.1): Σ_{k≥0}|a_k|² < ∞ and Σ|a_k/√k| = ∞. The ξ_k are independent standard complex Gaussians. Does F(z) = Σ_{k≥0} ξ_k a_k z^k satisfy F(𝔻) = ℂ almost surely? The remark after the question says that, by Fernique's theorem, the second condition makes F almost surely unbounded.
- **The sheet's precise restatement.** a_k ≥ 0 is "a regularly decaying sequence, for instance a_k = k^{−1/2}(log(k+1))^{−β}ω(log(k+1)) with β ∈ [½,1] and ω slowly varying at infinity". It keeps the same two series conditions, the same ξ_k and the same question.

### What NP prove (re-read in the v2 TeX source)
- **Setting, eq. (1).** F(z) = Σ_{n≥1} ζ_n a_n z^n, where the ζ_n are i.i.d. and rotation invariant with E|ζ_n|² = 1, and (a_n) is non-random and nonnegative. A GAF (Gaussian analytic function) is the case of standard complex Gaussian ζ_n, with density π^{−1}e^{−|z|²}.
- **Definition 1.3.** A GAF is *critical-regular* if a_n = n^{−1/2}(log(n+1))^{−β}ω(log(n+1)) for n ≥ 1, where β ∈ [½,1] and ω is a nonnegative slowly varying function.
- **Theorem 1.4.** "Any unbounded, critical-regular GAF F satisfies F(𝔻) = ℂ almost surely."
- **Remark 1.5.** The theorem works under β ∈ [½,1], Σ_m m^{−2β}ω²(m) < ∞ and Σ_m m^{−β}ω(m) = ∞.
  - For β ∈ (½,1) both series conditions hold for every ω. The remark says "when β < 1 there is no restriction on ω", but at β = ½ the first condition is a real restriction.
  - If the first series diverges, then Σa_n² = ∞, and NNS, Theorem 1.3 already gives the conclusion in a stronger form.
- **No further hypotheses.** Nothing else appears anywhere in the paper: no monotonicity, smoothness or normalisation of ω, and nothing extra at β = ½ or β = 1.

### Hypothesis by hypothesis
1. **The coefficients ξ.** Both papers use i.i.d. standard complex Gaussians. Same setting.
2. **Complex a_k.** NNS allow complex a_k, while NP take a_n ≥ 0. By rotation invariance, (ξ_k a_k)_k and (ξ_k|a_k|)_k have the same joint law, so the law of F(𝔻) does not change. The sheet already takes a_k ≥ 0.
3. **The term k = 0.** NNS sum from k = 0 and NP from n = 1. The extra term ξ_0 a_0 is a constant shift of F, and the property F(𝔻) = ℂ is invariant under shifts. The k = 0 term of the second series in (1.1) has to be read as absent.
4. **Conditions (1.1) against Remark 1.5.** For the class, the uniform convergence theorem for slowly varying functions gives, block by block:
   - Σ_{2^j≤n<2^{j+1}} a_n² ≍ j^{−2β}ω²(j), which is NP, eq. (3) with α = ½;
   - Σ_{2^j≤n<2^{j+1}} a_n/√n ≍ j^{−β}ω(j).
   
   Hence Σa_n² < ∞ ⇔ Σ m^{−2β}ω²(m) < ∞, and Σa_n/√n = ∞ ⇔ Σ m^{−β}ω(m) = ∞. So (1.1) is exactly Remark 1.5's pair of conditions. I redid this computation.
5. **Unboundedness.** Theorem 1.4 assumes F is unbounded; for the class this is automatic under (1.1).
   - NNS say so, citing Fernique.
   - NP (Section 1, just before Definition 1.3, citing Kahane's book, Chapters 7–8) say that for this class F is unbounded if and only if Σ_j s_j = ∞, that is, if and only if Σ m^{−β}ω(m) = ∞.
   - I checked this independently. For the class, the Dudley–Fernique entropy integral of the boundary process is comparable to ∫^∞ x^{−β}ω(x) dx, hence to Σa_n/√n.
6. **Range of β.** Both have β ∈ [½,1], endpoints included. Moreover, Definition 1.3 is not an arbitrary sub-family. If a_n = n^{−α}R(log n) with R regularly varying of index −β, then (1.1) forces α = ½ and β ∈ [½,1]; NP make the same point in Section 1. So Definition 1.3 is the entire critical regime of the family "n^{−α} times a regularly varying function of log n".
7. **Robustness.** The class is unchanged if log(n+1) is replaced by log n. Any sequence asymptotically equivalent to a member of the class is also in the class: absorb the ratio into ω.

So Theorem 1.4 applies to every sequence in the class the sheet names, and nothing inside that class is left over. Two concrete members:
- β = 1, ω ≡ 1, that is, a_n = 1/(√n log(n+1)). This is the standard borderline example of a Gaussian series that lies in every H^p with p < ∞ but is unbounded. It is handled by the β = 1 route (Proposition 6.2).
- β = ½, ω(x) = 1/log(e + x). It is handled by the β < 1 route.

### Proof check
I read Sections 1 and 3–6 of the TeX source: statements, hypotheses and the main estimates. Of Section 2, which proves the density theorem (Theorem 1.1) and is not needed here, I read only the statements.
- **Structure.** F is cut into blocks X_k = Σ_{2^{L(k−1)}≤n<2^{Lk}} ζ_n a_n z^n, whose standard deviations satisfy s_k ≍_L k^{−β}ω(k) (Lemma 4.4). On nested arcs of length about 2^{−Lk}, the blocks behave like the steps of a spatial branching random walk. The argument has three parts.
  - **Homing (Proposition 4.2, via Lemmas 3.1 and 4.4–4.10).** At each scale a greedy choice between two weakly correlated complex Gaussians steers F_{0,n} to within s_n^{1−γ} of a target u, while keeping the local Hölder constant small. The failure probability is exp(−c·min{L_{m,n}²/V_{m,n}, n^{γ/4}}).
  - **Covering (Proposition 5.4, via Lemmas 3.2, 3.3 and 5.1–5.3).** F is split into homing, spawning and covering parts. A second-moment argument over random angles in the arc, combined with Fuchs' covering lemma (Lemma 3.3), shows that F(𝔻) ⊃ 𝔻(u, k_h^{−1−2β−ε}) with conditional probability at least 1 − k_h^{−R}.
  - **Assembly (Section 6).**
    - If β < 1, or more generally if L_{1,n}²/log n → ∞: apply Proposition 4.2 with m = 0 at every point of an n^{−4}-net of 𝔻(u,1), then Proposition 5.4, then a union bound over the Cn⁸ net points.
    - If β = 1: Proposition 6.2 builds a multi-scale "homing net" along the scales m^j (this is where Lemma 4.6 is used), then Proposition 5.4 and a union bound finish the proof.
    - I checked that the exponents in the assembly are consistent. For example, 4s_n^{7/8} ≤ n^{−β+1/4}, and disks of radius n^{−3/2−2β} around an n^{−4}-net do cover 𝔻(u,1) for β ≤ 1.
- **Where the hypotheses are used.**
  - **Gaussianity.** It enters through Lemma 3.1 (choosing the better of two correlated complex normals) and Lemma 3.2 (a Gaussian supremum bound quoted from Buckley–Nishry–Peled–Sodin, 2018). It also enters through the Gaussian density bounds in Lemmas 5.1–5.2.
  - **Regularity.** NP write that "in fact in all parts" of the argument they use s_k ≍_L k^{−β}ω(k). They also say the within-block structure is used in Lemma 5.3, and that their branching heuristic "requires that within blocks … the coefficient sequence {a_n} is well distributed".
- **The endpoint β = ½.** Three places in the text are stated or correct only for β > ½:
  - Lemma 4.6 is stated only for β ∈ (½,1].
  - The first case of the estimate V_{j,n} ≍ j^{1−2β}ω²(j) (for j < an) is correct only for β > ½.
  - So is the displayed asymptotic Σ_c² ≍ k_h^{1−2β}ω²(k_h).
  
  At β = ½ the true values are larger. They are sums of k^{−1}ω²(k) over long ranges of k, which can be much larger than ω²(j); for ω(x) = 1/log x, for example, they can be larger by a factor of order log j. I traced how the proof handles this case and found no gap:
  - **Homing.** The case goes through the β < 1 route. In Lemma 4.7 it takes the branch β < 1 − γ/4, which uses only L_{j,n} ≳ n^{1−β}ω(n) and V_{j,n} ≤ V_{0,∞} < ∞, not Lemma 4.6. Any fixed a ∈ (0,1) works there.
  - **Covering.** In Section 5, Σ_c (with k_s = k_h + O(log k_h)) enters only through lower bounds and through Σ_c = O(1). The lower bounds are 2Δ, 2Δ_c ≤ Σ_c with Δ = k_h^{−1/4}, and the normalised correlation bounds (cor) and (rhocc'). Lower bounds only improve when Σ_c is larger.
  
  So β = ½ is covered. The exposition is imprecise there, but that does not affect the proof.
- **Slips (harmless).**
  - In Section 4, "|t_k| ≤ 2^{L(k−1)}" should be 2^{−L(k−1)}.
  - In Proposition 6.2(1), "ν_j ≲ 2^{2^{−j−1}}" should be 2^{−2^{j−1}}, as ε_j = c·2^{−2^{j−1}} in the proof shows.
  - The window 𝒲_k(θ,α) is defined by |e(θ) − e(ψ)| ≤ α·2^{−Lk}, where e(θ) = e^{2πiθ}. The covering step, however, samples θ from an arc of half-width 2^{−Lk}. Matching the two needs α ≥ 2π rather than the α = 1 used in Section 6. Proposition 4.2 allows any α ≥ 1, so this only changes a constant.
- **Source hygiene.** The v2 TeX source has no live `\todo` notes. The commented-out ones are drafting remarks, for example "Why not start at 0?" and "Keep the remark below?".
- **Limits of this check.** This is a careful reading, not a referee report. I did not redo every constant, in particular:
  - the decoupling estimates in Lemma 4.4;
  - the optional-stopping computations in Lemma 4.7;
  - the bounds on H_s and B in Lemma 5.3.

### What Theorem 1.4 does not cover
1. **Sequences outside Definition 1.3 that could still be called regular.** Example: a_k = k^{−1/2}(log k)^{−3/4}(2 + sin log log k) for k ≥ 3.
   - It is eventually decreasing and satisfies (1.1).
   - It is unbounded. Its coefficients dominate those of the critical-regular sequence k^{−1/2}(log k)^{−3/4}. Write the larger Gaussian series as the smaller one plus an independent Gaussian series; if the sum were bounded, so would be the difference, which has the same law, and hence the smaller series.
   - It stays within a factor 3 of a critical-regular sequence. But 2 + sin log x is not slowly varying, so the sequence is not critical-regular for any β and ω, and NP say nothing about it.
   
   The same applies to sequences with the right block variances but an uneven distribution inside blocks. NP's method plausibly extends to two-sided bounds s_k ≍ k^{−β}ω(k) plus some within-block regularity, but this is neither claimed nor proved.
2. **General sequences.** Kahane's dichotomy question for Gaussian Taylor series (Kahane 1992, Section 10) remains open.
3. **Other coefficient laws.** The Rademacher analogue (NP, Question 1.9) is open. For general rotation-invariant coefficients, only density of F(𝔻) is known (NP, Theorem 1.1).
4. **Finer questions posed by NP.**
   - Question 1.6: coverage inside a Stolz sector.
   - Question 1.8: fattened branching processes.
   - Question 1.10: a radius along which the image is dense.

### Is Definition 1.3 what NNS meant?
- **NNS.** NNS never define "decaying regularly". The lead-in contrasts it with series that have Hadamard gaps. Elsewhere, NNS blame "the irregular behaviour of a_k's" for an exceptional set of radii where d log σ_F(r)/d log r changes too fast; there, "irregular" refers to an erratic growth profile.
- **Nishry's thesis (arXiv:1310.7542).** It restates the problem in the same words, again without a definition. In another chapter it calls coefficients "very regular" when they obey an asymptotic formula, a_n = (Δ+o(1))^n e^{−(n/ρ) log n}. So in this circle of authors "regular" means "given by an asymptotic formula", which is what regular variation formalises.
- **NP.** Nishry is a co-author of both papers. NP quote Kahane's question, cite NNS Question 1.4 next to it, and present Theorem 1.4 as answering it "under sufficient regularity"; the abstract says "with sufficient regularity".
- **Conclusion.** Definition 1.3 is the natural precise reading, and within that reading nothing is left open. But the source does not pin the term down, so "exactly what NNS meant" cannot be verified. The first-pass report says the example class is "exactly as in Definition 1.3". That is true of the formula in the sheet, but it passes over the fact that the sheet offers the formula only as an example ("for instance").

## Provenance and reception
- **Authors.**
  - Alon Nishry (Tel Aviv University) is a co-author of NNS and of Question 1.4 itself. His 2013 thesis, *Topics in the Value Distribution of Random Analytic Functions*, contains this problem.
  - Elliot Paquette (McGill University) works in probability and random matrices.
  - Both are established researchers with refereed records. Their earlier joint paper is "Gaussian analytic functions of bounded mean oscillation", Analysis & PDE 16 (2023), 89–117.
- **Versions.** arXiv:2403.19380 has v1 (28 Mar 2024) and v2 (23 May 2024, comment "Updated to remove unused lemma and changed formatting"). There is no v3 (the abs page returns 404).
  - Listing: math.PR, cross-listed math.CV; MSC 60J85, 30D35, 30B20; 34 pages.
  - The arXiv HTML rendering shows the date "August 24, 2026" only because the source uses `\date{\today}`. A web-search summary misread this as an update.
- **Journal version: none found (Dec 20, 2026).**
  - The arXiv record has no journal reference and no DOI other than the arXiv one.
  - Crossref title and author queries find no journal version.
  - OpenAlex W4393335979 has only the arXiv location (submitted version).
  - zbMATH Open lists it as "Preprint, arXiv:2403.19380 [math.PR] (2024)".
  - Paquette's homepage, publications page and CV list it as a preprint.
  - Nishry's university research-output page, which lists publications through 2026, does not include it.
- **Public presentation.**
  - Nishry spoke on "The range of unbounded random analytic functions in the unit disk" at the CIRM conference "Shapes and shades of Analysis" on 2 May 2024. The abstract reads "…if in addition the coefficients are complex Gaussian with regular variances, then the image is the whole complex plane… Based on a joint work with Elliot Paquette".
  - Paquette spoke on "Kahane's coverage question and the image of Gaussian analytic function" at an Institut Mittag-Leffler workshop on 18 Oct 2024.
- **Citing works: 0.** The OpenAlex `cites:` filter gives 0, and a second public citation index also lists 0.
  - I screened the 20 works that cite NNS in OpenAlex. Their 2024–2026 topics are value distribution in the disk, prescribed growth, Blaschke-type conditions, natural boundaries, Kac polynomials and radial laws for random polynomials.
  - None of them cites NP or addresses coverage when Σa_k² < ∞.
  - The two 2024–2025 papers on random analytic functions in the disk whose reference lists I checked do not cite NP either.
- **Disputes, errata, comments.** None found in OpenAlex, arXiv, zbMATH Open or eight web searches.
- **AI assistance.** The paper contains no statement about AI assistance.
  - The acknowledgment thanks Fedor Nazarov "for hinting at the relation between GAFs and branching processes" and lists three grants: BSF 2018341, ISF 1903/18 and NSERC RGPIN-2020-04974.
  - The timeline (v1 in March 2024, talks in May and October 2024) and the content are those of an ordinary research paper by its two authors. Nothing suggests machine generation.
- **Policy.** An undisputed preprint by established human researchers counts as SOLVED (preprint) if the match holds, and the match holds (see Match above).

## Verdict
**CONFIRMED SOLVED (preprint).**

**Citation.** A. Nishry and E. Paquette, *The image of random analytic functions: coverage of the complex plane via branching processes*, arXiv:2403.19380v2 (23 May 2024; v1 28 Mar 2024), Definition 1.3, Theorem 1.4 and Remark 1.5. The proof is in Sections 3–6; the case β = 1 uses Proposition 6.2. Unrefereed.

**Paragraph for the sheet:**

> Nishry and Paquette [NP24, Theorem 1.4] prove that every unbounded critical-regular Gaussian analytic function satisfies F(𝔻) = ℂ almost surely. Here F(z) = Σ_{n≥1} ζ_n a_n z^n with ζ_n i.i.d. standard complex Gaussian, and a_n = n^{−1/2}(log(n+1))^{−β}ω(log(n+1)) with β ∈ [½,1] and ω slowly varying [NP24, Definition 1.3]. For this class, comparing dyadic blocks shows that the two conditions in (1.1) are exactly the conditions Σ_m m^{−2β}ω²(m) < ∞ and Σ_m m^{−β}ω(m) = ∞ of [NP24, Remark 1.5]. Divergence of Σa_k/√k makes F almost surely unbounded (Fernique's theorem, as recalled in the source; see also [NP24, Section 1]). Complex a_k and the term k = 0 change nothing, by rotation invariance and because a constant shift preserves F(𝔻) = ℂ. So the answer to Question 1.4 is yes for every sequence in the class, including both endpoints β = ½ and β = 1. The proof treats the dyadic blocks of F as an approximate spatial branching random walk. A "homing" process steers F towards any target along nested arcs, and a second-moment argument with Fuchs' covering lemma shows that F covers a small disk around every point of a fine net. The preprint is by established researchers (Nishry is a co-author of the source); it was presented publicly in 2024 and is undisputed. As of Dec 20, 2026 it has no journal version and no citing work.

**Caveats to keep on the sheet:**
1. The result is in an unrefereed preprint (arXiv v2, May 2024), with no journal version as of Dec 20, 2026.
2. "Decaying regularly" is not defined in the source. The answer is for the critical-regular class, in which √n·a_n is regularly varying in log n with index −β ∈ [−1, −½]. Regular-looking sequences outside this class are not covered, for example a_k = k^{−1/2}(log k)^{−3/4}(2 + sin log log k).
3. Several related questions remain open:
   - Kahane's dichotomy for general Gaussian Taylor series;
   - the Rademacher analogue (NP, Question 1.9);
   - NP's Questions 1.6, 1.8 and 1.10.
   
   For general rotation-invariant coefficients only density is known (NP, Theorem 1.1).
4. Optional, for the record: at β = ½, Lemma 4.6 and two displayed asymptotics in the paper are stated only for β > ½. The route the proof uses at β = ½ does not need them.

**Suggested edits** (for the coordinator; not made here, because this check writes only this file):
- In the precise restatement, replace "Let a_k ≥ 0 be a regularly decaying sequence, for instance a_k = …" with "We read 'decaying regularly' as: a_k = k^{−1/2}(log(k+1))^{−β}ω(log(k+1)) with β ∈ [½,1] and ω slowly varying [NP24, Definition 1.3]". Move regular sequences outside this class to "What remains".
- Set the literature status to SOLVED (preprint), citing NP24 (Definition 1.3, Theorem 1.4, Remark 1.5).
- For information: `catalog/papers/P090.md` paraphrases the class with ½ < β ≤ 1, whereas NP's Definition 1.3 has β ∈ [½,1].

**Alternative reading.** Suppose the coordinator prefers a broader reading of "decaying regularly", for instance any eventually monotone sequence, or any sequence comparable up to constants with a critical-regular one. Then the right status would be PARTIALLY SOLVED, with the example in caveat 2 as an uncovered case. I do not recommend this, because the source's own usage and NP's framing both point to the asymptotic-formula reading.

**Comparison with the first-pass report.** It has the same verdict and the same citation. This check adds four things:
- the check of the β = ½ endpoint;
- the point about the sheet's "for instance" wording;
- an explicit uncovered example;
- the two talks as evidence of reception.

## Searches done (Dec 20, 2026)
| # | Query or source | Tool | Hits / outcome |
|--:|---|---|---|
| 1 | abs page `2403.19380` (and `v3`) | arXiv | 200 (v3: 404). Versions v1 (28 Mar 2024) and v2 (23 May 2024) only; no journal reference |
| 2 | e-print `2403.19380v2` (TeX source) and PDF | arXiv | 200 each. Main file 2741 lines, 0 live `\todo`; PDF 34 pages |
| 3 | `id_list=2403.19380` | arXiv API | 429 (rate-limited); covered by item 1 |
| 4 | `au:Nishry AND au:Paquette` | arXiv API | 2 (this preprint; their 2020 BMO preprint) |
| 5 | `abs:"random analytic functions" AND abs:image` | arXiv API | 1 (this preprint) |
| 6 | `abs:Kahane AND abs:"Gaussian analytic"` | arXiv API | 0 |
| 7 | `abs:"random Taylor series" AND abs:plane` | arXiv API | 2 (this preprint; one pre-2024 item) |
| 8 | `abs:"random Taylor series"` | arXiv API | 9. Since 2024: this preprint, arXiv:2608.13709 (tent spaces; unrelated) and one unrelated sampling paper |
| 9 | `abs:"branching random walk" AND abs:"analytic function"` | arXiv API | 2. Since 2024: arXiv:2611.17236 (maxima of log-correlated fields; unrelated) |
| 10 | Rademacher "analytic function" image (abstracts) | arXiv site search (API rate-limited) | 0 |
| 11 | "Gaussian analytic function" unbounded; "Gaussian analytic functions" unbounded (abstracts) | arXiv site search | 0; 0 |
| 12 | coverage "random analytic functions"; Rademacher "random Taylor series" (abstracts) | arXiv site search | 1 (this preprint); 0 |
| 13 | NNS TeX source (arXiv:1301.0529v1) | arXiv e-print | "decaying regularly" 1, "regular behaviour" 1, "irregular behaviour" 1; no definition |
| 14 | Nishry's thesis TeX source (arXiv:1310.7542) | arXiv e-print | Same problem text, no definition; "very regular behaviour" means an asymptotic formula (in another chapter) |
| 15 | bibliographic query: title of the preprint | Crossref | 119,155 matches; top 8 irrelevant; no journal version |
| 16 | authors Nishry + Paquette | Crossref | 8,369 matches; the only joint item in the top 10 is Analysis & PDE 16 (2023) |
| 17 | title words, from 2024 | Crossref | 457,248 matches; top 10 irrelevant |
| 18 | title search | OpenAlex | W4393335979: arXiv only, submitted version, cited-by 0, updated 2026-11-30 |
| 19 | `cites:W4393335979` | OpenAlex | 0 |
| 20 | `cites:W1975783709` (NNS) | OpenAlex | 20, all screened; none except NP itself addresses coverage with Σa² < ∞, and none cites NP |
| 21 | `fulltext.search:"coverage of the complex plane via branching processes"` | OpenAlex | 1 (the preprint itself) |
| 22 | `fulltext.search:"random Taylor series"`, from 2024-06-01 | OpenAlex | 17, all screened (zeros, function spaces, other topics); none on the range |
| 23 | `title_and_abstract.search:"random Taylor series"`, from 2024-01-01 | OpenAlex | 3 (this preprint; two unrelated) |
| 24 | `fulltext.search:"critical-regular"`, from 2024-06-01 | OpenAlex | 232 (noise; top results unrelated) |
| 25 | `fulltext.search:Nishry Paquette Kahane` | OpenAlex | 4 (none cites the preprint) |
| 26 | `fulltext.search:"Gaussian analytic function" "dense image"` | OpenAlex | 0 |
| 27 | reference lists of two 2024–2025 papers on random analytic functions in the disk | Crossref; OpenAlex | 13 and 15 references; NP absent from both |
| 28 | citations of arXiv:2403.19380 | second public citation index | 0 (its metadata endpoint was rate-limited) |
| 29 | `ti:"image of random analytic functions"` | zbMATH Open API | 1: "Preprint, arXiv:2403.19380 [math.PR] (2024)". 3 other queries returned 502 |
| 30 | 8 web searches (see note below) | web search | 5, 5, 5, 7, 6, 5, 5 and 5 distinct links. No journal version, erratum, dispute or follow-up |
| 31 | author pages | web | Paquette's homepage, publications page and CV (200 each) say "preprint arXiv:2403.19380". Nishry's university research-output page (403 to scripted access; seen through search results) does not list it |
| 32 | talk pages | web | CIRM conference booklet (200): Nishry, 2 May 2024. Institut Mittag-Leffler workshop page (200): Paquette, 18 Oct 2024 |

Note on item 30. The eight web searches covered the preprint's title and authors, Kahane's coverage question, the preprint's publication status, Nishry's publication list, survey chapters, the Rademacher analogue, Kahane's problem for Gaussian Taylor series, and talks on the result. The results were:
- arXiv records of NP, NNS and Nishry's thesis;
- the authors' pages and the two talk pages;
- the NP paper on functions of bounded mean oscillation;
- a 1987 Annals of Probability paper on Kahane's problem when Σa² = ∞;
- an unrelated lecture-notes chapter on Gaussian zeros and eigenvalues;
- a machine-generated problem-aggregator page about a different problem (the Σa² = ∞ case).
