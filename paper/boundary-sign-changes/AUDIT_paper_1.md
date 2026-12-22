Curated by Paata Ivanisvili

# Paper audit 1 of `paper/boundary-sign-changes/main.tex`

Audited: draft 1, 22 December 2026, 19 pages, md5 7c4c39f774c27e509ed90e86f1289b6e (checked at the start and at the end). Audit: 22 December 2026, from 05:20 PT; first version 05:39 PT, final version 05:44 PT. Sections 3 (critical points) and the statements marked "new here" were read twice. The report of the other paper auditor was not opened. Also read: `STATUS.md`, the `AUDIT.md` of both targets, and the statements of the companion paper [C1].

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6.**

All theorems are correct as printed, and all proofs are complete. The six fixes concern one wrong cross-reference, one clash of symbols, one missing condition, one missing case of a remark, and two wordings. No statement and no proof changes. All of them are in `code_audit1/fixes.diff` (md5 6f39b208242d2863875ce751850520ff; `patch -p1` in the paper folder). The patched file compiles in three runs without errors, warnings, undefined references or overfull lines (19 pages).

## 2. Statements

"New here" means: not on the sheet N099, or with a proof that differs from the two verified proofs (see `STATUS.md`). For each of these I give the result of a complete line-by-line check.

| Statement | Result |
|---|---|
| Lemma 2.1 (C¹ boundary is flat) | correct; the graph function g is recomputed, Lip g ≤ ω₀/(1−ω₀) |
| Lemma 2.2 (approximation by odd harmonic functions) | correct; both reflections, the radii 7/4, 3/2, 11/8, 13/10, 5/4 and the three cases for y_d |
| Lemma 2.3 (recursion) | correct; the constants 2^{j+2}C₁K, 13/24 and 6/11 in part (b) |
| **Lemma 2.4** (one scale controls all smaller ones) — new here | **proof complete and correct**: ‖h‖_{p,r/2} ≥ (2^{−J}/√2 − C₁Kτ₁)‖h‖_{p,r} ≥ 2^{−J−2}‖h‖_{p,r} |
| Lemmas 3.2, 3.3 | correct; the two iterations with ratio 2/3 = 2^{−α}, and the exchange of sums |
| **Lemma 3.4** (one sign) — new here | **proof complete and correct**; the distance argument Y_d − g(Y′) ≥ \|Y\| is right |
| Lemma 3.5 (points of the same degree) | correct; part of degree m−1 is (v·∇)P; quadratic form 𝐪 |
| Lemma 3.6 (packing) — proof with [ENV] instead of [NV] | **complete and correct**; radii up to 32r in (3.21), exchange of the sums, C₃ = 2^kC_R depends only on d |
| **Lemma 3.7** (drop of the degree) — new proof by compactness | **complete and correct**; Steps 2–4: convergence of ρ_j and e_m at other centres; W is a linear space; both contradictions |
| Proposition 3.8 | correct; order of the constants κ, κ₀ → ϱ(d) → δ, τ′ → κ_m → τ_m; the factor ϱ^{−(d−3)}(4ϱ)^{d−2} |
| **Proposition 3.9** (blocks of scales) — new here | **proof complete and correct**: R_{j+2} ≤ t_j/4 for j+1 < J, so each scale lies in at most two intervals |
| Lemma 4.1 | correct |
| Theorem 2, including the dependence of the constant and the relative closedness of ℬ(h) — new here | **complete and correct** |
| Theorem 3 | correct; C_Λ = 2A |
| **Estimate (1.5)** — new here | **complete and correct** |
| Section 5 (Proposition 5.1) and Theorem 1 | correct; every inequality of 5.2–5.8 recomputed (Section 3) |
| **S(h) ≤ C(d) in Theorem 1** — new here | **proof complete and correct** (Lemma 2.4 for R ∈ [1/16, 1/8]) |
| Corollary 4 | correct |
| **Remark 6.1** (sharpness of (1.5)) — new here | correct with fix m6 |
| Remarks 6.2, 6.3 — new here | correct (6.2: [C1], Section on d ≥ 4, a piece of ℝ^{d−3}; 6.3: [KZ2, Theorem 1.2], and ω(r) = 1/log(1/r) satisfies (1.4), but not the Dini condition) |

