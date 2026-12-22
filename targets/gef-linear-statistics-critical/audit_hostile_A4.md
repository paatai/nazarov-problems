Curated by Paata Ivanisvili

# Hostile audit A, third part: `constructor_A4.md` and `NOTE_completeness.md` (N078)

Audited texts:
- `constructor_A4.md`, md5 d9232c8b0bbfb2260ee14b9376dbb5a8 (Theorems 10, 12, Corollaries 11, 13, Lemmas 22–25);
- `NOTE_completeness.md`, md5 724396a9f538b3e15c0e3dac60f4b24c;
- the three notes added to `constructor_A3.md` (now md5 8d5f0bcd645608ed2e0c31fadfa81d7f). I compared the files: the lines audited in `audit_hostile_A3.md` are unchanged.

The other parts are `audit_hostile_A.md` (Theorems 1–4, Corollary 5) and `audit_hostile_A3.md` (Theorems 6, 7, Corollaries 8, 9). No `blind_*` file was opened. 22 December 2026, Pacific time.

Notation: τ = 1+πs/2 = 1−πβ/2, s = −β; Q^D the law with density ∝ exp(−β∫_Dψ_ε(F̂)dA); η_∞ the bulk value of E ψ_ε(F̂) under Q^D; g = Δh, v = A_++g ≥ 0.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 22 (variance inequality for e^{iφ}-invariant functions) | **VALID** |
| Lemmas 23, 24, 25 | **VALID** |
| Theorem 10 (p'(s) ≥ −C(1+log(1/τ)), so p' is of the exact order log τ at −2/π) | **VALID** |
| Corollary 11 (κ_c < ∞ if and only if log(A_+/(A_++Δh)) is integrable over {Δh < −A_+/2}) | **VALID**, both directions |
| Theorem 12 (p ∈ C^{1,1} locally on (−2/π,0)) | **VALID** |
| Corollary 13 (J_+ strictly convex on (0,κ_c) if Δh has no positive level set of positive area) | **VALID** |
| `NOTE_completeness.md` | **right**; one word to change (N1 below) |
| Notes added to `constructor_A3.md` | right |
| Novelty | new as far as I can tell; the method behind Lemma 22 is known (Section 7) |

No error found. The remarks H1–H4 in Section 4 are small; none of them changes a statement.

## 2. Line-by-line check

**Lemma 22.** ν is finite: V−c_0|ζ|² is plurisubharmonic and invariant, hence ≥ its value at 0. For real f the (0,1)-form ∂̄f has the square length S in the metric (V_{jk̄})^{−1}. Hörmander's theorem in the form with the inverse of the complex Hessian has the constant 1 (test: V = |ζ|², f = |ζ|^{2m}, n = 1: Var = 1, 20, 684 against E S = 1, 24, 1080). The holomorphic functions in L²(ν) form a closed subspace that is mapped to itself by ζ ↦ e^{iφ}ζ, so Πf is invariant, and an invariant entire function is constant. f−u is holomorphic and in L²(ν), so E|u|² ≥ dist(f, holomorphic)² = Var f. ✓

**(3.1), (3.2).** I verified both identities of (3.1) symbolically, treating F, F', F̄, F̄' as independent variables, and by finite differences: ∂̄r = 2ρv̂(𝒟F̂)‾ and ½Δψ_ε(F̂)+θ_ε = 2ρ|𝒟F̂|². The term θ_ε is right. ∂_w∂_{w̄}ψ_ε = ρ and 2∂_wψ_ε = w̄/(|w|²+ε²) give (3.2). ✓

**Lemma 23.** (a) Cauchy–Schwarz with weights β_* and 1/β_* on supp ψ; the term ∫β_*ρ|v̂|² is absorbed by the Hessian. ✓ (b) ∂∂̄log(1+N) lies between 0 and T/(1+N); |Tζ|² ≤ N; N/(1+N)² ≤ ¼, so there is room in "≤ 2". For t < 0 the potential V−tf only gains convexity. The two consequences are right. ✓

