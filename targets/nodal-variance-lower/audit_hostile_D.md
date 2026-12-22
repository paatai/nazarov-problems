Curated by Paata Ivanisvili

# Hostile audit D — target `nodal-variance-lower`, fourth file (Theorems D, E, F)

Audited: `constructor_A4.md`, md5 `829282203fb0a0a31396692008af3cd4`, unchanged from the start (01:40 PT) to the end of this audit (Tuesday, 22 December 2026). Statements also in `blind_statements_D.md` (md5 `eef652b3bfe18769de4be60e0825f05a`). `blind_reconstruction_D.md` was not opened.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Lemma 3.1 (second moment of the density for Hilbert–Schmidt perturbations) | **VALID** |
| Lemma 4.1 (change of the count along a path, deterministic) | **VALID** |
| Lemma 4.2 (change of the count, random) | **VALID** |
| Lemmas 5.1, 5.2, 5.3, 5.4 (plane waves) | **VALID** |
| **Theorem D** (i), (ii) | **VALID**. Part (i) is known (fix F1). |
| **Theorem E**: inequality (1.1) and both consequences | **VALID**. The consequences are conditional, as stated. |
| **Theorem F** | **VALID** |
| Credits, remarks, sheet text | fixes F1–F5, all minor. No proof changes. |

I tried to break every step and found no gap. The proofs are short and use only standard facts. Novelty: Theorem D (ii), inequality (1.1) and Theorem F in this generality are new as far as I can tell (Section 6).

## 2. The five points of the task

**1. Lemma 3.1 and the degrees of freedom.**
- *Every eigenvalue.* The second moment of the density of N(0,1+σ) with respect to N(0,1) is (1−σ²)^{−1/2} and is infinite for σ ≥ 1. The lemma controls every eigenvalue, because it assumes ‖B‖_op ≤ 1/8. Then ‖S‖_op ≤ 1/4+1/64 < 3/10. So all variance ratios lie between 0.7 and 1.3. Smallness of the Hilbert–Schmidt norm is not used for this.
- *Constants.* ‖S‖_HS ≤ (17/8)‖B‖_HS and (17/8)² < 5; −½log(1−x) ≤ x for 0 ≤ x ≤ 3/4. Correct.
- *Absolute continuity.* It is needed for the law of the whole process. This holds: W is determined by the variables W(e_i), and the martingale of partial products is bounded in L².
- *Restriction to B_R.* The fields F_a and F_{a′} restricted to B_R have mutually singular laws if a ≠ a′ (a plane wave is determined by its values in a disc). The file does not claim equivalence of these laws. It compares F_a with F′ = W((1+B)h_x), B = PβP, and shows separately that F′ and F_{a′} are close in B_R. This is the right order of steps.
- *O(R) degrees of freedom.* ‖B‖²_HS ≤ (2M+1)‖β‖²_∞ ≤ 9R‖β‖²_∞, computed in L²([0,2π);ℂ), which is the complexification of the real space H. The tail is not exponentially small for a general a. It is O(R^{−9}) for the square of the norm, because only finitely many derivatives of a and β are used. This is enough: Lemma 4.2 loses a factor R², and (R^{−9})^{1/2}R² → 0. Uniformity is needed only for the family β = (a_{s+τ}/a_s)^{1/2}−1, τ → 0, with s fixed, or for β_ε. Both families are bounded in every C^k.

**2. Theorem D (ii).**
- *Lipschitz.* Lemma 5.2 proves |ν(a)−ν(a′)| ≤ C‖√a−√a′‖_∞ with a constant that depends only on bounds for a, a′. The reason is that at the zeros of Y the Jacobian is ∂_tU·det∇²U, so only the size of the difference of the fields enters and not the size of the difference of the gradients. So s ↦ ν(a_s) is Lipschitz on [0,1].
- *Measurability.* {s : n′(s) exists and is not 0} is a Borel set for a continuous n. The theorem says only that the set of good s contains such a set. Correct.
- *From the derivative to the liminf.* The proof takes τ = R^{−1/2} for every large real R, so it gives the liminf over all R. The boundary terms add up to at most 2R (both mean counts lie in [νπR²−2R, νπR²]), against (π/2)|n′(s)|R^{3/2}. The cost exp(50R‖β‖²_∞) is bounded. Correct.
- *Part (i).* The set of functions w with ‖w−A cos(x₁+φ)‖_{C¹} < A/10 for some A, φ is open and has probability one under the limit law. So the portmanteau theorem gives N(r;F_{b_i}) = 0 with probability tending to one. Lemma 5.1 is uniform in a, so ν(b_i) ≤ o(1)+2/(πr). Correct.

