Curated by Paata Ivanisvili

# Paper audit 4 (hostile), version 2 of `paper/sqg-gradient-growth` (problem N165)

22 December 2026, 02:13 PT – 03:21 PT. Read for context: STATUS.md, REVISIONS.md (state of 02:10 PT), `targets/ROLES.md`, `targets/sqg-gradient-growth-2/AUDIT.md`. `AUDIT_paper_3.md` was not opened.

**Versions.** The audited file is `main.tex` with md5 c0fbe144fc208141b42b19e5fcb8d285 (11 pages). At 03:00 PT, before this report was finished, both audits were merged; the folder now contains `main.tex` with md5 077bc4faf5dbc00844b0e69fe63b63f2. That merge used my `fixes.diff` of 02:35 PT and a draft of this report with empty fields. This is the final report; it replaces that draft, and the verdict and the fixes are the same. The merged version was checked separately, see Section 8.

## Verdict: ACCEPT WITH FIXES (version c0fbe144…); the merged version 077bc4fa… can be accepted as it is

**FATAL 0, MAJOR 0, MINOR 5.** All statements are correct as printed and all proofs are complete. The five fixes concern credit, references and wording. They are in `code_audit4/fixes.diff` (tested: three runs, no warnings, 11 pages). All five are in the merged version.

Optional, not needed for acceptance: Theorem 2 can be improved to **G_𝕋(M) = G_ℝ(M) for every M > 0**, with a complete proof in `code_audit4/optional_equality.diff` (against the merged version 077bc4fa…; tested, 12 pages, no warnings). It needs a second check before it is used. See Section 5.

## 1. The statements, derived again

| statement | correct | proof complete | remarks |
|---|---|---|---|
| (2.2), scaling; ⟨{ψ,Θ},Θ⟩ = ⟨{ψ,Θ},ψ⟩ = 0 | yes | yes | |
| Lemma 2.1, (2.4), (2.5) | yes | yes | constants ½δ, log(1/δ), 2 recomputed |
| Lemma 2.2 | yes | yes | commutator r_δ = u·∇Θ_δ−φ_δ*(u·∇Θ), sign and size checked; "mean zero" is not needed |
| Proposition 3.1 | yes | yes | see 1.1 |
| Lemma 3.2, (3.5) | yes | yes | A(t)² ≥ 1−6ρ/π−2κt ≥ 0.80; no smallness of κ itself is used |
| Lemma 3.3 | yes | yes | sign checked by hand and numerically |
| Lemma 3.4 | yes | yes | see 1.1 |
| Remark 3.5 (1) | yes | yes | T³ ≥ c₂M, so log T ≥ c log M and κT = (c₂/(M log T))^{1/2} |
| Remark 3.5 (2), κ = 0 (**not checked before**) | yes | yes | Lemma 3.2 holds for all t, because I and H are conserved; (3.9) holds with right side 0; Lemmas 3.3 and 3.4 do not use κ |
| Theorem 2 | yes | yes | see 1.2; can be improved, Section 5 |
| Theorem 1 | yes | yes | upper bound: cited theorem on ℝ², then Theorem 2 |
| (5.1), Lemma 5.1, (5.2), (5.3) (**new text**) | yes | yes | see 1.3 |
| Theorem 3 (a) (**new proof**) | yes | yes | see 1.3 |
| Theorem 3 (b) (**new proof**) | yes | yes | see 1.3; Fix 5 adds a clause |

**1.1. The torus.** Points at which an error would be fatal, and the result.
* *Symmetry class.* σΘ∘R solves the equation if Θ does, because the bracket and Λ^{−1} give σ²·σ. The three maps have σ = 1, 1, −1. In 𝒴 the frequencies are k₁ even, k ≠ 0; so |k| = 1 only for (0,±1), and |k| ≥ 2 otherwise.
* *Order of constants.* C₁ in ∫_B|Δ_Tα| ≤ C₁ρ^{1/12}T contains only ‖u‖₄ ≤ C and ‖∇α‖_{3/2}; it does not depend on ρ. Then ρ, μ, c₂, T₁, M₀ are fixed in this order. There is no circle.
* *Choice of x\*.* −∫_{N₁∪N₂}Δ_Tα ≥ (8/5−3/5)πT and |N₁∪N₂| ≤ 2π² give −Δ_Tα(x\*) ≥ T/(2π).
* *Lemma 3.4.* α = arg sin(z/2) is well defined modulo π on S∖{O}; α = π/2 mod π exactly on L; the branch α₀ on S∖(L∪{O}) has values in (−π/2,π/2) and vanishes at P₁, P₂. For 1 ≤ m ≤ J the image of N̂_m contains a point with a = πm > π/2 and a point with a ≤ πm+π/2−T/(2π) ≤ π/2, because πJ ≤ T/(2π). This is the only place where J enters. N̂_m ⊂ E_m gives strict inequalities at both ends of the lifted segment, so the crossing point is interior. The two halves of L are treated separately, as necessary (the projection of ℓ₀ is all of L).
* *Section 3.6.* n ≥ J/2 > 1 points on a segment of length π/2 have two at distance ≤ (π/2)/(J/2−1); between them Θ(T) ≤ μ/2, at them ≥ 3μ/2. With K = T, δ = T^{−10}: κTK log(1/δ) = 10c₂, TK²δ^{1/2} = T^{−2}, Kδ = T^{−9}. If the gradient exceeds T at some time ≤ T, (3.11) is trivial since c₁ < 1.

