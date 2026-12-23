Curated by Paata Ivanisvili

# Paper audit 1 — `paper/boundary-doubling-c1-domains`

**Audited version:** `main.tex`, draft 1 of 02:58 PT, 22 December 2026, md5 `8929cf5d96ba83a3176627ad617bea13` (21 pages; `main.pdf` md5 `ad16b344a4df20c1c8eb60fdbec820d2`; its text is identical with my own build).
**Audit:** 03:09–04:08 PT (final). The md5 of `main.tex` was the same at the start and at the end. `AUDIT_paper_2.md` was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 11. All eleven are changes of the text; no statement of a theorem, no constant and no step of a proof changes. The diff is `code_audit1/fixes.diff` (md5 `4914e11f63837f475a283444083b9df4`).

Two optional diffs contain more than the paper claims, with complete proofs (Section 5). Each is to be applied after `fixes.diff`, they are independent of each other, and **each needs a second check before it is used**:
- `code_audit1/optional_plane.diff` (md5 `69892034433e2ad068df1db342048e76`): the question of the sheet on a quantitative bound in the plane. The answer depends on the Lipschitz constant L: yes for L ≤ 1 (the paper), no for L ≥ 1200; for every L it is yes if smaller, but fixed, scales are included.
- `code_audit1/optional_sharpness.diff` (md5 `e0507d6e75caad7d8b0df8bd74c26f90`): two of the open questions of Section 1.5 have the answer no. For every bound of the Lipschitz constant the dimension of 𝒵(h) can be larger than d − 2, and in C¹ domains 𝒵(h) need not have σ-finite (d−2)-dimensional measure.

I read the paper from the first to the last line twice and derived every inequality again.

## 2. Statements that were not checked twice before

| Statement | Result of my check |
|---|---|
| Proposition 8.1 (a) (plane, every Lipschitz constant) | **proof complete and correct**; two sentences on the quasiconformal extension and on the disc ½Δ_q should be more precise (findings 6, 7) |
| Proposition 8.1 (b) (L ≤ 1, bound C(1+M)) | **proof complete and correct**; one word on the scale r = 1/16 is missing (finding 8). The proof uses the index at the point p only, so it gives the bound for each p separately |
| Remark 9.1 (equivalent form of (1.2)) | **proof complete and correct**, both directions, also for ω that are only nondecreasing |

Details for Section 8, recomputed: B(q,a)∩Ω ⊂ U_q ⊂ B(q,1/20) (radius at most 0.0224); orientation of the three prescribed points; Δ_q ⊂ U_q; (8.1); (8.2) from quasisymmetry about q, and t(q,r) → 0 uniformly; I_q(t) = Σ πb_k²t^{2k+2}/(2k+2); the comparison of [ct,2t] ⊂ (0,1/4] with [1/4,1/2] by convexity in log t; I_p(1/2) and I_p(1/4). In (b): going up does not decrease the distance to ∂Ω, the horizontal part at height p₂+1/16 stays in B(p,1/10) and is at distance at least 0.03 from ∂Ω; |y−q| ≤ √2 c₃; q ∈ B(p,1/50) and U_q ⊂ B(p,1/9); the last step (A/ε)^α ≤ Ce^{3M/2}, hence log(A/ε) ≤ C(1+M).

## 3. What was derived again in the other sections