**3. Theorem E.**
- *Constant.* R‖β_ε‖²_∞ ≤ CRε². Correct. The inequality holds for 0 < ε ≤ ε₀ and all R ≥ 1; it is useful for ε² ≲ 1/R.
- *First-order term.* No property of the first derivative is used. If b has the mean m ≠ 0, then 1+εb = (1+εm)(1+ε′b′) with b′ = b−m and ε′ = ε/(1+εm), and ν does not change under multiplication by constants. So one may assume m = 0. If ν is differentiable at 1, the derivative is 0 (Remark 3 of the file). If it were not 0 in some direction, the hypothesis would hold and the bound would even be cR³.
- *First consequence.* With K = (2C+1)/c_* and ε² = K/R: Ce^{CK}(Var)^{1/2} ≥ (c_*K−C)R = (C+1)R. Correct, for all large R.
- *Second consequence.* R_i = Kε_i^{−2}. Correct.

**4. Theorem F.**
- *Every level.* The gain comes from dilation: 𝔼N_ℓ(R+2;F)−𝔼N_ℓ(R;F) ≥ c₁R with c₁ > 0 for every ℓ. It needs only that a unit disc contains a component with positive probability. This is true for every ℓ, because the Cameron–Martin space is dense in C¹ of the closed unit disc (the Fourier transform of a compactly supported distribution is real-analytic and cannot vanish on the set {ρ > 0} of positive measure). So the density of components is positive for every ℓ, and its derivative with respect to the dilation is never 0. No level is exceptional.
- *Moments and non-degeneracy.* (1.2) gives five derivatives in L², hence C³ paths. The law of (F,∇F)(x) is non-degenerate, because an absolutely continuous measure is not supported on a line. If Var N_ℓ = ∞, there is nothing to prove, and 𝔼N_ℓ < ∞ by Lemma 4.2.
- *Order of the constants.* The constant C of Step 4 depends only on ρ and ℓ, because ‖B‖_op ≤ 1/8 bounds the moments of F″ uniformly in L. So one fixes c₁ and C, then L with Cr_L ≤ c₁/4, then R ≥ R₀(L). Correct.
- *Covered:* the Bargmann–Fock field; ρ smooth with rapid decay; the Cauchy covariances (1+|x|²)^{−a/2}, 0 < a < 2; kernels q = (1+|x|²)^{−β/2}, β > 1; densities with jumps in the angle only.
- *Not covered:* singular spectral measures (all plane waves); densities with a jump in |ξ|, such as the uniform measure on a disc or an annulus; (1−|ξ|²)₊^s with s ≤ 1; densities with a strong singularity at a point ξ ≠ 0; dimensions d ≥ 3.

**5. Novelty and what may be claimed.** Sections 6 and 7.

## 3. The proofs, step by step

