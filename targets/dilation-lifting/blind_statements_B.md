# Blind reconstruction B — statements only (target dilation-lifting, problem N104, second pass)

Allowed reading: `NOTE.md` §§1–5 (notation; the core A_δ, κ-concave measures, Borell's criterion, the theorems (LC) and (K_κ), the
models ν_κ, the classes of derivations), the Bobkov–Nazarov sources (`data/pdf/P051.txt`, `data/pdf/P051_bobkov.txt`), and published
literature with precise references (download to /tmp only). Forbidden: `NOTE.md` §§6–7, `constructor_A.md`, `constructor_B.md`, every
audit or blind file other than this one, `code_A/`, `code_B/`, `code_audit/`, `code_blind/`, and `AUDIT.md`.

## Setting (one left boundary gap)

μ is a probability on K = (α, β), −∞ ≤ α < β ≤ ∞, with a density p > 0 on K; b ∈ K; J = (α, b); G(b) = μ([b, β)); δ ∈ (0,1).
Admissible sparse sets:

  𝓑_b = {B′ ⊂ J Borel : |B′ ∩ [y, b]| ≤ δ(b − y) for every y ∈ (α, b)}   (|·| = Lebesgue measure).

M_κ(x, y; δ) = (δx^κ + (1−δ)y^κ)^{1/κ} (κ ≠ 0), M_0(x, y; δ) = x^δ y^{1−δ}; φ_κ(u) = M_κ(u, 1; δ); χ_κ(t) = 1 − φ_κ(1 − t). The
boundary-gap inequality is

  (BG_κ)  μ(B′) ≤ χ_κ(μ(J)) = 1 − φ_κ(G(b))  for every B′ ∈ 𝓑_b.

"Log-concave probability on K": a probability with a log-concave density on some subinterval of K, or a Dirac mass at a point of K.
Allowed analytic inputs at the gap:
- (F1) for every log-concave probability ρ on K and every B′ ∈ 𝓑_b: ρ(B′) ≤ 1 − ρ([b, β))^δ (this is (LC) for the set K ∖ B′, whose
  core contains [b, β)); you may use it without proof, or check it;
- (F2) for every finite measure λ on J with nondecreasing density: λ(B′) ≤ δ λ(J) for every B′ ∈ 𝓑_b.

**Certificates.** A (Mix⁺) certificate for (μ, b, δ) is a representation μ = ∫ ρ w(dρ) + λ_inc + λ_0, with w a finite Borel measure
(weak topology) on the log-concave probabilities on K, λ_inc a measure on J with nondecreasing density, and λ_0 ≥ 0 a measure on K.
By (F1), (F2) and λ_0(B′) ≤ λ_0(J) it gives μ(B′) ≤ 1 − val for all B′ ∈ 𝓑_b, where

  val = ∫ ρ([b, β))^δ w(dρ) + (1 − δ) λ_inc(J) + λ_0([b, β)).

A (Mix) certificate is one with λ_inc = 0. Φ⁺(μ, b, δ) = sup val over (Mix⁺) certificates. The certificate "reaches the target" if
val ≥ φ_κ(G(b)).

**Models.** For 0 < κ < 1, c = 1/κ: ν_κ on (0, c) with density (1 − κx)^{1/κ − 1} and tail S(x) = (1 − κx)^{1/κ}. For κ = −1/m < 0:
ν_κ on (0, ∞) with tail S(ξ) = (1 + ξ/m)^{−m}.

## Claims to reconstruct (prove or refute each, with your own proof)

**D1 (κ > 0: no certificate at the model).** Let 0 < κ < 1, b ∈ (0, 1/κ), δ ∈ (0,1). Then no (Mix⁺) certificate for (ν_κ, b, δ) has
val ≥ φ_κ(S(b)); moreover the supremum Φ⁺(ν_κ, b, δ) is attained, so Φ⁺(ν_κ, b, δ) < φ_κ(S(b)). (Note φ_κ(S(b)) = ν_κ([δb, 1/κ)).)