- **Section 2.** Formula for p_{m,ν}; (C1)–(C3); the derivative of the exponents; Lemma 2.1; Lemma 2.2 (i)–(iv), with the constants in the Sturm comparison, Jordan's inequality and π/γ < 2.
- **Section 3 (STATUS, item 3).** T_q and (3.7); (3.8)–(3.12); the isometries ∘S_κ and ϖ(ϑ) → 0; Step 4: size ρ^{−1/2} of W₁, the Wronskian (2ν_Y+1)c_Y, the divergence identity, the flux with −sin²γ. *Independent test of (3.6):* for Y = X and ψ = κ|z′| on an annulus, (3.6) gives −(ν(γ′)−ν(γ))·log(r₂/r₁) to first order, with the ν′ of (C1); sign and constant agree. Step 5: order p_*, then ϑ; Brouwer; E_X ≥ 1/2. Step 6: the three ranges of the radius, both lines of (3.4), independence of r₀ and s.
- **Section 4 (item 4).** Lemma 4.2; the three phases of Lemma 4.3. After the creation step X has the larger exponent at γ_*, so X′ dominates although c_X ≠ 0; labels with equal exponents are covered, because 𝓛 contains all of them.
- **Section 5 (item 5).** Labels for odd and even stages; δ_n → 0; |∇f| ≤ 3δ_{n(i)}; coincidence of the domains off B_{8r_{i+1}}; the factor (11/10)∏−1 ≤ 1/8; 2 log(9/7) ≤ 1; the intervals [r_{i+1}/2, r_i/2] cover (0, r₁/2]; infinite order; the formula for d ≥ 4.
- **Section 6 (item 6).** Lemma 6.1; Lemma 6.2; Lemma 6.3 with C₁ = 224; Lemma 6.4 (half-integers): aμ ≤ C′c₁ controls the slopes although λ may be large; the five multiplier bounds (maxima 1.74, 1.15, 0.34, 0.8, 2.4 in a numerical scan; the paper uses 4, 2, 1/2, 1, 4); the constants 36, 18, 1/(216d), 14, 3, 400; Step 4. Theorem 2 (4v, 2v, 6vσ, 576·c₁/2 = 288c₁ ≤ 1, choice of k), Theorem 3, Corollary 4.
- **Section 7 (items 7, 8).** Lemma 7.1; Lemma 7.2 (exit probabilities, iteration, δ ≤ 1/16); Lemma 7.3; Lemma 7.4 (commutator, absorption); Proposition 7.5: order ρ, σ, t, R, η, a, τ₀, N₀; position of x_* (2x_*′·w′ ≤ 5); (7.4) for the weight with 2β = κ (the sum is −7κ/4 up to O(ε²)); (7.12) in both regions; final exponent (3d+8)σ − 8/ρ² = −7/ρ²; bounded N by compactness and Euler's identity. Lemmas 7.6–7.8, the count, independence of C_d from l; (a), (b); Corollary 6.
- **Section 9.** Remark 9.2 (angles, Ψ(z) = z + O(1), both limits, αk ≥ π/4); Remark 9.3 (the identity, |ν′| ≤ Cν, ν_{X_n}(π/2) = 2j₁+n); Remarks 9.4–9.6.

All these proofs are complete and correct.

*Small numerical tests* (`code_audit1/check_formulas.py`, `.txt`): value of ν_{m,j}(π/2), derivative formula (relative error 10⁻¹²), identity of Remark 9.3 (10⁻²⁵); the order of the exponents is exchanged from j = 7, 12, 21 on in (a) and from j = 6, 11, 20 on in (b) for δ = 0.2, 0.1, 0.05 (tested for j ≤ 40); the five multiplier bounds; (7.4) for the weight. No proof depends on them.

## 4. Findings (all MINOR; every old text occurs exactly once in `main.tex`)

**1. Abstract: what the four authors wrote (accuracy).** They did not ask; they wrote "We do not know if this is still true for Lipschitz domains".
- Old: `Logunov, Malinnikova, Nadirashvili and Nazarov asked whether this is still true for Lipschitz domains. We show that it is not,`
- New: `Logunov, Malinnikova, Nadirashvili and Nazarov remarked that they did not know whether this is still true for Lipschitz domains. We show that it is not,`

**2. Section 1.2, after Corollary 6: local form of Theorem 5.** The question of Gallegos concerns every compact subset K of the boundary piece, the paper treats ∂Ω∩B_{1/4}. The general case follows at once and should be said, because the abstract claims an answer to his question.
- Old: `The function $h=y_1y_d$ in a half-space shows that the bound in Theorem~\ref{thm:dim}(a) is sharp.`
- New: `By translation, scaling and a finite covering, the bounds of Theorem~\ref{thm:dim} hold as well for the points of any compact subset of $\partial\Omega\cap B_1$; this is the form of the question in \cite{Ga}. The function $h=y_1y_d$ in a half-space shows that the bound in Theorem~\ref{thm:dim}(a) is sharp.`

