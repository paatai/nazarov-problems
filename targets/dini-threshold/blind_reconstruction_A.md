Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `dini-threshold`, problem N180

Level 1: only the hypotheses and the claimed conclusions of `blind_statements_A.md` were given. All proofs below are my own.
Times are Pacific (PT), Mon Dec 21, 2026.

## 0. Verdict table

| Claim | Verdict | Reason (one line) |
|---|---|---|
| P1 (Dini ⇒ C¹, quantitative and local forms) | **VALID** | complete proof in §3: L² Campanato iteration, with a mean-oscillation decay for the frozen homogeneous equation that is uniform in A |
| P2 (Hölder endpoint) | **VALID** | §4: the same iteration with θ ∈ (α, 1) |
| P3 (commuting case) | **VALID** | §5: ‖E(A≥δ)y‖ is nonincreasing and ‖E(A≤−δ)y‖ nondecreasing in time; gives the bound even with 1/h in place of 2/h |
| P4 (example (v) outside the Dini class) | **VALID** | §6: (a) is the local form of P1 against Theorem A(iv); (b) is computed from the formula for DG along the curve |
| P5 (square-function bound and its failure) | **VALID** | §7: (a) spectral theorem; (b) the limit ε → 0 exists and is computed exactly; it exceeds the claimed bound (factor 1/4 instead of 1/(4(1+γ))) |
| P6 (literature) | **VALID** (as stated, with two qualifications) | §9: nothing found for arbitrary A; but for A ≥ 0 the qualitative P1 and P2 follow from known parabolic theory (Muramatu–Tojima 2001, Acquistapace–Terreni 1985), and P2 (0 < α < 1) follows from the C^α multiplier theorem of Arendt–Batty–Bu by a routine localization |
| P7 (conditional reduction, optional) | **VALID** | §8: pointwise inequality by duality, absorbed through a convolution inequality on L¹ |

## 1. Reading record
Opened in the repository (all within the allowed list):
1. `targets/dini-threshold/blind_statements_A.md` (the brief);
2. `targets/ROLES.md`;
3. `problems/N180-bounded-decaying-solutions-of-ax-x-g-x-that-are/problem.tex`;
4. `paper/nonsmooth-decay/main.tex` (lines 1–410 and 505–1010; the proofs in Sections `s:B`, `s:C` were not read; labels were located by a search over the whole file).

Of the folders `targets/nonsmooth-decay/` and `paper/nonsmooth-decay/` I listed the file names only and opened nothing else there.
No forbidden file was opened, no forbidden folder was listed, and no git command was run. A listing of the top level of /tmp showed names of files left by other
work; none of them was opened. My own third-party copies are in /tmp/blindA_dini_lit. Literature opened: §9 (each source is named there, with what was read).

## 2. Conventions and imported results

**Conventions.** ⟨·,·⟩ is the inner product of ℍ, E(·) the spectral measure of A. I_r(t₀) := (t₀ − r, t₀ + r). For
f ∈ L²(I_r(t₀); ℍ) put

- f_{t₀,r} := ⨍_{I_r(t₀)} f, M(f; t₀, r) := (⨍_{I_r(t₀)} ‖f‖²)^{1/2},
- E(f; t₀, r) := inf_{c∈ℍ} (⨍_{I_r(t₀)} ‖f − c‖²)^{1/2} = (⨍_{I_r(t₀)} ‖f − f_{t₀,r}‖²)^{1/2} ≤ M(f; t₀, r).

Clearly E(f+g; ·) ≤ E(f; ·) + E(g; ·), and for 0 < κ ≤ 1, E(f; t₀, κr) ≤ κ^{−1/2} E(f; t₀, r), M(f; t₀, κr) ≤ κ^{−1/2} M(f; t₀, r).
Constants C, C_i depend only on the quantities indicated; none depends on A.

**(I1)** [paper, Lemma `lem:NZH1` and Lemma `lem:diffeq`] *Let A be bounded self-adjoint, let G satisfy (C¹_γ) with γ < 1, and let
x ∈ L^∞((0,∞);ℍ) be a weak L²_loc solution. Then x has a continuous representative, which belongs to H¹((δ,∞);ℍ) for every δ > 0,
and ‖x(t)‖ → 0 exponentially. With y := x′ and P(t) := DG(x(t)): P is continuous in operator norm on (0,∞), ‖P(t)‖ ≤ γ, Ay coincides
a.e. with the continuous function −x + G(x), Ay ∈ H¹_loc, (Ay)′ = −y + Py a.e., and ‖Ay‖ ≤ (1+γ)‖x‖_{L^∞}.*
Hypotheses: exactly those of P1–P4 and P7. By continuity ‖x(t)‖ ≤ ‖x‖_{L^∞} for every t > 0.

**(I2)** [paper, Lemma `lem:frozen`] *If ‖P₀‖ ≤ γ < 1, then iωA + I − P₀ is invertible for every ω ∈ ℝ, and m(ω) := (iωA + I − P₀)^{−1}
satisfies ‖m(ω)‖ ≤ (1−γ)^{−1}; T_{A,P₀} := T_m maps real functions to real functions.* (Direct check of the bound:
Re⟨(iωA + I − P₀)v, v⟩ ≥ (1−γ)‖v‖², and the same holds for the adjoint.) Consequence used below:

> (2.1) If F ∈ L²(ℝ;ℍ), then v := T_{A,P₀}F satisfies v ∈ L²(ℝ;ℍ), ‖v‖_{L²} ≤ (1−γ)^{−1}‖F‖_{L²}, Av ∈ H¹(ℝ;ℍ) and
> (Av)′ + (I − P₀)v = F.

Indeed v̂ = mF̂, and iωA v̂ = F̂ − (I − P₀)v̂ ∈ L².

**(I3)** [paper, Theorem `thm:A`, Section `s:A`, Lemma `lem:jet`, Corollary `cor:C1`] used only for P4 and quoted there.

**(I4)** [paper, proof of Lemma `lem:frozenLp`] used only for P7: *T_{A,P₀} has a kernel K: ℝ∖{0} → 𝓛(ℍ_ℂ), continuous in operator norm,
with ‖K(t)‖ ≤ C_γ/|t|, and T_{A,P₀}u(t) = ∫K(t−s)u(s) ds for a.e. t ∉ supp u, for bounded compactly supported u ∈ L².*

**Lemma 0 (energy identity on an interval).** *Let J be an open interval, f ∈ L²_loc(J;ℍ), Af ∈ H¹_loc(J;ℍ). Then ⟨Af, f⟩ ∈ W^{1,1}_loc(J) and
⟨Af, f⟩′ = 2⟨(Af)′, f⟩.*
Proof. Mollify: f_ε := f∗η_ε is smooth on J′ ⋐ J for small ε, Af_ε = (Af)∗η_ε, (Af_ε)′ = ((Af)′)∗η_ε. As A is self-adjoint,
⟨Af_ε, f_ε⟩′ = 2⟨(Af_ε)′, f_ε⟩. On J′, f_ε → f and (Af_ε)′ → (Af)′ in L², so ⟨Af_ε, f_ε⟩ → ⟨Af, f⟩ and the derivatives converge to
2⟨(Af)′, f⟩ in L¹(J′). ∎

## 3. P1

### 3.1 The frozen homogeneous equation: decay of the mean oscillation, uniformly in A

**Lemma 1.** *Let γ < 1, let A be any bounded self-adjoint operator, ‖P₀‖ ≤ γ, r > 0, and let z ∈ L²(I_r(t₀);ℍ) with Az ∈ H¹(I_r(t₀);ℍ) and
(Az)′ = −(I − P₀)z a.e. on I_r(t₀).*

*(i) For 0 < ρ < σ ≤ r: z ∈ H¹(I_ρ(t₀)), ‖z′‖_{L²(I_ρ)} ≤ C_γ (σ−ρ)^{−1} ‖z‖_{L²(I_σ)} with C_γ := 4(1+γ)/(1−γ); moreover Az′ ∈ H¹(I_ρ) and
(Az′)′ = −(I − P₀)z′ on I_ρ. (So the statement applies to z′ as well.)*

