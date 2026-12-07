STATUS (2026-12-07, blind reconstruction, level 1): complete. P1 VALID WITH FIXES (trivial: the equality case needs E = A_δ),
P2 VALID, P3 VALID WITH FIXES (the closing "order of the loss" sentence holds only in a stated regime), P4 VALID (it holds even
under the hypothesis as literally written, μ′(ℂ) ≤ 1, i.e. total mass up to 1 + m). Q-δ₀ is a faithful reading and is NOT settled.

# Blind reconstruction (level 1) — target disc-capacity (N147 / P026-Q2)

Author: Curated by Paata Ivanisvili.

Read: `blind_statements.md`, `NOTE.md` §§1–3 only, `data/src/P026/main.tex` (§6.2). Not read: `NOTE.md` §4 and later,
`constructor_A.md`, `code_A/`, any audit file. All proofs below are my own; I did not compare them with the constructor's written
proofs (that file is forbidden to me), so the comparison step of the blind-reconstructor role is left to the coordinator.

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| P1 (Green capacity, ideal bound) | VALID WITH FIXES (trivial) | Two-constant comparison u ≤ −(δ/V)p, where p is the Green equilibrium potential of a compact K ⊂ E and V = V_𝔻(K). The truncated potential min(p, cV) is the Green potential of a probability measure carried by the compact set K ∪ {p ≥ cV} ⊂ A_{cδ}, with energy ≤ cV. Equality holds for u = m log\|φ_a\| **with E = A_δ** (as written, "equality holds for u = m log\|φ_a\|" is false for smaller E). |
| P2(a) | VALID | Kernel comparison log(1/\|z−w\|) + log(1−ρ²) ≤ G ≤ log(1/\|z−w\|) + log σ_E. The superlevel set {p ≥ cV} lies in D̄(0, r^c) (compare p with V·log(1/\|z\|)/log(1/r) on the annulus). No mass bound is needed. |
| P2(b) | VALID | Use (a) with r = 1 − η/2, σ_E ≤ (3/2)η(2−η) ≤ 3η, and 1 − r^{2c} ≥ cη/2. Sharpness of η^{1−c}: the P3 family (m = η/(2−η), mq = 1) gives ratio ≤ (2η)^{1−c}/(1 − e^{−2cδ/m}). |
| P3(a) | VALID | ∫ P(a,ζ) log\|z−ζ\| dσ(ζ) = log\|1−āz\| on 𝔻̄ and ∫ log\|z−ζ\| dσ = 0 on 𝔻̄. |
| P3(b) and its consequences | VALID WITH FIXES | Closed-form capacities of pseudo-hyperbolic discs, with 1 − \|a\|² = 4m/(1+m)². Both inequalities and the two "no bound" consequences are correct. The sentence "in this family the loss is of order (δ/log(1/cap E))^{1−c}" holds two-sidedly, with constants depending only on c, when L = δ/m ≥ max{1, log((1+m)²/4m)} (e.g. δ ≥ δ₀ fixed, m → 0). It is not uniform over the family: for 1 ≤ L ≪ log(1/m) the ratio is ≍_c m^{1−c}, larger by a factor ≍ (log(1/m)/L)^{1−c}. The one-sided bound ratio ≥ 0.85(δ/log(1/cap E))^{1−c} holds for all L ≥ 1. |
| P4 (one atom) | VALID | First bound: maximum principle for m log\|1−āz\| + U_{μ′} − M (no mass condition at all). Second bound: weak duality, integrating the constraint on 𝕋 against the harmonic measure P(t,·)σ of a point t ∈ [0,\|a\|], which gives U_{μ′}(a) − M ≤ μ′(ℂ) log((1+\|a\|)/(1+t)) + m log(1/(1−t\|a\|)), then optimizing t. |
| Q-δ₀ faithful? settled? | faithful; not settled | See §5. Note that the reading u = U_μ − M (constant harmonic part) is forced: with a nonconstant entire harmonic part the source problem has no bound with exponent < 1. |

## 0. Conventions and the standard facts used

* *Subharmonic* means upper semicontinuous (usc) with the local sub-mean-value property; I allow u ≡ −∞. If u ≡ −∞ then A_t = 𝔻
  for every t, so cap_𝔻(A_{cδ}) = cap(A_{cδ}) = 1, and every lower bound below is trivial. For usc u, A_t = {u ≤ −t} =
  ⋂_n {u < −t + 1/n} is a G_δ, hence Borel.