**3. Section 2, first sentence.** It is garbled and contradicts Section 5.6 (d ≥ 4).
- Old: `In Sections~\ref{s:cones}--\ref{s:proof}, $d=3$ until the end of Section~\ref{s:proof}.`
- New: `In Sections~\ref{s:cones}--\ref{s:proof} we have $d=3$, except in Section~\ref{ss:high}.`

**4. Lemma 3.1, Step 5: the constant C.** By the convention of the proof C may change from line to line. But p_* is fixed with Cp_* ≤ ε/4, and Step 6 uses C|q| ≤ ε/2 with a C that appears later. One sentence removes the doubt; there is no circle, because no constant in Steps 5 and 6 depends on p_* or ϑ.
- Old: `First we fix $p_*\le\frac{q_0}2$, depending only on $\Gamma,\cL,X,\eps$, with $Cp_*\le\frac\eps4$.`
- New: `From now on $C$ is one fixed constant, large enough for all estimates in this step and in Step~6; it does not depend on $p_*$ and $\vartheta$. First we fix $p_*\le\frac{q_0}2$, depending only on $\Gamma,\cL,X,\eps$, with $Cp_*\le\frac\eps4$.`

**5. Lemma 6.2, proof, part (ii).** A domain that is star-shaped about one point need not be a Lipschitz domain. Part (i) gives star-shapedness about all points of a small ball (α ≥ 0.9R₁, R ≤ 4.2R₁, τ ≤ 1/64), which is enough.
- Old: `As in (i), $D_\sigma$ is star-shaped with respect to $(0,g_\sigma(0)+R_1)$, so it is a Lipschitz domain.`
- New: `As in (i), $D_\sigma$ is star-shaped with respect to every point of a small ball around $(0,g_\sigma(0)+R_1)$, so it is a Lipschitz domain.`

**6. Section 8, extension of φ_q.** The theorem in Chapter IV of [Ah] gives an extension to the sphere. The bound for the extension that fixes ∞ needs the normalization, which is mentioned only in the next sentence. (From ∞ each of the three arcs of ∂U_q between the marked points has harmonic measure at least c_L; so the image of ∞ has bounded hyperbolic distance from ∞ in the exterior of D⁺ and can be moved to ∞ by a map of bounded dilatation.)
- Old: `So $\phi_q$ extends to a quasiconformal homeomorphism of the plane whose dilatation is bounded in terms of $L$ \cite[Chapter~IV]{Ah}. Since the images of three points are prescribed, these maps are quasisymmetric, after scaling by $a$, with constants depending only on $L$.`
- New: `So $\phi_q$ extends to a quasiconformal homeomorphism of the sphere whose dilatation is bounded in terms of $L$ \cite[Chapter~IV]{Ah}. Three points of $\partial U_q$ with mutual distances between $a$ and $2(L+1)a$ are mapped to $-1,0,1$. So we can choose the extension such that it fixes $\infty$, again with a bound in terms of $L$, and these maps are quasisymmetric, after scaling by $a$, with constants depending only on $L$.`

**7. Section 8, the disc Δ_q.** The statement is made for Δ_q, but the proof of (b) uses it for ½Δ_q, where h is known to be small.
- Old: `Second, the disc $\Delta_q=B(q+(L+1)a\,e_2,\frac a2)\subset U_q$ is mapped onto a set that contains a disc of radius $c$.`
- New: `Second, let $\Delta_q=B(q+(L+1)a\,e_2,\frac a2)\subset U_q$ and let $\frac12\Delta_q$ be the concentric disc of half the radius. Then $\phi_q(\frac12\Delta_q)$ contains a disc of radius $c$.`

