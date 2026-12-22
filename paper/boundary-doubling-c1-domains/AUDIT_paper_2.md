Curated by Paata Ivanisvili

# Paper audit 2 — paper/boundary-doubling-c1-domains

- Audited: `main.tex`, draft 1, 934 lines, 21 pages, md5 `8929cf5d96ba83a3176627ad617bea13` (unchanged at the end of the audit).
- Tuesday 22 December 2026, PT. Start 03:10; first full version 03:39; final version, with F10 and the optional additions, 03:57.
- `AUDIT_paper_1.md` was not opened. `main.tex` was not edited. No git command that writes was run.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 10 MINOR)

I read the paper line by line twice and derived every inequality again. All statements are correct as printed and all proofs are complete. The ten minor points concern one sentence of a proof (F1), wording (F2, F3, F8), precision of credits (F4–F7), bibliographic data (F9) and three phrases of the abstract (F10). No statement and no constant changes. All replacements together: `code_audit2/fixes.diff` (md5 `3ffcd2efdcbd346ebe28f83e2702e278`), tested with `patch -p1` on a copy; three runs, no warnings, no overfull boxes.

## Findings (all MINOR; every old text occurs exactly once)

**F1. Lemma 6.2, part (ii).** Star-shapedness with respect to one point does not make a domain Lipschitz. The proof gives more, and this is enough: by (i) with R = 5R_1 the point can move in a small ball, and B_{3R_1} is convex.
- Old: `As in (i), $D_\sigma$ is star-shaped with respect to $(0,g_\sigma(0)+R_1)$, so it is a Lipschitz domain.`
- New: `As in (i), $D_\sigma$ is star-shaped with respect to every point of a small ball centred at $(0,g_\sigma(0)+R_1)$, so it is a Lipschitz domain.`

**F2. First sentence of Section 2.** It does not say what is meant (Section 5.6 has d ≥ 4).
- Old: `In Sections~\ref{s:cones}--\ref{s:proof}, $d=3$ until the end of Section~\ref{s:proof}.`
- New: `In Sections~\ref{s:cones}--\ref{s:proof} we have $d=3$, except in Section~\ref{ss:high}.`

**F3. Proof of Proposition 8.1 (b), last paragraph.** The step from H(p,1/8) to H(p,1/64) uses N_h(p,1/16), but M is a supremum over r < 1/16.
- Old: `By \eqref{eq:pl1} and the definition of $M$, $m(B(p,\frac19))^2`
- New: `By continuity $N_h(p,\frac1{16})\le M$. So by \eqref{eq:pl1} and the definition of $M$, $m(B(p,\frac19))^2`

**F4. Question of Gallegos.** His Theorem 1.1 and his question concern solutions of div(A∇u) = 0 with Lipschitz coefficients. Theorem 5 (a) answers it for harmonic functions. The sheet N099 says "for harmonic functions"; the abstract does not.
- Old (abstract): `The bound answers a question of Gallegos for $C^1$ domains.`
- New: `The bound answers a question of Gallegos for harmonic functions in $C^1$ domains.`
- Old (Section 1.2): `He asked whether the bound $d-2$ is true, and in particular whether it is true for $C^1$ domains \cite[Further questions]{Ga}.`
- New: `His theorem holds more generally for solutions of divergence form equations with Lipschitz coefficients. For the same class of equations he asked whether the bound $d-2$ is true, and in particular whether it is true for $C^1$ domains \cite[Further questions]{Ga}. The next theorem gives the answer for harmonic functions in $C^1$ domains.`