*(ii) E(z; t₀, κr) ≤ C_* κ E(z; t₀, r) for 0 < κ ≤ 1/4, where C_* depends only on γ.*

*Proof.* z̃(s) := z(t₀ + rs) solves the equation on I_1(0) with A/r in place of A. The assertions are invariant under this scaling and the
constants do not depend on A, so let t₀ = 0, r = 1, and write I_ρ = I_ρ(0).

(i) Let ρ′ := (ρ+σ)/2, χ ∈ C_c^∞(I_{ρ′}), 0 ≤ χ ≤ 1, χ = 1 on I_ρ, |χ′| ≤ 4/(σ−ρ). For 0 < τ < (σ−ρ)/2 let
ζ(t) := τ^{−1}(z(t+τ) − z(t)), t ∈ I_{ρ′}. Then
Aζ(t) = τ^{−1}∫_t^{t+τ}(Az)′ = −(I − P₀) τ^{−1}∫_t^{t+τ} z, so Aζ ∈ H¹(I_{ρ′}), (Aζ)′ = −(I − P₀)ζ, and by Minkowski's inequality
‖Aζ‖_{L²(I_{ρ′})} ≤ (1+γ)‖z‖_{L²(I_σ)}. By Lemma 0,
0 = ∫(χ²⟨Aζ,ζ⟩)′ = 2∫χχ′⟨Aζ,ζ⟩ + 2∫χ²⟨(Aζ)′,ζ⟩, hence

(1−γ)∫χ²‖ζ‖² ≤ ∫χ²⟨(I−P₀)ζ,ζ⟩ = ∫χχ′⟨Aζ,ζ⟩ ≤ ‖χζ‖_{L²} · (4/(σ−ρ)) (1+γ)‖z‖_{L²(I_σ)}.

So ‖ζ‖_{L²(I_ρ)} ≤ C_γ(σ−ρ)^{−1}‖z‖_{L²(I_σ)} for all small τ; therefore z ∈ H¹(I_ρ) and z′ has the same bound. Finally
Az′ = (Az)′ = −(I−P₀)z ∈ H¹(I_ρ), and differentiating, (Az′)′ = −(I−P₀)z′.

(ii) *Interpolation.* If 1/2 ≤ ρ ≤ 1, f ∈ H²(I_ρ), c ∈ ℍ and 0 < η ≤ 1, then

(3.1) ‖f′‖_{L²(I_ρ)} ≤ 2η‖f″‖_{L²(I_ρ)} + 30η^{−1}‖f − c‖_{L²(I_ρ)}.

To see this, let J′ be an interval of length ℓ, u ∈ J′, s in its left third and t in its right third. From
(t−s)f′(u) = f(t) − f(s) − ∫_s^t (f′(q) − f′(u))dq and t − s ≥ ℓ/3 we get
‖f′(u)‖ ≤ (3/ℓ)(‖f(t)−c‖ + ‖f(s)−c‖) + ∫_{J′}‖f″‖. Averaging over s and t gives ‖f′(u)‖ ≤ 9ℓ^{−2}∫_{J′}‖f−c‖ + ∫_{J′}‖f″‖, so
‖f′‖_{L²(J′)} ≤ 9ℓ^{−1}‖f−c‖_{L²(J′)} + ℓ‖f″‖_{L²(J′)}, and ‖f′‖²_{L²(J′)} ≤ 162ℓ^{−2}‖f−c‖² + 2ℓ²‖f″‖². Divide I_ρ into n := ⌈2ρ/η⌉ equal
intervals; their length ℓ = 2ρ/n satisfies η/2 ≤ ℓ ≤ η. Summing the last inequality over them gives (3.1).

*Absorption.* Let N := min_c‖z − c‖_{L²(I_1)}, attained at c, and h(ρ) := ‖z′‖_{L²(I_ρ)}, which is finite for ρ < 1 by (i). Let
1/2 ≤ ρ < σ ≤ 3/4. By (i) for z′, ‖z″‖_{L²(I_ρ)} ≤ C_γ(σ−ρ)^{−1}h(σ). Insert η := (σ−ρ)/(4C_γ) ≤ 1 in (3.1), with f = z:

h(ρ) ≤ ½h(σ) + C(σ−ρ)^{−1}N, C := 120C_γ.

Apply this with ρ_i := ¾ − ¼(¾)^i, i ≥ 0 (ρ_0 = ½, ρ_i ↑ ¾, ρ_{i+1} − ρ_i = (¾)^i/16) and iterate:
h(½) ≤ 2^{−n}h(ρ_n) + 16CN Σ_{i<n} 2^{−i}(4/3)^i ≤ 2^{−n}h(¾) + 48CN. Let n → ∞: ‖z′‖_{L²(I_{1/2})} ≤ 48CN.

*Conclusion.* By (i) for z′, ‖z″‖_{L²(I_{1/4})} ≤ 4C_γ‖z′‖_{L²(I_{1/2})}. On an interval J′ of length ½,
sup‖u‖ ≤ |J′|^{−1/2}‖u‖_{L²(J′)} + |J′|^{1/2}‖u′‖_{L²(J′)}; with u = z′ this gives sup_{I_{1/4}}‖z′‖ ≤ C′N, C′ = C′(γ). For κ ≤ 1/4 and |t| < κ,
‖z(t) − z(0)‖ ≤ κC′N, so E(z; 0, κ) ≤ C′κN = √2 C′κ E(z; 0, 1). ∎

(The point is that the right side of (ii) contains the mean oscillation of z and not its size, although constants do not solve the
equation. The interpolation step gives this without any information on the size of A.)

### 3.2 One step

**Lemma 2.** *Let ‖P₀‖ ≤ γ < 1, y ∈ L²(I_r(t₀);ℍ), Ay ∈ H¹(I_r(t₀);ℍ), (Ay)′ = −y + P(t)y a.e. on I_r(t₀), where P is measurable and
‖P(t) − P₀‖ ≤ ϖ on I_r(t₀). There is C₀ = C₀(γ) with*

E(y; t₀, κr) ≤ C₀κ E(y; t₀, r) + C₀κ^{−1/2} ϖ M(y; t₀, r)  (0 < κ ≤ 1/4).

*Proof.* Let F := 1_{I_r(t₀)}(P − P₀)y ∈ L²(ℝ;ℍ), v := T_{A,P₀}F. By (2.1), ‖v‖_{L²(ℝ)} ≤ (1−γ)^{−1}ϖ‖y‖_{L²(I_r)}, so
M(v; t₀, r) ≤ (1−γ)^{−1}ϖM(y; t₀, r). On I_r(t₀), z := y − v is in L², Az ∈ H¹ and
(Az)′ = −(I−P₀)y + (P−P₀)y − F + (I−P₀)v = −(I−P₀)z. By Lemma 1(ii),
E(y; t₀, κr) ≤ E(z; t₀, κr) + M(v; t₀, κr) ≤ C_*κ(E(y; t₀, r) + M(v; t₀, r)) + κ^{−1/2}M(v; t₀, r). ∎

### 3.3 Iteration

**Lemma 3.** *Let θ ∈ (0,1). There are κ ∈ (0, 1/4], ε₁ > 0 and C₁ < ∞, depending only on γ and θ, with the following property. Let y, P be as in
Lemma 2 on I_r(t₀), with P₀ := P(t₀), ‖P₀‖ ≤ γ, and let ϖ_k ≥ 0 satisfy ‖P(t) − P(t₀)‖ ≤ ϖ_k for |t − t₀| < κ^k r, k ≥ 0. Put E_k := E(y; t₀, κ^k r),
M_k := M(y; t₀, κ^k r), c_k := y_{t₀,κ^k r}, 𝓜_n := max_{k≤n}M_k. Then for all n ≥ 0*

