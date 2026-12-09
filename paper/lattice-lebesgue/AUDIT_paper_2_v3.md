# Paper audit 2, version 3 — `paper/lattice-lebesgue/` (problem N223)

- Auditor: paper auditor 2, independent. No other auditor's report was read (neither the version-2 paper audits nor any
  version-3 audit 1).
- Audited: `main.tex` md5 a15bf8b2e396774f8ffd46d288a494fd (1552 lines), `main.pdf` md5 80d49efdd36eeed161d5dbaab8719e0d
  (39 pp.), source commit f48b21e6 plus working tree. Both checksums re-verified at the end of the audit.
- Method: I read the new Section 11 and the changed parts of Sections 1, 10, 12 and 13 as a referee, and derived the key
  estimates before reading each proof. Only afterwards did I compare with `targets/lattice-lebesgue/AUDIT.md` ("Coordinator's
  verdict, third round"), `audit_hostile_B2.md`, `blind_reconstruction_B2.md` (Remarks 1.8–1.9 and the R2/R3 constants) and
  `STATUS.md` (version-3 table and flagged items 1–8). I used `constructor_B2.md` only through those documents.
- Statement numbers below are those of the compiled paper (checked against `main.aux` of my scratch build).

## Verdict: **PASS WITH FIXES**

I found no mathematical error. Theorems 11.6, 11.9, 11.15 and 11.17 hold as stated, with the stated constants, and so do
Lemmas 11.1, 11.2, 11.4, 11.5, 11.13 and 11.14, Corollaries 11.7, 11.10, 11.12 and 11.18, and Remarks 11.8 and 11.19. The
writer's own items are correct. All four scripts reproduce their stored outputs byte for byte, and the build is clean.

There is one required fix, a wording fix in three places. Three sentences about frames taken from a fixed finite subset of
GL₂(ℤ) omit the range of C. Corollary 11.12 only covers C ≥ 2, and the paper's own Remark 11.8(c) shows that for C = 1 the
single frame I suffices. So the sentence after Problem 13.2 is false as written for C = 1.

## Required fix

### R1. Fixed finite frame sets: state the range C ≥ 2

Problems 10.6 and 13.2 are posed "for each C ≥ 1", and the paper answers them value by value: Corollary 11.7 says "a
negative answer for every C ≥ 3/2", and Remark 11.8(b), (c) treats 1 < C < 3/2 and C = 1. The set R_N of Corollary 11.12
only satisfies Q_N ⊂ R_N ⊂ [−N, 2N]², so it settles the fixed-frame version only for C ≥ 2. For C = 1, Remark 11.8(c) gives
the conclusion of Problem 10.6 with U_{a,b} = I, θ_{a,b} = 0, K = 4 and c = 0.0089 for all large N. So with the fixed finite
set {I} the frames *can* be taken from a fixed finite set when C = 1, whatever A is. Edit (c) below is false as written;
edits (a) and (b) state the same claim without its range and should change with it. If the writer adopts O1, put "$C>1$"
in place of "$C\ge2$" in all three.

(a) §10.4 (p. 27), the paragraph after Problem 10.6. Old text (unique):

```
for example an irrationally rotated square (Corollary~\ref{cor:frames}).
```

New text:

```
for example an irrationally rotated square when $C\ge2$ (Corollary~\ref{cor:frames}).
```

(b) §11.4 (p. 32), the paragraph before Corollary 11.12. Old text (unique):

```
refutes this version when the frames are taken from a fixed finite set, already for sets with $\|R\|\le A\ln^2N$.
```

New text:

```
refutes this version for $C\ge2$ when the frames are taken from a fixed finite set, already for sets with $\|R\|\le A\ln^2N$ (Corollary~\ref{cor:frames}).
```

(c) §13 (p. 37), the paragraph after Problem 13.2. Old text (unique):

```
for large $A$ the frames cannot be taken from a fixed finite subset of $\GL_2(\Z)$.
```

New text:

```
for $C\ge2$ and large $A$ the frames cannot be taken from a fixed finite subset of $\GL_2(\Z)$.
```

Optionally, append before the final period: ` (for $C=1$ the frame $I$ suffices for large $N$, by Remark~\ref{rem:mlbform}(c))`.

## Optional suggestions

- **O1 (fixed frames for every C > 1).** Corollary 11.12 extends to every C > 1 with the same proof. Take α ∈ (0, π/4] with
  tan α ∉ ℚ and sin 2α ≤ 2(C − 1), and let the square P have centre (½, ½) and side cos α + sin α instead of 2. The corners
  of [0,1]² have |u·(x − p)| and |u^⊥·(x − p)| at most (cos α + sin α)/2, so [0,1]² ⊂ P and Q_N ⊂ R_N. The projections of P
  onto both axes are [−½ sin 2α, 1 + ½ sin 2α], so R_N ⊂ [−CN, CN]². The rest of the proof (Lemma 11.4(b), the polygon
  bound of [NP, §0, item 1)], Theorem 11.6 frame by frame) is unchanged. The fixed-frame statement would then have the same
  dividing line, C = 1 versus C > 1, as Remark 11.8.
