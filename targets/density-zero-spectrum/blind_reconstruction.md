STATUS (2026-12-08 06:40 UTC, blind reconstructor, level 1): COMPLETE. D1 VALID · D2 VALID · D3 VALID · D4 VALID. Each claim was
reconstructed with an independent complete proof (§§1–3). For D2 and D3 the growth hypotheses ((L2), resp. sup_J (k_J/W_J)e^{−TJ^{2d}} = ∞)
are never used: the conclusions follow from Benedicks' periodization argument plus an elementary nested-interval lemma, assuming
only k_1 ≥ 9W and k_{j+1} ≥ (4d+1)k_j. In D4 the ℚ-independence is never used ((S1) alone suffices). No Turán/Nazarov-type inequality
is used anywhere. Level 1 does not allow comparison with the written proofs (constructor_A.md is forbidden); see §7.

# Blind reconstruction (level 1) — target density-zero-spectrum, claims D1–D4

Reading record. Read: `targets/ROLES.md`, `targets/density-zero-spectrum/blind_statements.md`, `NOTE.md` lines 1–153 (§§1–5 only).
Not opened: `constructor_A.md`, `code_A/`, NOTE §6, `AUDIT.md`, `audit_hostile.md` (both appeared in the folder during this run), any
other audit file. Literature: no download was needed; the only external facts used are textbook facts (Plancherel on ℝ and on compact
abelian groups, Fourier uniqueness in L¹, the π–λ theorem, Paley–Wiener functions are entire).

## Verdict table

| Claim | Verdict | Key idea |
|---|---|---|
| D1 (indicators, separated Λ) | **VALID** | Because Λ+Λ is separated, the identity 1_S = 1_S², i.e. F̂ = F̂*F̂, splits into exact *block equations* Σ_{λ1+λ2=γ} f_{λ1}f_{λ2} = f_γ for the Paley–Wiener amplitudes f_λ. Lifting to the compact dual group K of ⟨Λ⟩, the function Φ_x = Σ_λ f_λ(x)χ_λ is an idempotent (an indicator) of L²(K) for *every* x. The map x ↦ Φ_x is Lipschitz in L²(K). For indicators the L¹ distance is the *square* of the L² distance, so ‖Φ_x−Φ_y‖_{L¹} ≤ C(x−y)², which forces Φ_x to be constant in x. Then each f_λ is a constant function in L²(ℝ), hence 0. Second part: (S1) gives Λ∪(Λ+Λ) = Λ_{2A}, which is >4W-separated, and (S2) gives D* = 0 (cluster count). |
| D2 (Λ = {0,±k_j}) | **VALID**; (L2) is superfluous | Nested intervals give P with 0 < P ≤ 1/(8W) and ‖Pk_j‖ ≤ 1/8 for all j. Then ‖Pq‖ ≤ 1/4 on Q = Λ+[−W,W], so Q has *periodic gaps* (period 1/P). Benedicks' periodization (for a.e. t the fibre of S is finite, and a trigonometric polynomial vanishing on a set of positive measure is 0) gives F = 0. Density zero follows from lacunarity alone. |
| D3 (bounded total degree d) | **VALID**; the growth condition is superfluous | The same argument with ‖Pk_j‖ ≤ 1/(8d), which gives ‖Pλ‖ ≤ 1/8 on Λ^{[d]}. Density zero: there is one cluster of ≤ (2J−1)^d intervals per window of length k_J/2. |
| D4 (no zero divisors) | **VALID**; ℚ-independence is superfluous | FG = 0 splits into block equations (Λ+Λ is separated). Lifted to 𝕋^ℕ this reads Φ_xΨ_x = 0. A function on 𝕋^ℕ with box spectrum vanishes either on a null set or a.e. (Kolmogorov 0–1 law). The amplitudes are entire, so F = 0 or G = 0. Recurrence: apply this to F and F(·+s), resp. F and F(s−·). |

## 0. Conventions and standard tools

Notation: e_γ(x) := e^{2πiγx}; ‖t‖ := dist(t, ℤ); I_λ := λ + [−W, W]; PW_W := {g ∈ L²(ℝ): ĝ = 0 a.e. off [−W, W]}. A set is
"δ-separated" if |x − y| ≥ δ for all distinct points x, y of the set. For a Riesz skeleton the indices are j ≥ 1, with r_1 = 0 and C_1 = 1. (If indices
start at 0, read (S1) also for J = 0, i.e. k_0 > 4W.)

**(F1) Paley–Wiener blocks.** Every g ∈ PW_W has the continuous representative g(x) = ∫_{−W}^{W} ĝ(ξ)e^{2πixξ}dξ. This extends to an entire
function, so a nonzero g ∈ PW_W has a discrete (hence countable) real zero set. Moreover
  sup_ℝ |g| ≤ ‖ĝ‖_{L¹} ≤ (2W)^{1/2}‖g‖₂,   |g(x) − g(y)| ≤ 2πW|x−y| ‖ĝ‖_{L¹} ≤ 2πW(2W)^{1/2}‖g‖₂ |x − y|.

**(F2) Products.** For u, v ∈ L²(ℝ) we have uv ∈ L¹ and (uv)^(ξ) = (û*v̂)(ξ) = ∫ û(η)v̂(ξ−η)dη for every ξ (Parseval applied to u and \bar v e_ξ).