| Step | Check |
|---|---|
| 3.1, functional | N(R;F′) is the same functional of W^B as N(R;F_a) is of W. 𝔼X(W^B) = 𝔼X·L is finite, since X, L ∈ L². |
| 4.1, setting | A component of {u = ℓ} contained in B_R is a component of Z_t = {u_t = ℓ} ∩ closed(B_R) that does not meet ∂B_R, and conversely (a compact relatively open piece of {u = ℓ}). |
| 4.1, Step 1 | The vector field exists: normal direction in the interior, tangential direction near Z_t ∩ ∂B_R, where ∂_τu_t ≠ 0. The equation is affine in X, so a partition of unity works. The flow preserves ∂B_R. |
| 4.1, (a), (b) | Jacobian ±∂_tu·det∇²u ≠ 0. Extremum: ±1. Saddle: two arcs are re-paired; two closed components become one, or one becomes one or two; if a component that meets ∂B_R is involved, there is at most one closed component before and after. So the change is at most 1. |
| 4.1, (c) | Jacobian ∂_tu·∂_τ²u ≠ 0. The arc is a graph with g(0) = g′(0) = 0, g″(0) ≠ 0, ∂_tg ≠ 0. Contact from inside changes at most one component, contact from outside none. |
| 4.1, several events at one time | The discs are disjoint, and the outside parts are isotopic with matching end points. So the changes can be made one after the other. |
| 4.2, genericity | Azaïs–Wschebor, Proposition 6.5 (compact parameter set, C² paths, bounded density) and Theorem 6.2 (Gaussian, C¹ paths, non-degenerate, no degenerate zeros) are used with their exact hypotheses. I read both in the authors' text. |
| 4.2, linear in κ | At a zero of Y the entry ∇∂_tU is multiplied by ∇U = 0. The conditional mean of V = U₁−U₀ is at most Cκ and its variance at most κ². Boundary: at most CκR. |
| 5.1 | Faber–Krahn with eigenvalue 1; sandwich with areas πr²; the zeros of F_a on ∂B(x,r) have mean at most 2r, because \|ξ\| = 1. G(r) ≤ ν ≤ G(r)+2/(πr). |
| 5.3, HS norm | ℋ ⊕ iℋ = L² orthogonally, for the antilinear involution h ↦ conj h(·+π). So real and complex Hilbert–Schmidt norms agree. Confirmed numerically (`operators.py`). |
| 5.3, tail | \|J_k(r)\| ≤ (e/4)^{\|k\|} for \|k\| ≥ 2R, r ≤ R. In a product coefficient of order > 3R one factor has order ≥ 2R (exponential) or > R (coefficient). Sum: O(\|k\|^{−5}). |
| 7, (7.1) | f ↦ f_λ is a unitary group; its generator is −(1+D) on the maximal domain. Signs checked. |
| 7, (7.2) | A locally absolutely continuous function has derivative 0 almost everywhere on its zero set. This removes the frequencies where ρ = 0. |
| 7, (7.5) | Convolution kernel in L² composed with multiplication by an L² function; ‖φ(·/R)‖² = R²‖φ‖². So ‖B‖²_HS does not depend on R. Confirmed numerically. |
| 7, Step 3 | The three terms are right. The third one is uniform in \|x\| ≤ R, because φ = 1 on B₂. Numerically (R/2)·sup_x‖h_x^λ−(1+B)h_x‖ decreases to r_L (Bargmann–Fock; L = 10: 1.45, 1.31, 1.25 for R = 8, 16, 32, limit 1.18). |

## 4. Required fixes

**F1 (credit, Theorem D (i)).** Part (i), and the statement that ν is not constant, are known. Kurlberg–Wigman (Adv. Math. 330 (2018)) prove that the constant is continuous for weak-* convergence of spectral measures in the closed unit disc (Theorem 1.3) and that it is 0 for measures on two antipodal points (Lemma 3.5) and for the measure on the four points ±1, ±i (Theorem 1.5 (3)); Corollary 1.4 is the consequence that all values in [0,c_max] are attained. In Section 12 replace "*New as far as I can tell:* Theorem D;" by "*Known:* Theorem D (i) (Kurlberg–Wigman 2018, Theorem 1.3 and Lemma 3.5). *New as far as I can tell:* Theorem D (ii);".