**F5. Earlier cases of the bound d − 2 (Section 1.3).** For C^{1,Dini} domains the bound for the dimension is due to Adolfsson and Escauriaza (1997); so Tolsa, Section 1, and the 2026 survey of Kenig in La Matematica. For convex domains it is due to McCurdy (Theorem 1.2 there together with a theorem of Alberti). Both should be mentioned.
- Old: `it is the set of points of $\partial\Omega\cap B_{1/4}$ with $\nabla h=0$ \cite[Proposition~1.9]{Ga}, and it has finite $(d-2)$-dimensional measure by Kenig and Zhao \cite{KZ1}.`
- New: `it is the set of points of $\partial\Omega\cap B_{1/4}$ with $\nabla h=0$ \cite[Proposition~1.9]{Ga}; its Hausdorff dimension is at most $d-2$ by Adolfsson and Escauriaza \cite{AE}, and it has finite $(d-2)$-dimensional measure by Kenig and Zhao \cite{KZ1}. For convex domains McCurdy \cite{Mc} proved that the set of boundary points with $\nabla h=0$ has Hausdorff dimension at most $d-2$.`
- New bibliography entry before `\bibitem{Mi}`: `\bibitem{Mc} S.~McCurdy, \emph{Unique continuation on convex domains}, Rev.\ Mat.\ Iberoam.\ \textbf{39} (2023), no.~1, 1--28.` (Crossref: DOI 10.4171/rmi/1389.)

**F6. "infinite measure" (Section 1.3).** The dimension of the measure is missing.
- Old: `For the nonnegative functions of \cite{KZ} this set has infinite measure, while`
- New: `For the nonnegative functions of \cite{KZ} this set has infinite $(d-2)$-dimensional measure, while`

**F7. The index of Kriventsov and Li (Section 1.3).** They define it by means over spheres of radii r and r/4, without the logarithm. The conclusion for N_h is correct (Step 1 of their proof works with balls), but the reader should be told.
- Old: `proved that at a conical boundary point the doubling index has a limit, which is`
- New: `proved that at a conical boundary point the doubling index, which they define by means over spheres, has a limit, which is`

**F8. Section 8, quasisymmetry.** The reason is given in the wrong order: a K-quasiconformal map of the plane is quasisymmetric without any normalization; the three points are needed for the moduli of continuity (rate of t(q,r) → 0, size of the image of Δ_q).
- Old: `Since the images of three points are prescribed, these maps are quasisymmetric, after scaling by $a$, with constants depending only on $L$.`
- New: `Such a homeomorphism is quasisymmetric with constants depending only on $L$. Three points with mutual distances between $a$ and $2(L+1)a$ are mapped to $0,\pm1$. So the maps $y\mapsto\phi_q(q+ay)$ and their inverses have, on bounded sets, a modulus of continuity that depends only on $L$.`

**F9. Bibliography.**
- [FG]: `B.~Foster and J.~Gallegos,` → `B.~Foster and J.~M.~Gallegos,` (title page of arXiv:2508.21214; same author as [Ga]).
- [Vi]: `no.~5, DOI 10.1112/blms.70356.` → `no.~5, Paper No.~e70356.` (Crossref).
- [KT]: `\textbf{54} (2001), no.~3, 339--360.` → `\textbf{54} (2001), no.~3, 339--360. (We quote the numbers of the version on the web page of the second author.)` I could read only this version (Theorem 1, Proposition 5.1), not the journal version.

**F10. Abstract, three phrases.** A harmonic function that vanishes on the whole boundary is zero, and the index is bounded uniformly only for centres in compact parts of the piece (the theorems have centres in B_{1/4} and radii below 1/16).
- Old: `the doubling index of $h$ over balls centred on this piece is uniformly bounded.`
- New: `the doubling index of $h$ over small balls centred on this piece is locally uniformly bounded.`
- Old: `and harmonic functions vanishing on the boundary whose doubling index at a boundary point tends to infinity at small scales.`
- New: `and nonzero harmonic functions vanishing on an open piece of the boundary whose doubling index at a point of this piece tends to infinity at small scales.`
- Old: `and it is uniformly bounded if $\omega(r)\log(1/r)$ is smaller than`
- New: `and it is locally uniformly bounded if $\omega(r)\log(1/r)$ is smaller than`

## Proofs, statement by statement