**Lemma 24.** (iii) is Lemma 18(a) for ψ_ε. (i) is its derivative at a = 0, localized by continuity. (ii) uses the FKG inequality for the decreasing function (Γ_u)_{00} and the increasing function log u_i. (iv) uses the splitting V = V'+Y. ✓ The directions are right: more negative weight lowers log|F̂| and |F̂|² everywhere.

**(4.2).** From D(z,x) ⊂ D ⊂ D(z,y), monotonicity and the invariance of the law of |F̂| under translations. This gives a *lower* bound for all z and D, also for z outside D, and convergence in the bulk. ✓

**Lemma 25.** (i) For a > 0 the inequality ψ_ε(e^av) ≤ a+ψ_ε(v) makes the error term with ν unnecessary, so no choice of ε is needed here. ∫_{|z|≥ϱ}P{Poisson(|z|²) < n}dA = π(n−∫_0^{ϱ²}P{Poisson(x) < n}dx) = O(ϱ^{1.6}). ✓ (ii) −β+2/π = (2/π)τ; p_ε(−2/π) ≤ p(−2/π) ≤ C is Theorem 4(a) and (4.1). ✓ (iii) The bumps a_{z_i} have disjoint supports in D(0,2ϱ') and height ≤ τ/π, so all weights stay ≤ β' = (2/π)(1−τ/2). Adding the bumps one after the other only increases the factors (Lemma 24(iii)), since the weight already present is ≥ β on D(z_i,ϱ'). The telescoping product is a quotient of two partition functions, both e^{O(ϱ'²)}. M ≥ cϱ'²/R² gives j ≤ CR². ✓ The constant does not depend on ε or β.

**Theorem 10, Step 1.** ∂̄ψ = −M'(x)/(2πx) = −w ✓. 2w ≤ 2·4/(16π) = 1/(2π), so β_t ≥ 1/(2π) on D ✓. supp w ⊂ D for large ϱ ✓. G = |ψ|² does not depend on F, so A_t is a deterministic linear functional of η_t and of E θ_ε, and its derivative is a covariance; ΔG = −∂̄(−4∂G) with |4∂G|² ≤ C_1G gives the second variance bound with the *same* quantity A_t. So the Gronwall inequality is closed. ✓ The start value tends to ∫G+½·0 because ∫ΔG = 0 and η^D → η_∞ on D(z,R). All this is uniform in |z| ≤ R.
**Step 2.** E N ≤ (E√N)^{2/3}(E N²)^{1/3} ✓; Var_P N ≤ R_1² ✓; ¼(3L−3)² ≥ 8L for L = log(1/τ) ≥ 6 ✓. **Step 3.** exponent −3+8−1 = 4 ✓. **Step 4.** P(𝓔^c) ≤ Cτ⁴ against E(f_R)_−² ≤ Cτ^{−2} ✓. R, R_1 depend on τ only; ϱ → ∞ comes last; C does not depend on ε. **Step 5.** monotonicity of η_∞ in β covers τ_0 ≤ τ ≤ ½; (6.3) passes to p; convexity covers −1/π ≤ s < 0. ✓

**Corollary 11.** Monotone convergence gives κ_c = ∫(g/2π)m dA. On {g ≥ 0} the integrand is ≤ Cg(1+log(2+g)), integrable by condition (A). On {g < 0}, 1+(π/2)(θ_1g/2π) = v/A_+, so ½log(A_+/v) ≤ |m| ≤ C(1+log(A_+/v)). ✓
- *"If"*: uses Theorem 10. *"Only if"*: uses Theorem 7 (Theorem 4(b) is enough), because |g| ≥ A_+/2 on the set in question.
- *−Δh = A_+ on a set of positive measure*: the integrand is +∞ there, so κ_c = ∞, in agreement with Corollary 5(b). P_+(4/A_+) is finite, but its left derivative is infinite; there is no linear part, and still J_+(κ)/κ → 4/A_+.
- The criterion is really sharper than Corollary 5. Example: v = e^{−|x|^{−a}} near the only maximum point, a > 0. Then |{v = 0}| = 0, and κ_c < ∞ if and only if a < 2; for a < 2 Corollary 5 gives no answer.
- Łojasiewicz example ✓: K is a compact analytic set of dimension ≤ 1.

