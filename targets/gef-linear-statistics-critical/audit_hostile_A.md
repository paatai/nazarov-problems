Curated by Paata Ivanisvili

# Hostile audit A: large deviations of smooth linear statistics of the zeros of the Gaussian entire function at t ≍ r (N078)

Audited texts: `constructor_A.md`, md5 91471e32b6acddfadcff3301fc7eecf7 (Theorems 1–3), and `constructor_A2.md`, md5 d74508a78272b2a3b9c5a40b30df5184 (Theorem 4, Corollary 5; the file was later extended by two notes, md5 cab6ffb83d6a4b0901726359442f5d3f, the audited lines are unchanged). The third text, `constructor_A3.md`, is audited in `audit_hostile_A3.md`; Sections 5–8 below take it into account. No `blind_*` file of the target was opened. First version 22 December 2026, 02:38 PT; the last line gives the time of the final version.

Notation of the texts: Ū = log|F|−|z|²/2+γ/2, X_r = 2πr²n̄(r,h) = ∫g(z/r)Ū dA, g = Δh, A_+ = max(−g), A_− = max g, P(θ) = ∫_ℂ p(θg/2π) dA.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (the pressure p exists; p < ∞ for s > −2/π, p = ∞ for s < −2/π; p = sup for s < 0) | **VALID** |
| Theorem 2 (limit of r^{−2} log P{±r n̄ > κr} for every κ > 0, both signs, h ∈ C²₀) | **VALID** |
| Theorem 3 (linear part beyond κ_c; variational form) | **VALID** |
| Theorem 4 (p bounded up to −2/π; p' ≤ ½log(1+πs/2)+γ/2) | **VALID** |
| Corollary 5 (κ_c finite for generic h; κ_c = ∞ for flat maxima) | **VALID** |
| `constructor_A3.md` (Lemmas 18, 20, 21, Proposition 19, Theorems 6, 7, Corollaries 8, 9) | **VALID**, see `audit_hostile_A3.md`; the short proof of the upper bound is right |
| Novelty | **new as far as I can tell** |
| Text for the sheet (Section 16 of A) | needs the fixes of Section 4; accepted text in Section 7 |
| Status of N078 | **solved** in the sense of Section 6, with one degenerate case stated as an exception |

I found no error in a proof. The required fixes concern wording, scope and credit.

## 2. Line-by-line check of `constructor_A.md`

**Set-up.** (2.1): Green's formula gives n(r,h) = (2πr²)^{−1}∫g(z/r)log|F|dA for h ∈ C²₀, and ∫g = 0. {r n̄ > κr} = {X_r > 2πκr²}. (N1)–(N3): correct; in (N3) the phase e^{−i Im(yw̄)} is absorbed by the white noise.

**Lemma 1.** All constants checked ((b): max xe^{−x/4} = 4/e < 2; (c): the two cases overlap).
**Lemma 2.** Jensen over the shifts of the lattice, then the density bound; the version with 1+(e^{θ}−1) needs the density bound for subsets, which holds.
**Lemma 3.** 9/8 < 2 in (b), (c). In (a) the lattice with π < L_1² < 2/|s| needs the interpolation theorem; Theorem 4(a) makes this unnecessary.

**Lemma 4 (supermultiplicativity).** Correct, and it is the key to the negative side. (x+ε²)^{−β/2} is a mixture of e^{−ux}; E exp(−Σu_i|V_i|²) = det(1+M)^{−1} for complex Gaussian V; Fischer. Points that are listed twice do no harm (M stays positive semidefinite). The Riemann sums are bounded for ε > 0; ε ↓ 0 by monotone convergence. (4.1) is an interchange of two suprema.

**Lemma 5.** The covariance bound uses e^{−|y−z|²/2} ≤ e^{−d(z)²/4}e^{−|y−z|²/4}; ‖T‖ ≤ 16π; μ‖T‖ ≤ ½, so det(1−μT)^{−1} ≤ e^{2μ tr T}. Constants are absolute.

**Lemma 6.** Correct. Only the approximating functions Λ_ℓ are differentiable; the limit need not be. The lower bound works at every y because Λ* is finite on ℝ.

**Proposition 7.** (H1) uses only the uniform continuity of g. In (b) the one-sided functions g_+ and g_− have disjoint supports, so one block has one sign up to o(1). Superlinear growth (Lemma 8) makes Λ* finite.

**Lemma 9.** Correct: the event costs 2ϱ³, the gain is π|s|ϱ³.

**Theorem 1.** For s > 0 the independent copy is used through Jensen's inequality for E' only; F'' is again a Gaussian entire function. (6.1) is two-sided. Correct.

**Lemma 10.** Correct (4|s| ≤ 1/16 is what is needed for Lemma 3(c) and (5.1)).

**Lemma 11.** The case θ_* = θ_c is covered: M_0 is convex and lower semicontinuous on ℝ, so M_0(θ_c) = lim_{θ↑θ_c}Λ_0(θ). M_0 = ∞ beyond θ_c because {g < −A_+θ_c/θ} is open and not empty.

**Proposition 12 (lower bound).** Correct. g_+ is paired with the lower bound ψ_ε−δ, g_− with the upper bound ψ_κ, κ = C_δε. The constant c_τ of Cantelli's inequality does not depend on r. δ and τ are fixed when ε → 0. *This is where the linear part of the rate gets its own lower bound*, see Section 4, item 3.

**Lemma 14.** Checked: m ≤ 2ηT/log(5/4) < 9ηT; 14/3+6 < 11; T/(4m) ≥ 1/(36η) > 27 log T; |E| ≤ CT^{−27}. The cost T²/log³T with T = r^{1.2} beats r².

**Proposition 13 (upper bound).** Correct. The order of the choices is consistent: 1/σ = e^{r^{1.2}} against e^{−ρ²/2} = e^{−r^{1.4}/2}; Hölder with p = 1+1/r costs O((r/ℓ)²). For s_k ≤ 0 no regularization error occurs, because ψ_σ ≥ log|·| and Z_{ℓ'}(s) ≤ exp(ℓ'²p(s)) by Theorem 1(c). For s_k > 0 the error is s(δ+½C_δ²σ²). Uniform in k and in the shift y by stationarity.

**Theorem 2.** The change of variables θ' = 2πθ is right (θ_c = 2/(πA_+) becomes 4/A_+). Strict monotonicity follows from P(θ) = o(θ).

**Theorem 3.** One-sided derivatives, monotone convergence and the choice of m checked, also on {g = 0} and on {−g = A_+}.

## 3. Line-by-line check of `constructor_A2.md`

**Lemma 15.** Recomputed: V(z) = ½|z|²−½N+½N log N on D_1, ∫V dβ = ½N²log N−¼N², Σ_{k<N}log k! = ½N²log N−¾N²+O(N). The terms N²log N and N² cancel. The L² bound: every ρ̃_j has a bounded density, integral 0 and support in a disc of fixed radius; the Neumann solutions extend by 0 with the right divergence; bounded overlap by δ_0-separation. Correct.

**Lemma 16.** The area outside the tiles is a multiple of π; the pieces have opening angles between π/(13R_1) and 2π/(15R_1); the points of modulus R_1−5 are ≥ 0.14 apart. Points of Λ, centres and outer points are 0.1-separated. Correct.

**(3.1), (3.2).** Submean property of log|F|, mean of |y|²/2 over D(z,1) is |z|²/2+¼. Λ depends on the profile s only, not on F; this is allowed, because (3.2) is a bound for each fixed s.

**Lemma 17.** After the exchange along a matching the points stay distinct: an exchanged point z' was not in Λ_0, and no other edge of the matching contains it. Gain probability ≥ ¼·¾. Four matchings give 3/64. Correct.

**(3.3).** The bookkeeping of the exponents is right: ½(1−ϵ)Σs−½Σs_+ = −½ϵΣs_+−½(1−ϵ)Σs_−; the edge sum absorbs the negative parts because ½(1−ϵ) ≥ ¼ > ⅛. Only the zero mode gives C/ϵ. Then n → ∞ with ϵ fixed.

**Theorem 4(b).** The change of variables gives H(R_a|P) = H(R|P)+2an−(1−e^{−2a})E_RΣ_{k<n}|ζ_k|²; signs in (4.2) are right. E_RΞ is bounded: off 𝓑 by 3, on 𝓑 by Hölder, since P(𝓑) ≤ 2exp(−ϱ^{2.15}) beats e^{Cϱ²}; this needs p'|s| < 2/π and p(p's) < ∞. Then Jensen for the probability measure R⊗dA/|D|. *Reading of the proof:* under the tilted law the mean of |F̂|² per unit area is at most 1+πs/2 (in fact equal to it in the limit), and p'(s) = E Ū is bounded by Jensen's inequality. Section 5 tests this identity.

