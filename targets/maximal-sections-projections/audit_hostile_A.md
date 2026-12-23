Curated by Paata Ivanisvili

# Hostile audit A: constant projections and constant maximal sections on almost all directions (N110)

**Object:** `constructor_A.md`, md5 93b39104439bca98d309b4e1e4ff73fb. Tuesday 22 December 2026, PT: start 10:23, first version 10:36, FINAL 10:40. No `blind_*` file of the folder was opened before the report was complete (10:38); after that, when the recording had been ordered, only the slips listed at the end of Section 4 were corrected here. My programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 1 (ℝ⁴: P_K ≡ κ₃ on S³ and M_K = c₁ < κ₃ for a₀ ≤ abs⟨u,e⟩ ≤ a₁; K smooth, not a ball, arbitrarily close to the ball) | **VALID** | new |
| Corollary (complement of measure less than δ) | **VALID** | new |
| Proposition 2 (bodies of revolution, d ≥ 3: M_K = P_K at u = ±e and at u ⊥ e) | **VALID** | elementary; the case u ⊥ e is item (i) of the sheet |
| Theorem 3 (three-dimensional sections and projections in ℝ^d, d ≥ 4) | **VALID**, for all three-dimensional subspaces | corollary of Theorem 1 by an elementary reduction |
| Description of what this means for Bonnesen's question | **needs changes** (F1, F2) | – |

I found no gap in a proof. The required fixes concern the description for N110, one false sentence in Section 8 of the report, credit, and one missing word in Lemma 1. **N110 stays PARTIAL; the result does not bring a counterexample closer** (Section 5).

## 2. The proofs, line by line

All formulas were recomputed by hand, and the identities also symbolically (`check_symbolic.py`, 15 checks).

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | (Y³)′ = 3 sin²φ cosφ·s; Y′ = R cosφ, X′ = −R sinφ; h + h″ = R; h + h′cotφ = (1+ω)^{1/3}; smoothness at the poles (h = 1 + const·cosφ there); s(φ) + s(π−φ) = 2, so s > 0 on [0,π] is the exact condition for both arcs; "ball only if ω = 0" | correct; the last sentence needs fixed supports (F4) |
| (3.2) | Y₊³ + Y₋³ = 2 sin³φ at equal angles; both functions strictly increasing because R > 0 | correct |
| Lemma 2 | the hyperplane through the two points at the same height y; J_h = (α,β) because f ≥ y inside and f ≤ y outside; A′(h) = 0; volume element (1+ς²)^{1/2}; formula (4.1) | correct; (4.1) agrees with Theorem 3 of the source, which I opened (the two formulas are equal by the layer-cake formula) |
| Lemma 3 | dx = −tanφ₊dy on the right arc, dx = tanφ₋dy on the left arc; ℓ and I agree with those of rB on [y₀,y₁]; the number y of Lemma 2 is the same for K and for rB; abs⟨u,e⟩ = y/r | correct |
| Lemma 4 | expansions of φ* up to ε², g″/g′ = 2cot − tan, both components of X, smooth extension to ε = 0 (division by ε of a function that vanishes there), first integral | correct |
| Lemma 5 | recursion for X₁,…,X_m; the seam at t = ε (both formulas are 𝒮_ε(c_ε(t−ε)) on [⅔ε, 4/3 ε]); recursion for D_j and its derivatives: the growth factor (1+Cε)^{T/ε} is bounded; ∂^iD_j = O(ε^{m+1−i}); continuity in λ for fixed ε | correct |
| Step 1 | the graph of b_ε covers [θ₀″,θ₁″]; (A) from invariance; for y₀ ≤ y ≤ y₁ both angles φ₊(y), φ₋(y) lie in [θ₀′,θ₁′], where the final ω is ω_ε; the final Y_± are monotone, so φ_±(y) are the right preimages; t ≤ T−ε at these heights | correct |
| Step 2 | s > 0 and abs ω < 1 for small ε, uniformly in (C,σ) | correct |
| Step 3 | second-order term γ, the sum of the two tangents, integration by parts, exactness of the second integrand, right sides with r² = 1 − 2ε² + ε⁴, F₂⁰ = −C; F₁⁰(0,0) < 0 because F₁⁰ = 0 for the full b₀; monotone in σ ≥ 0; continuity of F₁, F₂ in (C,σ); signs on the sides of the rectangle | correct |
| Step 4 | y₀/r < a₀ and y₁/r > a₁ for small ε; closeness in C^k for every k | correct |
| Proposition 2 | midpoint argument; at ±e the largest parallel section is a translate of the projection | correct |
| Theorem 3 | K∣F = K∩F since e ∈ F; K∣H = (K∩F)∣H; z ↦ z_F is an isometry of K∩(H+q) into (K∩F)∩(H+q_F); abs⟨u,e⟩ = sin∠(e,H) | correct for every H; if e ∈ H, any F works |

