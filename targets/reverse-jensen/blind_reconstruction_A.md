Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `reverse-jensen`, problem N174

Monday 21 December 2026 (Pacific time); first version saved 16:25 PT. Input used: the statements-only brief `blind_statements_A.md`, `targets/ROLES.md`, the
problem sheet N174, and the literature named in Section 7. Nothing else of the target was opened or listed.

## 0. Verdict table

| Claim | Verdict | Where | Comment |
|---|---|---|---|
| P2 (main claim, contains (1.10)) | **VALID** | Section 3 | complete proof, Brownian case first, then in general; explicit supermartingale in 3.5 |
| P1 (general form) | **VALID** | Section 2 | complete proof; C = (4/3)·γ·K^N·Σ_γ with N the least integer ≥ max(2, γ/(γ−1)) |
| P3 (geometry cannot be dropped) | **VALID** | Section 5 | explicit cycle with one very weak edge; even E_{x,y}[A_ζ] ≤ 3ρ |
| P4 (exit from an open set) | **VALID** | Section 4 | P1 applied to the conditioned process killed on leaving V |
| P5 (literature) | **VALID WITH ONE CORRECTION** (as far as my searches show) | Section 7 | no probabilistic proof of (1.10) found; but the symmetric, exact-kernel case of P1 is in print as an analytic statement (FNV, Theorem 3.1) |

**Route in a few lines.** For the fixed starting point x cut the state space into shells {K^{k−1} < d(x,z) ≤ K^k}. By Hölder's inequality one may delete every N-th shell
from the functional at the price of replacing A by γA; this is the first use of γ > 1. Once there are gaps, a path that is at scale ≤ r sees the next block of shells, at scales
between Kr and s, no better than x sees it, up to the factor K. Hence adding this block multiplies the exponential moment at x by at most 1 + C·μ(B(x,s))/s; the L² bound is used only to
bound the *average* of the exponential moment over B(x,s). The product over all blocks is at most exp(C∫μ(dz)/d(x,z)). For the conditioned process this integral is exactly E_{x,y}[A_ζ],
because the Green function of the conditioned process is 1/d for the "inverted" quasi-metric d(w,z) = G(w,y)G(z,y)/G(w,z).

No theorem is imported: the proof uses only Tonelli, Hölder, Cauchy–Schwarz, monotone convergence, the Markov property and the definition of the Doob transform.

## 1. Conventions and two lemmas on additive functionals

Z is the process, ζ its lifetime, P_w (w ∈ E) its laws, (F_t) its usual (right-continuous, completed) filtration, θ_t the shifts. Functions on E are extended by 0 to the cemetery. "Measurable" means Borel or universally
measurable. A_ζ means lim_{t↑ζ}A_t ∈ [0,∞]: this is how "constant after ζ" has to be read (no jump at ζ), since otherwise U1(w) = E_w[A_ζ] would fail. ∫_0^ζ…dA_t is an integral over (0,ζ), without atoms because A is continuous.
For measurable F ⊂ E let A^F_t = ∫_0^t1_F(Z_s)dA_s. It is again a continuous additive functional, A^F ≤ A, and A^{F∪F'} = A^F+A^{F'} for disjoint F, F'. All identities below hold in [0,∞]; no finiteness is assumed unless it is stated.

**Lemma 1.** Let Y ≥ 0 be progressively measurable and let H ≥ 0 be a random variable for which (t,ω) ↦ H(θ_tω) is measurable. Then for every w

  E_w∫_0^ζ Y_t·(H∘θ_t) dA_t = E_w∫_0^ζ Y_t·E_{Z_t}[H] dA_t.

*Proof.* If A_t = ∫_0^{t∧ζ}q(Z_s)ds, this is Tonelli's theorem and the simple Markov property at each fixed time t. (This is the only case needed for P2, P3, P4.) In general let τ_s = inf{t : A_t > s}. Since {τ_s < t} = ∪_{r<t, r rational}{A_r > s} ∈ F_t, τ_s is a stopping time.
Since A is continuous, {s : τ_s ≤ t} contains [0,A_t) and is contained in [0,A_t] for t < ζ, so ∫_0^ζf_t dA_t = ∫_0^∞f_{τ_s}1_{τ_s<ζ}ds for all measurable f ≥ 0. For each fixed s apply the strong Markov property at τ_s on {τ_s < ζ}, then integrate in s (Tonelli). ∎

