# Constructor A — κ(ρ) → 1 as ρ → 0 (P031-Q1 / N061)

Status: **audit pending**. Every claim is tagged. Main results:
- **Theorem A [proved — audit pending].** For every non-constant entire f of order ρ < 1 and every ε > 0 there are
  arbitrarily large r such that, for **every measurable** set of directions Ω ⊂ R/2πZ,
  Area{z ∈ rD : f(z) ≠ 0, arg f(z) ∈ Ω} ≥ (1 − C_A ρ − ε)·|Ω|·r²/2.
  Here C_A is an absolute constant (C_A ≈ 86 with the choices in §5). Hence **κ*(ρ) ≥ 1 − C_A ρ**, and in particular
  κ*(ρ) → 1 as ρ → 0, which is the NS04 conjecture. At the same radii |A(r,S,f) − α/2π| ≤ C_Aρ + ε for every sector.
- **Theorem B [proved — audit pending].** For every ρ ∈ (0,1), 1 − κ*(ρ) ≥ c₀(ρ) > 0, with c₀(ρ) ≥ e^{−3.9/ρ−1} for small ρ.
  This uses a Fryntov-type function f = 1 + ∏(1 − z/T^k)^{⌊T^{kρ}⌋}.
- Remaining gap: the true order of 1 − κ*(ρ), somewhere between e^{−C/ρ} and Cρ. A heuristic (§8) suggests ρ².

Notation: D is the unit disc, rD = {|z| < r}, |·| is Lebesgue measure (on R, on R/2πZ, or area), and V_J(g) is the total
variation of g on J.

---------------------------------------------------------------------------------------------------------------------------

## 1. Setup [standard facts]

**1.1 (Hadamard, genus 0).** Let f be a non-constant entire function of order ρ < 1. Then
f(z) = c z^m ∏_k (1 − z/a_k), with c ≠ 0, m ≥ 0, a_k ≠ 0 repeated by multiplicity, and Σ_k 1/|a_k| < ∞.
Let n(t) := m + #{k : |a_k| ≤ t} (right-continuous, nondecreasing). Then for every ε > 0, n(t) = O(t^{ρ+ε}) as t → ∞.
- *Proof/citation.* Apply Jensen's formula to f(z)/z^m, which has the same order. It gives
  n(t) log 2 ≤ ∫_t^{2t} n(τ)dτ/τ ≤ log M(2t, f/z^m) + O(1) = O(t^{ρ+ε}). Hence Σ|a_k|^{−1} < ∞ when ρ + ε < 1, so the
  genus of the zero sequence is 0.
- Hadamard's factorization theorem (e.g. B. Ya. Levin, *Lectures on entire functions*, Lecture 4) gives
  f = z^m e^{Q} ∏(1 − z/a_k) with deg Q ≤ ρ < 1. Hence Q is constant.
- If f is not a polynomial it has infinitely many zeros (otherwise f = polynomial·e^{const}), so n(t) → ∞.

**1.2 (the function H).** For t > 0 put H(t) := t∫_t^∞ n(τ)τ^{−2} dτ = ∫_1^∞ n(tv) v^{−2} dv, and φ(u) := log H(e^u).
Assume n ≢ 0 (f is not a constant times e^{0}; if f has no zeros at all it is constant). Then:
- (H1) 0 < n(t) ≤ H(t) < ∞ for large t. H is continuous and nondecreasing. For every ε with ρ + ε < 1,
  H(t) ≤ C_ε t^{ρ+ε}/(1−ρ−ε) for t ≥ 1.
- (H2) φ is nondecreasing and 1-Lipschitz. At **every** u it has a right derivative φ′₊(u) = 1 − n(e^u)/H(e^u) ∈ [0,1),
  and φ(b) − φ(a) = ∫_a^b φ′₊ for a < b.
- (H3) For T > 0, Σ_{|a_k|>T} 1/|a_k| ≤ H(T)/T.

*Proof.*
- (H1): n(tv) ≥ n(t) for v ≥ 1 gives H ≥ n, and monotonicity of H in t is clear from the second formula. The bound follows from
  n(τ) ≤ C_ε τ^{ρ+ε} for τ ≥ 1.