The paper claims nothing beyond the sheet except the items marked "new here"; all of them have complete proofs.

## 3. Points that `STATUS.md` names as critical

1. *Lemmas 2.2, 2.3.* The error is linear in τ, because both comparison functions vanish on the shifted hyperplanes {y_d = ±a}. The norms in (a) are those of L²(B₁), and U_j uses ∫_{B_{5/4}}|v⁺|² ≤ CK²‖h‖²_{p,r}.
2. *Lemma 2.4 and Section 5.8.* For q ∈ ∂Ω ∩ B_{1/4} and R ∈ [1/16, 1/8] the index at scale R is bounded by a constant Λ₀(d). This uses |h − (y₁ + c₀)y_d| ≤ Cτ_*, |c₀| < 1/8. Every r < 1/16 is 2^{−i}R for one such R. The graph is global, so there is no restriction on the balls.
3. *Lemma 3.4.* The nearest boundary point p′ has |p′ − p| < 2η, so (F) can be used at p′. The scale s ∈ 𝒟_R with s/4 < |y − p′| ≤ s/2 exists, because 2|y − p′| < r′/2.
4. *Lemma 3.6.* After scaling, all balls lie in B(z,2r). The hypothesis of Theorem A is needed only on this one ball. (3.21) is used for s̄ ≤ 8r and for s = 2r.
5. *Lemma 3.7.* Step 1 needs ρ_m(0,R_i) ≥ 1 and r_{q_i} ≤ δ_i. In Step 4 the zero of P at w′ ∉ W is simple, so ρ₁ → ∞, and Lemma 3.4 excludes the point. For w′ ∈ W, ρ_{m−1}(p_i,κ/2) → 0 contradicts r_{p_i} ≥ κ.
6. *Proposition 3.8.* C₅ depends only on d, because C₃ does and because the first term of the claim has the factor ϱ exactly.
7. *Proposition 3.9.* If t_j > t, the number of scales in [t_j/2, R_j] exceeds (τ_m/τ_m^*)², so t_j ≤ κ_m²R_j/16. The product of the covering numbers telescopes.
8. *Sections 5.4–5.6.* C₇, c₁ and c₂ are absolute, because the half ball of radius 5σ in Step 1 of Lemma 5.4 does not contain other bumps. The loss of length C λ^{−3/4}τ_k² uses condition (5.1). (5.24) uses λ ≥ 20b and λ ≥ b².

## 4. Quoted theorems and sources

| Reference | Checked |
|---|---|
| [ENV, Theorem 2.20, U)] | opened, arXiv:1612.08052v3: μ(B₁) ≤ c(n)(b + ε̄_β + M) + Γ under a weak-type hypothesis. With ε̄_β = 0, b = M = Γ = 1 and Chebyshev's inequality it gives Theorem A. For ε̄_β = 0 the truncated β-number of Definition 2.1 is the usual one. |
| [AT, Corollary 1.3] | opened, arXiv:1501.01572: as quoted; the "if" part is used |
| [Ga] | opened, arXiv:2201.12307v3. "Further questions": the first two items are quoted correctly; Theorem 1.1 (small constant, div(A∇u) = 0, finite for d = 2), Corollary 1.2 (d − 1 − ε₁), Proposition 1.9 (𝒮 = 𝒵 for C^{1,Dini}) |
| [KZ1, Theorem 1.1] | opened: Minkowski bound and rectifiability of {u = \|∇u\| = 0} up to the boundary |
| [KZ2, Theorem 1.2, Remarks 1.4] | opened: planar example with a bounded infinite set S and θ(r) ≤ α(r) ≤ θ(4r); products with ℝ^{d−2} (fix m4) |
| [KZ3, Section 4] | opened: transformation and extension to the whole ball for C¹ domains |
| [JW, Theorem 1.5, Proposition A.1] | opened, arXiv:2609.17224: as described, for solutions with bounded doubling index |
| [Cai] | opened, arXiv:2405.05044: K ∖ ∪B_i has Minkowski dimension at most d − 1 − ε for quasiconvex Lipschitz domains |
| [Mc] | opened, arXiv:1907.02640, Theorem 1.2 and its corollary for Hausdorff dimension: as stated |
| [AE], [KN] | abstract / introduction: Dini domains, dimension at most d − 2, uniform doubling |
| [C1] | final paper; Theorem 1, Corollary 4, Theorem 5 (a), (b), Corollary 6 and the points with unbounded index for d ≥ 4: as quoted |
| [BJ], [BP], [MV], [ABL], [Tor], [BGRT], [FJK] | through the credits of the target audits; not opened again |
| Bibliographic data | Crossref: [KZ1] with the correction, 373–374; [KZ2]; [KZ3]; [Cai]; [ENV]; [Mc]; [Ga]; [BGRT]; [BP] |