- **O2 (novelty for m = 1).** For m = 1, Theorem 11.15 is a weaker form of Corollary 4.3: a convex K₁ with Q_N ⊂ ℤ² ∩ K₁
  contains [0, N−1]², hence a disc of radius (N−1)/2, so the known uniform Yudin bound applies with a better constant and
  no N₀. In Remark 11.20, old text (unique):
  `are new only in their uniformity: the convex sets and the cuts may depend on $N$ in an arbitrary way,`
  New text:
  `are new only in their uniformity (for $m=1$, Theorem~\ref{thm:convexunion} is a weaker form of Corollary~\ref{cor:yudin}): the convex sets and the cuts may depend on $N$ in an arbitrary way,`
- **O3 (Kolomoitsev–Liflyand).** This paper is not cited. Its data: Yu. Kolomoitsev and E. Liflyand, *Asymptotics of the
  Lebesgue constants for a d-dimensional simplex*, Proc. Amer. Math. Soc. **149** (2021), no. 7, 2911–2926,
  doi:10.1090/proc/15438 (arXiv:2004.12236, April 2020, hence "2020" in the hostile audit). It gives an asymptotic formula for
  anisotropically dilated simplices, a two-sided result that is uniform over a family of convex sets depending on the
  dilation parameters. It does not anticipate Theorem 11.15 for m ≥ 2, Theorem 11.17 or the answer to Problem 10.6, so leaving
  it out does not affect the novelty claims. It could be mentioned next to [KL] in §1.5 or Remark 11.20 as a uniform
  two-sided result for one convex family.
- **O4 (§12, first paragraph).** `code/pieces_check.py` is a module with an optional command-line mode, and it has no `.txt`
  file. Old text (unique):
  `The output of each script is in the file of the same name with the extension \texttt{.txt}.`
  New text:
  `The output of each of these four scripts is in the file of the same name with the extension \texttt{.txt}; \texttt{code/pieces\_check.py} is a module.`

## Findings by item

### 1. Theorem 11.6 (Problem 10.6 fails for Λ-doubly Lipschitz sets): VALID

Derived before reading the proof:

- **Reduction to one variable.** Freeze the column B = R_{v₁}. Summing over k₁ with (11.1), the windowed set ℤ × B has
  transform e(v₁t₁)ρ_{L₁}(t₁)G_B(t₂), so Π(ℤ × B) = ∫_{θ₁+S_a}ρ_{L₁} · ∫_{θ₂+S_b}|G_B|. The Lipschitz columns give
  δ(R △ (ℤ × B), v) ≤ 2Λ Σ_j β̂(j/L₁)²|j| / (L₁L₂) ≤ 28Λ L₁/L₂, by Lemma 9.5(d). My computation gives Σβ̂²|j| ≈ 8.99L², so
  the 14L² used there has room. This is at most c₀²/4 once L₂/L₁ ≥ 2^A with A = ⌈log₂(112Λ/c₀²)⌉, which is Lemma 11.2(a)
  together with Lemma 11.1.
