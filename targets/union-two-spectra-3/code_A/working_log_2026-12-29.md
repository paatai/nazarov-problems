Curated by Paata Ivanisvili

Working log of constructor A, 29 December 2026 (target union-two-spectra-3). Superseded by constructor_A.md; kept for the record. Statements here are
working notes: some are superseded (e.g. the box-truncated version of Proposition B and its constants) and some are heuristic. Only constructor_A.md counts.

# N132 (union of two Zygmund spectra, all measures), target union-two-spectra-3: constructor report A
Tuesday 29 December 2026. Skeleton saved 11:20 PT; work in progress.

**Status: IN PROGRESS** (nothing below is claimed yet).

## 0. Working log (ideas, in the order tried)
- Read: sheet N132, `targets/zygmund-union`, `zygmund-union-2` (incl. `NOTE_below_half.md`), `union-two-spectra-2`, `catalog/recheck/reverse_audit_2.md`.
- Known: uniform bound for mu(E) > 1/2; equivalence of the question with a uniform count of bad directions.

## 1. The reduction (what is used from earlier work)
Notation: Λ = Λ_1 ⊔ Λ_2, R(Λ_j) ≤ R; P_j = projection on L²_{Λ_j}; e_k = character k; ρ_v etc. as in the coordinator's note.