**Corollary 5.** θ_1g/2π = −2/π+2v/(πA_+) and 1+πs/2 = (A_+−|g|)/A_+ are right; the layer-cake argument in (a) is right (f is non-increasing).

## 4. The points of the task

1. **Existence of p, and where it is finite.** Proved. With Theorem 4 the precise statement is: p(s) < ∞ **exactly for s ≥ −2/π**; the end point is included. (Theorem 1 alone leaves it open.)
2. **Localisation.** The exponential moment is the one of r²n̄, not of r n̄: for every fixed θ with −4/A_− < θ < 4/A_+,
 lim r^{−2} log E exp(θ r² n̄(r,h)) = ∫_ℂ p(θΔh/2π) dA.
 In A this is proved as an upper bound for the truncated functional V_r, which is all that Theorem 2 needs. For r²n̄ itself it follows from the short proof of the upper bound in `constructor_A3.md`, Section 5.2, and Theorem 2. (Without A3: on 𝓖_r^c use Hölder's inequality, (8.1) and the bound E exp(p'θX_r) ≤ e^{Cr²}, p' > 1 close to 1.) The convergence is locally uniform in the open interval by convexity. Uniformity up to the end point is neither claimed nor needed. Only the continuity of Δh is used; the source assumes h ∈ C²₀ (Section 1.4.4, Theorem 1.4), so nothing is lost.