(3.2) E_n ≤ κ^{nθ}E_0 + C₁𝓜_n Σ_{j<n} κ^{(n−1−j)θ}ϖ_j,

(3.3) Σ_{k≥n}E_k ≤ C₁(E_n + sup_k M_k · Σ_{k≥n}ϖ_k), ‖c_{k+1} − c_k‖ ≤ κ^{−1/2}E_k,

*and if Σ_{k≥0}ϖ_k ≤ ε₁, then sup_k M_k ≤ C₁M_0.*

*Proof.* Choose κ ∈ (0, 1/4] with C₀κ^{1−θ} ≤ 1 and put C₃ := C₀κ^{−1/2}. Lemma 2 at the radius κ^k r gives

(3.4) E_{k+1} ≤ κ^θE_k + C₃ϖ_kM_k.

Iterating gives (3.2). Summing (3.4) over n ≤ k < n′ gives (1−κ^θ)Σ_{k=n}^{n′}E_k ≤ E_n + C₃𝓜_{n′}Σ_{n≤k<n′}ϖ_k, which gives the first part of (3.3).
Next ‖c_{k+1} − c_k‖ = ‖⨍_{I_{κ^{k+1}r}(t₀)}(y − c_k)‖ ≤ κ^{−1/2}E_k. Hence for k ≤ n

M_k ≤ ‖c_k‖ + E_k ≤ ‖c_0‖ + κ^{−1/2}Σ_{j≤k}E_j ≤ M_0 + κ^{−1/2}(1−κ^θ)^{−1}(M_0 + C₃𝓜_n Σ_jϖ_j).

If Σϖ_j ≤ ε₁ with κ^{−1/2}(1−κ^θ)^{−1}C₃ε₁ = ½, then 𝓜_n ≤ 2(1 + κ^{−1/2}(1−κ^θ)^{−1})M_0 for every n (𝓜_n is finite). ∎

### 3.4 Qualitative statement, local form

**Theorem (P1, local form).** *Assume (C¹_γ), γ < 1, let x be a bounded weak solution (continuous representative), J an open interval with closure in
(0,∞), ω a Dini modulus and ‖DG(x(t)) − DG(x(s))‖ ≤ ω(‖x(t) − x(s)‖) for s, t ∈ J. Then x ∈ C¹(J;ℍ).*

*Proof.* Let y = x′ and P be as in (I1), Y := ‖y‖_{L²(J)} < ∞ (closure of J in (0,∞) and (I1)). If Y = 0 there is nothing to prove. For s,t ∈ J,
‖x(t) − x(s)‖ ≤ Y|t−s|^{1/2}, so ‖P(t) − P(s)‖ ≤ ω(Y|t−s|^{1/2}). Take θ = ½ and κ, ε₁, C₁ from Lemma 3. With
ϖ_k := ω(Y(κ^k r)^{1/2}), monotonicity of ω gives

(3.5) Σ_{k≥0}ϖ_k ≤ (log 1/κ)^{−1}∫_0^{r/κ}ω(Yρ^{1/2}) dρ/ρ = 2(log 1/κ)^{−1}∫_0^{Y(r/κ)^{1/2}}ω(u) du/u,

which tends to 0 as r → 0. Fix r₁ such that the right side is ≤ ε₁ for r = r₁. Let [a′,b′] ⊂ J be compact and r := min{r₁, dist([a′,b′],∂J)}. Apply Lemma 3 at every t₀ ∈ [a′,b′]. Here M_0 ≤ (2r)^{−1/2}Y and sup_kM_k ≤ C₁(2r)^{−1/2}Y, uniformly in t₀. By (3.2) and (3.3),
Σ_{k≥n}E_k ≤ C(κ^{nθ} + Σ_{j<n}κ^{(n−1−j)θ}ϖ_j + Σ_{k≥n}ϖ_k) with C independent of t₀ and n, and this tends to 0 as n → ∞ (ϖ_j is summable and does not
depend on t₀). So the averages c_n(t₀) = ⨍_{I_{κ^n r}(t₀)}y converge uniformly for t₀ ∈ [a′,b′]. Each c_n(·) is continuous, since y is integrable on bounded
subintervals of J, so the limit ỹ is continuous; and ỹ = y a.e. by the Lebesgue differentiation theorem for Bochner integrals. Hence x(t) − x(s) = ∫_s^t ỹ on [a′,b′] and x ∈ C¹ there. ∎

**Global statement.** Under (Dini), with R := ‖x‖_{L^∞} we have ‖x(t)‖ ≤ R for all t, so the hypothesis of the local form holds with ω = ω_R on every bounded
open interval J with closure in (0,∞). Hence x ∈ C¹((0,∞);ℍ).

### 3.5 Quantitative statement

Let [a,b] ⊂ (0,∞), θ ∈ (0,1), J := (a/2, b + a/2), L := max_{J̄}‖y‖ (finite, since now y = x′ is continuous on (0,∞)), R := ‖x‖_{L^∞}. If L = 0 there is
nothing to prove. For s,t ∈ J: ‖x(t) − x(s)‖ ≤ L|t−s|, so ‖P(t) − P(s)‖ ≤ ω_R(L|t−s|). Let κ, C₁ be as in Lemma 3 for this θ and put

ρ_* := 2 min{κ², (a/(2κ))²}.

Let s,t ∈ [a,b], 0 < δ := |t−s| ≤ ρ_*/2, and r := κδ^{1/2}. Then r ≤ a/2, so I_r(s), I_r(t) ⊂ J, and r ≥ δ. For t₀ ∈ {s,t} use Lemma 3 with
ϖ_k := ω_R(Lκ^k r). All M_k ≤ L, so the smallness of the sum of the ϖ_k is not needed. By monotonicity

𝒮 := Σ_{k≥0}ϖ_k = Σ_{k≥0}ω_R(Lκ^{k+1}δ^{1/2}) ≤ (log 1/κ)^{−1}∫_0^{Lδ^{1/2}}ω_R(u) du/u.

Let n ≥ 0 be the integer with κ^{n+1}r < δ ≤ κ^n r, and ρ := κ^n r. By (3.2), E_n ≤ L(κ^{nθ} + C₁𝒮), and by (3.3), since c_k(t₀) → y(t₀) (y is continuous),

‖y(t₀) − c_n(t₀)‖ ≤ κ^{−1/2}Σ_{k≥n}E_k ≤ C L(κ^{nθ} + 𝒮), C = C(γ,θ).

The interval I_ρ(s) ∩ I_ρ(t) has length 2ρ − δ ≥ ρ, half of the length of each of the two intervals, so
‖c_n(t) − c_n(s)‖ ≤ √2(E_n(t) + E_n(s)) ≤ CL(κ^{nθ} + 𝒮). Finally κ^n < δ/(κr) = κ^{−2}δ^{1/2}, so κ^{nθ} ≤ κ^{−2θ}δ^{θ/2}. Adding up,

‖x′(t) − x′(s)‖ ≤ C(γ,θ) L [ ∫_0^{L|t−s|^{1/2}} ω_R(u) du/u + |t−s|^{θ/2} ]  (s,t ∈ [a,b], |t−s| ≤ ρ_*/2).

This is the claim, with ρ_* depending only on γ, θ, a and C only on γ, θ, L (the dependence on ω_R and on ‖x′‖_{L²} allowed in the statement is not
needed once L is given). **P1 is VALID.**

*Remarks.* (1) No L^p theory with p ≠ 2 is used: only the L² bound ‖m‖ ≤ (1−γ)^{−1}, the energy identity, and the fact that x ∈ H¹_loc already makes P Dini
continuous in time. (2) The exponents ½ and θ/2 come from the choice r = κδ^{1/2}; the choice r = κδ^q, 0 < q < 1, gives the modulus
∫_0^{Lδ^q}ω_R(u)du/u + δ^{(1−q)θ} in the same way.