**(F3) Block decomposition.** Let Λ be 2W-separated, so that Λ is countable and the I_λ overlap at most at endpoints. Let F ∈ L²(ℝ) with
F̂ = 0 a.e. off Q := Λ + [−W, W]. Define the *amplitudes* f_λ ∈ PW_W by f̂_λ(ξ) := F̂(ξ + λ)1_{[−W,W]}(ξ), and put F_λ := e_λ f_λ, so that
F̂_λ = F̂1_{I_λ}. Then F = Σ_λ F_λ in L² (orthogonal sum), Σ_λ ‖f_λ‖₂² = ‖F‖₂², and by (F1) Σ_λ |f_λ(x)|² ≤ 2W‖F‖₂² for **every** x ∈ ℝ.
Finally F = 0 iff all f_λ = 0.

**Lemma A (convolution blocks).** Let Λ be 2W-separated and let Λ+Λ be 4W-separated. Let F, G ∈ L² have F̂, Ĝ = 0 a.e. off Q, with
amplitudes (f_λ), (g_λ). For μ ∈ Λ+Λ put
  h_μ(x) := Σ_{(λ1,λ2) ∈ Λ², λ1+λ2 = μ} f_{λ1}(x) g_{λ2}(x),   H_μ := (e_μ h_μ)^.
Then:
- (a) the series converges absolutely and uniformly on ℝ and in L¹(ℝ); h_μ is continuous and h_μ ∈ L¹ ∩ L^∞ ⊂ L²;
- (b) H_μ is continuous and vanishes outside μ + [−2W, 2W], including at its two endpoints;
- (c) (FG)^(ξ) = Σ_{μ ∈ Λ+Λ} H_μ(ξ) for every ξ, with at most one nonzero term for each ξ;
- (d) (FG)^ = H_μ on μ + (−2W, 2W). If (FG)^ ≡ 0, then h_μ ≡ 0 for every μ ∈ Λ+Λ.

*Proof.* (a) Cauchy–Schwarz and (F1) give Σ_{λ1} ‖f_{λ1}g_{μ−λ1}‖₁ ≤ Σ_{λ1} ‖f_{λ1}‖₂‖g_{μ−λ1}‖₂ ≤ ‖F‖₂‖G‖₂ and
Σ_{λ1} sup|f_{λ1}g_{μ−λ1}| ≤ 2W‖F‖₂‖G‖₂ (terms with μ − λ1 ∉ Λ are absent).
(b) By (F2), each term e_μ f_{λ1}g_{λ2} = F_{λ1}G_{λ2} has Fourier transform F̂_{λ1}*Ĝ_{λ2}, a continuous function supported in
I_{λ1} + I_{λ2} = μ + [−2W, 2W]. The Fourier transform is continuous from L¹ to (C_0, sup), so H_μ = Σ F̂_{λ1}*Ĝ_{λ2} uniformly. Hence H_μ is
continuous with support in μ + [−2W, 2W], and by continuity it vanishes at the endpoints.
(c) Fix ξ. For a.e. η, F̂(η) = Σ_λ F̂_λ(η) and Ĝ(ξ−η) = Σ_λ Ĝ_λ(ξ−η), each with at most one nonzero term. Hence
Σ_{λ1,λ2} |F̂_{λ1}(η)||Ĝ_{λ2}(ξ−η)| = |F̂(η)||Ĝ(ξ−η)|, whose η-integral is ≤ ‖F‖₂‖G‖₂. Fubini–Tonelli (counting measure × Lebesgue) gives
(F̂*Ĝ)(ξ) = Σ_{λ1,λ2} (F̂_{λ1}*Ĝ_{λ2})(ξ), absolutely convergent. Regrouping by μ = λ1+λ2 gives Σ_μ H_μ(ξ). Since Λ+Λ is 4W-separated, the
intervals μ + [−2W, 2W] overlap at most at endpoints, where the H_μ vanish by (b).
(d) The first statement follows from (c). If (FG)^ ≡ 0, then H_μ = 0 on μ + (−2W, 2W), hence on ℝ by (b). So (e_μh_μ)^ = 0, which gives
h_μ = 0 a.e. (Fourier uniqueness in L¹), and h_μ ≡ 0 by continuity. ∎

*Where the separation enters.* Lemma A is the only place where the additive separation of Λ+Λ is used in D1 and D4. It guarantees that the
pieces of F̂*Ĝ coming from different sums μ do not overlap, so the single frequency-side equation splits into one exact equation per μ.
No uniqueness of the representations λ1+λ2 = μ is needed here.

## 1. Claim D1

**Theorem 1.1.** Let W > 0 and Λ ⊂ ℝ with Λ ∪ (Λ+Λ) 4W-separated. If S ⊂ ℝ is measurable, |S| < ∞ and spec 1_S ⊂ Λ + [−W, W], then |S| = 0.

*Proof.* Put F := 1_S ∈ L¹ ∩ L². Then F̂ ∈ C_0 and F̂ = 0 off Q := Λ + [−W, W] (F̂ vanishes off its closed support). Both Λ and Λ+Λ are
4W-separated. Let (f_λ) be the amplitudes from (F3), and put f_γ := 0 for γ ∈ ℝ ∖ Λ.

