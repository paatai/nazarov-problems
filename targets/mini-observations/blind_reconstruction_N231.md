# Blind reconstruction N231 (second pass) — level 1

**Role.** Blind reconstructor, **level 1**: I was given only the hypotheses and claimed conclusions of H1, H2, H3
(plus the "known context" sentence of the task). No key lemmas were supplied.

**Blindness.** Not opened: `constructor_B_N231.md`, `audit_hostile_N231.md`, `code_B_N231/` (also not opened:
`code_hostile_N231/`, `NOTE.md`, `AUDIT.md`). Opened: `targets/ROLES.md`; `catalog/openness/W001_unsolved_page.md`
lines 100–144 (block W001-Q3 and a few adjacent lines); `paper/mini-observations/main.tex` lines 36–75 (title,
abstract) and 515–714 (Section "Almost periodicity at the centre of the disc": the question, the definitions of Bohr,
Weyl and Besicovitch almost periodicity, Lemma `lem:ap`, Proposition `prop:onesided`, Lemma `lem:outer`, Theorem
`thm:ap`, Proposition `prop:apmean`, the Remark, Scope and novelty). Otherwise only standard textbook facts are used.
Because of the blindness rule I could **not** compare with the written proof; the coordinator has to do that step.

Scratch code: `code_blind_N231/check_bilinear_parseval.py` (a numerical check of the sign convention in the identity
(A6) below; evidence only, max deviation 1.8e-4 at K = 2·10^5, consistent with O(1/K)).

## Verdicts (summary)

| Statement | Verdict | Key idea |
|---|---|---|
| H1 (bounded, k ∈ ℤ, Bohr) | **VALID** — complete proof in §1 | Correlate the boundary sequences at two *independent* boundary points: the bilinear correlation of the sequences at ζ and ξ only sees frequencies common to ζ and ξ, so for a.e. (ζ, ξ) only a fixed countable set Λ₀ survives. Analyticity lets us restrict to the diagonal ζ = ξ (products of H^∞ functions are Poisson integrals of the products of their boundary values). Comparing with the one-point bilinear correlation Σ_λ a(ζ,λ)² e^{ihλ} gives a(ζ,λ) = 0 for all λ ∉ Λ₀, for a.e. ζ. Then all boundary spectra lie in Λ₀ and a Bochner-type averaging argument finishes. |
| H2, positive half | **VALID** (§2.1), reduces to H1 | Divide by the outer function O with \|O*\| = max(1, sup_k \|f_k*\|). Then g_k = f_k/O lies in the unit ball of H^∞ (uses f_k ∈ H^∞, or N⁺). |
| H2, sharpness half | **VALID** (§2.2) | The construction of Theorem `thm:ap` with the arcs J_l chosen very short. Then sup_k \|f_k\| is at most e^{2l/m(J_l)} on J_l, and Σ_l m(J_l) Φ(2l/m(J_l)) < ∞ once Φ(t) = o(t). |
| H3 (Weyl / Besicovitch, harmonic, k ∈ ℤ or ℕ₀) | **VALID** (§3) | Averaging theorem: the coordinatewise average of a bounded measurable family of W-AP (resp. B-AP) sequences is W-AP (resp. B-AP). Compute the W²/B² distance to P = Σ_{λ∈F} B_λ e_λ as a double integral over (ζ, ξ). The ζ-dependent frequencies drop out for a.e. (ζ, ξ), which leaves Σ_{λ∉F} \|B_λ\|². For k ∈ ℕ₀, add an extension lemma (Lemma X). Analyticity is not needed. |

Remarks on scope: H1 really needs k ∈ ℤ (z^k, k ≥ 0, is a counterexample for ℕ₀), analyticity (the harmonic family
z^k, z̄^{|k|}), and the bound (Theorem `thm:ap`). §2.1 also shows that "f_k ∈ H^∞" in H2 cannot be weakened to
"f_k in the Nevanlinna class N", even when sup_k |f_k*| ≤ 1 a.e.

---

## 0. Notation and standard facts

