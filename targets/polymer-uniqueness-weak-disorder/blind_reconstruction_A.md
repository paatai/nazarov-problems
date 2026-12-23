Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): global solutions of the stochastic heat equation, d ≥ 3, small coupling

Written 21–22 December 2026, Pacific time. Read for this work: the common rules file and `blind_statements_A.md` of this target; no other file of the target folder. The proofs (Sections 1–9) were on file at 23:46 PT on 21 December; the literature search was made afterwards (Section 11).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, continuous positive version of the kernel, (0) | **VALID** | Sections 4, 5 |
| Theorem 1 (i) | **VALID** | Section 5 |
| Theorem 1 (ii) | **VALID** | Section 5 |
| Theorem 1 (iii) | **VALID** | Section 6 |
| Theorem 1 (iv) | **VALID** | Section 6 |
| Theorem 1 (v) | **VALID** | Section 6 |
| Theorem 2 | **VALID** | Section 7 |
| Corollary 3 | **VALID** | Section 8 |

All proofs are complete. Corrections to the statements: none is needed. In (i) the factor 1 in front of ln(1+|v|+|y|+|t|) can be replaced by any ε > 0 if β₀ may depend on ε.

**Structure.** Sections 1–4 prove four almost sure bounds (B1)–(B4) that hold for all parameters at the same time. From Section 5 (after the identities (0) and (5.1)) on everything is deterministic: for each fixed ω in one event of probability one.

**Route.** (1) Partition functions are F_β[X] = Ê exp(βW(g_X)−½β²‖g_X‖²) for random paths X. The Mehler operator maps F_β to F_{ρβ}. So hypercontractivity bounds L^q-norms by second moments at the coupling β√(q−1), and reverse hypercontractivity bounds negative moments by the second moment at β√(2(1+q)). Second moments are exponential moments of the overlap of two independent paths, which are bounded for d ≥ 3. (2) The point-to-point function factorizes, 𝒵^{y,t}_{x,s} = A_v(x,s)M_v(y,t)+O((t−s)^{−1/16}) in L^q, v = (y−x)/(t−s), uniformly in x, y, where A_v, M_v belong to half-infinite Brownian motions with drift v. (3) A weighted Kolmogorov criterion turns this into almost sure bounds for all parameters with losses (1+|parameters|)^ε. (4) 𝒢_v(y,t) = e^{−v·y+½|v|²t}M_v(y,t). (5) For a positive solution u the measures u(x,s)Z^{0,t₁}_{x,s}dx, transported by x ↦ x/s, are tight, since Z^{0,t₁}_{x,s}/Z^{0,t₂}_{x,s} ≤ Ce^{−c|x/s|²} for t₁ < t₂ uniformly in s ≤ −S; the limits give the representing measure.

## 1. Functionals of the noise

**Notation.** ⟨z⟩ := 1+|z| for vectors z. |R(x)| ≤ R(0) = ‖φ‖₂² and ‖R‖₁ ≤ ‖φ‖₁². If φ = 0 a.e. all statements are statements on the heat equation and are contained in what follows (β = 0). C denotes constants that depend only on d and φ; other dependences are indicated.

**Random paths.** Let † be an extra point. A *random path* is a jointly measurable process X = (X_r)_{r∈ℝ} with values in ℝ^d∪{†} on an auxiliary probability space with expectation Ê, independent of W, such that Leb{r : X_r ≠ †} is bounded by a constant. Put g_X(r,w) := φ(X_r−w) if X_r ≠ †, and 0 otherwise; ‖g_X‖² = R(0)Leb{X ≠ †}. For β ≥ 0 let
  Φ_β(X) := exp(βW(g_X)−½β²‖g_X‖²), F_β[X] := Ê[Φ_β(X)],
W(g) = ∫g dW. (The map ϖ ↦ g_{X(ϖ)} ∈ L²(ℝ×ℝ^d) is measurable by Fubini, g ↦ exp(βW(g)−½β²‖g‖²) is continuous from L² to L²(Ω); so F_β is a Bochner integral in L²(Ω), and it agrees with the expectation for fixed ω.) If X is a Brownian bridge from (x,s) to (y,t), X = † outside [s,t], then F_β[X] = 𝒵^{y,t}_{x,s}.

For two paths put I(X,X') := ∫R(X_r−X'_r)dr, H(X,X') := ∫|R|(X_r−X'_r)dr, the integrals over {r : X_r ≠ †, X'_r ≠ †}; I_J, H_J are the integrals over r ∈ J, J ⊂ ℝ Borel. For fixed paths ⟨g_X,g_{X'}⟩ = I(X,X') and so E[Φ_β(X)Φ_β(X')] = e^{β²I(X,X')}. Hence for G_β := Ê[Σ_iℓ_iΦ_β(X^i)] (finite sum, ℓ_i ∈ L², (ℓ_i,X^i)_i defined on one auxiliary space) and an independent copy (ℓ'_i,X'^i)_i
  (1.1) E[G_β²] = Ê[Σ_{i,j}ℓ_iℓ'_je^{β²I(X^i,X'^j)}].

**Lemma 1.1 (two Gaussian inequalities).** Let T_ρ, 0 < ρ ≤ 1, be the Mehler (Ornstein–Uhlenbeck) operator on L²(Ω,σ(W)), T_ρexp(W(g)−½‖g‖²) = exp(ρW(g)−½ρ²‖g‖²). Let F ∈ L²(Ω,σ(W)).
(a) If q ≥ 2 and ρ² = 1/(q−1), then ‖T_ρF‖_q ≤ ‖F‖₂.
(b) If q > 0, ρ² = 1/(2(1+q)) and F ≥ 0, then (E(T_ρF)^{−q})^{−1/q} ≥ (E F^{1/2})² (with 0^{−q} = ∞).

*Proof.* Let γ be the standard Gaussian measure on ℝ^n, P_t = T_{e^{−t}} the Ornstein–Uhlenbeck semigroup with generator L, ∫fLg dγ = −∫∇f·∇g dγ. Let f be smooth with bounded derivatives and 0 < c ≤ f ≤ C. Fix p₀ ∈ {½, 2}, p(t) := 1+(p₀−1)e^{2t}, u := P_tf and Λ(t) := p(t)^{−1}ln∫u^{p(t)}dγ, read as ∫ln u dγ if p(t) = 0. Λ is C¹. For p = p(t) ≠ 0, p' = 2(p−1), ∫u^{p−1}Lu dγ = −(p−1)∫u^{p−2}|∇u|²dγ and
  Λ'∫u^pdγ = (p'/p²)Ent(u^p)−(p−1)∫u^{p−2}|∇u|²dγ.