- (H2): G(t) := ∫_t^∞ nτ^{−2}dτ is locally Lipschitz. Because n is right-continuous, G has right derivative G′₊(t) = −n(t)/t²
  at every t. Hence H = tG has H′₊(t) = G(t) − n(t)/t = (H(t) − n(t))/t and φ′₊(u) = e^uH′₊(e^u)/H(e^u) = 1 − n/H.
  φ is locally Lipschitz, so it is absolutely continuous, and its a.e. derivative equals φ′₊ wherever both exist. Hence
  φ(b) − φ(a) = ∫_a^b φ′₊, and 0 ≤ φ′₊ ≤ 1 gives the 1-Lipschitz property.
- (H3): By Stieltjes integration by parts, with n(R)/R → 0,
  Σ_{|a|>T} 1/|a| = ∫_{(T,∞)} τ^{−1}dn(τ) = −n(T)/T + ∫_T^∞ n(τ)τ^{−2}dτ ≤ H(T)/T. ∎

## 2. The argument on one circle

Fix s > 0 such that no zero of f lies on |z| = s. Let F = F_s : R → R be a continuous branch of θ ↦ arg f(se^{iθ}).
- F is real-analytic and F(θ + 2π) = F(θ) + 2πN(s), where N(s) = #zeros in |z| < s (argument principle).
- With z = se^{iθ}: F′(θ) = Re(z f′(z)/f(z)) = m + Σ_k Re(z/(z − a_k)), and the series converges uniformly with all derivatives.
- For measurable Ω ⊂ [0,2π) (a set of directions), {θ : arg f(se^{iθ}) ∈ Ω} = {θ : F(θ) ∈ Ω + 2πZ}.

**2.1 (one factor) [proved].** For a ≠ 0 with |a| ≠ s, Re(z/(z−a)) = ½ + (s² − |a|²)/(2|z − a|²). Consequently:
- if |a| < s: Re(z/(z−a)) = (1 + P_a)/2, with P_a(θ) = (1−q²)/(1 − 2q cos(θ − arg a) + q²) and q = |a|/s;
- if |a| > s: Re(z/(z−a)) = (1 − P̃_a)/2, with P̃_a the same Poisson kernel for q̃ = s/|a| and the point z/a.

The Poisson kernel P with parameter q ∈ [0,1):
- has mean 1 over the circle;
- satisfies (1−q)/(1+q) ≤ P ≤ (1+q)/(1−q);
- is unimodal, so V_circle(P/2) = (1+q)/(1−q) − (1−q)/(1+q) = 4q/(1−q²).

*Proof.* Re(1/(1−w)) = (1 − Re w)/|1−w|², and 1 − Re w = ½(|1−w|² + 1 − |w|²). Put w = a/z. ∎

Consequences, for K > 1, q ≤ 1/K and q̃ ≤ 1/K:
- (S1) |P_a − 1|/2 ≤ q/(1−q) ≤ 1/(K−1).
- (S2) |1 − P̃_a|/2 ≤ q̃/(1−q̃) ≤ (K/(K−1))·s/|a|.
- (S3) V(P_a/2) ≤ (4K²/(K²−1))q and V(P̃_a/2) ≤ (4K²/(K²−1))q̃.
- (S4) For every a ≠ 0 with |a| ≠ s, ∫_0^{2π} |Re(z/(z−a))| dθ ≤ 2π. Indeed (1 + P_a)/2 > 0 has integral 2π, and
  |1 − P̃_a|/2 ≤ (1 + P̃_a)/2.

**2.2 (decomposition).** Fix K ≥ 2. Split the nonzero zeros into three groups:
- near: 0 < |a| < s/K;
- mid: s/K ≤ |a| ≤ Ks;
- far: |a| > Ks.

Put N′ := m + #near (so N′ = n((s/K)−)), M := #mid and Φ := Σ_far s/|a|. Then
  F′ = N′ + E_near + E_mid + E_far,
  E_near := Σ_near (P_a − 1)/2,  E_mid := Σ_mid Re(z/(z−a)),  E_far := Σ_far (1 − P̃_a)/2.
By (S1)–(S4):
- ‖E_near‖_∞ ≤ #near/(K−1) ≤ N′/(K−1).
- ‖E_far‖_∞ ≤ KΦ/(K−1).
- V(E_near) + V(E_far) ≤ V₀ := (4K/(K²−1))·(N′ + KΦ).
- ‖E_mid‖_{L¹(dθ)} ≤ 2πM.

