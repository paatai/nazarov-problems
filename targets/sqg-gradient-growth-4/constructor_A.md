Curated by Paata Ivanisvili

# N165 — Gradient growth in the critical SQG equation: every exponent below 2/3

Constructor A. Work on this step: 08:28–09:06 PT, 22 December 2026; `proof_A.pdf` was then read once more line by line by the constructor (Sections 4 to 7), which led to one small correction (range of y in Lemma 6.3 (ii)). It continues `targets/sqg-gradient-growth-3` (exponents below 4/7).

**STATUS: PARTIAL for the problem; the claims below are PROVED in `proof_A.pdf` (self-checked only, no independent check yet).** For every α < 2/3 the best constant G(M) in ‖∇θ(t)‖_∞ ≤ G(M)‖∇θ₀‖_∞ (critical SQG, ‖θ₀‖_∞ ≤ M) satisfies G(M) ≥ c_α M^α for large M, on the torus and on the plane. This contains the result of `sqg-gradient-growth-3`. 2/3 is the limit of this construction (Section 5). Not claimed: a new upper bound, the exponent 2/3 itself or a larger one, the true order of G. The question as asked in the source (is the double exponential sharp?) was already answered: it is not, since Ce^{CM} suffices; open is the order of growth.

## 1. Claims

**Definitions.** Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂_y, ∂_x). Critical SQG: θ_t + u·∇θ + Λθ = 0, u = ∇^⊥Λ^{-1}θ. G_𝕋(M) is the supremum of sup_{t≥0}‖∇θ(t)‖_∞/‖∇θ₀‖_∞ over non-constant θ₀ ∈ C^∞((ℝ/2πℤ)²) with ‖θ₀‖_∞ ≤ M; G_ℝ(M) is the same supremum over non-zero Schwartz functions on ℝ².

**Theorem 1.** For every α < 2/3 there are c_α, M_α > 0 such that G_𝕋(M) ≥ c_αM^α and G_ℝ(M) ≥ c_αM^α for all M ≥ M_α.

**Theorem 2.** For every ε ∈ (0,1/500] there are κ₀, c, C > 0 such that for every κ ∈ (0,κ₀] there is θ₀ ∈ C^∞((ℝ/2πℤ)²) with mean zero, ‖θ₀‖_∞ ≤ C, ‖∇θ₀‖_∞ ≤ C, for which the solution of θ_t + u·∇θ + κΛθ = 0, u = ∇^⊥Λ^{-1}θ, satisfies sup_{0≤t≤log(1/κ)}‖∇θ(t)‖_∞ ≥ cκ^{−2/3+10ε}.

## 2. Claim ledger
- Theorems 1, 2 and all lemmas of `proof_A.pdf`: [proved]. Theorem 1 on ℝ² uses the comparison theorem of the project (version 2 of the paper, Theorem 2), which has passed all checks.
- Comparisons of exponents: [proved]; also checked in exact arithmetic (`code_A/exponents.py`, 0 failures).
- Frequencies, the two Jacobians and the inequality for the two bad modes: [proved] by hand; also checked by `code_A/modes.py`.
- "The two bad modes do not grow at a = 3/4": [numerical]. The largest growth rate of truncated linearizations at sin(ax) sin y, divided by the strain, is 0.054, 0.035, 0.018, 0.000 at a = 3/4 for 8×16, 12×24, 16×32, 20×40 modes (`code_A/spectrum.py`). For the other aspect ratios tried (0.55 to 1.1) it is below 0.09; it decreases with the resolution except at 0.55, where it increases from 0.066 to 0.089. Not used; the proof uses the bound 0.179.
- "2/3 is the limit of this construction": [heuristic], Section 5.

## 3. The proof
`proof_A.pdf` (18 pages, md5 cfcc901f7f19afc5c91af7a8f86a6b95), source `proof_A.tex` (md5 24a8c78163f9b2cc7f594879b2e3d167). It is complete and self-contained except for cited theorems: global regularity (Kiselev–Nazarov–Volberg; Miao–Xue), the L^p bounds of Riesz transforms with the constant Cp (Stein), Schauder's theorem, and the comparison of torus and plane (above).