| Statement | Proof complete and correct | What was recomputed |
|---|---|---|
| (C1)–(C3), Lemma 2.1 | yes | sign and factor of the derivative of ν_{m,j}(γ), also numerically; number of zeros; c′ = 0 |
| Lemma 2.2 | yes | (i)–(iv), θ_1 ≥ 1/(ν+1), Q ≤ 2(ν+1)²; both comparisons at the end; numerically for δ = 0.1 the order changes between j = 10 and j = 14 |
| Lemma 3.1 (STATUS point 3) | yes | Step 1 independence; Step 2 (T_q, A_q, B[p]); Step 3; Step 4: Green's identity with the factor 2ν_Y+1, ‖g‖_{6/5} ≤ Cρ^{-1/2}, divergence identity, flux, V·n = −sin γ Σp_iψ_i, dS = r sin γ dr dφ; Step 5: order p_*, then ϑ, bound (1/4+3/4)p_*; Step 6: all quotients, both lines of (3.4) |
| Lemmas 4.2, 4.3 (point 4) | yes | domination by X′ right after the creation step; item (c); monotonicity of the hypotheses in ϑ |
| Theorem 1, Section 5 (point 5) | yes | choice of l_n; \|∇f\| ≤ 3δ; Ω_{f_i} = Ω_{f_l} outside B_ϱ (√48 > 6); 1.1·∏(1+2^{-l-11}) − 1 ≤ 1/8; 2 log(9/7) < 1; the intervals [r_{i+1}/2, r_i/2] cover (0, r_1/2]; infinite order; formula for d ≥ 4 |
| Lemma 6.1 | yes | sign of F, Lip g ≤ ω/(1−ω) |
| Theorem A | quoted correctly | Lemma 3 in the source paper, Lemma 3.1 of Kukavica–Nyström, both read |
| Lemmas 6.2, 6.3 | yes, with F1 | k(t) ≤ 2τR(1−t); radii; 1 + 7v, C_1 = 224 |
| Lemma 6.4 (point 6) | yes | Step 1; Step 2: mean slopes with the errors 3a, aμ ≤ C′c_1; Step 3: equation (6.7), multiplier bounds 4, 2, 1/2, 1, 4 (true suprema about 1.73, 1.14, 0.33, 0.8, 2.4), 36, 18τ(κ+d), 14 and 3, 392 ≤ 400; Step 4: powers of ℓ, order ℓ_0 then c_1 |
| Theorem 2 | yes | α+4v, α−2v, σ ≤ 3N, 576τ̄N ≤ 288c_1 ≤ 1, μ_k ≤ N+d+3 |
| Theorem 3, Corollary 4 | yes | C_* = 2C_1/log 2; choice of r_1; the three ranges of ρ |
| Lemmas 7.1–7.3 | yes | mean slopes with 5a; exit probabilities; iteration in 8^{-j}; compactness |
| Lemma 7.4 | yes | commutator, integration by parts with b, absorption |
| Proposition 7.5 (point 7) | yes | all numbers; (7.6)–(7.13); position of x_*; Hessian of the weight, also numerically; exponent (3d+8)σ − 8/ρ² = −7/ρ²; compactness for bounded N, including E_* spanning or not |
| Lemmas 7.6–7.8 (point 8) | yes | ball of radius 3, projection onto K; (1−3η′), (1+η′)²(1−3η′)^{-1}; residue classes modulo m |
| Theorem 5, Corollary 6 | yes | covering claim; the constant C_d comes from Lemma 7.6 and from covering a ball, so it does not depend on c; order of the constants in (b) |
| **Proposition 8.1 (point 1; not covered by the target checks)** | **yes, with F3 and F8** | see below |
| **Remark 9.1 (point 2)** | **yes, both directions** | see below |
| Remarks 9.2–9.6 | yes | Schwarz–Christoffel exponents, (β−1)k > 1/2; identity for sin²γ p′(γ)² also numerically; dimension d − 3; rounding; at most j_1+1 nodal domains |

A cross-check of formula (3.6): for a change of the angle on a long range of scales it gives the change −ν_X′(γ)δγ log R of the leading coefficient, which is the exact value. So sign and factor agree with (C1).

### Proposition 8.1