**D2 (models and the barrier without monotone part).** (a) For κ = −1/m < 0 and every b > 0, δ ∈ (0,1):
Φ⁺(ν_κ, b, δ) = φ_κ(S(b)), and it is attained by a (Mix) certificate. (b) For every μ, b, δ and every (Mix) certificate,
val ≤ G(b)^δ; hence (Mix) never reaches the target when κ > 0 and 0 < G(b) < 1.

**D3 (combination with a monotone part).** Let κ ≤ 1. Suppose μ = λ_inc + ν, where λ_inc is a measure on J with nondecreasing density,
ν ≥ 0, ν([b, β)) = G(b), r := ν(K) > 0, and ν(B′) ≤ r − M_κ(G(b), r; δ) for every B′ ∈ 𝓑_b (the boundary-gap inequality for ν/r).
Then μ satisfies (BG_κ).

**D4 (transport decomposition).** Let κ = −1/m < 0 and let ν be a probability on K = (α, β) with continuous density q > 0 and tail
G(x) = ν((x, β)). Put Ψ = G^{−1/m}. Assume Ψ is convex and Ψ′ is log-concave on K. For s > 0 let ρ_s have tail exp(−s(Ψ(x) − 1)).
Then every ρ_s is log-concave, ν = ∫ ρ_s Γ(m,1)(ds) (Gamma law with shape m, scale 1), and for every b ∈ K, δ ∈ (0,1) and
B′ ∈ 𝓑_b: ν(B′) ≤ 1 − φ_κ(G(b)). Also decide: (i) is "Ψ convex" automatic for κ-concave ν? (ii) does the hypothesis "Ψ′ log-concave"
hold for densities with a power-type left tail (α = −∞, q(x) ~ C|x|^{−(m+1)} with the corresponding derivative asymptotics)?

**D5 (two explicit certificates).** Let κ = −1/m, μ κ-concave on K with density p = V^{−(m+1)}, V convex, x_m a minimum point of V, and
b > x_m.
(a) For 0 ≤ c ≤ p(b), μ = λ_inc + λ_0 + ν_c with λ_inc = min(p, c)·1_J, λ_0 = min(p, c)·1_{[b,β)}, ν_c = (p − c)_+, and ν_c is a mixture
of log-concave probabilities ρ_{c,s} ∝ e^{−sV_c} on K_c = {p > c} with V_c = (V^{−(m+1)} − c)^{−1/(m+1)} convex; this is a (Mix⁺)
certificate, with mixing measure W_c(ds) = Γ(m+1)^{−1} s^m Z_c(s) ds, Z_c(s) = ∫_{K_c} e^{−sV_c}. For c = p(b) its value is
1 − δμ(J) − (1−δ)∫_J (p − p(b))_+.
(b) For K = ℝ and V = max(1 − εx, 1 + ax), ε, a > 0, and b ≥ 0: the certificate of (a) with c = 0 has value θ^δ(1 + δab)^{−m},
θ = ε/(ε + a), and θ^δ(1 + δab)^{−m} > φ_κ(G(b)) for every δ ∈ (0,1).

**D6 (right truncations).** (a) Let κ ≤ 1, μ̃ a probability on (α, β̃), α < b < β < β̃ ≤ ∞, Z = μ̃((α, β)) > 0, μ = μ̃(· ∩ (α, β))/Z. If
μ̃ satisfies (BG_κ) at (b, δ), so does μ. (b) Let κ = −1/m. Every κ-concave probability on an interval (α, β) with β < ∞, restricted
to (α, β_k) with β_k ↑ β, is the normalized restriction of a κ-concave probability on (α, ∞); consequently, if (BG_κ) holds for all
κ-concave probabilities on all half-lines (α, ∞), it holds for all κ-concave probabilities on all intervals. (c) Combining (a) with
D5(b): (BG_κ) holds for every normalized restriction of μ_{ε,a} ∝ max(1 − εx, 1 + ax)^{−(m+1)} to an interval (−∞, R), every b < R and
every δ ∈ (0,1).

## Output

Write `targets/dilation-lifting/blind_reconstruction_B.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID /
INCONCLUSIVE per claim, with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blindB/` (single-threaded,
< 1 MB). Numerics are evidence only.