**2.3 (rational structure of E_mid) [proved].** On |z| = s we have z̄ = s²/z, hence conj(z/(z−a)) = s²/(s² − āz) and
E_mid(θ) = R(se^{iθ}), where R(z) := ½ Σ_mid [ z/(z−a) + s²/(s²−āz) ] = P(z)/D(z).
- D(z) = ∏_mid (z−a)(s²−āz) has degree 2M and no zeros on the circle. P has degree ≤ 2M.
- Hence for every c ∈ R, either E_mid ≡ c on the circle or #{θ ∈ [0,2π) : E_mid(θ) = c} ≤ 2M, the zeros of P − cD.
- d/dθ R(se^{iθ}) = iz(P′D − PD′)/D², and deg[z(P′D − PD′)] ≤ 4M. So either E_mid is constant or E_mid′ has ≤ 4M zeros
  in [0,2π).
- This is where the infinitely many near and far terms do no harm: the sets used below are defined by E_mid alone.

## 3. The per-circle density lemma

**Lemma 3.1 (counting with bounded variation) [proved].** Let J = [θ_a, θ_b] ⊂ R be such that F is C¹ on J with
F′ ≥ λ > 0. Then for every measurable Ω ⊂ [0,2π):
  |{θ ∈ J : F(θ) ∈ Ω + 2πZ}| ≥ |Ω|·( |J|/2π − 1/λ − V_J(1/F′) ).
If J = [θ_a, θ_a + 2π] is a full period and F′ ≥ λ > 0 on all of R, then
  |{θ ∈ [θ_a, θ_a+2π) : F(θ) ∈ Ω + 2πZ}| ≥ |Ω|·(1 − V_circle(1/F′)).
Moreover V_J(1/F′) ≤ V_J(F′)/λ².

*Proof.*
- Setup. Let y₀ = F(θ_a), y₁ = F(θ_b), g = F^{−1} : [y₀,y₁] → J and ω := g′ = 1/(F′∘g) ≤ 1/λ. By change of variables and
  Tonelli, |{θ ∈ J : F(θ) ∈ Ω + 2πZ}| = ∫_{y₀}^{y₁} 1_{Ω+2πZ} ω dy = ∫_Ω W(x)dx, with
  W(x) := Σ_{k : x+2πk ∈ [y₀,y₁]} ω(x+2πk). Total variation is invariant under the increasing homeomorphism g, so
  V_{[y₀,y₁]}(ω) = V_J(1/F′) =: V.
- Fix x and let y_1 < … < y_q be the points of (x + 2πZ) ∩ [y₀,y₁].
- If q = 0, then y₁ − y₀ < 2π, so |J| = ∫ω ≤ 2π/λ and the claimed bound is ≤ 0 ≤ W(x).
- If q ≥ 1, the intervals I₁ = [y₀, y_1] and I_j = [y_{j−1}, y_j] (2 ≤ j ≤ q) have length ≤ 2π and tile [y₀, y_q]. On I_j,
  ω ≤ ω(y_j) + V_{I_j}(ω). Hence ∫_{y₀}^{y_q} ω ≤ 2π Σ_j ω(y_j) + 2πV = 2πW(x) + 2πV. Also ∫_{y_q}^{y₁} ω ≤ 2π/λ. Adding,
  |J| ≤ 2πW(x) + 2πV + 2π/λ.
- Full period. ω extends to a 2πN-periodic function on R, because g(y + 2πN) = g(y) + 2π. The N points y_1 < … < y_N of
  x + 2πZ in [y₀, y₀ + 2πN) give intervals [y_j − 2π, y_j] that tile an interval of length 2πN, i.e. one period. Hence
  2π = ∫_{period} ω ≤ 2πW(x) + 2πV_circle(ω), with no boundary loss.
- The last claim: |1/u − 1/v| = |u − v|/(uv) ≤ |u−v|/λ². ∎