*Questions.* Gallegos asks, for solutions of div(A∇u) = 0 in Lipschitz domains with small constant, whether the upper Minkowski dimension is at most d − 2, and whether the set is (d−2)-rectifiable. Theorem 1 gives counterexamples that are harmonic functions, so both questions are answered. The paper says this correctly and does not claim more.

*Novelty.* Queries on arXiv (sign changes near the boundary, nodal sets and Dini conditions, square Dini conditions, unique continuation and rectifiability at the boundary, doubling index at the boundary): nothing that contains Theorems 1–3. The sentence "As far as we know, all these results are new …" can stay.

## 5. Findings (all MINOR)

**m1 (Section 4.2, wrong pointer).** The relative closedness of ℬ(h) follows from the second statement of Lemma 4.1 (the bound for the index near p₀), not from the last one.
Old: `Let \eqref{eq:sq} hold. The last statement of Lemma~\ref{l:local} shows that $\cB(h)$ is relatively closed in $\partial\Omega\cap B_{1/4}$.`
New: `Let \eqref{eq:sq} hold. By the second statement of Lemma~\ref{l:local} (the bound for the index near $p_0$) the set $\cB(h)$ is relatively closed in $\partial\Omega\cap B_{1/4}$.`

**m2 (Section 1.4, symbols).** The set {∇h = 0} is called 𝒮(h), and the doubling index is called S(h); in the same paragraph both occur next to "S(h)". Rename the set to 𝒮_∇(h) (six places in Section 1.4; see the diff).

**m3 (abstract, wording).** Old: `there are $C^1$ domains, with a normal of modulus of continuity $\omega$, for which`. New: `there are $C^1$ domains whose normal has the modulus of continuity $\omega$ and for which`.

**m4 (Section 1.4, [KZ2]).** "Has infinite 𝓗^{d−2} measure" is trivial for unbounded sets, and it is compared with "locally finite". In [KZ2] the set S is bounded and infinite. Old: `has infinite $\cH^{d-2}$ measure; at these points`. New: `has infinite $\cH^{d-2}$ measure in a bounded set; at these points`.

**m5 (Section 4.3, missing condition).** The distance estimate from Lemma 3.5 needs 4r ≤ r₀. Old: `we get, for $\frac r2\le s\le r\le\frac{\kappa_JR}2$,`. New: `we get, for $r\in\cD_R$ with $4r\le r_0$ and $\frac r2\le s\le r\le\frac{\kappa_JR}2$,`. (The larger s are covered by the next sentence.)

**m6 (Remark 6.1, missing range).** The proof treats only t < σ₀. Old: `where $c_0>0$ does not depend on $t$. Indeed, let $\sigma_{n+1}\le t<\sigma_n$.` New: `where $c_0>0$ does not depend on $t$. For $\sigma_0\le t<\frac18$ this is clear if $c_0$ is small, because the left side is at least $1$. Let $\sigma_{n+1}\le t<\sigma_n$.`

## 6. Form

Author line and pdfauthor are exactly "Curated by Paata Ivanisvili". The acknowledgment sentence occurs once, in an unnumbered subsection. No other names of tools or companies, no e-mail address, no internal jargon. All 23 references are cited. The audited file compiles in three runs without warnings. Abstract and introduction claim nothing beyond the theorems.