(1a) *Limit object* (Appendix A of `catalog/recheck/sweep_2026_12_29_older/notes_A.md`, Step 0). If the uniform statement fails for R, there are finite pairs
Λ^{(n)}, f_n with ‖f_n‖ = 1, μ{|f_n| ≤ 1/n} ≥ m > 0. In the ultraproduct we get a Loeb space X with an action of the internal circle *𝕋, the space 𝒮 of standard
parts of internal polynomials with spectrum in the internal Λ (bounded in L⁴), and 0 ≠ f ∈ 𝒮 that vanishes on Z, μ(Z) ≥ m.
(1b) *Shifts* (Zygmund, Nazarov; loc. cit. Step 3). If for every E' ⊂ X with μ(E') > 0 there are ε(E') > 0, N(E') < ∞ such that
dim{g ∈ 𝒮 : g = 0 on E''} ≤ N(E') for all E'' ⊂ E' with μ(E'∖E'') ≤ ε, then no such f exists. So the question is "bounded dimension":
**(BD)** there are no Z of positive measure and infinite orthonormal families in 𝒮 vanishing on Z, in the stable form just stated.
(1c) By (1b) and Lemma X/S of `targets/zygmund-union` (A2, A7.1) this is the same as the uniform count of singular values of P_2χ_EP_1 near μ(E).

## 2. Working log, 14:55-15:40 PT: the key idea (to be made rigorous)
Setting: ρ = N^{-1}Σγ_i⊗γ̄_i (N infinite), u(x) = N^{-1/2}(P_1γ_i(x))_i, v(x) = N^{-1/2}(P_2γ_i(x))_i ∈ H; γ_i = 0 on Z, so u = −v on Z.
(2a) [second order] R(Λ_1) ≤ R ⟹ for every bounded multiplier m on Λ_1: ⟨(M_mu)(x), u(x)⟩ = Σ_vρ_v m(v) for a.e. x. In particular
⟨u(x+t),u(x)⟩ = ω_1(t)/2 a.e. for each shift t. Same for v. So ⟨u(x+t),v(x)⟩ = −ω_1(t)/2 on Z.
(2b) [fourth order, NEW] For D^m_k = Σ_{v−u=k}ρ(v,u)m(v) (Fourier coefficients of ⟨M_mu(x),v(x)⟩) one has
‖D^m‖² = Σ_{v−v'=u−u'≠0}ρ(v,u)ρ(u',v')m(v)m̄(v') + O(1/N), and |ρ(v,u)ρ(u',v')| ≤ (ρ_vρ_{v'}ρ_uρ_{u'})^{1/2} with at most R partners. So this is a
quadratic form with a HILBERT-SCHMIDT kernel on L²(Λ_1,ρ): m ↦ D^m is compact, i.e. finite rank up to ε.
(2c) Exact aligned case (all blocks give the same product; the F_p^3 example): D^m = const·⟨m,1⟩D, so g(x−t) = (ω_2(t)/ω_1(t))g(x) as long as ω_1(t) ≠ 0,
while |ω_W(t)| = |ω_1(t)ω_2(t)|. On a connected group |ω_1(t)| takes intermediate values: contradiction. (Real-variable form: ℓ(k) = tk is additive in every
coordinate system (v,u)_i, the functions ℓ(v_i) are orthogonal for different i, and Bessel's inequality leaves at most 2 blocks.) In F_p there are no small t.
Plan: combine (2b) with small shifts to prove bounded dimension in general.

## 3. Working log, 15:40-17:00 PT: what the key idea gives, and where the difficulty sits now
Purely arithmetic form of the missing lemma (no set Z in it):
**(ARITH)** Λ_1, Λ_2 ⊂ ℤ, R(Λ_j) ≤ R. If ρ ≥ 0, tr ρ = 1, ‖ρ‖ ≤ η, D_k = Σ_{v−u=k}ρ(v,u) (v∈Λ_1,u∈Λ_2) and max|D_k| ≤ η, then Σ|D_k|² ≤ ε(η,R) → 0.
By the coordinator's (a),(b), (ARITH) ⟹ bounded dimension ⟹ N132 for all sets. In F_p^3 it is false (coordinator's example). Findings:
(3a) *Exact aligned blocks* (V_i×U_i ∋ (v,u) ↦ v−u a bijection onto the same set of labels for i=1..N, R=1): N ≤ 2 in every torsion-free group.
Proof: labels P uniform; rows X_i, columns Y_i; X_i⊥Y_i (product), X_i⊥X_j, Y_i⊥Y_j (R=1). A real character ℓ (torsion-free) gives ℓ(P)=ℓ_i(X_i)+ℓ'_i(Y_i)
for all i; ℓ_1,…,ℓ_N are orthogonal, so by Bessel Σ_i‖ℓ_i‖² ≤ ‖ℓ‖², likewise Σ‖ℓ'_i‖² ≤ ‖ℓ‖², and ‖ℓ_i‖²+‖ℓ'_i‖²=‖ℓ‖²; so N ≤ 2. (In F_p no real ℓ.)
(3b) *With constant losses* Bessel does not suffice: the "chain model" (labels ℓ(k)∈[0,1], v spread over a long interval [0,L]) passes all second order tests.
It is the same as: f = Σ_{v∈V}c_v e(vx) of band [0,L], φ a slow unimodular function, φ̄f = h with spectrum U, R(V),R(U) ≤ R.
(3c) *Lattice models* (V_i,U_i = complementary sublattices E_i⊕E'_i of ℤ^{2h}, labels (P,Q(P)), Gaussian weights): N ≤ 2 up to bounded dimension, also with
constant losses, by the product formula: s_i = 2π_i−1 ≡ 1 mod 2, eigenvalues λ of s_is_j satisfy |Norm((λ−1)/2)| ≥ 1. So no counterexample of this type.
(3d) Combinatorial form of the chain model: a "stable Piccard theorem": two B_2-sets in ℤ such that a proportion ≥ c of the differences v−v' of the first
are differences u−u' of the second, with no popular shift k = v−u and with every k used by many pairs, should not exist.

## 4. Working log, 17:00-17:30 PT
- The coordinator's (C) is the dual form of (ARITH): N blocks V_i×U_i with a common flat W(v−u) of operator norm ≥ c on each block.
- *Exact grids and unique factorization.* If Q = V_i − U_i (all differences distinct, i=1..N) in a torsion-free group, then Q(z)=V_i(z)U_i(1/z) in the Laurent
  polynomial ring, a UFD; two grids i≠j give Q = G·H·H'·K with V_i=GH, V_j=GH'. (Second reason why exact grids are rigid.)
- *Design identity.* For an exact 2-design structure (every pair v,v' has exactly one common shift k, |V_k| = L) every real additive function satisfies
  σ(k)² ≤ (4/L)σ(v)²: shifts are small compared with the spread of the spectrum in every real direction. This is the chain model.
- The range between "exact" (impossible) and "constant proportion" is open: c(L) := largest proportion of pairs (v,v') of a B_2-set V that are matched with pairs of
  a B_2-set U through shifts k with L ≤ |V_k| ≤ η|V|. In the planar examples (P ∈ ℤ², slopes ±λ) c(L) ≈ 1/L (Szemeredi-Trotter). (ARITH), R=1, says c(L) → 0 (L → ∞).

## 5. Lemma A: (ARITH) implies the uniform theorem for all sets [complete proof]
Notation. Λ_1,Λ_2 ⊂ ℤ finite, disjoint, R(Λ_j) ≤ R, Λ = Λ_1∪Λ_2. State: matrix ρ ≥ 0 on ℓ²(Λ), tr ρ = 1; ρ_v = ρ(v,v);
D_k(ρ) = Σ_{v∈Λ_1,u∈Λ_2,v−u=k}ρ(v,u).
**(ARITH_R)** For every ε > 0 there is η = η(ε,R) > 0 such that for all such Λ_1,Λ_2 and all states ρ with ‖ρ‖ ≤ η (operator norm):
Σ_{k:|D_k(ρ)|≤η}|D_k(ρ)|² ≤ ε.
**Lemma A.** If (ARITH_R) holds, then C(E,Λ_1∪Λ_2) ≤ F_R(μ(E)) for all (also infinite) Λ_1,Λ_2 with R(Λ_j) ≤ R and all E of positive measure.
*Proof.* By `paper/zygmund-union` (Lemma 2.1, Prop. 3.4 and Thm 1.7; C1, C5 of the note `zygmund-union/NOTE.md`) it is enough to find for each m∈(0,1) numbers
N, c > 0 depending on R, m only such that for finite disjoint Λ_1,Λ_2 and μ(E) = m the operator T_E = P_Λχ_EP_Λ has fewer than N eigenvalues < c.
Let κ = m − sin(πm)/π > 0, c = κ/2, and suppose there are orthonormal γ_1,…,γ_N ∈ L²_Λ, eigenfunctions of T_E with eigenvalues < c. Put
ρ = N^{-1}Σγ̂_i⊗conj γ̂_i. So ‖ρ‖ = 1/N, |ρ(v,u)| ≤ (ρ_vρ_u)^{1/2} ≤ 1/N, ‖ρ‖²_HS = 1/N. Let F = N^{-1}Σ|γ_i|² = F_1+F_2+2Re g, F_j = N^{-1}Σ|P_jγ_i|²,
g = N^{-1}ΣP_1γ_i·conj P_2γ_i = Σ_kD_ke_k. Then ∫_EF < c.
(1) With p_j = ∫F_j, p_1+p_2 = 1: ‖F_j−p_j‖² = Σ_{r≠0}|Σ_{v−v'=r}ρ(v,v')|² ≤ R‖ρ‖²_HS = R/N (Cauchy-Schwarz, at most R terms; v,v'∈Λ_j).
(2) |g| ≤ (F_1+F_2)/2, so ‖g‖ ≤ ½(1+2(R/N)^{1/2}) ≤ 1 if N ≥ 4R. Let ε > 0, η = η(ε,R), 1/N ≤ η, K = {k:|D_k| > η}. Then |K| ≤ η^{-2}, and by (ARITH_R)
‖g − g_K‖² ≤ ε for g_K = Σ_{k∈K}D_ke_k. Hence ∫_EF ≥ ∫_E(1+2Re g_K) − 2(R/N)^{1/2} − 2ε^{1/2}.
(3) For k∈K let V_k = {v∈Λ_1: v−k∈Λ_2}, U_k = V_k−k. For k≠k' we have |V_k∩V_{k'}| ≤ R (v−k, v−k' ∈ Λ_2 represent k'−k ≠ 0) and |U_k∩U_{k'}| ≤ R. Let 𝒮 be the
set of all v∈V_k (k∈K) such that v∈V_{k'} or v−k∈U_{k'} for some k'∈K, k'≠k; for each k at most 2R|K| elements of V_k are of this kind. Call a pair (v,v−k) good if
v∈V_k is not of this kind. Good pairs (over all k∈K) are pairwise disjoint. Since |ρ(v,u)| ≤ 1/N, 1+2Re g_K differs from
G = Σ_{v∈Λ}ρ_v + 2ReΣ_{good (v,u)}ρ(v,u)e_{v−u} by at most 2|K|·2R|K|/N ≤ 4Rη^{-4}/N in sup norm. For a good pair with k = v−u ≠ 0 (Λ_1∩Λ_2=∅), using |χ̂_E(k)| ≤ sin(πm)/π (bathtub
principle), ∫_E(ρ_v+ρ_u+2Reρ(v,u)e_k) ≥ (ρ_v+ρ_u)(m − |χ̂_E(k)|) ≥ κ(ρ_v+ρ_u); the other v contribute mρ_v ≥ κρ_v. So ∫_EG ≥ κ.
Altogether κ/2 = c > κ − 4Rη^{-4}/N − 2(R/N)^{1/2} − 2ε^{1/2}. Take ε = (κ/16)², η = η(ε,R) and then N so large (depending on R, m) that the first two errors are ≤ κ/8 each:
κ/2 > κ − κ/8 − κ/8 − κ/8, a contradiction. ∎
*Remark.* Only the implication is claimed. For sets E with μ(E) > 1/2 no (ARITH) is needed: |g| ≤ ½(F_1+F_2) gives F ≥ … (known theorem).

## 6. Working log, 16:15-17:15 PT: the nearly exact case of (ARITH), R = 1
Suppose f_a = Σ_{v∈V_a}α(v)e_v, h_a = Σ_{u∈U_a}β(u)e_u (a = 1..A, unit norms, flat), ∪V_a and ∪U_a B_2-sets, and f_a ≈ w h_a for one unimodular w (this is what
almost maximal alignment means). Then f_a f̄_b ≈ h_a h̄_b, so (a≠b) for most pairs (v_a,v_b) there are u_a,u_b with v_a−v_b = u_a−u_b, k = v_a−u_a = v_b−u_b.
(6a) The pairs (v_a,v_b), (u_a,u_b), (v_a,u_b), (v_b,u_a) are all (almost) independent and uniformly distributed (weights |α|²,|β|²): for (v_a,u_b) use that
v_a+u_b = v_b+u_a and that all sums in V_b+U_a are different. So for a real additive ℓ: Var ℓ(k) = Cov(ℓ(v_a)−ℓ(u_a), ℓ(v_b)−ℓ(u_b)) = 0 up to an error
O(ε^{1/2}·max|ℓ(v)|²), ε = proportion of exceptional pairs. Hence, in a torsion-free group, exact alignment forces one popular shift (A ≥ 2 is enough).
(6b) With errors: Var ℓ(k) ≤ Cε^{1/2}·(spread of ℓ on V)². So near-exact alignment is possible only for "chains": spectra whose ℓ-spread is ≥ cε^{-1/4} times
the spread of the shifts k, for EVERY real character ℓ. Bounded functions of ℓ instead of ℓ give nothing more: an infinitely long chain is consistent with all pair statistics.
(6c) For chains: f_a is a function of band [0,L] (unit = spread of k), w is slow (band ≈ 1), f_a = w h_a. In the exact case Piccard's theorem (or the UFD argument) excludes it.

## 7. 16:20-17:00 PT: (ARITH) IS FALSE in Z (truncation of the finite-field example) [short argument; to be polished]
p prime, K = {(x,y,xy)} in F_p^3, V_l = {(s,ls,ls^2)}, U_l = {(-t,lt,lt^2)}, V_l - U_l = K for each l in F_p^* (coordinator's example). Identify F_p with
{0,...,p-1}, cut to the box B = [0,p/4)^3: V'_l = V_l∩B, U'_l = U_l∩B, regarded as subsets of Z^3. Differences of elements of B are determined by their residues mod p,
so R(U_l (x_l+V'_l)) <= 1 in Z^3+Z^{p-1} (x_l = unit vectors), same for U'. All labels v-u lie in K' = {k in (-p/4,p/4)^3 : k mod p in K}, |K'| <= p^2. By Weil/Gauss sums
|V'_l|, |U'_l| ~ p/64 for most l. So N ~ p grids V'_l x U'_l -> K' have density >= c = 64^{-2} in K', and the state rho = average of the projections on the
normalized (1_{V'_l}, 1_{U'_l}) has max D_k ~ 1/p, but sum |D_k|^2 >= c' > 0. A generic homomorphism to Z puts this into Z. So:
**(ARITH_R) fails for every R >= 1; bounded dimension cannot follow from the arithmetic of the pair alone; (C) fails too.** Lemma A stays true but is empty.
Consequence: does such a grid give functions that VANISH on sets of positive measure? In time space (x = (xi+y)/p) the truncated sums are smooth interpolations of
the finite-field functions, f'_l(x) = sum_{m in Z^3} chi^(y-m) f_l(xi+m), f_l = phi h_l, and phi(xi+m), m small, behave like independent phases.
Idea for a COUNTEREXAMPLE to N132: many scales; at each scale use such a flat multiplier to push |f| towards 0 (martingale), so that the limit vanishes
on a set of measure >= m.

## 8. 16:30-17:10 PT: a multi-scale model for counterexamples ("code substitution")
Work with H-valued functions (f_a)_a, realised as f = sum_a e(x_a) f_a with new independent coordinates x_a; |f| is small where F = sum_a|f_a|^2 is small.
Let (u_a), (v_a) be the parts with spectrum in Λ_1, Λ_2, |u|^2 = |v|^2 = 1/2 a.e. (Zygmund), g = <u,v>, F = 1+2Re g. Take a new group with "codes": functions a^{ij}_a(ξ)
with sparse flat spectra, different for different a, whose correlations avg_a a^{ij}_a conj a^{kl}_a are given bounded functions of ξ (Section 7 supplies such codes: h_l and phi h_l).
Substitution: u'_a = a^{11}_a(ξ)u_a(x) + a^{12}_a(ξ)v_a(x), v'_a = a^{21}_a(ξ)u_a(x) + a^{22}_a(ξ)v_a(x). MIXING OF THE TWO SPECTRA IS ALLOWED: popular differences k = v-u of the
old pair do not stay popular, because the code differences are different for different a. So the Gram matrix G = [[1/2,g],[conj g,1/2]] is transformed by a random CP map
G' = M_ξ(G), with the only constraint that (a^{i1}, a^{i2}) are orthogonal with constant norms p_{i1}+p_{i2} = 1 (i = 1,2) (this is R bounded), while the 2x2 matrix of the
correlations between row 1 and row 2 is a free contraction-valued function of ξ. Question for this model: can P(F_n <= eps E F_n) stay >= m for all eps?

## 9. 16:30-16:55 PT: what the truncated example does and does not give (exact extra condition for a counterexample)
(9a) In F_p^3 one has f_l conj(h_l) = phi = e_p(-xi_1 xi_2/xi_3) for all l (unimodular, phase equidistributed). For Z = {arg phi in an arc of length 2 pi m},
<1_Z f_l, h_l> = int_Z phi = sin(pi m)/pi in modulus: the cross compression P_2 1_Z P_1 has p-1 singular values EQUAL to the bathtub bound sin(pi m)/pi, with
sup_{r≠0}|1_Z^(r)| = O(p^{-1/2}). In the box truncation the same holds up to a constant factor (cell-wise lift of phi; Weil bounds for the off-diagonal terms).
So: (C) fails even for indicators, but only at the level sin(pi m)/pi < m. Lemma S (uniform count of singular values > m - delta) is NOT contradicted;
it can only hold with delta_R(m) <= m - sin(pi m)/pi (approx. pi^2 m^3/6). [to be written as Proposition B]
(9b) EXACT EXTRA CONDITION for a counterexample (from Section 5 and the bathtub principle): in the limit one needs a state with g = sum_k D_k e_k satisfying
g = -1/2 on a set of measure m, i.e. singular values of P_2 1_Z P_1 equal to m on infinitely many directions; with unimodular common products
(all aligned constructions above) the phase of g is spread and |int_Z g| <= (sin(pi m)/pi)/2. A counterexample must produce a common product whose phase is
concentrated (real-valued, ±1-like). In F_2^n this is trivial; in connected groups no construction is known to me.
(9c) Row argument fails: for y in Z, u(y) = -v(y) only gives that the column functions Phi_b = <f(.), f^(b)> (spectrum in all of Lambda) vanish on Z; the
in-block coherence (rho constant on blocks V_l x U_l) makes the off-diagonal part of rho_22 dominate every column, so Zygmund for Lambda_1 ∪ {b} cannot be used.

## 10. Proposition B: (ARITH) and (C) are false in ℤ [complete proof]
Notation: p prime, p = 2h+1, e_p(x) = e(x/p); I = {0,…,h}; for λ∈{1,…,p−1}: v_λ(s) = (s, λs, λs²) mod p, u_λ(t) = (−t, λt, λt²) mod p, read in {0,…,p−1}³;
V_λ = {v_λ(s)} ∩ I³, U_λ = ({u_λ(t)} ∩ I³)∖{0}. D_k(ρ) as in Section 5.
**Proposition B.** (a) For every η > 0 there are disjoint finite Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ 1 and a state ρ on ℓ²(Λ_1∪Λ_2) with
‖ρ‖ ≤ η, max_k|D_k(ρ)| ≤ η and Σ_k|D_k(ρ)|² ≥ 1/324. So (ARITH_R) is false for every R ≥ 1.
(b) For every M there are a trigonometric polynomial Φ: 𝕋 → [0,1] with |Φ̂(r)| ≤ 1/M for all r ≠ 0 and disjoint finite Λ_1, Λ_2 ⊂ ℤ with
R(Λ_1), R(Λ_2) ≤ 1 such that the matrix (Φ̂(u−v))_{v∈Λ_1,u∈Λ_2} has at least M singular values ≥ 1/200. So no uniform version of (C) holds.
**Lemma B1.** For p ≥ p_0, |V_λ|, |U_λ| ≥ p/9 for all λ outside a set of at most 4p^{1/2} values.
*Proof.* 1_I(x) = Σ_aβ_ae_p(ax), β_0 = (p+1)/(2p), |β_a| ≤ 1/(2|a|) for 1 ≤ |a| ≤ h (geometric sum). So
|V_λ| = Σ_{a,b,c}β_aβ_bβ_cS(a,b,c), S(a,b,c) = Σ_se_p((a+λb)s+λcs²). If c ≢ 0, |S| = p^{1/2} (quadratic Gauss sum); these terms are ≤ p^{1/2}(2+log p)³.
If c ≡ 0, S = p·1[a+λb ≡ 0]; the term a = b = c = 0 is β_0³p, and if (a,b) ≢ 0 then b ≢ 0, a ≡ −λb. Call λ bad if a+λb ≡ 0 for some integers
1 ≤ |a|,|b| ≤ H := ⌊p^{1/4}⌋ (at most 4H² ≤ 4p^{1/2} bad λ). For good λ, one of |b|, |−λb| (least absolute residues) exceeds H, so |β_bβ_{−λb}| ≤ (2H)^{-1}(|β_b|+|β_{−λb}|),
and these terms sum to ≤ β_0p·H^{-1}(1+log p). Hence |V_λ| = p/8 + O(p^{3/4}log³p). For U_λ replace a by −a; removing 0 changes the count by at most 1. ∎
**Lemma B2.** (i) If d∈ℤ³∖0 and d = v−v' with v,v'∈V_λ, then d determines λ, v, v'; if λ ≠ μ, every d∈ℤ³ has at most one representation d = v−v' with
v∈V_λ, v'∈V_μ. The same holds for the sets U_λ. (ii) (v,u) ↦ u−v is injective on V_λ×U_λ; its values k satisfy |k_j| ≤ h and k_3 ≡ −k_1k_2 (mod p).
*Proof.* Coordinates of these differences lie in [−h,h], where integers are determined by their residues mod p; so we may compute in F_p³.
(i) d = (s−s', λs−μs', λs²−μs'²). If λ ≠ μ, the first two coordinates determine s, s'. If λ = μ and d ≠ 0, then d_1 = s−s' ≠ 0, λ = d_2/d_1 and
s+s' = d_3/(λd_1). For U_λ: d = (t'−t, λt−μt', λt²−μt'²), same argument. (ii) u−v = (−(s+t), λ(t−s), λ(t²−s²)): s+t and t−s determine s,t (p odd), and
−k_1k_2 = λ(s+t)(t−s) = k_3. ∎
**Construction in ℤ.** Let p ≥ p_0, G = the set of λ with |V_λ|,|U_λ| ≥ p/9, N = |G| ≥ p/2, T = p², Q > 8T, ψ(z) = z_1+Qz_2+Q²z_3 on ℤ³. ψ is injective on
{|z_j| ≤ 2T}; let L be the maximum of |ψ| on this set. Choose integers N_λ (λ∈G), e.g. N_λ = 10^{i(λ)}·10L with i injective, such that the intervals N_λ−N_μ+[−L,L]
(λ ≠ μ) are pairwise disjoint and disjoint from [−2L,2L]. Put
Λ_1 = ⋃_{λ∈G}(N_λ+ψ(V_λ)), Λ_2 = ⋃_{λ∈G}(N_λ+ψ(U_λ)).
*R(Λ_1) ≤ 1.* Let r ≠ 0, r = N_λ+ψ(v)−N_μ−ψ(v'), v∈V_λ, v'∈V_μ. Then r ∈ N_λ−N_μ+[−L,L], so r determines whether λ = μ, and the pair (λ,μ) if λ ≠ μ; in that case
ψ(v−v') = r−N_λ+N_μ determines v−v' and by B2(i) v and v'. If λ = μ, r = ψ(v−v') determines v−v' ≠ 0, and B2(i) gives λ, v, v'. So r has at most one
representation. The same for Λ_2. *Λ_1∩Λ_2 = ∅*: N_λ+ψ(v) = N_μ+ψ(u) forces λ = μ and v = u, i.e. s ≡ −t, λs ≡ λt, so s ≡ 0 and v = 0 ∉ U_λ.
**Proof of (a).** Let w_λ = (2|V_λ|)^{-1/2}1_{N_λ+ψ(V_λ)} + (2|U_λ|)^{-1/2}1_{N_λ+ψ(U_λ)} (orthonormal, disjoint supports) and ρ = N^{-1}Σ_{λ∈G}w_λ⊗w̄_λ; ρ ≥ 0,
tr ρ = 1, ‖ρ‖ = 1/N ≤ 2/p. For v'∈Λ_1, u'∈Λ_2 we have ρ(v',u') = N^{-1}(4|V_λ||U_λ|)^{-1/2} if both lie in block λ, and 0 otherwise. By B2(ii), for every k
each λ contributes at most one pair, so 0 ≤ D_k ≤ max_λ(4|V_λ||U_λ|)^{-1/2} ≤ 9/(2p). The k with D_k ≠ 0 lie in ψ(𝒦'), 𝒦' = {d∈[−h,h]³: d_3 ≡ d_1d_2 (mod p)}
(v−u = −(u−v) and B2(ii)), and |𝒦'| = p² (each residue class has exactly one representative in [−h,h]³). Finally Σ_kD_k = N^{-1}Σ_λ½(|V_λ||U_λ|)^{1/2} ≥ p/18,
so Σ_kD_k² ≥ (p/18)²/p² = 1/324. Take p large. ∎
**Proof of (b).** For ξ∈F_p³ let w(ξ) = e_p(ξ_1ξ_2/ξ_3) if ξ_3 ≠ 0 and w(ξ) = 0 if ξ_3 = 0. Summing over ξ_1 and then over ξ_3,
p^{-3}Σ_ξw(ξ)e_p(−k·ξ) = p^{-1}1[k_3 ≡ −k_1k_2] − p^{-2} =: ŵ(k). Let W on 𝕋³ be the function equal to w(ξ) on the cell ξ/p+[−1/(2p),1/(2p))³; then
Ŵ(k) = ŵ(k mod p)Π_j sinc(πk_j/p) (k∈ℤ³), sinc z = sin z/z. Let W_T = W*K_T (Fejér kernel of degree T in each variable), so |W_T| ≤ 1,
Ŵ_T(k) = Ŵ(k)Π_j(1−|k_j|/T)_+, and φ_3 = (1+Re W_T)/2: 𝕋³ → [0,1]. All these coefficients are real, so φ̂_3(k) = (Ŵ_T(k)+Ŵ_T(−k))/4 for k ≠ 0, |φ̂_3(k)| ≤ 1/(2p).
Let v∈V_λ, u∈U_λ, k = u−v ≠ 0. By B2(ii) |k_j| ≤ h, so Π sinc(πk_j/p) ≥ (2/π)³ > 0.258 and Π(1−|k_j|/T) ≥ 1−3/p; and k_3 ≡ −k_1k_2, while ŵ(−k) ≥ −p^{-2}.
Hence φ̂_3(u−v) ≥ ¼(0.258(1−3/p)(p^{-1}−p^{-2}) − p^{-2}) ≥ 1/(16p) for p ≥ p_1. Put Φ(x) = φ_3(x,Qx,Q²x): a trigonometric polynomial, 0 ≤ Φ ≤ 1, with Φ̂(ψ(k)) = φ̂_3(k)
for |k_j| ≤ T and all other coefficients 0. For v' = N_λ+ψ(v) ∈ Λ_1, u' = N_μ+ψ(u) ∈ Λ_2: if λ ≠ μ, |u'−v'| > L and Φ̂(u'−v') = 0; if λ = μ,
Φ̂(u'−v') = φ̂_3(u−v) ≥ 1/(16p). So the matrix is block diagonal, and the block of λ, a matrix with entries ≥ 1/(16p), has norm ≥ (|V_λ||U_λ|)^{1/2}/(16p) ≥ 1/144.
There are |G| ≥ p/2 blocks. Take p ≥ 2M. ∎
*Remark.* Φ−Φ̂(0) is real, |Φ−Φ̂(0)| ≤ 1, all its coefficients are ≤ 1/M, and since Λ_1∩Λ_2 = ∅ it has the same cross matrix: this contradicts the finite
form of (C) with δ = 1/200 literally. Numerical check of (a) for p = 509 with 100 random λ (`code_A/arith_counterexample.py`): R = 1 in all tested blocks and
cross pairs, max D_k = 0.0018, Σ D_k² = 0.0117 ≥ 1/324.

## 11. Proposition C: exact grids are rigid without torsion [complete proof]
**Proposition C.** Let Γ be a torsion-free abelian group, K ⊂ Γ finite, |K| ≥ 2, and V_i, U_i ⊂ Γ (1 ≤ i ≤ N) finite with |V_i| = |U_i| = |K|^{1/2}, such that
(1) for each i, (v,u) ↦ v−u is a bijection V_i×U_i → K;
(2) for i ≠ j, every d∈Γ has at most one representation v−v' with v∈V_i, v'∈V_j, and at most one representation u−u' with u∈U_i, u'∈U_j.
Then N ≤ 2. In F_p³ (p odd) there are such families with N = p−1.
*Proof.* Let n = |K|^{1/2}, let P be uniform on K, and P = X_i − Y_i with X_i∈V_i, Y_i∈U_i (by (1)). By (1), (X_i,Y_i) is uniform on V_i×U_i, so X_i and Y_i are independent.
For i ≠ j and (v,v')∈V_i×V_j, the number of k∈K with X_i = v, X_j = v' is the number of (u,u')∈U_i×U_j with u−u' = v−v', which is ≤ 1 by (2). The sum of these
numbers over V_i×V_j is |K| = |V_i||V_j|, so each is 1: X_i and X_j are independent. In the same way Y_i and Y_j are independent. The group generated by all V_i, U_i
is finitely generated and torsion-free, so ≅ ℤ^d, and there is a homomorphism ℓ from it to ℝ that is not constant on K. Let z, a_i, b_i be ℓ(P), ℓ(X_i), ℓ(Y_i) minus
their means. Then z = a_i−b_i with a_i ⊥ b_i, so ‖z‖² = ‖a_i‖²+‖b_i‖², ⟨z,a_i⟩ = ‖a_i‖², ⟨z,b_i⟩ = −‖b_i‖². The a_i are pairwise orthogonal, so Bessel's inequality gives
Σ_i‖a_i‖² ≤ ‖z‖²; likewise Σ_i‖b_i‖² ≤ ‖z‖². Adding, N‖z‖² ≤ 2‖z‖², and z ≠ 0. So N ≤ 2.
In F_p³ take K = {(x,y,xy)}, V_λ = {(s,λs,λs²)}, U_λ = {(−t,λt,λt²)}, λ∈F_p^*: (1) holds since s+t and λ(s−t) determine (s,t), and (2) is the F_p-computation
in the proof of Lemma B2(i). ∎
*Remarks.* (a) N = 2 occurs: K = A+B with all sums different, |A| = |B|, V_1 = A, U_1 = −B, V_2 = B, U_2 = −A. (b) The rigidity is not stable: by Proposition B there are, in ℤ,
unboundedly many grids that are aligned up to a constant factor. So torsion-freeness alone cannot give the missing count.

## 12. 17:25-18:10 PT: NEW IDEA (positive results), to be written into the report
(12a) Pointwise: with X = F_1+F_2-1 (||X||^2 <= 4R/N), |g+1/2|^2 <= F/2 + X^2/4. So a bad family has g = -1/2 up to delta = c/2+R/N in L^2(E)^2.
(12b) THEOREM 1 (separated spectra): if max Lambda_2 < min Lambda_1 (or conversely), then g is an ANALYTIC polynomial with g^(0) = 0, so Jensen gives
int log|1/2+g| >= -log 2, while int log^+|1/2+g| <= 1. Hence |g+1/2| <= delta^{1/4} only on a set of measure <= 4(1+log 2)/log(1/delta): no bad families
for ANY m > 0, uniformly. So C(E,L_1 u L_2) <= G_R(mu(E)) for all mu(E) > 0. Equivalent condition: no relations a_1+..+a_s = b_1+..+b_s of any length.
(12c) THEOREM 2 (no 2-relations): if L_1, L_2 disjoint and a+a' = b+b' has no solutions (a,a' in L_1, b,b' in L_2, repetitions allowed), then
int g = int g^2 = 0; testing with Re q(-2g), q(w) = (1+(4/3)w+(2/3)w^2)/3 (Fejer kernel of order 2, >= 0 for |w| <= 1, q(1) = 1, q(0) = 1/3) gives m <= 1/3+o(1).
So uniform constants for mu(E) > 1/3. For general disjoint pairs: m <= 1/3 + (8/9)|int g^2| + o(1): the only obstruction below 1/2 are weighted 2-relations.

## 13. 17:46 PT: report restructured
The report now has Theorem 1 (J consecutive blocks; sequence argument with a descent over the blocks), Theorem 2 (no 2-relations, mu(E) > 1/3) and Proposition 3
(mu(E) <= 1/3 + (8/9) Re int g^2 + small) as main positive results, then Lemma A, Props. B, C, D, Lemma E as before. Next: attack general interlaced pairs.

## 14. (18:11 PT) Ideas for general interlaced pairs, first round
(a) Shifted averages. For t in T put f^t(x)=f(x+t), alpha(t)=sum_{a in L1} rho_a e(at), beta(t)=sum_{b in L2} rho_b e(bt). As in (F1),
 N^{-1} sum f_i^t conj f_i = alpha(t)+O((R/N)^{1/2}) in L^2, same for h_i, beta. On E cap (E-t) we have f_i ~ -h_i and f_i^t ~ -h_i^t. Hence
 mu(E cap (E-t)) |alpha(t)-beta(t)| = o(1): alpha ~ beta on {t: mu(E cap (E-t)) >= c}. Also with matrices: A_t=(<f_i^t,f_j>), B_t=(<h_i^t,h_j>), N^{-1}||A_t-B_t||_{S1} -> 0 there.
(b) Exact grids: Bessel with e(X_i t) gives |kappa(t)|(1-|kappa(t)|) <= 1/N for all t, kappa(t)=E e(Pt); with connectedness of T this gives again rigidity (second proof of Prop. C for Z).
 For approximate grids (Prop. B) this fails at the macroscopic scale t ~ 1/p.
(c) Interpolation picture for the lifted grids: g(xi/p+y) = sum_j |c_j(y)|^2 phi(xi+j): an average of the finite-field phase over neighbours. So g ~ -1/2 on a set of positive measure
 needs phi ~ -1 on almost full neighbourhoods; phases must be almost invariant under small shifts on E.
(d) Growth dichotomy: N_L(m') = max dimension of bad spaces for sets of measure >= m'. If N_L(m'-theta) <= (1+delta)N_L(m'), then the bad space of E is almost invariant under the shifts t with
 mu(E \ (E-t)) = theta, and E can be enlarged with almost the same number of bad directions. No contradiction yet: N_L may grow quickly as m' decreases (only bounded by |L|).

## 15. (18:23 PT) IMPORTANT strengthening: only heavy differences matter
M(k) = #{(a,b) in L1 x L2 : a-b = k}. The part of g with frequencies k with M(k) <= R has norm^2 <= R sum |rho(a,b)|^2 <= R/N. So:
 Theorem 1*: if R(L1),R(L2) <= R and M(k) <= R for all k<0 (or for all k>0), then the uniform theorem holds for all E (g = analytic + small; Jensen).
 J sets: R(L^(j)) <= R and for i<j every k<0 has <= R representations k = l'-l, l in L^(i), l' in L^(j) (pairwise disjoint). Same descent.
 Theorem 2*: if min(M(k),M(-k)) <= R for all k>=1, then threshold 1/3 (int g^2 = sum D_k D_{-k}, each term has a light factor).
Other remarks of this round (not used):
 - m near 1/2: g ~ 1/2 - 1_E, f_i ~ sigma h_i, sigma=+-1; for all t with mu(E sym (E-t)) in [tau,1-tau]: N^{-1}||A_t||_{S1} <= C(theta/tau)^{1/2} (translates of the bad space are nearly orthogonal to it).
 - exact unimodular multipliers phi with f_i = phi h_i, both families flat: alpha(t) = phi^t conj(phi) beta(t), so phi is an eigenfunction of small shifts, i.e. a character of T (connectedness). Not stable: errors accumulate over scales.
 - quadratic phases: phi^j h_l has thin spectrum for at most two values of j (dimension count of eigenspaces), so no functions of phi of degree >= 2 are available there.
 - Salie sums in F_p^2, p=3 mod 4: one function A - conj A with two spectra R<=1 vanishing on measure 1/2; the families S(l a, b), l a residue, have the same zero set, but the same-label differences overlap N times.

## 16. (18:30 PT) IDEA: threshold below 1/2 for all pairs with R <= 1 (stability + connectedness)
Bad family with m close to 1/2: g ~ 1/2 - 1_E, so 4||g||^2 >= 1 - C theta (theta = 1/2 - m).
For R = 1: K (Prop. D) satisfies ||K||_HS <= p_2 = 1/2 and <K rho_1^{1/2}, rho_1^{1/2}> = ||g||^2 ~ 1/4, so K = (1/2) proj + K'', ||K''||_HS small (HS norm is saturated!).
Hence for ALL multipliers m on L1, |m| <= 1: D^m ~ 2 tr(m rho_11) D in l^2 (same for L2).
Grid case: take m(a) = e(xi a/W) conj(zeta_l) (l = grid, zeta_l phase of alpha_l(xi)), W = spread of k under |D_k|^2. Since a = b + k: alpha-bar(xi) = e(xi z(k)) beta-bar(xi) for most k, z = k/W;
so unless e(xi z) is nearly constant, E_l |alpha_l(xi)| ~ 0 and then phi(xi) = E_k e(xi z) = E_l alpha_l conj beta_l ~ 0. So |phi(xi)| is close to 1 or close to 0 for every real xi; continuity => |phi| ~ 1 for all xi,
z is constant, g ~ character. But 1/2 - 1_E is not close to (1/2) character. Contradiction => uniform theorem for mu(E) > 1/2 - theta_1, R <= 1.
TO DO: general states instead of grids (use matrix versions f_i conj f_j ~ h_i conj h_j), general R.

## 17. (18:41 PT) Status of the idea of Section 16 (threshold below 1/2 for R = 1): NOT complete
Exact limit (theta -> 0, N -> oo, R = 1): for a.e. pair (a,a') in L1^2 (weights rho) there is a unique partner (b,b') in L2^2 with a-a' = b-b', u_a || w_b, u_a' || w_b' (u_a = (hat f_i(a))_i, w_b = (hat h_i(b))_i),
k = a-b = a'-b' has law 4|D_k|^2, and k is (weakly) independent of a and of b. Markov operator a -> b -> a_1: the functions c(component) e(at) are eigenfunctions with eigenvalue |phi(t)|^2, phi(t) = E e(kt).
 * If the components of the matching graph are complete bipartite (grids), then |phi(t)| is 0 or 1, and connectedness gives a contradiction. This is the stable form of Prop. C.
 * In general the walk a -> a_1 makes steps of size W = spread of k, so exactness forces components of length >> W ("sliding structure": locally f = sigma h with h = white noise, sigma = sign process).
   I could not exclude this with R = 1. In all algebraic models sliding = periodic lifts (a and a+M both in L1), which R = 1 forbids; no proof in general.
 * For real phi (our case) one has in addition a+a' = b_1+b_1' for a.e. (a,a').
So the threshold 1/2 is not improved in general. What is proved: near m = 1/2 the bad space is nearly orthogonal to its translates by all t with mu(E sym (E-t)) not close to 0 or 1.

## 18. (18:48 PT) MAIN STRENGTHENING: boundedly many dyadic scales of heavy negative differences
Theorem 1**: R(L1),R(L2) <= R and {k<0 : M(k) > R} meets at most D of the intervals (-2^{s+1}, -2^s]. Then C(E, L1 u L2) <= G_{R,D}(mu(E)) for ALL E of positive measure. No condition on k>0. (J sets: same.)
Key Lemma J': H_n trig. polynomials, ||H_n||_2 <= B, mu(E_n) >= m', int_{E_n}|H_n| -> 0, negative frequencies in at most D dyadic blocks. Then hat H_n(0) -> 0.
 Proof (induction on D; D=0 Jensen). Lowest block (-2W,-W]. For x put h_x(z)=H_n(x+z/W), Im z>0; e(2z)h_x(z) is bounded analytic in Im z>0, so by the Poisson-Jensen inequality h_x(y+i) -> 0
 uniformly for |y|<=Y, for all x in a set of measure >= m'/2 (points where E_n has density >= m'/4 on (x-1/W,x+1/W); Chebyshev for int |h_x|/(1+t^2)).
 Average over y with chi_Y (chi in C_c^infty, int chi=1): multiplier mu(k) = e^{-2 pi k/W} hat chi(-kY/W); constant term unchanged, positive frequencies damped, other negative blocks multiplied by <= e^{2 pi},
 the block (-2W,-W] is multiplied by O(e^{4 pi}/Y). Remove it, let Y -> oo slowly. D drops by 1.
Consequence: what remains = heavy differences at unboundedly many dyadic scales on BOTH sides.

## 19. (18:54 PT) Report updated with Theorem 1 (D dyadic scales) and Lemma J (upper half-plane argument). Notes on what remains
- Scalar information cannot suffice for infinitely many scales: g = 1/2 - 1_E (E with jumps) has |g| = 1/2, mean 0, and energy ~2^{-s} at scale 2^s.
- Wanted "gap lemma" for flat states on sets with R <= R_0: in a bad family every dyadic block of frequencies has energy >= c_0(R) or o(1). With Lemma J this would settle N132.
- For R=1, m -> 1/2: K^T (quadratic form of the block T) satisfies 0 <= K^T <= K = (1/2)proj + small, so K^T = c proj in operator norm; no contradiction (HS norm is spread over many small eigenvalues).
- Covariance argument: k independent of a and of b=a-k would give Var k = 0; defeated only by long components ("sliding"), i.e. by unbounded a. Periodic lifts are the only models; they violate R <= R_0.

## 20. (19:03 PT) Theorem 1 in general form
Partition Lambda = L^(1) u ... u L^(J) with (*) for all i <= j (also i = j): k<0 with more than R representations k = l'-l, l in L^(i), l' in L^(j), lie in at most D dyadic intervals; Lambda inside a
union of J sets with R <= R. Proof works with B_j = n^{-1} sum P_j g_i conj(S_j g_i) directly (no flatness of F_j needed). Special case (e): no long increasing chains of essential pairs, D scales exempted.

## 21. (19:07 PT) Proposition 5: energy at small scales
Bad families: let M(k) <= R for all k < -L. For every delta in (0,1] (N large, eps small depending on delta): sum_{-delta L < k < 0} |hat g(k)|^2 >= c(m), c(m) independent of delta, L, R.
Proof: Step 1 of Lemma J at height 1/L, mean over Y/L with Y = Y(delta): kills all k <= -delta L at once; the rest is analytic + (energy below delta L); Jensen. So a fixed amount of energy of g sits at scales
arbitrarily small compared with the largest scale of large multiplicity (both signs).