3. **Gärtner–Ellis at the boundary.** p is not known to be differentiable, and P is not steep at 4/A_+ for generic h, so the theorem cannot be applied to X_r. The text does not do this. It proves a full large deviation principle for the functionals with ε > 0, whose limiting functions are finite on all of ℝ and are limits of differentiable ones (Lemma 6). Their rate functions are finite everywhere and converge to J_+ from above in the sense of Lemma 11, also for κ > κ_c. So the lower bound for the linear part is proved, not assumed.
4. **Both signs and the neighbouring regimes.** The lower deviations are the statement for −h. As κ → 0, J_±(κ) ~ κ²/(2σ²‖Δh‖²_{L²}), which is Corollary 3 in `paper/tsirelson-moderate`; this follows from Theorem 1 there for the given h. As κ → ∞, J_±(κ) = 4κ/A_±−P(±4/A_±)+o(1) for *every* h, by Theorem 4; the leading term is the constant of the regime r ≪ t ≪ r³.
5. **Normalization.** In the source the event is {r n(r,h) > tσ‖Δh‖_{L²}} (n centred), σ² = ζ(3)/16π. So t = Kr corresponds to κ = Kσ‖Δh‖_{L²}. Correct in the text.
6. **Is N078 answered?** See Section 6.
7. **Literature.** See Section 8.

### Required fixes
- **F1 (scope, Section 13 of A).** "The asymptotics of log P{±r n̄ > t} is known for all t ≫ 1" needs one exception: if h has one sign (M_± = 0) and t/r³ tends to the end point ‖h‖_{L¹}/π of the range, the event approaches a hole event, and nothing is proved in A. (There the answer can depend on the speed of the approach if {h ≠ 0} has a bad boundary, for example a disc without a segment. If {h ≠ 0} is a Jordan domain with piecewise C² boundary without cusps, the formula extends to the end point: `constructor_A3.md`, Section 10, item 3, with fix G3 of `audit_hostile_A3.md`.)
- **F2 (end point).** On the sheet write "finite for s ≥ −2/π", and P(±4/A_±) < ∞ for every h.
- **F3 (interpretation).** "The excess κ−κ_c is carried by one well near a maximum point" is not proved: Theorem 3 is a formula for the rate, there is no statement on the field conditioned on the event. Call it an interpretation.
- **F4 (small s).** Section 12, item 1: Theorem 1 of the companion paper is about X_r for a given h. It gives the asymptotics of J_± directly. For p(s) = (πζ(3)/8+o(1))s² one more step is needed: with q(s) = p(s)/s², c = πζ(3)/8, functions g that are close to a step function with the values 1 and −M on sets of areas proportional to M and 1 give q(λ)+Mq(−Mλ) = c(1+M)+o(1). For M = 1, 2 this yields q(λ)−c = 2(q(2λ)−c)+o(1), and as q is bounded, q → c.
- **F5 (credit).** Mention the background on additive functionals of stationary Gaussian processes: M. D. Donsker, S. R. S. Varadhan, Comm. Math. Phys. 97 (1985), 187–210; W. Bryc, A. Dembo, J. Theoret. Probab. 10 (1997), 307–332; B. Bercu, F. Gamboa, A. Rouault, Stochastic Process. Appl. 71 (1997), 75–90. For quadratic functionals the principle with the Legendre transform is known there also when the limit is not steep, so that the rate function has a linear part. This does not touch the novelty.

### Optional
- **O1.** One formula for both signs: n̄(r,h) satisfies the large deviation principle on ℝ with speed r² and rate function J(κ) = sup_θ(θκ−P(θ)), θ ∈ [−4/A_−, 4/A_+] (the remark at the end of Section 10 of A).
- **O2.** With Theorem 4(a), Theorems 1–3 do not need the interpolation theorem of Seip and Wallstén. The a priori bound E exp(∫bŪ) ≤ e^{Cr²}, b ≥ −β_0 > −2/π, follows from Lemma 4 for weights: E exp(−∫w_1Ū) ≤ Z_Q(−β) if 0 ≤ w_1 ≤ β1_Q.
- **O3.** p(s) ≥ π^{−1}(1−τ+τ log τ), τ = 1+πs/2, for all s ≥ −2/π (Gaussian trial law); this gives an explicit upper bound for J. (Done, with more, in Theorem 7 and Corollary 8 of `constructor_A3.md`.)

## 5. Numerical tests (evidence only; `code_audit_A/`)

All runs are Markov chains (random blocks of Taylor coefficients, with moves that scale a block), started from two different states; the errors are standard errors over 20 to 24 chains. Finite radius, so agreement is expected up to boundary effects.

**(a) Tilted law of density ∝ exp(s∫_{|z|<ϱ}Ū)** (`virial_check.py`, `out_virial.txt`). τ = 1+πs/2 is the predicted mean of |F̂|² in the bulk; p'(s) is the bulk mean of Ū; Theorem 7 predicts p' ≤ ½log τ for s < 0, p' ≥ ½log τ for s > 0.