By the Gaussian logarithmic Sobolev inequality Ent(h²) ≤ 2∫|∇h|²dγ with h = u^{p/2}, 0 ≤ Ent(u^p) ≤ (p²/2)∫u^{p−2}|∇u|²dγ. If p₀ = 2, then p' > 0 and Λ' ≤ 0. If p₀ = ½, then p−1 < 0, p' < 0 and Λ' ≥ 0 (by continuity also where p(t) = 0). So ‖P_tf‖_{p(t)} ≤ ‖f‖₂ in the first case, where p(t) = q means e^{2t} = q−1; and ‖P_tf‖_{p(t)} ≥ ‖f‖_{1/2} in the second case, where p(t) = −q means e^{2t} = 2(1+q). For general 0 ≤ f ∈ L²(γ) apply this to f_k := P_{1/k}(min(f,k))+1/k → f in L²(γ) and use Fatou's lemma along a subsequence with P_tf_k → P_tf a.e.; in (a) note |P_tf| ≤ P_t|f| for signed f. For general F take an orthonormal basis (e_i) of L²(ℝ×ℝ^d) and F_n := E[F | W(e₁),…,W(e_n)] → F in L²; T_ρ commutes with these conditional expectations, and Fatou's lemma applies again. ∎

Since T_ρΦ_{β'}(X) = Φ_{ρβ'}(X), T_ρ maps G_{β'} to G_{ρβ'}. So Lemma 1.1 and (1.1) give for q ≥ 2

  (1.2) ‖G_β‖_q² ≤ Ê[Σ_{i,j}ℓ_iℓ'_je^{(q−1)β²I(X^i,X'^j)}],