**8. Section 8, proof of (b).** M is the supremum over r < 1/16, and the factor e^{3M} uses also r = 1/16.
- Old: `By \eqref{eq:pl1} and the definition of $M$, $m(B(p,\frac19))^2\le CH_h(p,\frac18)`
- New: `By continuity also $N_h(p,\frac1{16})\le M$. So \eqref{eq:pl1} gives $m(B(p,\frac19))^2\le CH_h(p,\frac18)`

**9. Remark 9.6.** For the count of nodal domains the closure has to contain a point of the sphere where h ≠ 0; this is what the maximum principle gives.
- Old: `By the maximum principle the closure of every nodal domain of the function $h$ constructed in Section~\ref{s:proof} meets the unit sphere.`
- New: `By the maximum principle the closure of every nodal domain of the function $h$ constructed in Section~\ref{s:proof} contains a point of the unit sphere with $h\ne0$.`

**10. Section 1.3, earlier results on the bound d − 2 (credit).** The bound d − 2 for the set of boundary points with ∇h = 0 is older than [KZ1]: Lin 1991 (C^{1,1} domains, by dimension reduction), Adolfsson–Escauriaza (Dini domains); see the introductions of [To] and [KZ1]. For convex domains it is in S. McCurdy, *Unique continuation on convex domains*, Theorem 1.2 with the remark after it. Lin and McCurdy are not cited in the paper.
- Old: `In $C^{1,\mathrm{Dini}}$ domains it is the set of points of $\partial\Omega\cap B_{1/4}$ with $\nabla h=0$ \cite[Proposition~1.9]{Ga}, and it has finite $(d-2)$-dimensional measure by Kenig and Zhao \cite{KZ1}.`
- New: `In $C^{1,\mathrm{Dini}}$ domains it is the set of points of $\partial\Omega\cap B_{1/4}$ with $\nabla h=0$ \cite[Proposition~1.9]{Ga}. The bound $d-2$ for the Hausdorff dimension of the latter set is due to Lin \cite{Lin} for $C^{1,1}$ domains and to Adolfsson and Escauriaza \cite{AE} for $C^{1,\mathrm{Dini}}$ domains, and Kenig and Zhao \cite{KZ1} proved that its $(d-2)$-dimensional measure is finite. In convex domains the set of the boundary points with $\nabla h=0$ has Hausdorff dimension at most $d-2$ by McCurdy \cite{Mc}.`
- New entries (before `\bibitem{LMNN}` and before `\bibitem{Mi}`; data from Crossref): `\bibitem{Lin} F.-H.~Lin, \emph{Nodal sets of solutions of elliptic and parabolic equations}, Comm.\ Pure Appl.\ Math.\ \textbf{44} (1991), no.~3, 287--308.` and `\bibitem{Mc} S.~McCurdy, \emph{Unique continuation on convex domains}, Rev.\ Mat.\ Iberoam.\ \textbf{39} (2023), no.~1, 1--28.`

**11. Reference [KT].** Theorem 1 and Proposition 5.1 are the numbers of the authors' version (I checked them there); the journal version is not freely accessible.
- Old: `\textbf{54} (2001), no.~3, 339--360.`
- New: `\textbf{54} (2001), no.~3, 339--360. (The numbers of the statements are those of the authors' version.)`

*Test of the diff:* `patch -p1 < code_audit1/fixes.diff` in a copy of the folder, three runs of `pdflatex`: 22 pages, no warnings, no overfull boxes.

*Without a diff, a matter of taste:* the Acknowledgments stand at the end of Section 1. In 137 of 146 papers of this folder they stand before the bibliography.

## 5. Optional additions (complete proofs in the diffs; second check needed)