**F2 (credit, method).** Section 12 says that the Chapman–Robbins inequality is used for component counts in Beliaev–McAuley–Muirhead 2022, Theorem 2.15. This is not so. They bound the total variation distance (Pinsker's inequality for about 4R independent Gaussian variables) and use a lemma of Chatterjee (their Lemma 2.27). For the plane wave they change the level ℓ ≠ 0 by multiplying the field by ℓ/(ℓ+a), that is, they multiply the spectral measure by a constant. Theorem D is this argument with a non-constant factor. (The same correction was fix G2 for part A of this target.) Replace the first sentence of "Known" by: "The scheme is that of Beliaev–McAuley–Muirhead, Probab. Math. Phys. 3 (2022), 105–144, Theorems 2.7 and 2.15: change a parameter on which the mean count depends, and bound the distance of the two laws. Their parameter is the level (for the random plane wave variance ≥ cR³ at levels ℓ ≠ 0 where the mean density has a non-zero one-sided derivative), and the distance is the total variation. The Chapman–Robbins inequality replaces this step here."

**F3 (Remark 2 of Section 8).** "while q decays only like |x|^{−1} along the coordinate axes" is not right as written. On the axes themselves q decays rapidly: for x₂ = 0 the integral of √ρ over ξ₂ is a smooth even function of ξ₁. For fixed x₂ ≠ 0 it has a jump at ξ₁ = 0, and q(x₁,x₂) decays like 1/|x₁|. Replace by "while q decays only like |x|^{−1} in strips along the coordinate axes".

**F4 (Remark 3 of Section 8).** "So the argument for Theorem D cannot give more than R² for a = 1" needs a second-order expansion, which is not known. Replace by "So the argument for Theorem D cannot give R³ for a = 1 if ν is differentiable there, and not more than R² if ν(1+εb)−ν(1) = O(ε²)".

**F5 (sheet text, Section 14).** Add in the theorem on spectral densities that the distribution ξ·∇√ρ is a function; add the reference to Kurlberg–Wigman; do not call the plane-wave remark a result on the variance. My version is in Section 7.

## 5. Additions of the auditor (not required; each needs a second look before it is used)

**A1 (a criterion that is contained in the proof).** Let a ∈ 𝒜 and let b be smooth, real, π-periodic with liminf_{τ→0+}τ^{−1}|ν(a+τb)−ν(a)| > 0. Then Var N(R;F_a) ≥ cR³ for all large R. *Proof:* take β = (1+τb/a)^{1/2}−1 and τ = R^{−1/2} in the proof of Theorem D. ∎ Theorem D (ii) is the application of this criterion at the points where n′ ≠ 0.

**A2 (excursion sets).** Theorem F holds also for the number of components of {F ≥ ℓ} contained in B_R, and Theorem D for the number of nodal domains and of components of {F_a ≥ 0}. *Proof.* In Lemma 4.1 let Z_t⁺ = {u_t ≥ ℓ} ∩ closed(B_R) and count its components that do not meet ∂B_R. The isotopy of Step 1 preserves Z_t⁺. A maximum changes the count by 1, a minimum not at all. At a saddle two components merge or one splits, or nothing changes; the case that a component meets ∂B_R is treated as in the file. At a point of contact with ∂B_R at most one component starts or stops to meet ∂B_R; pieces that are cut off at ∂B_R meet ∂B_R. So the change is at most 1 in all cases, and Lemma 4.2 follows. Step 1 of Theorem F uses the function ℓ+¼−|x|². At ℓ = 0 the closed nodal components correspond to the nodal domains that they bound from outside, so the number of positive nodal domains in B_R has the mean ½𝔼N(R;F_a). ∎

**A3 (upper bound for the same fields).** The fields F_a satisfy Assumption 1 of Beliaev–McAuley–Muirhead 2025 (the support of the spectral measure is a circle; K and its derivatives are O(|x|^{−1/2})). Their Theorem 4 gives Var ≤ CR^{7/2} for squares. So for the fields of Theorem D (ii) the exponent lies between 3 and 7/2 (disc and square, respectively).

**A4 (size of the effect; heuristic).** If ν is differentiable at a with derivative b ↦ (1/2π)∫m b dθ, the component of order 2 in the Wiener chaos expansion of N(R;F_a) has variance ≈ (32/3)R³·(1/2π)∫(ma)²dθ. For squares of side S replace (32/3)R³ by 1.89·S³ (average over directions). With the measured derivative at 1+0.5cos2θ this gives Var/S² ≥ 1.3·10^{−5}·S plus a constant, in agreement with the table in Section 9 of the file (0.0043, 0.0063, 0.0100 for S = 101, 202, 404).

## 6. Novelty

*Searches (22 December 2026):* full texts of Beliaev–McAuley–Muirhead 2018, 2020, 2022, 2024, 2025, Kurlberg–Wigman 2018, Nazarov–Sodin 2020, McAuley 2026 (arXiv:2601.04002), Gass–Marinucci–Peccati–Pistolato–Stecconi 2025 (arXiv:2512.17076), Gass 2025 (arXiv:2501.07356), Estrade–Fournier 2020; web searches for non-isotropic waves, spectral measures and variances of component counts.

- *Theorem D (ii):* I found no lower bound for the variance of the nodal count of non-isotropic plane waves, and no earlier example of a field that satisfies the assumptions of Theorem 1 of Nazarov–Sodin and has a nodal count with a variance of larger than volume order. Known before: Var ≥ cR³ for the isotropic wave at levels ℓ ≠ 0 (Beliaev–McAuley–Muirhead 2022, Theorem 2.15, Corollary 2.17). For the nodal length the corresponding effect is understood: the second chaos vanishes for waves with an isotropic gradient covariance (Gass 2025, Section 1.3) and not in general. The step from the level to the spectral measure is natural; the technical novelty is moderate.
- *Theorem E:* new; conditional.
- *Theorem F:* new in this form. In the plane it overlaps with items (3) and (8) of the sheet N225 and with Beliaev–McAuley–Muirhead 2024, Theorem 1.3. New are the use of dilations, the absence of any decay condition, and a proof of one page.
- Nazarov–Sodin 2020 (variance ≥ n^σ on the sphere) is not improved.

## 7. What may be claimed on the sheets

**N225 (Q2).** The following text compiles on a copy of the sheet without overfull lines. The item numbers continue those of the sheet as of 01:50 PT (items (11), (12) for the parts B and C of this target). Bibliography: P. Kurlberg, I. Wigman, Adv. Math. 330 (2018), 516–552, DOI 10.1016/j.aim.2018.03.026, arXiv:1707.00766.

```latex
\begin{quote}
\textbf{Partial result (Q2, plane; the spectral measure as a parameter).}

For a smooth positive function $a$ on the unit circle with $a(-\xi)=a(\xi)$ let $F_a$ be the centred stationary Gaussian field on $\R^2$ with
\[
\E F_a(x)F_a(y)=\frac1{2\pi}\int_0^{2\pi}a(\theta)\cos\bigl(\xi(\theta)\cdot(x-y)\bigr)\,d\theta,\qquad\xi(\theta)=(\cos\theta,\sin\theta),
\]
and let $\nu(a)=\lim_{R\to\infty}\E N(R;F_a)/(\pi R^2)$. So $F_1$ is the random plane wave, and $\nu(ca)=\nu(a)$ for constants $c>0$.
\begin{itemize}
\item[(13)] \emph{Non-isotropic waves, nodal level: at least order $R^3$.} Let $b$ be smooth and real with $b(-\xi)=b(\xi)$, and let
$\liminf_{\tau\to0+}\tau^{-1}|\nu(a+\tau b)-\nu(a)|>0$. Then there are $c>0$ and $R_0$ with $\operatorname{Var}N(R;F_a)\ge cR^3$ for $R\ge R_0$.
If $\nu(a_0)\ne\nu(a_1)$, this applies to $a=(1-s)a_0+sa_1$, $b=a_1-a_0$, for a set of $s\in(0,1)$ of positive Lebesgue measure. Such pairs
exist, because $\nu(1)>0$ and $\inf_a\nu(a)=0$ \cite{KW18}.
\item[(14)] \emph{Isotropic wave, conditional.} For every smooth real $b$ with $b(-\xi)=b(\xi)$ there are $C,R_0<\infty$ and $\varepsilon_0>0$ such
that for $R\ge R_0$ and $0<\varepsilon\le\varepsilon_0$
\[
R^2\,|\nu(1+\varepsilon b)-\nu(1)|\le CR+C\,e^{CR\varepsilon^2}\bigl(\operatorname{Var}N(R;F_1)\bigr)^{1/2} .
\]
So if $\liminf_{\varepsilon\to0+}\varepsilon^{-2}|\nu(1+\varepsilon b)-\nu(1)|>0$ for one $b$, then $\operatorname{Var}N(R;F_1)\ge cR^2$ for all
large $R$. This hypothesis is open. In numerical experiments with $0.5\le\varepsilon\le0.95$ the difference $4\pi(\nu(1+\varepsilon b)-\nu(1))$ is
close to $-0.028\,\varepsilon^2$, $-0.015\,\varepsilon^2$ and $0.006\,\varepsilon^2$ for $b=\cos2\theta$, $\cos4\theta$ and $\cos6\theta$.
\item[(15)] \emph{Spectral densities, every level: at least order $R^2$.} Let the spectral measure of $F$ have a density $\rho$, let the
distribution $\xi\cdot\nabla\sqrt\rho$ be a function, and let
\[
\int_{\R^2}(1+|\xi|^{10})\bigl(\rho+(\xi\cdot\nabla\sqrt\rho)^2\bigr)\,d\xi<\infty .
\]
Then for every $\ell\in\R$ there are $c>0$ and $R_0$ such that the number of components of $\{F=\ell\}$ contained in the disc $B(R)$ has variance at
least $cR^2$ for $R\ge R_0$. The same holds for the components of $\{F\ge\ell\}$.
\end{itemize}
The fields $F_a$ satisfy all assumptions of Theorem~1 of \cite{Sod16}. So by (13) these assumptions do not imply a variance of volume order,
not even at the nodal level; at levels $\ell\ne0$ this was known for the random plane wave \cite{BMM22}. For squares in place of discs,
\cite[Theorem~4]{BMM25} gives the upper bound $CR^{7/2}$ for every $F_a$.
\end{quote}

\noindent\emph{Proof in brief of (13)--(15).}
\begin{itemize}
\item \emph{Change of measure.} If a second law of the field in the disc has a density $L$ with respect to the first one, then
$|\E'N-\E N|^2\le\operatorname{Var}N\cdot\E(L-1)^2$ (Hammersley--Chapman--Robbins \cite{Ham50,CR51}). If the field is $W(h_x)$ with an isonormal
process $W$, and the second one is $W((1+B)h_x)$ with a Hilbert--Schmidt operator $B$ of operator norm at most $\frac18$, then
$\E(L-1)^2\le e^{5\|B\|_{HS}^2}-1$.
\item \emph{Comparison.} If $U_0,U_1$ are jointly Gaussian fields with bounded second moments up to order two and non-degenerate $(U_t,\nabla U_t)$,
$U_t=(1-t)U_0+tU_1$, then the mean difference of their counts in $B(R)$ is at most $CR^2\sup_x(\E|U_1-U_0|^2)^{1/2}$: along the path the count
changes only when $\ell$ is a critical value of $U_t$ or of its restriction to $\partial B(R)$, each time by at most one, and the Kac--Rice
formula bounds the number of these events.
\item \emph{(13), (14).} In $B(R)$ a plane wave is determined, up to errors smaller than every power of $1/R$, by its Fourier modes of order at most $3R$. So the
spectral density can be multiplied by $(1+\beta)^2$ with $\|B\|_{HS}^2\le9R\sup\beta^2$, that is, at bounded cost if $\beta=O(R^{-1/2})$. The mean
count is $\nu(a)\pi R^2+O(R)$. A derivative of $\nu$ that is not zero changes it by order $R^2\cdot R^{-1/2}$; a second variation that is
not zero changes it by order $R$ with a constant that can be made large. The function $s\mapsto\nu((1-s)a_0+sa_1)$ is Lipschitz and not constant, so its
derivative is not zero on a set of positive measure.
\item \emph{(15).} The field $F((1+\frac2R)\,\cdot)$ has in $B(R)$ on average at least $cR$ more components than $F$. Its law is replaced by a law at
bounded distance from that of $F$: the dilation is used only at frequencies where $\rho$ is not small. By the comparison this changes the mean count
by a small multiple of $R$ only.
\end{itemize}

\noindent\emph{Novelty and credit for (13)--(15).}
\begin{itemize}
\item (13), (14), and (15) in this generality, are new as far as we can tell.
\item The strategy is that of \cite{BMM22}: change a parameter on which the mean count depends, and bound the distance of the two laws; also the
observation that about $R$ Gaussian variables determine a plane wave in $B(R)$ and that this gives the order $R^3$ is theirs. Their parameter is the level (for the
plane wave a level $\ell\ne0$ is changed by multiplying the field by a constant), and they use the total variation distance. Here the parameter is
the spectral measure.
\item The estimate $\E N=\nu\pi R^2+O(R)$, the continuity of $\nu$, and measures with $\nu=0$ are due to Kurlberg and Wigman \cite{KW18}.
\item (15) needs no decay of the kernel $q$ in $F=q*W$. It is restricted to the plane, and it does not cover spectral densities with a jump in the
radial direction, for instance the uniform measure on a disc or an annulus. It contains (3) in the plane for discs and kernels with six
derivatives, and the first two examples given for (8).
\end{itemize}
```

In "What remains" on N225 add to the entry on the random plane wave: "By (14), a non-zero second variation of $\nu$ at the uniform measure would give the lower bound $cR^2$." New entry: "For the waves $F_a$ in (13), the order of the variance; it is at least $R^3$, and for squares at most $R^{7/2}$."

**N096.** At most one sentence, marked as conditional: "For the random plane wave, the local limit of $f_n$, a lower bound of order $R^2$ would follow from a non-zero second variation of the Nazarov--Sodin constant at the uniform spectral measure (sheet N225, item (14)); nothing follows for $f_n$ itself."

**N088.** Nothing.

*Not to be claimed anywhere:* that the hypothesis of (14) holds; a value of s in Theorem D; that every non-uniform a gives order R³; the order of the variance for the isotropic wave.

## 8. Numerics (`code_audit_D/`; evidence only, no proof depends on it)

`density.py`: own code, squares of side 151 and 302, 16 points per wavelength, random rotation of the density in every sample, consistent 4/8-neighbour count, boundary error removed by comparing the two sides, 160 samples.

| a | 4πν(a) | 4π(ν(a)−ν(1)) | per ε² | Var/area, side 151 / 302 |
|---|---|---|---|---|
| 1 | 0.0591 ± 0.0002 | – | – | 0.0041 / 0.0044 |
| 1+0.5cos2θ | 0.0521 ± 0.0003 | −0.0070 ± 0.0003 | −0.028 | 0.0053 / 0.0072 |
| 1+0.9cos2θ | 0.0354 ± 0.0003 | −0.0237 ± 0.0004 | −0.029 | 0.0038 / 0.0060 |
| 1+0.5cos4θ | 0.0552 ± 0.0002 | −0.0039 ± 0.0002 | −0.016 | 0.0043 / 0.0044 |
| 1+0.9cos4θ | 0.0476 ± 0.0002 | −0.0115 ± 0.0003 | −0.014 | 0.0037 / 0.0046 |
| 1+0.5cos6θ | 0.0605 ± 0.0003 | **+0.0014 ± 0.0002** | +0.006 | 0.0050 / 0.0054 |
| 1+0.9cos6θ | 0.0644 ± 0.0003 | **+0.0053 ± 0.0003** | +0.006 | 0.0064 / 0.0078 |
| three directions, width 0.15 | 0.0725 ± 0.0004 | **+0.0134 ± 0.0005** | – | 0.0123 / 0.0164 |
| three directions, width 0.05 | 0.1044 ± 0.0014 | **+0.0453 ± 0.0014** | – | 0.098 / 0.171 |
| two directions, width 0.15 | 0.0288 ± 0.0002 | −0.0303 ± 0.0003 | – | 0.0029 / 0.0040 |

The value 0.0591 for a = 1 agrees with the literature (0.0589). The table of the file is confirmed. The second variation at a = 1 is quadratic within the errors and has both signs. The variance per area grows with the side for the non-isotropic densities, as Theorem D requires.

`operators.py`: checks of Lemma 3.1, of the Hilbert–Schmidt norm and the truncation errors in Lemma 5.3, and of Steps 2, 3 in Theorem F. All inequalities hold with room.

## 9. Side finding: a conjecture of Kurlberg and Wigman (numerical, not a proof)

Conjecture 2.1 (2) of Kurlberg–Wigman 2018 says that among all symmetric probability measures on the closed unit disc the constant c_NS is maximal exactly for the uniform measure on the unit circle. The table above contradicts this, already for smooth densities on the circle. Two cleaner examples:

1. *Six equal atoms at the angles k·60°.* F = r₁cos s+r₃cos t+r₂cos(s+t+ψ) with independent Rayleigh amplitudes and a uniform phase. The number of components per period cell is the number of contractible loops on the torus and is 0 or 1. An exact criterion and 10⁶ samples (`three_waves.py`) give the probability 0.4494 ± 0.0005, so 4πc_NS = 0.1239 ± 0.0002.
2. *ρ = ½δ₀+½(uniform measure on the circle).* Here F = (f+Z)/√2 with the plane wave f and an independent standard Gaussian constant Z, so c_NS(ρ) = 𝔼c(Z), where c(ℓ) is the density of the components of {f = ℓ}. By Beliaev–McAuley–Muirhead 2018, Corollary 1.12, c(ℓ) is at least the modulus of the Euler characteristic density |ℓ|e^{−ℓ²/2}/(2(2π)^{3/2}). **So c_NS(ρ) ≥ 1/(8π²), that is 4πc_NS(ρ) ≥ 0.159; this is proved.** The simulation gives 0.167 (`level_mix.py`).

The accepted numerical value for the uniform measure is 4πc_NS = 0.0589. The best proved upper bound is c_NS ≤ √2/(8π²), that is 0.225 (number of points with a horizontal tangent; Beliaev–McAuley–Muirhead 2018, Proposition 1.15). So the conjecture is false beyond reasonable doubt, but a proof still needs an upper bound c_NS < 1/(8π²) for the random plane wave, an improvement of the proved bound by the factor √2. I found no remark on this in the literature. It could be a separate target.