## 3. The points named in the task

1. *Is the section at the level y really the global maximum?* Yes. A^{1/3} is concave on the interval where A > 0 (Brunn–Minkowski, sections of dimension 3), so one critical point with A > 0 is the maximum over **all** parallel sections. Test: section volumes on grids of all translations for four directions; A^{1/3} is concave and nowhere exceeds the claimed maximum.
2. *Constant brightness and convexity after the perturbation.* The perturbation is made in ω, that is, in the density of the surface area measure, whose even part stays constant. So P_K ≡ κ₃ holds exactly for every admissible ω, before and after the change near the equator, and convexity is the condition 0 < s < 2, which is open in C¹.
3. *The existence step.* There is no implicit function theorem; two sign conditions and the theorem of Poincaré and Miranda are used. They need continuity in (C,σ) for fixed ε and uniform convergence as ε → 0; both are proved. The numerical zeros converge to the predicted limit (0,σ₀) at the rate ε.
4. *Theorem 3 for all three-dimensional subspaces.* Yes, see the table.

## 4. Independent numerical tests

*Own construction* (`body_r4.py`): invariant curve by collocation with Chebyshev polynomials instead of iteration; all integrals in the angle of the normal; M_K(u) as the maximum over all translations; P_K(u) as the volume of the three-dimensional projection, computed from its own support function (Cauchy's formula is not used).
* ε = 0.005, normals in [0.55, 1.10]: density of S_K in [0.711, 1.289]; (c₂−M_K)/(c₂−c₁) = 1.0000000 at nine directions with 0.5374 ≤ abs⟨u,e⟩ ≤ 0.8873; abs(P_K/c₂ − 1) < 2·10⁻¹⁵ at all directions tested; the ends of the maximal section have equal heights to 10⁻⁸. ε = 0.01, normals in [0.75, 1.05], and ε = 0.0005, normals in [0.30, 1.21] (0.2986 ≤ abs⟨u,e⟩ ≤ 0.9353): the same.
* Outside the range the quotient is not constant and tends to 0 at u = ±e and at u ⊥ e, as Proposition 2 requires.

*Controls* (`limits_and_controls.py`): if σ or C is changed by 0.5, the quotient is not constant (1.09–1.18 and 1.04–1.08), so (B) and (C) are needed. The parameters: C/ε → −44.6, σ → σ₀ = 3.80541 from F₁⁰(0,σ₀) = 0. The second-order equation for the limit profile, computed from the definition of the second variation and not from the map, holds: (1−S²)Var_t G(St) = 2.00000000 at S = 0.2, 0.5, 0.8, 0.95, and ½·4π·2ε² = 4πε² = κ₃(1−r³) + O(ε⁴).
The constructor's table contains the value −0.000256 at angle 0.01; since M_K ≤ P_K this must be an error of quadrature (8·10⁻⁸ in M_K). It does not matter.
*Slips corrected after 10:38:* the bound for P_K in this section (it said 10⁻¹⁵), the third range of directions (added), the remark on `MAIN_READY.txt` in Section 5 (that file does say ℝ⁴), the fallback for the wording in Section 7.

## 5. What the result says about Bonnesen's question, and what it does not say

* The report is honest in its status line: "PARTIAL … the question itself stays open". Three things must be said more clearly.
* **Dimension.** Bonnesen asked about ℝ³, and the survey of 2023 states Problem 1 for ℝ³; the sentence of 2013 is for d ≥ 3. Theorem 1 is about hyperplane sections in ℝ⁴ only. The title of the report does not say this (`MAIN_READY.txt` and the first paragraph do).
* **No step towards a counterexample.** The bodies are bodies of revolution. By item (i) of the sheet no such body can satisfy both conditions for all directions, and M_K has to return to c₂ near ±e and near e^⊥. "Almost all directions" is a statement about measure, not evidence for a counterexample.
* **What it does show.** In ℝ⁴ the constancy of P_K everywhere, together with M_K = c₁ < c₂ on a set {a₀ ≤ abs⟨u,e⟩ ≤ a₁}, does not force a ball, even for smooth bodies near the ball. So a proof of uniqueness cannot work with such a set of directions only.
* A stronger formulation is free of charge: the proof works for every small ε, so c₁ = κ₃(1−ε²)³ takes **every** value in an interval (κ₃−δ, κ₃), where δ depends on a₀, a₁ and 𝒲. I use it in the text below. (Fallback without it: replace "For every $c_1<c_2$ that is close enough to $c_2$ there is" by "There are $c_1<c_2$ and".)

## 6. Required fixes

* **F1 (sheet and title).** Say "in ℝ⁴", say that ℝ³ is not covered, and say that these bodies cannot be counterexamples. Text in Section 7.
* **F2 (Section 8, (2)).** "So a proof of uniqueness has to use every direction" is false as it stands: by continuity a dense set of directions is as good as all, and Theorem 1 speaks only about the sets {a₀ ≤ abs⟨u,e⟩ ≤ a₁}. Replace by: "So in ℝ⁴ uniqueness cannot be proved from the directions of such a set alone."
* **F3 (credit, Section 9).** J. Haddad and D. Ryabogin, *On convex bodies with constant non-central sections*, arXiv:2605.00299 (2026), also treat bodies of revolution in ℝ⁴ by differentiating the volume of the sections, which gives a pointwise relation between the two ends of the section, and then study a dynamical system (rotations of a circle; sections tangent to a ball). Quote it where the report says that the idea of the two involutions is new. New is the pair of involutions for the two conditions of this problem and the use of invariant curves of a map close to the identity. (J. Haddad, arXiv:2609.10257, has approximate solutions for the same tangent-section problem in ℝ⁴; optional.)
* **F4 (Lemma 1, last sentence).** Add "with supports in a fixed compact subset of (0,π/2)"; tanφ is unbounded. In the proof the supports are fixed (χ₁, η).
* **F5 (Section 8).** Nothing else of Section 8 has been audited. It uses Proposition 1 of `bonnesen-constant-2` (that folder contains only a note, no audit) and numerical experiments. None of this may go on the sheet.

None of the fixes touches a proof.

## 7. Accepted wording for the sheet

*Addition to the line "Our progress":*
```latex
(4)~In $\R^4$ there are convex bodies, not balls, with constant projections whose maximal sections have one and the same smaller volume for all directions outside a set of arbitrarily small measure.
They are bodies of revolution, so by (2) this cannot hold for all directions. Nothing of this kind is proved for $\R^3$.
```
*Item in Part B:*
```latex
\item[(iv)] \emph{Almost all directions, in dimension four.} Let $e\in S^3$, $0<a_0<a_1<1$, $c_2=\frac{4\pi}3$, and let $\mathcal W$ be a neighbourhood of $1$ in $C^\infty(S^3)$. For every $c_1<c_2$ that is close enough
to $c_2$ there is a convex body of revolution $K\subset\R^4$ with the axis $\R e$, not a ball, whose support function belongs to $\mathcal W$, such that
\[P_K(u)=c_2\ \text{ for all }u\in S^3,\qquad M_K(u)=c_1\ \text{ for all }u\in S^3\text{ with }a_0\le|\langle u,e\rangle|\le a_1 .\]
The measure of the set of the other directions tends to $0$ if $a_0\to0$ and $a_1\to1$. The set cannot be empty: for every body of revolution $M_K(u)=P_K(u)$ if $u=\pm e$ or $u\perp e$. So these bodies are not counterexamples,
and by (i) no body of revolution is one. In $\R^d$, $d\ge4$, there are bodies of revolution, not balls, and constants $c_1<c_2$ such that all projections on three-dimensional subspaces $H$ have the volume $c_2$, and the
largest section parallel to $H$ has the volume $c_1$ if $a_0\le\sin\angle(e,H)\le a_1$. For plane sections in $\R^3$, the main case of the question, and for hyperplane sections in $\R^d$, $d\ge5$, we have no such result.
\emph{Idea of the proof.} Let $\phi$ be the angle between the normal and the axis, and $y$ the distance from the axis. In $\R^4$ the largest sections join boundary points at the same height $y$ \cite[Theorem~3]{NRZ13}. So $M_K=c_1$
on a range of directions is a relation between the normals of the right and of the left arc of the meridian at equal $y$, and $P_K=c_2$ is the relation $y_{\mathrm{right}}^3+y_{\mathrm{left}}^3=2\sin^3\phi$ at equal $\phi$.
Together they say that the left arc is invariant under an explicit map of the plane, which is close to the identity near the ball. Such a map has smooth invariant curves near the integral curves of a vector field, and two free
parameters settle two remaining scalar conditions. (Section problems for bodies of revolution in $\R^4$ were turned into dynamical systems before by Haddad and Ryabogin \cite{HR26}.)
```
*What remains open, add:* "whether (iv) has an analogue for plane sections in $\R^3$."
*Bibliography:* `\bibitem[HR26]{HR26} J.~Haddad, D.~Ryabogin, \emph{On convex bodies with constant non-central sections}, preprint, 2026, arXiv:2605.00299.`
*Index:* status and result of N110 unchanged (partial, open).

## 8. Literature and novelty

*Opened:* Nazarov–Ryabogin–Zvavitch 2013 (arXiv version: Introduction, Section 2, Theorem 3 with its two propositions); Haddad–Ryabogin 2026 (Introduction, Section 2); Haddad 2026 (Introduction); the survey of 2023 (Section 7). *Searches* (22 December 2026): works that cite the papers of 2013 and 2014 on maximal sections and the paper of Makai and Martini (Semantic Scholar);
preprint server (maximal sections, inner section function, cross-section body, constant brightness, bodies of revolution with sections and projections); general web search. I found no statement on the two conditions on a part of the sphere, in any dimension.
**Verdict: Theorems 1 and 3 NEW AS FAR AS WE CAN TELL.** *Limits:* the list of citing works may be incomplete; Gardner's book was not available.

## 9. A remark on ℝ³ (route only, not proved, not for the sheet)

Two observations for whoever continues with d = 3. (a) *The matching with two parameters can be avoided.* Take a good approximate solution, keep it near the equator, and prescribe M_K = m(u) with a smooth m that equals the value of the approximate solution at the start of the range and c₁ after a short transition; the problem is of Volterra type, from the equator to the pole. (b) If the unknown is
replaced by its Abel transform, the linearized equation at a body near the ball takes the form ε⁻¹[c_R(S)w(z_R(S)) − c_L(S)w(z_L(S))] + Volterra terms with smooth kernels = given, with z_R − z_L ~ ε and c_R/c_L = 1 + O(ε); so the solution should be bounded uniformly in ε by Gronwall's inequality. What is missing: a proof that the limit profile exists on (0,1) for d = 3 (its power series
A log z + Σa_kz^{2k} has a_k > 0 for all k ≤ 1500, `limit_profile_d3_d4.py`), and the nonlinear iteration.