- **Axis lemma.** If Π ≥ c₀, the first factor is positive, so θ₁ + S_a comes within 2^{−a−3} of 0. The second factor is at
  least c₀/2. Since G_B = D_B ∗ (e(v₂·)ρ_{L₂}) with ρ_{L₂} a probability density supported in ‖u‖ ≤ 1/(8L₂), we get
  |G_B(s)| ≤ (2(‖s‖ − 1/(8L₂)))^{−1}, hence d ≤ 2^{1−b}/c₀. So E_{a,b}(θ) ⊃ I × J, with |I| = 2^{−b−3} at the t₁-axis and
  J ⊂ Y_b of length 2^{−b−1}. This is Lemma 11.5, including the case d < 2^{−b−2}, where c₀ < 8 is used.
- **Count per scale.** For fixed b, the products I_a × J_a lie in Ω_b, of measure at most 2^{−2b−2}(1 + 4/c₀). Integrating the
  overlap bound over Ω_b gives |𝒜_b| ≤ 4K(1 + 4/c₀). The near-diagonal pairs number at most (2A − 1)n_N. The total is
  (2A − 1 + 8K(1 + 4/c₀))n_N, exactly as stated.
- **Corollary 11.7.** Γ ≥ 2A − 1 + 8K′(1 + 4/c₀); checked on a grid of (c, K), including c > 16/3 and K < 1. Also
  (N − 1)/√2 ≥ 64 if and only if N ≥ 92.
- **Hostile fixes M1, M2.** The proof uses neither the spatial centres nor pointwise overlap, so the result holds for
  arbitrary subsets of pairs with the overlap read almost everywhere, as the remark after the proof says.
- **Numerical sanity check** (`numeric_sanity.py`). On the diamond with N = 64, at 40 random (a, b, v, θ), the right side of
  Lemma 11.2(a) minus the piece is at least 0.883, and δ/(28L₁/L₂) is at most 0.572.

### 2. Theorem 11.9 and Corollary 11.10 (random halos): VALID

- **Far centres:** 2 · 6.485 · 8 = 103.76 ≤ 104. **Smooth part:** √(2 · 16 · 47/3) = 22.39 ≤ 22.4. **Constant part:** it
  vanishes on θ + D when 0 ∉ E_{a,b}(θ).
- **Concentration and union bound.** Hoeffding with s² = 14.23 L₁L₂ ln(4𝒩) bounds each event by 2(4𝒩)^{−1.00035} ≤ 1/(2𝒩).
  There are 𝒩 ≤ 2 log₂²N (5N+1)² M² events, so with probability at least ½ none of them occurs. For the shifted Bernstein
  step: after demodulation by n₀ = ⌊N/2⌋ the frequencies lie in (−3N/2, 3N/2), and 3πN/M ≤ ½ for M = ⌈6πN⌉, so
  ‖G‖_∞ ≤ 2 max over the grid. We have 4𝒩 ≤ N⁶ for N ≥ 2¹², with margin max(ln 4𝒩 − 6 ln N) = −0.494, and
  2√2 · √85.38 = 26.14 ≤ 26.2.
- **Norm.** Proposition 10.2 gives ‖F_φ‖₁ ≤ B_φ. The fourth moment satisfies E|F_ξ(t)|⁴ ≤ 3σ⁴ + σ² ≤ 4σ⁴, so Hölder gives
  E‖F_ξ‖₁ ≥ σ/2. The map X ↦ ‖F_ξ‖₁ is convex and 1-Lipschitz on [0,1]^n. By Ledoux, Corollary 4.10, the mean and the
  median differ by at most 4√π < 7.1, and P(‖F_ξ‖₁ ≤ σ/2 − 11.1) ≤ 4e^{−4} < 0.08. Both events hold with probability at
  least 1 − ½ − 0.08 > 0.4.
