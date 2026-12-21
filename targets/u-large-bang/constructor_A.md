Curated by Paata Ivanisvili

# constructor_A — Target J (N139): U(𝕋) is large for systems with boundedly many functions per spectral block

Times (PT, Monday 21 December 2026): started 14:15; first version 14:46; stronger theorem 14:53; final version 15:05. Complete report.

**STATUS: PARTIAL.** The question of N139 (is U(𝕋) large for *every* real Bessel system with ∫|ψ_j| ≥ β > 0?) is **not** settled.
Proved:
- **Theorem A (general criterion).** Let a real Bessel system be split into groups of at most n functions, and suppose that for each group there is
  one real function G_i, ‖G_i‖_{L^p} ≤ M (some p > 2), with |(G_i,ψ_j)| ≥ κ > 0 for all ψ_j of its own group and (G_i,ψ_j) = 0 for all ψ_j of the other groups. Then U(𝕋) is
  large with respect to the system, with solutions of norm ≤ C(p,M,κ,n).
- **Corollary B (spectral blocks).** Real ψ_j with ‖ψ_j‖_2 ≤ 1 and ∫|ψ_j| ≥ β, whose spectra lie in pairwise disjoint symmetric blocks Λ_i ⊂ ℤ, at most n functions per block (each block
  a union of at most K intervals, or more generally with uniformly L^p-bounded projections S_{Λ_i} for some p > 2). Then U(𝕋) is large with respect to {ψ_j}, with solutions of norm ≤ C(β,n,K).
  The functions inside a block may be arbitrary: not orthogonal, almost parallel, unbounded in every L^p with p > 2.
- **Corollary C (uniformly minimal systems).** U(𝕋) is large with respect to every real Bessel system that is uniformly minimal in L^q for some q < 2, i.e.
  dist_{L^q}(ψ_j, span{ψ_k : k ≠ j}) ≥ ρ > 0 for all j (equivalently: it has a biorthogonal system bounded in L^p for some p > 2).
Also recorded: the intermediate statements suggested in the brief ("S*F ∈ L^p for all p < ∞ with |(F,ψ_j)| ≥ a_j") are immediate consequences of known theorems, not new (§5);
Bang's argument for the U-ball is reduced to one precise open non-degeneracy lemma (ND_U) (§6).
**Not claimed:** anything for general Bessel or general orthonormal systems (many functions with overlapping spectra), or about the truth of (ND_U). With a constant
independent of n, Corollary B would give N139 for all finite systems (Remark 3.3); this is exactly the open part.

---------------------------------------------------------------------------------------------------------------------------

## 0. Claim ledger

| # | Claim | Tag |
|---|---|---|
| A | Theorem A: groups of ≤ n functions with a common L^p-bounded (p > 2) test function orthogonal to the other groups ⟹ U(𝕋) large, ‖F‖_U ≤ C(p,M,κ,n) | [proved] |
| B | Corollary B: disjoint symmetric spectral blocks, ≤ n functions per block, ∫\|ψ_j\| ≥ β ⟹ U(𝕋) large, ‖F‖_U ≤ C(β,n,K) (blocks = ≤ K intervals; also any blocks with uniformly L^p-bounded S_Λ) | [proved] |
| C | Corollary C: Bessel + uniformly minimal in L^q (q < 2) ⟹ U(𝕋) large | [proved] |
| E1–E3 | Examples: E1 covered by B, unbounded in every L^p (p>2); E2 non-orthogonal, covered by C; E3 orthonormal with ∫\|ψ\| ≥ 1/3, covered by B (n = 2) but not by C | [proved] |
| K1 | F ∈ L^∞, \|(F,ψ_j)\| ≥ a_j, S*F ∈ L^p for all p < ∞ under Bessel + ∫\|ψ_j\| ≥ β | [known; immediate] |
| B1 | Bang's principle for a convex functional Q = ‖·‖² + R (existence, exact identity, second-order excess), Lemma 6.1 | [proved; routine extension of Bang/Nazarov, known for projections] |
| B2 | (ND_U) ⟹ U large for all finite systems, U^∞ large for all countable systems | [proved, conditional on (ND_U)] |
| (ND_U) | Non-degeneracy of the projection onto the U-ball at the maximizing signs | [open] |

---------------------------------------------------------------------------------------------------------------------------

## 1. Setting and tools

𝕋 is the unit circle, μ normalized Lebesgue measure, f̂(m) = ∫ f z^{−m} dμ, (F,ψ) = ∫_𝕋 Fψ dμ (no conjugation). For F, ψ ∈ L²: (F,ψ) = Σ_mF̂(m)ψ̂(−m).
For an interval I ⊂ ℤ (I = {m : p ≤ m ≤ q}, p, q ∈ ℤ ∪ {±∞}) and more generally for Λ ⊂ ℤ put S_Λf = Σ_{m∈Λ}f̂(m)z^m (convergent in L²); S_{m,n} = S_{[m,n]}
for integers m ≤ n. ‖f‖_U = sup_{m≤n}‖S_{m,n}f‖_∞, U^∞ = {f ∈ L² : ‖f‖_U < ∞}, U = U(𝕋) = closure of the trigonometric polynomials in ‖·‖_U.
This is the source's space and norm [N97, Part 1] and the norm of U^∞ in [Ki95, §2.5].

System: real ψ_j ∈ L²(𝕋), j ∈ J, J countable. **(B)**: ‖Σ_jc_jψ_j‖_2 ≤ (Σ_jc_j²)^{1/2} for finitely supported real c. By duality (apply the adjoint of the synthesis operator to Re h and
Im h), (B) implies **(B*)**: Σ_j|(h,ψ_j)|² ≤ ‖h‖_2² for all h ∈ L²(𝕋). "Large": for all a_j > 0 with Σa_j² = 1 there is F ∈ U with |(F,ψ_j)| ≥ a_j for all j [N97, Part 1].

**(F1)** For f ∈ U^∞: |f| ≤ ‖f‖_U a.e. *Proof.* S_{−n,n}f → f in L², hence a.e. along a subsequence, and |S_{−n,n}f| ≤ ‖f‖_U. ∎
**(F2)** U is complete; if f ∈ U then Re f ∈ U and ‖Re f‖_U ≤ ‖f‖_U. *Proof.* If Σ‖f_k‖_U < ∞, f_k ∈ U, the series converges uniformly by (F1), and ‖Σ_{k>N}f_k‖_U ≤ Σ_{k>N}‖f_k‖_U
because each S_{m,n} is continuous from L² to L^∞; so the sum is a ‖·‖_U-limit of elements of U. S_{m,n}(f̄) is the complex conjugate of S_{−n,−m}f, so ‖f̄‖_U = ‖f‖_U, and conjugation preserves
trigonometric polynomials. ∎