- (8.1): mean value inequality for the subharmonic function h². U_q lies in the ball of radius 0.0224 about q and contains B(q,a) ∩ Ω. The boundary map q ↦ 0, end points ↦ ±1 has the right orientation. Δ_q ⊂ U_q because f ≤ q_2 + La/2 on it.
- (8.2) follows from quasisymmetry with c = 1/η(4). g_q is reflected; log I_q is convex in log t.
- (a): 2t ≤ 1/4, so the mean slope on [log ct, log 2t] is at most the one on [log ¼, log ½]. c_L ≤ c_4/2 gives φ_p(B(p,c_L) ∩ Ω) ⊂ {|z| < 1/8}. Compactness in p for the last sentence: correct.
- (b): for L ≤ 1 the chain at the height p_2 + 1/16 stays in B(p, 0.066) and has distance at least c·c_3 from the boundary; the centres of the discs Δ_q have height at most p_2 + 0.03. For dist(y,∂Ω) < c_3: |y − q| ≤ √2 c_3, q ∈ B(p,1/50). (8.3), H(p,1/8) ≤ e^{3M}H(p,1/64), and the range c_L ≤ r < 1/64: correct.

### Remark 9.1

If (1.2) fails, then (d/ds)e^{C_*W} ≥ C_*c with s = log(1/r). Conversely W(r_j′) ≤ W(r_j) + 1 because ω is nondecreasing, and log log(1/r_j′) ≥ log(1/ω(r_j)) = C_*W(r_j) + log(1/ε_j). The conclusion for a single point p follows from (6.9) at p and from Theorem 2. Complete.

## Comparison with the sheet N099 and the targets

- Theorem 1 = sheet Theorem 1 = Theorems 1, 2 and Corollary 3 of `lipschitz-cone-nodal-count`. The errata F1–F8 are respected.
- Theorems 2, 3 and Corollary 4 = sheet Theorem 2 = Theorems 1, 2, Corollary 3 of `boundary-doubling-modulus`. The sheet states the condition in the form of Remark 9.1.
- Theorem 5 and Corollary 6 (with limsup) = sheet Theorem 3 = Theorems 1, 2, Corollary 3 of `boundary-singular-set-dimension`, erratum 3 included.
- Beyond the theorems of the sheet: Proposition 8.1 (b) (reason in STATUS; proof checked above) and side remarks from the reports of the targets (Remarks 9.2–9.6; checked). Nothing else.

## Sources

| Citation | Checked in | Result |
|---|---|---|
| [LMNN] quotation, Lemma 4, Lemma 3 | arXiv:2104.09012 | verbatim; correct |
| [KN] Lemma 3.1 | text of the article | correct |
| [KL] Theorem 1.3, Step 1, remark on infinite order | arXiv:2307.10517 | correct, see F7 |
| [Ga] Theorem 1.1, Proposition 1.9, Further questions, d = 2 | arXiv:2201.12307v3 | correct, see F4 |
| [Cai] | arXiv:2405.05044v3, Crossref | correct |
| [ZZ] almost monotonicity, Dini-type remark | arXiv:2303.02046 | correct |
| [KT] Theorem 1, Proposition 5.1 | version of the second author | correct: \|x\|\|∇g\| ≤ ε/log(1/\|x\|) gives a small weak ℓ¹ norm; perturbations ≪ 1/κ; see F9 |
| [JW] Theorems 3.8, 4.8 | arXiv:2609.17224v1 | correct: θ(κr_0) ≤ C^{-Λ}ε^{CΛ}; strata for 0 ≤ k ≤ n−2 under a bound for the index |
| [To] theorem and remark | arXiv:2004.10721 | correct ("not … locally uniformly bounded (or even pointwise bounded!)") |
| [KZ1] Theorem 1.1, [KZ] Theorem 1.2, [KZ3] Section 4 | arXiv:2102.07281, 2212.01541, 2402.08881 | correct, see F6 |
| [FG], [TWZ] Lemma 2 | arXiv:2508.21214, 2612.35272 | correct |
| [Vi] | arXiv:2405.04388v4 | correct (conformal map and reflection) |
| [AE], [AEK], [BG], [BW], [Mi], [Pl], [Ah] | Crossref, reviews in the other sources | data correct ([Pl] agrees with the list of the 2026 survey of Kenig) |