**Lemma 3.2 (per-circle lemma) [proved].** Let s > 0 with no zero of f on |z| = s, and let K ≥ 2. Let N′ ≥ 1, M and Φ be as
in 2.2, and put μ := M/N' and β := 1/(K−1) + KΦ/((K−1)N′). Let η ∈ (0,1) with η + β < 1, and put λ := (1−η−β)N′. Then for
every measurable Ω ⊂ R/2πZ,
  |{θ ∈ [0,2π) : arg f(se^{iθ}) ∈ Ω}| ≥ |Ω|·(1 − δ),
  δ := μ/η + 2μ/(1−η−β) + 12ημ/(1−η−β)² + V₀/λ²,  V₀ = (4K/(K²−1))(N′ + KΦ).
The bound is uniform in Ω; in particular it holds for arcs of every length α ∈ (0,2π].

*Proof.* Let B := {θ : |E_mid(θ)| > ηN′} (open) and G := circle \ B (closed).
1. *Size of B.* By Chebyshev and 2.2, |B| ≤ ‖E_mid‖₁/(ηN′) ≤ 2πM/(ηN′), so |B|/2π ≤ μ/η. If M = 0 then E_mid ≡ 0 and B = ∅.
2. *Speed on G.* On G, |F′ − N′| ≤ ‖E_near‖_∞ + ‖E_far‖_∞ + ηN′ ≤ (β + η)N′, so F′ ≥ λ > 0 there.
3. *Components of G.* If B = ∅, G is the whole circle.
   - Otherwise E_mid ≢ ±ηN′, so by 2.3 the set Z := {|E_mid| = ηN′} has at most 4M points.
   - Each nondegenerate component of G is a closed arc whose two (distinct) endpoints are boundary points of B, hence lie in Z.
     Distinct components have disjoint endpoint sets.
   - Hence the number p of nondegenerate components satisfies 2p ≤ 4M, i.e. p ≤ 2M. Degenerate components (points) have
     measure zero and are discarded.
4. *Variation of E_mid on G.* If E_mid is constant its variation is 0.
   - Otherwise E_mid′ has at most 4M zeros (2.3). They cut the p arcs of G into at most p + 4M ≤ 6M subarcs (at most 4M
     arcs if G is the whole circle) on which E_mid is monotone.
   - On each subarc |E_mid| ≤ ηN′, so the variation there is ≤ 2ηN′. Hence Σ_J V_J(E_mid) ≤ 12ηMN′.
5. *Variation of F′ on G.* By subadditivity, Σ_J V_J(F′) ≤ V(E_near) + V(E_far) + Σ_J V_J(E_mid) ≤ V₀ + 12ηMN′.
6. *Counting.* Apply Lemma 3.1 to each of the p arcs, or to the full period if G is the circle, and add (the arcs are disjoint):
   - |{θ ∈ G : F ∈ Ω+2πZ}| ≥ |Ω|( |G|/2π − p/λ − (V₀ + 12ηMN′)/λ² ).
   - Insert |G|/2π ≥ 1 − μ/η, p/λ ≤ 2M/λ = 2μ/(1−η−β) and 12ηMN′/λ² = 12ημ/(1−η−β)².
   - The full-circle case gives the even better bound |Ω|(1 − V₀/λ²). ∎

*Remarks.*
- (i) The bound is sharp in order for a single circle: if M zeros lie just inside the circle at angles where F ≡ x₀ (mod 2π),
  each makes F jump forward by ≈ π, and the directions in (x₀, x₀+π) lose a fraction ≈ μ/2 of their mass. Over many circles
  such alignments cannot persist; this is where a better rate would have to come from (§8).
- (ii) A two-sided Chebyshev cut combined with sup-norm bounds on G, as in the coordinator's step (3), loses the global spread
  2(η+β) of F′ on G. Optimizing η then gives only δ ≍ √μ. Here Lemma 3.1 charges only the *variation* of F′, which E_mid can
  produce only O(M) times (2.3). This removes the square root, and the near/far zeros enter only through V₀/λ² = O(1/(KN′)).

## 4. Theorem A: averaging over radii

**Parameters.** Fix K ≥ 2, μ₀ > 0 and η ∈ (0,1) with η + β₀ < 1, where β₀ := (2+μ₀)/(K−1). Put
- C₁ := 1/η + 2/(1−η−β₀) + 12η/(1−η−β₀)²,
- C₂ := 4K(2+μ₀)/((K²−1)(1−η−β₀)²),
- ℓ₀ := log(1+μ₀),
- C₃ := max(C₁μ₀/ℓ₀, 1/ℓ₀),
- C_A := C₃(2 log K + 1) + 1.