**1.2. The plane.** (4.1): the terms with n+1 derivatives of w cancel, the others are bounded for n ≥ 3; the continuity argument in σ and the compactness of [0,1] are correct, and the second bound uses the first one with n+1. (4.5) for iξ^⊥/|ξ|: |v/|v|−k/|k|| ≤ (||v|−|k||+|v−k|)/|k|; at v = 0 the difference is 1 ≤ 2|k|. Σ_k(1+|k|)^{−4} and Σ_k|k|(1+|k|)^{−4} converge in ℤ². Error: F = r₂·∇a+u[θ^σ]·r₃+r₁, recomputed. C′ does not depend on R. The limit in Step 5 gives the bound on a full period square.

**1.3. Section 5 (printed proofs not read by any earlier checker).**
* (5.1): the identity g(x)·(g(x)−g(x+z)) = ½(|g(x)|²−|g(x+z)|²)+½|g(x)−g(x+z)|², added for ±z, gives ½Λ|g|²+½D with D = (2π)^{−1}∫|g(x)−g(x+z)|²|z|^{−3}dz. Correct, also numerically.
* Lemma 5.1 (i): −2g(x)·∫(1−η_r)|z|^{−3}∇_zf(x+z)dz = +2g(x)·∫∇((1−η_r)|z|^{−3})f(x+z)dz; no boundary term at infinity (O(R^{−2})). The choice of r gives |g|³ ≤ (8πC/c²)mD.
* Lemma 5.1 (ii), (5.2): the kernel of ∇^⊥Λ^{−1} is z^⊥/(2π|z|³) for the convolution ∫K(z)f(x+z)dz (sign recomputed from Λ^{−1} = (2π|x|)^{−1}*). The symbol of ∂_ju_i is −ξ_jξ_i^⊥/|ξ|. The passage from 𝒮 to periodic functions through τ(ξ) is correct; τ(0) = 0 also follows from continuity. Cauchy–Schwarz: ∫_{|z|<2r}|K|²|z|³dz = Cr. Checked numerically on exponentials.
* Theorem 3 (a): −Σg_ig_j∂_ju_i ≤ |∇u||g|² ≤ C₃‖θ₀‖_∞D by the two parts of the lemma with exponents ⅓ and ⅔. φ = ‖g‖_∞² is Lipschitz, a maximum point exists in both cases (T), (R), and φ′ = ∂_t|g|²(x̄,t) at points of differentiability, because φ−|g(x̄,·)|² has a minimum there. Data with non-zero mean are covered.
* Theorem 3 (b): f = ¼+ς−½ς², range [−5/4,3/4]; f′² = (1+ς)(1−ς)³ ≤ 27/16 with equality at ς = −½; Λ∇θ₀(x̄) = (4/3)g₀; ∂₂u₁ = ∂₁u₂ = M/8 at x̄; −2g₁g₂M/8 = (M/8)|g₀|². Growth rate M/8−4/3 > 0 exactly for M > 32/3. For ℝ² Theorem 2 applies, because θ₀ has mean zero.

## 2. The quoted theorems, compared with the sources

The data of all journal references were compared with Crossref; no error.