**Theorem 12.** λ = 1 for ϱ−R ≤ |ζ| < ϱ, λ = 0 for |ζ| ≤ ϱ−3R ✓. Good circles: for |ξ_0| < R, |a| < 4R the Green function of D(0,6R) is ≥ log(4/3); g(ξ,a) ≤ log(12R/||ξ|−|a||) for |ξ| ≤ 2R ✓. The constant C_* is absolute, so R can be chosen after it ✓. K_z is bounded by an explicit measurable function of F, so the choice of 𝒢_z raises no measurability question. Second term: 4R·2(∫_Dρ|v̂|²)^{1/2}(½m(D))^{1/2} is the stated bound ✓. E_Qm(D) ≤ π(ϱ+1)²+C_εϱ ✓. In (7.1) the constant C(I) does not depend on ε; the ε-dependent part is a boundary term that disappears first (ϱ → ∞, then ε → 0) ✓. A convex function with second differences ≤ Cx² is C^{1,1} ✓. With p'(0) = 0 (Lemma 10) p is C¹ on (−2/π,0].

**Corollary 13.** The jump of P_+' at θ is ∫(|g|/2π)(p'_+−p'_−)(θg/2π)dA. It vanishes on {g < 0} by Theorem 12 (θg/2π > −2/π for θ < 4/A_+), and on {g > 0} because p has at most countably many corners s_i and each {g = 2πs_i/θ} is a null set. So P_+ is differentiable on (0,4/A_+), and J_+' = θ(·) is strictly increasing up to κ_c. ✓ For lower deviations the hypothesis is |{Δh = c}| = 0 for every c < 0.

## 3. Dependence on A, A2, A3
Lemma 18(a) is used for ψ_ε with fixed ε > 0; this is what Section 2 of A3 proves before ε ↓ 0. Theorem 7 is used for the lower bound ½log(A_+/v) ≤ |m| and, through (6.6), in Lemma 25(i). Theorem 4(a) is used twice (Lemma 25(ii), (iii)). There is no circularity: nothing in A, A2, A3 refers to A4.

## 4. Remarks
- **H1.** The list of used results in the head should also contain Lemma 20, Corollary 8(a), Section 11 and the Harnack argument of Lemma 14.
- **H2.** Corollary 11, example: "and this set has area 0" is automatic. If −Δh = A_+ on an open disc and Δh is analytic near the compact set K = {−Δh = A_+}, then the component of the neighbourhood that contains the disc lies in K, and it would be open and closed in ℂ.
- **H3.** Theorem 12: when F is replaced by its Taylor polynomials F_n, say that (f_R)_− ≤ log(1/ε), so that the bound for E_QK_z passes to the limit n → ∞ for fixed ε and ϱ.
- **H4.** Lemma 22: add the reason why e^{−V} is integrable (above).