- **Norm of order N.** The lower bound is σ_φN/4. The upper bound ‖R‖ ≤ |R|^{1/2} ≤ 3N is trivial, so "norm of order N" in
  Remark 11.11(a) and §10.4 is right.
- **Corollary 11.10.** The case split at c/2 is correct, with (52.4/c)² = 2745.76 ≤ 2746, and so are the counts
  2n_N(log₂(2A_φ/c) + 1) and T²/2. The 4K bound in the almost-everywhere case is correct: the two intervals of S′_a are closed
  at the end nearer 0 and open at the other, so every box containing 0 contains one of the four quarter-squares
  ±[0, ε) × ±[0, ε). The containment R ⊂ [−2N, 2N]² means C = 2. N₀(φ) is not explicit (STATUS flag 8), which is acceptable.

### 3. Theorem 11.15 (unions of m convex sets): VALID with N₀ = (500m√C)^{4·3^{m+1}} and C₀²/(1728·9^m)

- **Lemma 11.13.** The inradius of the closure is at most ρ′. Steinhagen's planar inequality w ≤ 3r is the case n = 2 of his
  bound 2r(n+1)/√(n+2). Minkowski's theorem applies to the rectangle of area 4, and 2√(3ρ′D) + 1 ≤ 4√(ρ′D) + 1.
- **Width pigeonhole.** Each j has at most one bad level among m + 1, so some level k* is bad for no j, and F ∪ T is
  everything.
- **Thin pieces removed by one coset.** X ≥ 100 as soon as N ≥ 221. Then q ≤ 1.02mX ≤ 6.87m√C (Nρ′)^{1/2}, since
  4.08(2√2)^{1/2} = 6.862. Also q < N, because N^{3β/2} ≥ (500m√C)⁶. Lemma 6.1 (valid for every q > p) gives a coset avoiding
  the p lines, so the coset meets only fat sets.
- **Yudin fibre argument.** Take the fat set K′_{j*} with the smallest inf x₁. Lemma 11.14 is right: for n = 2 the proof of
  Lemma 4.2 uses the fibres only through |A_m| ≥ r_i and (2.2).
- **Threshold N₀ with 500.** Since 64 · 6.87 = 439.7 ≤ 500 and ρ_{k*}/(Nρ_{k*+1})^{1/2} = N^{3^{k*−1}β/2} (checked for all
  m ≤ 6), we get ρ*/64 ≥ N^{β/2}/(500m√C). Then ln(ρ*/64) ≥ (β/4) ln N, and (C₀²/12)(β²/16) = C₀²/(1728·9^m).
- This agrees with blind R2 and improves the constructor's 1344.

### 4. Theorem 11.17 (rectilinear sets): VALID with 0.00243 and s_m = (m−1)(27 + log₂(m−1))

- **Good scales.** log₂(M/ε) = 26 + log₂(m−1). Each gap spoils at most 27 + log₂(m−1) values of a, and there are at most
  p − 1 ≤ m − 1 gaps.
- **Comparison with a quadrant.** The corner is chosen with j minimal, then i minimal. Then R and S(v, (1,1)) agree on the
  2×2 block of effective intervals, and R △ S lies in two strips (at most 2^{−18}L_i points wide) and two far regions (at
  distance at least ML_i from v).
- **Constants.** δ ≤ (32/3)2^{−18} + 299.6 · 2^{−24} = 5.8548·10⁻⁵ < 5.86·10⁻⁵; √δ < 0.007655;
  (0.0174 − 0.00766)/4 = 0.002435 > 0.00243; 0.00243/(4 ln²2) = 0.001264; 0.00243/ln²2 = 0.005058.
- **No upper containment.** Theorem 9.4 (θ = 0, overlap at most 4 by Theorem 9.2) needs no containment of R, and none is
  used.
- **Hostile M8** is moot, because the comparison is literally with S(v, (1,1)).
- **Numerical sanity check.** I tested the inclusion of Step (2e) on 300 random rectilinear sets, with 0 failures.
- **Corollary 11.18.** 0.0174 − 0.00766 > 0.0097, and ¼ log₂²N = 0.5203 ln²N > 0.52 ln²N.