**Theorem A [proved — audit pending].** Let f be a non-constant entire function of order ρ < 1. For every ε > 0 there are
arbitrarily large r such that for every measurable Ω ⊂ R/2πZ
  Area{z ∈ rD : f(z) ≠ 0, arg f(z) ∈ Ω} ≥ (1 − C_Aρ − ε)·|Ω|·r²/2.        (A)
Applying (A) also to the complement Ω^c, at the same r every sector S of opening α satisfies
  (1 − C_Aρ − ε)·α/2π ≤ A(r,S,f) ≤ α/2π + (C_Aρ + ε)(1 − α/2π).

*Proof.* Write X(s) := inf_{|Ω|>0} |{θ : arg f(se^{iθ}) ∈ Ω}|/|Ω| ∈ [0, ∞]. The circles through zeros form a null set of
radii. By polar coordinates,
  Area{z ∈ rD : arg f ∈ Ω} = ∫_0^r |{θ : arg f(se^{iθ}) ∈ Ω}| s ds ≥ |Ω|·(r²/2)·(1 − D(r)),
  D(r) := (2/r²)∫_0^r (1 − min{1, X(s)}) s ds.                                                           (4.1)
So it suffices to find arbitrarily large r with D(r) ≤ C_Aρ + ε.

*Step 0 (polynomials).* If f is a polynomial of degree d ≥ 1, apply Lemma 3.2 with K = K(s) := s/(2 max|a_k|) (any K ≥ 2 if f =
cz^d). For large s: N′ = d, M = 0, Φ = 0, β = 1/(K−1) and δ = V₀/λ² ≤ 4K d/((K²−1)(1−η−β)²d²) → 0. Hence X(s) → 1 and
D(r) → 0. From now on f is transcendental, so n(t) → ∞.

*Step 1 (per-circle bound in terms of one quantity).* Let s be such that no zero lies on |z| = s and s/K is a continuity
point of n. These conditions exclude a countable set. Assume N′(s) = n(s/K) ≥ 1, which holds for s ≥ s₁. Put
  ℓ(s) := log( H(Ks)/N′(s) ) ≥ 0.
- n(Ks) = N′ + M ≤ H(Ks) gives μ(s) ≤ e^{ℓ(s)} − 1.
- (H3) gives Φ(s) ≤ H(Ks)/K, so KΦ/N′ ≤ e^{ℓ(s)}.
- *If ℓ(s) ≤ ℓ₀:* μ ≤ μ₀ and β(s) ≤ (1 + e^{ℓ₀})/(K−1) = β₀. Since δ in Lemma 3.2 is increasing in β, the lemma gives
  1 − X(s) ≤ C₁μ + V₀/((1−η−β₀)²N′²) ≤ C₁(e^{ℓ}−1) + C₂/N′. By convexity, e^ℓ − 1 ≤ (μ₀/ℓ₀)ℓ on [0,ℓ₀]. Hence
  1 − X(s) ≤ C₃ℓ(s) + C₂/N′(s).
- *If ℓ(s) > ℓ₀:* 1 − min{1, X(s)} ≤ 1 < ℓ(s)/ℓ₀ ≤ C₃ℓ(s).
- In all cases: 1 − min{1, X(s)} ≤ min{1, C₃ℓ(s)} + min{1, C₂/N′(s)}.                                     (4.2)

*Step 2 (splitting ℓ).* Let w = log s and c = log K. Then N′(s) = n(e^{w−c}), and by (H2),
  ℓ(s) = [φ(w+c) − φ(w−c)] + ψ(w−c),  ψ(u) := log(H(e^u)/n(e^u)) = −log(1 − φ′₊(u)).
Hence, using min{1, a+b} ≤ a + min{1,b} for a, b ≥ 0,
  min{1, C₃ℓ(s)} ≤ h(w) := C₃[φ(w+c) − φ(w−c)] + (C₃+1)·φ′₊(w−c).                                         (4.3)
The bound min{1, C₃ψ} ≤ (C₃+1)φ′₊ holds as follows; put x = φ′₊ ∈ [0,1).
- If x ≤ 1/(C₃+1): −log(1−x) ≤ x/(1−x) ≤ x(C₃+1)/C₃.
- If x > 1/(C₃+1): min{1, ·} ≤ 1 < (C₃+1)x.