**5.1. The quantitative question in the plane (`optional_plane.diff`).** The sheet (list of open questions) asks for d = 2 whether S(h) ≤ Φ_L(sup{N_h(x₀,r) : R/64 ≤ r < R/16}); Problem 4 of `paper/boundary-doubling-cones` is the same question. Proposition 8.1 (b) says yes for L ≤ 1.
- *Every L.* The answer is yes if R/64 is replaced by c′_L R, with c′_L depending only on L. This follows in four lines from Proposition 8.1 (a). As in (b), the bound holds at each point p separately.
- *L ≥ 1200: the answer is no.* Let the graph have two spikes of height 2 with vertices over ±1/300. Outside B₁ the valley between them is closed by a lid with a hole of width 2δ. Let h_δ > 0 be harmonic and zero on the graph and on the lid. In the valley h_δ ≤ C(300δ)^{1/2}; outside h_δ ≥ h₀ > 0. Every ball B(p,1/64) with p ∈ ∂Ω∩B_{1/4} meets the outer part, so the index is bounded on the scales [1/64,1/16), uniformly in δ. But N(0,1/600)+N(0,1/300) → ∞ as δ → 0.

So some restriction on L in (b) is necessary. The diff changes (b), adds (c) and changes one sentence of the introduction.

**5.2. Theorem 5 is sharp in two more respects (`optional_sharpness.diff`, new Theorem 7 and Section 10, about 3 pages; the numbers of all other statements stay).** Let d ≥ 3 and τ > 0.
- (a) There are f with Lip f ≤ τ and h with dim_H 𝒵(h) > d − 2.
- (b) There are f ∈ C¹ with Lip f ≤ τ and h such that 𝒵(h) does not have σ-finite 𝓗^{d−2} measure; in particular it is not rectifiable.

These are the answers to the last two questions of Section 1.5 and to the first two "Further questions" of Gallegos (dimension d − 2 in the Lipschitz case; rectifiability). *Proof in one paragraph* (d = 3). Where the boundary is flat and 𝒵(h) is a smooth curve, put a row of bumps of height εs and width s on one side of the curve, at distance s. By a periodic model problem the new curve has slopes of order ε, so its length grows by a factor 1 + cε². The boundary is flat near the new curve, and the step is repeated at the scale s/Λ(ε). Four scale invariant conditions (smoothness of h/y₃ at the current scale, comparability of its gradient along the curve, a length bound) are reproduced with the same constants, so compactness gives one Λ(ε) for all steps. The bumps of different steps have disjoint supports. With fixed ε the natural measure satisfies μ(B(x,r)) ≤ Cr^{1+α}, with ε_k → 0 and Σε_k² = ∞ it satisfies μ(B(x,r)) = o(r).

*Relation to the targets.* After I had written this proof (03:48–04:03 PT) I found the folders `targets/boundary-sign-change-lipschitz` and `targets/boundary-sign-change-square-dini` (constructor reports of today, not yet audited). The first one claims more than (a) and (b): dimension at least d − 2 + cτ², and every modulus with ∫ω²dr/r = ∞. So the diff is an independent proof of the qualitative part of that target, found without knowledge of it. If the target is verified, its statements should go into the paper instead of the diff. In any case the last two questions of Section 1.5 should not be printed as open without a look at these targets.

*Test:* each optional diff alone and both together, after `fixes.diff`: 22, 25 and 26 pages, no warnings, no overfull boxes. If they are not used, the paper is complete as it is.

## 6. Comparison with the sheet and the targets

- Sheet N099: its Theorem 1 corresponds to Theorem 1 here, its Theorem 2 (complement) to Theorems 2, 3 and Corollary 4, its Theorem 3 (second complement) to Theorem 5 and Corollary 6. Hypotheses, scales (r, 128r, B_{1/4}, 1/16), constants and exceptions agree. The question on the plane, which the sheet lists as open, is answered for L ≤ 1 by Proposition 8.1 (b); the sheet should say so (see also Section 5.1).
- Targets `lipschitz-cone-nodal-count`, `boundary-doubling-modulus`, `boundary-singular-set-dimension`: all three VERIFIED by two independent proofs. The fixes and credits of the audits are in the text (F1–F8; S1, S2, m1–m6; errata 1–8), except two references: Jeznach, arXiv:2507.23614 (marked as optional there: the modulus for general coefficients), which is not needed, and McCurdy, see finding 10.
- The open questions of Section 1.5 agree with the lists of the three targets; none of them is answered in the paper (see Section 5.2 for the last two). The d ≥ 3 part of the question "at large scales" is answered by Theorem 1, and the paper says so.