## 5. `NOTE_completeness.md`
**The answer to the source's remark is complete for h ∈ C²_0, for all t and both signs, with the one exception that the note names.** I checked:
- *The table.* Row 1: `paper/tsirelson-moderate`, Theorem 2, uniform for 0 < t ≤ κ_εr. Row 2: Theorem 2 of A (audited). Rows 3 and 5: `paper/gef-deviations`; row 5 is uniform in r ≥ 1, so it also covers bounded r. Row 4: `gef-linear-statistics-2`. Corollary 9 closes the seams. Lower deviations: replace h by −h, that is, A_+, M_+, J_h by A_−, M_−, J_{−h}.
- *The exception.* For upper deviations it occurs only if h ≤ 0, for lower deviations only if h ≥ 0, and only for t/r³ → ‖h‖_{L¹}/π. Stated correctly. At and beyond the end point the probability of {r n̄ > t} is 0; just below it the event approaches "no zeros in r{h ≠ 0}". For a Jordan domain {h ≠ 0} with piecewise C² boundary without cusps the formula extends to the end point; this needs the short argument G3 in `audit_hostile_A3.md`.
- *The slit disc.* The two numbers do differ. Almost surely no zero lies on the slit, so the hole probability is the one of the full disc, with constant e²/4. For the limit c ↑ ‖h‖_{L¹}/π the limiting measures may charge the slit. Moving a small mass η from the unit circle to a short piece of the slit near a point a ≠ 0 changes the energy by −2eη log(1/|a|)+O(η²) (first variation −2∫δ dν*, δ = η log(1/|a|) on the circle, corrections at 0 and at |w| = √e of order η²), so this limit is smaller than e²/4.
- Points 1–3 and the list of what is not covered agree with the audited theorems.

**N1.** "for irregular sets the answer depends on the speed of convergence": write "can depend". In the proposal for the status line add "except for one-signed h near the largest possible t".

*Notes added to A3.* Note 1: Theorem 1 of Barthe and Cordero-Erausquin (statement and hypotheses checked in the arXiv version) applies to exp(∫b_iŪ), which is plurisubharmonic, of polynomial growth and invariant. So a_L is supermultiplicative also for s > 0, and p(s) = sup_L a_L(s) for all s > −2/π. This shortens the proof of the existence of p for s > 0. Notes 2 and 3 ✓.

## 6. Numerical tests (evidence only)
`code_audit_A/lemma22_check.py`, `out_lemma22.txt`: 12 coefficients, importance sampling, errors in parentheses. In nine cases (β between 0.32 and 0.6, ε = 0.3 or 0.1) Var f ≤ E S ≤ (2β)^{−1}E∫|ψ|²dm for the difference of two averages, for instance 0.0414(3) ≤ 0.0533(2) ≤ 0.1287(3); for f = log(1+N) the inequality Var f ≤ E S is nearly an equality, for instance 0.0952(5) ≤ 0.0982(1). E|F̂(0)|² and E ψ_ε(F̂(0)) decrease in the radius of D, as in Lemma 24. The measured values of p' (`audit_hostile_A.md`, Section 5) show no jump: the difference quotients between s = −0.6 and s = 3 decrease from 5.4 to 0.17 and have the size of (π/4)/(1+πs/2); the first one is affected by the finite radius.

## 7. Literature
- *Lemma 22.* The combination of Hörmander's estimate with the projection onto invariant holomorphic functions is due to B. Berndtsson (Math. Ann. 312 (1998), 785–792, DOI 10.1007/s002080050246) and was developed by D. Cordero-Erausquin (Math. Z. 249 (2005), 401–410, DOI 10.1007/s00209-004-0704-6); credited in Section 9 of A4. A recent parallel use for another model: D. Chafaï, *An optimal Poincaré inequality for the complex Ginibre log-gas*, arXiv:2608.19358 (August 2026). It may be mentioned; it does not contain the results here.
- *References checked:* Barthe–Cordero-Erausquin, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025), 2911–2920, DOI 10.1214/24-AIHP1492; Hörmander 10.1007/BF02391775; Demailly 10.24033/asens.1434; Bolthausen–Deuschel–Zeitouni 10.1007/BF02108336; Bricmont–El Mellouki–Fröhlich, J. Stat. Phys. 42 (1986), 743–798, DOI 10.1007/BF01010444.
- *Searched, 22 December 2026:* 18 more arXiv queries (plurisubharmonic with Gaussian, variance, Brascamp–Lieb; entropic repulsion with zeros; linear part of a rate function; linear statistics of zeros of the Gaussian entire function; pressure of random sections). Nothing on a transition of this kind for zeros of random analytic functions.