*Step 3 (the r-weighted average).* By (4.1)–(4.3), D(r) ≤ Ĥ(log r) + ε₁(r), where
- Ĥ(V) := ∫_0^∞ h(V−u)·2e^{−2u} du (substitute s = re^{−u});
- ε₁(r) := (2/r²)∫_0^r min{1, C₂/N′(s)} s ds, with the convention min{1, C₂/N′} = 1 for s < s₁.
Since N′(s) → ∞, ε₁(r) → 0 as r → ∞.

*Step 4 (averaging over log r).* Let 0 ≤ V₁ < V₂ and u ≥ 0.
- φ is nondecreasing, so for a < b, ∫_a^b [φ(x+c) − φ(x−c)]dx = ∫_{b−c}^{b+c}φ − ∫_{a−c}^{a+c}φ ≤ 2c[φ(b+c) − φ(a−c)].
- φ is 1-Lipschitz, so φ(V₁) − φ(V₁−u−c) ≤ u + c.
- Hence ∫_{V₁}^{V₂} [φ(V−u+c) − φ(V−u−c)] dV ≤ 2c[φ(V₂+c) − φ(V₁) + u + c].
- Similarly ∫_{V₁}^{V₂} φ′₊(V−u−c) dV = φ(V₂−u−c) − φ(V₁−u−c) ≤ φ(V₂) − φ(V₁) + u + c.
- Integrate against 2e^{−2u}du, using ∫2e^{−2u}du = 1 and ∫2ue^{−2u}du = 1/2:
  ∫_{V₁}^{V₂} Ĥ(V) dV ≤ (2cC₃ + C₃ + 1)·[φ(V₂+c) − φ(V₁) + c + 1/2] = C_A·[φ(V₂+c) − φ(V₁) + c + 1/2].   (4.4)

*Step 5 (order).* Fix ρ′ ∈ (ρ,1) and τ ∈ (0,1).
- By (H1), φ(V) ≤ ρ′V for V ≥ V*.
- Take V₁ = τV₂, so φ(V₁) ≥ φ(0). By (4.4) the mean of Ĥ over [τV₂, V₂] is at most
  C_A[ρ′(V₂+c) − φ(0) + c + 1/2]/((1−τ)V₂), which tends to C_Aρ′/(1−τ) as V₂ → ∞.
- So for every ε′ > 0 and all large V₂ there is V ∈ [τV₂, V₂] with Ĥ(V) ≤ C_Aρ′/(1−τ) + ε′. For r = e^V ≥ e^{τV₂} this
  gives D(r) ≤ C_Aρ′/(1−τ) + ε′ + ε₁(r).
- Choosing ρ′ − ρ, τ and ε′ small and V₂ large yields arbitrarily large r with D(r) ≤ C_Aρ + ε. Plug this into (4.1).
- The upper bound for A(r,S,f) follows by applying (A) to the complementary arc of directions. ∎

*Remarks.*
- The radius r depends only on f (through n), never on Ω. Only the upper order is used: φ(V) ≤ ρ′V for large V.
- The analysis per circle (Lemma 3.2) is deterministic and uniform in Ω. The order of f enters only through Step 5: the
  log-average of φ′ is ≤ ρ.
- The log K in C_A comes from the mid window [s/K, Ks] of log-length 2 log K. K is an absolute constant.

## 5. Constants and corollaries

**5.1 (numerical value of C_A) [proved; the arithmetic is checked by `code_A/constants.py`].**
- Choose K = 9, μ₀ = 1/15 and η = 0.14. Then β₀ = 31/120 ≈ 0.2583, 1 − η − β₀ ≈ 0.6017, C₁ ≈ 15.108,
  ℓ₀ = log(16/15) ≈ 0.06454, C₁μ₀/ℓ₀ ≈ 15.606 > 1/ℓ₀ ≈ 15.495, so C₃ ≈ 15.606 and C₂ ≈ 2.57.
- Hence **C_A = C₃(2 log 9 + 1) + 1 ≈ 85.19 < 86**. A Nelder–Mead search over (K, μ₀, η) gives the minimum ≈ 85.13 at
  K ≈ 9.09, μ₀ ≈ 0.066, η ≈ 0.138.