| s | ϱ | bulk mean of |F̂|² | τ | p'(s) | ½log τ |
|---|---|---|---|---|---|
| −0.6 | 7 | 0.098 ± 0.003 | 0.058 | −1.454 ± 0.021 | −1.428 |
| −0.5 | 7 | 0.229 ± 0.004 | 0.215 | −0.913 ± 0.014 | −0.770 |
| −0.4 | 4.5 | 0.392 ± 0.009 | 0.372 | −0.580 ± 0.013 | −0.495 |
| −0.3 | 4.5 | 0.524 ± 0.009 | 0.529 | −0.390 ± 0.010 | −0.319 |
| −0.2 | 4.5 | 0.699 ± 0.007 | 0.686 | −0.215 ± 0.006 | −0.189 |
| −0.1 | 4.5 | 0.858 ± 0.005 | 0.843 | −0.091 ± 0.003 | −0.085 |
| 0.15 | 4.5 | 1.245 ± 0.008 | 1.236 | 0.133 ± 0.003 | 0.106 |
| 0.5 | 4.5 | 1.788 ± 0.015 | 1.785 | 0.342 ± 0.005 | 0.290 |
| 1 | 4.5 | 2.554 ± 0.026 | 2.571 | 0.552 ± 0.006 | 0.472 |
| 2 | 4.5 | 4.089 ± 0.052 | 4.142 | 0.814 ± 0.007 | 0.711 |
| 3 | 4.5 | 5.599 ± 0.064 | 5.712 | 0.986 ± 0.007 | 0.871 |

The identity E|F̂|² = τ holds up to 2 per cent for s > 0 and up to 0.02 for −0.5 ≤ s < 0; the deviations go towards the value 1 outside the disc, as expected for a finite radius. Near s = −2/π = −0.637 the deviation is larger and decreases with ϱ (at s = −0.6: 0.116 for ϱ = 4.5, 0.098 for ϱ = 7, limit 0.058). The bounds of Theorems 4(b) and 7 hold in all cases, and p'(s)−½log⟨|F̂|²⟩ increases in s through all eleven values (from −0.29 to 0.13), as the convexity of p−p_G requires (`predict.py`, `out_predict.txt`). Integration gives p(−2/π) ≈ 0.36 (not a rigorous value; Theorem 7 gives ≥ 1/π).

**(b) Localisation formula** (`local_check.py`, `out_local.txt`). h(x) = (1−|x|²)⁴ on the unit disc, A_+ = 16, A_− = 4, law ∝ exp(θr²n̄(r,h)). Prediction: E_θ n̄ → P'(θ) = ∫(Δh/2π)p'(θΔh/2π)dA, computed from the table above.

| θ | r = 4 | r = 8 | r = 11 | extrapolated in 1/r from r = 8, 11 | P'(θ) |
|---|---|---|---|---|---|
| 0.225 (critical value 0.25) | 0.287 ± 0.013 | 0.446 ± 0.012 | 0.480 ± 0.016 | 0.57 ± 0.07 | 0.556 |
| −0.8 (critical value −1) | −0.689 ± 0.012 | −0.871 ± 0.009 | −0.931 ± 0.005 | −1.09 ± 0.03 | −1.045 |

The approach is of order 1/r (larger radii were not finished; they are not needed). For comparison, the exact variance (`variance_exact.py`): r²Var n̄ = 1.150 (r = 4), 1.498 (r = 8), limit 1.648. The Gaussian (linear response) values at these two θ would be 0.371 and −1.319, so the data distinguish the formula from linear response, in both directions.

**(c) Lemma 16** (`gram_admissible.py`): for random and for clustered admissible sets n^{−2}log det Γ ≥ −1.12 for all sizes tried; no decay with n.

**(d) Lemma 18**: see `audit_hostile_A3.md`, Section 2.

## 6. Solved or partial?

**The four earlier regimes and Theorem 2 fit together without a gap.** I proved this for the first version of this report by passing to subsequences with t/r → κ and t/r³ → c; it is now Corollary 9 of `constructor_A3.md`, with the same proof: put 𝓡_±(r,t) = r²J(±t/r) for t ≤ r² and 𝓡_±(r,t) = r⁴J_{±h}(t/r³) for t > r²; then log P{±r n̄(r,h) > t} = −(1+o(1))𝓡_±(r,t), uniformly for t ≥ t_0, r ≥ r_0 (for ±h ≤ 0: up to t ≤ (1−ϵ)r³‖h‖_{L¹}/π).

**Recommendation: solved.** Reasons.
- The source asks no precise question. It says that there are "no results about large or huge deviations … when t is comparable or much larger than r". The sheet's restatement asks for "the order of magnitude, and ideally the exact asymptotics (rate function)". The limit now exists in every regime, its value is given, and one formula covers all t.
- The only part that is not explicit at t ≍ r is one universal function p of one real variable, which does not depend on h. It is the free energy of the field log|F| and plays the same role as the pressure in the large deviation principles of statistical mechanics. A closed formula was not asked for and is not to be expected.
- What is known on p: its domain, p = p_G + (convex function with minimum 0 at s = 0) with an explicit p_G, boundedness at −2/π, p' → −∞ there, and the behaviour at 0. This is enough for the slope, for the presence of the linear part, for J ∈ C¹, and for both limits κ → 0 and κ → ∞.

What stays open, and should be said on the sheet: a closed formula or numerical values for p; differentiability of p; finiteness of κ_± if ∓Δh has degenerate maxima; the behaviour of the zeros conditioned on the deviation; the degenerate end point of F1 for general h.