### 5. The writer's own items: VALID

- **Lemma 11.4(b).** ℓ is convex and u is concave, both piecewise linear with edge slopes, and ℓ = u at x± because there is
  no vertical edge. The extension with slopes ±Λ_P keeps ℓ > u outside [x₋, x₊]. The symmetric difference of ℤ∩[ℓ,u] and
  ℤ∩[ℓ′,u′] lies in two intervals of lengths |ℓ − ℓ′| and |u − u′|; I also checked the case of an empty column. Hence it has
  at most 2Λ_P|Δ| + 2 ≤ 2(Λ_P + 1)|Δ| points for Δ ≠ 0.
- **Corollary 11.7 for C ≥ 3/2.** [−(N−1)/2, 3(N−1)/2]² ⊂ [−CN, CN]². The Yudin bound uses the disc of radius (N−1)/√2 ≥ 64
  and Corollary 4.3.
- **Corollary 11.12** (the writer's proof). [0,1]² ⊂ P because |x − p| ≤ 1/√2 < 1, and P ⊂ B̄(p, √2) ⊂ [−1, 2]². UP is a
  parallelogram with no axis-parallel edge, since tan α ∉ ℚ. Lemma 11.4(b) and Theorem 11.6 then apply frame by frame; U^T
  preserves measure, so the overlap bound carries over. The upper bound is the polygon bound of [NP, §0, item 1)]. The proof
  is correct; only the range of C in the surrounding sentences needs R1.
- **The 4K count and the shifted Bernstein step:** see item 2.

### 6. Statements: VALID apart from R1

- The restricted form of Problem 10.6 (‖R‖ ≤ A ln²N, frames depending on R) is stated as open and sufficient in the
  abstract, §1.3, §1.4, §10.4 and Problem 13.2, and nowhere as refuted.
- The implication c(C) = min{A, c²/K} is right: either ‖R‖ > A ln²N, or summing the frame inequality (11.2) gives
  c² ln²N ≤ K‖R‖.
- Nothing claims that statements with one matched witness cannot prove (Q*₂).
- Remark 11.11(b) is labelled as a sketch and is not used.

### 7. Remark 11.8 (blind-only): keep as is

It is labelled "outside the audited results", and each part is correct:

- (a) is trivial.
- (b) With λ = 2(C − 1), c − H = −(C−1)(N−1) and c + H = C(N−1), so Q_N ⊂ R ⊂ [−CN, CN]², and R is (1 + 1/λ)-doubly
  Lipschitz.
- (c) (R △ S) ∩ B(v, N) lies on two lines. The proof of Corollary 9.7 with m = 2 and r = N gives δ < 7.2·10⁻⁵ (my values:
  16 · 2/(3 · 3·10⁵) = 3.56·10⁻⁵ for the inner part, and 302 · (4.9·10⁻³)³ = 3.55·10⁻⁵ for the outer part), and
  0.0174 − (7.2·10⁻⁵)^{1/2} = 0.008915 > 0.0089.

Nothing in the paper depends on Remark 11.8: Corollary 11.7 alone gives the negative answer. The remark matches the blind
reconstruction's Remarks 1.8 and 1.9. Part (c) is what makes edit R1(c) necessary.

### 8. Bibliography and novelty: VALID

- **New entries.** [AD09], [Ho63], [Le01], [St22] and [Ta95] match Crossref (DOI, volume, issue, pages, year).
- **Ash–De Carli §1.3**, checked on the AMS article page: "When p = 1, the expected lower bound estimate of γ logᵐ(1 + N) is
  valid, but the corresponding upper value is larger", for bounded B ⊂ ℝᵐ with nonempty interior. There is no proof or
  reference there, so the paper's description and "we do not use it" are accurate.