**Corollary 5.1 (the NS04 conjecture) [proved — audit pending].** For every ρ ∈ (0,1), κ*(ρ) ≥ 1 − 86ρ. In particular
κ*(ρ) → 1 as ρ → 0+. Proof: given f of order ρ, any κ < 1 − 86ρ is admissible by Theorem A with Ω = the arc of a sector.

**Corollary 5.2 (order zero, multiplicative) [proved — audit pending].** If f has order 0 then for every ε > 0 there are
arbitrarily large r with (1−ε)α/2π ≤ A(r,S,f) ≤ α/2π + ε for every sector S. The lower bound is multiplicative, which
strengthens the lower half of NS04 Theorem 1.2 for small α. In fact the bound holds for every measurable set of directions.

**Corollary 5.3 (explicit κ(ρ) in NS Theorem 1.1 for small ρ).** For ρ < 1/86 the constant κ(ρ) = 1 − 86ρ is admissible.

## 6. Variant with one explicit radius (forward peak) — the coordinator's route made rigorous

**Lemma 6.1 (forward peak) [proved].** Let ρ₁ ∈ (ρ,1) and U ∈ R. Let u₀ be a maximum point of ψ₁(u) := φ(u) − ρ₁u on
[U, ∞). It exists because ψ₁ is continuous and ψ₁ → −∞ by (H1). Then:
- (P1) n(e^{u₀}) ≥ (1−ρ₁)H(e^{u₀}), because (ψ₁)′₊(u₀) ≤ 0 and (H2) gives φ′₊(u₀) ≤ ρ₁;
- (P2) H(e^u) ≤ e^{ρ₁(u−u₀)}H(e^{u₀}) for all u ≥ u₀.

**Corollary 6.2 [proved — audit pending].** Let t₀ = e^{u₀}, T > 1 and r := KTt₀. For s ∈ (Kt₀, r):
- N′(s) ≥ n(t₀) ≥ (1−ρ₁)H(t₀);
- H(Ks) ≤ (K²T)^{ρ₁}H(t₀);
- hence ℓ(s) ≤ ℓ* := log[(K²T)^{ρ₁}/(1−ρ₁)].

If ℓ* ≤ ℓ₀, Lemma 3.2 gives 1 − X(s) ≤ C₁(e^{ℓ*} − 1) + C₂/N′(s) on the whole annulus Kt₀ < s < r. Discarding the inner disc
of radius r/T:
  A(r,S,f) ≥ (1 − T^{−2})(1 − C₁(e^{ℓ*}−1) − o(1))·α/2π   (U → ∞).
With T = ρ^{−1/2} this gives 1 − κ*(ρ) ≤ (C₁/2 + o(1))·ρ log(1/ρ). It is weaker than Theorem A: a single good window must
pay T^{−2} for the inner disc and ρ log T for its length. It is an independent cross-check of Lemma 3.2's use. The
coordinator's averaging window can be replaced by this one-line peak argument.

## 7. Theorem B: κ*(ρ) < 1 for every ρ ∈ (0,1) (Fryntov-type example)

**Construction.** Let ρ ∈ (0,1), T > 3, m_k := ⌊T^{kρ}⌋ (k ≥ 1), P(z) := ∏_{k≥1}(1 − z/T^k)^{m_k} and f := 1 + P.
- n_P(t) ≤ Σ_{T^k≤t} T^{kρ} ≤ t^ρ/(1−T^{−ρ}), and n_P(T^k) ≥ m_k ≥ T^{kρ} − 1. So the zeros have convergence exponent ρ.
- Σ m_kT^{−k} < ∞, so P is a canonical product of genus 0. Its order equals the convergence exponent ρ (Borel; e.g. Levin,
  *Lectures*, Lecture 4).
- Since M(r,P) → ∞ and |M(r,f) − M(r,P)| ≤ 1, f has order exactly ρ.

Put
  Γ(T,ρ) := Σ_{i≥1} T^{−iρ}(i log T + log 2) + 2Σ_{i≥1} T^{−i(1−ρ)} < ∞.