*If one insists on an explicit rate function, the status would be partial. I do not recommend this reading, because the source and the sheet do not ask for it.*

## 7. Accepted text for the sheet (all parts, including `constructor_A3.md`)

*Head:*
```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved: for every real $h\in C^2_0$ the asymptotics of
$\log\P\{\pm r\,\bar n(r,h)>t\}$ are known to first order for all $t\ge t_0$, uniformly in $t$. Let $A_+=\max(-\Delta h)$, $A_-=\max\Delta h$, $M_\pm=\max(\pm h)$.
For $t=\kappa r$ with fixed $\kappa>0$ the value is $-J(\pm\kappa)\,r^2$, where $J$ is the Legendre transform of $\theta\mapsto\int_\C p(\theta\Delta h/2\pi)\,dA$ and $p$
is a universal function of one variable, the free energy of $\log|F|$, for which no closed formula is known (fourth pass, December 2026). For $r\ll t\ll r^3$ it is
$-4rt/A_\pm$; for $t=cr^3$ it is $-J_{\pm h}(c)\,r^4$, the value of a convex variational problem of obstacle type; for $t\gg r^3$ it is
$-\frac{t^2}{2M_\pm^2r^2}\log\frac t{r^3}$ if $M_\pm>0$. For $t\ll r$ the asymptotics are Gaussian (problem N077). One case is excluded: $\pm h\le0$ and $t$ close to the
largest possible value $\frac{r^3}\pi\|h\|_{L^1}$.
```
*Theorems (section "Our progress"):*
```latex
Let $\bar U(z)=\log|F(z)|-\frac12|z|^2+\frac\gamma2$ ($\gamma$ is Euler's constant); its law is invariant under translations and $\E\bar U=0$.
\begin{theorem*}[free energy]
For every real $s$ the limit $p(s)=\lim_{L\to\infty}L^{-2}\log\E\exp\bigl(s\int_{[0,L]^2}\bar U\,dA\bigr)\in[0,\infty]$ exists. It is finite for
$s\ge-\frac2\pi$ and infinite for $s<-\frac2\pi$. With $\tau=1+\frac{\pi s}2$, the function $p(s)-\frac1\pi(\tau\log\tau-\tau+1)$ is convex and continuous on
$[-\frac2\pi,\infty)$, and it has its minimum, $0$, at $s=0$. In particular $p$ is strictly convex, $p(0)=p'(0)=0$, and the one-sided derivatives of $p$ are
$\le\frac12\log(1+\frac{\pi s}2)$ for $-\frac2\pi<s<0$ and $\ge\frac12\log(1+\frac{\pi s}2)$ for $s>0$.
\end{theorem*}
\begin{theorem*}[large deviations, $t=\kappa r$]
Let $h\in C^2_0$ be real, $h\not\equiv0$, and $P(\theta)=\int_\C p\bigl(\frac{\theta\,\Delta h}{2\pi}\bigr)dA$; this is finite exactly for
$-\frac4{A_-}\le\theta\le\frac4{A_+}$. Then $\bar n(r,h)$ satisfies the large deviation principle on $\R$ with speed $r^2$ and rate function
$J(\kappa)=\max_\theta(\theta\kappa-P(\theta))$. In particular, for every $\kappa>0$,
\[
\lim_{r\to\infty}r^{-2}\log\P\{\pm r\,\bar n(r,h)>\kappa r\}=\lim_{r\to\infty}r^{-2}\log\P\{\pm r\,\bar n(r,h)\ge\kappa r\}=-J(\pm\kappa).
\]
$J$ is convex and continuously differentiable, $J(0)=J'(0)=0$, and $J$ is strictly monotone on each half-line. Moreover
\begin{gather*}
J(\pm\kappa)\sim\frac{\kappa^2}{2\sigma^2\|\Delta h\|_{L^2}^2}\quad(\kappa\to0),\qquad
J(\pm\kappa)=\frac{4\kappa}{A_\pm}-P\Bigl(\pm\frac4{A_\pm}\Bigr)+o(1)\quad(\kappa\to\infty),\\
J(\kappa)\le\max_{-4/A_-\le\theta\le4/A_+}\Bigl(\theta\kappa-\frac1\pi\int_\C\Bigl(1+\frac{\theta\Delta h}4\Bigr)\log\Bigl(1+\frac{\theta\Delta h}4\Bigr)dA\Bigr).
\end{gather*}
\end{theorem*}
\begin{theorem*}[linear part]
Let $\kappa_+\in(0,\infty]$ be the left derivative of $P$ at $\frac4{A_+}$. For $\kappa>0$, $J'(\kappa)=\frac4{A_+}$ if and only if $\kappa\ge\kappa_+$; so
$J(\kappa)=\frac{4\kappa}{A_+}-P(\frac4{A_+})$ for $\kappa\ge\kappa_+$. One has $\kappa_+\ge\frac1{4\pi}\int_\C\Delta h\,\log(1+\frac{\Delta h}{A_+})\,dA>0$. If
$|\{-\Delta h\ge A_+-\delta\}|\le C\delta$ for small $\delta>0$, then $\kappa_+<\infty$; this holds if $h\in C^4$ and all maximum points of $-\Delta h$ are
non-degenerate. If $-\Delta h=A_+$ on a set of positive measure, then $\kappa_+=\infty$. For lower deviations replace $h$ by $-h$.
\end{theorem*}
\noindent\emph{Interpretation} (not proved as a statement on the conditioned field): for $\kappa\le\kappa_+$ the deviation is spread over the support of
$\Delta h$; beyond $\kappa_+$ the excess is produced by one region of area $o(r^2)$ near a maximum point of $-\Delta h$ in which $|F|$ is very small.
\begin{theorem*}[one formula for all $t$]
Let $J_h$ be the function in the theorem on macroscopic deviations below. Put $R_\pm(r,t)=r^2J(\pm t/r)$ for $0<t\le r^2$ and $R_\pm(r,t)=r^4J_{\pm h}(t/r^3)$ for $t>r^2$. For every $\varepsilon>0$ there are $r_0,t_0$ such that
\[
\bigl|\log\P\{\pm r\,\bar n(r,h)>t\}+R_\pm(r,t)\bigr|\le\varepsilon R_\pm(r,t)\qquad\text{for all }r\ge r_0,\ t\ge t_0;
\]
if $M_\pm=0$, this holds for $t_0\le t\le(1-\varepsilon)\frac{r^3}\pi\|h\|_{L^1}$, and the probability is $0$ for $t\ge\frac{r^3}\pi\|h\|_{L^1}$.
\end{theorem*}
\noindent\emph{Less smooth $h$.} Let $h$ be bounded, Borel, with compact support and not a.e.\ zero. If $\Delta h$ is an integrable function with
$A_+=\operatorname{ess\,sup}(-\Delta h)<\infty$ and $\int(\Delta h)_+\log(2+(\Delta h)_+)\,dA<\infty$, then $r^{-2}\log\P\{r\,\bar n(r,h)>\kappa r\}\to-J(\kappa)$ for all $\kappa>0$, with
the same formula (maximum over $0\le\theta\le4/A_+$). In all other cases $r^{-2}\log\P\{r\,\bar n(r,h)>\kappa r\}\to0$ for every $\kappa>0$ (example: the indicator function of a disc).
```
*Main steps of the proof:*
```latex
Write $\hat F(z)=F(z)e^{-|z|^2/2}$, $g=\Delta h$, $\psi_\varepsilon(v)=\frac12\log(|v|^2+\varepsilon^2)+\frac\gamma2$; then $\bar U=\psi_0(\hat F)$ and
$2\pi r^2\bar n(r,h)=\int g(z/r)\,\bar U\,dA$. For bounded $w\ge0$ with bounded support let $\Phi(w)=\log\E\exp(-\int w\,\bar U\,dA)\in[0,\infty]$.

(1) \emph{Two inequalities.} For $0\le w\le w'$ and $a,b\ge0$ (bounded, with bounded supports)
\[
\Phi(w)+\Phi(w'+a)\ge\Phi(w')+\Phi(w+a),\qquad
\E e^{\int(b-w)\bar U\,dA}\le\E e^{\int b\,\bar U\,dA}\;\E e^{-\int w\,\bar U\,dA}.
\]
It suffices to consider finitely many values $V_i=\hat F(z_i)$ and $\psi_\varepsilon$, $\varepsilon>0$, in place of $\psi_0$. The function $(|v|^2+\varepsilon^2)^{-\beta/2}$ is a mixture of the functions
$e^{-u(|v|^2+\varepsilon^2)}$, $u>0$. Under the density proportional to $e^{-\sum u_i|V_i|^2}$ the vector $V$ is again Gaussian, with a covariance matrix $\Gamma_u\le\Gamma$. Since
$\partial_{u_i}\partial_{u_j}\log\E e^{-\sum u_i|V_i|^2}=|(\Gamma_u)_{ij}|^2\ge0$, the mixing variables $u_i$ have a log-supermodular joint density, and by the FKG inequality
$\partial_{w_i}\partial_{w_j}\Phi=\frac14\operatorname{Cov}(\log u_i,\log u_j)\ge0$; this is the first inequality. For the second, $V=V'+Y$ in law, where $V'$ has covariance $\Gamma_u$ and $Y$ is
independent and circular; as $\psi_\varepsilon$ is subharmonic, Jensen's inequality gives $\E e^{\sum b_i\psi_\varepsilon(V_i)}\ge\E e^{\sum b_i\psi_\varepsilon(V_i')}$.

(2) \emph{Free energy for $s<0$.} By (1), $\E e^{s\int_A\psi_\varepsilon(\hat F)}$ is supermultiplicative in $A$ for every $\varepsilon\ge0$. So the free energy $p_\varepsilon(s)$ of $\psi_\varepsilon$ is a supremum over $L$,
and $p_\varepsilon(s)\uparrow p(s)$ as $\varepsilon\downarrow0$. For $s<-\frac2\pi$ let the first $\varrho^2+O(\varrho^{3/2})$ Taylor coefficients be of size $e^{-\varrho}$: the cost is $2\varrho^3$, the gain $\pi|s|\varrho^3$, so
$p(s)=\infty$. For $s=-(1-\epsilon)\frac2\pi$ average over the shifts of a lattice with four points in each cell of area $\pi$. The probability that $|\hat F|\le e^{-s_z}$ at one chosen
point $z$ of each cell is at most $e^{Cn^2-2\sum s_z}$ ($n^2$ cells), because the determinant of the covariance matrix is at least $e^{-Cn^2}$ (Vandermonde determinant and the
energy of a neutral system). The freedom in the choice of the points gives a further factor $e^{-c\sum|s_z-s_{z'}|}$ over neighbours, so the sum over all profiles is at most
$e^{Cn^2}/\epsilon$, and $p$ stays bounded as $\epsilon\to0$.

(3) \emph{Regularized functionals.} For $\varepsilon>0$ the field in disjoint squares of side $\ell$ is replaced by independent fields built from the white noise in these squares, with an
error whose exponential moments are $e^{O(r^2/\ell)}$. Hence $S_r=\int[g_+(z/r)\psi_{\varepsilon_1}(\hat F)-g_-(z/r)\psi_{\varepsilon_2}(\hat F)]dA$ satisfies a large deviation principle whose rate function is
the Legendre transform of a function that is finite on all of $\R$.

(4) \emph{Lower bound.} If $F'$ is an independent copy, $(F+\eta F')/\sqrt{1+\eta^2}$ has the law of $F$. Given $F$, the conditional mean of its statistic is at least $S_r-\delta r^2$
$(\varepsilon_1\ll\eta=\varepsilon_2\ll1)$ and its conditional variance is $O(r^4)$; so $\P\{2\pi r^2\bar n>xr^2\}\ge c_\delta\P\{S_r>(x+2\delta)r^2\}$. Let $\varepsilon_i\to0$. As the rate functions in (3) are
finite everywhere, this also covers the linear part. The same device gives $p_\varepsilon(s)\to p(s)$ for $s>0$.

(5) \emph{Upper bound.} Let $0<\theta'=\frac\theta{2\pi}<\frac2{\pi A_+}$. By the second inequality in (1), $\E e^{\theta r^2\bar n(r,h)}$ is at most the product of the exponential moments of the parts with $g_+$ and
$g_-$. For the first part use $\bar U\le\psi_\varepsilon(\hat F)$ and (3). For the second let $w=\theta'g_-\le\beta<\frac2\pi$, let $Q$ be a square that contains its support, and let $\beta_1<\dots<\beta_m=\beta$ be equidistant levels and
$E_j=\{\beta_{j-1}<w\le\beta_j\}$. Add the functions $\beta_j\mathbf 1_{rE_j}$ in the order $j=1,\dots,m$. By the first inequality in (1) the increment of $\Phi$ in step $j$ is at most its increment
when $\beta_j\mathbf 1_{rE_j}$ is added to $\beta_j\mathbf 1_{r(Q\setminus E_j)}$. By (2) the latter is $r^2|E_j|\,p(-\beta_j)+o(r^2)$. So $\Phi(w(\cdot/r))\le r^2\int p(-w)\,dA+o(r^2)$ as $m\to\infty$, and
$\limsup r^{-2}\log\E e^{\theta r^2\bar n(r,h)}\le P(\theta)$; now use Markov's inequality.

(6) \emph{The explicit part of $p$.} Let $D$ be a disc of radius $\varrho$ and $n\approx\varrho^2$. If $(\zeta_k)_{k<n}=\rho\,G$ with $\rho^2=\frac1n\sum_{k<n}|\zeta_k|^2$, then $\rho$ and $G$ are independent,
$\log\E\rho^{s|D|}=|D|\bigl(\frac1\pi(\tau\log\tau-\tau+1)+o(1)\bigr)$, and the other factor is the exponential moment of a linear functional, which is log-convex in $s$. (The proof uses the scaling
$\zeta_k\mapsto e^a\zeta_k$, $k<n$, and the Gibbs variational principle, which also takes care of the coefficients with $k\ge n$.) The statements on $J'$ and $\kappa_+$ follow by convex duality.

(7) \emph{All $t$.} If the formula failed for a sequence $(r_j,t_j)$ with $r_j,t_j\to\infty$, pass to a subsequence along which $t_j/r_j$ and $t_j/r_j^3$ converge in $[0,\infty]$; each of the five cases
($t\ll r$, $t\asymp r$, $r\ll t\ll r^3$, $t\asymp r^3$, $t\gg r^3$) is covered by one of the theorems, and $r^2J(t/r)$ and $r^4J_h(t/r^3)$ are both asymptotic to $4rt/A_+$ for $r\ll t\ll r^3$.
```
*Credit and open points:*
```latex
\emph{Credit.} The order $r^2$, the slope $4/A_\pm$ and the threshold are from the first pass; the asymptotics as $\kappa\to0$ are from problem N077. Large deviations of
additive functionals of stationary Gaussian processes go back to Donsker and Varadhan \cite{DV85}; for quadratic functionals linear parts of the rate function, in cases
where the limit of the exponential moments is not steep, are known \cite{BD97,BGR97}. For finite Gaussian vectors and negative exponents the first inequality in (1) with $w=0$ is due to
Wei \cite{Wei14}; the second one is the complex form of an inequality of Lan, Ouimet and Sun \cite{LOS25}. The first inequality in (1) rests on the FKG inequality \cite{FKG71}.
The theorems above are new as far as we can tell.

\emph{Still open:} a closed formula for $p$; differentiability of $p$; whether $\kappa_+<\infty$ when $-\Delta h$ has degenerate maxima; the behaviour of the zeros conditioned on the
deviation; and, if $\pm h\le0$, the case $t/r^3\to\frac1\pi\|h\|_{L^1}$, where the event approaches the hole event for the set $\{h\ne0\}$ and the answer depends on the regularity of its boundary.
```
Do not write "explicit rate function", and do not write that one well "carries" the excess without the word interpretation.