and for q > 0, with X' an independent copy of X,

  (1.3) E[F_β[X]^{−q}] ≤ (Ê e^{2(1+q)β²I(X,X')})^q.

For (1.3) put β' := β√(2(1+q)), F := F_{β'}[X] ≥ 0. E F = 1, and by Hölder's inequality 1 = E F ≤ (E F^{1/2})^{2/3}(E F²)^{1/3}, so (E F^{1/2})² ≥ 1/E F². By (b), (E F_β[X]^{−q})^{−1/q} ≥ 1/E F².

## 2. Overlaps

Let k(u) := min(R(0),‖R‖₁(2πu)^{−d/2}) for u > 0. If ξ is Gaussian with covariance uI, then Ê|R|(ξ−a) ≤ k(u) for all a. Put
  C₁ := 3∫₀^∞min(R(0),‖R‖₁(πu)^{−d/2})du < ∞ (this is the place where d ≥ 3 is used), κ₀ := 1/(4C₁) (if φ ≠ 0).

A random path X is *admissible* if L_X := {r : X_r ≠ †} is deterministic and X is adapted to a filtration (𝓗_r)_{r∈ℝ} (𝓗_{−∞} trivial) such that for all −∞ ≤ r₀ < r, r ∈ L_X, the conditional law of X_r given 𝓗_{r₀} is Gaussian with covariance ς²(r₀,r)I, ς deterministic, and ∫_{L_X∩(r₀,∞)}k(ς²(r₀,r))dr ≤ C₁ for all r₀.

The following paths are admissible:
- (P1) the Brownian bridge from (x,s) to (y,t);
- (P2) X_r = x+v(r−s)+B_{r−s} on [s,s+τ] (forward motion with drift v from (x,s));
- (P3) X_r = y−v(t−r)+B_{t−r} on [t−τ,t] (backward motion with drift v from (y,t));
- (P4) two independent pieces: (P2) on [s,s+τ] and (P3) on [t−τ,t], s+τ < t−τ, † between;
- (P5) each of these, replaced by † on a Borel set J of times; notation X^J (with the filtration of X; L_X only becomes smaller).

Indeed, take the natural filtration of X. For (P2), ς² = r−max(r₀,s). For (P1), and for (P3) with r₀ in the life time, X is conditionally a bridge from its position at the time r₁ := max(r₀,s) (r₁ := r₀ for (P3)) to (y,t), so ς² = (r−r₁)(t−r)/(t−r₁) ≥ ½min(r−r₁,t−r). For (P3) and r₀ before the life time, ς² = t−r. Let J₁ := ∫₀^∞min(R(0),‖R‖₁(πu)^{−d/2})du, C₁ = 3J₁. For (P1)–(P3) the integral is ≤ 2J₁. For (P4) it is ≤ 2J₁ if r₀ is in the last piece, and otherwise ≤ J₁ (first piece, free) + J₁ (last piece, independent of the first one, ς² = t−r).

**Lemma 2.1.** Let X be admissible, X' a random path independent of X (and of its filtration), J ⊂ ℝ Borel, 0 ≤ κ ≤ κ₀. Then Ê e^{κH(X,X')} ≤ 2 and Ê[e^{κH_J(X,X')}−1] ≤ 2κÊH_J(X,X').

*Proof.* Ê[H_J^n] = n!∫_{r₁<…<r_n, r_i∈J}Ê∏_i|R|(X_{r_i}−X'_{r_i})dr. Condition on 𝓗_{r_{n−1}} and on X'. As X' is independent of X, the conditional expectation of the last factor is ≤ k(ς²(r_{n−1},r_n)), and the integral over r_n is ≤ C₁. Repeating this for r_{n−1},…,r₂ we get Ê[H_J^n] ≤ n!C₁^{n−1}Ê[H_J]; also ÊH ≤ C₁ (r₀ = −∞). Hence Ê[e^{κH_J}−1] ≤ κÊ[H_J]Σ_{n≥0}(κC₁)^n ≤ (4/3)κÊH_J and Ê e^{κH} ≤ 1+(4/3)κC₁ ≤ 2. ∎

## 3. Estimates in L^q

Throughout this section q ≥ 2 and

  (3.0) 4(1+q)β² ≤ κ₀.

The constants C do not depend on q, β, nor on the points, times and drifts, unless indicated.

**Lemma 3.1.** For admissible X: E F_β[X] = 1, ‖F_β[X]‖_q ≤ √2, ‖F_β[X]^{−1}‖_q ≤ 2.
*Proof.* (1.2), (1.3) and Lemma 2.1, as (q−1)β² ≤ κ₀ and 2(1+q)β² ≤ κ₀. ∎

**Lemma 3.2.** Let X be admissible and let X' be an independent copy.
(i) (Cutting.) ‖F_β[X]−F_β[X^J]‖_q ≤ C(ÊH_J(X,X'))^{1/4}. If Leb(J) ≤ 1, also ‖F_β[X]−F_β[X^J]‖_q ≤ C Leb(J)^{1/2}. (Only J∩L_X matters.)
(ii) (Densities.) If the law of a random path Y has a density ℓ(X) with respect to the law of X, then ‖F_β[Y]−F_β[X]‖_q ≤ 2‖ℓ−1‖_{L²}.
(iii) Let g be the density of N(m,σ²I) with respect to N(m',σ'²I) on ℝ^d, |σ²/σ'²−1| ≤ ½ and |m−m'| ≤ σ'. Then the L²(N(m',σ'²I))-norm of g−1 is at most C(|m−m'|/σ'+|σ²/σ'²−1|).

*Proof.* Let κ := (q−1)β²; 2κ ≤ κ₀. (i) By (1.2) for Ê[Φ_β(X)−Φ_β(X^J)] and since I(X^J,X') = I(X,X'^J) = I(X^J,X'^J) = I_{J^c}(X,X'),
  ‖F_β[X]−F_β[X^J]‖_q² ≤ Ê[e^{κI_{J^c}}(e^{κI_J}−1)] ≤ Ê[e^{κH}(e^{κH_J}−1)].
By Cauchy–Schwarz, (e^a−1)² ≤ e^{2a}−1 for a ≥ 0 and Lemma 2.1 this is ≤ √2(4κÊH_J)^{1/2}. If Leb(J) ≤ 1, then H_J ≤ R(0)Leb(J), so e^{κH_J}−1 ≤ C Leb(J). (ii) By (1.2), ‖F_β[Y]−F_β[X]‖_q² ≤ Ê[(ℓ(X)−1)(ℓ(X')−1)e^{κI(X,X')}] ≤ ‖ℓ−1‖²_{L²}(Ê e^{2κH})^{1/2}. (iii) For σ² < 2σ'² a Gaussian integral gives ∫g²dN(m',σ'²I) = [ϱ(2−ϱ)]^{−d/2}exp(|m−m'|²/(σ'²(2−ϱ))), ϱ = σ²/σ'²; ϱ(2−ϱ) = 1−(1−ϱ)². The norm squared is this minus 1. ∎

**Half-infinite paths.** For τ > 0 let A_v^τ(x,s) := F_β[X] for X of type (P2) on [s,s+τ] and M_v^τ(y,t) := F_β[X] for X of type (P3) on [t−τ,t].

**Lemma 3.3.** (i) For τ' > τ ≥ 1: ‖M_v^{τ'}(y,t)−M_v^τ(y,t)‖_q ≤ Cτ^{−1/8}. So M_v(y,t) := lim_{τ→∞}M_v^τ(y,t) exists in L^q, ‖M_v−M_v^τ‖_q ≤ Cτ^{−1/8}, ‖M_v(y,t)‖_q ≤ √2, ‖M_v(y,t)^{−1}‖_q ≤ 2, M_v(y,t) > 0 a.s.
(ii) For all z = (v,y,t), z' = (v',y',t'): ‖M_v(y,t)−M_{v'}(y',t')‖_q ≤ C⟨v⟩^{1/4}|z−z'|^{1/8}.
(iii) The same holds for A_v(x,s) := lim_{τ→∞}A_v^τ(x,s).

*Proof.* (i) Cut J = [t−τ',t−τ). There X_r has variance t−r, so ÊH_J ≤ ∫_τ^∞‖R‖₁(2πu)^{−d/2}du ≤ Cτ^{−(d−2)/2} ≤ Cτ^{−1/2}, and 3.2(i) applies. The bounds for the limit follow from Lemma 3.1 and Fatou's lemma.

(ii) *Change of (y,t).* Let δ := |y−y'|+⟨v⟩|t−t'| ≤ 1/64 and r := δ^{1/2} ≤ 1/8. Then |t−t'| ≤ r². Let a₀ < t−2 be a common starting time and let X, Y be the paths (P3) on [a₀,t], [a₀,t'] for (y,t), (y',t') and drift v. Put t₀ := min(t,t')−r, J := (t₀,max(t,t')], Leb(J) ≤ 2r. By 3.2(i) cutting J costs C r^{1/2} for each of them. On [a₀,t₀] both paths are backward motions with drift v from their positions at time t₀, which have the laws N(m,σ²I), m = y−v(t−t₀), σ² = t−t₀, and N(m',σ'²I), m' = y'−v(t'−t₀), σ'² = t'−t₀. So the density of X^J with respect to Y^J is g(Y_{t₀}) with g as in 3.2(iii). Here |m−m'| ≤ δ = r², σ' ≥ r^{1/2}, |σ²/σ'²−1| = |t−t'|/(t'−t₀) ≤ r. By 3.2(ii),(iii) the F_β of X^J and Y^J differ by at most Cr in L^q. Let a₀ → −∞: ‖M_v(y,t)−M_v(y',t')‖_q ≤ C r^{1/2} = Cδ^{1/4}. For δ > 1/64 this holds trivially by (i).
*Change of v.* Let 0 < |v−v'| ≤ 1 and τ := 1/|v−v'|. The law of (P3) on [t−τ,t] with drift v has the density ℓ = exp(−(v−v')·B_τ−½|v−v'|²τ) with respect to the one with drift v', and ‖ℓ−1‖²_{L²} = e^{|v−v'|²τ}−1 ≤ 2|v−v'|. By 3.2(ii) and (i), ‖M_v(y,t)−M_{v'}(y,t)‖_q ≤ C|v−v'|^{1/2}+2Cτ^{−1/8} ≤ C|v−v'|^{1/8}. Combine both; for |z−z'| ≥ 1 the claim is trivial. (iii) Reverse the time. ∎

**Lemma 3.4.** Let v := (y−x)/(t−s).
(i) ‖𝒵^{y,t}_{x,s}‖_q ≤ √2, ‖(𝒵^{y,t}_{x,s})^{−1}‖_q ≤ 2 for all s < t.
(ii) Let 0 < T₀ ≤ 1, t−s ≥ T₀, t'−s' ≥ T₀, δ₀ := |x−x'|+|s−s'|+|y−y'|+|t−t'|. Then ‖𝒵^{y,t}_{x,s}−𝒵^{y',t'}_{x',s'}‖_q ≤ C(T₀)(⟨v⟩δ₀)^{1/4}.
(iii) (Factorization.) Let in addition 4(1+2q)β² ≤ κ₀. If T := t−s ≥ 4, then ‖𝒵^{y,t}_{x,s}−A_v(x,s)M_v(y,t)‖_q ≤ CT^{−1/16}.

*Proof.* (i) is Lemma 3.1. (ii) Suppose first (x',s') = (x,s), and let δ := |y−y'|+⟨v⟩|t−t'| ≤ T₀²/64, r := δ^{1/2} ≤ T₀/8, t₀ := min(t,t')−r, J := (t₀,max(t,t')], Leb(J) ≤ 2r. Cutting J costs C r^{1/2} for both bridges X, Y (to (y,t), (y',t')). On [s,t₀] both are bridges from (x,s) to their positions at time t₀, which are N(m,σ²I) and N(m',σ'²I) with
  m = y−v(t−t₀), σ² = (t−t₀)(t₀−s)/(t−s), m' = y'−v'(t'−t₀), σ'² = (t'−t₀)(t₀−s)/(t'−s), v' = (y'−x)/(t'−s).
One computes v−v' = [v(t'−t)+(y−y')]/(t'−s), so |v−v'| ≤ δ/T₀; m−m' = (y−y')−v(t−t')−(v−v')(t'−t₀), so |m−m'| ≤ δ+(δ/T₀)2r ≤ 2δ. As |t−t'| ≤ δ = r², t'−t₀ ∈ [r,2r] and t₀−s ≥ T₀−2r ≥ 6r, we have (t₀−s)/(t'−s) ≥ ½, σ'² ≥ r/2 and |σ²/σ'²−1| = |(t−t₀)(t'−s)/((t'−t₀)(t−s))−1| ≤ 3|t−t'|/r ≤ 3r ≤ ½. Thus 3.2(ii),(iii) give a difference ≤ C(δ/r^{1/2}+r) ≤ Cr after cutting, and in total ≤ Cr^{1/2} = Cδ^{1/4}. For δ > T₀²/64 the bound is trivial with C(T₀). The change of (x,s) is the same after reversing the time. In general go from (x,s,y,t) to (x,s,y',t') and then to (x',s',y',t'); if δ₀ ≤ T₀/2 the intermediate bridge has length ≥ T₀/2 and its drift v'' satisfies ⟨v''⟩ ≤ C(T₀)⟨v⟩; if δ₀ > T₀/2 the claim is trivial.