*Step 1 (block equations).* Since F² = F, (F2) gives F̂ = (F·F)^ = F̂*F̂. Apply Lemma A with G = F, so that h_μ = Σ_{λ1+λ2=μ} f_{λ1}f_{λ2}.
We claim that for **every** x ∈ ℝ and γ ∈ ℝ,

  (1.1)  Σ_{λ1,λ2 ∈ Λ, λ1+λ2 = γ} f_{λ1}(x) f_{λ2}(x) = f_γ(x).

- *Case γ =: μ ∈ Λ+Λ.* For ν ∈ Λ, I_ν meets μ + (−2W, 2W) only if |ν − μ| < 3W, i.e. (by 4W-separation of Λ∪(Λ+Λ)) only if ν = μ. Since F̂
  vanishes off Q, on μ + (−2W, 2W) we have F̂ = F̂1_{I_μ} = (e_μf_μ)^ if μ ∈ Λ, and F̂ = 0 = (e_μf_μ)^ if μ ∉ Λ. By Lemma A(d), F̂ = F̂*F̂ =
  (e_μh_μ)^ on μ + (−2W, 2W). Both (e_μh_μ)^ and (e_μf_μ)^ vanish a.e. outside μ + [−2W, 2W] (Lemma A(b); I_μ ⊂ μ + [−2W, 2W]). Therefore
  (e_μh_μ)^ = (e_μf_μ)^ a.e. on ℝ. Both e_μh_μ and e_μf_μ lie in L² (Lemma A(a), (F3)), so Plancherel gives h_μ = f_μ a.e., and hence
  everywhere since both are continuous.
- *Case γ ∈ Λ ∖ (Λ+Λ).* The left side of (1.1) is an empty sum. On I_γ every H_μ (μ ∈ Λ+Λ) vanishes: H_μ is supported in μ + [−2W, 2W],
  vanishes at its endpoints, and |γ − μ| ≥ 4W > 3W. By Lemma A(c), F̂ = F̂*F̂ = 0 on I_γ, i.e. f_γ = 0.
- *Case γ ∉ Λ ∪ (Λ+Λ).* Both sides vanish.

*Step 2 (lifting to a compact group).* Let Γ ⊂ ℝ be the subgroup generated by Λ, with the discrete topology; it is countable. Let K := Γ̂
be its compact dual with Haar probability measure m, and χ_γ(θ) := θ(γ). The characters {χ_γ}_{γ∈Γ} form an orthonormal basis of L²(K),
and an L¹(K) function whose Fourier coefficients all vanish is 0 a.e. For x ∈ ℝ put c_x(γ) := f_γ(x) (γ ∈ Γ). Then c_x ∈ ℓ²(Γ) with
‖c_x‖² ≤ 2W|S| by (F3). Let Φ_x := Σ_γ c_x(γ)χ_γ ∈ L²(K). Then Φ_x² ∈ L¹(K), and by Parseval its γ-th Fourier coefficient is
Σ_{α∈Γ} c_x(α)c_x(γ−α) = Σ_{λ1+λ2=γ} f_{λ1}(x)f_{λ2}(x), which equals c_x(γ) by (1.1). Hence Φ_x² = Φ_x m-a.e., i.e. Φ_x = 1_{E_x} a.e. for
a measurable E_x ⊂ K. This holds for every x ∈ ℝ.

*Step 3 (a Lipschitz path of idempotents is constant).* For x, y ∈ ℝ, Φ_x − Φ_y takes values in {−1, 0, 1} a.e. So by Plancherel and (F1),

  ‖Φ_x − Φ_y‖_{L¹(K)} = ‖Φ_x − Φ_y‖²_{L²(K)} = Σ_λ |f_λ(x) − f_λ(y)|² ≤ 8π²W³|x−y|² Σ_λ ‖f_λ‖₂² = 8π²W³|S| |x − y|².

Divide [x, y] into N equal parts. The triangle inequality in L¹(K) gives ‖Φ_x − Φ_y‖₁ ≤ N·8π²W³|S|(|x−y|/N)² → 0 as N → ∞. So Φ_x = Φ_y,
i.e. f_λ(x) = f_λ(y) for all λ ∈ Λ and all x, y. A constant function in L²(ℝ) is 0, so every f_λ = 0, F = 0, and |S| = ‖F‖₂² = 0. ∎

*Remarks.*
- (i) |S| < ∞ is used only through 1_S ∈ L².
- (ii) The separation is used only in Step 1, through Lemma A. The proof needs only three properties: Λ is 2W-separated, Λ+Λ is
  4W-separated, and |ν − μ| ≥ 3W for ν ∈ Λ, μ ∈ Λ+Λ, ν ≠ μ.
- (iii) Coincidences λ1+λ2 = λ1'+λ2' are allowed; Γ absorbs them.

**Proposition 1.2 (Riesz skeletons).** Let Λ be a Riesz skeleton satisfying (S1).
- (i) Λ ⊂ Λ+Λ = Λ_{2A} := {Σ n_jk_j : |n_j| ≤ 2A_j, n finitely supported}. The map n ↦ Σ n_jk_j is injective on Box_{2A} := {n: |n_j| ≤ 2A_j},
  and distinct points of Λ_{2A} are > 4W apart. In particular Λ ∪ (Λ+Λ) is 4W-separated, so Theorem 1.1 applies.
- (ii) If also (S2) holds, then D*(Λ + [−W, W]) = 0. Quantitatively, |Q ∩ I| ≤ 4WC_J whenever |I| = k_J/4, and D*(Q) ≤ 32WC_J/k_J for
  every J ≥ 1.