## 8. Novelty

**New as far as I can tell:** the existence of the limit at t = κr, its value, the domain of p, the convexity of p−p_G, the variational form, the dichotomy κ_c < ∞ or κ_c = ∞, the criterion for bounded h, and the uniform formula for all t. For the inequalities of Lemma 18 see `audit_hostile_A3.md`, Section 6.

*Searched, 22 December 2026.* arXiv: 22 queries (Gaussian entire function, 24 items, all titles; Gaussian analytic functions with large deviations; linear statistics of zeros with large or moderate deviations; hole probability; overcrowding; Bargmann–Fock; functionals of stationary Gaussian processes; one-component plasma). Works citing the source and its neighbours, by title: Nazarov–Sodin 2010 (48), Nazarov–Sodin on normality (70), Nazarov–Sodin–Volberg 2008 (42), Krishnapur 2006 (50), Tsirelson 2008 (10) and 2019 (1), the survey of Ghosh and Nishry (31), Nishry–Wennman (16). Three web searches. One large citation index was not available (request limit).

*Read or consulted.* Nazarov–Sodin 2010, Section 1.4.4. Tsirelson 2008, introduction: he notes that the field log|F| "has some, but not all exponential moments" and that his condition "leaves a small gap" to large deviations (c²/r = const); no result there. Tsirelson 2019, introduction. arXiv:2602.24193 (hole event for power-exponential weights), 2610.23697 (sum rules, cumulants), 2605.17296, 2605.20587 (entropic repulsion of Gaussian fields; other class), 2412.06086: none treats unconditioned smooth statistics at speed r². The results of Zeitouni–Zelditch, Butez, Ghosh–Nishry, Nishry–Wennman, Dinh–Ghosh–Wu are at speed r⁴.