(iii) Let τ := ½T^{1/2}; then 1 ≤ τ ≤ T/4. Let X be the bridge.
*Step 1.* Cut J := (s+τ,t−τ). There X_r has variance (r−s)(t−r)/T ≥ ½min(r−s,t−r), so ÊH_J ≤ 2∫_τ^∞‖R‖₁(πu)^{−d/2}du ≤ Cτ^{−1/2}. By 3.2(i) this costs Cτ^{−1/8}.
*Step 2.* Let Y be the path (P4) with drift v. Then F_β[Y] = A_v^τ(x,s)M_v^τ(y,t), as the pieces are independent and Φ_β is multiplicative. Write Y_{s+τ} = x+vτ+a, Y_{t−τ} = y−vτ+b; a, b are independent N(0,τI). Given the positions at the times s+τ, t−τ, the pieces of X^J and of Y are the same bridges. So the density of X^J with respect to Y is
  ℓ = p_τ(vτ+a)p_{T−2τ}(v(T−2τ)+b−a)p_τ(vτ−b)/(p_T(vT)p_τ(a)p_τ(b)) = (T/(T−2τ))^{d/2}exp(−|b−a|²/(2(T−2τ)))
(the terms linear and quadratic in v cancel). Hence |ℓ−1| ≤ C(τ/T)(1+|b−a|²/τ), ‖ℓ−1‖_{L²} ≤ Cτ/T ≤ CT^{−1/2}, and 3.2(ii) applies.
*Step 3.* Replace A_v^τ, M_v^τ by A_v, M_v using Lemma 3.3(i) in L^{2q} and Hölder's inequality; this costs Cτ^{−1/8}. The sum of all errors is ≤ CT^{−1/16}. ∎