**Sequences.** ℓ^∞ = ℓ^∞(ℤ) with the sup norm ‖·‖_∞. Frequencies are taken in 𝕋_f := ℝ/2πℤ, and e_λ(k) := e^{ikλ}.
A trigonometric polynomial (t.p.) is a finite linear combination of the e_λ. AP denotes the closure of the t.p. in
ℓ^∞ (Bohr almost periodic sequences, as in the paper). Window means: m_{j,L}(a) := L^{-1} Σ_{k=j}^{j+L-1} a_k,
symmetric means s_K(a) := (2K+1)^{-1} Σ_{|k|≤K} a_k, one-sided means s_K^+(a) := (K+1)^{-1} Σ_{k=0}^{K} a_k.
Seminorms (paper): ‖a‖_B := limsup_K s_K(|a|) and ‖a‖_W := limsup_{L→∞} sup_{j∈ℤ} m_{j,L}(|a|). One-sided versions:
‖a‖_{B+} := limsup_K s_K^+(|a|) and ‖a‖_{W+} := limsup_L sup_{j≥0} m_{j,L}(|a|). A sequence a is B-AP (resp. W-AP)
if for every ε > 0 there is a t.p. P with ‖a − P‖_B ≤ ε (resp. ‖a − P‖_W ≤ ε). A one-sided sequence is AP / W-AP / B-AP
if it is the restriction of a two-sided one (paper's convention).

Facts on AP (each is standard: Besicovitch, *Almost periodic functions*, Ch. I; Corduneanu, *Almost periodic
functions*, Ch. I; equivalently via AP(ℤ) ≅ C(bℤ), with bℤ the Bohr compactification, the Haar integral = the
mean, and Fourier coefficients = Bohr coefficients). Short proofs are indicated where they are one line.

* **(A1)** AP is a closed subalgebra of ℓ^∞. It is stable under conjugation, the translations τ_h a = (a_{k+h})_k,
  the reflection Ra = (a_{−k})_k, and multiplication by e_λ. If P is a t.p. and φ: ℂ → ℂ is continuous, then φ∘P ∈ AP.
  [All operations except composition preserve t.p.'s, so pass to uniform limits. For composition: φ is a uniform
  limit of polynomials in w, w̄ on the compact closure of the range of P (Stone–Weierstrass), and p(P, P̄) is a t.p.]
* **(A2)** For a ∈ AP, m_{j,L}(a) → M(a) as L → ∞, **uniformly in j ∈ ℤ**; in particular s_K(a) → M(a) and
  s_K^+(a) → M(a). M is linear, |M(a)| ≤ M(|a|) ≤ ‖a‖_∞, and M(τ_h a) = M(Ra) = M(a).
  [For λ ≠ 0, |Σ_{k=j}^{j+L−1} e^{ikλ}| ≤ 2/|1 − e^{iλ}|; then pass to uniform limits.]
* **(A3)** (Parseval) c_λ(a) := M(a e_{−λ}). For a, b ∈ AP, M(a b̄) = Σ_λ c_λ(a) \overline{c_λ(b)}, with absolute
  convergence. Hence Σ_λ |c_λ(a)|² = M(|a|²) ≤ ‖a‖²_∞, and the spectrum σ(a) := {λ : c_λ(a) ≠ 0} is countable.
  (This is the special case "bounded B-AP ⊃ AP" of (B4) below, which is proved there.)
* **(A5)** (Approximation theorem; Bohr, Bochner–Fejér) Every a ∈ AP is a uniform limit of t.p. with frequencies in
  σ(a). [Besicovitch Ch. I §9 for functions on ℝ. For C(G) with G compact abelian (here G = bℤ): convolve with
  v = 1_W * 1_{W^{-1}}/|W|², which has v̂ ≥ 0 and Σ v̂ = v(0) < ∞, and replace v by a partial sum of its absolutely
  convergent Fourier series. Then f*p has finite spectrum inside σ(f), and f*v → f uniformly as W shrinks.]
* **(A6)** (bilinear correlation) For a, b ∈ AP and h ∈ ℤ, the sequence k ↦ a_k b_{h−k} is in AP and
  M_k(a_k b_{h−k}) = Σ_λ c_λ(a) c_λ(b) e^{ihλ}, with absolute convergence.
  *Proof.* b' := (b_{h−k})_k = τ_h R b ∈ AP by (A1), and a b' ∈ AP. Using (A2) (invariance of M under translation and
  reflection), c_μ(b') = M_k(b_{h−k}e^{−ikμ}) = e^{−ihμ} c_{−μ}(b). Also \overline{c_λ(\bar x)} = c_{−λ}(x). By (A3),
  M(a b') = M(a \overline{\bar{b'}}) = Σ_λ c_λ(a) \overline{c_λ(\bar{b'})} = Σ_λ c_λ(a) c_{−λ}(b')
  = Σ_λ c_λ(a) c_λ(b) e^{ihλ}. Absolute convergence follows from Cauchy–Schwarz and (A3). ∎
  (The script `check_bilinear_parseval.py` confirms the sign convention numerically.)
* **(A7)** If Λ ⊂ 𝕋_f is countable, Σ_{λ∈Λ} |d_λ| < ∞ and Σ_{λ∈Λ} d_λ e^{ihλ} = 0 for every h ∈ ℤ, then all
  d_λ = 0. [The series converges uniformly in h, so M_h(Σ_λ d_λ e^{ih(λ−μ)}) = d_μ.]

Facts on the mean notions (used in H3 and in (A3)). In each statement, replacing W by B means using symmetric (or
one-sided initial) windows instead of all windows.

* **(B1)** Bounded W-AP sequences form an algebra that is stable under conjugation; likewise for B-AP.
  [Let |a|, |c| ≤ A. Choose a t.p. Q with ‖c − Q‖_W ≤ ε, then a t.p. P with ‖a − P‖_W ≤ ε/(1 + ‖Q‖_∞). Since
  |ac − PQ| ≤ A|c − Q| + ‖Q‖_∞|a − P|, we get ‖ac − PQ‖_W ≤ (A + 1)ε.]
* **(B2)** If u is W-AP, then m_{j,L}(u) → M(u) uniformly in j ∈ ℤ. If u is B-AP, then s_K(u) → M(u) and
  s_K^+(u) → M(u). [Let ‖u − Q‖_W ≤ ε. Then sup_j |m_{j,L}(u) − m_{j,L}(Q)| ≤ 2ε for large L, and (A2) for Q gives a
  uniform Cauchy property. For B, use |s_K^+(u − Q)| ≤ ((2K+1)/(K+1)) s_K(|u − Q|).]
* **(B3)** If a is bounded by A and B-AP (resp. W-AP), then for every ε > 0 there is a t.p. Q with
  limsup_K s_K(|a − Q|²) ≤ ε (resp. limsup_L sup_j m_{j,L}(|a − Q|²) ≤ ε).
  [Let ‖a − P‖ ≤ δ and let φ be the radial retraction of ℂ onto {|w| ≤ A}, which is 1-Lipschitz. By (A1), φ∘P ∈ AP;
  pick a t.p. Q with ‖φ∘P − Q‖_∞ ≤ δ. Since a = φ(a), |a − Q| ≤ |a − P| + δ and |a − Q| ≤ 2A + δ, so
  |a − Q|² ≤ (2A + δ)|a − Q| and the seminorm of |a − Q|² is at most (2A + δ)·2δ.]
* **(B4)** (Parseval for bounded B-AP sequences) For bounded B-AP a, b, the mean M(a b̄) exists (by (B1), (B2)) and
  equals Σ_λ c_λ(a)\overline{c_λ(b)}, with absolute convergence. Hence Σ_λ |c_λ(a)|² = M|a|² and σ(a) is countable.
  [⟨a,b⟩ := M(a b̄) is a positive semidefinite Hermitian form on bounded B-AP sequences, and {e_λ} is orthonormal.
  For finite F and any d_λ, M|a − Σ_F d_λ e_λ|² = M|a|² − Σ_F |c_λ|² + Σ_F |c_λ − d_λ|². This gives Bessel. By (B3)
  there is a t.p. Q with frequency set F and M|a − Q|² ≤ ε, hence M|a|² − Σ_F |c_λ|² ≤ ε, which gives Parseval.
  Polarize with ⟨a,b⟩ = ¼ Σ_{s∈{±1,±i}} s ⟨a + s b, a + s b⟩.]

**Function theory** (Garnett, *Bounded analytic functions*, Ch. I–II; Duren, *Theory of H^p spaces*, Ch. 1–2).
P_z(ζ) = (1 − |z|²)/|ζ − z|² is the Poisson kernel for the normalized measure m.

* **(H-a)** For f ∈ H^∞, the radial limit f*(ζ) exists for a.e. ζ, |f*| ≤ ‖f‖_∞, f(z) = ∫ P_z f* dm, and
  (fg)* = f* g*.
* **(H-b)** For u ∈ L¹(𝕋), P[u] has radial limit u a.e. (Fatou). If u ∈ L^∞ and P[u] ≡ 0, then u = 0 a.e. (all
  Fourier coefficients vanish).
* **(H-c)** A pointwise limit on 𝔻 of a uniformly bounded sequence of analytic functions is analytic (Vitali/Montel).
* **(H-d)** For f ∈ H^∞ (more generally f ∈ N⁺), log|f(z)| ≤ ∫ P_z log|f*| dm. [For f ∈ H^∞: log|f(rz)| ≤
  ∫ P_z(ζ) log|f(rζ)| dm(ζ) by subharmonicity; let r → 1 using reverse Fatou, since log|f(rζ)| ≤ log‖f‖_∞.]
* **(H-e)** If w ≥ 1 and log w ∈ L¹, the outer function O(z) = exp ∫ ((ζ+z)/(ζ−z)) log w(ζ) dm(ζ) is analytic,
  satisfies |O(z)| = exp P[log w](z) ≥ 1, and has |O*| = w a.e.
* **(H-f)** A bounded harmonic u on 𝔻 has a.e. radial limits u*, and u = P[u*].

---

## 1. H1 (natural version) — VALID

**Theorem 1.** Let f_k ∈ H^∞ (k ∈ ℤ) with ‖f_k‖_∞ ≤ C. Let E ⊂ 𝕋 with m(E) = 1 be such that, for every ζ ∈ E, all
radial limits f_k*(ζ) exist and a^ζ := (f_k*(ζ))_{k∈ℤ} ∈ AP. Then:

1. there is a countable set Λ₀ ⊂ 𝕋_f with σ(a^ζ) ⊂ Λ₀ for a.e. ζ;
2. for every z ∈ 𝔻, b^z := (f_k(z))_{k∈ℤ} ∈ AP. Moreover b^z lies in the closed span of {e_λ : λ ∈ Λ₀}, and
   c_λ(b^z) = A_λ(z), where A_λ is defined in Step 1.

**Step 1 (coefficient functions).** For ζ ∈ E and λ ∈ 𝕋_f put a(ζ,λ) := c_λ(a^ζ). For K ≥ 0 let
M_K^λ := (2K+1)^{-1} Σ_{|k|≤K} e^{−ikλ} f_k ∈ H^∞. Then ‖M_K^λ‖_∞ ≤ C, and for ζ ∈ E (H-a), (A2) give
(M_K^λ)*(ζ) = s_K(a^ζ e_{−λ}) → a(ζ,λ). So a(·,λ) is measurable and |a(·,λ)| ≤ C. By dominated convergence
(P_z ∈ L¹(m), bound C), M_K^λ(z) = ∫ P_z (M_K^λ)* dm → ∫ P_z a(·,λ) dm =: A_λ(z) for every z ∈ 𝔻. By (H-c), A_λ is
analytic, and |A_λ| ≤ C. Since A_λ = P[a(·,λ)], (H-b) gives A_λ* = a(·,λ) a.e., and A_λ ≡ 0 iff a(·,λ) = 0 a.e.

**Step 2 (the countable set).** Put Λ₀ := {λ ∈ 𝕋_f : A_λ ≢ 0}. For ζ ∈ E, (A3) gives Σ_λ |a(ζ,λ)|² ≤ ‖a^ζ‖²_∞ ≤ C².
Hence for every finite F ⊂ Λ₀ we have Σ_{λ∈F} ∫|a(·,λ)|² dm ≤ C². Each term is > 0, so
{λ ∈ Λ₀ : ∫|a(·,λ)|² dm > 1/n} has at most nC² elements, and Λ₀ is countable. Fix an enumeration of Λ₀. For z ∈ 𝔻,
Cauchy–Schwarz for the probability measure P_z dm gives |A_λ(z)|² ≤ P[|a(·,λ)|²](z). Monotone convergence then gives
Σ_{λ∈Λ₀} |A_λ(z)|² ≤ P[Σ_λ |a(·,λ)|²](z) ≤ C².

**Step 3 (two independent boundary points; no analyticity used yet).** Fix h ∈ ℤ. For K ≥ 0 and (z,w) ∈ 𝔻² put

  R_K(z,w) := (2K+1)^{-1} Σ_{|k|≤K} f_k(z) f_{h−k}(w).

By (H-a) and Fubini, R_K(z,w) = ∫∫ P_z(ζ) P_w(ξ) ρ_K(ζ,ξ) dm(ζ) dm(ξ), where
ρ_K(ζ,ξ) := s_K((a^ζ_k a^ξ_{h−k})_k) for (ζ,ξ) ∈ E × E, and |ρ_K| ≤ C². By (A6), for every (ζ,ξ) ∈ E × E,

  ρ_K(ζ,ξ) → ρ(ζ,ξ) := M_k(a^ζ_k a^ξ_{h−k}) = Σ_λ a(ζ,λ) a(ξ,λ) e^{ihλ}  (absolutely convergent, |ρ| ≤ C²).

As a pointwise limit, ρ is measurable on 𝕋². By dominated convergence on 𝕋² (weight P_z ⊗ P_w ∈ L¹), for every
(z,w) ∈ 𝔻² we get R_K(z,w) → R(z,w) := ∫∫ P_z(ζ) P_w(ξ) ρ(ζ,ξ) dm dm.

Split ρ = ρ′ + ρ″ with ρ′(ζ,ξ) := Σ_{λ∈Λ₀} a(ζ,λ) a(ξ,λ) e^{ihλ}. This is a countable sum of measurable functions;
by Cauchy–Schwarz and Step 2 its partial sums are bounded by C², so ρ′ is measurable and |ρ′| ≤ C².
*Claim: ρ″ = 0 a.e. on 𝕋².* Fix ζ ∈ E. For every ξ ∈ E, ρ″(ζ,ξ) = Σ_{λ ∈ σ(a^ζ)∖Λ₀} a(ζ,λ) a(ξ,λ) e^{ihλ}. The set
σ(a^ζ) is countable (A3), and for each λ ∉ Λ₀ we have a(·,λ) = 0 a.e. (Step 1). So ρ″(ζ,·) vanishes outside the null
set ⋃_{λ∈σ(a^ζ)∖Λ₀} {ξ : a(ξ,λ) ≠ 0}. Tonelli applied to the measurable function |ρ″| gives ∫∫|ρ″| = 0.

Hence, by dominated convergence over the enumeration of Λ₀ and Fubini for each term
(∫∫ P_z(ζ) P_w(ξ) a(ζ,λ) a(ξ,λ) = A_λ(z) A_λ(w)):

  **R(z,w) = Σ_{λ∈Λ₀} e^{ihλ} A_λ(z) A_λ(w)  for all (z,w) ∈ 𝔻².**                                        (3.1)

Everything up to here also holds for uniformly bounded *harmonic* families, with A_λ harmonic. The cross-correlation
of two independent boundary points only sees the fixed countable set Λ₀.

**Step 4 (diagonal; this is where analyticity enters).** Let β_K(z) := R_K(z,z) = (2K+1)^{-1} Σ_{|k|≤K} f_k(z) f_{h−k}(z).
By (3.1), β_K(z) → Σ_{λ∈Λ₀} e^{ihλ} A_λ(z)² for every z ∈ 𝔻.

On the other hand, β_K is a finite average of products of H^∞ functions. Hence β_K ∈ H^∞, ‖β_K‖_∞ ≤ C², and
**β_K = P[β_K*]** with β_K*(ζ) = s_K((a^ζ_k a^ζ_{h−k})_k) for ζ ∈ E (H-a). By (A6), applied with a = b = a^ζ,
β_K*(ζ) → g(ζ) := Σ_λ a(ζ,λ)² e^{ihλ} for ζ ∈ E, and |g| ≤ C². Dominated convergence gives β_K(z) → P[g](z).

Similarly, for λ ∈ Λ₀ we have A_λ² ∈ H^∞ with (A_λ²)* = a(·,λ)² a.e., so **A_λ(z)² = P[a(·,λ)²](z)**. Put
g′ := Σ_{λ∈Λ₀} a(·,λ)² e^{ihλ}. Its partial sums are bounded by C², so dominated convergence gives
Σ_{λ∈Λ₀} e^{ihλ} A_λ(z)² = P[g′](z).

Therefore P[g − g′] ≡ 0 on 𝔻, and (H-b) gives g = g′ a.e. In words: for a.e. ζ,

  Σ_{λ ∉ Λ₀} a(ζ,λ)² e^{ihλ} = 0.                                                                         (4.1)

There are countably many h ∈ ℤ, so there is a set E₁ ⊂ E of full measure on which (4.1) holds for every h ∈ ℤ. For
ζ ∈ E₁ the coefficients d_λ := a(ζ,λ)² (λ ∈ σ(a^ζ)∖Λ₀, a countable set) satisfy Σ|d_λ| ≤ C² < ∞. So (A7) gives
a(ζ,λ) = 0 for every λ ∉ Λ₀, i.e. **σ(a^ζ) ⊂ Λ₀ for every ζ ∈ E₁.** This proves part 1.

**Step 5 (averaging in a separable space).** Let X be the closed linear span of {e_λ : λ ∈ Λ₀} in ℓ^∞. Then X ⊂ AP, and
X is separable: the countable set D = {x₁, x₂, …} of t.p. with frequencies in Λ₀ and coefficients in ℚ + iℚ is dense.
By (A5) and part 1, a^ζ ∈ X for ζ ∈ E₁. Fix z ∈ 𝔻 and ε > 0. The function ζ ↦ ‖a^ζ − x_j‖_∞ = sup_k |f_k*(ζ) − x_j(k)|
is measurable, and the sets G_j := {ζ ∈ E₁ : ‖a^ζ − x_j‖_∞ < ε} cover E₁. Choose J with ∫_{𝕋∖(G₁∪…∪G_J)} P_z dm < ε,
put G′_j := G_j ∖ (G₁ ∪ … ∪ G_{j−1}), and let S(ζ) := x_j on G′_j (j ≤ J) and S(ζ) := 0 elsewhere. Then
T := ∫ P_z S dm = Σ_{j≤J} (∫_{G′_j} P_z dm) x_j is a t.p. with frequencies in Λ₀. For every k ∈ ℤ,

  |f_k(z) − T(k)| = |∫ P_z(ζ) (f_k*(ζ) − S(ζ)_k) dm(ζ)| ≤ ε ∫ P_z dm + C ∫_{𝕋∖∪_{j≤J}G_j} P_z dm ≤ (1 + C) ε.

Thus b^z is a uniform limit of t.p. with frequencies in Λ₀. So b^z ∈ X ⊂ AP, and
c_λ(b^z) = lim_K s_K(b^z e_{−λ}) = lim_K M_K^λ(z) = A_λ(z). ∎

(Step 5 is the "Bochner-integral argument" of the W001 page in elementary form: ζ ↦ a^ζ is essentially separably
valued and bounded, so the Poisson average lies in X.)

### 1.1 Where each hypothesis is used (consistency checks)

* **Two-sided index.** Steps 3–4 use the family (f_k f_{h−k})_{k∈ℤ}, which needs f_{h−k} for all k ∈ ℤ. For k ∈ ℕ₀
  only finitely many k have h − k ≥ 0, so the argument collapses. This matches `prop:onesided` (f_k = z^k, k ≥ 0, is
  a genuine counterexample).
* **Analyticity.** It is used only in Step 4, twice: β_K = P[β_K*] and A_λ² = P[(A_λ*)²]. For the harmonic family
  f_k = z^k (k ≥ 0), f_k = z̄^{|k|} (k < 0) one has a(ζ,λ) = 1[λ = arg ζ], Λ₀ = ∅, and R ≡ 0, so (3.1) is correct.
  Here β_K(z) → 0 in 𝔻, but the boundary means are g(ζ) = e^{ih·arg ζ} ≠ 0. The products z^k z̄^{k−h} are not harmonic,
  so β_K ≠ P[β_K*]. The proof breaks exactly at the step that invokes analyticity, as it must.
* **Uniform bound.** Used for dominated convergence in Steps 1, 3, 4, 5 and for Bessel in Step 2. It cannot simply be
  dropped (`thm:ap`; there the boundary spectra lie in the dyadic rationals, so part 1 holds, and only Step 5 fails).
  §2 weakens it to a log-integrable majorant.
* Only "AP for a.e. ζ" is used. The conclusion holds at every z ∈ 𝔻, not only at 0.

---

## 2. H2 (majorant condition) — VALID (both halves)

### 2.1 Positive half

**Theorem 2.** Let f_k ∈ H^∞ for every k ∈ ℤ, with no uniform bound assumed. More generally, f_k may lie in the
Smirnov class N⁺. Put M(ζ) := sup_k |f_k*(ζ)|, a measurable function as a countable supremum. Assume
∫ log⁺ M dm < ∞ and a^ζ ∈ AP for a.e. ζ. Then (f_k(z))_{k∈ℤ} ∈ AP for every z ∈ 𝔻.

*Proof.* Let w := max(1, M); then log w = log⁺ M ∈ L¹. Let O be the outer function of (H-e): it is zero-free,
|O| ≥ 1, |O*| = w a.e., and O* exists a.e. (radial limits of the conjugate Poisson integral of an L¹ function exist
a.e.). Put g_k := f_k/O, which is analytic in 𝔻. If f_k ≢ 0, then by (H-d) and |f_k*| ≤ M ≤ w a.e.,

  log|f_k(z)| ≤ P[log|f_k*|](z) ≤ P[log w](z) = log|O(z)|,

so |g_k| ≤ 1 on 𝔻; this is trivial if f_k ≡ 0. Thus g_k ∈ H^∞, ‖g_k‖_∞ ≤ 1, and g_k* = f_k*/O* a.e. For a.e. ζ,
(g_k*(ζ))_k = O*(ζ)^{-1} a^ζ ∈ AP, since O*(ζ) ≠ 0 is a constant in k. Theorem 1 with C = 1 gives (g_k(z))_k ∈ AP.
Hence (f_k(z))_k = O(z)·(g_k(z))_k ∈ AP. ∎

**Remark (the class matters: the Nevanlinna class N is not enough).** Let S_l(z) := exp(−l(1+z)/(1−z)), a singular
inner function with S_l(0) = e^{−l}, and put φ_l := e^{−l}/S_l ∈ N. Then φ_l(0) = 1, φ_l is continuous on 𝔻̄∖{1},
and |φ_l(ζ)| = e^{−l} for ζ ∈ 𝕋∖{1}, because (1+ζ)/(1−ζ) ∈ iℝ. Define f_0 := 0 and f_k := φ_{ν(k)+1} (k ≠ 0), with ν
the 2-adic valuation as in `thm:ap`. For ζ ≠ 1, f_k(ζ) = Σ_{l≥1} φ_l(ζ)·1[k ≡ 2^{l−1} mod 2^l]. This series of
2^l-periodic sequences converges uniformly because Σ e^{−l} < ∞, so (f_k(ζ))_k is limit-periodic and
sup_k |f_k(ζ)| ≤ e^{−1}. Yet f_k(0) = 1 − δ_{k0} is not AP. So the boundary data alone (even sup_k |f_k*| ≤ 1) do not
suffice. The hypothesis f_k ∈ H^∞ (or N⁺), which gives (H-d), is essential in H2. It is also implicitly essential in
H1: there ‖f_k‖_∞ ≤ C with f_k ∈ H^∞ is the same as f_k ∈ N⁺ with |f_k*| ≤ C.

### 2.2 Sharpness half

**Theorem 3.** Let Φ: [0,∞) → [0,∞) be Borel, bounded on bounded intervals (for instance nondecreasing), with
Φ(t)/t → 0 as t → ∞. Then there are f_k ∈ A(𝔻) (k ∈ ℤ) such that: (f_k(ζ))_{k∈ℤ} is limit-periodic for every ζ ∈ 𝕋;
∫ Φ(log⁺ sup_k |f_k|) dm < ∞; and (f_k(0))_k = (1 − δ_{k0})_k is not AP.

*Proof.* Let Φ*(t) := sup_{0≤s≤t} Φ(s). It is finite, nondecreasing, Φ ≤ Φ*, and Φ*(t)/t → 0: given ε, pick T with
Φ(s) ≤ εs for s ≥ T; then Φ*(t) ≤ max(Φ*(T), εt) for t ≥ T. For l ≥ 1 choose s_l ∈ (0, 4^{−l}] so small that
Φ*(t) ≤ t/(2l³) for all t ≥ 2l/s_l. Then

  s_l Φ*(2l/s_l) ≤ l^{−2}.

Put J_l := {e^{2πit} : 4^{−l} ≤ t ≤ 4^{−l} + s_l} ⊂ {e^{2πit} : 4^{−l} ≤ t ≤ 2·4^{−l}}. These arcs are pairwise disjoint
(2·4^{−l−1} < 4^{−l}) and m(J_l) = s_l. Take ψ_l ∈ C^∞(𝕋) with 0 ≤ ψ_l ≤ 1, supp ψ_l ⊂ J_l, and ψ_l = 1 on the middle
half of J_l, so ∫ψ_l dm ≥ s_l/2. Put h_l := −l + l·ψ_l/∫ψ_l dm. This is the function in the proof of `lem:outer` with
β = l, s = 0: it is smooth and real, ∫h_l dm = 0, h_l = −l off J_l, and **h_l ≤ 2l/s_l** everywhere. As in that
proof, φ_l := exp(ĥ_l(0) + 2Σ_{n≥1} ĥ_l(n) z^n) ∈ A(𝔻) has |φ_l| = e^{h_l} on 𝕋 and φ_l(0) = 1. Define f_0 := 0 and
f_k := φ_{ν(k)+1} (k ≠ 0).

The proof of `thm:ap` uses only |φ_l| = e^{−l} on 𝕋∖J_l and the disjointness of the J_l. So for every ζ ∈ 𝕋 the
sequence (f_k(ζ))_k is limit-periodic, and (f_k(0))_k = (1 − δ_{k0})_k is not AP by `lem:ap`(b).

Majorant: for ζ ∈ 𝕋, {f_k(ζ) : k ≠ 0} = {φ_l(ζ) : l ≥ 1}, since l is attained at k = 2^{l−1}. If ζ ∉ ⋃J_l, then
|φ_l(ζ)| = e^{−l} ≤ e^{−1} for all l, so log⁺ sup_k |f_k(ζ)| = 0. If ζ ∈ J_{l₀} (a unique l₀), then
sup_k |f_k(ζ)| = max(e^{h_{l₀}(ζ)}, sup_{l≠l₀} e^{−l}), so log⁺ sup_k |f_k(ζ)| = h_{l₀}(ζ)⁺ ≤ 2l₀/s_{l₀}. The function
sup_k |f_k| is a countable supremum of continuous functions, so it is Borel, and

  ∫ Φ(log⁺ sup_k |f_k|) dm ≤ Φ*(0) + Σ_l s_l Φ*(2l/s_l) ≤ Φ*(0) + Σ_l l^{−2} < ∞. ∎

*Consistency with §2.1.* For Φ(t) = t the integral must diverge, and it does: ∫_{J_l} h_l⁺ dm ≥ ∫_{J_l} h_l dm =
l(1 − s_l), so ∫ log⁺ sup_k |f_k| dm ≥ Σ_l l(1 − s_l) = ∞. (Compare the Jensen remark after `prop:apmean` in the
paper.) So within the scale ∫Φ(log⁺ sup_k |f_k*|) dm < ∞, the condition is sharp: Φ(t) = t suffices (Theorem 2),
and no Φ = o(t) does (Theorem 3).

---

## 3. H3 (Weyl / Besicovitch) — VALID

H3 does not need analyticity. For uniformly bounded harmonic f_k, (H-f) gives f_k(z) = ∫ f_k* P_z dm. So H3 is a
statement about averages of a bounded measurable family of W-AP (B-AP) sequences.

**Theorem 4 (averaging).** Let (Ω, ν) be a probability space. For each k ∈ ℤ let ω ↦ a^ω_k be measurable with
|a^ω_k| ≤ C. Suppose a^ω := (a^ω_k)_{k∈ℤ} is W-AP (resp. B-AP) for ν-a.e. ω. Put b_k := ∫ a^ω_k dν(ω) and
B_λ := ∫ c_λ(a^ω) dν(ω). Then:

* Λ₁ := {λ : ν(c_λ(a^·) ≠ 0) > 0} is countable, B_λ = 0 for λ ∉ Λ₁, and Σ_{λ∈Λ₁} |B_λ|² ≤ C²;
* for every finite F ⊂ Λ₁ and P_F := Σ_{λ∈F} B_λ e_λ,
  limsup_{L} sup_{j∈ℤ} m_{j,L}(|b − P_F|²) ≤ Σ_{λ∈Λ₁∖F} |B_λ|²
  (resp. limsup_K s_K(|b − P_F|²) ≤ Σ_{λ∈Λ₁∖F} |B_λ|²).

Hence ‖b − P_F‖_W ≤ (Σ_{Λ₁∖F} |B_λ|²)^{1/2} → 0 as F ↑ Λ₁ (resp. the same for ‖·‖_B), and b is W-AP (resp. B-AP).

*One-sided version.* Suppose instead that for ν-a.e. ω the sequence (a^ω_k)_{k≥0} is the restriction of a two-sided
W-AP (resp. B-AP) sequence. Then the same holds with sup_{j≥0} (resp. s_K^+) in place of sup_{j∈ℤ} (resp. s_K), so
‖b − P_F‖_{W+} → 0 (resp. ‖b − P_F‖_{B+} → 0). By Lemma X below, (b_k)_{k≥0} is the restriction of a two-sided W-AP
(resp. B-AP) sequence.

*Proof (W case; for B replace m_{j,L} by s_K and drop the sup over j).*
(a) Let G be the set of ω for which a^ω is W-AP, so ν(G) = 1. For ω ∈ G put a(ω,λ) := c_λ(a^ω). It exists by (B2)
(W-AP ⇒ B-AP), it is measurable in ω as a limit of s_K, and Bessel (B4) gives Σ_λ |a(ω,λ)|² ≤ C². As in Step 2 of §1,
Σ_{λ∈F} ∫|a(·,λ)|² dν ≤ C² for finite F, so Λ₁ is countable. If λ ∉ Λ₁ then a(·,λ) = 0 a.e., hence B_λ = 0. Finally
Σ_{Λ₁} |B_λ|² ≤ Σ_λ ∫|a(·,λ)|² dν ≤ C² by Cauchy–Schwarz and Tonelli.

(b) Fix a finite F ⊂ Λ₁, put p_λ := B_λ for λ ∈ F and p_λ := 0 otherwise, and let P := P_F. For (ω,ω′) ∈ G × G let
u^{ω,ω′}_k := (a^ω_k − P(k)) \overline{(a^{ω′}_k − P(k))}. By (B1), u is bounded and W-AP. By (B2),
m_{j,L}(u) → μ(ω,ω′) uniformly in j. By (B4), μ(ω,ω′) = Σ_λ (a(ω,λ) − p_λ) \overline{(a(ω′,λ) − p_λ)}, since the Bohr
coefficients of a^ω − P are a(ω,λ) − p_λ. Let ε_L(ω,ω′) := sup_j |m_{j,L}(u^{ω,ω′}) − μ(ω,ω′)|. It is measurable (a
sup over countably many j), bounded by 2(C + ‖P‖_∞)², and tends to 0 on G × G.

(c) Since b_k − P(k) = ∫ (a^ω_k − P(k)) dν(ω), Fubini gives |b_k − P(k)|² = ∫∫ u^{ω,ω′}_k dν(ω) dν(ω′), hence
m_{j,L}(|b − P|²) = ∫∫ m_{j,L}(u^{ω,ω′}) dν dν. So sup_j |m_{j,L}(|b − P|²) − ∫∫ μ dν dν| ≤ ∫∫ ε_L dν dν → 0 by
dominated convergence.

(d) Computation of ∫∫ μ, the same mechanism as Step 3 of §1. The terms of μ with λ ∉ Λ₁ are
a(ω,λ) \overline{a(ω′,λ)}, because p_λ = 0 there (F ⊂ Λ₁). For fixed ω ∈ G there are countably many such λ in σ(a^ω),
and each has a(·,λ) = 0 ν-a.e. Hence μ = μ₁ := Σ_{λ∈Λ₁} (a(ω,λ) − p_λ) \overline{(a(ω′,λ) − p_λ)} ν⊗ν-a.e. (Tonelli
applied to |μ − μ₁|). The partial sums of μ₁ are bounded by (C + (Σ_F |B_λ|²)^{1/2})² ≤ 4C². Dominated convergence and
Fubini termwise give

  ∫∫ μ dν dν = Σ_{λ∈Λ₁} |∫ (a(ω,λ) − p_λ) dν(ω)|² = Σ_{λ∈Λ₁} |B_λ − p_λ|² = Σ_{λ∈Λ₁∖F} |B_λ|².

(e) Combining (c) and (d): limsup_L sup_j m_{j,L}(|b − P|²) ≤ Σ_{Λ₁∖F} |B_λ|². Cauchy–Schwarz,
m_{j,L}(|b − P|) ≤ m_{j,L}(|b − P|²)^{1/2}, gives the bound for ‖b − P‖_W.

*One-sided.* For ω ∈ G pick a two-sided W-AP extension ã^ω. Without loss of generality |ã^ω| ≤ C: replace ã^ω by
φ∘ã^ω, where φ is the radial retraction onto {|w| ≤ C}. This is still W-AP, since ‖φ∘ã − φ∘P‖_W ≤ ‖ã − P‖_W and
φ∘P ∈ AP by (A1), and it still extends a^ω. The extension is used only pointwise in ω, so no measurable selection is
needed. The coefficient a(ω,λ) := lim_K s_K^+(a^ω e_{−λ}) = c_λ(ã^ω) by (B2) is computed from one-sided data, so it is
measurable. For windows with j ≥ 0 (resp. initial windows [0,K]), m_{j,L}(u^{ω,ω′}) is computed from one-sided data
and equals the same mean of ũ^{ω,ω′}, which is built from ã^ω and ã^{ω′}. (B2) and (B4) applied to ũ give the same μ.
Steps (b)–(e) then go through verbatim. ∎

**Lemma X (one-sided extension).** Let a = (a_k)_{k≥0} with |a_k| ≤ A.
(W) If for every ε > 0 there is a t.p. P with ‖a − P‖_{W+} ≤ ε, then a is the restriction of a two-sided W-AP
sequence ã with |ã| ≤ A.
(B) If for every ε > 0 there is a t.p. P with ‖a − P‖_{B+} ≤ ε, then a is the restriction of a two-sided B-AP
sequence ã with |ã| ≤ A.
The converses are immediate (‖ã − P‖_{W+} ≤ ‖ã − P‖_W and ‖ã − P‖_{B+} ≤ 2‖ã − P‖_B). So, for bounded sequences, the
paper's "restriction" definition of one-sided W-AP / B-AP coincides with the intrinsic one-sided definition.

*Proof of (W): shift by common almost periods.* Choose t.p. P_n with ‖a − P_n‖_{W+} ≤ 4^{−n}.

*Common almost periods.* Let λ_1, …, λ_J be the frequencies of P_1, …, P_n, and let Q₀ ≥ 1 and δ > 0. By Dirichlet's
theorem (as in `lem:ap`(b)), for each N there is 1 ≤ r ≤ N^J with ‖rλ_i/2π‖ ≤ 1/N for all i. Then q := Q₀r ≥ Q₀
satisfies |e^{iqλ_i} − 1| ≤ 2πQ₀/N ≤ δ once N ≥ 2πQ₀/δ. Consequently
sup_k |P_m(k+q) − P_m(k)| ≤ δ·Σ|coefficients of P_m|.

So we can choose q₀ := 0 and q_n ≥ 2q_{n−1} + 1 with sup_k |P_m(k+q_n) − P_m(k)| ≤ 4^{−n} for all m ≤ n. Define
ã_k := a_k for k ≥ 0, and ã_k := a_{k+q_n} for −q_n ≤ k < −q_{n−1} (n ≥ 1). Since k + q_n ∈ [0, q_n − q_{n−1}), ã is
well defined and |ã| ≤ A. The blocks [−q_n, −q_{n−1}) have lengths ≥ 2^{n−1}.

Fix m and ε > 0. Let η(ℓ) := sup_{j≥0} m_{j,ℓ}(|a − P_m|), choose ℓ* with η(ℓ) ≤ 4^{−m} + ε for ℓ ≥ ℓ*, and let
D := A + ‖P_m‖_∞. A window I = [j, j+L) splits into consecutive pieces I ∩ [−q_n, −q_{n−1}) and I ∩ [0,∞). All
pieces except the leftmost and rightmost are full blocks. The estimates are:

* On a piece I_n in block n ≥ m: |ã_k − P_m(k)| ≤ |a_{k+q_n} − P_m(k+q_n)| + 4^{−n}, and I_n + q_n ⊂ [0,∞) is an
  interval, so Σ_{I_n} |ã − P_m| ≤ |I_n|(η(|I_n|) + 4^{−n}). The piece I ∩ [0,∞) is handled directly by η.
* Every piece of length ≥ ℓ* lying in [0,∞) or in a block n ≥ m contributes ≤ |piece|·(2·4^{−m} + ε).
* The blocks n < m have total length q_{m−1} and contribute ≤ q_{m−1}D.
* At most 2 + (log₂ ℓ* + 1) pieces are shorter than ℓ*: the two end pieces, plus full blocks of length < ℓ*. They
  contribute ≤ (log₂ ℓ* + 3)ℓ*D.

Hence m_{j,L}(|ã − P_m|) ≤ 2·4^{−m} + ε + [(log₂ ℓ* + 3)ℓ* + q_{m−1}]D/L for every j. So ‖ã − P_m‖_W ≤ 2·4^{−m} + ε
for every ε, i.e. ‖ã − P_m‖_W ≤ 2·4^{−m} → 0.

*Proof of (B): blocks of trigonometric polynomials.* Choose t.p. P_n with ‖a − P_n‖_{B+} ≤ 4^{−n}, and let φ be the
radial retraction onto {|w| ≤ A}.

*Uniform window lengths.* For m ≤ n, v_{n,m} := |φ∘P_n − P_m| ∈ AP by (A1). By (A2) choose ℓ_n with
m_{j,ℓ}(v_{n,m}) ≤ M(v_{n,m}) + 4^{−n} for all j ∈ ℤ, all ℓ ≥ ℓ_n and all m ≤ n.

*Bound on the means.* For n ≥ m,
M(v_{n,m}) ≤ M|P_n − P_m| + M((|P_m| − A)⁺) ≤ (4^{−n} + 4^{−m}) + 4^{−m} ≤ 3·4^{−m}.
This uses that M equals the one-sided mean on AP, the triangle inequality for ‖·‖_{B+}, and
(|P_m(k)| − A)⁺ ≤ |P_m(k) − a_k| for k ≥ 0.

*Construction.* Let D_n := A + max_{m≤n} ‖P_m‖_∞, and choose 0 = N₀ < N₁ < … with N_n − N_{n−1} ≥ ℓ_n and
N_{n−1} ≥ 4^n ℓ_n D_n (n ≥ 2). Put ã_k := a_k for k ≥ 0, and ã_k := φ(P_n(k)) for −N_n ≤ k < −N_{n−1}.

*Estimate.* Fix m. For N_{r−1} ≤ K < N_r with r > m, split Σ_{k=−K}^{−1} |ã_k − P_m(k)| by blocks:

* blocks n < m contribute ≤ N_{m−1}D_m;
* each full block m ≤ n < r has length ≥ ℓ_n and contributes ≤ (N_n − N_{n−1})·4·4^{−m};
* the partial block r contributes ≤ (K − N_{r−1})·4·4^{−m} if its length is ≥ ℓ_r, and otherwise
  ≤ ℓ_r D_r ≤ 4^{−r} N_{r−1} ≤ 4^{−r} K.

Also Σ_{k=0}^K |a_k − P_m(k)| ≤ (K+1)(4^{−m} + o(1)). Dividing by 2K+1 and letting K → ∞ (so r → ∞) gives
‖ã − P_m‖_B ≤ 3·4^{−m} → 0. ∎

**Corollary 5 (H3).** Let f_k (k ∈ ℤ, or k ∈ ℕ₀) be harmonic on 𝔻 with sup_k sup_𝔻 |f_k| ≤ C; in particular, this
covers f_k ∈ H^∞ with ‖f_k‖_∞ ≤ C. Suppose that for a.e. ζ ∈ 𝕋 the boundary sequence (f_k*(ζ))_k is W-AP (resp.
B-AP); in the one-sided case this means the restriction of a two-sided one, as in the paper. Then for every z ∈ 𝔻 the
sequence (f_k(z))_k is W-AP (resp. B-AP), in the same sense; in particular this holds for (f_k(0))_k.

*Proof.* By (H-f), f_k(z) = ∫ f_k* P_z dm, and P_z dm is a probability measure equivalent to m (P_z > 0). Apply
Theorem 4 (two-sided), or its one-sided version together with Lemma X, with a^ζ_k = f_k*(ζ) and |a^ζ_k| ≤ C. ∎

*Remarks.*
1. The proof also identifies the Bohr coefficients, c_λ((f_k(z))_k) = ∫ c_λ(a^ζ) P_z(ζ) dm(ζ), and gives Parseval
   M|(f_k(z))_k|² = Σ_λ |c_λ|². In the harmonic family z^k, z̄^{|k|} all B_λ vanish and the centre sequence δ_{k0} is
   W-null, consistent with Theorem 4.
2. The uniform bound cannot be dropped (`prop:apmean`).
3. Corollary 5 covers the "uniformly bounded versions with k ≥ 0 for the notions of Weyl and Besicovitch" that the
   paper's Scope and novelty lists as open, and it covers k ∈ ℤ as well.

---

## 4. Notes for the coordinator and the auditor

**Cited, not reproved.**
* (A5), the approximation theorem (Bohr; Bochner–Fejér).
* The H^∞ and harmonic facts (H-a)–(H-f).
* Dirichlet's simultaneous approximation theorem.
* Stone–Weierstrass, used in (A1).

Everything else is proved above: (A1)–(A3), (A6), (A7), (B1)–(B4) with short proofs, and the main steps in full.

**What to check hardest.**
1. H1, Steps 3–4: the sign in (A6), which `code_blind_N231/check_bilinear_parseval.py` also confirms numerically;
   the joint measurability of ρ; and the Tonelli argument showing ρ″ = 0 a.e. on 𝕋².
2. The two uses of analyticity in Step 4, which are exactly where the harmonic family breaks (§1.1).
3. Lemma X: the window bookkeeping in case (W), and the choice N_{n−1} ≥ 4^n ℓ_n D_n in case (B).

**Hypothesis fine print.**
* The positive half of H2 needs f_k ∈ H^∞ (or N⁺). It is false for the Nevanlinna class even with sup_k |f_k*| ≤ 1
  (Remark in §2.1).
* Theorem 3 assumes Φ Borel and bounded on bounded intervals, which covers every nondecreasing Φ. For Φ with
  non-integrable interior singularities the construction would need modification, since log⁺ sup_k |f_k| is
  continuous on each J_l and crosses every level between 0 and its maximum.
* H3 needs no analyticity and holds at every z ∈ 𝔻.

**Consequences, if confirmed.** H1 contradicts the status recorded in W001-Q3 ("STILL OPEN in its natural form") and
in the paper's Scope and novelty ("remains open as far as we know"). Corollary 5 likewise settles the uniformly
bounded one-sided Weyl and Besicovitch versions listed there as open. Both texts would then need revision; I did not
edit them. No literature search was done in this role.

**Comparison with the written proof.** Not performed, because the constructor file is outside my reading permission.
My reconstruction is self-contained.

## Verdicts (level 1)

* **H1: VALID.** Independent complete proof (§1). The key idea is the bilinear correlation at two independent
  boundary points plus restriction to the diagonal, which forces all boundary spectra into a fixed countable set.
* **H2: VALID.** The positive half reduces to H1 by dividing by an outer majorant (§2.1; needs f_k ∈ H^∞/N⁺). The
  sharpness half uses the paper's 2-adic outer-function construction with very short arcs (§2.2).
* **H3: VALID.** The averaging theorem for W/B almost periodicity (§3), via a double integral over (ζ, ξ) in which
  ζ-dependent frequencies cancel. The one-sided case needs the extension Lemma X. No analyticity is needed.