| source | used for | result |
|---|---|---|
| KNV (arXiv v1, page 2) | quotation, (1), well-posedness on 𝕋² | quotation exact; opposite sign of u, as the paper says |
| Miao–Xue (v6), Theorem 1.1 | upper bound on ℝ² | ν > 0, α ∈ (0,2), θ₀ ∈ H^m(ℝ²), m > 2; solution in C([0,∞);H^m); C depends only on α, ν. As quoted. Remark 1.1 there compares with "[20]"; that number belongs to a survey which contains no double exponential bound, so it is a misprint for KNV, and the paper's reading is right |
| Dabkowski–Kiselev–Silvestre–Vicol, Section 3 | upper bound on 𝕋² (not used in a proof) | m(r) = c/r satisfies (1.2), (1.3) with α = 1 and (1.10); then δ(B) = cκ/B, ω_B(a) ≥ ½γc log(aB/(cκ)), so B ≤ C‖∇θ₀‖_∞e^{C‖θ₀‖_∞} for ‖θ₀‖_∞ ≥ 1. The claim, and "not stated there", are correct |
| Choi, Main Theorem 2 | history | θ₀ ∈ 𝒮(ℝ²), every γ > 1. As quoted |
| Constantin–Vicol, Theorem 2.5, Section 3 | credit for Theorem 3(a) | (2.9) is Lemma 5.1(i) for 𝒮; with (3.10)–(3.16) there small ‖θ₀‖_∞ gives (a). Correct |
| Constantin–Córdoba–Wu; Córdoba–Córdoba | history; maximum principle | correct (through the quotations in KNV and Miao–Xue; the papers were not accessible) |
| Guo–Luo (v2), (3.27), (3.28), (4.12), Section 5 | "G is unbounded" | β = 1, q = ∞: ‖∇θ₀‖_∞ ≲ ελ^{2/p} (from the definitions (3.5), (3.6) at t = 0), main part of ∇θ(T) ≈ ε^{−1}λ^{2/p}, remainder C_εN^{−1/2}λ^{2/p}; quotient ≳ ε^{−2}. Correct on both domains; no rate is given |
| Jeong–Kim, Remark 4.3 (same number in the journal) | "G is unbounded" | stated on 𝕋²; Remark 1.1 there says that ℝ² is possible: Fix 2. The limit κ → 0 needed for the deduction is routine |
| Silvestre (preprint), Theorem 1.1 | the same on 𝕋² | correct; the paper calls it unrefereed |
| Kiselev–Nazarov; He–Kiselev, Theorem 1.1 | history | correct (He–Kiselev: sup_{t≤T}‖∇²θ‖_∞ ≥ e^{γT}) |
| Drivas–Elgindi–Jeong, v3 of 2 December 2026 | credit | Theorem 3.10, its use of Theorem 2.5, the counterexample to Theorems 1.1 and 2.5, the open status of Theorem 2.2, Theorems A.8, A.9 and Lemma 3.9: all as described. One sentence of the credit paragraph is too favourable to the paper: Fix 1 |
| Stein, Chapter III, Section 1 | kernel of the Riesz transforms | standard |

## 3. Novelty

The abstract and the introduction claim nothing beyond the theorems. The lower bound c(M/log M)^{1/2} is called new "as far as we know". My searches found no lower bound for G and no comparison of the torus with the plane: five web searches, and the papers citing KNV whose title or abstract contains "gradient growth", "lower bound", "norm inflation", "double exponential", "sharp" or "growth" (about 60 titles; two further queries were refused by the server). The mechanism is credited correctly to Drivas–Elgindi–Jeong. Upper bound and part (a) are declared as known.

## 4. Fixes (`fixes.diff`; all MINOR)

1. Section 1.3, credit. The paper lists "a winding identity without boundary terms" as its own addition. In the proof of [DEJ, v3, Theorem A.9] the stream function also vanishes on the boundary, by odd symmetry, so the boundary term of Theorem A.8 is zero there too. The real difference is that no map to an annulus is needed. New: "We also use the winding identity \cite[v3, Theorem~A.8]{DEJ} in a form for the strip itself, without a change of variables (Lemma …)".
2. Section 1.3. The result of Jeong and Kim is stated for the torus; the plane is mentioned in their Remark 1.1. Both are now cited.
3. Section 1.4. The winding angle in Lemma 3.3 is counted clockwise (there is a minus sign in the lemma). Inserted: "counted clockwise and".
4. Section 4, first paragraph. The mean value is called a, and so is the approximate solution a(x,t) later in the same proof. The mean value is now b.
5. Proof of Theorem 3(b). The transport term in (5.3) vanishes at x̄ only because ∇|∇θ₀|²(x̄) = 0. This is now said.

House style: author line, pdfauthor, Acknowledgments sentence and layout are as required. The PDF in the folder had the same text as my build.

## 5. Optional: G_𝕋 = G_ℝ (`optional_equality.diff`)

**Statement.** G_𝕋(M) = G_ℝ(M) for every M > 0. It replaces Theorem 2; the abstract, Sections 1.2–1.5 and the ends of the proofs of Theorems 1 and 3(b) are adapted.