In the coordinates z = (x,s,y,T), t = s+T, v = v(z) = (y−x)/T let Err(z) := 𝒵^{y,s+T}_{x,s}−A_{v(z)}(x,s)M_{v(z)}(y,s+T). If 4(1+2q)β² ≤ κ₀, then for T, T' ≥ 4 and |z−z'| ≤ √(2d+2)

  (3.1) ‖Err(z)‖_q ≤ CT^{−1/16}, ‖Err(z)−Err(z')‖_q ≤ C⟨z⟩^{1/2}|z−z'|^{1/8}.

For the second bound note ⟨v(z)⟩ ≤ ⟨z⟩ and |v(z)−v(z')| ≤ |(y−x)−(y'−x')|/T'+|y−x||T−T'|/(TT') ≤ ⟨z⟩|z−z'|. If ⟨z⟩|z−z'| > 1, the bound is trivial by 3.1 and 3.3(i). Otherwise 3.4(ii) with T₀ = 1 bounds the increment of 𝒵 by C(⟨z⟩|z−z'|)^{1/4}, and 3.3(ii),(iii) in L^{2q} with Hölder's inequality bound the increment of the product by C⟨z⟩^{1/4}(3⟨z⟩|z−z'|)^{1/8}.

## 4. Almost sure bounds for all parameters

**Lemma 4.1 (weighted Kolmogorov criterion).** Let D ⊂ ℝ^m be a product of intervals of the form ℝ or [c,∞), let w : D → [1,∞), w(z) ≤ C_w⟨z⟩ and w(z') ≤ C_ww(z) for |z−z'| ≤ √m, and let 0 < θ ≤ 1, 0 < ε ≤ 1. There is q₁ = q₁(m,θ,ε) such that the following holds for q ≥ q₁. If F : D → L^q(Ω) satisfies ‖F(z)‖_q ≤ L and ‖F(z)−F(z')‖_q ≤ Lw(z)|z−z'|^θ for |z−z'| ≤ √m, then F has a continuous version, and for every continuous version there is almost surely C(ω) < ∞ such that for all z, z' ∈ D, |z−z'| ≤ 1:
  |F(z)| ≤ C(ω)⟨z⟩^ε, |F(z)−F(z')| ≤ C(ω)w(z)⟨z⟩^ε|z−z'|^{θ/2}.

*Proof.* D is a union of closed unit cubes Q with disjoint interiors; let z_Q ∈ Q. By Kolmogorov's criterion on Q, for qθ > 2m there is a continuous version on Q and H_Q := sup_{z≠z'∈Q}|F(z)−F(z')|/|z−z'|^{θ/2} satisfies ‖H_Q‖_q ≤ C'w(z_Q), C' independent of Q; on common faces the versions agree. If εq > m, then Σ_QP(H_Q > w(z_Q)⟨z_Q⟩^ε) ≤ C'^qΣ_Q⟨z_Q⟩^{−εq} < ∞, so a.s. H_Q ≤ C(ω)w(z_Q)⟨z_Q⟩^ε for all Q. If |z−z'| ≤ 1, the segment [z,z'] ⊂ D meets at most C_m cubes, and the second bound follows by the triangle inequality. Let G_Q ⊂ Q be a grid with at most C_m⟨z_Q⟩^{4m/θ} points such that every z ∈ Q has distance ≤ C_m⟨z_Q⟩^{−4/θ} from G_Q. If εq > m+4m/θ, then Σ_QP(max_{G_Q}|F| > ⟨z_Q⟩^ε) ≤ CΣ_Q⟨z_Q⟩^{4m/θ−εq} < ∞. For z ∈ Q choose z* ∈ G_Q next to z: |F(z)| ≤ |F(z*)|+H_Q|z−z*|^{θ/2} ≤ C(ω)(⟨z_Q⟩^ε+w(z_Q)⟨z_Q⟩^{ε−2}) ≤ C(ω)⟨z⟩^ε. ∎

**Proposition 4.2.** For every ε ∈ (0,1/100] there is β(ε) = β(d,φ,ε) > 0 such that for 0 ≤ β ≤ β(ε) the fields 𝒵^{y,t}_{x,s} (s < t), A_v(x,s), M_v(y,t) have versions that are continuous and positive, and there is an event Ω₁(ε) of probability one on which for all parameters:

- (B1) |ln 𝒵^{y,t}_{x,s}| ≤ C_j(ω)+ε ln⟨(x,s,y,t)⟩ if t−s ≥ 1/j, for every j ∈ ℕ;
- (B2) |ln A_v(x,s)| ≤ C(ω)+ε ln⟨(v,x,s)⟩ and |ln M_v(y,t)| ≤ C(ω)+ε ln⟨(v,y,t)⟩;
- (B3) |A_v(x,s)−A_{v'}(x,s)| ≤ C(ω)⟨v⟩^{1/4}⟨(v,x,s)⟩^ε|v−v'|^{1/16} and |M_v(y,t)−M_{v'}(y,t)| ≤ C(ω)⟨v⟩^{1/4}⟨(v,y,t)⟩^ε|v−v'|^{1/16} if |v−v'| ≤ 1;
- (B4) |𝒵^{y,t}_{x,s}−A_v(x,s)M_v(y,t)| ≤ C(ω)(t−s)^{−1/32}⟨(x,s,y,t)⟩^ε if t−s ≥ 4, v = (y−x)/(t−s).

*Proof.* Let q ≥ 2 be at least q₁(m,1/8,ε/2) for m = 2d+1 and m = 2d+2, and define β(ε) by 4(1+6q)β(ε)² = κ₀. Then the results of Section 3 hold in L^q and L^{3q}. Apply Lemma 4.1 with θ = 1/8 and ε/2 instead of ε to the following fields.
(1) 𝒵 and 1/𝒵 in the coordinates (x,s,y,T), t = s+T, on D_j = ℝ^{2d+1}×[1/j,∞), with w(z) = ⟨z⟩^{1/4} and L = L_j: by 3.4(i),(ii), as ⟨v⟩ ≤ C_j⟨z⟩, and ‖1/F−1/F'‖_q ≤ ‖1/F‖_{3q}‖1/F'‖_{3q}‖F−F'‖_{3q}. The product of the continuous versions of 𝒵 and 1/𝒵 is 1 at all rational points, hence everywhere, so 𝒵 > 0. This gives (B1), as ⟨(x,s,y,T)⟩ ≤ 2⟨(x,s,y,t)⟩.
(2) M_v(y,t), 1/M_v(y,t), A_v(x,s), 1/A_v(x,s) on ℝ^{2d+1} with w = ⟨v⟩^{1/4}: Lemma 3.3. This gives positivity, (B2) and (B3).
(3) T^{1/32}Err(z) on ℝ^{2d+1}×[4,∞), with w(z) = ⟨z⟩: by (3.1) the L^q-norm is ≤ CT^{1/32−1/16} ≤ C, and the increments are ≤ C T^{1/32}⟨z⟩^{1/2}|z−z'|^{1/8}+C|T−T'| ≤ C⟨z⟩|z−z'|^{1/8} for |z−z'| ≤ √(2d+2). The field formed with the continuous versions of 𝒵, A, M is a continuous version. The first bound of Lemma 4.1 is (B4). ∎

**Constants.** Let ε₀ := 1/1000 and β₀ := β(ε₀). From now on 0 ≤ β ≤ β₀, and Z, 𝒵, A, M denote the continuous versions, Z^{y,t}_{x,s} = p_{t−s}(y−x)𝒵^{y,t}_{x,s}. Put
  𝒢_v(y,t) := e^{−v·y+½|v|²t}M_v(y,t).

## 5. Theorem 1 (0), (i), (ii)

**Two identities for fixed parameters.** Let s < r < t. Given its position z at time r, the bridge from (x,s) to (y,t) consists of two independent bridges, and z has the density p_{r−s}(z−x)p_{t−r}(y−z)/p_{t−s}(y−x). As Φ_β is multiplicative, a.s.
  Z^{y,t}_{x,s} = ∫Z^{z,r}_{x,s}Z^{y,t}_{z,r}dz.
Let s < t and a₀ < s. Given its position x at time s, the backward motion with drift v from (y,t) on [a₀,t] consists of a bridge from (x,s) to (y,t) and an independent backward motion with drift v from (x,s) on [a₀,s]; x has the density p_{t−s}(x−y+v(t−s)) = p_{t−s}(y−x)e^{−v·(x−y)−½|v|²(t−s)}. Hence M_v^{t−a₀}(y,t) = ∫p_{t−s}(x−y+v(t−s))𝒵^{y,t}_{x,s}M_v^{s−a₀}(x,s)dx a.s. As a₀ → −∞ both sides converge in L¹(Ω) by Lemma 3.3(i) and ‖𝒵‖₂ ≤ √2, and after multiplication by e^{−v·y+½|v|²t} we get a.s.
  (5.1) 𝒢_v(y,t) = ∫𝒢_v(x,s)Z^{y,t}_{x,s}dx.

**The event Ω₀.** Let Ω₀ ⊂ Ω₁(ε₀) be the event on which both identities hold for all rational parameters; P(Ω₀) = 1. *From here on ω ∈ Ω₀ is fixed and all arguments are deterministic; constants C, c may depend on ω.* On compact sets of parameters {s < r < t} resp. {s < t} the integrands are bounded by Ce^{−c|z|²} resp. Ce^{−c|x|²} by (B1), (B2). So both sides of both identities are continuous in the parameters, and the identities hold for **all** parameters. This proves (0), and together with (B2) also (i): 𝒢_v(y,t) is continuous and positive on ℝ^d×ℝ^d×ℝ, 𝒢_v is a positive global solution for every v, and |ln 𝒢_v(y,t)+v·y−½|v|²t| = |ln M_v(y,t)| ≤ C(ω)+ε₀ln(1+|v|+|y|+|t|).

**Lemma 5.1 (ratio).** Let y₁, y₂ ∈ ℝ^d, t₁, t₂ ∈ ℝ, s ≤ −S, V := x/s, |V| ≤ |s|^{1/10}, v_i := (y_i−x)/(t_i−s). Then, uniformly for (y_i,t_i) in a compact set and all such x,
  𝒵^{y₁,t₁}_{x,s}/𝒵^{y₂,t₂}_{x,s} = (M_{v₁}(y₁,t₁)/M_{v₂}(y₂,t₂))(1+o(1)), s → −∞, and v_i = V+O(⟨V⟩/|s|).

*Proof.* v_i−V = (y_i−x)/(t_i−s)−x/s = (y_is−xt_i)/(s(t_i−s)) = O(⟨V⟩/|s|), because |x| = |V||s|. In particular |v₁−v₂| ≤ 1 for |s| large. We have |x| ≤ |s|^{11/10}. By (B4) the error of 𝒵^{y_i,t_i}_{x,s} ≈ A_{v_i}(x,s)M_{v_i}(y_i,t_i) is ≤ C|s|^{−1/32+1.1ε₀}, and by (B2) A_{v_i}(x,s)^{−1} ≤ C|s|^{1.1ε₀}, M_{v_i}(y_i,t_i)^{−1} ≤ C|s|^{ε₀}. So the relative error is ≤ C|s|^{−1/32+4ε₀} → 0. By (B3), |A_{v₁}(x,s)−A_{v₂}(x,s)|/A_{v₂}(x,s) ≤ C⟨V⟩^{1/4}|s|^{3ε₀}(⟨V⟩/|s|)^{1/16} ≤ C|s|^{1/40−9/160+3ε₀} = C|s|^{−1/32+3ε₀} → 0. ∎

**Proof of (ii).** Let v, (y,t) be in compact sets, s → −∞ and x/s−v → 0. With T = t−s,
  p_{t−s}(y−x)/p_{−s}(x) = (−s/(t−s))^{d/2}exp(−|y−x|²/(2(t−s))+|x|²/(2|s|)) → e^{−v·y+½|v|²t}
uniformly, because |x|²/(2|s|)−|x|²/(2(t−s)) = |x|²t/(2|s|(t−s)) → ½|v|²t and x·y/(t−s) → −v·y. By Lemma 5.1 and the continuity of M, 𝒵^{y,t}_{x,s}/𝒵^{0,0}_{x,s} → M_v(y,t)/M_v(0,0) uniformly. The product of the limits is 𝒢_v(y,t)/𝒢_v(0,0). ∎

## 6. Theorem 1 (iii), (iv), (v)

**Lemma 6.1 (tails).** Let y₁, y₂ ∈ ℝ^d and t₁ < t₂. There are S, C, c > 0 (depending on ω, y_i, t_i) with Z^{y₁,t₁}_{x,s}/Z^{y₂,t₂}_{x,s} ≤ Ce^{−c|x/s|²} for all s ≤ −S and all x ∈ ℝ^d.

*Proof.* Let V = x/s. The exponent of p_{t₁−s}(y₁−x)/p_{t₂−s}(y₂−x) is
  −½|x|²(1/(t₁−s)−1/(t₂−s))+O(|x|/|s|)+O(1) ≤ −c₁|V|²+C|V|+C, c₁ = (t₂−t₁)/8,
for s ≤ −S, as (t₁−s)(t₂−s) ≤ 2s²; the prefactor is bounded. It remains to see that 𝒵^{y₁,t₁}_{x,s}/𝒵^{y₂,t₂}_{x,s} ≤ C⟨V⟩. If |V| ≤ |s|^{1/10}, this follows from Lemma 5.1 and (B2). If |V| > |s|^{1/10}, then |x|+|s| ≤ 2|V||s| ≤ 2|V|^{11}, and (B1) bounds the ratio by C⟨(x,s)⟩^{2ε₀} ≤ C⟨V⟩^{22ε₀}. ∎

**Lemma 6.2 (law of large numbers for 𝒢_v).** For v, y ∈ ℝ^d, t ∈ ℝ, η > 0: ∫_{|x/s−v|>η}𝒢_v(x,s)Z^{y,t}_{x,s}dx → 0 as s → −∞.

*Proof.* e^{−v·x+½|v|²s}p_{t−s}(y−x) = e^{−v·y+½|v|²t}p_{t−s}(x−y+v(t−s)). By (B1), (B2) the integral is ≤ C∫_{|x−vs|>η|s|}⟨(x,s)⟩^{2ε₀}p_{t−s}(x−vs−(y−vt))dx, a Gaussian tail at distance ≥ η|s|−C for the variance t−s. ∎

**Proof of (iii). Existence.** Let u be a positive solution on (−∞,t₀) and fix t₁ < t₀. For s < t₁ let π_s(dx) := u(x,s)Z^{0,t₁}_{x,s}dx, a measure of mass u(0,t₁), and let λ_s be its image under x ↦ x/s (s < 0). For t < t₀ and s < min(t,t₁,0)
  (6.1) u(y,t) = ∫Ψ_s(v;y,t)λ_s(dv), Ψ_s(v;y,t) := Z^{y,t}_{vs,s}/Z^{0,t₁}_{vs,s}.
By (ii) (applied to (y,t) and to (0,t₁)), Ψ_s(v;y,t) → Ψ(v;y,t) := 𝒢_v(y,t)/𝒢_v(0,t₁) locally uniformly in v. Given (y,t), t < t₀, choose t₂ with max(t,t₁) < t₂ < t₀. By Lemma 6.1, for s ≤ −S and K > 0
  (6.2) ∫_{|v|≥K}Ψ_s(v;y,t)λ_s(dv) = ∫_{|x/s|≥K}(Z^{y,t}_{x,s}/Z^{0,t₂}_{x,s})u(x,s)Z^{0,t₂}_{x,s}dx ≤ Ce^{−cK²}u(0,t₂).
For (y,t) = (0,t₁) this says that the family (λ_s)_{s≤−S} is tight. So there are s_k → −∞ and a finite measure λ with λ_{s_k} → λ weakly. For χ_K ∈ C_c(ℝ^d), 1_{|v|≤K} ≤ χ_K ≤ 1, increasing in K, we get ∫χ_KΨ_{s_k}(·;y,t)dλ_{s_k} → ∫χ_KΨ(·;y,t)dλ, and by (6.2) the rest in (6.1) is ≤ Ce^{−cK²}u(0,t₂). Let K → ∞: u(y,t) = ∫Ψ(v;y,t)λ(dv) for every (y,t) with t < t₀, with the same λ. Put μ(dv) := λ(dv)/𝒢_v(0,t₁).

**Uniqueness.** Let μ be a Borel measure with u = ∫𝒢_vμ(dv) on ℝ^d×(−∞,t₀) and let h be a bounded continuous function on ℝ^d. By Tonelli's theorem
  ∫h(x/s)u(x,s)Z^{0,t₁}_{x,s}dx = ∫μ(dv)∫h(x/s)𝒢_v(x,s)Z^{0,t₁}_{x,s}dx.
The inner integral is bounded by ‖h‖_∞𝒢_v(0,t₁), which is μ-integrable, and tends to h(v)𝒢_v(0,t₁) as s → −∞ by (5.1) and Lemma 6.2. So the left side, which depends only on u, tends to ∫h(v)𝒢_v(0,t₁)μ(dv). Hence the finite measure 𝒢_v(0,t₁)μ(dv), and so μ, is determined by u. ∎

**Proof of (iv).** By (iii) u = ∫𝒢_vμ(dv), μ ≠ 0. Let v₀ ∈ supp μ, η ∈ (0,1) and B := {|v−v₀| ≤ η}, μ(B) > 0. By (i), for all x
  u(x,t₁) ≥ ∫_B𝒢_v(x,t₁)μ(dv) ≥ c e^{−v₀·x−η|x|}(1+|x|)^{−1}, c = c(ω,v₀,η,t₁,μ) > 0.
For x = ±R_ke_i we get ±b_iR_k−o(R_k) ≤ −ln u(±R_ke_i,t₁) ≤ ±v_{0,i}R_k+ηR_k+ln(1+R_k)+C, so ±b_i ≤ ±v_{0,i}+η for both signs and all i. As η is arbitrary, v₀ = b. So supp μ = {b}, μ = cδ_b with 0 < c < ∞ and u = c𝒢_b. For the last assertion: by (i) 𝒢_b is a positive global solution with −ln 𝒢_b(x,0) = b·x+O(ln⟨x⟩), and if u is another one with −ln u(x,0) = b·x+o(|x|), the first part with t₀ = ∞, t₁ = 0 gives u = c𝒢_b. ∎

**Proof of (v).** For every ε > 0 there is C_ε with ψ(r) ≤ εr+C_ε, because ψ is locally bounded and ψ(r) = o(r). Let |y|, |t| ≤ r₀, T large, s = −T, x = −bT+z. As |x|²/T² ≤ 2|b|²+2|z|²/T²,
  −b·x−|y−x|²/(2(T+t)) ≤ −b·x−|x|²/(2T)+C(1+|x|²/T²) = ½|b|²T−|z|²/(2T)+C(1+|x|²/T²) ≤ ½|b|²T−|z|²/(4T)+C.
Also ε|x| ≤ ε|b|T+|z|²/(16T)+4ε²T, and 𝒵^{y,t}_{x,−T} ≤ CT⟨z⟩ by (B1). So for η ∈ (0,1)
  ∫_{|z|>ηT}f_T(x)Z^{y,t}_{x,−T}dx ≤ C_εT^Ce^{½|b|²T+(ε|b|+4ε²)T}∫_{|z|>ηT}⟨z⟩e^{−3|z|²/(16T)}dz ≤ C_εT^Ce^{½|b|²T+(ε|b|+4ε²−η²/8)T}.
On the other hand, integrating over |z| ≤ 1 only, u_T(0,0) ≥ c_εT^{−C}e^{½|b|²T−ε|b|T} by (B1). If ε is small depending on η and b, then
  sup_{|y|,|t|≤r₀}∫_{|x/s−b|>η}f_T(x)Z^{y,t}_{x,−T}dx/u_T(0,0) → 0, T → ∞ (note x/s−b = −z/T).
Therefore u_T(y,t)/u_T(0,0) = ∫_{|x/s−b|≤η}(Z^{y,t}_{x,−T}/Z^{0,0}_{x,−T})ϱ_T(dx)+o(1), where ϱ_T(dx) = f_T(x)Z^{0,0}_{x,−T}dx/u_T(0,0) has mass 1−o(1) on {|x/s−b| ≤ η}. By (ii) the quotient equals 𝒢_v(y,t)/𝒢_v(0,0)+o(1) with v = x/s, uniformly. So limsup_{T→∞}sup_{|y|,|t|≤r₀}|u_T(y,t)/u_T(0,0)−𝒢_b(y,t)/𝒢_b(0,0)| is at most the supremum of |𝒢_v(y,t)/𝒢_v(0,0)−𝒢_b(y,t)/𝒢_b(0,0)| over |v−b| ≤ η, |y|, |t| ≤ r₀, which tends to 0 as η → 0. ∎

This completes the proof of Theorem 1.

## 7. Theorem 2

Let σ ∈ (0,1), ε := min{1/1000,(1−σ)/256} and β₀(σ) := min{β₀,β(ε)}. For 0 ≤ β ≤ β₀(σ) fix ω in the event Ω₀∩Ω₁(ε) of probability one. Let b, s, A, ϖ, f be as in the theorem. T := t−s → ∞. Constants C, c > 0 may depend on ω, b, s, A, ϖ, σ, not on t, x and y, |y| ≤ ϖ; o(1) is uniform in |y| ≤ ϖ. Put γ := (3+σ)/4 and x = −bT+z. Then

  (7.1) −b·x−|y−x|²/(2T) = ½|b|²T−b·y−|y−z|²/(2T), |ln f(x)+b·x| ≤ C(T^σ+|z|^σ).

*Outer part.* 2γ−1 = (1+σ)/2 > σ and γ(2−σ)−1 = (1−σ)(2+σ)/4 > 0. So for |z| ≥ T^γ and T large, |y−z|²/(2T) ≥ |z|²/(4T) and C(T^σ+|z|^σ) ≤ |z|²/(8T). By (B1)
  ∫_{|z|>T^γ}f(x)Z^{y,t}_{x,s}dx ≤ CT^Ce^{½|b|²T−b·y}∫_{|z|>T^γ}⟨z⟩e^{−|z|²/(8T)}dz ≤ e^{½|b|²T−b·y−T^{2γ−1}/16},
for T large, while the integral over |z| ≤ T^{1/2} is ≥ cT^{−C}e^{½|b|²T−b·y−CT^σ}. As 2γ−1 > σ,
  u(y,t) = (1+o(1))∫_{|z|≤T^γ}f(x)Z^{y,t}_{x,s}dx.

*Inner part.* Let |z| ≤ T^γ and v_y := (y−x)/T = b+(y−z)/T. Then |v_y−b| ≤ 2T^{γ−1} for T large and |v_y−v₀| ≤ ϖ/T. All parameters are O(T). By (B4), (B2)
  𝒵^{y,t}_{x,s} = A_{v_y}(x,s)M_{v_y}(y,t)(1+O(T^{−1/32+3ε})).
By (B3), (B2) A_{v_y}(x,s) = A_{v₀}(x,s)(1+O(T^{−1/16+2ε})) and M_{v_y}(y,t) = M_b(y,t)(1+O(T^{−(1−γ)/16+2ε})); here (1−γ)/16 = (1−σ)/64 ≥ 4ε. Finally p_T(y−x) = p_T(x)exp(x·y/T−|y|²/(2T)) = p_T(x)e^{−b·y}(1+O(T^{γ−1})). So
  u(y,t) = (1+o(1))e^{−b·y}M_b(y,t)∫_{|z|≤T^γ}f(x)p_T(x)A_{v₀(x)}(x,s)dx, v₀(x) = −x/T,
and the integral does not depend on y. Dividing by the same formula for y = 0,
  u(y,t)/u(0,t) = (1+o(1))e^{−b·y}M_b(y,t)/M_b(0,t) = (1+o(1))𝒢_b(y,t)/𝒢_b(0,t). ∎

## 8. Corollary 3

Let ω ∈ Ω₀, (y,t) fixed.

**The polymers P^v.** For r₁ < … < r_n < t put x_{n+1} = y, r_{n+1} = t and
  (8.1) density of (X_{r₁},…,X_{r_n}) := 𝒢_v(x₁,r₁)∏_{i=1}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i}/𝒢_v(y,t).
By (0) and (5.1) these are consistent probability densities; let P^v be the law given by Kolmogorov's theorem. The quotient of two such densities shows that the conditional law of (X_{r₁},…,X_{r_n}) given (X_{q₁},…,X_{q_m}), q₁ < … < q_m = s < r₁, has the density required in the definition, and this extends to the σ-algebra of (X_q)_{q≤s} by a monotone class argument. So P^v is a one-sided polymer ending at (y,t). By Lemma 6.2 X_s/s → v in P^v-probability.

**Every one-sided polymer is a mixture.** Let Q be a one-sided polymer ending at (y,t), m_s the law of X_s under Q. For s < r < t and z ∈ ℝ^d put h_{s,r}(z) := ∫m_s(dx)Z^{z,r}_{x,s}/Z^{y,t}_{x,s}. By (B1) the quotient is ≤ C⟨x⟩^{2ε₀}p_{r−s}(z−x)/p_{t−s}(y−x), which is bounded in x as r < t; so 0 < h_{s,r}(z) < ∞. By the definition of a one-sided polymer
  (8.2) m_r(dz) = h_{s,r}(z)Z^{y,t}_{z,r}dz.
For s' < s < r, (0) and (8.2) for the pair (s',s) give h_{s',r}(z) = ∫Z^{z,r}_{x,s}h_{s',s}(x)dx = ∫m_s(dx)Z^{z,r}_{x,s}/Z^{y,t}_{x,s} = h_{s,r}(z) for every z. So u(z,r) := h_{s,r}(z), s < r, does not depend on s, and u(z,r) = ∫u(x,s)Z^{z,r}_{x,s}dx for s < r < t: u is a positive solution on (−∞,t), and ∫u(x,s)Z^{y,t}_{x,s}dx = m_s(ℝ^d) = 1. By (iii) with t₀ = t, u = ∫𝒢_vμ(dv); by (5.1) ∫𝒢_v(y,t)μ(dv) = 1. Put ϱ(dv) := 𝒢_v(y,t)μ(dv), a probability measure. By (8.2) and the definition the density of (X_{r₁},…,X_{r_n}) under Q is
  u(x₁,r₁)∏_{i=1}^nZ^{x_{i+1},r_{i+1}}_{x_i,r_i} = ∫ϱ(dv)[density (8.1)],
that is, Q = ∫P^vϱ(dv).

**Uniqueness.** Suppose X_s/s → v₀ in Q-probability. The law of X_s/s under Q = ∫P^vϱ(dv) converges weakly to ϱ by Lemma 6.2 and dominated convergence. So ϱ = δ_{v₀} and Q = P^{v₀}. ∎

## 9. Special cases, degenerate cases, use of the hypotheses

1. **β = 0.** Z = p, 𝒢_v = e^{−v·y+½|v|²t}. (iii) is the classical integral representation of positive ancient solutions of the heat equation. Example with t₀ < ∞: u = (t₀−t)^{−d/2}e^{|y|²/(2(t₀−t))} is a positive solution on (−∞,t₀) that cannot be continued; μ(dv) = ce^{−½|v|²t₀}dv, an infinite measure if t₀ ≤ 0. So in (iii) μ need not be finite, and t₀ matters.
2. **Hypothesis (iv)** is only a lower bound for −ln u along 2d sequences. One sign alone would not be enough: for μ = δ_b+δ_{b'} with b'_i > b_i the bound holds for +e_i with slope b_i.
3. **Where d ≥ 3 and small β enter.** d ≥ 3: only C₁ < ∞. Small β: only the moments of order ±6q in Section 3 with q = q(d,ε). For (iii)–(v) one needs ε₀ small but fixed; for Theorem 2 one needs ε < (1−σ)/128, since M_{v_y}(y,t) has to be compared with M_b(y,t) at a slope distance T^{−(1−σ)/4} while M_b(y,t) may be as small as T^{−ε}. This explains why β₀(σ) depends on σ in the statement.
4. **No regularity of φ** is used (R is only bounded and integrable), and φ may change its sign.
5. **"Nothing is assumed about the dependence of u on ω"**: from Section 5 on ω is fixed, so solutions that use the noise in an anticipating way are included.
6. **Role of the open interval (−∞,t₀).** The tightness bound (6.2) uses that u is finite at a later time t₂ ∈ (t₁,t₀). Finiteness at the time t₁ alone would not exclude that mass of λ_s escapes to |v| = ∞. As the interval is open at t₀, such a t₂ exists for every t₁ < t₀.

## 10. Imported facts

Gaussian logarithmic Sobolev inequality Ent_γ(h²) ≤ 2∫|∇h|²dγ for smooth h with ∫(h²+|∇h|²)dγ < ∞ (L. Gross, Amer. J. Math. 97 (1975) 1061–1083; the constant was compared with the survey note "More than fifteen proofs of the logarithmic Sobolev inequality" by M. Ledoux); Kolmogorov's continuity criterion for processes on a cube in ℝ^m, in the form E[sup_{z≠z'}(|F(z)−F(z')|/|z−z'|^α)^q] ≤ C(m,q,θ,α)L^q if ‖F(z)−F(z')‖_q ≤ L|z−z'|^θ, α < θ−m/q (D. Revuz, M. Yor, *Continuous Martingales and Brownian Motion*, Theorem I.2.1); Kolmogorov's extension theorem; elementary facts on Brownian motion, bridges and Gaussian measures. Everything else is proved above.

## 11. Literature and disclosures

*Search on 21 December 2026, 23:49–23:50 PT, after the proofs were on file.* No result or text from a copy of this repository appeared.

- Y. Bakhtin, K. Khanin, Nonlinearity 31 (2018) R93, arXiv version, Conjecture 1: for every b there is a unique time-stationary (modulo time-dependent constants) global solution of slope b, for general forcing and every d. Theorem 1(iv) proves the uniqueness statement for the quadratic Hamiltonian, d ≥ 3 and small coupling, without stationarity and for all b at once. Theorem 1(v) is the corresponding pullback attraction.
- T. Hurth, K. Khanin, B. Navarro Lameda, *On global solutions to the semidiscrete stochastic heat equation* (arXiv:2605.23222): the closest result. Space ℤ^d, d ≥ 3, β small, slope 0. Uniqueness in the class of solutions that are stationary in time and satisfy ln Z(y,0) = o(|y|^{1−ε}) for some ε > 0; attraction as t → ∞ in probability for initial data with |ln f| ≤ c|x|^{1−ε}. Continuous space and general slopes are announced there as future work. The present statements are stronger: continuous space, almost sure, all slopes simultaneously, no stationarity, no growth condition in (iii).
- Y. Kifer, Probab. Theory Relat. Fields 108 (1997) 29–65: continuous space, d ≥ 3, small coupling; attraction to the space-time stationary solution for L²-stationary initial conditions, hence uniqueness in a weaker sense (quoted after arXiv:2605.23222; the original was not checked). Bakhtin and Khanin also mention that the weak disorder case of their conjecture for fixed b can be proved.
- Factorization formulas: Ya. Sinai (1995) and Y. Kifer (1997) on the diffusive scale; T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov (J. Stat. Phys. 190 (2023) 165, arXiv:2107.12738, lattice) and T. Hurth, K. Khanin, B. Navarro Lameda (arXiv:2605.09377, semidiscrete) for |x−y| < (t−s)^σ; S. Junk (arXiv:2307.05097) beyond the L²-phase. Lemma 3.4(iii) is uniform in x, y because the slope v is built into A_v and M_v.
- L. Li, *Global solutions for continuous-time Burgers equations and infinite-volume polymer measures* (arXiv:2611.08355): the same type of noise in continuous space; uniqueness of global solutions and of one-sided polymers for given slope in dimension one, existence only in higher dimensions.
- A. Dunlap, Y. Gu, L. Ryzhik, O. Zeitouni (Arch. Ration. Mech. Anal. 2021): existence of stationary solutions for d ≥ 3 and noise smooth in time.

Verdict: I found no publication that contains Theorem 1 (iii), (iv), Theorem 2 or Corollary 3 in the stated generality. The tools (hypercontractivity, second moments, factorization) are standard for weak disorder.
