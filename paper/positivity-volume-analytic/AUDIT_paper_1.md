Curated by Paata Ivanisvili

# Paper audit 1 — `paper/positivity-volume-analytic/main.tex` (problems N084 and N227)

- **Audited file:** `main.tex`, 781 lines, 16 pages, md5 `702c0ccbf4d0fd6356742217fc712f26` at the start (16:25 PT) and at the end (16:51 PT); it did not change.
- **Date:** Monday 21 December 2026, Pacific time. First version 16:45 PT; this version 16:51 PT.
- **Read:** `RULES_PAPER.md`, `PROMPT_NOTE3.md`, `targets/ROLES.md`, the paper, `STATUS.md`, `AUDIT.md` and the hostile audit of the target (context only). **Not opened:** files of a second auditor of this paper; the blind reconstruction.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 14 (#1–#14, 18 replacements in `code_audit1/fixes.diff`).

All theorems are correct as printed. The proofs are complete, with one wrong range in a quotation of a lemma (#1), which is repaired by changing two numbers. The credit to the preprint of Wang is accurate; the fixes make the comparison more precise and add three credits to older papers.

| Statement | Correct as printed | Proof | Remarks |
|---|---|---|---|
| Theorem 1 (eigenfunctions, real-analytic metrics) | yes | complete | #4, #5: two sentences of explanation |
| Theorem 2 (round spheres) | yes | complete | lift (8.3) also checked by computer algebra |
| Theorem 3(a) (harmonic functions, lower bound) | yes | complete after #1 | #2: definition of β |
| Theorem 3(b) (examples) | yes | complete |  |
| Theorem 4 (harmonic polynomials, exact order) | yes | complete | degree exactly N is respected |
| Theorem 5 (local theorem) | yes | complete | constants depend only on n; #3: wording |
| Lemma 3.1, (3.2)–(3.4) | yes | complete | constant uniform in the frequency; tested on exact solutions |
| Lemmas 4.1, 4.2, 4.3 | yes | complete |  |
| Lemma 5.1, Proposition 5.2 | yes | complete |  |
| Lemma 7.1, Proposition 7.2, (F1)–(F3) | yes | complete |  |
| Lemma 8.1, Proposition 8.2 | yes | complete | three sides of the rectangle recomputed |
| Lemmas A.1, A.2 | yes | complete | recursion recomputed |

## 2. Issues (all MINOR)

| No. | Place | Issue |
|---|---|---|
| #1 | §6.2, proof of Theorem 3(a) | Lemma 3.1 is used outside its range. The lemma is about functions on B(0,6) and radii in (0,4]; after rescaling it gives the monotonicity of N_u on (0, 2/3) only, but the proof uses the radii 0.6 and 0.9 and says "on (0,1)". The statement used is true (classical for harmonic functions). Repair: use the radii 0.55 and 0.65. |
| #2 | §1.1, definition of β | The doubling exponent is defined for closed balls, but it is used throughout for the open ball 𝔹. With suprema both cases are covered, and β is exactly N_u log 2 in the notation of (1.1). |
| #3 | Theorem 5 | ε₀ was fixed in §2.2 (and Lemma 7.1 uses that number), but the theorem introduces it again by "There are ε₀ > 0 and c > 0". |
| #4 | Lemma 7.1, first step | "By analyticity and compactness" hides the only argument for the uniform radius of analyticity. One sentence is enough: joint analyticity in the point and in the frame, and compactness of the orthonormal frame bundle. |
| #5 | §7.2, statement (D) | The source has the exponent C₉√λ + C₁₀ and not a√λ. The additive constant is harmless for λ ≥ 3; the text should say so. |
| #6 | Abstract and §1.3 | "but they are complete" can be read as a judgement on the preprint of Wang, which the paper has not examined. Neutral wording. |
| #7 | §1.3, credit to Wang | (i) The relation between N_u and β is missing, so the reader cannot compare (1.1) with Theorem 3. (ii) The preprint contains detailed proofs (43 pages); the word "claims" needs the explanation that they have not been checked here. (If somebody of the project has checked them, delete the clause.) |
| #8 | §1.3, "The method" | Two missing credits. (i) For n = 2 the decomposition into layers in each of which the growth doubles, with a contribution cδ² of a layer of width δ to the area of {u > 0}, is in [NPS, §2] (Lemma 2.6 and the proof of Theorem 2.3); the paper credits the layers only to [LPS]. (ii) The one-variable step (Lemma 4.3) is a variant of [DF, Proposition 5.1]. |
| #9 | §1.3, comparison with Wang | Wang uses Logunov's theorem, but his Appendix A (Theorem A.1) gives a new proof of it in ℝⁿ. Without this remark the comparison is one-sided. |
| #10 | §1.5, "Manifolds and scales" | The question about the wavelength scale is asked in [NPS, §7.2]; only the answer is credited. |
| #11 | Abstract | C_n is not explained in the abstract. |
| #12 | §1.3, inner radius | The bound of [CM] is not the best one claimed: Charron (arXiv:2608.01345, 2 August 2026, unrefereed) has λ^(-1/2)(log log λ)^(-1/2) for n = 3 and λ^(-1/2)(log λ)^(-(n-3)/2) for n > 3. |
| #13 | §1.1 | The range of λ is missing in the bound of [NPS, Theorem 1.4]; the expression is not defined for λ ≤ e. |
| #14 | References | [Iv]: "in this repository" has no meaning in a stand-alone PDF; same form as in the other papers. [Lo]: version number, as for the other arXiv entries (Theorem 1.2 was checked in v3). |

### Exact replacements

Every old text occurs exactly once in the audited file (checked by a script). Together they are the file `code_audit1/fixes.diff` (`patch -p1` inside the paper folder). Test in /tmp: the patched file compiles in three runs without warnings and without overfull or underfull boxes; 17 pages (the last six lines of the references move to page 17).

**#1**, line 478. Old:

```latex
By Lemma~\ref{lem:frequency}, in the Euclidean case and rescaled, $\cN_u$ is nondecreasing on $(0,1)$ and $r(\frac12\log H_u)'=\cN_u$. So
\[
\cN_w(2)=\cN_u(\tfrac14)\le\cN_u(0.6)\le C\log\frac{H_u(0.9)}{H_u(0.6)}\le C(1+\beta(\B,u)) ,
\]
because $H_u(0.9)\le C\max_{\overline\B}|u|^2$ and $H_u(0.6)\ge cM_u(\frac12)^2$, as in \eqref{eq:HM}.
```

New:

```latex
By Lemma~\ref{lem:frequency} for the Euclidean metric, applied to the functions $u(\frac\varrho6x)$ with $\varrho<1$, the function $\cN_u$ is nondecreasing on $(0,\frac23)$, and $r(\frac12\log H_u)'=\cN_u$ there. So
\[
\cN_w(2)=\cN_u(\tfrac14)\le\cN_u(0.55)\le C\log\frac{H_u(0.65)}{H_u(0.55)}\le C(1+\beta(\B,u)) ,
\]
because $H_u(0.65)\le C\max_{\overline\B}|u|^2$ and $H_u(0.55)\ge cM_u(\frac12)^2$, as in \eqref{eq:HM}.
```

**#2**, line 70. Old:

```latex
Here the doubling exponent of a continuous function $u$ on a closed ball $D$ is
\[
\beta(D,u)=\log\frac{\max_D|u|}{\max_{\frac12D}|u|} .
\]
```

New:

```latex
Here the doubling exponent of a function $u$ that is continuous on the closure of a ball $D$ is
\[
\beta(D,u)=\log\frac{\sup_D|u|}{\sup_{\frac12D}|u|} .
\]
```

**#3**, line 438. Old:

```latex
Let $n\ge3$. There are $\eps_0>0$ and $c>0$, depending only on $n$, such that
\[
\bigl|\{w>0\}\cap B(0,2)\bigr|
```

New:

```latex
Let $n\ge3$, and let $\eps_0=\eps_0(n)$ be the number fixed in Section~\ref{ss:class}. There is $c>0$, depending only on $n$, such that
\[
\bigl|\{w>0\}\cap B(0,2)\bigr|
```

**#4**, line 513. Old:

```latex
By analyticity and compactness there are $R_g\in(0,\inj(M))$ and $C_g$ such that, for all $p$ and all bases, the entries of $g^{(p)}$ extend holomorphically
```

New:

```latex
Its entries are real-analytic functions of the coordinates and of the basis, and the set of all orthonormal bases of the tangent spaces of $M$ is compact. So there are $R_g\in(0,\inj(M))$ and $C_g$ such that, for all $p$ and all bases, the entries of $g^{(p)}$ extend holomorphically
```

**#5**, line 543. Old:

```latex
This is \cite[Theorem~4.2(ii)]{DF}, which holds for all smooth metrics and in every dimension; it is also quoted in \cite[(1.6)]{NPS}.
```

New:

```latex
This is \cite[Theorem~4.2(ii)]{DF}, which holds for all smooth metrics and in every dimension; the exponent there is $C_g\sqrt\lambda+C_g'$, and $C_g'$ can be absorbed because $\lambda\ge3$. The estimate is also quoted in \cite[(1.6)]{NPS}.
```

**#6 (a)**, line 48. Old:

```latex
our proofs follow the same scheme, but they are complete and do not depend on it.
```

New:

```latex
our proofs follow the same scheme, but they do not use its results.
```

**#6 (b)**, line 144. Old:

```latex
Our proof of the lower bound is complete and does not use any statement of \cite{Wa}, but it follows the same scheme.
```

New:

```latex
Our proof of the lower bound does not use any statement of \cite{Wa}, but it follows the same scheme.
```

**#7 (a)**, line 140. Old:

```latex
These statements correspond to the two parts of Theorem~\ref{thm:harmonic}
```

New:

```latex
Since $N_u=\beta(B,u)/\log2$, these statements correspond to the two parts of Theorem~\ref{thm:harmonic}
```

**#7 (b)**, line 140. Old:

```latex
They appear in version~2 of the preprint (22~September 2026); version~1
```

New:

```latex
They appear in version~2 of the preprint (22~September 2026), with detailed proofs, which we have not checked; version~1
```

**#8 (a)**, line 144. Old:

```latex
who used them for the volume of nodal sets. The compactness argument
```

New:

```latex
who used them for the volume of nodal sets. For $n=2$ a decomposition of the disc into annuli between which the variation of the argument of the analytic function with real part $u$ doubles, with a contribution of at least $c\delta^2$ to the area of $\{u>0\}$ from an annulus of width $\delta$, is already used in \cite[\S2]{NPS}. The compactness argument
```

**#8 (b)**, line 146. Old:

```latex
Bounded doubling at scale $1/K$ is proved by an argument on lines (Lemmas~\ref{lem:line} and~\ref{lem:doubling}).
```

New:

```latex
Bounded doubling at scale $1/K$ is proved by an argument on lines (Lemmas~\ref{lem:line} and~\ref{lem:doubling}); the case of one variable is a variant of \cite[Proposition~5.1]{DF}.
```

**#9**, line 146. Old:

```latex
\cite{Wa} uses for this step the uniform lower bound of Logunov \cite[Theorem~1.2]{Lo} and a classical
```

New:

```latex
\cite{Wa} uses for this step the uniform lower bound of Logunov \cite[Theorem~1.2]{Lo}, for which \cite[Appendix~A]{Wa} contains a new proof in $\R^n$, and a classical
```

**#10**, line 160. Old:

```latex
For the round sphere $\Sn^2$ the last question is answered in \cite[Corollary~D]{Iv}.
```

New:

```latex
For the round sphere $\Sn^2$ the last question was asked in \cite[\S7.2]{NPS}, and it is answered in \cite[Corollary~D]{Iv}.
```

**#11**, line 48. Old:

```latex
for which the fraction is at most $C_n(\log\lambda)^{1-n}$. We also prove
```

New:

```latex
for which the fraction is at most $C(\log\lambda)^{1-n}$, where $C$ depends only on $n$. We also prove
```

**#12**, line 134. Old:

```latex
whose centre is a point at which $|f|$ attains its maximum in this domain. These results
```

New:

```latex
whose centre is a point at which $|f|$ attains its maximum in this domain; an unrefereed preprint of Charron (arXiv:2608.01345) claims a larger radius. These results
```

**#13**, line 62. Old:

```latex
On surfaces with a smooth metric they proved the lower bound $a/(\log\lambda\sqrt{\log\log\lambda})$, $a=a(g)>0$, for the fraction
```

New:

```latex
On surfaces with a smooth metric they proved, for $\lambda\ge3$, the lower bound $a/(\log\lambda\sqrt{\log\log\lambda})$, $a=a(g)>0$, for the fraction
```

**#14 (a)**, line 750. Old:

```latex
companion paper, 2026, in this repository (\texttt{paper/local-asymmetry-sharp}).
```

New:

```latex
companion paper, 2026 (\path{paper/local-asymmetry-sharp/main.pdf} in the same repository).
```

**#14 (b)**, line 753. Old:

```latex
arXiv:1605.02589.
```

New:

```latex
arXiv:1605.02589v3.
```

## 3. The proofs: what was re-derived

Every display was recomputed by hand. Only the points at which something could go wrong are listed.

**§2.** (g2) on a ray gives h(tθ)θ = θ, hence h(0) = I and h = dr² + r²b_r with b_r(ξ,ξ) = h_ij(rθ)ξ_iξ_j for ξ ⟂ θ; this gives (2.1). (E1) and (E2) have scale-invariant constants, because Δ_h has no term of order zero and r ≤ 6. (E3): for B(x,r) ⊂ B(0,6) the coefficients are holomorphic at distance r/4 ≤ 3/2 from the ball, and 6 + 3/2 < 8. The overlap argument is right: the intersection is convex and invariant under conjugation, so it contains Re z.

**Lemma 3.1.** Recomputed: D_t = P − (n−2)D + R exactly; (P−R)_t = −2(n−2)P + O(ε)(P+R); (e^{(n−2)t}(P−R))_t = (−(n−2) + O(ε))E_t. The integration is legitimate because E_t ≥ 0 and ε(t) increases, so ∫εE_s ds ≤ ε(t)E(t). This is the point that makes the constant independent of the size of the frequency. Then D_t = 2P + O(ε)D and (log N)_t ≥ −Cε₀r by the Cauchy–Schwarz inequality. Test: exact separated solutions for metrics of constant curvature ±k² (n = 3, 5; degrees 1 to 10⁴; `check_frequency.py`): the infimum of (log N)_t/(k²r) on (0,4] stays between −3.1 and 0.04 for all degrees. For negative curvature it is negative, so the correction factor e^{C₀ε₀r} is needed.

**(3.3), (3.4).** All balls lie in B(0,4), the integrals run over (2,3). Correct.

**Lemma 4.1.** (i) Harnack's constant for |z| ≤ 1/2 in |z| < 3/4 is 5. (ii) On the boundary of Ω_{3c/4}(I) every factor of P is at least c/4; F/P is estimated at t₁ from below; the conformal maps depend continuously on t₁ ∈ I. Correct.

**Lemma 4.2.** The negation gives sequences K_k ≥ 1; the proof does not use K_k → ∞, so a bounded sequence is covered (then μ may have atoms; an atom at t₀ ∈ (−1,1) would give a simple zero of T_∞ at t₀, which the parity argument excludes). T_k is continuous on the closed rectangle R⁻. The weak-* limit of the boundary values suffices, because harmonic measure of a rectangle has a density in L¹. A zero of α has even order, so |S(t₀−iε)| ≥ cε⁻², against |S(t₀−iε)| ≤ μ(Q)/ε + C. The identity v(t) = lim v(t−iε) uses that all ζ* lie in the closed upper half-plane and that the approach is from below. The averages of v_k converge because ζ ↦ ∫_J log|t−ζ|dt is continuous. Contradiction: −1/40 ≤ c₀ ≤ −1/8. Correct.

**Lemma 4.3.** log|1+ξ| ≤ Re ξ + |ξ|² (even with |ξ|²/2). Near zeros cost at most 1/2 each, far zeros at most 2ϱ²|t−ζ*|⁻² in the comparison with S₀(t−2iϱ). U is positive and harmonic, so it dominates its Poisson integral over Im z = −2ϱ, and |S₀(−i)| ≤ m. Inequality (4.2) was tested for random symmetric zero sets (10 000 tests, no violation).

**(R), (5.1)–(5.3).** Transversal term at most 0.0035δ; −0.49/3 + 0.02 = −0.143 < −1/8; 3·3.9 + 0.04 = 11.74 < 12.

**Lemma 5.1.** Order of the choices: ε → ε′ (with n) → L = max(12, C/ε′) → T′, K₀ from Lemma 4.3 with A′ = 16nA. No circle. All real points have norm at most 2.06, so they lie in the domain of V. The cone over Θ_x fills at least half of the unit ball, the Remez constant is (4n·2)^j, and |y| ≤ A/K gives the factor 2^{−j}.

**Proposition 5.2.** √2ρ₁ < c₁ϱ/2. ϱ and η are fixed after C₂(n); then 2C₂K₁ ≤ K/40 for K ≥ 160C₂log C₁. Harnack's inequality is applied to m⁺ − v in B(x,2r₁), where constants are harmonic because there is no zero order term. The gradient on B(x⁺,r₁/2) needs only B(x,7r₁/2). Correct.

**Theorem 5.** The radii used for (R) stay in the closure of J_j, since (4+η)δ < 5δ. (R) reduces to (n/2)log(1/(ηδ)) + C ≤ ηK, which (6.2) gives. Layers that are not good satisfy δ_j ≤ C₄(j+2)2^{−j}. Case 1: {N* < 2^{j₀}} is an initial interval of [1,2) of length at least 1/4, hence contains 1.24. Case 2: 1 − 1/4 − 1/4 remains, the number of good layers is at most C log(3+N(2)), and Hölder's inequality is used in the right direction.

**Dependence of the constants in Theorem 1.** n → ε₂, c₁, C₁, C_H → ε₀, C₀ → ϱ, η → c_*, κ′ → T → c₂ → C₃, C₄, j₀ → c of Theorem 5. Then Λ = 40/c₁(n); then (M,g) → R_g, C_g, a_g, r_g → η_g → a₁ → a. No constant depends on λ, p, r or f, and there is no circle.

**Lemma 7.1.** (7.2) follows by comparison with (Λ²−|y|²)/n. m ≤ (Λ²/n)η_g²(1+m). Lemma A.2 with q = r²λ and radius Λ gives the extension to |z| < 40 with bound 2C₁. In the two-constants step the lines stay in |z| < 30 < 40 and the real points in B(0,30) ⊂ B(0,Λ). ψ^{n−2} = φ₁² and div(φ₁²∇(F/φ₁)) = φ₁ΔF − FΔφ₁ = 0 (n ≥ 3 is used). The map y ↦ κ⁻¹y is an isometry onto (T₀, ĝ(0)), so (g2) is Gauss' lemma. (7.1) holds with 3/4 and 5/4 in place of 1/2 and 3/2.

**Proposition 7.2.** M_w(4) ≤ 2 max over B_g(p,6r), M_w(1) ≥ ½ max over B_g(p,r/2), 8r = 2⁴·r/2, 1 + log 4 < 3, and 4r = (4/3)r′ ≤ 0.77η_g < r_g. Correct; N_w(2) ≤ C_g√λ.

**§7.3.** (F3) is the ground state identity; χ/f is Lipschitz because f is bounded below on the closed ball of radius τ′. Case 1: B_g(y,R/4) and B_g(p,R/4) lie in D. Case 2: the balls B_g(p_i,σ) are disjoint (distance of the centres > 2σ) and lie in D. All R < inj(M) and all λ ≥ 3 are covered.

**Lemma 8.1.** ϱ² + (z−x₁)² has no zero for Re z < x₁, so the branch exists; for n = 3 the singularities (·)^{−1/2} at the corners are integrable. The printed bounds for the three sides were recomputed and tested for n = 3,…,9 (`check_paper.py`; the ratio to the printed bound is at most 1.000). Direct integration without the contour deformation (n = 3,…,6, x₁ ≤ 3, 2 ≤ |x′| ≤ 9): |U| ≤ 8.7, although exp exp 3 = 5·10⁸.

**Proposition 8.2, Theorems 3(b), 4, 2.** 1 + e² < 9 and e^{9R} = N^{9/10}; the projection to degree j has norm at most C(1+j)^{n−2}. P has degree exactly N for all but one ε. β(𝔹,P_N) ≤ (4/3)N ≤ (2/3)β. The recursion in (8.3) terminates and gives harmonic homogeneous polynomials (60 cases by computer algebra); the eigenvalue on 𝕊ⁿ is N(N+n−1).

**Appendix A.** (1−1/m)^{−m} ≤ 4 for m ≥ 2; the coefficient of N_{k+1} on the right is (4n²C_Gε/(k+2))(kC_a+1); the three sums are at most 2C_a²(k+1)!Λ₀^k, 2C_a k!Λ₀^k and 2k!Λ₀^k. The induction starts with N₀ ≤ 1, and N_k < ∞ after the preliminary dilation. Correct.

## 4. Citations

| Reference | Opened | Result |
|---|---|---|
| [NPS] arXiv v2 | yes | quotation from §7.4 exact; (1.3), (1.6), Theorems 1.4, 1.5, 2.2, 6.1, Lemmas 3.3, 3.4, (6.3), (6.4), §§5, 6.2 as cited |
| [Na] archived page | yes | Problem 1, quotation exact |
| [Wa] v1, v2 | yes | see Section 5 |
| [DF] | yes (text of a scan) | Theorem 4.2(ii): max over B(x,α) ≥ e^{−C₉√λ−C₁₀} max over B(x,2α), α < a₆h, every compact smooth M (#5); Propositions 5.1, 5.11; (7.9) and Corollary 7.10 for quasi-symmetry |
| [Ma] v4, [Ma2] v5 | yes | Theorem 1.2 and §5; Theorem 1.3 with (1.4) for R < λ^{−1/2}, Theorem 1.7 on spheres: as cited |
| [CLMM] v1, [CM] v2 | yes | Theorem 1.2 (C¹ metrics; for r < λ^{−1/2} the minimum is the second term); Theorem 1.1: as cited |
| [GM] v4, [LM] v1 | yes | §4.3.3 (belief about a factor λ^{−ε}); §3.7 (question in ℝⁿ): as cited |
| [LPS] v1, [Lo] v3 | yes | Definition 6.1, Lemma 6.5, §7, Proposition 4.2, Appendix C; Theorem 1.2: as cited |
| [GT] | text of a copy | Theorems 6.2, 8.17, 8.20, 9.11: numbers and hypotheses right; 6.15 (Fredholm alternative) from lecture notes that quote it |
| [BG] | through two later papers | form (4n·vol W/vol E)^j confirmed |
| [Iv] | yes | Theorem A (all closed smooth surfaces) and Corollary D(ii) (radii comparable to λ^{−1/2} on 𝕊²): as cited |
| [Al], [Ca], [GL], [MN] | no | bibliographic data only |

The bibliographic data of all 15 entries with a DOI agree with the DOI register (which has no title for [GL]). All 19 entries are cited, and all references resolve.

## 5. The preprint of Wang (arXiv:2609.11444)

Two versions exist (v1: 10 September 2026; v2: 22 September 2026, 43 pages); there is no later one on 21 December 2026.

- **Theorem 1.6 (= 6.1) of v2:** B = B(p,1) ⊂ ℝⁿ, n ≥ 3, u ≢ 0 harmonic in B, u(p) = 0: |{u>0} ∩ ½B| ≥ c_n(log(1+N))^{1−n} with N = log₂(sup_B|u|/sup_{½B}|u|). The paper states exactly this in (1.1).
- **Proposition 6.6 of v2:** harmonic u_R in ℝⁿ, u_R(0) = 0, N_R → ∞, |{u_R>0} ∩ B_{1/2}| ≤ C_n(log(1+N_R))^{1−n}. The paper states exactly this. The average over 𝕊^{n−2} and the contour deformation in §8.1 are the ones of this proposition, as the paper says.
- **Version 1** has nothing on positivity sets. The credit to Greilhuber, Logunov and Sodin is in the acknowledgements and in §6 of v2. The quotation "No result for general variable-coefficient equations is asserted here" is exact.
- **Not in the preprint:** eigenfunctions (they occur only in the historical part), metrics other than the Euclidean one, harmonic polynomials with P(0) > 0. So "new" for Theorems 1 and 2 and "follows by short arguments" for Theorem 4 are fair.
- Lemma 2.1 of v2 is the mechanism of Lemma 4.2, as the paper says. For the lower bound of the logarithmic gradient on a set of positive measure Wang uses Proposition 3.2 (Logunov's theorem) and Theorem 1.3 (upper bound for the nodal volume), as the paper says; see #9.

I compared the preprint with the paper; I did not check its proofs.

## 6. Search for missed work

arXiv (author pages of Greilhuber, Logunov, Mangoubi, Wang; about 15 word searches, sorted by date), three web searches, the 25 most recent works citing [NPS] in a citation index (three opened, because the title left a doubt). No bound better than λ^{−(n−1)/2} for the fraction on all balls was found for n ≥ 3, and no earlier answer to Nazarov's problem on harmonic polynomials apart from the preprint of Wang. Found and used: Charron 2026 (#12). For information, no change proposed: a preprint of April 2026 on random eigenfunctions (arXiv:2604.22567) reports forthcoming work of Logunov and Nazarov on quasi-symmetry at fixed scale for smooth closed *surfaces*; the companion paper mentions it, and it does not concern n ≥ 3.

## 7. Writing

Author line, PDF metadata and the unnumbered Acknowledgments subsection are exactly as prescribed; no other mention of tools, no e-mail address. Title and abstract claim nothing beyond the theorems: "best possible for this class of manifolds" is what Theorem 2 gives, and §1.5 says what is not known (single manifolds, radii, smooth metrics). The audited file compiles without warnings; no overfull or underfull boxes; no undefined symbol except the points in #2 and #11; no unused macro, no uncited reference. The letter M denotes the manifold and the function M(r); this is clear from the context.

## 8. Not done

The proofs of the preprint of Wang were not checked. [Al], [Ca], [GL], [MN] were not opened. The numerical checks are evidence only; the paper contains no computation.

## 9. Files

`code_audit1/fixes.diff` (md5 `62977e628099861c735467c0c726485a`), `code_audit1/check_paper.py`, `code_audit1/check_frequency.py`, `code_audit1/output.txt`.

Last revision: 16:51 PT, 21 December 2026.