Search for earlier work: six arXiv queries and three web queries (doubling index, boundary, C¹, infinite order, singular set). Nothing that contains Theorems 1, 2, 3 or 5. A preprint of December 2025 (arXiv:2512.07297) still calls the boundedness in Lipschitz domains unknown. "As far as we know … new" is said once.

## Optional additions (new results of this audit; each needs a second check before it is used)

Both diffs are to be applied after `fixes.diff`; they can be applied together, in any order (26 pages, no warnings). Nothing in the paper depends on them.

**O1. `code_audit2/optional_plane.diff` (a remark at the end of the section on the plane, about half a page).** Proposition 8.1 (b) needs L ≤ 1. The new remark shows that for large L there is no bound of this kind: for L = 150 there are one domain Ω ⊂ ℝ² above the graph of an L-Lipschitz function and harmonic functions h_n, zero on ∂Ω ∩ B_1, with N_{h_n}(p,r) ≤ C for all p ∈ ∂Ω ∩ B_{1/4} and 1/64 ≤ r < 1/16, but sup_r N_{h_n}(0,r) ≥ (2n+2) log 2. The point 0 lies in a narrow wedge between two thin teeth of height 1/2; every ball of radius 1/64 about a boundary point also sees the region outside the teeth. The functions are Im P_n(Φ), Φ a conformal map onto a half-disc, P_n a polynomial with a zero of order n at Φ(0) that is close to z on the image of the outer region (Runge). So the open question on the sheet N099 on a quantitative bound in the plane has the answer yes for L ≤ 1 and no for L ≥ 150. For every L part (a) gives a bound if the scales between c_L and 1/16 are used.

**O2. `code_audit2/optional_dimension.diff` (new Section 8, about three pages).** Proposition: for every d ≥ 3 and ε > 0 the functions f ∈ C¹, |∇f| ≤ ε, and h can be chosen such that the set of p ∈ S_f ∩ B_{1/4} with N_h(p,r) → ∞ has upper Minkowski dimension d − 2. So the bound in Corollary 6 is sharp, and the open question of Section 1.5 on the largest possible dimension is answered for the Minkowski dimension; for the Hausdorff dimension it stays open (the set is countable for d = 3). Proof: (1) a small change of the boundary in a fixed ring prescribes finitely many coefficients at finitely many vertices (linear independence as in Step 1 of Lemma 3.1); so Lemma 3.1 can be used at one point while the leading parts at finitely many other points are kept. (2) If h agrees near 0 with a multiple of Im(y_1+iy_3)^N up to high order, then for small t a change of the boundary of size t^A at the scale t^{1+6A} makes h vanish to the order N at ⌊t^{-A}⌋ points of the line {y_1 = y_3 = 0} with distances about t^{1+A}. (3) The degrees at all points are raised one after the other as in Section 5, and the clusters accumulate only at 0. The exponents A/(A+1) tend to 1. If O2 is used, the abstract can say so: `This set contains all points with unbounded doubling index.` → `This set contains all points with unbounded doubling index, and these points alone can form a set of the same dimension.`

## Form

Author line and pdfauthor exactly as required; the disclosure sentence occurs once, in the unnumbered Acknowledgments subsection; no other names of tools or companies, no e-mail addresses; no unused references, no undefined labels; clean compilation (21 pages; 22 with the fixes). `code_audit2/checks.py` with `checks_out.txt`: numerical sanity checks; no proof uses them.

Files in `code_audit2/`: `fixes.diff` (md5 3ffcd2efdcbd346ebe28f83e2702e278), `optional_plane.diff` (md5 c7907c609a42eee3e81a154929282faf), `optional_dimension.diff` (md5 1d2f9c6d321bf90e75a90eb7453254b8), `checks.py`, `checks_out.txt`.