**Lemma 2.** Let F ⊂ E be measurable, γ > 0, U_Fg := U(1_Fg).
(a) E_w[e^{γA^F_ζ}] = Σ_{n≥0}γ^nU_F^n1(w) for all w ∈ E; for w ∈ F this is ≤ Σ_{n≥0}γ^n(U^n1_F)(w).
(b) If g ≥ 0 is measurable and S := sup{Ug(v) : v ∈ F∪{w}}, then E_w∫_0^ζe^{γA^F_t}g(Z_t)dA_t ≤ S·E_w[e^{γA^F_ζ}].
(c) If F' is disjoint from F and Ψ(z) := E_z[e^{γA^{F∪F'}_ζ}], then E_w[e^{γA^{F∪F'}_ζ}] = E_w[e^{γA^F_ζ}]+γE_w∫_0^ζe^{γA^F_t}1_{F'}(Z_t)Ψ(Z_t)dA_t.

*Proof.* (a) For n ≥ 1, (A^F_ζ)^n = n∫_0^ζ(A^F_ζ−A^F_t)^{n−1}dA^F_t: this is the chain rule on [0,T] for T < ζ, and then T↑ζ by monotone convergence. Moreover A^F_ζ−A^F_t = A^F_ζ∘θ_t for t < ζ. By Lemma 1, E_w[(A^F_ζ)^n] = n·U_F(E_·[(A^F_ζ)^{n−1}])(w), hence E_w[(A^F_ζ)^n] = n!·U_F^n1(w) by induction. Sum the exponential series.
For n ≥ 1, U_F^n1 = U_F^{n−1}(U1_F) ≤ U^{n−1}(U1_F) = U^n1_F; for n = 0, 1 = 1_F on F.
(b) For t < ζ, e^{γA^F_t} = 1+γ∫_0^te^{γA^F_s}dA^F_s. By Tonelli and Lemma 1 with H = ∫_0^ζg(Z_t)dA_t, H∘θ_s = ∫_s^ζg(Z_t)dA_t, the left side equals Ug(w)+γE_w∫_0^ζe^{γA^F_s}1_F(Z_s)Ug(Z_s)dA_s ≤ S(1+γE_w∫_0^ζe^{γA^F_s}dA^F_s) = S·E_w[e^{γA^F_ζ}].
(c) Write a = γA^F, b = γA^{F'}. For T < ζ, e^{a_T+b_T}−e^{a_T} = e^{a_T}∫_0^Te^{b_T−b_t}db_t = ∫_0^Te^{a_t}e^{(a_T−a_t)+(b_T−b_t)}db_t. The integrand is nondecreasing in T; let T↑ζ. This gives e^{a_ζ+b_ζ} = e^{a_ζ}+∫_0^ζe^{a_t}(e^{a_ζ+b_ζ}∘θ_t)db_t. Take expectations and use Lemma 1. ∎

(The first half of (a) is Kac's moment formula; see Fitzsimmons–Pitman, Stoch. Proc. Appl. 79 (1999), 117–134, formula (4).)

## 2. Proof of P1

Fix x ∈ E, and put u(x) = ∫_Eμ(dz)/d(x,z), B(r) = {z : d(x,z) ≤ r}. If u(x) = ∞ there is nothing to prove, so let u(x) < ∞. Then μ(B(r)) ≤ r·u(x) < ∞ for all r > 0, and E_0 := {z : d(x,z) = 0} has μ(E_0) = 0.

**Step 0 (gaps).** Let N ≥ 2 be the least integer with γ(1−1/N) ≥ 1. For k ∈ ℤ let R_k = {z : K^{k−1} < d(x,z) ≤ K^k}; these shells partition E∖E_0. For i ∈ {0,…,N−1} let G_i be the union of all R_k with k ≢ i (mod N): every N-th shell is deleted. Each point of E∖E_0 lies in exactly N−1 of the sets G_i, so Σ_iA^{G_i} = (N−1)A^{E∖E_0}.
Moreover E_x[A^{E_0}_ζ] = U(x,E_0) ≤ ∫_{E_0}μ(dz)/d(x,z) = 0. So P_x-almost surely A_ζ = A^{E∖E_0}_ζ ≤ (γ/N)Σ_iA^{G_i}_ζ, and by Hölder's inequality with N exponents equal to N

  E_x[e^{A_ζ}] ≤ Π_{i=0}^{N−1}(E_x[e^{γA^{G_i}_ζ}])^{1/N}.  (2.1)

It is therefore enough to prove E_x[e^{γA^{G_i}_ζ}] ≤ e^{Cu(x)} for each i.

**Step 1 (separation).** Fix i. G_i is the disjoint union of the blocks W_j = {z : K^{Nj+i} < d(x,z) ≤ s_j}, s_j := K^{N(j+1)+i−1}, j ∈ ℤ. If w = x or w ∈ W_{j'} with j' < j, and if z ∈ W_j, then

  1/d(w,z) ≤ K/d(x,z).  (2.2)

For w = x this is trivial. For w ∈ W_{j'} we have K·d(x,w) ≤ K·s_{j−1} = K^{Nj+i} < d(x,z) ≤ K·max{d(x,w), d(w,z)}; so the maximum is d(w,z) and d(x,z) ≤ K·d(w,z). (Symmetry of d is not used.)

**Step 2 (one more block).** Let j_0 ∈ ℤ, D_j = W_{j_0}∪…∪W_j for j ≥ j_0, D_{j_0−1} = ∅, Ψ_j(w) = E_w[e^{γA^{D_j}_ζ}], so Ψ_{j_0−1} ≡ 1. For j ≥ j_0 put g = 1_{W_j}Ψ_j. Lemma 2(c) with F = D_{j−1}, F' = W_j, and then Lemma 2(b), give

  Ψ_j(x) = Ψ_{j−1}(x)+γE_x∫_0^ζe^{γA^{D_{j−1}}_t}g(Z_t)dA_t ≤ Ψ_{j−1}(x)·(1+γ·sup{Ug(w) : w ∈ D_{j−1}∪{x}}).  (2.3)

By the hypothesis on U, by (2.2), and since d(x,z) > K^{Nj+i} = K^{1−N}s_j on W_j, we have for w ∈ D_{j−1}∪{x}

  Ug(w) ≤ ∫_{W_j}Ψ_j(z)μ(dz)/d(w,z) ≤ K∫_{W_j}Ψ_j(z)μ(dz)/d(x,z) ≤ K^N·s_j^{−1}·∫_{W_j}Ψ_j dμ.  (2.4)

**Step 3 (the average over a block; the only use of L²).** By Lemma 2(a), Ψ_j ≤ Σ_{n≥0}γ^nU^n1_{D_j} on D_j. Hence ‖1_{D_j}Ψ_j‖_{L²(μ)} ≤ Σ_γ·μ(D_j)^{1/2}, and by Cauchy–Schwarz

  ∫_{W_j}Ψ_j dμ ≤ μ(W_j)^{1/2}·Σ_γ·μ(D_j)^{1/2} ≤ Σ_γ·μ(B(s_j)).  (2.5)

**Step 4 (product over the blocks).** From (2.3)–(2.5), Ψ_j(x) ≤ Ψ_{j−1}(x)·exp(γΣ_γK^N·μ(B(s_j))/s_j). Start from Ψ_{j_0−1}(x) = 1 and iterate:

  Ψ_j(x) ≤ exp(γΣ_γK^N·Σ_{l∈ℤ}μ(B(s_l))/s_l).

Since s_{l+1} = K^Ns_l and K^N ≥ 4, Σ_lμ(B(s_l))/s_l = ∫_{E∖E_0}Σ_{l : s_l ≥ d(x,z)}s_l^{−1}μ(dz) ≤ (4/3)∫μ(dz)/d(x,z) = (4/3)u(x). So Ψ_j(x) ≤ e^{Cu(x)} with C = (4/3)γΣ_γK^N, for all j_0 ≤ j. Let j_0 → −∞, j → ∞: D_j ↑ G_i, A^{D_j}_ζ ↑ A^{G_i}_ζ, and by monotone convergence E_x[e^{γA^{G_i}_ζ}] ≤ e^{Cu(x)}. With (2.1), E_x[e^{A_ζ}] ≤ e^{Cu(x)}. ∎

**Remarks.**
(i) *No a priori finiteness.* Ψ_j(x) < ∞ is a conclusion of the induction, not an assumption; this is why the blocks are added from a finite j_0 on.
(ii) *Functionals ∫q ds with arbitrary q.* Lemma 2 uses that A_t < ∞ for t < ζ, which is part of the definition of a continuous additive functional. For A_t = ∫_0^{t∧ζ}q(Z_s)ds with q ≥ 0 only measurable this need not be assumed: apply the result to q_n = min(q,n). Then A^{(n)}_t ≤ nt, and U_n ≤ U as kernels, so all hypotheses hold for U_n with the same μ, d, K, γ, Σ_γ; let n → ∞ (monotone convergence).
(iii) *What is used of L².* Only that the μ-average over B(x,r) of w ↦ E_w[exp(γA^{B(x,r)}_ζ)] is at most Σ_γ for all r > 0.
(iv) U is only *dominated* by the kernel 1/d, and the L² bound concerns U, not the kernel 1/d. This matters for P4.
(v) *It is an argument about processes.* (2.1) uses that Σ_nU^n1 is an exponential moment. For a general positive kernel U the function β ↦ log Σ_n(Uβ)^n1(x) need not be convex (for U = (0,a;b,0) it is log(1+aβ_2) at β_1 = 0), so (2.1) has no analogue for general kernels.

## 3. Proof of P2

### 3.1 The inverted quasi-metric

**Lemma 3.** Let ϱ ≥ 0 be symmetric with ϱ(u,w) ≤ κ(ϱ(u,v)+ϱ(v,w)). Then ϱ(u,w)ϱ(v,y) ≤ 4κ²·max{ϱ(u,v)ϱ(w,y), ϱ(v,w)ϱ(u,y)} for all u, v, w, y.

*Proof.* We have ϱ(a,b) ≤ 2κ·max{ϱ(a,c),ϱ(c,b)}. The numbers ϱ(u,v), ϱ(v,w), ϱ(w,y), ϱ(y,u) are the sides of the 4-cycle u,v,w,y; on the left is the product of its diagonals, on the right are the two products of opposite sides. So the inequality is invariant under the symmetries of the 4-cycle, which act transitively on the sides, and we may assume that ϱ(u,v) is the smallest side.
Then ϱ(u,w) ≤ 2κmax{ϱ(u,v),ϱ(v,w)} = 2κϱ(v,w) and ϱ(v,y) ≤ 2κmax{ϱ(v,u),ϱ(u,y)} = 2κϱ(u,y). Multiply. ∎ (This is also Lemma 2.2 of FNV.)

For ϱ = m⊗m/G all terms contain the factor m(u)m(v)m(w)m(y), so the modifier m cancels:

  min{G(u,v)G(w,y), G(v,w)G(u,y)} ≤ 4κ²·G(u,w)G(v,y) for all u, v, w, y.  (3.0)

Fix y, h := G(·,y), E_h := {h < ∞}, and define for w, z ∈ E_h

  d(w,z) := h(w)h(z)/G(w,z) ∈ [0,∞), K := max{2,4κ²}.  (3.1)

Dividing h(u)h(v)h(w) by (3.0) we get d(u,w) ≤ K·max{d(u,v),d(v,w)} on E_h. Also d is Borel (even if m is not assumed measurable). 1/d is the kernel G(w,z)/(G(w,y)G(z,y)), known in potential theory as Naïm's kernel with base point y.

### 3.2 Brownian motion killed on leaving a domain

Let Ω ⊂ ℝⁿ, n ≥ 2, be a domain with Green function G (of −Δ), quasi-metrically modifiable with constant κ; let X be Brownian motion with generator Δ killed on leaving Ω, y ∈ Ω, h = G(·,y). Here h is finite, positive and continuous on E_h = Ω∖{y}, and h(y) = ∞. Facts used:
(B1) E_w∫_0^ζg(X_t)dt = ∫_ΩG(w,z)g(z)dz for g ≥ 0;
(B2) h is excessive: E_w[h(X_t);t<ζ] ≤ h(w), and the left side tends to h(w) as t↓0;
(B3) Brownian motion conditioned to hit y before leaving Ω is Doob's h-process: for w ≠ y, t ≥ 0 and F_t-measurable Y ≥ 0, E_{w,y}[Y;t<ζ] = h(w)^{−1}E_w[Y·h(X_t);t<ζ].
(B3) is the definition of E_{x,y}: the event has probability 0. It is also what one gets by conditioning on hitting the ball B(y,ε) and letting ε → 0, since P_w(hit B(y,ε)) = Gμ_ε(w) with μ_ε the equilibrium measure, so that P_w(hit B(y,ε))/P_x(hit B(y,ε)) → h(w)/h(x).

By (B3) the conditioned process is a Markov process on Ω∖{y} (details in 3.3), and by (B1), (B3) its Green operator is

  Ug(w) := E_{w,y}∫_0^ζg(X_t)q(X_t)dt = h(w)^{−1}∫_ΩG(w,z)g(z)h(z)q(z)dz = ∫g(z)μ(dz)/d(w,z), μ(dz) := G(z,y)²q(z)dz.  (3.2)

So the domination hypothesis of P1 holds with equality, and E_{x,y}[A_ζ] = U1(x) = ∫μ(dz)/d(x,z), which is G_2(x,y)/G(x,y) in the notation of FNV. Next, (3.2) says h·Ug = T(hg), and ‖f‖_{L²(μ)} = ‖hf‖_{L²(ω)}, so

  ‖Ug‖_{L²(μ)} = ‖T(hg)‖_{L²(ω)} ≤ ‖T‖·‖hg‖_{L²(ω)} = ‖T‖·‖g‖_{L²(μ)}.  (3.3)

Take γ = 2/(1+‖T‖) > 1. Then γ‖T‖ < 1 and ‖Σγ^kU^k‖ ≤ 1/(1−γ‖T‖) = (1+‖T‖)/(1−‖T‖). All hypotheses of P1 hold for the conditioned process, and P1 (with Remark (ii)) gives

  E_{x,y}[e^{A_ζ}] ≤ exp(C·U1(x)) = exp(C·E_{x,y}[A_ζ]), C = C(κ,‖T‖),

which is (1.10) of FNV. ∎(Brownian case)

**What happens to the path.** The shells of the proof are level shells of z ↦ d(x,z) = G(x,y)G(z,y)/G(x,z), which is 0 at x and tends to ∞ at y: the conditioned path climbs from level 0 to level ∞, possibly with many returns. Wherever the path is at level ≤ r, the mean that it still collects from a block at levels > Kr is at most K times the mean collected from there by a path starting at x.
The mean E_{x,y}[A_ζ] is, up to factors depending on K^N, equal to Σ_lμ(B(s_l))/s_l, and each term is the price of one more block. In general sup_wE_{w,y}[A_ζ] = ∞, so Khas'minskii's lemma does not apply; it is not needed.

### 3.3 The general case

Let X, 𝔪, G, m, κ, q, ω, T be as in P2, h = G(·,y), E_h = {h < ∞}, x ∈ E_h. By definition of the Doob transform, for w ∈ E_h, t ≥ 0 and F_t-measurable Y ≥ 0

  E_{w,y}[Y;t<ζ] = h(w)^{−1}E_w[Y·h(X_t);t<ζ].  (3.4)

What is needed from the conditioned process follows from (3.4):
*State space.* h is excessive, so E_w[h(X_t);t<ζ] ≤ h(w) < ∞; hence for each t, h(X_t) < ∞ a.s. on {t<ζ} under P_w and P_{w,y}, and P_{w,y}(ζ>0) = lim_{t↓0}h(w)^{−1}E_w[h(X_t);t<ζ] = 1.
*Markov property.* For F_t-measurable Y ≥ 0 and Λ ∈ F_s, by (3.4), the Markov property of X, and (3.4) for the starting point X_t,
E_{w,y}[Y·1_Λ∘θ_t;t+s<ζ] = h(w)^{−1}E_w[Y1_{t<ζ}E_{X_t}[1_Λh(X_s);s<ζ]] = h(w)^{−1}E_w[Y1_{t<ζ}h(X_t)P_{X_t,y}(Λ,s<ζ)] = E_{w,y}[Y·P_{X_t,y}(Λ,s<ζ);t<ζ].
The sets Λ∩{s<ζ} (Λ ∈ F_s, s ≥ 0) form a π-system that generates the σ-field of paths with lifetime, so the simple Markov property holds for all measurable H ≥ 0. As A_t = ∫_0^{t∧ζ}q(X_s)ds is an integral in ds, this is all that Lemma 1, hence Lemma 2 and Section 2, require. (The h-process is also strong Markov, by the standard theory of h-transforms, but this is not used.)
*Green operator.* Integrating (3.4) in t: E_{w,y}∫_0^ζg(X_t)dt = h(w)^{−1}∫G(w,z)g(z)h(z)𝔪(dz), w ∈ E_h. Moreover ∫_{h=∞}G(w,z)𝔪(dz) = E_w∫_0^ζ1_{h=∞}(X_t)dt = 0 and G > 0 give 𝔪(h=∞) = 0, so nothing is lost by restricting all integrals to E_h.

Thus (3.2) and (3.3) hold verbatim with dz replaced by 𝔪(dz), on the Lusin space E_h, with d and K from (3.1) and μ = h²ω (σ-finite, since h < ∞ on E_h, q < ∞ and 𝔪 is σ-finite). P1 with γ = 2/(1+‖T‖) and Remark (ii) give E_{x,y}[e^{A_ζ}] ≤ exp(C(κ,‖T‖)·E_{x,y}[A_ζ]). ∎

By Lemma 2(a), E_{x,y}[e^{A_ζ}] = Σ_{n≥0}U^n1(x) = Σ_{n≥0}G_{n+1}(x,y)/G(x,y), which is (1.9). So P2 is the same inequality as (1.8), for all symmetric right-continuous strong Markov processes with a modifiable Green function; paths may jump, so α-stable processes, 0 < α < 2, are included.

### 3.4 The constant
C = (4/3)γΣ_γK^N with K = max{2,4κ²}, γ = 2/(1+‖T‖), Σ_γ ≤ (1+‖T‖)/(1−‖T‖), N = ⌈2/(1−‖T‖)⌉ (note γ/(γ−1) = 2/(1−‖T‖) ≥ 2). Not optimized.

### 3.5 The supermartingale form
In the setting of P1 fix x with u(x) < ∞ and put Ψ^{(i)}(w) = E_w[e^{γA^{G_i}_ζ}] (Ψ^{(i)} = 1 at the cemetery), Φ_x(w) = Π_{i=0}^{N−1}Ψ^{(i)}(w)^{1/N} ≥ 1. By the Markov property M^{(i)}_t := e^{γA^{G_i}_t}Ψ^{(i)}(Z_t) = E_x[e^{γA^{G_i}_ζ}|F_t] is a martingale under P_x; it is integrable by Section 2. By the conditional Hölder inequality Π_i(M^{(i)}_t)^{1/N} = exp((γ/N)Σ_iA^{G_i}_t)·Φ_x(Z_t) is a supermartingale.
P_x-a.s. (γ/N)Σ_iA^{G_i}_t = λA_t with λ = γ(N−1)/N ≥ 1. Multiplying by the adapted nonincreasing process e^{−(λ−1)A_t} we obtain:

  e^{A_t}Φ_x(Z_t) is a P_x-supermartingale, Φ_x ≥ 1, Φ_x(x) ≤ exp(C∫μ(dz)/d(x,z)).

For P2: e^{A_t}Φ_x(X_t) is a P_{x,y}-supermartingale and Φ_x(x) ≤ exp(C·E_{x,y}[A_ζ]); Fatou's lemma as t↑ζ gives (1.10) again. Explicitly, Φ_x(w) is the geometric mean over i of 𝒢_i(w,y)/G(w,y), 𝒢_i being the Green function of the generator perturbed by the potential γq1_{G_i}.

### 3.6 The same theorem for other conditionings
Let h be excessive with h = lim_nc_nG(·,y_n) pointwise on E_h = {0 < h < ∞} for some y_n ∈ E, c_n > 0 (for example a Martin kernel, or h ≡ 1 for Brownian motion in ℝⁿ, n ≥ 3, with |y_n| → ∞). Inequality (3.0) with y = y_n is homogeneous in G(·,y_n), so it passes to the limit: min{G(u,v)h(w), G(v,w)h(u)} ≤ 4κ²G(u,w)h(v). So (3.1) again defines a quasi-metric with the same K, and (3.2), (3.3) hold with μ = h²ω.
Hence E^h_x[e^{A_ζ}] ≤ exp(C(κ,‖T‖)·E^h_x[A_ζ]) for the h-process and all x ∈ E_h. This contains Brownian motion conditioned to leave Ω at a given Martin boundary point, and the unconditioned process in ℝⁿ.

## 4. Proof of P4

Let x ∈ V, h(x) = G(x,y) < ∞, V_h = V∩E_h, and let Z be the conditioned process killed at τ_V. As V is open and paths are right-continuous, τ_V > 0 for starting points in V, and {t<τ_V} = {t<ζ, X_s ∈ V for all s ∈ (0,t]}. The complement of this event is the projection of a measurable set of [0,t]×paths, so the event lies in the completed σ-field F_t; and τ_V = t+τ_V∘θ_t on {t<τ_V}. So Z is a Markov process on V_h with lifetime τ_V. For w ∈ V_h, by (3.4),

  U_Vg(w) := E_{w,y}∫_0^{τ_V}g(X_t)q(X_t)dt = h(w)^{−1}∫_0^∞E_w[g(X_t)q(X_t)h(X_t);t<τ_V]dt = h(w)^{−1}T_V(hg)(w).  (4.1)

(i) *Domination.* X_t ∈ V for 0 < t < τ_V, and τ_V ≤ ζ; so U_V(w,B) ≤ U(w,B∩V) = ∫_{B∩V}μ(dz)/d(w,z), with the same μ = h²ω and d as in Section 3.
(ii) *L² bound.* As in (3.3), (4.1) gives ‖U_Vg‖_{L²(V_h,μ)} = ‖T_V(hg)‖_{L²(V,ω)} ≤ ‖T_V‖·‖g‖_{L²(V_h,μ)}.

So P1 applies to Z, the state space V_h, the measure μ|_V, the restriction of d, K = max{2,4κ²} and γ = 2/(1+‖T_V‖), and gives

  E_{x,y}[exp∫_0^{τ_V}q(X_t)dt] ≤ exp(C∫_Vμ(dz)/d(x,z)) = exp(C·E_{x,y}[∫_0^ζq1_V(X_t)dt]), C = C(κ,‖T_V‖).

Neither ‖T‖ < 1 nor any geometric property of V was used. The Green function of the process killed on leaving V need not be quasi-metrically modifiable; Remark (iv) of Section 2 is what makes the argument work. ∎

## 5. Proof of P3

Let n ≥ 2, 0 < δ < 1/2, and let W be the symmetric matrix on S = {0,1,…,n} with W(i,i+1) = W(i+1,i) = δ (0 ≤ i < n), W(0,n) = W(n,0) = nδⁿ, all other entries 0: a cycle with one very weak edge. For δ ≤ δ_0(n) we have nδ^{n−1} ≤ 1 and all row sums of W are ≤ 2δ+nδⁿ < 1. Let X be the continuous-time chain which waits an exponential time of mean 1 in each state, jumps from i to j with probability W(i,j)
and is killed with the remaining probability. It is symmetric with respect to the counting measure, with Green function G = (I−W)^{−1} = Σ_{k≥0}W^k, all entries in (0,∞). Let q ≡ β := ρ/‖G‖_{ℓ²→ℓ²}. Then T = βG acts on L²(ω) = L²(β·counting measure), so ‖T‖ = ρ. Since G(0,0) ≥ 1 and ‖G‖ ≤ (1−‖W‖)^{−1}, we have ρ(1−2δ−nδⁿ) ≤ β ≤ ρ, so β → ρ as δ → 0. Let x = 0, y = n.

*Walks.* A walk from 0 to n with k steps on the cycle that avoids the weak edge has k ≥ n and weight δ^k; for k = n there is exactly one. A walk that uses the weak edge has weight nδⁿ if k = 1 and weight ≤ nδⁿ·δ^{k−1} if k ≥ 2. There are at most 2^k walks with k steps. Since G = ΣW^k and G² = Σ(k+1)W^k,

  (n+1)δⁿ ≤ G(0,n) ≤ (n+1+ε)δⁿ,  G²(0,n) ≤ (2n+(n+1)+ε')δⁿ,

with ε = Σ_{k≥2}2^knδ^{k−1}+Σ_{k>n}2^kδ^{k−n} and ε' = Σ_{k≥2}(k+1)2^knδ^{k−1}+Σ_{k>n}(k+1)2^kδ^{k−n}; both tend to 0 as δ → 0 with n fixed.

*Mean.* By the Green operator of the conditioned chain (3.3), E_{0,n}[A_ζ] = βG²(0,n)/G(0,n) ≤ ρ(3n+1+ε')/(n+1) ≤ 3ρ as soon as ε' ≤ 2.
*Exponential moment.* By Lemma 2(a), E_{0,n}[e^{A_ζ}] = Σ_{k≥0}β^kG^{k+1}(0,n)/G(0,n) = ((1−β)I−W)^{−1}(0,n)/G(0,n) = G(0,n)^{−1}Σ_kW^k(0,n)/(1−β)^{k+1} ≥ (1−β)^{−n−1}/(n+1+ε) (keep only k = n and the walk that avoids the weak edge).
Both series converge: β‖G‖ = ρ < 1, and since W ≥ 0 is symmetric, ‖W‖ is its largest eigenvalue, so 1/‖G‖ = 1−‖W‖ and ‖W‖ = 1−β/ρ < 1−β.

As δ → 0 the last quantity tends to (1−ρ)^{−n−1}/(n+1). Given ρ and R, choose n with (1−ρ)^{−n−1}/(n+1) > R and then δ small. ∎ (So even E_{x,y}[A_ζ] ≤ 3ρ is possible.)

*Interpretation.* With conditional probability about 1/(n+1) the path goes the long way round and collects an exponential functional of size (1−ρ)^{−n−1}; the mean does not see this. In a quasi-metric space (heuristically) a detour through n different scales has conditional probability exponentially small in n.
*Consequence.* On a finite state space every G with values in (0,∞) is quasi-metrically modifiable with some κ < ∞ (m = 1). So P2 and P3 together show sup_κC(κ,ρ) = ∞ for every ρ ∈ (0,1): the dependence of C on κ in P2 cannot be removed.

## 6. Degenerate cases, sanity checks, numerics

- q = 0: both sides are 1. u(x) = ∞: trivial. s := sup_wE_w[A_ζ] < 1: P1 follows from Khas'minskii's lemma, since then E_x[e^{A_ζ}] ≤ 1+E_x[A_ζ]/(1−s) by Lemma 2(c) with F = ∅. The content is the case where u(x) < ∞ is large and sup_wu(w) = ∞; the statements are neither trivially true nor false (P3).
- A closed-form Brownian example (`check_hardy_r3.py`): ℝ³, q = ε|z|^{−2}, |y| = 1, ‖T‖ = 4ε by Hardy's inequality, x → 0. Separation of variables gives both sides of P2. Both log E_{x,y}[e^{A_ζ}] and E_{x,y}[A_ζ] tend to ∞ like log(1/|x|), and their ratio stays bounded: for ‖T‖ = 0.6 it is 1.37, 1.29, 1.26, 1.25, 1.24 at |x| = 10^{−1}, 10^{−3}, 10^{−6}, 10^{−12}, 10^{−24} (limit (1/2−(1/4−ε)^{1/2})/ε = 1.225); for ‖T‖ = 0.96 it is 2.48, 2.05, 1.88, 1.78, 1.73.
- `check_p1_p2_p4.py`: chains whose Green matrix is 1/(ultrametric), up to 128 states, ‖T‖ ∈ {0.3, 0.6, 0.8}; the largest value of log E_{x,y}[e^{A_ζ}]/E_{x,y}[A_ζ] was 2.7. Non-symmetric chains killed on leaving a random set (P1 with a dominated kernel) and P4 with ‖T_V‖ ≤ 0.8 while ‖T‖ is up to 1.7: ratios up to 2.1.
  For P1 and P2 the script also tests every inequality of Section 2 separately ((2.1), (2.3), (2.4), (2.5), the final product) for all or 12 random starting points: no violation.
- `check_p3.py` (80 digits): ρ = 1/2, n = 18, δ = 10^{−5}: mean 2.895·ρ, exponential moment 27588, limit (1−ρ)^{−n−1}/(n+1) = 27594. The exponential moment was computed a second time from the conditioned chain. The best constant in (3.0) is n+1 there, so it blows up, as it must.
- Numerics are evidence only; nothing in Sections 1–5 depends on them.

## 7. P5: literature

**Searches (21 December 2026).** The lists of works citing FNV in OpenAlex (25 works) and in zbMATH Open (17 documents); full texts of the citing works that are on arXiv (1411.7907, 1509.09005, 1511.03188, 1707.09596, 1802.07173, 1812.03450, 2011.04083, 2304.02808, 2605.07283, 2610.32821, 2611.22870), searched for "probabilistic", "gauge", "Feynman–Kac", "Khas'minskii";
arXiv metadata queries (conditional gauge; reverse Jensen; quasi-metric and Green function; additive functional and exponential moments; 3G); several web searches with the wording of P1–P4. The remaining citing works (nonlinear elliptic equations, Riccati equations, numerical analysis) were judged by their titles only. Not read: the book of Chung and Zhao (its theorem is quoted here from later papers), Frazier 2024 (La Matematica, full text not accessible to me), and Hansen 2006 (only its zbMATH review).

**The inequality in P2** is known, with an analytic proof: FNV (arXiv v1), Theorems 1.1, 1.2, Corollary 3.3, for every quasi-metrically modifiable kernel. **A probabilistic proof was not found.** All citing works that use the upper bound quote FNV:
Frazier–Verbitsky 2017 (arXiv:1509.09005), 2021 (arXiv:1802.07173), 2020 (arXiv:2011.04083; (1.17)–(1.19) is the version for Brownian motion conditioned to leave Ω at a boundary point, and they note that the conditional gauge theorem fails in this setting); Cai–Li–Shiraishi–Xia 2026 (arXiv:2610.32821, Lemma 6.3, a probabilistic paper that quotes FNV, Corollary 3.3).

**Correction to P5 for P1.** The special case of P1 in which d is symmetric and U(w,dz) = μ(dz)/d(w,z) exactly is, by Kac's formula (Lemma 2(a)), the statement of FNV, Theorem 3.1, (3.2): u_0 = 1+Σ_jT^j1 ≤ e^{C·T1} for a quasi-metric kernel with ‖T‖ < 1 (with a modifier m: Corollary 3.4, (3.6)). For Brownian motion in ℝⁿ, n ≥ 3, it is stated for the Feynman–Kac gauge in Frazier–Verbitsky 2017, Theorem 1.4, (1.18). Those proofs are analytic, by reduction to the kernel theorem.
What I did not find in print is P1 as stated: non-symmetric d, potential operator only dominated by 1/d with the L² hypothesis on U itself, general continuous additive functionals, and a probabilistic proof.

**P3, P4:** not found. P4 does not follow from FNV: ‖T_V‖ < 1 allows ‖1_VT1_V‖ ≥ 1, and the Green function of the process killed on leaving V need not be modifiable.

**What the neighbouring theories give, and why they do not contain P1, P2, P4.**
- *Khas'minskii's lemma and refinements* (Stummer–Sturm, Stoch. Proc. Appl. 85 (2000), 45–60): criteria for sup_xE_x[e^{A_ζ}] < ∞ in terms of sup_xE_x[A_ζ^n]; no pointwise bound by the mean when the supremum is infinite.
- *Conditional gauge theorems* (Chung, Falkner, Zhao, Cranston–Fabes–Zhao; Chen–Song, Ann. Probab. 30 (2002); Chen, Trans. AMS 354 (2002); Chen–Song, Theorem 3.5 of "Conditional gauge theorem for non-local Feynman–Kac transforms", PTRF 125 (2003); criteria for boundedness: Takeda, J. Funct. Anal. 191 (2002)): for Kato-type classes of q the function (x,y) ↦ E_{x,y}[e^{A_ζ}] is either ≡ ∞ or bounded. If it is bounded by M, then (1.10) with C = M is immediate from the Markov property (Lemma 2(c) with F = ∅: E_{x,y}[e^{A_ζ}] ≤ 1+M·E_{x,y}[A_ζ]). For q as in P2 the dichotomy is false: in the example of Section 6 the function is finite for x ≠ 0 but unbounded.
- *Schrödinger perturbations* (Bogdan–Hansen–Jakubowski, Studia Math. 189 (2008), Theorem 1; "Localization and Schrödinger perturbations of kernels", Potential Anal. 39 (2013), Theorem 3.2; Bogdan–Butko–Szczypkowski, arXiv:1411.7907): bounds of the type (1−η)^{−1}exp(…) by a superadditive or a "number of slices" majorant of the first-order term, for kernels with increasing *absorbing* sets (time-ordered kernels).
  Theorem 3.2 of the 2013 paper is the closest in spirit to Step 2 above, but it needs that a path which has left a slice never comes back to it; for Green functions there are no such slices, and the gaps of Step 0 replace this property.
- *Green functions with the triangle property* (Hansen, Math. Ann. 334 (2006)): comparability of the perturbed and the unperturbed Green function if and only if spectral radii in the space of bounded functions are < 1; again a bounded-ratio theorem.
- *Lower bounds* (Grigor'yan–Hansen, J. Anal. Math. 104 (2008), Theorem 3.3, for Δ−μ): the Jensen direction only.

## 8. Corrections and comments on the statements
1. "Constant after ζ" must exclude a jump at ζ (Section 1). For A_t = ∫_0^{t∧ζ}q(X_s)ds in P1, P2, P4 finiteness of A_t before ζ need not be assumed (Remark (ii) of Section 2).
2. P3 holds with 3ρ in place of 4ρ.
3. P5: "P1 is not in print" should read "P1 is not in print in this generality": see Section 7 for the symmetric exact-kernel case.
4. P2 holds for every h-transform by a limit of multiples of functions G(·,y_n) (Section 3.6), in particular for conditioning at a Martin boundary point.
