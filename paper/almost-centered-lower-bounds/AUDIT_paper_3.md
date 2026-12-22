Curated by Paata Ivanisvili

# Second reading of version 2 of `paper/almost-centered-lower-bounds` (N029)

Tuesday 22 December 2026, started 12:07 PT; first version 12:26 PT; final version 12:30 PT.

- Audited: `/tmp/coord/drafts_N029/main.tex`, md5 b2fb23b79098f1193018d68163934dbb, 26 pages; the same at the start and at the end of the reading.
- Compared with: `main_v1.tex` (version 1, md5 845b7d02c2ee5dffd0579b05c841b990, identical with the file in the paper folder); `targets/almost-centered-lambda/`: `blind_reconstruction_A7.md` (md5 d2e07de7ccaf7c9dd7887a55fb172c9a), errata of `constructor_A7.md`, `audit_hostile_A7.md`, `AUDIT.md` (Part 7); sheet N029.
- The reader is not the writer of version 2 and did not work on this target before. (Earlier today he was the second reader of two additions to `targets/uncentered-balls-sharp`.) Every step of Section 10 was derived again before the source was consulted.

## 1. Verdict

**ACCEPT WITH FIXES: 0 FATAL, 0 MAJOR, 4 MINOR.** The four fixes concern the wording only (Section 5). No proof has a gap, no statement changes.

| Statement | Verdict |
|---|---|
| Theorem 6 (n ≥ 3, p = n/(n−2), Euclidean balls: gain (1+c_nλ) for all f; the order of ε*_K(p,λ) is exactly λ) | correct, proof complete |
| Lemma 10.1 (growth of the flux) | correct, proof complete |
| Lemma 10.2 (number of visits) | correct, proof complete |
| Lemma 10.3 (peaks) | correct, proof complete |
| **Lemma 10.4 (the fluxes add up; new variant)** | **correct, proof complete** |
| **Lemma 10.5 (number of places; uses the variant)** | **correct, proof complete** |
| Lemma 10.6 (a)–(d), Lemma 10.7, (P1)–(P4) | correct, proofs complete |
| Section 10.5 (three classes, conclusion) | correct, proof complete |
| Changed lines, abstract, open problems | correct; two of the four fixes are in Section 1.4 |

## 2. The points named in the order

**Lemma 10.4.** Here Λ ≥ 3, L = Λ+1, and near Y the walk makes one jump of radius Λt.
- The radius ϱ is Borel, between t and 4.5d on Ω, and ϱ ≥ ½δ_t in all three cases.
- (a) The four contributions to the density are complete: the starting ball; δ_Y(z) > 2t (then δ_Y(z)/δ_Y(ξ) is between ⅔ and 2, and δ_Y(ξ) > t); t < δ_Y(z) ≤ 2t (then δ_t(ξ) ≤ 5t); δ_Y(z) ≤ t (then |ξ−y| < Lt for exactly one y, since the open balls B(y,Lt) are disjoint). Lemma 10.2(i) is applied with c₁ = 1, because ϱ ≥ ⅜δ_t(z₀) and the radius of A is ¼δ_t(z₀). Every contribution is at most C(n,Λ)d^(2−n)δ_t(ξ)^(−2).
- (b) *Where Λ ≥ 3 is used.* If the point of Y nearest to z is not y and t < δ_Y(z) ≤ 2t, then |z−y| ≥ 2Lt−2t = 2Λt ≥ 6t. So the jump of radius 3t does not reach B(y,2t), and h_y is harmonic on the ball. If δ_Y(z) ≤ t, then |z−y| ≥ (2Λ+1)t = Λt+Lt, and the next distance is at least Lt ≥ 4t. Hence B(y,2t) is entered only from points with δ_Y > 2t, at a distance > t from y. So h_y(X) is a martingale with values in (0,t^(2−n)] on {τ ≥ 1}; T cannot be equal to τ, because B(y,2t) ⊂ Ω. The numbers: ℙ(τ=0) = (t/d)ⁿ ≤ 16^(−n), |X₀−y| ≤ 3d, |X_T−y| ≥ 7d, and ¾−(3/7)^(n−2) > 0. The next jump has the radius 3t and covers B(y,t). So V ≥ v₀·(uniform measure) with v₀ = c(t/d)^(n−2), and c depends only on n, not on Λ.
- *Conclusion.* v₀ is the same for all y ∈ Y, so the brackets may have any sign. The balls B(y,t) are disjoint and contained in Ω. On the rest of V, f−A_ϱf ≥ −g. Correct.

**Lemma 10.5.** t ≤ R/L is t ≤ d/(4L) for d = 4R; B(x,8d) = B(x,32R) ⊂ B(x,40R); Λ = L−1 ≥ 3. The upper bound for A_tA_(Λt)f(y) uses φ(y,Lt) ≤ Cφ, which needs Lt ≤ R. The factor c of Lemma 10.4 does not depend on Λ, and the term with C(n,Λ)κ₃ is harmless, because L is fixed by n and θ. So N = N(n,θ). Correct.