## 8. Accepted text for the sheet (to be added when A4 has its blind verdict)
In the theorem "linear part" replace the sentences on κ_+ < ∞ and κ_+ = ∞ by:
```latex
Moreover $\kappa_+<\infty$ if and only if $\int_{\{\Delta h<-A_+/2\}}\log\frac{A_+}{A_++\Delta h}\,dA<\infty$. So $\kappa_+<\infty$ if $-\Delta h$ is
real-analytic near the set where it is maximal, or if $h\in C^4$ and all maximum points of $-\Delta h$ are non-degenerate; and $\kappa_+=\infty$ if $-\Delta h=A_+$ on a set of
positive measure. If $\{\Delta h=c\}$ has measure $0$ for every $c>0$, then $J$ is strictly convex on $[0,\kappa_+)$.
```
In the theorem "free energy" add:
```latex
On $(-\frac2\pi,0]$ the function $p$ is continuously differentiable, $p'$ is locally Lipschitz on $(-\frac2\pi,0)$, and
$-C\bigl(1+\log\frac1{1+\pi s/2}\bigr)\le p'(s)\le\frac12\log(1+\frac{\pi s}2)$ there, with an absolute constant $C$.
```
Main step to add:
```latex
(8) \emph{The size of $p'$ near $-\frac2\pi$.} By duality $\kappa_+=\frac1{2\pi}\int\Delta h\;p'\bigl(\frac{2\Delta h}{\pi A_+}\bigr)dA$, so one needs a lower bound for $p'$. Let $s=-\beta$ and let $Q$ be the law with density
proportional to $\exp(-\beta\int_D\psi_\varepsilon(\hat F)\,dA)$ for a large disc $D$. In the variables $\zeta_k$ its potential $V$ is plurisubharmonic and invariant under $\zeta\mapsto e^{i\varphi}\zeta$. For
functions $f$ with the same invariance H\"ormander's theorem for $\bar\partial$ gives $\operatorname{Var}_Qf\le\E_Q|\bar\partial f|^2$, where the length is taken in the metric $(\partial\bar\partial V)^{-1}$. For the
difference of the averages of $\psi_\varepsilon(\hat F)$ at the scales $4$ and $R$ this is $O(1+\log R)$, also for the tilted laws; hence $\E_Q|\hat F(z)|^2e^{-2f_R(z)}\le CR^C$, $f_R$ the average at scale $R$.
By (6) the mean of $|\hat F|^2$ is at least $\tau=1+\frac{\pi s}2$, and the variance inequality for $\log(1+\int|\hat F|^2)$ shows that in a disc of radius $\tau^{-3}$ the field is not small everywhere,
except with probability $\tau^8$. So $f_R\ge-C\log\frac1\tau$ for $R=\tau^{-8}$, and $-p'(s)\le C(1+\log\frac1\tau)$. The same inequality for $f=\int_D\psi_\varepsilon(\hat F)$ bounds $p''$ on compact
subsets of $(-\frac2\pi,0)$.
```
Bibliography:
```latex
\bibitem{Ber98} B.~Berndtsson, \emph{Prekopa's theorem and Kiselman's minimum principle for plurisubharmonic functions}, Math.\ Ann.\ \textbf{312} (1998), 785--792, DOI 10.1007/s002080050246.
\bibitem{CE05} D.~Cordero-Erausquin, \emph{On Berndtsson's generalization of Pr\'ekopa's theorem}, Math.\ Z.\ \textbf{249} (2005), 401--410, DOI 10.1007/s00209-004-0704-6.
```
In "Still open" delete the finiteness of κ_+ and write "differentiability of p for s > 0".

## 9. Not checked
The refereed versions of the references in Section 7 (Barthe–Cordero-Erausquin: arXiv version only); the constructor's own numerical check.

Final version: Tuesday, 22 December 2026, 03:25 PT.