- **Ledoux, Corollary 4.10.** The form 4e^{−r²/4} for convex 1-Lipschitz functions of independent [0,1]-valued variables is
  confirmed by secondary sources: Benedetto et al. cite Ledoux's Corollary 4.10 for this statement, and N. Cook's notes
  based on the book state it. I did not see the book page itself.
- **Steinhagen:** the planar case w ≤ 3r is correct (see item 3).
- **Older citations.** Travaglini's Theorem 1 (attributed to Podkorytov), [NP, §0, item 1)] and [KL, Theorem 4.2] are used
  as in the version-2 text verified earlier.
- **Kolomoitsev–Liflyand:** not cited; see O3.
- **Novelty.** "New only in their uniformity" is accurate (see O2 for m = 1). The negative answer to Problem 10.6 is new,
  and the problem is the paper's own.

### 9. Scripts: reproduced

All four reruns are identical to the stored outputs (`cmp`):

| Script | Rerun time |
|---|---|
| `theta_check.py` | 6 s |
| `dyadic_pieces.py` | 1 min 58 s |
| `lemma_q.py` | 77 s |
| `example_o.py` | 2 min 31 s |

- Table 2, the diamond values for N = 128 and 256, and the axis-avoiding maxima (0.151, 0.184, 0.201 and 0.146, 0.088,
  0.168) match the outputs.
- The values for n = 10 and n = 20 differ by less than 0.001.
- The ratios in the "Reading" paragraph are correct: the diamond goes from 0.184 to 0.088, while the square drops 3% and the
  octagon 16%.
- The square's maximum at (3,3) is reported at v = (−1,−1). By the reflection k ↦ −1 − k it ties with v = (0,0) up to tail
  terms, so "attained at a corner" is fair.

### 10. Formalities: PASS

- I built a scratch copy in `/tmp/audit2v3_build` with three pdflatex passes: no warnings, no undefined references or
  citations, no overfull or underfull boxes, 39 pages.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfinfo shows Author "Curated by Paata Ivanisvili" with empty
  Creator and Producer.
- The acknowledgment (line 1483) is exactly "This work was done with Grok Bot and Cursor agents." No other company names
  appear.

### Comparison with the third-round record

- The paper uses the blind reconstruction's constants (500, 0.00243, s_m).
- Hostile fixes M1–M3, M5–M7 and M9 are reflected. M8 is moot (item 4), and M10 does not apply because the robust version
  is omitted.
- S1 is replaced as required.
- §12.3 reports only values confirmed by the hostile audit (N1–N5).
- §1.6 matches `AUDIT.md`.
- N223 stays PARTIAL, consistently throughout.

## Scratch files (`paper/lattice-lebesgue/code_audit2_v3/`; scripts and text outputs only)

- `rerun_{theta_check,dyadic_pieces,lemma_q,example_o}.txt` and `.time`: the reruns of `code/` and their timings.
- `constants_check.py` and `.txt`: every numerical constant of Section 11 and Remark 11.8 (146 checks, "ALL OK").
- `numeric_sanity.py` and `.txt`: Lemma 11.2(a) on the diamond, and the inclusion of Step (2e) of Theorem 11.17.

The build, its log and the source pages are kept in `/tmp` only. I made no git writes and did not edit `main.tex`.

## Confirmation round (version 3, revision 1)

- Checked: source commit 373be32b. `main.tex` md5 26ea66f456d9e83f76e481d5bd8f2d88 (the committed file equals the working
  tree); `main.pdf` md5 f68877e5445a36eb2890a18cfa0c299e (39 pp., working tree, not committed). Both match the stated
  checksums.
- Date: 2026-12-09.

### Verdict: **PASS**

My required fix is resolved. The other changes introduce no error. Nothing else in `main.tex` changed. The scratch build is
clean.

### 1. My fix R1

- R1(a), §10.4: "for example an irrationally rotated square when $C\ge2$ (Corollary~\ref{cor:frames})." Applied verbatim.
- R1(b), §11.4: "refutes this version for $C\ge2$ when the frames are taken from a fixed finite set, already for sets with
  $\|R\|\le A\ln^2N$ (Corollary~\ref{cor:frames})." Applied verbatim.