## 4. P2

Assume ‖DG(u) − DG(w)‖ ≤ C_R‖u−w‖^α for ‖u‖,‖w‖ ≤ R.

*Case 0 < α < 1.* ω_R(r) = C_Rr^α is a Dini modulus, so P1 applies: y = x′ is continuous. Let [a,b] ⊂ (0,∞), J and L as in 3.5, θ := (1+α)/2 ∈ (α,1),
κ, C₁ from Lemma 3, r := a/2. For t₀ ∈ [a,b] take ϖ_k := C_R(Lκ^k r)^α. Since M_k ≤ L, (3.2) gives

E_n ≤ κ^{nθ}L + C₁L C_R(Lr)^α Σ_{j<n}κ^{(n−1−j)θ + jα} ≤ C κ^{nα},

because Σ_{j<n}κ^{(n−1−j)θ+jα} = κ^{(n−1)α}Σ_{i=0}^{n−1}κ^{i(θ−α)} ≤ κ^{(n−1)α}/(1 − κ^{θ−α}). Here and below C does not depend on t₀ ∈ [a,b] and n. Hence
‖y(t₀) − c_n(t₀)‖ ≤ κ^{−1/2}Σ_{k≥n}E_k ≤ Cκ^{nα}. Let s,t ∈ [a,b], 0 < δ := |t−s| ≤ r, and κ^{n+1}r < δ ≤ κ^n r =: ρ. As in 3.5,
‖c_n(t) − c_n(s)‖ ≤ √2(E_n(t) + E_n(s)), so ‖y(t) − y(s)‖ ≤ Cκ^{nα} ≤ C(κr)^{−α}|t−s|^α. For |t−s| > r use ‖y‖ ≤ L. So x′ is α-Hölder on [a,b].

*Case α = 1.* For θ < 1 and ‖u‖,‖w‖ ≤ R, ‖DG(u) − DG(w)‖ ≤ C_R(2R)^{1−θ}‖u−w‖^θ; apply the first case with θ in place of α. **P2 is VALID.**