## 7. History and references

| Source | Read | Result |
|---|---|---|
| [LMNN] arXiv 2104.09012 | Lemmas 3, 4 and the remark | quotation verbatim; hypotheses of Theorem A as in Lemma 3 |
| [Ga] arXiv 2201.12307 | Theorem 1.1, Proposition 1.9, "Further questions" | all four citations correct; he asks for d − 2 "for any compact K", "the (slightly) easier case" C¹, and whether infinite order is possible in the Lipschitz case |
| [KL] arXiv and journal version | Theorem 1.3, the remark after it, Step 1 of the proof | correct, also in the journal version |
| [To] arXiv 2004.10721 | Theorem 1.1 and the paragraph on the frequency function | correct ("or even pointwise bounded!") |
| [KZ] arXiv 2212.01541 | Theorem 1.2 | correct; the functions are nonnegative |
| [KZ3] arXiv 2402.08881 | introduction and Section 4 | correct; the extension has coefficients with the modulus of ∇φ |
| [KZ1] | statement (also in the 2026 survey of the two authors, La Matematica 5, 34) | correct |
| [KT] authors' version | Theorem 1 with (4), Proposition 5.1 and the sentence after it | correct; the example ε/log(1/|x|) satisfies (4) |
| [JW] arXiv 2609.17224 | Theorems 3.8 and 4.8 | correct |
| [ZZ] arXiv 2303.02046 | definition, almost monotonicity, Remark 3.6 | correct |
| [Cai] arXiv 2405.05044 | Theorem 1.3, Corollary 1.4 | correct |
| [FG], [TWZ] | Theorem 1; Lemma 2 and Corollary 1.1 | correct; the simplex lemma indeed implies Proposition 7.5 for an exact half-space, by odd reflection |
| [Vi] arXiv 2405.04388 | main results | correct |
| [AE], [AEK], [KN], [BG], [BW], [Mi], [Pl], [Ah] | data, and statements as quoted in the papers above | correct |

Bibliographic data: all entries that are in Crossref agree with it (18 of 22); [Pl] agrees with the list of references of the 2026 survey of Kenig and Zhao; [FG], [JW], [TWZ] are marked as unrefereed preprints; [Vi] has the article number e70356, the DOI in the text is correct. All entries are cited, none is missing. [KZ1] has a "Correction" (same volume, 373–374); it need not be cited.

**Novelty.** 19 arXiv queries up to 21 December 2026 (doubling index, boundary unique continuation, vanishing order, C¹ and Lipschitz domains, recent papers of the authors above), two web searches, and the index of the large manuscript library that was used for other problems: no earlier example of an unbounded index, no boundary result beyond Dini for general C¹ domains, no proof of the bound d − 2. The 2026 survey of Kenig and Zhao treats the Dini case only. The sentence "As far as we know, Theorems 1, 2, 3 and 5 are new" is justified. The credits for the parts that are known in substance (dichotomy without rate, interior analogue with the same borderline, bounded index together with d − 2) are given in the right places.

## 8. Form

- Author line and `pdfauthor`: exactly `Curated by Paata Ivanisvili`. Disclosure sentence: exactly once, in one unnumbered Acknowledgments subsection. No other names of companies or assistants, no e-mail addresses, no names of project members, no internal words.
- Three runs of `pdflatex`: no errors, no warnings, no overfull or underfull boxes, 21 pages. No undefined references. Seven labels are not used (harmless).
- Title and abstract describe the content correctly. No claim goes beyond the theorems.

## 9. Points of least certainty

None of them is a doubt about correctness. The places where the paper relies on standard theory without details are: quasiconformal extension with a bound that depends only on the chord-arc constant (Section 8); regularity up to the boundary and equicontinuity under a uniform exterior cone condition (Lemma 7.3 and the compactness part of Proposition 7.5); boundary Harnack-type estimates (Corollary 6). They are used within their usual range.