- R1(c), after Problem 13.2: "for $C\ge2$ and large $A$ the frames cannot be taken from a fixed finite subset of
  $\GL_2(\Z)$." This is the minimal text I proposed; the optional parenthetical on C = 1 was not added, which is fine.

All three fixed-frame claims now carry the range covered by Corollary 11.12. **Resolved.**

### 2. The other auditor's changes: no error

- **Abstract.** The text now reads "for a fixed set of either kind the order $\ln^2N$ is not new: it follows from the
  results above, and for polygons it is classical." This is correct. A fixed rectilinear set is a polygon. For a fixed union
  of convex sets the bound follows from the planar (H) result and the hyperplane result stated earlier in the abstract
  (Theorem 1.5 with Corollary 1.9(ii), as in Remark 11.20). The phrase "the results above" also fits the uniform theorems
  just stated, and the sentence is true under either reading. It is more accurate than the old "classical", which
  overclaimed for non-polygonal fixed unions.
- **§1.5.** The sentence now says "not new", with classical status for polygons (Travaglini's Theorem 1, attributed to
  Podkorytov, with its hypothesis stated; Nazarov–Podkorytov) and Theorem 1.5 with Corollary 1.9(ii) in general. This is
  consistent with §1.2 (lines 86 and 144) and with Remark 11.20.
- **§10.4.** The text now reads "not plausible candidates, since heuristically their norm is of order $N$; for the random
  halos of Theorem 11.9, which have a smooth profile, this holds with probability at least $0.4$". This is correct: Theorem
  11.9 asserts (a) and (b) together with probability at least 0.4 for smooth φ and N ≥ N₀(φ), so (b) alone holds with at
  least that probability. The upper bound ‖R‖ ≤ |R|^{1/2} ≤ 3N is trivial. Restoring "heuristically" for general random
  protrusions is right, because the theorem covers only smooth-profile halos.
- **Remark 11.11(a).** The text now reads "with probability at least $0.4$ such a halo is not a counterexample to
  $(\mathrm Q^*_2)$, but it is a counterexample to Problem 10.6". This is correct. On the event of Theorem 11.9, part (b)
  gives ‖R‖ ≥ σ_φN/4, and part (a) with Corollary 11.10 excludes any family as in Problem 10.6 (C = 2, large N), as in the
  last sentence of Corollary 11.10.
- **Remark 11.20.** It now says "not new", "For polygons it is classical: …", "In general it follows from Theorem 1.5 with
  Corollary 1.9(ii): …". This is correct, and it is the derivation I checked in item 1 of the main report.

### 3. Nothing else changed

`git diff f48b21e6 373be32b -- paper/lattice-lebesgue/main.tex` changes 8 lines (8 insertions, 8 deletions):

- line 51: abstract;
- line 205: §1.5;
- line 1065: §10.4, random protrusions;
- line 1076: §10.4, R1(a);
- line 1240: Remark 11.11(a);
- line 1248: §11.4, R1(b);
- line 1383: Remark 11.20;
- line 1460: after Problem 13.2, R1(c).

A word-level diff shows no other edits. Statement numbers are unchanged. This matches `REVISIONS.md` ("Version 3, revision
1": "No other change").

### 4. Rebuild

- I rebuilt the committed `main.tex` in `/tmp/audit2v3r1_build` with three pdflatex passes: exit 0 each time, no LaTeX or
  package warnings, no undefined references or citations, no overfull or underfull boxes, 39 pages.
- pdfinfo shows Author "Curated by Paata Ivanisvili", with empty Creator and Producer.
- The acknowledgment line is unchanged: "This work was done with Grok Bot and Cursor agents."
- The text of my build (pdftotext) is identical to that of the working-tree `main.pdf`. The two files have the same size
  (706,371 bytes) and differ in 76 bytes, all in the CreationDate and ModDate fields and the trailer /ID.
- All eight changed passages render as intended.

No git writes; `main.tex` not edited.