| Section | content | relation to sqg-gradient-growth-3 |
|---|---|---|
| 3 | functional p, comparison front B | the same (Lemmas 7, 11, 12 there) |
| 4 | steady state with a plateau ±b that jumps only on y ∈ 2πℤ | **new** |
| 5 | stability: energy–Casimir functional, two bad modes, barrier, bootstrap | functional and barrier as before; Lemma 5.2 and Proposition 5.4 **new** |
| 6 | maximum principle, plateau, velocity in the box, sharp plateau | Lemma 6.2 **new**; Lemmas 6.3, 6.4 as before, simpler |
| 7 | the front in the box, recursion, contradiction | the same with new exponents |
| 8 | scaling to 2π-periodic functions; the plane | |

**What changed and why.** In the earlier proof the plateau changed its sign on y = 0 and on y = π. The fluid that moves to the hyperbolic point O comes from (0,π), so the second front limited the exponent to 4/7. Now the period in y is doubled (periods 8π/3 and 4π) and the plateau is constant for 0 < y < 2π. The fluid that moves to O comes from the middle of the plateau. The plateau is built into the steady state: Λψ = λ_eμf(ψ) − bσ(y), σ = sgn sin(y/2). So the L² distance of the solution to the steady state is O(κ^{1/2−}) at the beginning, not O(b). In the larger symmetry class the functional has two negative directions, sin(y/2) and cos(3x/4)sin(y/2). A quadratic form in these two coefficients grows at most like e^{2·0.18·(3/4)t}: the mixed terms cancel, and the rest is a Cauchy–Schwarz inequality with explicit numbers. The perturbation stays below κ^{0.36} up to the time T, and this is enough.

## 4. Numerical illustration (not used)
`code_A/steady_front.py`: the steady state for s = 0.015, b = 0.004 (residual 4·10^{-11}; for s = 0.05 the simple iteration did not converge, the lemma is for small s). In a simulation with κ = 0.001 the slope at O grows by the factor 9.8 up to t = 4.2; e^{λ₀t} would give 12. The value on the axis stays near b at y = 1, 2, π; near the front it has numerical noise of the order 0.3b. The L² distance to the steady state grows to 0.035, which is the viscous decay of the steady state itself (about κt times its norm).

## 5. Bearing on the question
**Form of the question.** Kiselev–Nazarov–Volberg write after their theorem: "At this moment we do not know how sharp the upper bound (1) is", (1) being the double exponential. Literally this is settled (not sharp). For the order of growth we now have c_αM^α ≤ G(M) ≤ Ce^{CM} for every α < 2/3.

**Why 2/3 is the limit here.** Let b be the amplitude and the initial width of the front; the gradient grows to b/κ. Two conditions lead to b³ ≪ κ. (1) The plateau is changed by the dissipation by about κb, and the functional tolerates only κ(κ/b)^{1/2}. (2) The fluid from the jumps needs the time λ₀^{-1}log(1/b) for each of the two hyperbolic points on its way to the region near O, and the compression takes the time λ₀^{-1}log(b/κ). To go beyond M^{2/3} one has to put the change of the plateau into the comparison front and to follow the returning fluid; to go beyond every power one needs repeated compression. Neither is attempted.

**Open.** The true order of G; whether G is bounded by a power of M.

## 6. Literature
As in `sqg-gradient-growth-3/constructor_A.md`, Section 6 (search of 22 December 2026). Theorems 1 and 2: NEW AS FAR AS WE CAN TELL. The density p is KNOWN up to the sign (Killworth–McIntyre 1985; McIntyre–Shepherd 1987, (7.11); Dritschel 1988 for the stability of monotone profiles). The functional 𝒜 is an energy–Casimir functional in the sense of Arnold. For the steady state and the two-mode estimate no source was found; a separate search for the stability of cellular SQG flows was not made.

## 7. What an auditor should attack hardest
1. Lemma 5.2: the coefficients in (5.6), (5.7), the cancellation of the terms q₁n₁, the constant 0.179, and that only two modes have a frequency below 5/4 in this class.
2. Proposition 5.4: the linear functional ℓ(t) with the jump of σ; that the constants multiplied by s are absolute; the closing of the bootstrap.
3. Lemma 6.2: the sign of each term of D_tχ, in particular the products with (1−χ_j), and the bound of x₁(t).
4. Lemma 4.1 (b), (c): ψ^e = O(b), and the strain on the grid.
5. Lemma 5.1 (ii): the viscous term across the jump of σ.
6. Lemma 6.4: the support of the cut-off near (0,π), (6.12), and the list of the contributions to I.
7. Section 7 is the same argument as in sqg-gradient-growth-3; an error found there is an error here.