**Order of the constants.** θ₁ depends on n only. All conditions that the text uses:

| Constant | Conditions | May depend on |
|---|---|---|
| θ | Cθ^q ≤ ¼ (children of a chain without floor) | n |
| L, N, κ₃ = cθ, c₀ | Lemma 10.5, window | n, θ |
| ε | ε ≤ ½; (1−ε)^(2−n) ≤ 2; ε^(2−n)θ large ((P1), second class) | n, θ |
| κ | κ ≤ cθ^(1+q) and κ ≤ κ₃θ^q (Lemma 10.6(b)); κ ≤ cε²θ^(1+q) (Lemma 10.6(c)); κ ≤ θ^q ((P4)); Cε^(−2)κ ≤ ¼ and ε^(−2)θ^(−q)κ ≤ 1 (third class) | n, θ, ε |
| κ₂ | κ₂ ≤ c₀²κ₃ (region); θ^qκ₂ ≤ κ (floor); 8c₀^(−2)θ^qκ₂ ≤ κ (Lemma 10.6(d)); Cκ₂ ≤ ½ (Section 10.4); Cκ₂ ≤ 2^(−n−1) (peaks) | n, θ, ε, κ |

There is no circle. λ₀ and C₁ are fixed before all of them, and C₂, C₃ depend only on n. No constant depends on λ, η or the number of chains.

**Lemma 10.6(c).** With r = ½εδ(z) ≤ εR one has δ(w) ≤ (4/ε)max(|w−z|,r), because 1 ≤ 1/(2ε). So the error term of Lemma 10.1 is at most Cε^(−2)κθ^(−q)φ, for every upper radius r′ ≤ R. Without a floor, φ(z,r) ≥ (C₃+1)θφ implies φ(z,r′) ≥ θφ for all r′ ∈ [r,R]; so z itself belongs to 𝒴_r ∩ U, and δ(z) ≤ r = ½εδ(z), a contradiction. It is essential, and true, that U is the full open ball and not only the part of it near the places. With a floor the bound with θ^(−1) comes from r′ = R. C₂ depends only on n. Correct.

**(P1).** (10.20) at x_(k′) shows that (A) is true at r = ½εδ_k(x_(k′)); so R_(k′) is at most this number. For r < R_(k′) (A) is false for *every* k ≤ k′−1 with x_(k′) ∈ U_k; continuity of S gives the lower bound for S_(R_(k′)). The last inequality is Lemma 10.6(a). Correct.

**The third class.** (10.21) is the condition (A) together with (P1). The balls of the children of one chain are disjoint: otherwise h_i would be both ≥ 4 times and ≤ 2 times its value at x_k. The peak: the mean of f over B(x_k,¼R_k) is at least 2^(−n−1)S, and A_(εδ_i)f ≤ 2ⁿ·2^(−2n−3)H_ih_i(x_k) = 2^(−n−2)S there. Lemma 10.3 is applicable (δ_i is 1-Lipschitz, δ_i ≤ 12R_i on B(x_i,11R_i), ε ≤ ½) and gives CH_i^q(ε²θ^q+κ)φ_i^p. As H_i^q = Cε^(−(n−2)q) = Cε^(−2), respectively Cε^(−2)θ^(−q), the powers of ε cancel. The constant in front of θ^q depends only on n, and this is what makes the choice of θ possible. Correct for every q > 0.

## 3. The rest of Section 10, line by line

- *Reductions.* Continuity in L^p, monotonicity in λ, F^p−f^p ≥ gF^q, continuity of F, g and S: correct.
- *Lemma 10.1.* |u| < 1 because ½ ≤ |(1−λ/4)θ+U/4| ≤ 5/4; z(0) = (1−λ/4)^(2−n) because the ball does not contain the origin; the root β with cλ ≤ β < (n−2)/2; the sign of 𝖫ψ on the three intervals; T ≥ 2, so that (0,1) ⊂ (0,T−1). In the averaging step ½R > 8ϱ > e²ϱ and (e+1)ϱ < 4ϱ. Correct.
- *Section 10.2.* The formulas (10.10), (10.11), (10.13): the last one by dominated convergence, since v is bounded and |·|^(2−n) is locally integrable. The value of Γ_r at |y| = r/2 is positive for all n ≥ 3 (n = 3: 0.625). In Lemma 10.2(ii) ⅔−⅛ ≥ ½ and 1−2^(2−n) ≥ ½. Correct.
- *The floor.* Φ is continuous, because δ⁰ has a positive lower bound. If s > 0, then s < ½c₀ by the estimate in the proof of (d); so W is not empty, and (d) is consistent.
- *Lemma 10.6(b).* δ ≥ t₂ also if some place exists at a scale t < sR, because then it is a place at the scale sR, too. The sets E_a cover U, since δ ≤ 2R there. Lemma 10.5 is applied with t = 2a ≥ sR. This is the only place where 1/β occurs.
- *Selection.* None of (N), (D), (A) is true for r ≤ r_f(x); (D) is true for all large r, uniformly on Z₀. The conditions are closed in r, so r_m(x) exists. The pair is quiet by continuity. (P2)–(P4): correct; in (P4) the maximum in (D) is attained at some r′ < R, because θ₁ < 1.
- *First and second class.* Correct. In the second class the factor 2 between nested chains excludes nesting within one dyadic level, and the window gives comparable radii.
- *Conclusion.* 𝒯 is a finite sum, so ½𝒯 can be absorbed. η → 0 by monotone convergence. Correct.