**Lemma 7.1 [proved].** Let 0 < ϱ ≤ 1/2 with log ϱ < −Γ(T,ρ), and let D_k := {|z − T^k| < ϱT^k}. Then
sup_{D_k}|P| → 0 as k → ∞.

*Proof.* Let z ∈ D_k. Then |z| < (3/2)T^k and |1 − z/T^k| < ϱ.
- For j < k: |1 − z/T^j| ≤ 1 + (3/2)T^{k−j} ≤ 2T^{k−j}, because T^{k−j} ≥ T > 2.
- For j > k: |1 − z/T^j| ≤ exp(2T^{k−j}).
- With (T^{kρ} − 1) ≤ m_k and m_j ≤ T^{jρ}:
  log|P(z)| ≤ m_k log ϱ + Σ_{j<k} T^{jρ}((k−j) log T + log 2) + 2Σ_{j>k} T^{jρ}T^{k−j} ≤ T^{kρ}(log ϱ + Γ) − log ϱ.
- The right side tends to −∞ as k → ∞. ∎

**Theorem B [proved — audit pending].** For every ρ ∈ (0,1),
  1 − κ*(ρ) ≥ c₀(ρ) := sup{ ϱ²/((1+ϱ)²T²) : T > 3, 0 < ϱ ≤ 1/2, log ϱ < −Γ(T,ρ) } > 0.
For 0 < ρ ≤ 1/2, the choice T = e^{1/ρ} gives
  **1 − κ*(ρ) ≥ exp(−3.85/ρ − 3.5)**,
and numerically log c₀(ρ) = −(3.84 + o(1))/ρ (`code_A/constants.py`: ρ·log c₀ = −3.913 at ρ = 0.1 and −3.846 at ρ = 0.01).

*Proof.*
- Fix α ∈ (0,π) and S_α := {|arg w| < α/2}. The disc {|w − 1| < sin(α/2)} lies in S_α, so f^{−1}S_α ⊃ {|P| < sin(α/2)}.
- By Lemma 7.1 there is k₀ with D_k ⊂ {|P| < sin(α/2)} for k ≥ k₀. The discs D_k are pairwise disjoint and
  D_k ⊂ {|z| < (1+ϱ)T^k}, because (3/2)T^k < (1/2)T^{k+1}.
- For r ≥ (1+ϱ)T^{k₀}, let k ≥ k₀ be maximal with (1+ϱ)T^k ≤ r. Then D_k ⊂ rD and r < (1+ϱ)T^{k+1}, so
  A(r,S_α,f) ≥ ϱ²T^{2k}/r² > c := ϱ²/((1+ϱ)²T²).
- The open sector S′_α := {α/2 < arg w < 2π − α/2}, of opening 2π − α, is disjoint from S_α. Hence A(r,S′_α,f) < 1 − c for
  all large r.
- So if κ is admissible for f, then κ(1 − α/2π) ≤ 1 − c. Letting α → 0 gives κ ≤ 1 − c.
- Explicit bound. For ρ ≤ 1/2 and T = e^{1/ρ} we have T^{−ρ} = e^{−1} and T^{−(1−ρ)} ≤ e^{−1}. Hence
  Γ ≤ (1/ρ)e^{−1}/(1−e^{−1})² + log 2·e^{−1}/(1−e^{−1}) + 2e^{−1}/(1−e^{−1}) ≤ 0.92068/ρ + 1.5674.
- Also Γ ≥ 1.84 > log 2, so we may let ϱ ↑ e^{−Γ}. This gives c₀ ≥ e^{−2Γ−2/ρ}/(1+e^{−1.84})² ≥ exp(−3.8414/ρ − 3.43). ∎

*Remarks.*
- NS04 use Fryntov's function (ρ ≤ 1/2) only to refute the liminf version. Combining it with the **complementary** sector shows
  that κ*(ρ) = 1 fails for every ρ ∈ (0,1). Hence the conjecture "κ*(ρ) → 1" is the correct form, and κ*(ρ) < 1 for each ρ > 0.
- The deficiency in this example is exponentially small. The discs D_k are macroscopic only if m_k ≳ n_P(T^{k−1})/ρ, so the
  "flat" discs sit at log-scales spaced ≍ 1/ρ apart. The best radius r lies just below the next disc, where the flat area is
  a fraction ≍ T^{−2} = e^{−2/ρ}.