*Background to be credited (F5).* Bryc and Dembo (1997, Theorem 2.1) prove the large deviation principle for ∫X_t²dt, X a stationary Gaussian process, with the Legendre transform as the rate function also when the limit is not steep; Bercu, Gamboa and Rouault (1997) treat Toeplitz quadratic forms and explain the linear part by extreme eigenvalues. Unbounded functionals of order o(x²) are treated there, too, but not the logarithm, and no weights that vary in space.

Bibliography for the sheet:
```latex
\bibitem{DV85} M.~D.~Donsker, S.~R.~S.~Varadhan, \emph{Large deviations for stationary Gaussian processes}, Comm.\ Math.\ Phys.\ \textbf{97} (1985), 187--210, DOI 10.1007/BF01206186.
\bibitem{BD97} W.~Bryc, A.~Dembo, \emph{Large deviations for quadratic functionals of Gaussian processes}, J.\ Theoret.\ Probab.\ \textbf{10} (1997), 307--332, DOI 10.1023/A:1022656331883.
\bibitem{BGR97} B.~Bercu, F.~Gamboa, A.~Rouault, \emph{Large deviations for quadratic forms of stationary Gaussian processes}, Stochastic Process.\ Appl.\ \textbf{71} (1997), 75--90, DOI 10.1016/S0304-4149(97)00071-9.
\bibitem{FKG71} C.~M.~Fortuin, P.~W.~Kasteleyn, J.~Ginibre, \emph{Correlation inequalities on some partially ordered sets}, Comm.\ Math.\ Phys.\ \textbf{22} (1971), 89--103, DOI 10.1007/BF01651330. For densities on $\R^N$: C.~J.~Preston, ibid.\ \textbf{36} (1974), 233--241; S.~Karlin, Y.~Rinott, J.\ Multivariate Anal.\ \textbf{10} (1980), 467--498.
\bibitem{Wei14} A.~Wei, \emph{Representations of the absolute value function and applications in Gaussian estimates}, J.\ Theoret.\ Probab.\ \textbf{27} (2014), 1059--1070, DOI 10.1007/s10959-013-0486-z.
\bibitem{LOS25} G.~Lan, F.~Ouimet, W.~Sun, \emph{Results related to the Gaussian product inequality conjecture for mixed-sign exponents in arbitrary dimension}, preprint (2025), arXiv:2505.09976.
```

## 9. Not checked
- The earlier regimes (t ≪ r, r ≪ t ≪ r³, t = cr³, t ≫ r³): taken from the sheet, where they are recorded as verified.
- The interpolation theorem of Seip and Wallstén; by O2 (and `constructor_A3.md`, Section 9) it is not needed for the new theorems.
- Heuristic item 5 of Section 12 of A (superseded by Theorem 4 and Corollary 5).

Final version: Tuesday, 22 December 2026, 03:06 PT.