* *G_𝕋 ≤ G_ℝ without the factor 2.* Let b be the mean value of θ₀ and ϑ₀ = θ₀−b. The datum on the plane is bχ_S+χ_Rϑ₀ with S = R⁴. For |x| ≤ R² it is the convex combination (1−χ_R)b+χ_Rθ₀, so its modulus is ≤ M. The approximate solution is bχ_S+ϑ^{χ_R(x)}(x,t). New error terms: bΛχ_S, norm ≤ C(log S)^{−1/2}; b u[ϑ-part]·∇χ_S and b u[χ_S]·∇(ϑ-part), both O(1/log R), because |u[χ_S](x)| ≤ C|x|/(S log S) for |x| ≤ S/2 (∇χ_S is odd); u[χ_S]·∇χ_S = 0 (radial).
* *G_ℝ ≤ G_𝕋.* The solution on the plane is cut off by χ_R and repeated with a large period L. On the cell, |Λf_L−Λf| ≤ C‖f‖₁L^{−3} by (2.4), and u[f_L] → u[f] near the support, as a Riemann sum. The same L² comparison (Lemma 4.1 of the diff) gives the convergence.

The proof is complete and I have checked every line; it needs a second reader, since I am its author. No open question of the paper is answered by it.

## 6. Numerical evidence

`code_audit4/checks.py`, output `results.txt`; `simulate.py`, output `simulation.txt`. Nothing of this is used in a proof.

* All constants of Lemma 2.1, Lemma 3.2, Sections 3.4, 3.6 and Theorem 3(b), symbolically or with 30 digits: correct.
* Lemma 3.3 for 8 random stream functions of the class (3.1): error 4·10^{−13}, sign included.
* Lemma 3.4 for a time-dependent flow of this class, T = 60: the largest winding is 29.8 (needed: T/(2π) = 9.55); L contains points of Φ_T(N) with the labels 1, …, 10 (the lemma gives J = 3); all neighbouring points with different labels are separated by Φ_T(L).
* (5.1) at one point for a random trigonometric polynomial: relative deviation 10^{−5}. (5.2) on exponentials: deviation 6·10^{−5} from the symbol, from the truncation of the integrals.
* Spectral solution of (2.1) with the datum (3.2), ρ = 0.3, κ = 3·10^{−4}, T = 24: ‖Θ^⊥‖₂² ≤ 2.3 (bound 8πρ = 7.5); the identity of Lemma 3.3 along trajectories holds up to 0.6 % at all printed times. Small scales are not resolved in this run, so it says nothing about the gradient.
* The two new estimates of Section 5: |u[χ_S](x)|·S log S/|x| stays bounded for S = 10, …, 10⁴; ‖Λf_L−Λf‖_{L²(Q_L)}·L² is nearly constant for L = 12.8, 25.6, 51.2.

## 7. Files

| file | md5 |
|---|---|
| audited `main.tex` | c0fbe144fc208141b42b19e5fcb8d285 |
| merged `main.tex` (checked in Section 8) | 077bc4faf5dbc00844b0e69fe63b63f2 |
| `code_audit4/fixes.diff` (against c0fbe144…) | a0ba1e1a0e200663a50e233dddf404c7 |
| `code_audit4/optional_equality.diff` (against 077bc4fa…) | 3c8c08ffda6737032d7e31492a2365e2 |
| `code_audit4/checks.py` | f403e9ad25a749aff10e9b5b640779ad |
| `code_audit4/results.txt` | 04acd7c8546d626c9ef949e5bae43866 |
| `code_audit4/simulate.py` | d717848704602340c0b38dbab3871791 |
| `code_audit4/simulation.txt` | 8281a32c65364647238eda51000d5539 |

STATUS.md records the md5 fadabd8c21d675d619f0b73a2eddbf80 of the draft of this report and says that the file with the proof of G_𝕋 = G_ℝ is not in the folder. Both entries are outdated by the present files; I have not edited STATUS.md.

## 8. The merged version (md5 077bc4faf5dbc00844b0e69fe63b63f2), checked 03:02 PT

Compared with the audited version it contains exactly seven changes: my five fixes, word for word, and two others.
* Section 1.3, Guo–Luo: "(3.5) and (3.6) at the time 0" is added to the list of formulas. Correct, and better than before: these definitions give the bound for ‖∇θ₀‖_∞, which the deduction needs.
* Entry [Sil]: "preliminary version of 14 December 2026", "not refereed; automated assistance disclosed by the author". Correct: this is the date of the file (creation date and server date), and Section 1.3 of the preprint contains the disclosure.

No statement, proof or number is changed. The file compiles without warnings (11 pages), and `main.pdf` has the same text as my build. FATAL 0, MAJOR 0, MINOR 0.