* *Logarithmic capacity.* For compact K: V_log(K) = inf_λ ∬ log(1/|z−w|) dλ(z)dλ(w) over probability measures λ on K, and
  cap K = e^{−V_log(K)}. A closed disc of radius R has capacity R. For arbitrary B: cap B = sup{cap K : K ⊂ B compact} (inner
  capacity; for Borel sets this equals the outer capacity by Choquet's theorem, which is never used below). A set is polar iff its
  inner capacity is 0. In every statement below, (cap E)^c = 0 when cap E = 0, so polar E is trivial.
* *Green capacity.* G(z,w) = log|(1 − w̄z)/(z − w)| = −log|φ_w(z)| is > 0 on 𝔻×𝔻 off the diagonal and symmetric. It is
  Möbius-invariant: G(Tz,Tw) = G(z,w) for T ∈ Aut(𝔻), because the pseudo-hyperbolic distance |φ_w(z)| is invariant. For a finite
  positive measure ν with compact support in 𝔻 put Gν(z) = ∫G(z,w)dν(w) and I_G(ν) = ∫Gν dν. Then V_𝔻(K) = inf I_G(λ) over
  probability measures on K, cap_𝔻 K = e^{−V_𝔻(K)} ∈ [0,1), and cap_𝔻 B = sup over compact K ⊂ B (inner). Both capacities are
  monotone. **Normalization matters only for the form of P1**: with the condenser capacity C(K) = 1/V_𝔻(K), P1 reads
  C(A_{cδ}) ≥ C(E)/c.
* (F1) *Circle means.* For 0 < r < 1 and w ∈ 𝔻: (1/2π)∫_0^{2π} G(re^{iθ}, w) dθ = log(1/max(r,|w|)). This follows from Jensen's
  formula, since the mean of log|re^{iθ} − w| is log max(r,|w|), and since log|1 − w̄re^{iθ}| is harmonic in re^{iθ} on a
  neighbourhood of the closed disc of radius r (|w̄|r < 1), so its mean is 0. Consequently, if σ_r is the normalized arc length on
  {|z| = r}, then Gσ_r(w) = log(1/max(r,|w|)), and for every ν supported in D̄(0,r) the mean of Gν over {|z| = r} is
  ν(𝔻)·log(1/r).
* (F2) *Frostman–Maria theorem for the Green kernel.* Hypotheses: K ⊂ 𝔻 compact with V := V_𝔻(K) < ∞ (equivalently, K is
  non-polar). Conclusion: there is a probability measure λ on K with I_G(λ) = V (the Green equilibrium measure), and its potential
  p := Gλ satisfies **p ≤ V everywhere on 𝔻** (moreover p = V quasi-everywhere on K, which I never use). References: Saff–Totik,
  *Logarithmic Potentials with External Fields* (Springer 1997), Ch. II §5 (Green potentials, Green equilibrium measure);
  Armitage–Gardiner, *Classical Potential Theory* (Springer 2001), Ch. 5 (reduced functions, capacity, equilibrium measure); Landkof,
  *Foundations of Modern Potential Theory* (1972), Ch. II (general kernels; maximum principle). Only the inequality p ≤ V on 𝔻 and
  the identity I_G(λ) = V are used.
* (F3) *Elementary facts on Green potentials.* Let ν be a finite positive measure with compact support S ⊂ 𝔻. Then Gν is
  superharmonic, ≥ 0, harmonic on 𝔻∖S, its Riesz measure −(1/2π)ΔGν is ν (since G(·,w) + log|· − w| is harmonic), and Gν(z) → 0
  uniformly as |z| → 1 (since Gν(z) ≤ ν(𝔻)·max_{w∈S} G(z,w), and |φ_w(z)| → 1 uniformly in w ∈ S). Conversely, let s ≥ 0 be
  superharmonic on 𝔻 with Riesz measure ν of compact support in 𝔻, and let s(z) → 0 as |z| → 1. Then s = Gν. Proof: s − Gν has zero
  distributional Laplacian, so it agrees a.e. with a harmonic h (Weyl's lemma). Both s and Gν + h are superharmonic, and a
  superharmonic function is the limit of its averages over small discs, so s = Gν + h everywhere. Finally h → 0 at 𝕋, so h ≡ 0 by
  the maximum principle.
* (F4) *Maximum principle* (Ransford, *Potential Theory in the Complex Plane*, Thm 2.3.1). Let Ω be a bounded domain and s
  subharmonic on Ω with limsup_{z→ζ, z∈Ω} s(z) ≤ 0 for every ζ ∈ ∂Ω. Then s ≤ 0 on Ω.
* (F5) *Pseudo-hyperbolic discs.* Let Δ(a,ρ) := {|φ_a| ≤ ρ}, with 0 < ρ < 1. Expanding |z − a|² ≤ ρ²|1 − āz|² gives
  Δ(a,ρ) = D̄(C,R), with C = a(1−ρ²)/(1−ρ²|a|²) and R = ρ(1−|a|²)/(1−ρ²|a|²); hence cap Δ(a,ρ) = R. Moreover, for z ∈ Δ(a,ρ) one
  has |z − a| ≤ ρ(1−|a|²)/(1−ρ|a|), writing z = φ_a^{-1}(ζ) with |ζ| ≤ ρ. Finally cap_𝔻 Δ(a,ρ) = ρ; this is proved in §1.4.

## 1. P1 — Green capacity: cap_𝔻(A_{cδ}) ≥ (cap_𝔻 E)^c  [proved]

Hypotheses: u subharmonic on 𝔻, u ≤ 0 on 𝔻, δ > 0, c ∈ (0,1), E ⊂ 𝔻 an arbitrary set (Borel is not even needed, because
inner capacity is used throughout) with u ≤ −δ on E. No mass bound and no global (ℂ) structure of u are used.

Fix a compact K ⊂ E with cap_𝔻 K > 0, i.e. V := V_𝔻(K) < ∞. Let λ and p = Gλ be as in (F2), so p ≤ V on 𝔻.

**Lemma 1.1 (two-constant comparison).** u ≤ −(δ/V)·p on 𝔻.

*Proof.* On K this holds because u ≤ −δ ≤ −δp/V, using p ≤ V. The function s := u + (δ/V)p is subharmonic on the open set
𝔻∖K, since p is harmonic there (F3). Let Ω be a component of 𝔻∖K; then ∂Ω ⊂ 𝕋 ∪ K. Take ζ ∈ ∂Ω.
- If ζ ∈ K, then limsup_{z→ζ} s(z) ≤ limsup u(z) + δ·sup p/V ≤ u(ζ) + δ ≤ −δ + δ = 0. Here usc of u at ζ gives
  limsup u(z) ≤ u(ζ), and (F2) gives sup p ≤ V.
- If ζ ∈ 𝕋, then limsup s(z) ≤ 0 + 0, since u ≤ 0 and p → 0 at 𝕋 by (F3).

By (F4), s ≤ 0 on Ω. □

**Lemma 1.2 (superlevel sets of p).** For every t > 0 the set F_t := K ∪ {z ∈ 𝔻 : p(z) ≥ t} is compact and V_𝔻(F_t) ≤ t,
i.e. cap_𝔻 F_t ≥ e^{−t}.

*Proof.* *Compactness.* p is continuous on 𝔻∖K, so {p ≥ t}∖K is relatively closed in 𝔻∖K. Any limit point of it lies either
in K or in {p ≥ t}∖K. Also p → 0 uniformly at 𝕋, so F_t ⊂ D(0,r_0) for some r_0 < 1. Hence F_t is closed and bounded away from
𝕋.

*A probability measure on F_t with energy ≤ t.* Put p_t := min(p, t). It is superharmonic and ≥ 0 on 𝔻, and p_t = p on
{|z| ≥ r_0}. It is harmonic on the open set O_1 = {p > t}, where it equals t (O_1 is open because p is lsc), and on the open set
O_2 = (𝔻∖K) ∩ {p < t}. A point outside O_1 ∪ O_2 has p ≤ t and (lies in K or has p ≥ t), so it lies in K ∪ {p = t} ⊂ F_t.
Hence the Riesz measure ν_t of p_t is supported in the compact set F_t, and p_t → 0 at 𝕋. By (F3), p_t = Gν_t.

Total mass: for r ∈ (r_0, 1), p_t = p on {|z| = r}, and both λ and ν_t are supported in D(0,r). By (F1) the circle means give
ν_t(𝔻)·log(1/r) = λ(𝔻)·log(1/r), so ν_t(𝔻) = 1.

Energy: by Tonelli (G ≥ 0), I_G(ν_t) = ∫ Gν_t dν_t = ∫ p_t dν_t ≤ t.

So ν_t is a probability measure on F_t, and V_𝔻(F_t) ≤ t. □

**Theorem (P1).** cap_𝔻(A_{cδ}) ≥ (cap_𝔻 E)^c.

*Proof.* By Lemma 1.1, {p ≥ cV} ⊂ {u ≤ −cδ}. Also K ⊂ E ⊂ A_δ ⊂ A_{cδ}. Hence F_{cV} ⊂ A_{cδ}, and by Lemma 1.2,
cap_𝔻(A_{cδ}) ≥ cap_𝔻(F_{cV}) ≥ e^{−cV} = (cap_𝔻 K)^c. Taking the supremum over compact K ⊂ E (inner capacity) gives the claim.
If cap_𝔻 E = 0 there is nothing to prove. □

The same proof gives, for every t ∈ (0, δ], cap_𝔻(A_t) ≥ (cap_𝔻 E)^{t/δ}.

### 1.4 Equality case, and cap_𝔻 Δ(a,ρ) = ρ

*cap_𝔻 Δ(a,ρ) = ρ.* φ_a maps Δ(a,ρ) onto D̄(0,ρ), and by Möbius invariance of G the push-forward preserves Green energies. So
it suffices to treat D̄(0,ρ).
- Upper bound: by (F1), I_G(σ_ρ) = ∫ Gσ_ρ dσ_ρ = log(1/ρ), so V_𝔻 ≤ log(1/ρ).
- Lower bound: let λ_0 and p_0 be the equilibrium measure and potential of D̄(0,ρ) from (F2), with V_0 = V_𝔻(D̄(0,ρ)). Since
  Gσ_ρ ≡ log(1/ρ) on D̄(0,ρ) ⊃ supp λ_0, Tonelli and the symmetry of G give
  log(1/ρ) = ∫ Gσ_ρ dλ_0 = ∫ p_0 dσ_ρ ≤ V_0.

Hence V_𝔻(Δ(a,ρ)) = log(1/ρ), i.e. cap_𝔻 Δ(a,ρ) = ρ.

*Equality.* Take u = m log|φ_a| with m > 0 and a ∈ 𝔻. It is subharmonic, and < 0 on 𝔻. Then A_t = Δ(a, e^{−t/m}). With
**E = A_δ**: cap_𝔻 E = e^{−δ/m} and cap_𝔻 A_{cδ} = e^{−cδ/m} = (cap_𝔻 E)^c, so equality holds, for every δ > 0, m > 0, a ∈ 𝔻.

*Flag (as written).* "Equality holds for u = m log|φ_a|" is false if E is allowed to be any set with u ≤ −δ on E. For example,
E = Δ(a, ρ') with ρ' < e^{−δ/m} gives strict inequality. **Corrected:** equality holds for u = m log|φ_a| and any E ⊂ A_δ with
cap_𝔻 E = cap_𝔻 A_δ, e.g. E = A_δ, or E = the circle {|φ_a| = e^{−δ/m}}. This is consistent with the convention "WLOG E = A_δ" of
`NOTE.md` §2.

## 2. P2 — logarithmic capacity away from the circle  [proved]

Hypotheses: u subharmonic on 𝔻, u ≤ 0 on 𝔻 (so all of 𝒜 is covered); δ > 0; u ≤ −δ on E. No mass bound is used for the lower
bounds. The mass bound enters only the sharpness example in §2.3.

**Lemma 2.1 (kernel comparison).** Let C ⊂ 𝔻 be compact, σ_C := sup_{z,w∈C}|1 − w̄z|, and ρ_C := max_{z∈C}|z|. Then

  cap(C)/σ_C ≤ cap_𝔻(C) ≤ cap(C)/(1 − ρ_C²).

*Proof.* For z, w ∈ C we have 1 − ρ_C² ≤ 1 − |z||w| ≤ |1 − w̄z| ≤ σ_C. So
log(1/|z−w|) + log(1−ρ_C²) ≤ G(z,w) ≤ log(1/|z−w|) + log σ_C. Integrate against λ⊗λ for a probability measure λ on C, take the
infimum over λ to get V_log(C) + log(1−ρ_C²) ≤ V_𝔻(C) ≤ V_log(C) + log σ_C, and exponentiate. □

**Lemma 2.2 (localization of the superlevel set).** In the setting of §1, if moreover K ⊂ D̄(0,r) with r < 1, then
F_{cV} = K ∪ {p ≥ cV} ⊂ D̄(0, r^c).

*Proof.* On the annulus Ω = {r < |z| < 1}, p is harmonic, because supp λ ⊂ K ⊂ D̄(0,r). Put h(z) := V·log(1/|z|)/log(1/r),
which is harmonic on Ω. Then p − h is harmonic on Ω, with limsup ≤ V − V = 0 at |ζ| = r (since p ≤ V by (F2) and h = V there) and
limsup ≤ 0 at 𝕋. By (F4), p ≤ h on Ω. If |z| > r^c, then h(z) < V·c·log(1/r)/log(1/r) = cV, so p(z) < cV. Finally
K ⊂ D̄(0,r) ⊂ D̄(0,r^c), because r^c ≥ r. □

### 2.1 P2(a)

**Theorem.** If E ⊂ D̄(0,r), r < 1, and σ_E = sup_{z,w∈E}|1 − w̄z|, then

  cap A_{cδ} ≥ (1 − r^{2c})·σ_E^{−c}·(cap E)^c ≥ 2^{−c}(1 − r^{2c})(cap E)^c.

*Proof.* If r = 0 then cap E = 0 and there is nothing to prove, so let 0 < r < 1. Let K ⊂ E be compact with cap K > 0.
Then cap_𝔻 K > 0 by Lemma 2.1, so V < ∞. With λ, p as in §1, the compact set
F := F_{cV} satisfies:
- F ⊂ A_{cδ} (proof of P1);
- F ⊂ D̄(0, r^c) (Lemma 2.2);
- cap_𝔻 F ≥ e^{−cV} (Lemma 1.2).

Lemma 2.1 applied to F (ρ_F ≤ r^c) and to K (σ_K ≤ σ_E) gives

  cap A_{cδ} ≥ cap F ≥ (1 − r^{2c})·cap_𝔻 F ≥ (1 − r^{2c})·(cap_𝔻 K)^c ≥ (1 − r^{2c})·σ_E^{−c}(cap K)^c.

Take the supremum over K. The second inequality is σ_E ≤ 1 + r² ≤ 2. □

(The sharper constant (1+r²)^{−c} in place of 2^{−c} also follows.)

### 2.2 P2(b)

**Theorem.** If E ⊂ D̄(a,s) with η = 1 − |a| and s ≤ η/2, then cap A_{cδ} ≥ (c/2)·3^{−c}·η^{1−c}(cap E)^c.

*Proof.* First, E ⊂ D̄(0, |a| + s) ⊂ D̄(0, r) with r := 1 − η/2.

Second, for z, w ∈ D̄(a,s):

  |1 − w̄z| ≤ |1 − āz| + |a − w||z| ≤ (1 − |a|²) + |a||a − z| + s ≤ (1−|a|²) + (1 + |a|)s ≤ η(2−η) + (2−η)η/2 = (3/2)η(2−η) ≤ 3η.

So σ_E ≤ 3η.

Third, by Bernoulli's inequality (x ↦ (1−x)^c is concave with slope −c at 0), r^c = (1 − η/2)^c ≤ 1 − cη/2. Hence
1 − r^{2c} ≥ 1 − r^c ≥ cη/2.

Insert these into P2(a): cap A_{cδ} ≥ (cη/2)(3η)^{−c}(cap E)^c = (c/2)3^{−c}η^{1−c}(cap E)^c. □

### 2.3 Sharpness of η^{1−c} within 𝒜  [proved]

Fix c ∈ (0,1) and δ > 0. For η ∈ (0,1] let a = 1 − η and m := η/(2−η). Then q = (1+a)/(1−a) = (2−η)/η, so mq = 1. By P3(a)
(proved in §3), u := m log|φ_a| = U_μ with μ a probability measure, M = 0, and u ≤ 0 on 𝔻; so (u, A_δ, δ) ∈ 𝒜.

Put ρ := e^{−δ/m}, E := A_δ = Δ(a,ρ), and A_{cδ} = Δ(a,ρ^c). If ρ ≤ 1/5, which holds for all small η since m ≤ η, then (F5)
gives

  E ⊂ D̄(a, ρ(1−a²)/(1−aρ)) ⊂ D̄(a, 2ηρ/(1−ρ)) ⊂ D̄(a, η/2).

So E satisfies the hypothesis of P2(b). By (F5),

  cap A_{cδ}/(cap E)^c = (1 − a²)^{1−c}·(1 − ρ²a²)^c/(1 − ρ^{2c}a²) ≤ (2η)^{1−c}/(1 − ρ^{2c}).

As η → 0 with δ fixed, ρ → 0, so the ratio is ≤ (2η)^{1−c}(1 + o(1)). Hence no bound cap A_{cδ} ≥ f(η)(cap E)^c with
f(η)/η^{1−c} → ∞ (in particular none with η^β, β < 1 − c) can hold, even within 𝒜 and with δ fixed. The constants
(c/2)3^{−c} (lower bound) and 2^{1−c} (example) are of course not matched.

## 3. P3 — the Möbius family

### 3.1 P3(a)  [proved]

P(a,ζ) = (1−|a|²)/|ζ−a|² ≤ (1+|a|)/(1−|a|) = q on 𝕋, so ν := m(q − P(a,·))σ ≥ 0, and ν(𝕋) = m(q − 1) because ∫P dσ = 1. Hence
μ(ℂ) = m + m(q−1) = mq.

For z ∈ 𝔻:
- ∫ log|z − ζ| dσ(ζ) = log max(1,|z|) = 0 (Jensen).
- On 𝕋, |z − ζ| = |1 − z̄ζ|, and ζ ↦ log|1 − z̄ζ| is harmonic on {|ζ| < 1/|z|} ⊃ 𝔻̄. So its Poisson integral at a is its value at a:
  ∫ P(a,ζ) log|z − ζ| dσ(ζ) = log|1 − z̄a| = log|1 − āz|.

Hence U_μ(z) = m log|z−a| + m(q·0 − log|1 − āz|) = m log|φ_a(z)| on 𝔻. ν has bounded density with respect to σ, so U_ν is
continuous on ℂ; also m log|z − a| and m log|1 − āz| are continuous on 𝕋 for |a| < 1. So the identity extends to 𝔻̄ (with value 0
on 𝕋). If a = 0, then q = 1 and ν = 0, and the claim is U_{mδ_0} = m log|z|. □

### 3.2 P3(b): the two inequalities  [proved]

Assume mq = 1, i.e. m(1+|a|) = 1 − |a|, i.e. |a| = (1−m)/(1+m), with 0 < m ≤ 1. Then u = m log|φ_a| = U_μ with μ(ℂ) = 1 and
M = 0, so u ≤ 0 on 𝔻, and (u, A_δ, δ) ∈ 𝒜. Put β := 1 − |a|² = 4m/(1+m)² ∈ [m, 4m], L := δ/m, E := A_δ = Δ(a, e^{−L}), and
A_{cδ} = Δ(a, e^{−cL}). By (F5),

  cap A_t = e^{−t/m}·β/(1 − e^{−2t/m}(1−β)),

so cap A_{cδ}/(cap E)^γ = e^{(γ−c)L}·β^{1−γ}·(1 − e^{−2L}(1−β))^γ/(1 − e^{−2cL}(1−β)).

Upper bound for γ ∈ [c,1]: the factor (1 − e^{−2L}(1−β))^γ is ≤ 1, then use β^{1−γ} ≤ (4m)^{1−γ} and
1 − e^{−2cL}(1−β) ≥ 1 − e^{−2cL}. This gives ratio ≤ e^{(γ−c)L}(4m)^{1−γ}/(1 − e^{−2cL}). ✓

Lower bound for γ = c: 1 − e^{−2L}(1−β) ≥ 1 − e^{−2L} and 1 − e^{−2cL}(1−β) ≤ 1, so ratio ≥ β^{1−c}(1 − e^{−2L})^c
= (4m/(1+m)²)^{1−c}(1 − e^{−2L})^c. ✓

### 3.3 The consequences

(i) *No uniform bound with exponent γ < 1.* Let γ ∈ [c,1) and κ > 0. Fix L (say L = 1) and let m → 0, so δ = m → 0. The ratio
is ≤ e^{(γ−c)}(4m)^{1−γ}/(1 − e^{−2c}) → 0. For γ < c the claim follows from the case γ = c, since cap E < 1 (E is a closed disc of radius
e^{−L}β/(1 − e^{−2L}(1−β)) < 1 inside 𝔻) gives (cap E)^γ ≥ (cap E)^c. ✓ (The counterexamples necessarily have δ → 0, in line with the scaling remark of `NOTE.md` §2.)

(ii) *For fixed δ, no κ(c)(cap E)^c.* Fix δ > 0 and let m → 0, so L = δ/m → ∞. The γ = c bound gives
ratio ≤ (4m)^{1−c}/(1 − e^{−2cδ/m}) → 0. ✓ Here cap E → 0 as well.

(iii) *"In this family the loss is of order (δ/log(1/cap E))^{1−c}."* Put Λ := log(1/cap E) = L + log(1/β) + log(1 − e^{−2L}(1−β)).
Then L + log(1/β) − log(1/(1−e^{−2L})) ≤ Λ ≤ L + log(1/β).
- If L ≥ 1: Λ ≥ L − log(1/(1−e^{−2})) ≥ 0.854L, so m ≥ 0.854·δ/Λ. Using β ≥ m and the lower bound of §3.2,
  ratio ≥ 0.85·(δ/Λ)^{1−c}. Also ratio ≤ (4m)^{1−c}/(1−e^{−2c}). So **ratio ≍_c m^{1−c}** whenever L ≥ 1.
- If moreover L ≥ log(1/β): Λ ≤ 2L, so m ≤ 2δ/Λ and ratio ≤ 8^{1−c}(1−e^{−2c})^{−1}(δ/Λ)^{1−c}. So
  **ratio ≍_c (δ/Λ)^{1−c}**, two-sided, as claimed. This covers the regime of (ii): δ fixed, m → 0, where in fact
  ratio/(δ/Λ)^{1−c} → 4^{1−c}.
- If 1 ≤ L ≤ log(1/β) (e.g. L fixed, m → 0): log(1/β) ≤ Λ ≤ 2 log(1/β), with log(1/β) = log(1/m) + O(1). So
  (δ/Λ)^{1−c} ≍ (mL/log(1/β))^{1−c}, whereas the ratio is ≍_c m^{1−c}. **The two differ by the factor
  ≍ (log(1/β)/L)^{1−c}, which is unbounded as m → 0 at fixed L.**

**Flag and correction.** As a statement about the whole family, (iii) is false in the two-sided sense. Corrected version: in the
family, ratio ≥ 0.85(δ/log(1/cap E))^{1−c} whenever δ/m ≥ 1; and ratio ≍_c (δ/log(1/cap E))^{1−c} (two-sided) when
δ/m ≥ max{1, log((1+m)²/(4m))}, in particular for fixed δ as m → 0. In all regimes with δ/m ≥ 1 the ratio is ≍_c m^{1−c}. The
one-sided version is what matters for Q-log, and the family is consistent with Q-log. For L < 1 I only note that cap E → 1 as
L → 0 and the ratio → 1.

## 4. P4 — one atom  [proved, under weaker hypotheses than stated]

Hypotheses: 0 < m ≤ 1, a ∈ 𝔻, μ′ ≥ 0 compactly supported, M ∈ ℝ, and u = m log|z − a| + U_{μ′} − M ≤ 0 on 𝕋. Write
v := U_{μ′} − M. If μ′({a}) > 0 then v(a) = −∞ and there is nothing to prove. By a rotation, assume a ∈ [0,1).

**Bound 1: v(a) ≤ m log(1/(1 − a²)), with no mass condition on μ′.** w(z) := m log|1 − az| + v(z) is subharmonic on
{|z| < 1/a} ⊃ 𝔻̄ (on ℂ if a = 0). On 𝕋, |1 − az| = |z − a|, so w = u ≤ 0 there. By (F4) applied on 𝔻 (w is usc at points of
𝕋), w ≤ 0 on 𝔻. At z = a this gives m log(1 − a²) + v(a) ≤ 0. □

**Duality lemma.** For every probability measure τ on 𝕋,

  v(a) ≤ μ′(ℂ)·sup_{ζ∈ℂ}(log|a − ζ| − U_τ(ζ))^+ − m·U_τ(a).

*Proof.* The constraint gives M ≥ m log|z − a| + U_{μ′}(z) for every z ∈ 𝕋. Integrate in dτ(z). By Tonelli (the kernel
log|z − ζ| is bounded above on the compact set supp τ × supp μ′), M ≥ m U_τ(a) + ∫ U_τ dμ′. Hence
v(a) = ∫ log|a − ζ| dμ′(ζ) − M ≤ ∫ (log|a − ζ| − U_τ(ζ)) dμ′(ζ) − m U_τ(a). □

**Lemma 4.1 (the test measures).** For 0 ≤ t ≤ a < 1 let τ_t := P(t,·)σ, the harmonic measure of t. Then

  U_{τ_t}(ζ) = log|ζ − t| for |ζ| ≥ 1,  U_{τ_t}(ζ) = log|1 − tζ| for |ζ| ≤ 1,

  sup_{ζ∈ℂ}(log|a − ζ| − U_{τ_t}(ζ)) = log((1+a)/(1+t)) ≥ 0,  and U_{τ_t}(a) = log(1 − ta).

*Proof of the formulas for U_{τ_t}.*
- For |ζ| > 1, z ↦ log|ζ − z| is harmonic near 𝔻̄, so its Poisson integral at t is log|ζ − t|.
- For |ζ| < 1, on 𝕋 we have log|ζ − z| = log|1 − ζ̄z|, harmonic in z on {|z| < 1/|ζ|}, so the Poisson integral at t is
  log|1 − ζ̄t| = log|1 − tζ|.
- |ζ| = 1 follows by continuity: τ_t has a continuous density, so U_{τ_t} is continuous on ℂ.

*Proof of the supremum.* On |ζ| ≥ 1, f(ζ) := log|ζ − a| − log|ζ − t| is harmonic in {|ζ| > 1}, including ∞ where f = 0. So
sup_{|ζ|≥1} f = max_𝕋 f. On 𝕋, with x = cos(arg ζ),

  e^{2f} = R(x) := (1 + a² − 2ax)/(1 + t² − 2tx),  R′(x) = 2(t − a)(1 − at)/(1 + t² − 2tx)² ≤ 0,

so max_𝕋 f = ½ log R(−1) = log((1+a)/(1+t)). On |ζ| ≤ 1, log|ζ − a| − log|1 − tζ| is subharmonic on {|ζ| < 1/t}, and on 𝕋 it
equals f (because |1 − tζ| = |ζ − t| there). So by the maximum principle its supremum over 𝔻̄ is at most max_𝕋 f. □

**Corollary.** For every t ∈ [0,a]: v(a) ≤ F(t) := μ′(ℂ)·log((1+a)/(1+t)) + m log(1/(1 − ta)).

**Bound 2: v(a) ≤ m log(e/m) when μ′(ℂ) ≤ 1** (the stated hypothesis; the intended μ′(ℂ) ≤ 1 − m is a special case). Take
F with μ′(ℂ) replaced by 1, which is legitimate because log((1+a)/(1+t)) ≥ 0.
- If a = 0: bound 1 gives v(0) ≤ 0 ≤ m log(e/m).
- If a > 0: put t* := (1 − ma)/(a(1+m)) > 0.
  - Case t* ≤ a. Then 1 + t* = (1+a)/(a(1+m)) and 1 − at* = m(1+a)/(1+m), so
    F(t*) − m log(e/m) = log a + (1+m)log(1+m) − m log(1+a) − m =: g(a).
    Since m ≤ 1, g′(a) = 1/a − m/(1+a) > 0, so g(a) ≤ g(1) = k(m) := (1+m)log(1+m) − m(1 + log 2). Moreover k(0) = 0 and
    k′(m) = log((1+m)/2) ≤ 0, so k ≤ 0. Hence v(a) ≤ F(t*) ≤ m log(e/m).
  - Case t* > a. This means a²(1+m) < 1 − ma ≤ 1, so a² < 1/(1+m) and 1 − a² > m/(1+m) ≥ m/2 > m/e. So bound 1 gives
    v(a) ≤ m log(1/(1−a²)) < m log(e/m).

In both cases v(a) ≤ min{m log(1/(1−a²)), m log(e/m)}, because bound 1 holds unconditionally. □

*Remarks.*
1. The hypothesis m ≤ 1 is used in g′ > 0, in k′ ≤ 0, and in 1 + m < e. The hypothesis μ′(ℂ) ≤ 1 is used only in bound 2. As
   literally stated (μ′(ℂ) ≤ 1, total mass ≤ 1 + m) P4 is true, so no fix is needed. A naive circle-mean argument, v(a) ≤ mean of
   v over |z − a| = r combined with u ≤ (m + μ′(ℂ))log⁺|z|, gives only (1+m)log(1+m) + m log(1/m) when μ′(ℂ) = 1, which is weaker
   than m log(e/m). The duality argument is what closes this gap.
2. (Side result, not claimed in P4.) Suppose μ′(ℂ) ≤ 1 − m, so the total mass is ≤ 1, and m ≤ 1/2. Then v(a) ≤ H(m) − m log 2
   for all a ∈ 𝔻, where H(m) = −m log m − (1−m)log(1−m). Proof:
   - If a ≥ 1 − 2m, use t = 1 − 2m. F is increasing in a, and its value at a = 1 is H(m) − m log 2.
   - If a < 1 − 2m, use bound 1: m log(1/(1−a²)) ≤ m log(1/(4m(1−m))), and
     m log(1/(4m(1−m))) − (H(m) − m log 2) = (2m−1)log(1/(1−m)) − m log 2 ≤ 0.

   The constant coincides with the value of U_{μ′}(0) − M in the interval example u_m of `NOTE.md` §3. I do **not** claim it is
   sharp for the disc: the LP of §6 finds much smaller values (≈ 0.129 versus H(½) − ½log 2 ≈ 0.347 at m = ½, a → 1). Likewise
   the bound m log(e/m) of P4 is valid but far from attained (LP ≈ 0.257 at m = 1, a → 1).

## 5. Is Q-δ₀ a faithful reading of the source, and do P1–P4 settle it?

**Faithfulness: yes.** This also makes explicit one point that `NOTE.md` §2 leaves implicit.

1. *The harmonic part must be constant.* Read literally, the source's hypotheses ("u subharmonic in ℂ with compactly supported
   Riesz measure μ, μ(ℂ) ≤ 1") allow u = U_μ + h with h any entire harmonic function. Then the problem degenerates, already with
   μ = 0 [sketch]. Take ε > 0 small, H > 0, and g(z) := H·Re(1/(1 + ε − z)) > 0 on 𝔻̄. Since |w − 1/(2s)| ≤ 1/(2s) iff
   Re(1/w) ≥ s, the set {g ≥ s} is the disc D̄(1 + ε − H/(2s), H/(2s)). So for u = −g (≤ 0 on 𝔻), the sets E = A_δ and A_{cδ} are the
   intersections with 𝔻 of the discs D̄(1+ε−R, R) and D̄(1+ε−R/c, R/c), with R = H/(2δ) and R/c ≤ 1. Each disc has rightmost point
   1 + ε, and each contains the disc D̄(1+ε−ρ, ρ−ε) (ρ = R or R/c), which is internally tangent to 𝕋 at 1. Hence
   R − ε ≤ cap E ≤ R and R/c − ε ≤ cap A_{cδ} ≤ R/c. As ε → 0, cap A_{cδ}/(cap E)^c → R^{1−c}/c, which → 0 as R → 0 at fixed δ
   (H = 2δR). Finally g is the uniform limit on 𝔻̄ of harmonic polynomials (Taylor series of 1/(1+ε−z)), and a uniform error η′
   only shifts the levels by η′, so the same holds for entire harmonic u. Hence no exponent < 1 is possible under the literal
   reading. The source itself says "logarithmic potentials of probability measures", i.e. u = U_μ − M; this is the class 𝒜 and is
   the faithful reading. (The interval problem P026-Q1 has the same feature: on [0,1], Re of a polynomial can be any real
   polynomial.)
2. *Truncation and capacity.* Measuring {z ∈ 𝔻 : u ≤ −cδ} (truncated to the disc, like the source's {x ∈ [0,1] : …}) with
   logarithmic capacity in place of length is the natural reading of "one should deal with capacity instead of linear measure".
   - On a segment, cap ≥ length/4, so the disc problem with log capacity extends the interval problem.
   - The Green-capacity reading (V-G) is also natural, but under it the question is completely answered by P1: ideal bound, sharp,
     with no mass condition. So it cannot be the intended open question.
   - Whether u ≤ 0 is imposed on 𝔻, 𝔻̄ or 𝕋 is immaterial in 𝒜.
3. *Dependence on δ₀.* The source's "asymptotic lower bound |E|^{c+ε}" leaves the smallness threshold unspecified. In the BNS
   comparison lemma (`NOTE.md` §3) it depends on (δ₀, γ, t₀). P3(i) shows that this dependence is forced in the disc: as δ → 0
   (with m → 0, L fixed), every bound with exponent < 1 fails. So Q-δ₀ (threshold κ(c, ε, δ₀)) is the right precise form of the
   "asymptotic" bound. Q-log is a stronger, sharper conjecture.

**Settled? No.** What P1–P4 do and do not give:
- P3 refutes Q-ideal, Q-κ (for every fixed δ) and Q-unif (any γ < 1) over 𝒜. Within the Möbius family the loss is a sub-power
  factor ≍ (δ/log(1/cap E))^{1−c} (regime of §3.3). That is compatible with Q-δ₀ and with Q-log.
- P2(a) proves Q-δ₀, and even the Q-κ form, for E ⊂ D̄(0,r), with constants depending on r: cap A_{cδ} ≥ 2^{−c}(1−r^{2c})(cap E)^c.
  This uses no mass bound, so it cannot be uniform as r → 1 (by P3).
- P2(b) proves Q-δ₀ for E inside a small disc D̄(a, η/2), but only when η ≥ C(cap E)^{ε/(1−c)}.
- P1 settles the Green-capacity variant completely.
- P4 is a bound on the "excess" of the remaining potential at an atom. Alone it settles none of the formulations.

The open case is E lying within distance ≪ (cap E)^{ε/(1−c)} of 𝕋 (or spread along 𝕋) for general μ. There, the mass bound must
be used, and P1/P2 (which never use it) cannot be the whole argument.

One natural local sufficient condition is false. "E ⊂ D̄(a, η/2) forces log(1/cap E) ≳ δ/η" fails: take u = log|z−1| − log 2
(a unit atom on 𝕋), E = D̄(1−η, η/2), δ = log(4/(3η)), cap E = η/2. In that example the true ratio cap A_{cδ}/(cap E)^c is ≍_c 1, because
A_{cδ} = D̄(1, 2(3η/4)^c) ∩ 𝔻. So the loss η^{1−c} of P2(b) is attained in the Möbius family, where the mass near a is ≍ η, but not
in this example, where a unit mass sits at distance η. Heuristically, a proof of Q-δ₀ must interpolate between the "small mass near E" regime (P2(b)-type loss) and the "large mass near E" regime (no
loss). The smallest concrete missing statement I can isolate is Q-log restricted to E ⊂ D̄(a, η/2):
cap A_{cδ} ≥ κ(c)(cap E)^c·min{1, δ/log(1/cap E)}^{1−c}. Even this would not handle sets spread along 𝕋.

## 6. Numerics [numerical — evidence only]

Code: `code_blind/checks.py` (≈ 55 s) and `code_blind/green_check.py` (≈ 8 s). Both are single-threaded, numpy/scipy only.

- **P3(b) on a grid.** c ∈ {0.05, 0.2, 0.5, 0.8, 0.95}, m ∈ [10⁻⁶, 1], L ∈ [10⁻³, 10³] (log grids, 120×120), 7 values of
  γ ∈ [c,1].
  - Both closed-form inequalities hold, with worst violation of log-ratio ≈ 2·10⁻¹³ (rounding).
  - The §3.3 bounds hold with margin: ratio ≥ 0.85(δ/Λ)^{1−c} for L ≥ 1 (worst log-margin 0.16), and the two-sided upper bound
    holds for L ≥ max{1, log(1/β)} (worst log-margin 0.16).
  - At L = 1, c = ½, ratio/(δ/Λ)^{1−c} = 5.8, 8.7, 12.4, 17.7 for m = 10⁻², 10⁻⁴, 10⁻⁸, 10⁻¹⁶. This grows like
    (log(1/m))^{1/2} (values 2.1, 3.0, 4.3, 6.1), confirming that the sentence (iii) of P3 needs the regime qualifier.
- **P4 by linear programming.** Discretized μ′ has ≈ 1900 candidate atoms on circles r ∈ [0, 6], including 𝕋 and a cluster
  near a/|a|. The constraint is imposed at 720 points of 𝕋; then M is reset to the true maximum on a 40 000-point grid, so every
  reported value is attained by a feasible configuration. Runs: m ∈ {0.05, 0.2, 0.5, 1}, a ∈ {0, 0.5, 0.9, 0.97, 0.99, 0.999},
  μ′(ℂ) ≤ 1 and ≤ 1 − m. All 42 values satisfy LP ≤ min{bound 1, m log(e/m)} and LP ≤ min_t F(t). Where bound 1 is attained by
  the balayage measure of P3(a) (mass ≤ 1, e.g. a = 0.5), the LP is within discretization error (≈ 10⁻³) of it.
- **P1 and P2(a) on a non-Möbius example.** u = ½log|φ_{0.3}| + ½(log|z − 1.5| − log 2.5), which is ≤ 0 on 𝔻 and not a Green
  potential. The level curves are found along rays from a (each ray crosses exactly once, checked). Both capacities are computed
  by Nyström discretization of the constant-potential equation, with N = 800 and N = 1600 (drift ≤ 3·10⁻⁵). The sanity case
  Δ(0.5, 0.4) gives cap_𝔻 = 0.40004 (exact 0.4) and cap = 0.31253 (exact 0.3125).
  For (δ, c) ∈ {(2, ½), (3, ½), (4, 0.3), (6, 0.2), (3, 0.8), (8, 0.15)}:
  - cap_𝔻(A_{cδ})/(cap_𝔻 E)^c ∈ [1.16, 1.91] (P1 predicts ≥ 1; equality only for Green potentials with E = A_δ);
  - the P2(a) ratio cap A_{cδ}/((1−r_E^{2c})σ_E^{−c}(cap E)^c) ∈ [1.24, 5.65] (≥ 1).

## 7. Summary of what is proved here (all [proved] unless marked)

1. P1 for every subharmonic u ≤ 0 on 𝔻, arbitrary E (inner Green capacity), every c ∈ (0,1). More generally
   cap_𝔻(A_t) ≥ (cap_𝔻 E)^{t/δ} for 0 < t ≤ δ. Equality for u = m log|φ_a| with E = A_δ (the corrected equality clause).
2. P2(a), P2(b) for every subharmonic u ≤ 0 on 𝔻 (no mass bound), with the stated constants; η^{1−c} is sharp within 𝒜 at
   fixed δ (§2.3).
3. P3(a), the two inequalities of P3(b), and consequences (i), (ii). Consequence (iii) holds two-sidedly for
   δ/m ≥ max{1, log((1+m)²/4m)} and one-sidedly (ratio ≥ 0.85(δ/log(1/cap E))^{1−c}) for δ/m ≥ 1. It is false two-sidedly for
   1 ≤ δ/m ≪ log(1/m).
4. P4 as stated, with μ′(ℂ) ≤ 1 (bound 2) and no mass condition at all (bound 1). Side result: if μ′(ℂ) ≤ 1 − m and m ≤ ½, then
   U_{μ′}(a) − M ≤ H(m) − m log 2.
5. [sketch] Under the literal reading (entire harmonic part allowed) the disc problem has no bound with exponent < 1, even with
   μ = 0. So 𝒜 (u = U_μ − M) is the forced reading. Q-δ₀ is faithful and remains open. The local sufficient condition
   "log(1/cap E) ≳ δ/η" is false (§5).