## 8. Proposed sheet text (LaTeX)
```latex
\begin{theorem*}
For every $\alpha<\frac23$ there are $c_\alpha,M_\alpha>0$ such that $G_\T(M)\ge c_\alpha M^\alpha$ and $G_\R(M)\ge c_\alpha M^\alpha$ for all $M\ge M_\alpha$.
\end{theorem*}
\noindent So $c_\alpha M^\alpha\le G(M)\le Ce^{CM}$ for every $\alpha<\frac23$ and all large $M$ on both domains. The lower bound is new as far as we can tell.

\emph{Mechanism.} Put $\kappa=1/M$ and consider $\theta_t+u\cdot\nabla\theta+\kappa\Lambda\theta=0$ with data of size $O(1)$, with the periods $\frac{8\pi}3$ in $x$ and $4\pi$ in $y$. The datum is close to a steady state with the stream function $-\psi$, $\psi\approx\sin\frac{3x}4\sin y$. The steady state is equal to $b=\kappa^{1/3+10\eps}$ near the lines $x\in\frac{4\pi}3\Z$, $y\in\pi\Z$ for $0<y<2\pi$, and to $-b$ for $-2\pi<y<0$. The jump on $y=0$ is smoothed at the width $b$. The strain at the hyperbolic point $O=(0,0)$ compresses this front to the width $\kappa$ in the time $\frac43\log(b/\kappa)$, up to small errors, and the gradient becomes $b/\kappa=\kappa^{-2/3+10\eps}$.

\emph{Proof in brief.} (i) An energy--Casimir functional controls the $L^2$ distance to the steady state except for the modes $\sin\frac y2$ and $\cos\frac{3x}4\sin\frac y2$; an explicit quadratic form shows that these grow at most like $e^{0.18\cdot\frac34t}$, so the distance stays below $\kappa^{0.36}$. (ii) A maximum principle with moving cut-offs shows that the values $\pm b$ persist near $x=0$ up to small errors, because $b^3\ll\kappa$. (iii) Let $B(y,t)$ be the exact viscous front in the strain, $B_t-\lambda yB_y+\kappa\Lambda B=0$, and $p=\int_B^\theta(B^{-1}(q,t)-y)\,dq\ge0$. Then $\partial_tp+u\cdot\nabla p+\kappa\Lambda p\le-\lambda p-(\theta-B)(u_2+\lambda y)$ pointwise. In a box around $O$ the velocity of the front itself cancels by antisymmetry up to small terms, so $\int p$ decays like $e^{-\lambda t}$. This is impossible if the gradient stays below $c\,b/\kappa$. (iv) The plane follows from the comparison of the two domains.

\emph{What remains open.} The true order of $G$; in particular, whether $G$ is bounded by a power of $M$. The construction does not give an exponent above $\frac23$.
```
References for the credit: as in `sqg-gradient-growth-3/constructor_A.md`, Section 8.

## Errata after the audit
(Added by the recorder, 13:40 PT, 22 December 2026. The text above is unchanged. No statement and no proof is concerned.)
- **W1** (Section 8, "Proof in brief", (iii)). The inequality for p holds pointwise inside a box around O, up to an error that comes from outside the box (Proposition 3.1 of `proof_A.tex` has this term). Without this addition it needs inf B < θ < sup B everywhere, which is not true here.
- **W2** (status line, Section 5, Section 8). That the construction gives no exponent above 2/3 is a heuristic count, not a theorem.
- **W3** (Sections 6 and 8, credits). Add: P. Constantin, A. J. Majda, E. Tabak, Nonlinearity 7 (1994), 1495–1533 (hyperbolic points compress fronts); S. He, A. Kiselev, Duke Math. J. 170 (2021), 1027–1041. Found by both audits of the paper, not by the hostile audit: S. A. Denisov, Discrete Contin. Dyn. Syst. 23 (2009), 755–764 (for the Euler equation: a perturbation at hyperbolic points of a steady state that conserved quantities and symmetries keep in place); I.-J. Jeong, Y. Yao, T. Zhou, arXiv:2507.15739. Formula (5.15) of Killworth–McIntyre is p itself, formula (7.11) of McIntyre–Shepherd is −p.
- **W4** (`proof_A.tex`, notation). C₂ is used in Lemma 6.2 and in Section 7.3 with different meanings, t₁ in Lemmas 6.2 and 6.4. The date line is outdated.
- **Point M3 of paper audit 3_1.** O is a hyperbolic point of the steady flow only up to an error of size b in the velocity. The proofs use only the estimates (4.8)–(4.12), which contain this error.

The corrected wording is on the sheet N165 and in version 3 of `paper/sqg-gradient-growth`.