- (iii) For every W > 0 and every sequence (A_j) ⊂ ℕ there are k_j satisfying (S1) and (S2), for example k_J := 4(r_J + W) + J·C_J
  (recursively).

*Proof.* (S1) gives k_{J+1} > 4(r_{J+1} + W) ≥ 4A_Jk_J ≥ 4k_J, so (k_j) is increasing.
(i) Since 0 ∈ Λ, Λ ⊂ Λ+Λ. Also Λ+Λ = Λ_{2A}, because every n with |n_j| ≤ 2A_j splits as m + m' with |m_j|, |m'_j| ≤ A_j. If n ≠ n' ∈ Box_{2A},
let J be the largest index with n_J ≠ n'_J. Then |Σ(n_j − n'_j)k_j| ≥ k_J − Σ_{j<J} 4A_jk_j = k_J − 4r_J > 4W.
(ii) Fix J ≥ 1. Write Λ = Λ_{<J} + T_J, where Λ_{<J} := {Σ_{j<J} m_jk_j : |m_j| ≤ A_j} ⊂ [−r_J, r_J] has ≤ C_J points and
T_J := {Σ_{j≥J} m_jk_j : |m_j| ≤ A_j}. Two distinct t, t' ∈ T_J differ by Σ_{j≥J} n_jk_j with |n_j| ≤ 2A_j. If J' ≥ J is the top index, then
|t − t'| ≥ k_{J'} − 2r_{J'} > k_{J'}/2 ≥ k_J/2. So Q is the union over t ∈ T_J of the pieces t + Λ_{<J} + [−W, W]; each piece has measure
≤ 2WC_J and lies in t + [−(r_J+W), r_J+W]. If |I| = k_J/4, the t whose piece meets I lie in an interval of length < k_J/4 + k_J/2 = 3k_J/4
(since r_J + W < k_J/4). Such an interval contains at most two points of T_J, because three points would span more than k_J. Hence
|Q ∩ I| ≤ 4WC_J. With R_J := k_J/8 and R ≥ R_J, an interval of length 2R is covered by ⌈R/R_J⌉ ≤ 2R/R_J intervals of length 2R_J, so
D_Q(R) ≤ (2R/R_J)·4WC_J/(2R) = 32WC_J/k_J. Thus limsup_{R→∞} D_Q(R) ≤ 32WC_J/k_J for every J, and this tends to 0 by (S2), so
D*(Q) = 0. (The existence of the limit D*, by Fekete's lemma as in NOTE §2, is not needed.)
(iii) k_J > 4(r_J + W), and C_J/k_J ≤ 1/J → 0. ∎

**Conclusion D1: VALID.** No indicator of a set of positive finite measure has spectrum in Λ + [−W, W] when Λ ∪ (Λ+Λ) is 4W-separated
(in particular for skeletons with (S1)), although such Q can have D*(Q) = 0 (with (S1)–(S2)).

## 2. Claims D2 and D3

**Lemma 2.1 (Benedicks' periodization).** Let F ∈ L²(ℝ) vanish a.e. outside S, with |S| < ∞. Let c > 0 and let G ⊂ [0, c) be measurable
with |G| > 0, such that F̂(ξ + nc) = 0 for all ξ ∈ G and n ∈ ℤ. Then F = 0 a.e.

*Proof.* F ∈ L¹ (‖F‖₁ ≤ |S|^{1/2}‖F‖₂), so F̂ is continuous. Modify F on a null set so that F = 0 everywhere off S, and put P := 1/c.
(i) By Tonelli, ∫_0^P Σ_m |F(t+mP)| dt = ‖F‖₁ < ∞ and ∫_0^P #{m : t + mP ∈ S} dt = |S| < ∞. So for t outside a null set N_0 ⊂ [0, P),
Σ_m |F(t+mP)| < ∞ and M(t) := {m : F(t+mP) ≠ 0} ⊂ {m : t + mP ∈ S} is finite.
(ii) For t ∈ [0, P) ∖ N_0 and ξ ∈ ℝ put T(t, ξ) := Σ_m F(t+mP)e^{−2πi(t+mP)ξ} = e^{−2πitξ}p_t(ξ), where
p_t(ξ) := Σ_{m∈M(t)} F(t+mP)e^{−2πimPξ} is a trigonometric polynomial of period c. T is jointly measurable, and
|T(t, ξ)| ≤ Σ_m |F(t+mP)|.
(iii) Fix ξ and n ∈ ℤ. Dominated convergence and the substitution x = t + mP (using e^{−2πint/P} = e^{−2πinx/P}) give
(1/P)∫_0^P T(t, ξ)e^{−2πint/P} dt = (1/P)∫_ℝ F(x)e^{−2πix(ξ+n/P)} dx = (1/P)F̂(ξ + nc).
(iv) For ξ ∈ G all these coefficients vanish, so T(·, ξ) = 0 a.e. on [0, P) (uniqueness for L¹(0, P)). By Tonelli on [0, P) × G, for a.e. t
we get T(t, ξ) = 0 for a.e. ξ ∈ G, i.e. p_t vanishes a.e. on G. A nonzero trigonometric polynomial has finitely many zeros in a period
[0, c), and |G| > 0; so p_t ≡ 0, i.e. F(t + mP) = 0 for all m.
(v) Hence F(t + mP) = 0 for a.e. t ∈ [0, P) and all m ∈ ℤ, i.e. F = 0 a.e. ∎

**Lemma 2.2 (choice of the period; nested intervals).** Let d ≥ 1, W > 0, η := 1/(8d), and let (k_j)_{j≥1} be a finite or infinite
sequence of positive reals with k_1 ≥ 9W and k_{j+1} ≥ (4d+1)k_j for all j. Then there is P ∈ (0, 1/(8W)] with ‖Pk_j‖ ≤ η for all j.

*Proof.* The set V_j := {P : ‖Pk_j‖ ≤ η} = ∪_{n∈ℤ} [(n−η)/k_j, (n+η)/k_j] has closed components of length 2η/k_j, with period 1/k_j.
*Claim:* every closed interval [a, a+L] with L ≥ (1+2η)/k_j contains a component of V_j. Indeed, let n be the least integer with
(n−η)/k_j ≥ a. Then (n−η)/k_j < a + 1/k_j, so (n+η)/k_j < a + (1+2η)/k_j ≤ a + L.
Start with I_1 := [(1−η)/k_1, (1+η)/k_1], a component of V_1. It lies in (0, 1/(8W)] because η ≤ 1/8 and (1+η)/k_1 ≤ (9/8)/k_1 ≤ 1/(8W).
Given a component I_j of V_j (length 2η/k_j), the inequality 2η/k_j ≥ (1+2η)/k_{j+1} is equivalent to k_{j+1} ≥ (1 + 1/(2η))k_j = (4d+1)k_j.
So by the claim, I_j contains a component I_{j+1} of V_{j+1}. The I_j are nested nonempty compact intervals, and any P ∈ ∩_j I_j works. ∎

**Theorem 2.3.** Let d, W and (k_j) be as in Lemma 2.2. Put Λ^{[d]} := {Σ_j m_jk_j : m ∈ ℤ^{(ℕ)}, Σ_j |m_j| ≤ d} and Q := Λ^{[d]} + [−W, W]. If
F ∈ L²(ℝ) vanishes a.e. off a set of finite measure and spec F ⊂ Q, then F = 0.

*Proof.* Take P from Lemma 2.2 and put c := 1/P. For λ = Σ m_jk_j ∈ Λ^{[d]}, ‖Pλ‖ ≤ Σ|m_j|‖Pk_j‖ ≤ dη = 1/8 (using ‖a+b‖ ≤ ‖a‖+‖b‖ and
‖ma‖ ≤ |m|‖a‖). Hence ‖Pq‖ ≤ 1/8 + PW ≤ 1/4 for every q ∈ Q. Let G := {ξ ∈ [0, c) : Pξ ∈ (1/4, 3/4)}, so |G| = c/2 > 0. For ξ ∈ G and n ∈ ℤ,
‖P(ξ + nc)‖ = ‖Pξ‖ > 1/4. So ξ + nc ∉ Q ⊇ spec F, and F̂(ξ + nc) = 0. Lemma 2.1 gives F = 0. ∎

In words: Q ∩ (c·(1/4, 3/4) + cℤ) = ∅, so Q has periodic gaps, and Benedicks' argument applies.

**Uniqueness parts of D2 and D3.**
- D2 is the case d = 1, since Λ = {0} ∪ {±k_j} = Λ^{[1]}. (L1) with j = 0 gives k_1 ≥ 32W ≥ 9W; with j ≥ 1 it gives k_{j+1} ≥ 32k_j ≥ 5k_j.
- D3: the growth hypothesis (for j ≥ 0, k_0 = 0, as in D2) gives k_1 ≥ 32dW ≥ 9W and k_{j+1} ≥ 32dk_j ≥ (4d+1)k_j. If it is assumed only
  for j ≥ 1, see Remark 2.5(c).

So Theorem 2.3 proves both. Neither (L2) nor sup_J (k_J/W_J)e^{−TJ^{2d}} = ∞ is used.

**Proposition 2.4 (density parts of D2 and D3).** Let d ≥ 1, W > 0, and 0 < k_1 < k_2 < … with k_{j+1} ≥ 32d(s_j + W) for all j ≥ 1, where
s_j := Σ_{i≤j} k_i. Let Q := Λ^{[d]} + [−W, W]. Then for every J ≥ 2 and every interval I with |I| = k_J/2 we have
|Q ∩ I| ≤ 2W(2J−1)^d. Consequently D*(Q) ≤ 8W(2J−1)^d/k_J for every J ≥ 2, so D*(Q) = 0.

*Proof.* Fix J ≥ 2. The set L_J := {Σ_{j<J} m_jk_j : Σ|m_j| ≤ d} has ≤ (2J−1)^d points (each is a sum of d elements of
{0, ±k_1, …, ±k_{J−1}}) and lies in [−ds_{J−1}, ds_{J−1}]. Put T_J := {Σ_{j≥J} m_jk_j : Σ|m_j| ≤ d}; every λ ∈ Λ^{[d]} splits as ℓ + t with
ℓ ∈ L_J and t ∈ T_J. Two distinct t, t' ∈ T_J differ by Σ_{j≥J} n_jk_j with Σ|n_j| ≤ 2d. If J' ≥ J is the top index, then
|t − t'| ≥ k_{J'} − 2ds_{J'−1} ≥ (15/16)k_{J'} ≥ (15/16)k_J, using k_{J'} ≥ 32ds_{J'−1}. Put ρ := ds_{J−1} + W ≤ k_J/32. Then Q is the union
over t ∈ T_J of the pieces t + L_J + [−W, W] ⊂ t + [−ρ, ρ]. If |I| = k_J/2, the t whose piece meets I lie in an interval of length
≤ 9k_J/16 < 15k_J/16, so there is at most one such t, and |Q ∩ I| ≤ 2W(2J−1)^d. As in Prop. 1.2(ii) (with R_J := k_J/4),
D_Q(R) ≤ 2W(2J−1)^d/R_J = 8W(2J−1)^d/k_J for R ≥ R_J, so limsup_{R→∞} D_Q(R) ≤ 8W(2J−1)^d/k_J. Finally k_J ≥ (32d)^{J−2}k_2
grows exponentially, so the bound tends to 0. ∎

(For D2 and D3 the hypothesis of Prop. 2.4 is exactly (L1), resp. the stated growth condition.)

**Remark 2.5.**
- (a) *Hypotheses actually used.* Uniqueness needs only k_1 ≥ 9W and k_{j+1} ≥ (4d+1)k_j. Density zero needs only
  k_{j+1} ≥ 32d(s_j + W) for j ≥ 1. For example, any sequence with k_1 ≥ 32W and ratios k_{j+1}/k_j ∈ [64, 128] satisfies (L1) but violates
  (L2), and D2's conclusion still holds.
- (b) *Turán/Nazarov.* No Turán-type inequality is used. The only quantitative inputs are the explicit constants in Lemma 2.2
  (η = 1/(8d), k_1 ≥ 9W, ratio ≥ 4d+1) and PW ≤ 1/8. For the record, the Turán–Nazarov lemma (NOTE K7:
  sup_I|p| ≤ (A|I|/|E|)^{n−1} sup_E|p| for exponential sums with n terms) would be needed only by a route that localizes in time. That
  route must also cope with sets S without interior. It is not needed here.
- (c) *D3 with growth only for j ≥ 1* (so k_1 > 0 is arbitrary). Run the nested intervals from j = 2, starting from the component
  [(1−η)/k_2, (1+η)/k_2] of V_2. It lies in (0, min{1/(8W), η/k_1}] because k_2 ≥ 32d(k_1 + W) ≥ max{(8d+1)k_1, 9W}. Then also
  ‖Pk_1‖ ≤ Pk_1 ≤ η, and the proof of Theorem 2.3 goes through. Prop. 2.4 already assumes only j ≥ 1.
- (d) *Relation to NOTE §5.* The proof shows that Q = Λ^{[d]} + [−W, W] has periodic gaps. NOTE §5 (last bullet) already records that such
  Q are impossible, by Benedicks' argument. The only additional ingredient is Lemma 2.2, a standard nested-interval argument of the kind
  used for lacunary sequences. Novelty of D2–D3 is therefore doubtful; this is for the literature check.

**Conclusion D2: VALID. Conclusion D3: VALID.** In both, the growth hypothesis involving e^{−TJ²} (resp. e^{−TJ^{2d}}) can be deleted.

## 3. Claim D4

Setting: Λ is a Riesz skeleton satisfying (S1). By Prop. 1.2(i), Λ+Λ = Λ_{2A} is >4W-separated and n ↦ Σ n_jk_j is injective on Box_{2A}.
Let Box_A := {m ∈ ℤ^{(ℕ)} : |m_j| ≤ A_j} and let ι: Box_A → Λ, m ↦ Σ m_jk_j (a bijection). **ℚ-independence is not used.**

**Lemma 3.1 (0–1 law for box spectra).** Let 𝕋^ℕ carry the product Haar measure m. If Φ ∈ L²(𝕋^ℕ) has Φ̂(n) = 0 for n ∉ Box_A, then
m({Φ = 0}) ∈ {0, 1}.

*Proof.* Fix J and write t = (u, v) with u ∈ 𝕋^J, v ∈ 𝕋^{{J+1, J+2, …}}, and n = (p, q) accordingly. The set B_J := {p ∈ ℤ^J : |p_j| ≤ A_j} is
finite. For p ∈ B_J let φ_p ∈ L²(𝕋^{>J}) have Fourier coefficients q ↦ Φ̂(p, q) (fix Borel representatives). Then
Φ(u, v) = Σ_{p∈B_J} φ_p(v)e^{2πip·u} a.e., since both sides have the same Fourier coefficients. Let N := {v : φ_p(v) = 0 for all p ∈ B_J}.
For v ∉ N, u ↦ Σ_p φ_p(v)e^{2πip·u} is a nonzero trigonometric polynomial on 𝕋^J, whose zero set is null (induction on J with Fubini; in one
variable there are finitely many zeros). By Fubini, Z := {Φ = 0} coincides a.e. with 𝕋^J × N. Hence for every set E ∈ 𝒜_J := σ(u_1, …, u_J),
m(Z ∩ E) = m(E)m(N) = m(E)m(Z). The Borel sets E with m(Z ∩ E) = m(Z)m(E) form a Dynkin system containing the π-system ∪_J 𝒜_J, which
generates the Borel σ-algebra. By the π–λ theorem this Dynkin system contains (a Borel version of) Z itself, so m(Z) = m(Z)². ∎

**Theorem 3.2.** If F, G ∈ H_{Λ,W} and FG = 0 a.e., then F = 0 or G = 0.

*Proof.* Let (f_λ), (g_λ) be the amplitudes (F3); Λ ⊂ Λ+Λ is 4W-separated. Since FG = 0, (F2) gives F̂*Ĝ ≡ 0, and Lemma A(d) gives
h_μ = Σ_{λ1+λ2=μ} f_{λ1}g_{λ2} ≡ 0 on ℝ for every μ ∈ Λ+Λ.
Fix x ∈ ℝ. Put a(m) := f_{ι(m)}(x) and b(m) := g_{ι(m)}(x) for m ∈ Box_A, and 0 elsewhere; a, b ∈ ℓ² by (F3). Let Φ_x := Σ a(m)e_m and
Ψ_x := Σ b(m)e_m in L²(𝕋^ℕ), where e_m(t) = e^{2πim·t}. Then Φ_xΨ_x ∈ L¹ with (Φ_xΨ_x)^(n) = Σ_{m+m'=n} a(m)b(m').
- If n ∉ Box_{2A}, the sum is empty.
- If n ∈ Box_{2A}, put μ := Σ n_jk_j ∈ Λ+Λ. By injectivity on Box_{2A}, (m, m') ↦ (ι(m), ι(m')) is a bijection from
  {(m, m') ∈ Box_A² : m + m' = n} onto {(λ1, λ2) ∈ Λ² : λ1 + λ2 = μ}. So (Φ_xΨ_x)^(n) = h_μ(x) = 0.

Hence Φ_xΨ_x = 0 a.e. on 𝕋^ℕ, so {Φ_x = 0} ∪ {Ψ_x = 0} has full measure. One of the two sets has positive measure, hence full measure by
Lemma 3.1, so Φ_x = 0 or Ψ_x = 0 in L². Thus ℝ = X_F ∪ X_G, where X_F := {x : f_λ(x) = 0 ∀λ} and X_G := {x : g_λ(x) = 0 ∀λ}.
If F ≠ 0, some f_{λ0} ≢ 0, and by (F1) X_F ⊂ f_{λ0}^{−1}(0) ∩ ℝ is countable. Then X_G ⊇ ℝ ∖ X_F is uncountable and so has an
accumulation point. Every g_λ is entire and vanishes on X_G, hence g_λ ≡ 0, and G = Σ_λ e_λg_λ = 0. ∎

**Corollary 3.3.** If F ∈ H_{Λ,W} ∖ {0} vanishes a.e. off a measurable S (finite measure is not needed), then |S ∩ (S − s)| > 0 and
|S ∩ (s − S)| > 0 for every s ∈ ℝ.

*Proof.* G_1 := F(· + s) has Ĝ_1 = e_s F̂, so G_1 ∈ H_{Λ,W}; it is nonzero and vanishes off S − s. G_2 := F(s − ·) has
Ĝ_2(ξ) = e^{−2πisξ}F̂(−ξ), so spec G_2 = −spec F ⊂ −Q = Q (Λ = −Λ); it is nonzero and vanishes off s − S. If |S ∩ (S − s)| = 0, then
FG_1 = 0 a.e., contradicting Theorem 3.2; likewise for G_2. ∎

**Conclusion D4: VALID.** The parenthetical "(so representations are unique and Λ+Λ is 4W-separated)" holds under (S1) alone (Prop. 1.2(i)).

## 4. The points the task asked to be precise about

- **Spectrum of 1_S = 1_S² and the separation.** D1 uses F̂ = F̂*F̂ (F = 1_S ∈ L², (F2)). With F̂ split into blocks F̂_λ, the convolution
  splits into H_μ = Σ_{λ1+λ2=μ} F̂_{λ1}*Ĝ_{λ2}, supported in μ + [−2W, 2W] (Lemma A).
  - Separation of Λ+Λ (4W) makes these supports disjoint.
  - Separation between Λ and Λ+Λ (≥ 3W) makes F̂ near μ ∈ Λ+Λ equal to F̂_μ or 0.
  - Together they give the exact equations (1.1).
  D4 uses the same mechanism for (FG)^ = F̂*Ĝ. The spectrum of |F|² (in (Λ−Λ) + [−2W, 2W]) is never needed.
- **Turán/Nazarov-type inequality.** None is used (Remark 2.5(b)).
- **Role of (L2).** None. D2 and D3, including their density-zero parts, hold without (L2) and without the e^{−TJ^{2d}} condition
  (Theorem 2.3, Proposition 2.4, Remark 2.5(a)).
- **Truncations and convergence.** No truncation of F is used. All infinite sums are controlled by absolute convergence and Tonelli:
  the orthogonal block sum in (F3) with the pointwise ℓ² bound; Lemma A(a), (c); the sum over the fibre in Lemma 2.1(i), (iii).
  Pointwise identities for every x come from continuity of uniformly convergent series of Paley–Wiener functions.
- **L² versus measures.**
  - D1 uses 1_S ∈ L² (equivalent to |S| < ∞).
  - D4 uses F, G ∈ L²: the amplitudes lie in PW_W with Σ_λ |f_λ(x)|² < ∞, which makes Φ_x ∈ L²(𝕋^ℕ).
  - Lemma 2.1 uses that F is an L¹ function vanishing pointwise off a set of finite measure (finite fibres for a.e. t).
  None of the arguments applies verbatim to measures; the measure versions are not addressed here.
- **"F vanishes off a set of finite measure."**
  - D1: used only as 1_S ∈ L².
  - D2/D3: used in Lemma 2.1, both for finite fibres and for F ∈ L¹.
  - D4: not needed at all; S may be any measurable set.

## 5. By-product: fast Riesz skeletons are excluded for all F (proved here; not part of D1–D4)

**Corollary 5.1.** Let Λ be a Riesz skeleton (indices j ≥ 1). Suppose there are η_j ∈ (0, 1/8] with
- Σ_j A_jη_j ≤ 1/8,
- k_1 ≥ 8(1+η_1)W,
- k_{j+1} ≥ (1 + 2η_{j+1})k_j/(2η_j) for all j ≥ 1.

Then no nonzero F ∈ H_{Λ,W} vanishes a.e. off a set of finite measure. For instance, η_j := 1/(16j²A_j) works whenever k_1 ≥ 9W and
k_{j+1} ≥ 9j²A_jk_j.

*Proof.* Run the proof of Lemma 2.2 with V_j := {‖Pk_j‖ ≤ η_j}. Its components have length 2η_j/k_j and period 1/k_j, and a closed interval
of length ≥ (1+2η_{j+1})/k_{j+1} contains a component of V_{j+1}. Start from [(1−η_1)/k_1, (1+η_1)/k_1] ⊂ (0, 1/(8W)]. The limit point P
satisfies ‖Pλ‖ ≤ Σ_j A_jη_j ≤ 1/8 for all λ ∈ Λ, and PW ≤ 1/8. So ‖Pq‖ ≤ 1/4 on Q, and the proof of Theorem 2.3 applies. For the example:
Σ A_jη_j = Σ 1/(16j²) = π²/96 < 1/8; (1+2η_{j+1})/(2η_j) = 8j²A_j(1 + 1/(8(j+1)²A_{j+1})) ≤ (33/32)·8j²A_j < 9j²A_j; and
8(1+η_1) ≤ 8·17/16 < 9. ∎

Meaning for the project: skeletons satisfying (S1)–(S2) whose growth is this fast cannot carry any example (not only indicators). More
generally, by Lemma 2.1 a skeleton can carry an example only if, for every P > 0, PΛ + [−PW, PW] covers 𝕋 = ℝ/ℤ up to a null set.

Limitation: for a general skeleton satisfying only (S1)–(S2) (for instance A_j = 1 and k_{j+1}/k_j ≈ 5 with generic k_j), I do not know
whether such a period P exists. So the Benedicks route does not replace the proofs of D1 and D4, which need no period.

## 6. Numerics (evidence only; `code_blind/check_lemmas.py`, exact rational arithmetic, single-threaded, runs in ~1 s)

1. Lemma 2.2 on 18 sequences (d = 1, 2, 3, 30 terms each):
   - three random sequences at the (L1)/D3 growth (k_{j+1} = 32d(s_j + W)(1 + small random));
   - three random sequences at the minimal growth (k_1 ≈ 9W, k_{j+1} ≈ (4d+1)k_j).

   Exact checks: 0 < P ≤ 1/(8W), max_j ‖Pk_j‖ ≤ 1/(8d), and max ‖Pλ‖ + PW ≤ 1/4 over the truncated Λ^{[d]} (51, 181 and 377 points for
   d = 1, 2, 3). All pass; for example, the worst ‖Pλ‖ was 0.1245 (d=1), 0.1244 (d=2), 0.1219 (d=3), all ≤ 1/8.
2. Exact sup over windows of length k_J/2 of |Q ∩ window|/(k_J/2) for the truncated sets:
   - d = 1: it equals the bound 4W(2J−1)/k_J exactly, because the central cluster is the extremal window;
   - d = 2: it is about half of the bound.
3. Skeleton with A = (1, 2, 1, 3) and (S1): the minimum gap of Λ+Λ is 5.03 > 4W = 4, and the window densities are ≤ 16WC_J/k_J.
4. Corollary 5.1 on a skeleton with A = (1, 2, 1, 3, 1) and k_{j+1} ≈ 9j²A_jk_j: max_λ ‖Pλ‖ = 0.0108 ≤ 1/8.

These confirm the constants in Lemma 2.2, Prop. 1.2(ii), Prop. 2.4 and Cor. 5.1 on examples; they prove nothing.

## 7. Comparison with the written proofs

At level 1 I may not read `constructor_A.md`, so I cannot compare line by line. Notes for the coordinator:
- (1) If the written proofs of D2/D3 go through a Turán–Nazarov inequality and use (L2), the claims are still true, by a different and
  shorter route that does not need (L2) (§2). Any gap in such a written proof therefore does not affect the truth of D2/D3.
- (2) D1 and D4 were reconstructed via exact block equations plus lifting to a compact group (K = ⟨Λ⟩^ for D1, 𝕋^ℕ for D4). The decisive
  extra steps are, for D1, the "L¹ = (L²)² for indicators" constancy argument (Step 3) and, for D4, the Kolmogorov 0–1 law (Lemma 3.1).
- (3) Corollary 5.1 is a possibly useful strengthening for case (1c) of NOTE §4. Its novelty, like that of D2/D3, should be checked
  against Benedicks' theorem.
