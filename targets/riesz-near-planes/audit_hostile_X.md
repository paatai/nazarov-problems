Curated by Paata Ivanisvili

# Hostile audit of n045_X_audit_version/constructor_E_M.md (N045, Theorem X: at a maximum of the Gaussian density the s-Riesz field may point inwards)

**Verdict. Theorem X (a) and (b): VALID WITH FIXES.** No error in a formula, a sign or the logic; the fixes are completions of the proof, the statements stay as they are. The case s > p is only a sketch in the text and is not proved there; Section 4 contains a complete proof, so that the conjecture is false for all s in a neighbourhood of p.

Text read: md5 32ab3618646f0912bbac7e71fafc2655. Started 30 December 2026, 12:45 PT, finished 30 December 2026, 13:06 PT. No blind reconstruction of this text was read.

| Statement | Verdict |
|---|---|
| 1.1, field to first order in h | **VALID.** Constant, sign, vertical part, principal value and error recomputed; c_p = \|S^p\|/4; the error is even O(h²) |
| 1.2, density to second order, small t, convergence of the maximum points | **VALID** |
| 1.3, choice of η and H_L, conditions (A), (B), attained maximum, \|x−z'\|²/t' < (p−1)/2 | **VALID WITH FIXES** (issue 5: the sign of q_L far out was only asserted; proved here) |
| **Theorem X (a)**, s = p, 2 ≤ p ≤ n−1 | **VALID WITH FIXES** (issues 1–5, completions only; the statement does not change) |
| **Theorem X (b)**, p−τ_p < s < p | **VALID WITH FIXES** (issues 6, 7) |
| s > p (marked as sketch) | **not proved in the text** ("the rest is the same" is not correct). A complete proof is in Section 4: Theorem X (c) |
| Section 3, numbers for s = 2, n = 3 | reproduced with own programs |
| Section 4 of the text (heuristic) | not audited; the first order identity in (i) is right if η(0) = 0; for η(0) ≠ 0 the left side is infinite to first order |

**Scope.** Theorem X refutes the scalar inequality tr 𝕀 ≥ 0. It does not refute the condition 𝕀(ν) ≠ 0 of the sheet: to first order 𝕀 = c_p h∫η g[(x⊗x/t−1_p) ⊕ e⊗e]dx, and the entry in the direction e is positive.

## 1. The attacks asked for

| Attack | What I did | Result |
|---|---|---|
| First order of I, constant and sign | direct computation again; second derivation with the stress tensor (Section 2); numerics for p = 2, 3, 4 and both signs of the bracket | right |
| Vertical part | opposite sheets repel: (v_x−v_y)·v_x > 0; ∫b²(\|w\|²+b²)^{−(p+1)/2}dw = \|S^{p−1}\|Ab | right |
| Principal value | near the diagonal the symmetrized integrand is O(\|x−y\|^{1−p}), p ≥ 2; at infinity the text says nothing | issue 1 |
| Error O(h² log 1/h) | same sheet O(h²); factor 1+h²H: O(h²), since ∫K(x−y)dy = 0 on spheres; derivative of η: ≤ Chb∫\|w\|²(\|w\|²+b²)^{−(p+3)/2}\|w\|dw = O(h² log 1/h), and the leading part is odd in w, so even O(h²); where η(x) = 0 we have η(y) = O(\|w\|²) | right |
| Other centres z_0, uniformity | translation in ℝ^p; uniform on compact sets of (z_0,t_0) | issue 3 |
| Second order of Θ | remainder P_t[h²H(e^{−h²η²/2t}−1)+(e^{−h²η²/2t}−1+h²η²/2t)] = O(h⁴) uniformly for t ≥ t_1; off the plane log cosh v ≤ v²/2 | right |
| Small t | one of \|u∓hη\| is ≥ hη, so the mean of the two signs is ≤ ½(1+e^{−h²η²/2t}); order of the constants: η, H → Ψ_*, compact set → δ_0 → t_1 → h | right, issue 4 |
| H_L, (A), (B), signs | H_L ≤ H_1 ≤ ‖H_1‖η²; ∫H_L → −δ < 0; Ψ = (P_t(η²)/2t)(λq_L−1) | right, issue 5 |
| \|x−z'\|²/t' < (p−1)/2, p = 2 | t' ≥ cL² with c independent of L, \|z'\| = o(L): the quotient is ≤ (2+o(L))²/(cL²) → 0. Only p > 1 is needed | right |
| Growth with exponent s | true, but not mentioned | issue 2 |
| Non-compact support for s < p | the odd part of (1+\|·\|²)^{−τ/2} about x at distance r ≥ 2\|x\| is ≤ 8τ\|x\|/r, so far masses give ≤ Cτ\|x\|∫r^{τ−2}dr = O(τ); near the diagonal \|x−y\|^{1−s} ≤ \|x−y\|^{1−p} | right, issues 6, 7 |