**(K) Kislyakov's correction theorem, L²-form.** *There is an absolute constant C_K ≥ 1 such that for all f with ‖f‖_∞ ≤ 1 and δ ∈ (0,1/2) there is g ∈ U with ‖f − g‖_2 ≤ δ and
‖g‖_U ≤ C_K log(1/δ); if f is real, g can be taken real.* This is the form quoted in [N97, Part 3, proof of the Proposition]. Derivation from [Ki95, Theorem 4] (‖F‖_∞ ≤ 1, 0 < ε ≤ 1 ⟹ there is
G ∈ U^∞ with |G| + |F − G| = |F|, m{F ≠ G} ≤ ε‖F‖_1, ‖G‖_{U^∞} ≤ C(1 + log ε^{−1})): take ε = δ²/4. As |F − G| ≤ |F| ≤ 1, ‖F − G‖_2 ≤ m{F ≠ G}^{1/2} ≤ δ/2. The Poisson means
G_r = P_r * G have absolutely convergent Fourier series, so G_r ∈ U; S_{m,n}G_r = P_r * S_{m,n}G gives ‖G_r‖_U ≤ ‖G‖_U; and G_r → G in L² as r → 1. Take g = G_r with ‖G_r − G‖_2 ≤ δ/2;
C(1 + log(4/δ²)) ≤ C_K log(1/δ) for δ < 1/2. If f is real, replace g by Re g. ∎

**(R) Interval projections on L⁴.** *There is an absolute constant C_R with ‖S_Ig‖_4 ≤ C_R‖g‖_4 for all intervals I ⊂ ℤ and g ∈ L⁴; hence ‖S_Λg‖_4 ≤ KC_R‖g‖_4 if Λ is a union of at most K
intervals.* (M. Riesz; a short proof for p = 4.) Let u be a real trigonometric polynomial with û(0) = 0, ũ its conjugate function, F = u + iũ = 2Σ_{m>0}û(m)z^m. Then F⁴ has only positive
frequencies, so 0 = Re∫F⁴dμ = ∫u⁴ − 6∫u²ũ² + ∫ũ⁴, whence ‖ũ‖_4⁴ ≤ 6‖u‖_4²‖ũ‖_4², ‖ũ‖_4 ≤ √6‖u‖_4. For a real trigonometric polynomial u, S_{[0,∞)}u = û(0) + ½(u_0 + iũ_0), u_0 = u − û(0),
so ‖S_{[0,∞)}u‖_4 ≤ 5‖u‖_4; for complex g, ‖S_{[0,∞)}g‖_4 ≤ 10‖g‖_4 (real and imaginary parts), and by density for all g ∈ L⁴. S_{[p,∞)}g = z^pS_{[0,∞)}(z^{−p}g),
S_{(−∞,q]}g = g − S_{[q+1,∞)}g, S_{[p,q]} = S_{[p,∞)} − S_{[q+1,∞)}; so C_R = 20 works. A union of K intervals is a disjoint union of at most K intervals. ∎

---------------------------------------------------------------------------------------------------------------------------

## 2. Theorem A

**Theorem A.** *Let p > 2, M ≥ 1, 0 < κ ≤ 1, n ≥ 1. There is C = C(p,M,κ,n) < ∞ with the following property. Let {ψ_j}_{j∈J}, J countable, be real functions with (B), and let
J = ⊔_{i∈I}J_i be a partition into nonempty sets with at most n elements. Suppose that there are real functions G_i ∈ L^p(𝕋), i ∈ I, with
 ‖G_i‖_p ≤ M,  |(G_i,ψ_j)| ≥ κ for j ∈ J_i,  (G_i,ψ_j) = 0 for j ∈ J∖J_i.
Then for all a_j ≥ 0 with Σ_ja_j² ≤ 1 there is a real F ∈ U(𝕋) with ‖F‖_U ≤ C and |(F,ψ_j)| ≥ a_j for all j ∈ J. In particular U(𝕋) is large with respect to {ψ_j}.*

*Idea.* This is the "minor corrections" iteration of de Leeuw–Kahane–Katznelson [N97, Part 1], with three changes: the random sums are built from the G_i, not from the ψ_j; the random signs are replaced by
random amplitudes, so that one function can serve several ψ_j of a group with positive probability; and each correction is returned to U by Kislyakov's theorem. Replacing the targets a_j inside a group by the
group norm B_i (possible because the groups are bounded) makes the failures of a whole group comparable to the failure of one element.

*Proof.* Since L^p-norms on a probability space increase with p, we may assume 2 < p ≤ 4. Let
η = (p−2)/2 ∈ (0,1], K_0 = 2·3^{1/4}M, A_0 = 1 + K_0^{p/2} (≥ 2), τ = 4n/κ (≥ 4), Λ = (4A_0τ)^{1/η} (≥ 32), ν = ½log_2(4/3),
b_k = 2^{−νk} (so b_{k+1}² = ¾b_k²), λ_k = Λ2^{νk/2}, c_k = 2A_0τλ_k^{−η} = ½2^{−ηνk/2} ≤ ½, s_k = 2C_Kτb_kλ_k log λ_k.
Write γ_j = (G_i,ψ_j) for j ∈ J_i, so |γ_j| ≥ κ. Let B_i = (Σ_{j∈J_i}a_j²)^{1/2}; Σ_iB_i² ≤ 1. We shall get |(F,ψ_j)| ≥ B_i ≥ a_j for all j ∈ J_i.