(For α = 1 the conclusion is also exactly the one of the paper's Theorem `thm:holder`. What is new for 0 < α < 1 is the endpoint exponent.)

## 5. P3

Let y, P be as in (I1), and let 𝒩 be a null set such that P(t)A = AP(t) and (Ay)′(t) = −y(t) + P(t)y(t) for t ∉ 𝒩. For such t, P(t) commutes with polynomials in A,
hence with f(A) for every bounded Borel f (P(t) need not be normal; A is self-adjoint).

*Kernel.* With Π₀ := E({0}): Π₀Ay = 0, so 0 = −(I − P)Π₀y a.e., and Π₀y = 0 a.e. since ‖P‖ < 1.

*Positive part.* For δ > 0 let Π_δ := E([δ,∞)), ℍ_δ := Ran Π_δ, A_δ := A|_{ℍ_δ}, which is positive and boundedly invertible. Then y_δ := Π_δy = A_δ^{−1}Π_δAy ∈ H¹_loc and
y_δ′ = A_δ^{−1}Π_δ(−(I−P)y) = −A_δ^{−1}(I−P)y_δ a.e. So ‖y_δ‖² is locally absolutely continuous and, as A_δ^{−1/2} commutes with P(t) on ℍ_δ,

(‖y_δ‖²)′ = −2⟨A_δ^{−1}(I−P)y_δ, y_δ⟩ = −2⟨(I−P)A_δ^{−1/2}y_δ, A_δ^{−1/2}y_δ⟩ ≤ −2(1−γ)‖A_δ^{−1/2}y_δ‖² ≤ 0.

Thus ‖y_δ(t)‖² ≤ ‖y_δ(s)‖² for s ≤ t, and averaging over s ∈ (t−h,t), ‖y_δ(t)‖² ≤ (1/h)∫_{t−h}^t‖y_δ‖² ≤ (1/h)∫_{t−h}^t‖Π₊y‖², Π₊ := E((0,∞)). Take δ = 1/j,
j → ∞, outside a countable union of null sets: ‖Π₊y(t)‖² ≤ (1/h)∫_{t−h}^t‖Π₊y‖² for a.e. t and all rational h ∈ (0,t), hence all h ∈ (0,t) by continuity in h.

*Negative part.* The same computation on E((−∞,−δ]) gives (‖·‖²)′ ≥ 0, so ‖Π₋y(t)‖² ≤ (1/h)∫_t^{t+h}‖Π₋y‖², Π₋ := E((−∞,0)).

Adding, ‖x′(t)‖² ≤ (1/h)∫_{t−h}^{t+h}‖x′‖² for a.e. t and all 0 < h < t, which is stronger than the claim (factor 2/h). For t in a compact interval [a,b] take
h = a/2: x′ ∈ L^∞(a,b), so x is locally Lipschitz. **P3 is VALID.**

## 6. P4

**Imported (I3)**, with the notation of the paper: A = diag(2^{−n}) on ℓ², α_n = 2^{−n}, τ_n(t) = 2^n(t−1) + 2, I_k = (1 − 2^{1−k}, 1 − 2^{−k}),
g(t) = Λ Σ_{n≥1} α_nψ(τ_n(t))e_n, N(t) = ⌊log₂(1/(1−t))⌋ for t < 1. The curve x (for any parameter γ₀ ∈ (0,1]) is continuous and bounded, x ∈ H¹((0,∞);ℓ²), and:
- [Theorem `thm:A`(iv)] ‖x(1±h) − x(1)‖ ≥ c h⌊log₂(1/h)⌋^{1/2} for 0 < h ≤ ½; so x is not differentiable at 1;
- [proof of Theorem `thm:A`(v)] for t ∈ I_k: ‖x′(t)‖² ≤ a² + Λ²(M₀² + J²(k−1)) (there N(t) = k − 1);
- [(eq:A-g)] ‖x(t) − x(1)‖ ≥ ae^{−1}(1−t) for t < 1;
- [Lemma `lem:jet`, Corollary `cor:C1`] the G of Corollary `cor:C1` satisfies DG = D on S = x([0,∞)) ∪ {0}, where D(x(t))v = ⟨v, x′(t)⟩g′(t)/‖x′(t)‖² for
  t < 1 and D(x(t)) = 0 for t ≥ 1; and [Lemma `lem:local`] ‖D(x(t))‖ ≤ C N(t)^{−1/2} for ½ ≤ t < 1.

**(a)** Let G ∈ C¹(ℓ²;ℓ²), G(0) = 0, γ := sup‖DG‖ < 1, and let x solve (Ax)′ = −x + G(x). Then (C¹_γ) holds and x is a bounded weak L²_loc solution. If there were a
Dini modulus ω with ‖DG(x(t)) − DG(x(s))‖ ≤ ω(‖x(t) − x(s)‖) for s,t in a neighbourhood of 1, the local form of P1 (3.4), applied to an open interval J ∋ 1 in that
neighbourhood with closure in (0,∞), would give x ∈ C¹(J), so x would be differentiable at 1. This contradicts Theorem `thm:A`(iv).

**(b)** Let v_* ∈ (0,1) be a point where |ψ′| attains m₁ = max|ψ′| > 0, and t_k := 1 + 2^{−k}(v_* − 2) ∈ I_k, so τ_k(t_k) = v_*. On I_k only the k-th term of g is nonzero, so
‖g′(t_k)‖ = Λ|ψ′(v_*)| = Λm₁. Put B² := a² + Λ²(M₀² + J²); then ‖x′(t)‖ ≤ Bk^{1/2} on I_k. Since DG(x(1)) = 0,

‖DG(x(t_k)) − DG(x(1))‖ = ‖g′(t_k)‖/‖x′(t_k)‖ ≥ (Λm₁/B) k^{−1/2} =: c k^{−1/2}.

Moreover, as x is absolutely continuous and [1 − 2^{1−k}, 1) = ∪_{n≥k}[1 − 2^{1−n}, 1 − 2^{−n}),

‖x(t_k) − x(1)‖ ≤ Σ_{n≥k}∫_{I_n}‖x′‖ ≤ B Σ_{n≥k}2^{−n}n^{1/2} ≤ B 2^{−k}k^{1/2} Σ_{i≥0}2^{−i}(1+i)^{1/2} =: C_x 2^{−k}k^{1/2}.

*Consequences.* Let ω be a modulus with ‖DG(x(t)) − DG(x(1))‖ ≤ ω(‖x(t) − x(1)‖) for t near 1, and r_k := C_x2^{−k}k^{1/2}. For k ≥ k₀, ω(r_k) ≥ ck^{−1/2}. Since
r_{k+1}/r_k = ½((k+1)/k)^{1/2} ≤ 2^{−1/2}, the intervals [r_{k+1}, r_k) are disjoint, and ω ≥ ω(r_{k+1}) ≥ c(k+1)^{−1/2} on [r_{k+1}, r_k). So

∫_0^{r_{k₀}}ω(r)² dr/r ≥ Σ_{k≥k₀}(c²/(k+1)) log(r_k/r_{k+1}) ≥ ½ log 2 · c² Σ_{k≥k₀}1/(k+1) = ∞,

and ω is not square-Dini. It is not Dini either: a Dini modulus is bounded by ω(1) on [0,1], so ω² ≤ ω(1)ω and it would be square-Dini.

*Exact order.* Let ω₁(r) := sup{‖DG(x(t)) − DG(x(1))‖ : |t−1| < ½, ‖x(t) − x(1)‖ ≤ r}. If t < 1 and ‖x(t) − x(1)‖ ≤ r then 1 − t ≤ er/a, so N(t) ≥ log₂(a/(er)) − 1 and
‖DG(x(t))‖ ≤ C(log(1/r))^{−1/2} for small r; for t ≥ 1, DG(x(t)) = 0. Conversely, for small r let k be the least integer with r_k ≤ r; then k ≤ C log(1/r) and
ω₁(r) ≥ ck^{−1/2} ≥ c′(log(1/r))^{−1/2}. So ω₁(r) ≍ (log(1/r))^{−1/2} as r → 0. **P4 is VALID.**

## 7. P5

The kernel is determined up to a null set by its defining property (test with u = φe, φ scalar, e in a countable dense set), so the integrals below are well defined.

**(a)** For P₀ = 0 the kernel is K(σ) = ∫_{ℝ∖{0}}k_α(σ) dE(α), k_α(σ) := |α|^{−1}e^{−σ/α} if σ/α > 0 and 0 otherwise [paper, proof of Lemma `lem:multiplier`]; in particular
K(σ)^* = K(σ). With μ_u := ⟨E(·)u, u⟩ and Tonelli's theorem,

∫|σ|‖K(σ)^*u‖² dσ = ∫_{ℝ∖{0}} (∫|σ|k_α(σ)² dσ) dμ_u(α) = ∫_{ℝ∖{0}} α^{−2}(|α|/2)² dμ_u(α) = ¼ μ_u(ℝ∖{0}) ≤ ¼‖u‖².

**(b)** *Norm of Q.* Q maps span{e_{2b+1}} to span{e_{2a}} with the matrix γ·(1/π)(b−a+½)^{−1}, 0 ≤ a,b < N, and vanishes on span{e_{2a}}. The numbers
1/(π(k+½)), k ∈ ℤ, are the Fourier coefficients (1/2π)∫_0^{2π}s(ϑ)e^{−ikϑ}dϑ of s(ϑ) := i e^{−iϑ/2}, 0 < ϑ < 2π:
(1/2π)·i·(e^{−2πi(k+1/2)} − 1)/(−i(k+½)) = (1/2π)·2/(k+½). Since |s| = 1, the Laurent matrix (1/(π(b−a+½)))_{a,b∈ℤ} is unitary on ℓ²(ℤ), and its compression has norm ≤ 1. So
‖P₀‖ = ‖Q‖ ≤ γ.

*The kernel.* A_ε > 0 is invertible and K_ε(σ) = e^{−σB}A_ε^{−1}1_{σ>0} with B = A_ε^{−1}(I − P₀): B is similar to A_ε^{−1/2}(I−P₀)A_ε^{−1/2}, whose numerical range lies in
{Re ≥ c} with c > 0, so e^{−σB} decays exponentially and ∫_0^∞e^{−iωσ}e^{−σB}A_ε^{−1}dσ = (iω+B)^{−1}A_ε^{−1} = m(ω). Taking adjoints (P₀^* = Q),
f(σ) := K_ε(σ)^*u = A_ε^{−1}e^{−σ(I−Q)A_ε^{−1}}u = e^{−σA_ε^{−1}(I−Q)}A_ε^{−1}u, that is,

A_εf′ = −(I − Q)f (σ > 0), f(0) = A_ε^{−1}u.

*Solving.* For α > 0 let g_α(σ) := α^{−1}e^{−σ/α}, and use the inner product (f₁,f₂)_* := ∫_0^∞σf₁f₂ dσ. Then (g_α, g_β)_* = αβ/(α+β)², in particular ‖g_α‖_*² = ¼.
Put α_a := ε^{2a}, β_b := ε^{2b+1}. The odd components are free: f_{2b+1} = N^{−1/2}g_{β_b}. The even ones solve α_af_{2a}′ = −f_{2a} + Σ_bQ_{2a,2b+1}f_{2b+1}, f_{2a}(0) = 0, so
f_{2a} = N^{−1/2}Σ_bQ_{2a,2b+1}h_{α_a,β_b}, where

h_{α,β}(σ) := ∫_0^σg_α(σ−s)g_β(s) ds = (αg_α − βg_β)/(α−β).

If q := min{α,β}/max{α,β} < 1, then h_{α,β} − g_{max{α,β}} = (q/(1−q))(g_{max} − g_{min}), so ‖h_{α,β} − g_{max{α,β}}‖_* ≤ q/(1−q). All ratios of two different numbers among the α_a, β_b
are ≤ ε, and max{α_a,β_b} = α_a if and only if b ≥ a. Hence, as ε → 0 with N fixed, in the norm ‖·‖_*,

f_{2a} = N^{−1/2}[ (Σ_{b≥a}Q_{2a,2b+1}) g_{α_a} + Σ_{b<a}Q_{2a,2b+1}g_{β_b} ] + o(1), and (g_{ε^n}, g_{ε^m})_* = ε^{|n−m|}/(1+ε^{|n−m|})² → 0 (n ≠ m).

Therefore the limit exists and

(7.1) lim_{ε→0}∫_{ℝ∖0}|σ|‖K_ε(σ)^*u‖² dσ = ¼[ 1 + (1/N) Σ_{a=0}^{N−1} { (Σ_{b≥a}Q_{2a,2b+1})² + Σ_{b<a}Q_{2a,2b+1}² } ].

*Lower bound.* For 0 ≤ a < N and n := N − a, Σ_{b=a}^{N−1}Q_{2a,2b+1} = (γ/π)Σ_{j=0}^{n−1}(j+½)^{−1} ≥ (γ/π)∫_0^n dx/(x+½) = (γ/π) log(2n+1). By the Cauchy–Schwarz inequality
and monotonicity of the logarithm,

(1/N)Σ_{n=1}^N log²(2n+1) ≥ ((1/N)Σ_{n=1}^N log(2n+1))² ≥ ((1/N)∫_0^N log(2x+1)dx)² = (((2N+1)/(2N)) log(2N+1) − 1)² ≥ (log(2N+1) − 1)²,

since log(2N+1) > 1. So the limit in (7.1) is ≥ ¼[1 + (γ/π)²(log(2N+1) − 1)²], which is larger than the claimed (1/(4(1+γ)))[…].

*In particular.* The lower bound tends to ∞ with N, for every fixed γ ∈ (0,1). All matrices and u are real, so ℍ = ℝ^{2N} works; in an infinite-dimensional ℍ use
A_ε ⊕ 0 and Q ⊕ 0 (on the second summand the multiplier is the identity, whose kernel vanishes off 0). So no constant C(γ) exists. **P5 is VALID** (with ¼ in place of
1/(4(1+γ))).

## 8. P7

**Statement proved.** Let (C¹_γ), γ < 1, x a bounded weak solution, ‖x‖_{L^∞} ≤ R, and suppose ∫_{ℝ∖0}|σ|‖K_{A,P₀}(σ)^*u‖² dσ ≤ C_W‖u‖² for all u and all P₀ ∈ {DG(z): ‖z‖ ≤ R}
(A is the operator of the equation). Let J be an open interval with closure in (0,∞), ω square-Dini and ‖P(t) − P(s)‖ ≤ ω(‖x(t) − x(s)‖) on J. Then
‖x′(t)‖ ≤ C/dist(t,∂J) for a.e. t ∈ J, where C depends only on γ, C_W, ω, ‖x′‖_{L²(J)}, sup_J‖x‖ and |J| (for unbounded J see the end).

**Step 1 (duality at a Lebesgue point).** Let t₀ ∈ J be a Lebesgue point of y = x′ (a.e. t₀), P₀ := P(t₀) (admissible, since ‖x(t₀)‖ ≤ R), 0 < ρ ≤ dist(t₀,∂J), χ ∈ C_c^∞(I_ρ(t₀)), 0 ≤ χ ≤ 1,
χ = 1 on I_{ρ/2}(t₀), |χ′| ≤ 4/ρ, and

F := χ(P − P₀)y + χ′Ay ∈ L²(ℝ;ℍ), Φ := ∫‖F(s)‖² ds/|s−t₀|. Claim: ‖y(t₀)‖ ≤ (2C_WΦ)^{1/2}.

Let Φ < ∞. v := χy ∈ L², Av = χAy ∈ H¹(ℝ), (Av)′ + (I−P₀)v = F, so v = T F, T := T_{A,P₀} (Fourier transform; paper, Lemma `lem:frozenid`). For 0 < δ < ρ/2 put
F_δ := 1_{I_δ(t₀)}F and F^δ := F − F_δ. As |I_{δ/2}(t₀)| = δ,

‖⨍_{I_{δ/2}(t₀)}TF_δ‖ ≤ δ^{−1/2}‖TF_δ‖_{L²} ≤ (1−γ)^{−1}(δ^{−1}∫_{I_δ(t₀)}‖F‖²)^{1/2} ≤ (1−γ)^{−1}(∫_{I_δ(t₀)}‖F(s)‖² ds/|s−t₀|)^{1/2} → 0 (δ → 0).

For t ∈ I_{δ/2}(t₀) and |s−t₀| ≥ δ we have |t−s| ≥ |s−t₀|/2. By (I4), TF^δ(t) = ∫K(t−s)F^δ(s) ds for a.e. t ∈ I_{δ/2}(t₀) (apply (I4) to the truncations F^δ1_{‖F^δ‖≤n} and let n → ∞:
dominated convergence on the right, since ‖K(t−s)‖ ≤ 2C_γ/δ there, and L² convergence, a.e. along a subsequence, on the left). So for u ∈ ℍ, by the Cauchy–Schwarz inequality,

|⟨TF^δ(t), u⟩| ≤ (∫‖F^δ(s)‖² ds/|t−s|)^{1/2}(∫|t−s|‖K(t−s)^*u‖² ds)^{1/2} ≤ (2Φ)^{1/2}C_W^{1/2}‖u‖.

Since v = y on I_{δ/2}(t₀), ‖⨍_{I_{δ/2}(t₀)}y‖ ≤ (2C_WΦ)^{1/2} + o(1); let δ → 0. (No smoothness of K is used, and no a.e. statement depending on P₀.)

**Step 2 (absorption).** Let J be bounded, f := ‖y‖²1_J ∈ L¹(ℝ), Y := ‖y‖_{L²(J)}, R_J := sup_J‖x‖. For s,t₀ ∈ J, ‖P(s) − P(t₀)‖ ≤ ω(Y|s−t₀|^{1/2}). For δ₀ > 0 let
k(σ) := ω(Y|σ|^{1/2})²|σ|^{−1}1_{|σ|<δ₀}; then ‖k‖_{L¹} = 4∫_0^{Yδ₀^{1/2}}ω(u)² du/u → 0 as δ₀ → 0. Choose δ₀ with 16C_W‖k‖_{L¹} ≤ ½. Apply Step 1 with
ρ = ρ(t₀) := min{δ₀, ½dist(t₀,∂J)}. Since ‖Ay‖ ≤ (1+γ)R_J on J and ∫_{ρ/2<|s−t₀|<ρ}ds/|s−t₀| = 2log 2, for a.e. t₀ ∈ J

f(t₀) ≤ 2C_WΦ ≤ 4C_W∫_{|s−t₀|<ρ(t₀)}k(s−t₀)f(s) ds + C₅C_WR_J²ρ(t₀)^{−2}, C₅ := 128(1+γ)² log 2.

For |s−t₀| < ρ(t₀) we have dist(s,∂J) ≥ ½dist(t₀,∂J), so ρ(s) ≥ ½ρ(t₀). Hence w := ρ²f1_J ∈ L¹(ℝ) satisfies, a.e. on J,

w ≤ 𝒯w + C₅C_WR_J², 𝒯w := 16C_W k∗w.

𝒯 is positive with norm ≤ ½ on L¹ and on L^∞. Iterating, w ≤ 𝒯ⁿw + 2C₅C_WR_J², and 𝒯ⁿw → 0 in L¹, hence a.e. along a subsequence. So w ≤ 2C₅C_WR_J², i.e.
‖x′(t)‖ ≤ (2C₅C_W)^{1/2}R_J/ρ(t) for a.e. t ∈ J. Since dist(t,∂J) ≤ |J|/2, ρ(t) ≥ min{½, 2δ₀/|J|}dist(t,∂J), and the claim follows.

*Unbounded J = (a₀,∞), a₀ > 0.* For t ≥ a₀+2 apply the result to (t−1,t+1) (δ₀ can be chosen independently of t, with Y = ‖y‖_{L²(J)}): ‖x′‖ ≤ C sup_{(t−1,t+1)}‖x‖ near t, which decays
exponentially by (I1), so it is ≤ C/dist(t,∂J). For t < a₀+2 apply it to (a₀,a₀+4). **P7 is VALID.** (By P5(b) its hypothesis is not automatic; it holds, for instance, if P₀ = 0 by
P5(a).)

## 9. P6 — literature

**Outcome.** I found no published statement that gives P1 or P2 for *arbitrary* A, so P6 is valid as stated. Two qualifications should go into any novelty statement:
- **(Q1)** for **A ≥ 0** (the case of example (v)!) the qualitative P1, in both forms, and P2 follow from known theorems on parabolic evolution equations with constant domain
  (Muramatu–Tojima 2001; Acquistapace–Terreni 1985), after the reduction y = x′ (9.3). The same remark applies to the paper's Theorem `thm:holder` (Tanabe 1960);
- **(Q2)** for arbitrary A and 0 < α < 1, P2 follows from the paper's Theorem `thm:holder` and the C^α multiplier theorem of Arendt–Batty–Bu by a routine localization (9.2).
So what is new in P1 is the case of indefinite A (and the uniformity in A and the explicit modulus).

### 9.1 What [NZ] gives
[NZ] = arXiv:2203.14862v1 (also read in the journal text, KRM 15 (2022), 729–752). Theorem 1.3: for A constant, bounded, self-adjoint and G ∈ C^∞ with (1.2) (G(0) = 0, sup‖DG‖ ≤ 1/4,
sup‖D^kG‖ < ∞), every weak L²_loc solution in L^∞(0,∞) is C^∞ and decays exponentially with all derivatives. Remark 1.2: 1/4 can be replaced by γ < 1. Remark 1.4: "For G ∈ C^r, we obtain
instantaneous H^r_loc/C^{r−1}_loc smoothing by the same argument" (no separate proof). So C¹ requires r = 2. The words "Dini" and "Hölder" do not occur in the text.

### 9.2 The C^α theory: P2 by localization
[ABB] = W. Arendt, C. Batty, S. Bu, Studia Math. 160 (2004), 23–51 (publisher's PDF). For M ∈ C²(ℝ∖{0};𝓛(X,Y)) let ‖M‖_𝓜 := sup‖M(t)‖ + sup‖tM′(t)‖ + sup‖t²M″(t)‖. **Theorem 5.3:** *if
‖M‖_𝓜 < ∞ (X, Y Banach spaces, 0 < α < 1), then M is a Ċ^α-multiplier*, that is (Definition 5.2) there is L with ∫(Lf)(s)(𝓕φ)(s)ds = ∫(𝓕(φM))(s)f(s)ds for f ∈ C^α(ℝ;X), φ ∈ 𝓓(ℝ∖{0}); its proof
gives ‖Lf‖_α ≤ c_α‖M‖_𝓜‖f‖_α for the Hölder seminorm. **Theorem 6.1:** u′ = 𝒜u + f on ℝ is C^α-well-posed iff iℝ ⊂ ρ(𝒜) and sup‖sR(is,𝒜)‖ < ∞.
[Bu] = S. Bu, Front. Math. China 10 (2015), 239–248 (I could read only the abstract; the theorem as quoted in the introduction of S. Bu, G. Cai, J. Appl. Anal. Comput. 9 (2019), 187–199, eq. (1.4)):
(Mu)′ = 𝒜u + f on ℝ is C^α-well-posed iff iℝ ⊂ ρ_M(𝒜) and sup_s‖sM(isM−𝒜)^{−1}‖ < ∞ (Bu for D(𝒜) ⊂ D(M); R. Ponce, Math. Nachr. 287 (2014), 70–78, for D(𝒜) ∩ D(M) ≠ {0}). With M = A,
𝒜 = −(I−P₀) the condition holds, since ωA m(ω) = −i(I − (I−P₀)m(ω)). These well-posedness theorems concern constant coefficients on the whole line and contain neither P(t) nor a localization, so they do
not give P2 directly. The multiplier theorem does:

**Proposition 9.1.** *Let 0 < α < 1. P2 follows from Theorem `thm:holder` of the paper, Lemma `lem:frozen` and [ABB, Theorem 5.3].*
Proof. By `thm:holder`, y = x′ is continuous, so P is α-Hölder on compact intervals. Let T := T_{A,P₀}, ‖P₀‖ ≤ γ.
(i) *If f ∈ L² ∩ C^α(ℝ;ℍ_ℂ), then ‖Tf‖_α ≤ C(α,γ)‖f‖_α.* By `lem:frozen`, ‖m‖_𝓜 ≤ C(γ). By Parseval, ∫(Tf)(𝓕φ) = ∫φ m f̂ = ∫(𝓕(φm))f for φ ∈ 𝓓(ℝ∖{0}). So the Fourier transform of Tf − Lf is supported in
{0} and Tf − Lf is a polynomial; since Lf = O(1+|t|^α), α < 1, and Tf ∈ L², it is constant. Hence ‖Tf‖_α = ‖Lf‖_α.
(ii) Fix t₀ > 0, 0 < h < t₀/4, P₀ := P(t₀); χ ∈ C_c^∞(I_h(t₀)), χ = 1 on I_{h/2}(t₀); χ₂ ∈ C_c^∞(I_{2h}(t₀)), χ₂ = 1 on I_h(t₀), |χ₂′| ≤ C/h. Then v := χy satisfies v = T(ℬv + f), ℬu := χ₂(P−P₀)u,
f := χ′Ay = χ′(−x+G(x)), a Lipschitz function with compact support. On X_h := L² ∩ C^α(ℝ;ℍ_ℂ) with ‖u‖_{X_h} := ‖u‖_α + h^{−α−1/2}‖u‖_{L²} we have sup‖u‖ ≤ 2h^α‖u‖_{X_h} (average over I_h(t)). If K_P is the α-Hölder
constant of P near t₀, then sup‖χ₂(P−P₀)‖ ≤ K_P(2h)^α and ‖χ₂(P−P₀)‖_α ≤ CK_P, so ‖ℬ‖_{X_h→X_h} ≤ CK_Ph^α, while ‖T‖_{X_h→X_h} ≤ C(α,γ) for every h by (i) and (2.1). For small h, Tℬ is a contraction on X_h and
on L²; so v, the unique solution in L², lies in X_h, and y ∈ C^α(I_{h/2}(t₀)). ∎

(For α = 1 the claim of P2 *is* `thm:holder`.) For P1 the same argument would need a multiplier theorem on spaces with a Dini-type modulus; I found none in print in the operator-valued setting.

### 9.3 The case A ≥ 0 is parabolic theory with constant domain
Let A ≥ 0 be injective, x a bounded weak solution, w := Ay ∈ W^{1,2}_loc((0,∞);ℍ), 𝓛(t) := (I−P(t))A^{−1} with domain 𝒴 := Ran A, ‖w‖_𝒴 := ‖A^{−1}w‖. Then w′ + 𝓛(t)w = 0 a.e. For
|arg λ| ≤ π/2 + β with 0 < β < arccos γ, rotating by e^{∓iβ} gives |⟨(λA+I−P)v,v⟩| ≥ (cos β − γ)‖v‖², hence (λ+𝓛(t))^{−1} = A(λA+I−P(t))^{−1} exists and
‖λ(λ+𝓛(t))^{−1}‖ = ‖I − (I−P)(λA+I−P)^{−1}‖ ≤ 1 + (1+γ)/(cos β − γ), uniformly in t. The domain 𝒴 is dense and independent of t, and ‖𝓛(t) − 𝓛(s)‖_{𝒴→ℍ} = ‖P(t) − P(s)‖.

- **[MT]** T. Muramatu, T. Tojima, *Construction of the evolution operator of parabolic type*, Osaka J. Math. 38 (2001), 419–434 (repository PDF). **Main Theorem:** assume (A1) the densely defined operators −𝓛(t) have
  a common sector {|arg λ| ≤ κ₀}, κ₀ > π/2, in their resolvent sets, with ‖λ(λ+𝓛(t))^{−1}‖ ≤ C₀; (A2) D(𝓛(t)) = 𝒴 for all t and 𝓛 ∈ C(I;𝓛(𝒴,X)), 𝒴 a Banach space continuously imbedded in X; (A3)
  ω(h) := sup_t‖𝓛(t+h) − 𝓛(t)‖_{𝒴→X} has **ω(h)/h integrable near 0**. Then there is a unique strongly continuous evolution operator U(t,s) ∈ 𝓛(X), s ≤ t, with (c) ∂_tU(t,s)x = −𝓛(t)U(t,s)x for x ∈ X, s < t,
  (d) ∂_sU(t,s)x = U(t,s)𝓛(s)x for x ∈ 𝒴, and ‖𝓛(t)U(t,s)‖_{X→X} ≤ C/(t−s); by the proof of Lemma 6.2 there (see also Theorem 1.1 there, with zero forcing), 𝓛(t)U(t,s)x is continuous in t > s.
  All hypotheses hold on compact time intervals under (Dini), or under the trajectory modulus of the local form, because x ∈ C^{1/2}_loc makes P Dini in time. Moreover w(t) = U(t,s)w(s) for s < t: for the mollifications
  w_n ∈ C¹(𝒴) of w, (d) gives (U(t,σ)w_n(σ))′ = U(t,σ)(𝓛(σ)w_n(σ) + w_n′(σ)), and w_n → w in L²_loc(𝒴) ∩ W^{1,2}_loc(ℍ), so in the limit σ ↦ U(t,σ)w(σ) is constant on [s,t) (𝓛w + w′ = 0), and it tends to w(t) as σ ↑ t.
  So w ∈ C¹ and **y = −(I−P)^{−1}w′ is continuous: x ∈ C¹.** For Hölder moduli this is already H. Tanabe, Osaka Math. J. 12 (1960), 363–376, Theorem 1.1 and its proof (Hölder continuity (1.2), exponent in (0,1]; strong continuity of 𝓛(t)U(t,s) is used there); S. Kawatsu, J. Math. Kyoto Univ. 30 (1990),
  59–91 (Theorem in §I) assumes the stronger condition that ω(r)|log r|/r is integrable.
- **[AT]** P. Acquistapace, B. Terreni, Ann. Mat. Pura Appl. 140 (1985), 1–55 (author's PDF). Hypotheses I (constant domain, uniform sector, resolvent bound M/|λ|, bounded inverses) and II (‖1 − 𝒜(t)𝒜(τ)^{−1}‖ ≤ B|t−τ|^α, α ∈ ]0,1[)
  hold for 𝒜(t) = −𝓛(t), since 1 − 𝒜(t)𝒜(τ)^{−1} = (P(t)−P(τ))(I−P(τ))^{−1} and x is now locally Lipschitz. **Theorem 5.4** with zero forcing (and the uniqueness Theorem 5.1) gives w ∈ C^{1,σ∧α}(]s,T];ℍ) for every σ ∈ ]0,1[;
  with σ = α, y = −(I−P)^{−1}w′ ∈ C^α_loc. **This is P2 for 0 < α < 1.**
- If A ≥ 0 has a kernel, write S := I − P in blocks with respect to ker A ⊕ (ker A)^⊥. Then y₀ = −S₀₀^{−1}S₀₁y₁ and (A₁y₁)′ = −Σ(t)y₁, Σ := S₁₁ − S₁₀S₀₀^{−1}S₀₁, and ⟨Σy₁,y₁⟩ = ⟨S(y₀⊕y₁), y₀⊕y₁⟩. So Σ satisfies the same
  numerical-range bounds as I − P and has the same type of modulus, and the argument applies to y₁. (If A ≤ 0, the only bounded solution is 0, paper, Proposition `prop:D`(b).)

For indefinite A, the parts of y on the positive and negative spectral subspaces solve a forward and a backward parabolic equation coupled by off-diagonal blocks of P(t), which are terms of the same order as the principal ones
and a priori only as regular as y itself. So the theorems above do not apply directly, and I found no non-autonomous version for bisectorial or degenerate operators of this kind with Hölder or Dini coefficients. Autonomous results on the line for
bisectorial operators exist (for instance A. Zamboni, "Maximal regularity for evolution problems on the line", Differential Integral Equations 22 (2009), Theorem 5.1, C^α data). A. Favini, A. Yagi, J. Math. Soc. Japan 44 (1992), "Space and time regularity for
degenerate evolution equations", treats d(M(t)u)/dt + L(t)u = f under a resolvent bound in the half-plane Re z ≥ 0, which again corresponds to A ≥ 0.

### 9.4 Dini and square-Dini conditions elsewhere
- Y. Y. Li, Chin. Ann. Math. Ser. B 38 (2017), 489–496 (arXiv:1605.00535), Theorem 1.1, and H. Dong, S. Kim, Comm. PDE 42 (2017) (arXiv:1607.04361), Theorem 1.5: C¹ regularity for elliptic systems/equations in divergence form in domains of ℝⁿ with
  coefficients of Dini type (statements read, proofs not examined). They concern uniformly elliptic equations and finite systems and do not contain the present equation.
- E. Fabes, S. Sroka, K.-O. Widman, Ann. Sc. Norm. Sup. Pisa 6 (1979), 305–334: Littlewood–Paley estimates for linear parabolic equations on ℝⁿ whose coefficients satisfy ∫ω²(τ)dτ/τ < ∞ ("Dini(½)"). This is the closest precedent for the mechanism of P7.
- V. Maz'ya, R. McOwen, J. Differential Equations 250 (2011) (arXiv:1004.1618v2): for elliptic equations with square-Dini coefficients "additional conditions are required to ensure that a solution is even Lipschitz continuous". So the elliptic analogue of
  "square-Dini ⇒ Lipschitz" is false.
- For the present equation I found neither a proof nor a refutation of "square-Dini moduli of DG force Lipschitz solutions". P5(b) refutes only the uniform square-function bound, not this statement.

### 9.5 Searches done (Dec 21, 2026)
Web searches (key words): Arendt–Batty–Bu Hölder multipliers; Bu degenerate equations Hölder spaces, M-resolvent; degenerate evolution equation with indefinite self-adjoint A and Dini derivative; citing works of [NZ] and later papers of Pogan, Zumbrun
(none on this question); square-Dini and Lipschitz regularity; Dini-continuous A(t), constant domain, evolution operator, strict/classical solution; Tanabe–Sobolevskii theorem; Li and Dong–Kim Dini results; non-autonomous degenerate
(Mu)′ = L(t)u and Hölder regularity; non-autonomous bisectorial operators, dichotomy, maximal regularity; square-Dini for abstract parabolic equations. arXiv API: "degenerate evolution equation" ∧ Dini (0 hits), "evolution equation" ∧ "Dini continuous" (1, on
stochastic equations), "square-Dini" (11, elliptic/parabolic/non-local PDE, none on this equation), bisectorial ∧ non-autonomous (0), "forward-backward parabolic" ∧ regularity ∧ Hilbert (0). Not opened: Favini–Yagi's monograph (1999), Lunardi's
monograph (1995), Campanato, Spanne, McIntosh. O. El Mennaoui, Y. Kharou, H. Laasri, Evol. Equ. Control Theory 14 (2025), 782–796 (abstract and introduction read) assumes relative Dini continuity with constant domain, but for generators with maximal
regularity (again A ≥ 0), and extends the evolution family to the whole space.

**P6 is VALID as stated, with the qualifications (Q1) and (Q2).**

## 10. Numerics (evidence only; `code_blind_A/`, at most 2 cores, niced)
- `check_p5.py` (output `check_p5_output.txt`, 2 s). The closed form behind (7.1) agrees with an independent computation by two Lyapunov equations to 10 digits (N = 2,3,4). For γ = 0.9 the values at ε = 10^{−4} are 0.40502, 0.47980, 0.56367, 0.66205,
  0.77799 for N = 2,4,8,16,32; formula (7.1) gives 0.40502, 0.47981, 0.56370, 0.66209, 0.77805; the lower bound ¼[…] is 0.2576, 0.2794, 0.3190, 0.3779, 0.4567, and the claimed bound is smaller by the factor 1/(1+γ).
- `check_decay.py` (output `check_decay_output.txt`, 28 s). For 1500 random pairs (A, P₀) in dimensions 1–6 per value of γ, with eigenvalues ±10^x, |x| ≤ 3, the ratio ‖z′‖_{L²(−½,½)}/min_c‖z−c‖_{L²(−1,1)} of Lemma 1 was at most 1.23, 1.26, 1.40, 1.42 for
  γ = 0, 0.5, 0.9, 0.99, which supports the uniformity in A.

## 11. Progress log (PT)
- 12:15 start; read the brief, `ROLES.md`, the sheet, the paper (until 12:27).
- 12:35–12:37 P1–P3 written, checkpoint 1 saved; 12:38 P4, P5, P7 written.
- 12:38–12:46 literature searches; numerics for P5 (12:40) and for Lemma 1 (12:43).
- 12:46 P6 and numerics sections written; 12:47–12:50 statements of the Osaka 1960/2001 and Pisa 1985 papers checked in the originals, full proofread, corrections. Final version saved.