## 2. The points that decide the validity, own derivation

**(a) The sign of the first order term, second proof.** ν_h lives in ℝ^{p+1}, and there K(X) = X|X|^{−p−1} is the Newtonian kernel. So E = K∗ν_h satisfies curl E = 0, div E = |S^p|ν_h, and with F(X) = X e^{−|X|²/2t}

  I = |S^p|^{−1}∫[½|E|² div F − ΣE_iE_j∂_iF_j]dX (E·div E is the divergence of the stress tensor).

For the plane E = ±½|S^p|e, and I = 0. For the two sheets E = O(h) in the gap {|X_e| < hη(x)} (each sheet has density ½), and outside the field changes only by O(h). So the gap loses the pressure of the plane:

  I = −(|S^p|/4)∫_gap[½ div F − ∂_eF_e]dX + o(h) = −(|S^p|/8)∫2hη[div(xg) − g]dx + o(h) = (|S^p|/4) h ∫η[g − div(xg)]dx + o(h), g = e^{−|x|²/2t},

and g − div(xg) = (|x|²/t−(p−1))g. This is claim 1.1, since |S^p| = 2A|S^{p−1}|. (The O(h) change outside the gap enters linearly and contributes o(h): the mixed term of ν_h−plane with the plane, computed directly, is (|S^p|/2)h∫η[g−div(xg)]dx, exactly the linear part of the gap. The complete proof is the direct one of the text.) The direct integrals: ∫_0^∞[1−(1+ρ^{−2})^{−(p+1)/2}]dρ = (p+1)∫_0^{π/2}sin^{p+1}θdθ = p∫_0^{π/2}sin^{p−1}θdθ = pA.

**(b) Why the maximum can sit on the spot.** On ℝ^p, Θ−1 = h²Ψ+O(h⁴), Ψ = P_tH−P_t(η²)/(2t). The gain P_tH and the loss P_t(η²)/(2t) have the quotient λq_L. For 1 ≪ t ≪ L² the negative ring at distance L is not seen and q_L ≈ 2t/∫η² grows linearly; for t ≫ L² the ring makes q_L negative. So the maximum S_L ~ L² of q_L is attained at t ~ L², and for λ slightly above 1/S_L the gain wins only near this point, t' ~ L². There the whole spot lies in {|x−z'|² < (p−1)t'/2}, where the first order term of I is negative. No condition of first order in h is imposed by the maximum: this is the reason why the conjecture fails.

**(c) Stability in s.** ν_h has the strict gap M_h > 1, while a (modified) plane has density ≤ 1+O(τ) at **all** centres and scales. So the maximum cannot escape for small τ, and I is continuous. How small: for the example h = .05 of the table, τ = 1.5·10⁻⁴ is allowed and τ = 3·10⁻⁴ is not (the supremum moves to t = ∞). "Near p" means very near in this construction.

## 3. Numbers (own programs, n045_X_audit_hostile_code/; the programs of the constructor were not opened)