**Step 0 (random series).** *Let I' ⊂ I and T_i ≥ 0 with Σ_{i∈I'}T_i² ≤ T². Let t_i (i ∈ I') be independent, t_i uniform on [−T_i,T_i]. Then Σ_{i∈I'}t_iG_i converges in L²(𝕋×Ω) to a real f with
E‖f‖_p^p ≤ (3^{1/4}MT)^p, and for a.e. ω: f(·,ω) ∈ L²(𝕋), (f(·,ω),ψ_j) = t_iγ_j if j ∈ J_i with i ∈ I', and (f(·,ω),ψ_j) = 0 if j ∈ J_i with i ∉ I'.*
For real x_1, …, x_N and independent uniform signs σ_i: E|Σσ_ix_i|⁴ = Σx_i⁴ + 3Σ_{i≠i'}x_i²x_{i'}² ≤ 3(Σx_i²)², so E|Σσ_ix_i|^p ≤ 3^{p/4}(Σx_i²)^{p/2} (p ≤ 4). Conditionally on the |t_i|, the signs
of the t_i are independent uniform signs. So for finite partial sums f^N, integrating in θ and using Minkowski's inequality in L^{p/2},
E‖f^N‖_p^p ≤ 3^{p/4}E∫(Σt_i²G_i²)^{p/2}dμ = 3^{p/4}E‖Σt_i²G_i²‖_{p/2}^{p/2} ≤ 3^{p/4}E(Σt_i²‖G_i‖_p²)^{p/2} ≤ (3^{1/4}MT)^p.
By independence and mean zero, E‖f^{N'} − f^N‖_2² = ΣE t_i²‖G_i‖_2² ≤ M²Σ_{tail}T_i² → 0, so f^N → f in L²(𝕋×Ω). Choose N_1 < N_2 < … with Σ_lE‖f^{N_l} − f‖_2² < ∞; then for a.e. ω,
f^{N_l}(·,ω) → f(·,ω) in L²(𝕋), and (f^{N_l}(·,ω),ψ_j) is eventually constant, equal to t_iγ_j or 0 by the hypotheses on the G_i. A further subsequence converges a.e. on 𝕋×Ω, and Fatou's lemma gives the moment
bound for f. □

**Step 1 (decomposition).** *Let f be real, ‖f‖_p ≤ K_0b, b > 0, λ ≥ 2. Then f = g + h with g ∈ U real, ‖g‖_U ≤ 2C_Kbλ log λ, ‖h‖_2 ≤ A_0bλ^{−η}.*
Let f_λ = f1_{|f|≤bλ}. On {|f| > bλ}, |f|² ≤ (bλ)^{−(p−2)}|f|^p, so ‖f − f_λ‖_2² ≤ (bλ)^{−2η}(K_0b)^p = K_0^pb²λ^{−2η}. Apply (K) to f_λ/(bλ) with δ = λ^{−p/2} < 1/2 (λ ≥ 2, p > 2): real g_0 ∈ U,
‖g_0‖_U ≤ C_K(p/2)log λ ≤ 2C_K log λ, ‖f_λ/(bλ) − g_0‖_2 ≤ λ^{−p/2}. Put g = bλg_0, h = f − g. Then ‖f_λ − g‖_2 ≤ bλ^{1−p/2} = bλ^{−η}, so ‖h‖_2 ≤ (K_0^{p/2} + 1)bλ^{−η}. □

**Step 2 (iteration).** Call i ∈ I *bad for F_k* if B_i > 0 and |(F_k,ψ_j)| < B_i for some j ∈ J_i; let I_k be the set of bad i. We construct real F_k ∈ U with
Σ_{i∈I_k}B_i² ≤ b_k²,  ‖F_{k+1}‖_U ≤ (‖F_k‖_U + s_k)/(1 − c_k),  ‖F_{k+1} − F_k‖_U ≤ 2c_k‖F_k‖_U + 2s_k.   (2.1)
F_0 = 0 satisfies the first condition, b_0 = 1. Let F_k be given. If I_k = ∅, let F_{k+1} = F_k. Otherwise let T_i = τB_i (i ∈ I_k), T = τb_k, and take t_i, f as in Step 0 with I' = I_k.
*Bad amplitudes.* Call t_i bad (i ∈ I_k) if |(F_k,ψ_j) + t_iγ_j| < B_i for some j ∈ J_i. For fixed j, {t ∈ ℝ : |(F_k,ψ_j) + tγ_j| < B_i} is an interval of length 2B_i/|γ_j| ≤ 2B_i/κ, and t_i has density
1/(2τB_i) on [−τB_i,τB_i]; so P(t_i bad) ≤ n·(2B_i/κ)/(2τB_i) = n/(κτ) = 1/4. Hence E Σ_{i∈I_k, t_i bad}B_i² ≤ ¼b_k², and by Markov's inequality P(Σ_{i∈I_k, t_i bad}B_i² > ½b_k²) ≤ ½.
Also P(‖f‖_p^p > 4(3^{1/4}Mτb_k)^p) ≤ ¼. So with probability ≥ ¼ (for some ω, which we fix), both
Σ_{i∈I_k, t_i bad}B_i² ≤ ½b_k²  and  ‖f‖_p ≤ 4^{1/p}3^{1/4}Mτb_k ≤ K_0τb_k   (2.2)
hold, together with the coefficient identities of Step 0. Apply Step 1 with b = τb_k and λ = λ_k ≥ Λ: f = g + h, ‖g‖_U ≤ s_k, ‖h‖_2 ≤ A_0τb_kλ_k^{−η} = ½c_kb_k. Put F_{k+1} = (F_k + g)/(1 − c_k).
Then F_{k+1} − F_k = (c_kF_k + g)/(1 − c_k) and 1/(1 − c_k) ≤ 2 give the last two conditions in (2.1).
*Failures.* Let i ∈ I_{k+1} be such that i ∉ I_k, or i ∈ I_k and t_i is not bad. Then |(F_k + f,ψ_j)| ≥ B_i for all j ∈ J_i: if i ∉ I_k then (f,ψ_j) = 0 and |(F_k,ψ_j)| ≥ B_i; if i ∈ I_k, this is the definition of
"not bad". Since i is bad for F_{k+1}, some j ∈ J_i has |(F_k + g,ψ_j)| = (1 − c_k)|(F_{k+1},ψ_j)| < (1 − c_k)B_i, and (F_k + g,ψ_j) = (F_k + f,ψ_j) − (h,ψ_j), so |(h,ψ_j)| > c_kB_i. Therefore, by (B*),
Σ_{such i}B_i² ≤ c_k^{−2}Σ_{j∈J}|(h,ψ_j)|² ≤ c_k^{−2}‖h‖_2² ≤ ¼b_k².
The remaining i ∈ I_{k+1} are in I_k with t_i bad. With (2.2), Σ_{i∈I_{k+1}}B_i² ≤ ½b_k² + ¼b_k² = b_{k+1}². □

**Step 3 (limit).** Let P = Π_{k≥0}(1 − c_k)^{−1} ≤ exp(2Σ_kc_k) = exp(1/(1 − 2^{−ην/2})) (as −log(1−c) ≤ 2c for 0 ≤ c ≤ ½), and
S = Σ_ks_k = 2C_KτΛΣ_k2^{−νk/2}(log Λ + (νk/2)log 2) < ∞. By (2.1) and induction ‖F_k‖_U ≤ PS, and Σ_k‖F_{k+1} − F_k‖_U ≤ 2PSΣ_kc_k + 2S < ∞. By (F2), F_k → F in U, F real,
‖F‖_U ≤ PS =: C(p,M,κ,n). If B_i > 0, then i ∈ I_k implies B_i² ≤ b_k² → 0; so for large k, i ∉ I_k and |(F_k,ψ_j)| ≥ B_i for all j ∈ J_i. As |(F − F_k,ψ_j)| ≤ ‖F − F_k‖_∞‖ψ_j‖_1 ≤ ‖F − F_k‖_U → 0
((F1), ‖ψ_j‖_1 ≤ ‖ψ_j‖_2 ≤ 1), |(F,ψ_j)| ≥ B_i ≥ a_j. If B_i = 0, then a_j = 0 for j ∈ J_i. ∎

---------------------------------------------------------------------------------------------------------------------------

## 3. Consequences

**Lemma 3.1 (a common test function).** *Let ψ_1, …, ψ_m be real functions in L¹(𝕋) with ∫|ψ_l|dμ ≥ β_0 > 0. There is a real h with ‖h‖_∞ ≤ 1 and |(h,ψ_l)| ≥ β_0/(2m²) for all l.*
*Proof.* Let u_1, …, u_m be independent uniform on [−1,1] and h = m^{−1}Σ_lu_l sgn ψ_l; |h| ≤ 1. For fixed l, given the u_r with r ≠ l, (h,ψ_l) = m^{−1}(u_l∫|ψ_l| + R_l) with R_l independent of u_l; so for
κ_0 = β_0/(2m²), P(|(h,ψ_l)| < κ_0) ≤ ½·2mκ_0/∫|ψ_l| ≤ 1/(2m) (density ½, interval of length 2mκ_0/∫|ψ_l|). By the union bound some choice works for all l. ∎

**Corollary B (at most n functions per spectral block).** *Let 0 < β ≤ 1, n ≥ 1, p > 2, A ≥ 1. Let {ψ_j}_{j∈J}, J countable, be real functions with ‖ψ_j‖_2 ≤ 1 and ∫|ψ_j|dμ ≥ β. Suppose there are pairwise
disjoint sets Λ_i ⊂ ℤ (i ∈ I) with Λ_i = −Λ_i and ‖S_{Λ_i}‖_{L^p→L^p} ≤ A, such that every ψ_j has its spectrum in one of the Λ_i, and each Λ_i contains the spectra of at most n of the ψ_j. Then for all
a_j ≥ 0 with Σa_j² ≤ 1 there is a real F ∈ U(𝕋) with ‖F‖_U ≤ C(p,A,β,n) and |(F,ψ_j)| ≥ a_j for all j. In particular this holds when each Λ_i is a union of at most K intervals of ℤ (with a constant
C(β,n,K)), for example Λ_i = ±[N_i,N_{i+1}).*
*Proof.* Let J_i be the set of j whose ψ_j is assigned to Λ_i (|J_i| ≤ n; empty groups are dropped), and ψ'_j = n^{−1/2}ψ_j. For finitely supported real c, the functions v_i = Σ_{j∈J_i}c_jψ'_j are real with spectra in the
disjoint symmetric sets Λ_i, so they are orthogonal: (v_i,v_{i'}) = Σ_mv̂_i(m)v̂_{i'}(−m) = 0, because −m ∈ Λ_{i'} means m ∈ Λ_{i'}. Hence ‖Σ_jc_jψ'_j‖_2² = Σ_i‖v_i‖_2² ≤ Σ_i(n^{−1/2}Σ_{j∈J_i}|c_j|)² ≤ Σ_jc_j²: (B) holds for {ψ'_j}.
Apply Lemma 3.1 to {ψ'_j}_{j∈J_i} (β_0 = βn^{−1/2}, m ≤ n): real h_i, ‖h_i‖_∞ ≤ 1, |(h_i,ψ'_j)| ≥ κ := βn^{−1/2}/(2n²) for j ∈ J_i. Let G_i = S_{Λ_i}h_i. It is real (h_i real, Λ_i symmetric), ‖G_i‖_p ≤ A, and
(G_i,ψ'_j) = Σ_{m∈Λ_i}ĥ_i(m)ψ̂'_j(−m). For j ∈ J_i the omitted terms (m ∉ Λ_i, so −m ∉ Λ_i) vanish, and (G_i,ψ'_j) = (h_i,ψ'_j), of modulus ≥ κ; for j ∈ J_{i'}, i' ≠ i, every term vanishes (−m ∈ Λ_{i'} means
m ∈ Λ_{i'}, disjoint from Λ_i), so (G_i,ψ'_j) = 0. Theorem A (with M = A) gives F with |(F,ψ'_j)| ≥ a_j, that is |(F,ψ_j)| ≥ n^{1/2}a_j ≥ a_j. For unions of at most K intervals take p = 4 and A = max(1, KC_R) by (R). ∎
(The constant grows polynomially: for unions of K intervals the proof gives C(β,n,K) ≤ C·K²n⁷β^{−2}log(eKn/β) with an absolute C, since then η = 1, τ = 8n^{7/2}/β, A_0 ≤ CK², and PS ≤ C·A_0τ²log(4A_0τ). Not optimized.)

*Remarks.* 3.2. By the Marcinkiewicz multiplier theorem (e.g. Zygmund, Trigonometric Series, vol. II, Ch. XV) the condition ‖S_{Λ_i}‖_{L^p→L^p} ≤ A also holds for symmetric sets Λ_i whose indicator has uniformly bounded
variation on every dyadic block ±[2^k,2^{k+1}), for example arbitrary unions of dyadic blocks. (Used only for this remark.)
3.3. *The uniformity in n is the whole of N139 for finite systems.* Suppose that for K = 2 and a *single* block the constant in Corollary B were bounded by C(β) for all n. Then every finite real system {ψ_j}_{j≤n} with (B) and
∫|ψ_j| ≥ β, and all a_j > 0 with Σa_j² ≤ 1, would have solutions with ‖F‖_U ≤ 2√2C(β/3). *Proof.* Take real trigonometric polynomials p_j of degree < D with ‖p_j − ψ_j‖_2 ≤ ε and q_j = p_j/(1 + ε√n); then {q_j} has (B), and ∫|q_j| ≥ β/2
for small ε. For N ≥ D let ψ''_j = √2cos(Nθ)q_j: spectra in ±[N−D,N+D]; (B) holds because (Σc_jq_j)² has degree < 2D ≤ 2N, so ∫cos(2Nθ)(Σc_jq_j)² = 0; and ∫|ψ''_j| → (2√2/π)∫|q_j| ≥ (2√2/π)(β/2) > β/3 as N → ∞
(Fejér's lemma). Let F' solve the problem for {ψ''_j}, ‖F'‖_U ≤ C(β/3), and F = 2√2cos(Nθ)F'. Then ‖F‖_U ≤ 2√2‖F'‖_U (multiplication by z^{±N} only shifts partial sums), |(F,q_j)| = 2|(F',ψ''_j)| ≥ 2a_j, and
|(F,ψ_j)| ≥ (1 + ε√n)|(F,q_j)| − ε‖F‖_2 ≥ 2a_j − 2√2C(β/3)ε ≥ a_j for ε small (finite system). ∎ So the content of Corollary B is the *simultaneous* treatment of infinitely many blocks with bounded multiplicity.

**Corollary C (uniformly minimal systems).** *Let {ψ_j}_{j∈J}, J countable, be real with (B), and suppose that for some 1 < q < 2 and ρ > 0
 ‖ψ_j − Σ_{k≠j}c_kψ_k‖_q ≥ ρ for all j ∈ J and all finitely supported real (c_k).
Then U(𝕋) is large with respect to {ψ_j}, with ‖F‖_U ≤ C(q,ρ) for Σa_j² ≤ 1. The hypothesis is equivalent to the existence of real G_j with ‖G_j‖_{q'} ≤ 1/ρ and (G_j,ψ_k) = δ_{jk} (1/q + 1/q' = 1).*
*Proof.* Let V_j be the closed linear span of {ψ_k : k ≠ j} in the real space L^q(𝕋). By hypothesis v + cψ_j ↦ c is a well-defined functional on V_j + ℝψ_j of norm ≤ 1/ρ; by Hahn–Banach and duality it is given by a real
G_j ∈ L^{q'}, ‖G_j‖_{q'} ≤ 1/ρ, (G_j,ψ_k) = δ_{jk}. Conversely 1 = (G_j,ψ_j − Σ_{k≠j}c_kψ_k) ≤ ‖G_j‖_{q'}‖ψ_j − Σ_{k≠j}c_kψ_k‖_q. Theorem A with groups J_j = {j}, p = q' > 2, κ = 1, M = max(1,1/ρ) finishes the proof. ∎
*Special case (known):* real orthonormal systems with sup_j‖ψ_j‖_p < ∞ for some p > 2 (G_j = ψ_j). The uniformly bounded case is quoted as known in [N97, Part 1]; the L^p case appears to be contained in Kislyakov [Ki88, Part II, Theorem 4,
together with the remark after Lemma 3 that uniform L^s-boundedness, s > 2, suffices]; it is also `targets/u-large-bessel/constructor_A.md`, Theorem 6.1. New in Corollary C are non-orthogonal systems (E2).

---------------------------------------------------------------------------------------------------------------------------

## 4. Examples

**E1 (Corollary B, n = 1; unbounded in every L^p, p > 2).** Let F_M be the Fejér kernel of degree M (F_M ≥ 0, ∫F_Mdμ = 1), v_M = 1 + M^{−1/2}F_M and ψ_{M,N} = 5^{−1/2}v_M(θ)cos(Nθ), N > 2M. Then the spectrum is in
±[N−M,N+M]; ‖F_M‖_2² = 1 + M(2M+1)/(3(M+1)) ≤ 1 + 2M/3 gives ‖v_M‖_2² ≤ 1 + 2 + 1 + 2/3 < 5, so ‖ψ_{M,N}‖_2 ≤ 1; v_M ≥ 1 gives ∫|ψ_{M,N}| ≥ 2/(π√5). For |θ| ≤ 1/(M+1), F_M(θ) ≥ 4(M+1)/π²
(from |sin x| ≥ 2|x|/π on |x| ≤ π/2 and |sin(θ/2)| ≤ |θ|/2), so for p > 2, ∫v_M^pdμ ≥ M^{−p/2}(4(M+1)/π²)^p/(π(M+1)) → ∞; and ∫v_M^p|cos Nθ|^pdμ → ∫v_M^pdμ·∫|cos θ|^pdμ as N → ∞ (Fejér's lemma). Choosing M_i = i and N_i
inductively (N_i > 2M_i, N_i − M_i > N_{i−1} + M_{i−1}, and N_i so large that ‖ψ_{M_i,N_i}‖_p ≥ ½5^{−1/2}(∫|cos θ|^pdμ)^{1/p}‖v_{M_i}‖_p for the finitely many exponents p = 2 + 1/l, l ≤ i) gives a system with disjoint blocks
±[N_i − M_i, N_i + M_i], covered by Corollary B with n = 1, K = 2, and sup_i‖ψ_{M_i,N_i}‖_p = ∞ for every p > 2 (given p, take l with 2 + 1/l ≤ p and use that norms increase with p). [proved]

**E2 (Corollary C, not orthogonal).** Let {φ_j}_{j≥1} be real orthonormal, ‖φ_j‖_∞ ≤ D, 0 < t < 1, ψ_j = (φ_j + tφ_{j+1})/(1+t). Then (B) holds (‖Σc_jψ_j‖_2 ≤ (1+t)‖c‖/(1+t)), (ψ_j,ψ_{j+1}) = t/(1+t)² ≠ 0, and
G_j = (1+t)Σ_{i=0}^{j−1}(−t)^iφ_{j−i} satisfies (G_j,ψ_k) = Σ_i(−t)^i(δ_{j−i,k} + tδ_{j−i,k+1}) = δ_{jk} (for k < j the two terms (−t)^{j−k} and t(−t)^{j−k−1} cancel; for k > j there are none) and ‖G_j‖_∞ ≤ (1+t)D/(1−t). [proved]

**E3 (an orthonormal system covered by Corollary B with n = 2, but not by Corollary C).** For i ≥ 1 let M_i ≥ 30, M_i → ∞, Q_i > M_i, P_i > Q_i + M_i, Q_{i+1} − M_{i+1} > P_i, and
u_i = √2cos(P_iθ), w_i = F_{M_i}(θ)cos(Q_iθ)/ν_i, ν_i = ‖F_{M_i}cos(Q_i·)‖_2, ψ_{i,±} = (u_i ± w_i)/√2.
The spectra ±P_i and ±[Q_i−M_i,Q_i+M_i] are disjoint, so {u_i,w_i} is orthonormal and {ψ_{i,±}}_i is orthonormal, with both ψ_{i,±} in the block Λ_i = ±([Q_i−M_i,Q_i+M_i] ∪ {P_i}) (4 intervals), and the Λ_i are pairwise disjoint.
F_M² has degree ≤ 2M < 2Q, so ν_i² = ½‖F_{M_i}‖_2² ≥ ½(1 + M_i/3) ≥ 11/2. Hence ‖w_i‖_1 ≤ 1/ν_i, and ∫|ψ_{i,±}| ≥ (‖u_i‖_1 − ‖w_i‖_1)/√2 = 2/π − 1/(√2ν_i) ≥ 2/π − 11^{−1/2} > 1/3. But for 1 < q < 2, with 1/q = θ + (1−θ)/2, θ ∈ (0,1),
‖ψ_{i,+} − ψ_{i,−}‖_q = √2‖w_i‖_q ≤ √2‖w_i‖_1^θ‖w_i‖_2^{1−θ} ≤ √2ν_i^{−θ} → 0, so the system is not uniformly minimal in any L^q, q < 2: no biorthogonal system bounded in some L^p, p > 2, exists. Corollary B applies with n = 2. [proved]
So Corollary B reaches orthonormal systems with ∫|ψ_j| ≥ β that are outside the bounded, the L^p-bounded and the uniformly minimal cases.

Numerical sanity checks (evidence only): `code_A/check_examples.py` (E1–E3: norms, ∫|ψ|, Gram matrices, biorthogonality to 1e−15; Lemma 3.1: fraction of successful random choices ≥ 0.75 in the tests) and `code_A/simulate_iteration.py`
(the coefficient bookkeeping of Step 2 with adversarial errors of size ½c_kb_k: failing mass always ≤ ¾b_k², all targets reached). Run with `nice -n 10 python3 <file>`.

---------------------------------------------------------------------------------------------------------------------------

## 5. The intermediate spaces suggested in the brief are immediate (known)

Let S*F = sup_{m≤n}|S_{m,n}F|. Under (B) and ∫|ψ_j| ≥ β, Nazarov's theorem [N97, Part 2, Theorem, p = ∞] gives (for Σa_j² = 1) a real F with ‖F‖_∞ ≤ (3π/2)β^{−2} and |(F,ψ_j)| ≥ a_j; the Carleson–Hunt theorem
‖sup_n|S_{−n,n}g|‖_p ≤ C_p‖g‖_p (1 < p < ∞, [H68]) then gives S*F ∈ L^p for every p < ∞, ‖S*F‖_p ≤ C'_pβ^{−2}. (Reduction to symmetric sums: S_{0,n}F = S_{−n,n}(S_{[0,∞)}F), S_{[0,∞)} is bounded on L^p, S_{m,n}F = S_{0,n}F − S_{0,m−1}F for
0 < m ≤ n, negative frequencies by the reflection θ ↦ −θ, and m < 0 ≤ n by splitting at 0.) So "S*F ∈ L^p for all p < ∞ and |(F,ψ_j)| ≥ a_j" is **not** a new partial result; the same is true for exponential integrability of the maximal
symmetric partial sums of bounded functions (Hunt; see Bilyk–Grafakos, Collect. Math. 2006, eq. (4), for indicator functions; not used here). The first spaces with content lie beyond what boundedness gives: for F = sgn(sin θ),
S*F ≥ |S_{[0,∞)}F| ≥ (1/π)log(1/|θ|) near 0 (`targets/u-large-bessel/constructor_A.md`, Lemma 1.4), so S*F ∉ exp(L^r) for r > 1.

---------------------------------------------------------------------------------------------------------------------------

## 6. Bang's argument for the U-ball: the precise missing lemma

**Lemma 6.1 (Bang's principle for a convex functional; Bang, Nazarov [N97, Part 3] for metric projections).** *Let H be a real Hilbert space, R: H → [0,+∞] convex, lower semicontinuous, not ≡ +∞, Q(g) = ‖g‖² + R(g), and
Φ(f) = sup_{g∈H}(2(f,g) − Q(g)).
(i) The supremum is attained at a unique point Gf. (ii) For all f, f' ∈ H, Φ(f) − Φ(f') = 2(Gf,f − f') − D(f,f'), where D(f,f') = Φ(f') − (2(f',Gf) − Q(Gf)) ≥ ‖Gf − Gf'‖².
(iii) For every h ∈ H: D(f,f') ≥ 2(f' − f,h) − E_f(h), E_f(h) := Q(Gf + h) − Q(Gf) − 2(f,h) ≥ 0.*
*Proof.* 2(f,g) − Q(g) = ‖f‖² − ‖f − g‖² − R(g); the function g ↦ ‖f − g‖² + R(g) is lower semicontinuous, strongly convex and coercive, so it has a unique minimizer. This gives (i), and for A(g) = 2(f',g) − Q(g),
A + ‖·‖² is concave, so for 0 < t < 1, A(Gf') ≥ A(Gf' + t(g − Gf')) ≥ (1−t)A(Gf') + tA(g) + t(1−t)‖g − Gf'‖²; dividing by t and letting t → 0, A(Gf') − A(g) ≥ ‖g − Gf'‖². With g = Gf this is D(f,f') ≥ ‖Gf − Gf'‖².
The identity in (ii) is the definition of D and Φ(f) = 2(f,Gf) − Q(Gf). For (iii), Φ(f') ≥ 2(f',Gf + h) − Q(Gf + h); subtract 2(f',Gf) − Q(Gf). E_f(h) ≥ 0 because Gf maximizes 2(f,·) − Q. ∎

*Consequence (sign maximizers).* For a finite real system with (B), a_j > 0, f_ε = Σε_ja_jψ_j, let ε̄ maximize ε ↦ Φ(f_ε) on the finite set {±1}^J (a maximizer exists), f = f_ε̄, f'_j = f − 2ε̄_ja_jψ_j. Since Φ(f) ≥ Φ(f'_j), (ii) gives
4ε̄_ja_j(Gf,ψ_j) ≥ D(f,f'_j) ≥ max{ ‖Gf − Gf'_j‖², a_j²·sup_k[−4ε̄_j(ψ_j,k) − a_j^{−2}E_f(a_jk)] }.   (6.1)
So |(Gf,ψ_j)| ≥ c·a_j follows from a non-degeneracy estimate at the maximum: a test direction k with −ε̄_j(ψ_j,k) ≥ c_1 along which the second-order excess a_j^{−2}E_f(a_jk) (≈ ½D²Q(Gf)(k,k) if Q is twice differentiable at Gf) is at most c_2 < 4c_1.
For R = +∞ outside a closed convex set B and 0 on B, Gf = Pf is the metric projection, and (6.1) is Nazarov's inequality ε̄_j(Pf,ψ_j) ≥ ‖Pf − Pf'_j‖²/(4a_j).
For U take H = L²(𝕋;ℝ), B = B_s = {g : ‖g‖_U ≤ s}; it is convex and closed in L² (S_{m,n} is continuous from L² to L^∞).

*Remark (soft penalties, heuristic).* With Q(g) = ‖g‖² + λ∫Ψ(S*g)dμ (S* a smoothed maximal partial sum) and Ψ(t) = t^p, the excess is bounded by weighted estimates ∫Ψ''(S*Gf)|S*k|²dμ ≤ C, which can be obtained from Carleson–Hunt with the A_1 weight
(M((Ψ''(S*Gf))^r))^{1/r}. This works only when Ψ''^r is controlled by the a priori bound ∫Ψ'(S*Gf)S*Gf dμ ≤ C/λ for some r > 1, i.e. for Ψ of polynomial growth, and then it yields S*F ∈ L^p, which is immediate anyway (§5). Not claimed as a theorem.

**(ND_U) [open].** *There are s ≥ 1 and c > 0 depending only on β such that for every finite real system with (B) and ∫|ψ_j| ≥ β, all a_j > 0 with Σa_j² ≤ 1 and every maximizing ε̄ (for B = B_s):
‖P(f_ε̄) − P(f_ε̄ − 2ε̄_ja_jψ_j)‖_2 ≥ c·a_j for all j.*

**Proposition 6.2 (conditional).** *If (ND_U) holds, then for every finite real system with (B), ∫|ψ_j| ≥ β and Σa_j² ≤ 1 there is F ∈ U with ‖F‖_U ≤ 5s/c² and |(F,ψ_j)| ≥ a_j; for countable systems the same holds with F ∈ U^∞.*
*Proof.* Finite systems (drop a_j = 0): by (6.1) F_0 = (4/c²)P(f_ε̄) satisfies ε̄_j(F_0,ψ_j) ≥ a_j, ‖F_0‖_U ≤ 4s/c². Let F = (5/4)(F_0)_r (Poisson mean); F ∈ U, ‖F‖_U ≤ 5s/c², and (F,ψ_j) → (5/4)(F_0,ψ_j) as r → 1 for the finitely many j,
so for r close to 1 |(F,ψ_j)| ≥ a_j. Countable systems: exhaust J by finite sets; the solutions are bounded in L² by 5s/c² ((F1)); a weak limit F has |(F,ψ_j)| ≥ a_j for all j, and ‖F‖_U ≤ 5s/c² since this ball is convex and L²-closed, hence weakly closed. ∎

*Remarks.* For B = s·(unit ball of L^∞) with s = 4/β, the analogue of (ND_U) is Nazarov's truncation computation (‖Pf − Pf'_j‖ ≥ βa_j), which works because f − Pf is supported on the small set {|f| > s}. For B_s the normal vectors f − Pf are sums of partial-sum
operators applied to measures carried by the contact sets {|S_{m,n}Pf| = s} of many windows, and the Dirichlet kernels spread them over the circle; so the locality is lost. The lifted variants tested in `targets/u-large-bessel/constructor_A.md` (§5) fail numerically; (ND_U) itself was not tested.
Theorem A does not go through (ND_U).

---------------------------------------------------------------------------------------------------------------------------

## 7. Relation to N139; what stays open

Corollary B answers N139 affirmatively for the natural class of systems with separated spectra: arbitrary real functions with ∫|ψ_j| ≥ β, at most n per frequency block, blocks pairwise disjoint (for example ±[N_i,N_{i+1})). The functions inside a block can be anything (unbounded in every L^p with p > 2, nearly
parallel). By Corollary C it also covers all Bessel systems that are uniformly minimal in some L^q, q < 2. Still open: systems with unboundedly many functions with overlapping spectra (by Remark 3.3 this is the whole of N139 already for one block), general orthonormal systems with ∫|ψ_j| ≥ β, and (ND_U).

*Where the method stops (heuristic).* In Theorem A a correction of one group does not move the coefficients of other groups at all. If test functions of neighbouring blocks interact (for example overlapping blocks ±[N_i,N_{i+2})), then a correction moves
coefficients that were already fine. A coefficient that receives its own fresh random amplitude recovers with large probability, but one that is only moved, by an amount comparable to its target, can break with probability up to about ½; giving fresh
amplitudes to all moved coefficients spreads along the chain of neighbours. With interactions that are only small in ℓ² (as for a general orthonormal system and test functions sgn ψ_j) the same loss appears. Controlling this simultaneous interaction is exactly what Bang's argument does for L^∞ and C(𝕋).

---------------------------------------------------------------------------------------------------------------------------

## 8. Literature and novelty

Read: [N97] in the author's English text (web copy; Part 1 with the de Leeuw–Kahane–Katznelson theorem and the remark that for non-orthogonal systems one can no longer correct one coefficient without influencing the others; Part 3 with the Proposition for U(𝕋)), [Ki95] (full text online: abstract, §2.5, Theorem 4), problem sheet N139,
`targets/u-large-bessel/` (NOTE, AUDIT, constructor_A; unaudited there). Web searches on 21 December 2026: the coefficient problem with uniformly convergent Fourier series, Bessel/biorthogonal systems and disjoint spectra; Kislyakov's sharp correction theorem; Hunt's exponential estimate. Found but not relevant:
arXiv:2503.14133 (2025), the Kahane–Katznelson–de Leeuw theorem for C(𝕋^d) and the exponential system. Relevant and read in part: Kislyakov [Ki88] (introduction, Part II, Theorem 4, Lemma 3 and the remark after it): for spaces X with an interpolation property (his axiom A1, which
follows from a weak type (1,1) inequality for X*; for X* = U* this is Vinogradov's theorem) it treats *orthonormal* systems uniformly bounded in L^∞, or in L^s with s > 2, and sets E of frequencies for the exponential system; his earlier paper [Ki81] is cited there. I found nothing on U(𝕋)
for spectral block systems, non-orthogonal systems with bounded biorthogonal systems, or groups of functions.
- Theorem A, Corollary B: NEW AS FAR AS WE CAN TELL. The method is classical (de Leeuw–Kahane–Katznelson minor corrections, in the form used by Kislyakov, and his correction theorem); new are the grouping, the random amplitudes that let one test function serve a whole group (this
  replaces the correction of single coefficients, which fails for non-orthogonal systems [N97, Part 1]), and the localization of the test functions sgn ψ_j to spectral blocks by L^p-bounded projections.
- Corollary C: the orthonormal case is KNOWN (Kislyakov [Ki88]; bounded case quoted in [N97]); for non-orthogonal systems NEW AS FAR AS WE CAN TELL, but a specialist may regard it as routine.
- §5: KNOWN (immediate). Lemma 6.1 and (6.1): KNOWN for metric projections (Bang, Nazarov); the version for Q = ‖·‖² + R with the second-order excess is a routine extension. Proposition 6.2: routine.
Also seen: Kislyakov, On uniformly convergent double Fourier series, Zap. Nauchn. Sem. LOMI 178 (1989) (abstract: ℓ² sequences are majorized by coefficients of uniformly convergent double Fourier series; exponential system), and
work on correction with sparse spectrum (J. Math. Sci. 2010, DOI 10.1007/s10958-010-0192-7); neither concerns general systems.

References.
[N97] F. L. Nazarov, The Bang solution of the coefficient problem, Algebra i Analiz 9 (1997), no. 2, 272–287; English transl. St. Petersburg Math. J. 9 (1998), no. 2, 407–419.
[Ki95] S. V. Kisliakov, A sharp correction theorem, Studia Math. 113 (1995), no. 2, 177–196.
[Ki88] S. V. Kislyakov, Fourier coefficients of continuous functions and a class of multipliers, Ann. Inst. Fourier (Grenoble) 38 (1988), DOI 10.5802/aif.1138 (issue and pages to be checked).
[Ki81] S. V. Kislyakov, Fourier coefficients of boundary values of functions analytic in the disc and in the bidisc, Trudy Mat. Inst. Steklov. 155 (1981), 77–94 (Russian) (cited from [Ki88]; not read).
[H68] R. A. Hunt, On the convergence of Fourier series, in: Orthogonal Expansions and their Continuous Analogues (Proc. Conf., Edwardsville, Ill., 1967), Southern Illinois Univ. Press, 1968, 235–255.

---------------------------------------------------------------------------------------------------------------------------

## 9. Steps an auditor should attack hardest

1. **Theorem A, Step 2, bad amplitudes:** P(t_i bad) ≤ n/(κτ) uses that F_k is fixed before the t_i are drawn, that γ_j is the same for the whole group's function G_i, and that the target B_i is the same for all j ∈ J_i (this is why the targets a_j are replaced by B_i). Check the measurability and the joint positive-probability argument (½ + ¼ < 1), also for infinite I_k.
2. **Theorem A, Step 2, failures:** a group i ∉ I_k is not disturbed because (G_{i'},ψ_j) = 0 for i' ≠ i; a failure after the Kislyakov step forces |(h,ψ_j)| > c_kB_i for some j ∈ J_i, and the sum is controlled by (B*) for the whole system. Check c_k^{−2}‖h‖_2² ≤ ¼b_k² and b_{k+1}² = ¾b_k².
3. **(K) in the two-sided norm:** [Ki95, §2.5 and Theorem 4] use the norm sup over k ≤ l of |Σ_{k≤j≤l}f̂(j)ζ^j|, as here. Check the passage from U^∞ to U (Poisson means) and that δ = λ^{−p/2} < 1/2.
4. **Corollary B:** the bilinear pairing Σ_mF̂(m)ψ̂(−m) and the role of Λ_i = −Λ_i; the Bessel constant after rescaling by n^{−1/2}; Lemma 3.1 (independence of R_l and u_l).
5. **Step 0 for infinite index sets:** a.e. convergence along a subsequence, the coefficient identities, Fatou for the p-th moment.
6. **Novelty** of Theorem A / Corollary B.

---------------------------------------------------------------------------------------------------------------------------

## 10. Proposed sheet text (section "Our progress" of N139)

```latex
\textbf{Partial result: systems with separated spectra.} Let real $\psi_j\in L^2(\mathbb T)$ satisfy $\|\psi_j\|_2\le1$ and $\int_{\mathbb T}|\psi_j|\,d\mu\ge\beta>0$.
Suppose that the spectra of the $\psi_j$ lie in pairwise disjoint symmetric sets $\Lambda_i=-\Lambda_i\subset\mathbb Z$, each a union of at most $K$ intervals
(for example $\Lambda_i=\pm[N_i,N_{i+1})$), and that each $\Lambda_i$ contains the spectra of at most $n$ of the $\psi_j$. Then for all $a_j\ge0$ with $\sum_ja_j^2\le1$ there is a real
$F\in U(\mathbb T)$ with $\|F\|_U\le C(\beta,n,K)$ and $|(F,\psi_j)|\ge a_j$ for all $j$; so $U(\mathbb T)$ is large with respect to $\{\psi_j\}$. The functions in one block can be arbitrary:
non-orthogonal, nearly parallel, unbounded in every $L^p$ with $p>2$. More generally, $U(\mathbb T)$ is large with respect to a real Bessel system divided into groups of at most $n$ functions if each group has a real
test function $G_i$, bounded in some $L^p$, $p>2$, with $|(G_i,\psi_j)|\ge\kappa>0$ for the $\psi_j$ of its group and $(G_i,\psi_j)=0$ for all other $\psi_j$. In particular, this holds for real Bessel systems that are uniformly minimal in $L^q$ for some $q<2$
(for orthonormal systems bounded in some $L^s$, $s>2$, this is known, see \cite{Ki88}).

\emph{Proof in brief.} For a block, a random combination of the functions $\operatorname{sgn}\psi_j$ gives $h_i$ with $\|h_i\|_\infty\le1$ and $|(h_i,\psi_j)|\ge\kappa(\beta,n)$ for all $\psi_j$ of the block; $G_i=S_{\Lambda_i}h_i$ is bounded in $L^4$ by M.~Riesz's theorem and is
orthogonal to all functions with spectra in the other blocks. Replace the targets $a_j$ in a group by $B_i=(\sum_{j}a_j^2)^{1/2}$ (sum over the group). Then iterate ``minor corrections'' as in the method of de Leeuw, Kahane and Katznelson: add
$\sum_it_iG_i$ over the groups that still fail, with independent random amplitudes $t_i$ uniform in $[-\tau B_i,\tau B_i]$; with probability at least $3/4$ one amplitude repairs all coefficients of its group, the sum is bounded in $L^p$ by Khinchine's inequality, and Kislyakov's correction
theorem returns it to $U(\mathbb T)$ with a small $L^2$ error, which by the Bessel inequality can spoil only groups of small total mass. The failing mass decreases geometrically, and the corrections converge in $U(\mathbb T)$.

\emph{What remains.} Systems with unboundedly many functions with overlapping spectra, in particular general orthonormal systems with $\int|\psi_j|\ge\beta$, remain open; already a bound independent of $n$ for a single block would settle the question for all finite systems.
(The weaker statement with $S^*F\in L^p$ for all $p<\infty$ follows immediately from Nazarov's $L^\infty$ theorem and the Carleson--Hunt theorem.)
% Add to thebibliography (uncomment; Ki88 is cited above):
% \bibitem{Ki95} S.~V.~Kisliakov, \emph{A sharp correction theorem}, Studia Math. \textbf{113} (1995), no.~2, 177--196.
% \bibitem{Ki88} S.~V.~Kislyakov, \emph{Fourier coefficients of continuous functions and a class of multipliers}, Ann. Inst. Fourier (Grenoble) \textbf{38} (1988), DOI 10.5802/aif.1138. (check issue and pages)
```