## 4. Changed lines, abstract, open problems

- A comparison of the two files shows exactly the eleven changes of `REVISIONS.md` and nothing else; the new section is identical with `section_critical.tex`.
- Abstract: the new last sentence is correct. It has 1822 characters.
- Section 1.2: the list of the orders for ellipsoids agrees with Theorem 3, Theorem 6 and the companion paper [CLI]. Section 1.3: the addition on Korry's theorem is correct. The sheet N029 has a sketch of the proof of Theorem 6, item (xvii), so the last sentence of Section 1.3 is correct.
- Section 11, (2): agrees with the sheet and with `AUDIT.md`, Part 7.
- No sentence of version 1 that was kept is made wrong by Theorem 6.
- House style: author line and pdfauthor as required; the disclosure sentence occurs exactly once; no internal words, no names, no addresses.

## 5. Fixes (each old text occurs exactly once)

1. **MINOR, Section 1.4.** The flux is defined in Section 10.1 with the supremum over all larger radii; the introduction says "average".
   - Old: `We call $r^{n-2}$ times the average of $f$ over $B(x,r)$ the flux of $f$ at $(x,r)$.`
   - New: `We call $r^{n-2}$ times the supremum of the averages of $f$ over the balls $B(x,r')$, $r'\ge r$, the flux of $f$ at $(x,r)$.`
2. **MINOR, Section 1.4.** Only the lower bound for β is proved in the paper.
   - Old: `where $\beta$ is of the order $\lambda$. By a stopping time argument`
   - New: `where $\beta\ge c\lambda$. By a stopping time argument`
3. **MINOR, proof of Lemma 10.6(a).** The reference to (10.2) is not needed; the last step was not written.
   - Old: `follow from $\delta\le\max(R,|\cdot-x|)$, and with \eqref{eq:exponents} they give $h\ge\theta\vp(2R)^{2-n}$ on $U$.`
   - New: `follow from $\delta\le\max(R,|\cdot-x|)$, and they give $h\ge\theta\vp(2R)^{2-n}=2^{2-n}\theta S_R(x)$ on $U$.`
4. **MINOR, Section 10.4.** The limit r → 0 uses the continuity of g.
   - Old: `Since (N) is false for all small $r$, $g(x)\le C\kappa_2F(x)\le\frac12F(x)$, and so $F(x)\le2f(x)$.`
   - New: `Since $g$ is continuous and (N) is false for all small $r$, $g(x)\le C\kappa_2F(x)\le\frac12F(x)$, and so $F(x)\le2f(x)$.`

## 6. Numerical test of the variant (evidence only)

`code_audit3/walk104.py`, output `code_audit3/walk104.txt`: the walk of Lemma 10.4 with d = 1, 80 000 to 240 000 walks in each case.

| n | Λ | t | points | (b): visits of B(y,t), times (d/t)^(n−2), smallest and largest value over y | (a): v·\|B₁\|·max(dist(·,Y),t)², smallest and largest value over the dyadic shells |
|---|---|---|---|---|---|
| 3 | 3 | 1/16 | 1 | 0.126 | 0.13, 6.8 |
| 3 | 3 | 1/16 | 8 | 0.111, 0.130 | 0.12, 6.5 |
| 3 | 3 | 1/32 | 20 | 0.103, 0.139 | 0.12, 6.8 |
| 3 | 9 | 1/40 | 6 | 0.108, 0.129 | 0.11, 6.8 |
| 4 | 3 | 1/16 | 10 | 0.015, 0.051 (only 7 to 24 visits per point) | 0.03, 2.0 |

For n = 3 the number of visits per point does not depend visibly on the number of points or on Λ, as (b) says. For n = 5 there were too few visits (at most one per point) for a conclusion.

## 7. Not checked

Sections 2–9 (unchanged; two paper audits of version 1), except Section 7.3, which Theorem 6 uses for the upper bound and which is correct. No new search of the literature was made.

## 8. Result

The four fixes were made by the reader and are in `code_audit3/fixes.diff` (against the draft; `patch -p1` in a folder with the draft `main.tex` gives the new file exactly). The whole merged paper was then read once from the beginning to the end; the older sections fit with the new one. New `main.tex`: md5 948c8af9454ddfb83addc4a506f440ac, 26 pages, three runs without errors, warnings, undefined references, overfull or underfull boxes. It is version 2 in `paper/almost-centered-lower-bounds/`; version 1 is kept there as `main_v1.tex`, `main_v1.pdf`.