- `two_sheets.py` (s = 2, n = 3, no expansion in h; flat plane 1.4·10⁻¹³). Rows of the table: I = −.02493, −.03806, +.00042, −.01305 (text −.02494, −.03809, +.00037, −.01309).
- `maximum.py`: global search 10⁻⁷ ≤ t ≤ 10⁴ and points off the plane, rows 1, 2, 4: one maximum, z = 0, t_0 = .4994, .5007, .5421, max Θ−1 = 1.582·10⁻⁵, 9.747·10⁻⁵, 4.949·10⁻⁴. Agreement.
- `example_13.py`: the construction of 1.3 literally (smooth, compact support, p = 2, δ = ½, λ = 1.1/S_L). L = 5, 8, 16: S_L/L² = .0285, .0188, .0149 (limit .0137), t' = 4.1, 7.1, 24.5, z' = 0, max|x|²/t' = .98, .57, .16. For L = 8, h = .005: one maximum, max Θ−1 = 1.974·10⁻⁸ = h²Ψ_*, I/h = −17.12 (first order −17.30). For L = 3, ∫H_L > 0 and q_L is unbounded: "large L" is needed.
- `first_order.py`: p = 2, 3, 4: I/h tends to the claimed value; (I/h−limit)/h tends to a constant.
- `near_integer.py`: s = 2−10⁻⁴ and 2−1.5·10⁻⁴: maximum at z = 0, t = .519, .528, I = −.0404, −.0417. For s = 2+10⁻⁴ the maximum of the density stays, too.

## 4. The case s > p

*What is missing in the sketch.* (i) The growth ν(B(x,r)) ≤ Cr^s with C independent of τ. (ii) Small t: 1.2 uses that the profile in the direction e is Gaussian (log cosh v ≤ v²/2, t^{τ/2} ≤ 1); after the convolution it is not, and t^{−τ/2} ≥ 1. (iii) For n = p+1 the only normal direction is e, so the smeared sheets overlap. (iv) The maximum points need not lie on ℝ^p. (v) Near the diagonal |x−y|^{1−s} is not dominated by |x−y|^{1−p}; one needs (i). All this can be repaired:

**Theorem X (c).** *Let 2 ≤ p ≤ n−1. There is τ_p > 0 such that the statement of (b) is true for p < s < p+τ_p, s < n.*

*Proof.* Take η, H, h, ν_h as in (a), with h²‖H‖ ≤ 1/4, M = max Θ > 1, a = hη_1. Let 0 < τ ≤ 1/2, s = p+τ < n, let κ be the probability measure (τ/2)|w|^{τ−1}dw on [−1,1] (so κ(|w|<r) = r^τ), and let ν^τ be the image of ν_h⊗κ under (X,w) → X+we. (For n = p+1 there is no other normal direction than e; for n > p+1 the direction e is as good as any other.) C is independent of τ.

*(1) Growth.* For fixed x the w with (x,±hη(x)+w) ∈ B(Z,r) form an interval of length ≤ 2r, and κ of such an interval is ≤ min(1,r)^τ, because the density is even and decreasing in |w|. So ν^τ(B(Z,r)) ≤ Cr^p min(1,r)^τ ≤ Cr^s.

