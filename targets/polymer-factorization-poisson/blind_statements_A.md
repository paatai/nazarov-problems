Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1) — factorization formula for Brownian polymers in a Poisson environment (problem N215)

Task: prove or refute each statement from this file alone. No other file of the project should be read.

## Definitions

**Environment.** d ≥ 3. η is a Poisson random measure on ℝ×ℝ^d (time × space) with intensity ds dz; ⟨·⟩ is the expectation with respect to its law. |A| is the Lebesgue measure of a set, |x| the Euclidean norm of a vector.

**Tubes.** U(x) is the closed Euclidean ball in ℝ^d with centre x and volume 1. For s < t and a continuous path ω: [s,t] → ℝ^d let V_{s,t}(ω) := {(r,z): s < r ≤ t, z ∈ U(ω_r)}; its measure is t−s.

**Weights.** β ∈ ℝ, λ := e^β − 1, and e_{s,t}(ω) := exp(β η(V_{s,t}(ω)) − λ(t−s)). For every fixed path ⟨e_{s,t}(ω)⟩ = 1.

**Point-to-point partition function.** p_r(z) = (2πr)^{−d/2} exp(−|z|²/(2r)). For s < t and x, y ∈ ℝ^d

  Z^{y,t}_{x,s} := p_{t−s}(y−x) · E^{y,t}_{x,s}[e_{s,t}(B)],

where under E^{y,t}_{x,s} the path B is a standard Brownian bridge with B_s = x and B_t = y, independent of η. Hence ⟨Z^{y,t}_{x,s}⟩ = p_{t−s}(y−x).

**Point-to-line partition functions with drift a ∈ ℝ^d.** Let W be a standard Brownian motion in ℝ^d started at 0, independent of η, with expectation E.
 Forward: Z^{(a)}_{x,s}(t) := E[e_{s,t}(ω)], ω_r = x + a(r−s) + W_{r−s}, s ≤ r ≤ t.
 Backward: Ẑ^{(a)}_{y,t}(s) := E[e_{s,t}(ω)], ω_r = y − a(t−r) + W_{t−r}, s ≤ r ≤ t.
As functions of t ↑ ∞, respectively of s ↓ −∞, they are non-negative martingales with mean 1. Their almost sure limits are denoted by Z^{∞,(a)}_{x,s} and Z^{y,t,(a)}_{−∞}. For a = 0 the superscript (a) is omitted: Z^∞_{x,s}, Z^{y,t}_{−∞}.

**The L² region.** Let v(z) := |U(0) ∩ U(z)| and let X be a Brownian motion in ℝ^d with covariance matrix 2·Id started at 0. Put

  γ_d := sup{ γ ≥ 0 : E exp(γ ∫_0^∞ v(X_r) dr) < ∞ }.

The hypothesis in all claims is **λ(β)² < γ_d**, λ(β) = e^β − 1. (One has γ_d > 0 because d ≥ 3, so small |β| are allowed.)

**The error term.** δ^{y,t}_{x,s} is defined by Z^{y,t}_{x,s} = p_{t−s}(y−x) · ( Z^∞_{x,s} · Z^{y,t}_{−∞} + δ^{y,t}_{x,s} ).

"C depends only on d and β" means: not on s, t, x, y, a.

## Claims (d ≥ 3, λ(β)² < γ_d)

**Theorem 1 (all endpoints, tilted limits).** There is C, depending only on d and β, such that for all s < t with t − s ≥ 1 and all x, y ∈ ℝ^d, with a := (y−x)/(t−s),

  ⟨ | Z^{y,t}_{x,s}/p_{t−s}(y−x) − Z^{∞,(a)}_{x,s} · Z^{y,t,(a)}_{−∞} | ⟩ ≤ C (t−s)^{−(d−2)/(d+2)}.

**Theorem 2 (the factorization formula in the sub-ballistic range).** There is C, depending only on d and β, such that for all s < t with t − s ≥ 1 and all x, y with |y−x| ≤ t − s

  ⟨ |δ^{y,t}_{x,s}| ⟩ ≤ C (t−s)^{−(d−2)/(d+2)} + C ( |y−x|/(t−s) )^{(d−2)/d}.

Consequently: (a) for every σ ∈ (0,1), sup_{|y−x| ≤ (t−s)^σ} ⟨|δ^{y,t}_{x,s}|⟩ ≤ 2C (t−s)^{−ϑ(σ)} for t − s ≥ 1, with ϑ(σ) = min{ (d−2)/(d+2), (1−σ)(d−2)/d } > 0;
(b) if ϱ(T) → 0 as T → ∞, then sup_{|y−x| ≤ ϱ(t−s)·(t−s)} ⟨|δ^{y,t}_{x,s}|⟩ → 0 as t − s → ∞ (the whole range |y−x| = o(t−s)).

**Theorem 3 (the range is optimal).** Let in addition β ≠ 0 and a ∈ ℝ^d, a ≠ 0. There are c(a) > 0 and C, the latter depending only on d and β, such that for all x ∈ ℝ^d, s ∈ ℝ and T ≥ 1, with y = x + aT and t = s + T,

  | ⟨|δ^{y,t}_{x,s}|⟩ − c(a) | ≤ C T^{−(d−2)/(d+2)}.

So along a ballistic ray y − x = a(t−s) the untilted formula fails.

## What may be used

Textbook facts on Brownian motion, Poisson processes and martingales, and classical functional inequalities, if stated with their hypotheses. No published theorem on polymers is needed. If one is used, it must be quoted exactly; the relevant ones are
V. Vargas, *A local limit theorem for directed polymers in random media: the continuous and the discrete case*, Ann. Inst. H. Poincaré Probab. Statist. 42 (2006), 521–534 (arXiv:math/0503596), Theorem 2.9, and the survey F. Comets, C. Cosco, *Brownian polymers in Poissonian environment: a survey*, arXiv:1805.10899.

## What is NOT claimed

- Nothing is claimed for weak disorder outside the L² region (λ(β)² ≥ γ_d).
- The exponents (d−2)/(d+2) and (d−2)/d are not claimed to be optimal.
- Nothing is claimed for environments that are correlated in time, or for general non-Gaussian fields.
- No almost sure statement and no L² bound for the errors is claimed.