*(2) Density.* Let f_t(v) = t^{−τ/2}∫e^{−(v−w)²/2t}dκ(w) and Θ^τ(Z,t) = (2π)^{τ/2}(2πt)^{−s/2}∫e^{−|X−Z|²/2t}dν^τ(X). For Z = (z,ue+y'), y' ⊥ e,

 (2.1) Θ^τ(Z,t) = e^{−|y'|²/2t} P_t[(1+h²H)·½(f_t(u−hη)+f_t(u+hη))](z).

f_t is even and decreasing in |v| (convolution of two such functions), and f_t(0) ≤ t^{−τ/2}∫_ℝ e^{−w²/2t}(τ/2)|w|^{τ−1}dw = 2^{τ/2}Γ(1+τ/2) =: m_τ = 1+O(τ) for **all** t > 0. For τ → 0 we have κ → δ_0, f_t(v) → e^{−v²/2t} and Θ^τ → Θ, locally uniformly on ℝⁿ×(0,∞). *There is a compact set Q ⊂ ℝⁿ×(0,∞) with Θ^τ ≤ m_τ(1+(M−1)/2) off Q for all small τ:*
 – t ≥ T: Θ^τ ≤ m_τ(1+h²‖H‖_{L¹}(2πt)^{−p/2}).
 – t ≤ t_2 and H ≤ 0 on B(z,δ_0): Θ^τ ≤ m_τ(1+h²‖H‖P(|N| > δ_0t^{−1/2})).
 – t ≤ t_2 and η ≥ η_1 on B(z,2δ_0) (by 1.2 one of these two cases occurs): for x in this ball one of the numbers |u∓hη(x)| is ≥ a. Splitting κ at |w| = a/2 gives, for t ≤ min(1,a²/4), f_t(a) ≤ t^{−1/4}e^{−a²/8t}+(τ/2)(2π)^{1/2}(2t^{1/2}/a)^{1−τ} ≤ t^{−1/4}e^{−a²/8t}+2τ, which is ≤ 1/4 for small t_2 and τ. So Θ^τ ≤ (5/4)[½(m_τ+¼)+m_τP(|N| > 2δ_0t^{−1/2})] < 1.
 – t_2 ≤ t ≤ T and |Z| large: e^{−|y'|²/2t}, f_t(u∓hη) ≤ t^{−τ/2}e^{−(|u|−h‖η‖−1)²/2t} or P_tH(z) is small.
As max_QΘ^τ → M, for small τ the maximum of Θ^τ is attained, and its maximum points converge to maximum points of Θ (they need not lie on ℝ^p).

*(3) Field.* F(X) = (X−Z)e^{−|X−Z|²/2t}, (Z,t) = (Z_τ,t_τ) → (z_0,t_0); χ_R = χ(·/R) a radial cut-off in x−y ∈ ℝ^p.
 – Far part: for every X ∈ supp ν^τ, |∫(1−χ_R(x−y))K_s(X−Y)dν^τ(Y)| ≤ C/R, because for the plane part dy⊗κ the component along ℝ^p is exactly 0 (odd in x−y), the component along e is ≤ C∫_{|w|>R}|w|^{−s−1}dw, and ν^τ−dy⊗κ has bounded support and total variation ≤ C.
 – Near part: ∬_{|X−Y|<r}|K_s(X−Y)·(F(X)−F(Y))|dν^τdν^τ ≤ C sup_X∫_{|X−Y|<r}|X−Y|^{1−s}dν^τ(Y) ≤ CΣ_k(2^{−k−1}r)^{1−s}(2^{−k}r)^s ≤ Cr by (1).
 – Rest: bounded continuous integrand, rapidly decreasing in X; ν^τ → ν_h vaguely with uniform growth bounds.
Let τ → 0, then r → 0, R → ∞: I_s(ν^τ;Z_τ,t_τ) → I_p(ν_h;z_0,t_0) < 0. By compactness I_s < 0 at all maximum points for small τ. ∎

*Consequence.* With (b): there is τ_p > 0, depending only on p (the example lives in ℝ^{p+1}; further coordinates only lower the density), such that Conjecture M is false for all s < n with |s−p| < τ_p.

## 5. Corrections, with the exact places

**Issue 1** (to be fixed). Section 0, definition of I, line 8. "Principal value" is explained only near the diagonal. For a plane the double integral does not converge absolutely at infinity either.

Old: `(principal value; symmetrize near the diagonal).`

New: `(principal value: the limit T->oo of (1/2)int int_{|x-y|<T}K(x-y).(X(x)-X(y))dnu dnu, X(x)=x exp(-|x|^2/2t_0). For the measures below the limit exists by symmetry. For a general nu with nu(B(x,r))<=Lambda r^s and with the maximum at (0,t_0) we have int X dnu=0; then replace K(x-y) by K(x-y)-K(-y)1_{|y|>1} for |x-y|>1. This converges absolutely and gives the same number for the measures below.)`

**Issue 2** (to be fixed). Theorem X, line 10. The growth condition, without which the statement says nothing about N045, is not mentioned.

Old: `(I is defined with the centre z_0 in place of 0).`

New: `(I is defined with the centre z_0 in place of 0). In both parts nu(B(x,r))<=C r^s for all balls; in (a) also nu(B(x,r))>=c r^p for x in supp nu. [(a): two Lipschitz graphs with densities between 1/4 and 1. (b): let the centre have the first component x, |x|=R. For r<=R/2 the mass is <=C r^p(1+R^2)^{-tau/2}<=C r^{p-tau}; for r>=R/2 it is <=C int_{|x|<3r}|x|^{-tau}dx<=C r^{p-tau}.]`

**Issue 3** (to be fixed). end of 1.1, line 22. 1.3 uses 1.1 at points (z_0,t_0) that depend on h.

Old: `(For another centre z_0 in R^p replace |x| by |x-z_0|.)`

New: `(For another centre z_0 in R^p replace |x| by |x-z_0|. The error is uniform for z_0 in bounded sets and t in compact subsets of (0,oo).)`

**Issue 4** (cosmetic). 1.2, small t, line 25. One line of proof.

Old: `there the mean over the two signs is at most 1-c min(1,h^2eta_1^2/t) for every u;`

New: `there the mean over the two signs is at most (1/2)(1+exp(-h^2eta_1^2/2t))<=1-c min(1,h^2eta_1^2/t) for every u, because one of the numbers |u-h eta|, |u+h eta| is at least h eta;`

**Issue 5** (to be fixed). 1.3, line 27. The convergence L^{-2}q_L -> Q is only locally uniform, so the sign of q_L for large |zeta| or tau needs a proof. It is true.

Old: `Q is negative for large |zeta| or large tau, and so is q_L.`

New: `Q is negative for large |zeta| or large tau. The same holds for q_L, uniformly in L: q_L(L zeta,L^2 tau) has the sign of J_1-(1+delta)J_2, J_1=int H_1(x)exp(-|x|^2/2t+x.z/t)dx, J_2=int u(y)(1-eta_2(Ly))exp(-|y|^2/2tau+y.zeta/tau)dy. Let F(r) be the mean of exp(r omega.e) over the unit sphere; it increases with r. All functions are radial, so J_1<=F(|zeta|/(L tau)) and J_2>=F(|zeta|/(L tau))int_{|y|>2/L}u(y)exp(-|y|^2/2tau)dy. The last integral tends to 1 for L, tau->oo; so q_L<0 for tau>=tau_0, L>=L_0 and all zeta. For tau<=tau_0, L>=8: J_1<=exp(|zeta|/(L tau)) and J_2>=c_u exp((|zeta|/4-1/2)/tau), c_u=int of u over {|y|>1/2, y.zeta>|y||zeta|/2}>0; so q_L<0 for |zeta|>=Z_0.`

**Issue 6** (cosmetic). Section 2, line 32. 1.2 gives Theta<1+h^2Psi_*/2 for small t, and (M_h-1)/2=h^2Psi_*/2+O(h^4).

Old: `it is at most 1+C tau+(M_h-1)/2 (for small t`

New: `it is at most 1+C tau+3(M_h-1)/4 (for small t`

**Issue 7** (to be fixed (one line)). Section 2, line 33. Convergence of I near the diagonal and the last step are not mentioned.

Old: `and I converges to its value for nu_h, which is negative.`

New: `and I converges to its value for nu_h, which is negative. (Near the diagonal |x-y|^{1-s}<=|x-y|^{1-p} for |x-y|<=1, so dominated convergence applies. If I>=0 at some maximum point for a sequence tau->0, a limit point would be a maximum point for nu_h with I>=0.)`

**Issue 8** (to be fixed (gap in a part marked as sketch)). Section 2, s=p+tau, line 34. Replace the sketch by Theorem X (c) of Section 4 of this report, or delete it. "The rest is the same" is not correct, see there.

Old: `*s=p+tau* [sketch]: convolve nu_h in a normal direction with a probability measure kappa on [-1,1] with kappa(|w|<r)=r^tau; then t^{-tau/2}int exp(-w^2/2t)dkappa<=1+O(tau) for all t, and the rest is the same.`

New: `*s=p+tau.* Theorem X (c), see Section 4 of the audit.`

**Issue 9** (to be fixed (credit)). Section 0, line 9. The source itself reports the failure.

Old: `the same as conjecture (N) of Z in LOG_common.md):`

New: `the same as conjecture (N) of Z in LOG_common.md; in 7.10 of the first text it is reported as false for s=2,4,8, by a numerical test with a smeared plane):`

## 6. Text of the theorem for a problem sheet (notation of N045, item "A condition that would be enough, and fails")

```latex
\smallskip\noindent\emph{The sign of the trace} (added on 30~December 2026). It would also be enough that $\operatorname{tr}\mathbb I(\nu)\ge0$ at the maximum of the Gaussian density, with equality only for multiples of $\mathcal H^s$ on $s$-planes. \emph{This is false near every integer $p$ with $2\le p\le d-1$.} There is $\tau_p>0$ such that for every $s<d$ with $|s-p|<\tau_p$ there is a measure $\nu$ on $\R^d$ with $\nu(B(x,r))\le Cr^s$ for all balls whose density $\Theta(z,t)=t^{-s/2}\int e^{-|x-z|^2/2t}d\nu(x)$ has a maximum over all $z\in\R^d$, $t>0$, and
\[
I(\nu;z,t)=\iint K(x-y)\cdot(x-z)\,e^{-|x-z|^2/2t}\,d\nu(x)\,d\nu(y)<0
\]
at every maximum point $(z,t)$. (This integral is regularized as $\mathbb I$. After the translation and dilation that move the point to $(0,1)$ it is $\operatorname{tr}\mathbb I$ up to a positive factor.) \emph{Example for $s=p$.} Let $\R^d=\R^p\times\R^{d-p}$, let $e$ be a unit vector of the second factor, $\eta,H\in C_c^\infty(\R^p)$, $\eta\ge0$, and let $\nu_h$ be the sum of the images of $\frac12(1+h^2H)\,dx$ under $x\mapsto(x,\pm h\eta(x)e)$: a plane, split into two sheets over a small spot. For $z\in\R^p$
\[
I(\nu_h;z,t)=\tfrac14|S^p|\,h\int_{\R^p}\eta(x)\Bigl(\frac{|x-z|^2}t-(p-1)\Bigr)e^{-|x-z|^2/2t}\,dx+O\bigl(h^2\log\tfrac1h\bigr),
\]
where $|S^p|$ is the area of the unit sphere of $\R^{p+1}$. The reason is that the repulsion at distances below $h$ is weaker in the spot. But the density changes only in second order: $(2\pi)^{-p/2}\Theta(z,t)=1+h^2\bigl(P_tH-\frac1{2t}P_t(\eta^2)\bigr)(z)+O(h^4)$ with $P_t=e^{t\Delta/2}$. For a suitable $H$ the maximum is over the spot, at a scale $\sqrt t$ much larger than the spot; there the bracket is negative, since $p\ge2$. The maximum and the sign are stable: for $s<p$ multiply $\nu_h$ by $(1+|x|^2)^{-(p-s)/2}$, for $s>p$ convolve it in the direction $e$ with $\frac{s-p}2|w|^{s-p-1}dw$ on $[-1,1]$, and take $|s-p|$ very small. The example does not contradict $\mathbb I(\nu)\ne0$, because the entry of $\mathbb I(\nu)$ in the direction $e$ is positive. No new pair $(s,d)$ is settled.
```

## 7. Closing remarks

**(1) Does it answer the question of the sheet?** No, and the text does not claim it. It closes one way to N045 (and N050): the inequality tr 𝕀 ≥ 0 at a density maximum is false for s = 2, …, d−1 and for all s very near to these integers, on both sides; for s slightly above d−1 this happens although N045 is a theorem there. Open: N045; whether tr 𝕀 ≥ 0 holds for non-integer s far from the integers and small dimension (the sheet reports numerical counterexamples in high dimension, among them non-integer s; the tests in the common log found none for d = 3, 1.3 ≤ s ≤ 1.7); whether 𝕀 ≠ 0 holds for small (s,d); s near 1, where the first order term has the good sign. The example is not reflectionless, so it is no evidence against N045.

**(2) Novelty and credit.** In the project the failure for s = 2, 4, 8 was first seen numerically by constructor D (smeared plane, D6, 7.10, and "False version" in Section 5 of the audited text); the proof, the formula for the first order term and the case of all integers are new there (constructor E). In a short search I found no such statement in the literature. The supremum of Θ over all centres and scales is, for integers s, the entropy of Colding and Minicozzi (introduced for mean curvature flow; a definition for measures is, for example, in arXiv:2510.17060); this word should be mentioned if the text is published. Eiderman and Nazarov (arXiv:1701.04500) show for 0 < s < d−1 that the maximum principle fails for the single components of R^sμ, μ ≥ 0; this is a different statement.

**Not checked:** Section 4 (ii) of the text; the programs of the constructor (not opened); any size of τ_p beyond the example; Theorem X (c) has been written by me and has not been read by a second person.

DONE
