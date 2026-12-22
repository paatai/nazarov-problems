Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): separated bumps with arbitrary growth functions, entropy bumps, bumps that depend on averages

Read: the common rules and, in the repository, only `blind_statements_A2.md`. No other file of the target folder was opened or listed. The record is in Section 11.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem A (a), strong type | **VALID** | Sections 1–4 |
| Theorem A (b), weak type | **VALID** | Sections 1–4 |
| Corollary A′ | **VALID** | Section 5 |
| Theorem B (entropy bumps) | **VALID** | Section 6 |
| Theorem C (bumps that depend on averages) | **VALID** | Section 7 |

No correction of the statements is needed. The only imported theorem is the pointwise sparse domination of Calderón–Zygmund operators.

**Route.**
1. Sparse domination and the testing characterization for positive dyadic operators reduce everything to one estimate: for a very sparse family S and every R, ∫_R(Σ_{Q∈S, Q⊂R}⟨u⟩_Q1_Q)^p v ≤ C(1+I_1)K_1u(R).
2. The cubes are grouped by the running maximum 2^m of the averages ⟨u⟩, and, inside a group, by generations k. A sum over m of 2^m1_{D_k} is geometric at every point. So one needs Σ_m2^{mp}v(D_k^m) ≤ Cδ^kK_1(1+I_1)u(R) for the k-th generation.
3. k = 1: at least half of the u-mass of Q sits on levels {u ≈ 2^M} for which the gain of the bump is at least the gain of Q; for a fixed level the gains are summable over m.
4. Large k: going down j generations inside a group loses a factor 2^{-8j} of u-mass. Either a level M loses mass almost as fast, which gives decay, or the *proportion* of the level M jumps by 2^{4j}. The proportion is at most 1 and −log of it is a supermartingale, so the number of jumps is bounded by a logarithm (an entropy argument).

## 1. Conventions and reduction

𝒟 is a dyadic lattice. ⟨f⟩_Q^u = u(Q)^{-1}∫_Q fu (0 if u(Q) = 0). A_Sf = Σ_{Q∈S}⟨f⟩_Q1_Q. A family S ⊂ 𝒟 is Λ-Carleson if Σ_{Q'∈S,Q'⊂Q}|Q'| ≤ Λ|Q| for Q ∈ S. It is *ε-thin* if Σ_{Q'∈S,Q'⊊Q}|Q'| ≤ ε|Q| for Q ∈ S. Subfamilies inherit both properties. **We fix ε = 2^{-9}.** log is natural, log_2 has base 2. C_p depends only on p.

**1.1 Sparse domination.** The one imported theorem is [L, Theorem 3.1]. *Let T be bounded on L², Tf(x) = ∫K(x,y)f(y)dy for x ∉ supp f, |K(x,y)| ≤ C_K|x−y|^{−n}, and |K(x,y)−K(x′,y)| + |K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} for |x−y| > 2|x−x′|, where ω: [0,1] → [0,∞) is increasing and subadditive, ω(0) = 0 and ∫_0^1ω(t)dt/t < ∞. Then for every F ∈ L^1(R^n) with compact support there is a family 𝒮 of cubes with pairwise disjoint sets E_Q ⊂ Q, |E_Q| ≥ η_n|Q| (Q ∈ 𝒮), such that |TF| ≤ C_TΣ_{Q∈𝒮}⟨|F|⟩_Q1_Q a.e.* (So “Dini modulus of continuity” in the statement is read as in [L].) We use the theorem for F = fu, which is integrable with compact support.

*Dyadic form* ([L, Remark 4.3]). By [LN, Remark 3.2 with m = 1] there are 3^n dyadic lattices 𝒟_i such that every cube Q is contained in a cube of one of them of measure at most 3^n|Q|; we choose one such cube R_Q for every Q ∈ 𝒮. Then ⟨|F|⟩_Q ≤ 3^n⟨|F|⟩_{R_Q}. Let S_i ⊂ 𝒟_i be the set of the cubes R_Q in 𝒟_i, and let N_R be the number of Q ∈ 𝒮 with R_Q = R. The sets E^R = ∪_{R_Q=R}E_Q ⊂ R are disjoint for different R ∈ S_i, and |R| ≥ |E^R| ≥ N_Rη_n3^{−n}|R|. So N_R ≤ Λ_n := 3^n/η_n, and Σ_{R'∈S_i,R'⊂R}|R'| ≤ Λ_nΣ|E^{R'}| ≤ Λ_n|R|. Hence |TF| ≤ C'_TΣ_{i≤3^n}A_{S_i}|F| a.e., and every S_i is Λ_n-Carleson.

**1.2 Splitting.** *A finite Λ-Carleson family S is a union of N(Λ) families that are ε-thin.*
Proof. For Q ∈ S let N_Q = Σ_{Q'∈S,Q'⊂Q}1_{Q'}, and let Q^{(l)} = {x ∈ Q : N_Q(x) ≥ l+1}, the union of the l-th generation of descendants of Q in S. As ∫N_Q ≤ Λ|Q|, |Q^{(k_0)}| ≤ |Q|/2 for k_0 = ⌊2Λ⌋, and by iteration |Q^{(lk_0)}| ≤ 2^{-l}|Q|. Let N = k_0l_0 with 2^{1−l_0} ≤ ε, and split S by the number of strict ancestors in S modulo N. For Q in one class, the smaller cubes of this class in Q have relative generations N, 2N, …, so the sum of their measures is Σ_{s≥1}|Q^{(sN)}| ≤ Σ_s2^{-sl_0}|Q| ≤ ε|Q|. ∎

**1.3 Testing.** For a finite S ⊂ 𝒟 put

𝒯^p = sup_{R∈S}u(R)^{-1}∫(Σ_{Q∈S,Q⊂R}⟨u⟩_Q1_Q)^p v,  (𝒯*)^{p'} = sup_{R∈S}v(R)^{-1}∫(Σ_{Q∈S,Q⊂R}⟨v⟩_Q1_Q)^{p'}u  (0/0 = 0).

**Lemma 1.** (i) ‖A_S(fu)‖_{L^p(v)} ≤ C_p(𝒯+𝒯*)‖f‖_{L^p(u)}. (ii) sup_{λ>0}λ^pv({A_S(|f|u) > λ}) ≤ C_p(𝒯*)^p‖f‖^p_{L^p(u)}.
(These are the known theorems of Lacey–Sawyer–Uriarte-Tuero and Treil. Short proofs, for completeness:)

*(i)* Let f, h ≥ 0 with ‖f‖_{L^p(u)} = ‖h‖_{L^{p'}(v)} = 1. Let S_1 be the set of Q ∈ S with (⟨f⟩^u_Q)^pu(Q) ≥ (⟨h⟩^v_Q)^{p'}v(Q). Let ℱ ⊂ S_1 be the principal cubes: the maximal cubes of S_1, and with F ∈ ℱ the set ch(F) of maximal Q ∈ S_1, Q ⊂ F, with ⟨f⟩^u_Q > 2⟨f⟩^u_F. Let π(Q) be the smallest F ∈ ℱ containing Q; then ⟨f⟩^u_Q ≤ 2⟨f⟩^u_{π(Q)}. Let E(F) = F∖∪ch(F). As u(∪ch(F)) ≤ u(F)/2 and the dyadic maximal operator with respect to u is bounded on L^p(u), Σ_F(⟨f⟩^u_F)^pu(F) ≤ C_p. Let g_F = Σ_{Q∈S_1,π(Q)=F}⟨u⟩_Q1_Q. It is constant on every F' ∈ ch(F), so
Σ_{Q∈S_1}⟨fu⟩_Q∫_Qhv ≤ 2Σ_F⟨f⟩^u_F∫g_Fh_Fv, h_F = h1_{E(F)} + Σ_{F'∈ch(F)}⟨h⟩^v_{F'}1_{F'}.
Here ‖g_F‖_{L^p(v)} ≤ 𝒯u(F)^{1/p}, and since F' ∈ S_1, ‖h_F‖^{p'}_{L^{p'}(v)} ≤ ∫_{E(F)}h^{p'}v + Σ_{F'∈ch(F)}(⟨f⟩^u_{F'})^pu(F'). The sets E(F) are disjoint, so Σ_F‖h_F‖^{p'} ≤ 1+C_p, and Hölder's inequality gives the bound C_p𝒯. The cubes of S∖S_1 are treated in the same way with (f,u,p) and (h,v,p') exchanged, because ⟨fu⟩_Q∫_Qhv = ⟨hv⟩_Q∫_Qfu; this gives C_p𝒯*.

*(ii)* Let f ≥ 0, Ω_λ = {A_S(fu) > λ}. It is the union of disjoint maximal cubes Q_j ∈ S with Σ_{Q∈S,Q⊇Q_j}⟨fu⟩_Q > λ, and Σ_{Q∈S,Q⊋Q_j}⟨fu⟩_Q ≤ λ. So on Q_j ∩ Ω_{2λ} we have Σ_{Q∈S,Q⊂Q_j}⟨fu⟩_Q1_Q > λ and
v(Q_j∩Ω_{2λ}) ≤ λ^{-1}∫_{Q_j}fu·Σ_{Q∈S,Q⊂Q_j}⟨v⟩_Q1_Q ≤ λ^{-1}𝒯*v(Q_j)^{1/p'}‖f1_{Q_j}‖_{L^p(u)}.
Let ϑ = 2^{-p-1}. If v(Q_j∩Ω_{2λ}) ≥ ϑv(Q_j), this gives v(Q_j∩Ω_{2λ}) ≤ ϑ^{1−p}λ^{-p}(𝒯*)^p∫_{Q_j}f^pu. Hence v(Ω_{2λ}) ≤ ϑv(Ω_λ) + ϑ^{1−p}λ^{-p}(𝒯*)^p‖f‖^p. Multiply by (2λ)^p and take the supremum; it is finite, as S is finite. ∎

**1.4 What remains.** By monotone convergence one may take S finite. By 1.1–1.3 it is enough to bound 𝒯^p for ε-thin finite families S by C_p(1+I_1)K_1, under the first condition of each theorem. The second condition is the first one with (u,v,p) replaced by (v,u,p'), so it bounds (𝒯*)^{p'} by C_p(1+I_2)K_2. Then Lemma 1(i) gives (a), and Lemma 1(ii) gives (b), since ((1+I_2)K_2)^{p/p'} = ((1+I_2)K_2)^{p−1}.

## 2. The main estimate

Let u, v ≥ 0 be locally integrable. For x with u(x) > 0 let M(x) = ⌊log_2u(x)⌋ ∈ ℤ; for a cube with u(Q) > 0 let a(Q) = ⌊log_2⟨u⟩_Q⌋.

**Hypothesis (H).** There are K < ∞, J ≥ 1, a function ϱ: ℤ → [0,1] with Σ_{ℓ∈ℤ}ϱ(ℓ) ≤ J, and numbers η(Q) ∈ [0,1] such that for every cube Q with u(Q) > 0

(H1) ⟨u⟩_Q^{p−1}⟨v⟩_Q ≤ Kη(Q),
(H2) u({x ∈ Q : ϱ(M(x)−a(Q)) ≥ η(Q)}) ≥ ½u(Q).

**Theorem 2.** *Under (H), for every finite ε-thin S ⊂ 𝒟 and R ∈ S: ∫(Σ_{Q∈S,Q⊂R}⟨u⟩_Q1_Q)^pv ≤ C_pKJu(R).*

Fix S and R with u(R) > 0. We may take K > 0. Drop from S all cubes not contained in R and all cubes with u(Q) = 0.

**2.1 Groups and generations.** For Q ∈ S let μ(Q) = max{⟨u⟩_{Q'} : Q' ∈ S, Q' ⊇ Q}, m(Q) = ⌊log_2μ(Q)⌋ and i(Q) = m(Q)−a(Q) ≥ 0. Let S_{m,i} = {Q ∈ S : m(Q) = m, i(Q) = i}. For Q ∈ S_{m,i} we have 2^{m−i} ≤ ⟨u⟩_Q < 2^{m−i+1}.

(2.1) *Order.* If Q ∈ S_{m,i}, Q'' ∈ S_{m'',i''}, Q∩Q'' ≠ ∅ and m < m'', then Q'' ⊊ Q. (The cubes are nested, and μ increases when cubes shrink.)

The generation of Q ∈ S_{m,i} is the number of Q'' ∈ S_{m,i} with Q'' ⊇ Q. Let G_k^{m,i} be the set of cubes of generation k (they are disjoint), and D_k^{m,i} their union. So D_k^{m,i} = {Σ_{Q∈S_{m,i}}1_Q ≥ k}.

(2.2) *Loss of mass.* If Q ∈ G_k^{m,i}, then u(Q∩D_{k+j}^{m,i}) ≤ κ_ju(Q) for j ≥ 1, with κ_j := 2^{-8j}. Indeed the cubes of G_{k+1}^{m,i} in Q are disjoint cubes of S, strictly smaller than Q; so |Q∩D_{k+j}| ≤ ε^j|Q| by iteration, and u(Q∩D_{k+j}) ≤ 2^{m−i+1}ε^j|Q| ≤ 2ε^ju(Q) ≤ κ_ju(Q).

Let w_m(E) = 2^{mp}v(E)/K. By (H1), v(Q) ≤ Kη(Q)⟨u⟩_Q^{-p}u(Q), hence

(2.3) w_m(Q) ≤ 2^{ip}η(Q)u(Q) for Q ∈ S_{m,i}.

**2.2 Reduction.** Let 𝒲_{k,i} = Σ_mw_m(D_k^{m,i}). We show with an absolute constant C

(2.4) 𝒲_{k,i} ≤ 2Ju(R) for all k ≥ 1, i ≥ 0;  (2.5) 𝒲_{2j+1,i} ≤ C2^{ip−4j}Ju(R) for all j ≥ 1, i ≥ 0.

*Proof of Theorem 2 from (2.4), (2.5).* At every point

Σ_{Q∈S}⟨u⟩_Q1_Q ≤ Σ_{i≥0}2^{1−i}Σ_{k≥1}Σ_m2^m1_{D_k^{m,i}}.

For fixed i, k the inner sum is a sum of different powers of 2, so it is at most twice its largest term, and its p-th power is at most 2^pΣ_m2^{mp}1_{D_k^{m,i}}. Hence its norm in L^p(v) is at most 2(K𝒲_{k,i})^{1/p}. As D_k decreases in k, (2.5) gives 𝒲_{k,i} ≤ C2^{ip−2k}Ju(R) for k ≥ 3. So Σ_k𝒲_{k,i}^{1/p} ≤ (Ju(R))^{1/p}Σ_kmin(2, C2^{ip−2k})^{1/p} ≤ C_p(1+i)(Ju(R))^{1/p}, and Σ_i2^{1−i}·2(1+i) < ∞. ∎

*Proof of (2.4).* Let H_m = ∪_{Q∈S_{m,0}}Q. If Q ∈ S_{m,i}, let Q^a ⊇ Q be a cube of S with ⟨u⟩_{Q^a} = μ(Q). Then μ(Q^a) = ⟨u⟩_{Q^a}, so Q^a ∈ S_{m,0}. Hence D_k^{m,i} ⊂ H_m, and 𝒲_{k,i} ≤ Σ_mw_m(H_m). H_m is the disjoint union of the cubes of G_1^{m,0}. For such Q, (2.3) and (H2) give
w_m(Q) ≤ η(Q)u(Q) ≤ 2∫_Qϱ(M(x)−m)u(x)dx.
Sum over Q ∈ G_1^{m,0} and over m, and use Σ_mϱ(M(x)−m) ≤ J. ∎

## 3. Proof of (2.5)

Fix i ≥ 0 and j ≥ 1 and write κ = κ_j = 2^{-8j}, A = κ^{-1/2} = 2^{4j}, b = log A − 1. So b ≥ 4j log 2 − 1 ≥ j. For M ∈ ℤ let u_M = u·1_{M(x)=M}, and for a cube with u(Q) > 0 let θ_M(Q) = u_M(Q)/u(Q) ∈ [0,1] be the proportion of the level M. Σ_Mu_M = u.

Every Q' ∈ G_{j+1}^{m,i} is contained in exactly one Q* ∈ G_1^{m,i}; we call (Q*,Q') a *pair* of index m. It is a *jump* for M if θ_M(Q') > Aθ_M(Q*).

**3.1 Two bounds.** For Q' ∈ G_{j+1}^{m,i} let ω(Q') = w_m(Q'∩D_{2j+1}^{m,i}) and η' = η(Q'). Then

(3.1) ω(Q') ≤ 2^{ip}min(η', κ)u(Q').

The bound with η' is (2.3) for Q'. For the other one, sum (2.3) over the cubes of G_{2j+1}^{m,i} in Q', use η ≤ 1 and (2.2). As D_{2j+1} ⊂ D_{j+1}, 𝒲_{2j+1,i} = Σ_mΣ_{Q'∈G_{j+1}^{m,i}}ω(Q').

**3.2 Two types.** Let Q' ∈ G_{j+1}^{m,i} with η' > 0, and let Λ' = {M : ϱ(M−m+i) ≥ η'}. By (H2), Σ_{M∈Λ'}u_M(Q') ≥ ½u(Q'). Since #Λ' ≤ J/η', the levels M ∈ Λ' with θ_M(Q') < η'/(8J) carry at most u(Q')/8. So the other levels of Λ' carry at least 3u(Q')/8. Hence one of the following holds.
- *Type B:* the levels M ∈ Λ' for which (Q*,Q') is not a jump carry at least u(Q')/8.
- *Type A:* the levels M ∈ Λ' for which (Q*,Q') is a jump and θ_M(Q') ≥ η'/(8J) carry at least u(Q')/4.

**3.3 Type B.** Here ω(Q') ≤ 2^{ip}η'u(Q') ≤ 8·2^{ip}Σ_Mϱ(M−m+i)u_M(Q')·1[(Q*,Q') is no jump for M]. For fixed M and Q*, the sum over the cubes Q' ⊂ Q* without jump is
Σu_M(Q') = Σθ_M(Q')u(Q') ≤ Aθ_M(Q*)·κu(Q*) = κ^{1/2}u_M(Q*),
by (2.2). The cubes Q* ∈ G_1^{m,i} are disjoint. Summing over Q*, m and M,

Σ_{type B}ω(Q') ≤ 8·2^{ip}κ^{1/2}Σ_Mu_M(R)Σ_mϱ(M−m+i) ≤ 8·2^{ip−4j}Ju(R).

**3.4 Jumps are rare.** For M ∈ ℤ and τ ∈ (0,1] let V_M^τ(x) be the number of m for which x ∈ Q' for a pair (Q*,Q') of index m that is a jump for M and has θ_M(Q') ≥ τ.

**Lemma 3.** ∫_RV_M^τdu_M ≤ (1 + b^{-1}log(1/τ))u_M(R).

*Proof.* Fix M. For P ⊂ R with u_M(P) > 0 let X(P) = log(1/θ_M(P)) ≥ 0. Parts with u_M = 0 are ignored.

(a) *Let P_γ ⊂ P be disjoint, let B be a set of indices with X(P_γ) ≤ X(P) − log A for γ ∈ B, and π = Σ_{γ∈B}u_M(P_γ)/u_M(P). Then Σ_γu_M(P_γ)X(P_γ) + bπu_M(P) ≤ u_M(P)X(P).*
Add the piece P_0 = P∖∪P_γ, for which X(P_0) ≥ 0 as well. Let a_γ = u_M(P_γ)/u_M(P) and b_γ = u(P_γ)/u(P); then Σa_γ = 1, Σb_γ ≤ 1 and X(P_γ) = X(P) + log(b_γ/a_γ). By Jensen's inequality Σ_{γ∉B}a_γlog(b_γ/a_γ) ≤ (1−π)log(1/(1−π)) ≤ π. So Σ_{γ∉B}a_γX(P_γ) ≤ (1−π)X(P) + π, while Σ_{γ∈B}a_γX(P_γ) ≤ π(X(P) − log A). Add the two, and drop the piece P_0.

(b) For a set P ⊂ R that is a cube of 𝒟 let V_P(x) be the number of m for which x ∈ Q' for a pair (Q*,Q') of index m that is a jump for M, with Q* ⊂ P. *Claim: ∫_PV_Pdu_M ≤ b^{-1}X(P)u_M(P).*
Induction on the number of cubes of ∪_mS_{m,i} in P; if there is none, V_P = 0. Let 𝒫 be the set of maximal elements of {Q* ∈ ∪_mG_1^{m,i} : Q* ⊂ P}. They are disjoint, and V_P = V_{Q*} on Q* ∈ 𝒫, V_P = 0 outside ∪𝒫. Let Q* ∈ 𝒫, Q* ∈ G_1^{m,i}. Let Q'_β be the cubes of G_{j+1}^{m,i} in Q*, and B the set of β for which (Q*,Q'_β) is a jump. By (2.1) and since cubes of G_1^{m,i} are disjoint, all first generation cubes strictly inside Q* have an index m'' > m, and each of them is contained in some Q'_β or disjoint from all of them. Let P_α be the maximal ones that are disjoint from all Q'_β. Then on Q*
V_{Q*} = Σ_{β∈B}1_{Q'_β} + Σ_βV_{Q'_β}1_{Q'_β} + Σ_αV_{P_α}1_{P_α}.
All Q'_β and P_α are strictly inside Q*, so the claim holds for them, and (a) for P = Q* with the pieces Q'_β, P_α gives ∫V_{Q*}du_M ≤ b^{-1}X(Q*)u_M(Q*). Sum over Q* ∈ 𝒫 and use (a) with B = ∅.

(c) Let 𝒬 be the set of maximal cubes Q' that are counted in V_M^τ for some m. They are disjoint. Let Q'_0 ∈ 𝒬 have index m_0. Every other counted pair (Q*,Q') with Q'∩Q'_0 ≠ ∅ has Q' ⊊ Q'_0, so its index is m > m_0 and Q* ⊂ Q'_0 by (2.1). So V_M^τ ≤ 1 + V_{Q'_0} on Q'_0, and by (b)
∫V_M^τdu_M ≤ Σ_{Q'_0∈𝒬}u_M(Q'_0)(1 + b^{-1}X(Q'_0)), where X(Q'_0) ≤ log(1/τ). ∎

**3.5 Type A.** Let n ≥ 0 and consider the cubes Q' of type A with 2^{-n-1} < η' ≤ 2^{-n}. By (3.1) and the definition of type A, with τ_n = 2^{-n-4}/J ≤ η'/(8J),
ω(Q') ≤ 4·2^{ip}min(2^{-n},κ)Σ_{M : jump, θ_M(Q')≥τ_n}u_M(Q').
Summing over all these Q' and all m, Lemma 3 gives at most 4·2^{ip}min(2^{-n},κ)Σ_M(1+b^{-1}log(1/τ_n))u_M(R). As b ≥ 1 and 1 + log J ≤ J, 1 + b^{-1}log(1/τ_n) ≤ 1 + (n+4) + log J ≤ (n+5)J. So

Σ_{type A}ω(Q') ≤ 4·2^{ip}Ju(R)Σ_{n≥0}(n+5)min(2^{-n}, 2^{-8j}) ≤ C2^{ip}(1+j)²2^{-8j}Ju(R) ≤ C2^{ip−4j}Ju(R).

Together with 3.3 this is (2.5), because ω(Q') = 0 if η' = 0. The proof of Theorem 2 is complete. ∎

## 4. Theorem A

Let Φ be a growth function, I = ∫_1^∞(t/Φ(t))^{p−1}dt/t < ∞ and K_1 = sup_Q‖u‖_{Φ,Q}^{p−1}⟨v⟩_Q < ∞. By 1.4 it is enough to verify (H) with K = 2^{p−1}K_1 and J := 1 + Σϱ(ℓ) ≤ C_p(1+I). (The same choice J = 1 + Σϱ is made in Section 6.)

**The numbers η(Q).** Let u(Q) > 0 and λ_Q = ‖u‖_{Φ,Q}. If ⟨Φ(u/λ)⟩_Q ≤ 1, then ⟨u1_{u≥λ}⟩_Q ≤ λ because Φ(t) ≥ t for t ≥ 1; so ⟨u⟩_Q ≤ 2λ. Hence λ_Q ≥ ⟨u⟩_Q/2 > 0, and r = r(Q) := ⟨u⟩_Q/(2λ_Q) ∈ [0,1] (r = 0 if λ_Q = ∞). Put η(Q) = r^{p−1}. If λ_Q < ∞, then ⟨u⟩_Q^{p−1}⟨v⟩_Q = (2rλ_Q)^{p−1}⟨v⟩_Q ≤ 2^{p−1}K_1η(Q). If λ_Q = ∞, then ⟨v⟩_Q = 0, as K_1 < ∞. This is (H1).

**The function ϱ.** For ℓ ≥ −2 let r_ℓ = sup{r ∈ (0,1] : Φ(r2^{ℓ−1}) ≤ 2^{ℓ+3}} (0 if there is no such r), ϱ(ℓ) = r_ℓ^{p−1}, and ϱ(ℓ) = 0 for ℓ < −2.

**(H2).** Let r > 0 and a = a(Q), t(x) = u(x)/(2λ_Q) = ru(x)/⟨u⟩_Q. As Φ is monotone and 2λ_Q > λ_Q, ⟨Φ(t)⟩_Q ≤ 1. On E_1 = {x ∈ Q : Φ(t) > 4t/r} we have u = 2λ_Qt < ½λ_QrΦ(t), so ∫_{E_1}u ≤ ½λ_Qr|Q| = u(Q)/4. On E_2 = {x ∈ Q : t < r/4} we have u < ⟨u⟩_Q/4, so ∫_{E_2}u ≤ u(Q)/4. Let x ∈ Q∖(E_1∪E_2), u(x) > 0, and ℓ = M(x)−a. Then 2^{ℓ−1} < u(x)/⟨u⟩_Q < 2^{ℓ+1}. From t ≥ r/4 we get 2^{ℓ+1} > 1/4, so ℓ ≥ −2. From Φ(t) ≤ 4t/r we get Φ(r2^{ℓ−1}) ≤ Φ(t) ≤ 4u(x)/⟨u⟩_Q ≤ 2^{ℓ+3}. So r ≤ r_ℓ and η(Q) ≤ ϱ(ℓ). This is (H2). For r = 0 it is trivial.

**The sum.** Let t_ℓ = r_ℓ2^{ℓ−1} = sup{0 < t ≤ 2^{ℓ−1} : Φ(t) ≤ 2^{ℓ+3}}. The indices with t_ℓ < 2 contribute at most Σ_{ℓ≥−2}min(1, 2^{2−ℓ})^{p−1} ≤ C_p. For n ≥ 1 let ℓ_n be the smallest ℓ with 2^n ≤ t_ℓ < 2^{n+1}, if there is one. For t ∈ [2^{n−1},2^n) we have t < t_{ℓ_n}, so Φ(t) ≤ 2^{ℓ_n+3}, and
∫_{2^{n−1}}^{2^n}(t/Φ(t))^{p−1}dt/t ≥ (log 2)2^{(n−4−ℓ_n)(p−1)}.
On the other hand Σ_{ℓ : 2^n≤t_ℓ<2^{n+1}}(t_ℓ2^{1−ℓ})^{p−1} ≤ Σ_{ℓ≥ℓ_n}2^{(n+2−ℓ)(p−1)} = C_p2^{(n−ℓ_n)(p−1)}. Sum over n ≥ 1: Σϱ(ℓ) ≤ C_p(1+I). ∎

So 𝒯^p ≤ C_p(1+I_1)K_1 and (𝒯*)^{p'} ≤ C_p(1+I_2)K_2, and 1.4 gives Theorem A (a), (b). The constants depend only on n, p, T.

## 5. Corollary A′

Let A be a Young function (convex, A(0) = 0, values in [0,∞], not identically 0) with ∫^∞Ā(s)s^{−p−1}ds < ∞, Ā(s) = sup_t(st−A(t)). Let Φ(t) = A(t^{1/p'}). Then ‖u^{1/p'}‖_{A,Q} = ‖u‖_{Φ,Q}^{1/p'}, so ‖u^{1/p'}‖_{A,Q}^p⟨v⟩_Q = ‖u‖_{Φ,Q}^{p−1}⟨v⟩_Q.

*Claim: ∫^∞(t/Φ(t))^{p−1}dt/t < ∞.* With t = s^{p'} it is p'∫^∞s^pA(s)^{1−p}ds/s. For s with 0 < A(s) < ∞ let σ(s) = A(s)/s; σ is nondecreasing, s^pA(s)^{1−p} = A(s)σ(s)^{−p}, and Ā(2σ(s)) ≥ 2σ(s)s − A(s) = A(s). Ā is finite, since it is nondecreasing and integrable at infinity against s^{−p−1}. Let T_k = {s ≥ s_0 : 2^k ≤ σ(s) < 2^{k+1}}, where A(s_0) > 0. For s ∈ T_k: 2^ks ≤ A(s) ≤ Ā(2^{k+2}), so T_k ⊂ [0, 2^{−k}Ā(2^{k+2})] and
∫_{T_k}A(s)σ(s)^{−p}ds/s = ∫_{T_k}σ(s)^{1−p}ds ≤ 2^{−k(p−1)}|T_k| ≤ 2^{−kp}Ā(2^{k+2}).
The sum over k ≥ ⌊log_2σ(s_0)⌋ is finite by hypothesis. Where A = ∞ the integrand is 0. ∎

Since Φ is nondecreasing, (t/(2Φ(t)))^{p−1}log 2 ≤ ∫_{t/2}^t(s/Φ(s))^{p−1}ds/s → 0. So there is t_1 ≥ 1 with Φ(t) ≥ t for t ≥ t_1. Φ̃(t) = Φ(t_1t) is a growth function in the sense of the statement, ‖u‖_{Φ̃,Q} = t_1‖u‖_{Φ,Q}, and ∫_1^∞(t/Φ̃(t))^{p−1}dt/t < ∞. The second condition is the same with (v,u,p') and Φ_2(t) = A_2(t^{1/p}). So Corollary A′ follows from Theorem A. ∎

## 6. Theorem B

Let f(t) = tα(t). It is nondecreasing on [1,∞) and f(1) = α(1) > 0. The first condition is ⟨u⟩_Q^{p−1}⟨v⟩_Qf(ρ_Q(u)) ≤ N. We verify (H) with K = N/α(1) and η(Q) = α(1)/f(ρ_Q(u)) ∈ (0,1] (η(Q) = 0 if ρ_Q(u) = ∞: monotonicity and ∫^∞dt/f < ∞ give f(t)/t → ∞, so then ⟨v⟩_Q = 0). (H1) is clear.

(H2): let u(Q) > 0, ρ = ρ_Q(u) < ∞, a = a(Q). On {u < ⟨u⟩_Q/4} there is at most u(Q)/4 of the u-mass of Q, and by Chebyshev's inequality the same holds for {log⁺(u/⟨u⟩_Q) > 4ρ}. For the other x with u(x) > 0 let ℓ = M(x)−a. As in Section 4, ℓ ≥ −2, and (ℓ−1)log 2 ≤ log⁺(u(x)/⟨u⟩_Q) ≤ 4ρ, so ρ ≥ t_ℓ := max(1,(ℓ−1)/6). Hence η(Q) ≤ α(1)/f(t_ℓ) =: ϱ(ℓ) (ϱ(ℓ) = 0 for ℓ < −2). For ℓ ≥ 8, 1/f((ℓ−1)/6) ≤ 6∫_{(ℓ−2)/6}^{(ℓ−1)/6}dt/f(t). So Σϱ(ℓ) ≤ 10 + 6α(1)∫_1^∞dt/f(t) < ∞.

Theorem 2 bounds 𝒯, the second condition bounds 𝒯* in the same way, and 1.4 gives both assertions. ∎ (With constant C_{n,p,T}(N(1/α(1)+∫_1^∞dt/(tα(t))))^{1/p} for the first term.)

## 7. Theorem C

Here the gain depends on ⟨u⟩_Q and not on the level of u, and the argument is much simpler. Let N be the first supremum and ϱ_a = sup{1/ψ(t) : 2^a ≤ t < 2^{a+1}} ≤ 1. By monotonicity ϱ_a ≤ 2∫_{2^{a−1}}^{2^a}dt/(tψ(t)) for a ≥ 1 and ϱ_a ≤ 2∫_{2^{a+1}}^{2^{a+2}}dt/(tψ(t)) for a ≤ −2. So J := Σ_aϱ_a ≤ 2 + 2∫_0^∞dt/(tψ(t)) < ∞, and ⟨u⟩_Q^{p−1}⟨v⟩_Q ≤ Nϱ_{a(Q)} if u(Q) > 0.

Use the notation of 2.1 with K = N. Then w_m(Q) ≤ 2^{ip}ϱ_{m−i}u(Q) for Q ∈ S_{m,i}. The cubes of one generation are disjoint, so with (2.2)
Σ_mw_m(H_m) ≤ Σ_mϱ_mu(R) ≤ Ju(R),  𝒲_{k,i} ≤ 2^{ip}Σ_mϱ_{m−i}u(D_k^{m,i}) ≤ 2^{ip−8(k−1)}Ju(R) for k ≥ 2.
These replace (2.4) and (2.5), and the reduction in 2.2 gives 𝒯^p ≤ C_pNJ. The second condition gives (𝒯*)^{p'} ≤ C_pN'J, and 1.4 gives both assertions. ∎

## 8. Remarks

**8.1 Degenerate cases.** If K_1 = ∞ or K_2 = ∞ there is nothing to prove. Cubes with u(Q) = 0 do not contribute to 𝒯, and cubes with v(Q) = 0 do not contribute to 𝒯*. ‖u‖_{Φ,Q} = ∞ is allowed and forces ⟨v⟩_Q = 0 (Section 4). Φ = ∞ on (t_1,∞) is allowed (a sup-norm bump). Below t = 1 only the monotonicity of Φ is used. Of T only the conclusion of 1.1 is used.

**8.2 The condition I_1 < ∞ and the factor (1+I_1)^{1/p} in Theorem A (a) cannot be improved.** Let n = 1, let H be the Hilbert transform, and let Φ be a growth function with Φ = 0 on [0,1) and Φ(t)/t nondecreasing on [1,∞) (for example t(1+log t)^d1_{t≥1}, d ≥ 0). *For every N ≥ 1 there are bounded u, v with compact support such that K_1 ≤ 16^{p−1} for Φ_1 = Φ, K_2 ≤ 16 for every growth function Φ_2 that vanishes on [0,1) (also for Φ_2 = ∞ on (1,∞), I_2 = 0), and the best constant B_N in ‖H(fu)‖_{L^p(v)} ≤ B_N‖f‖_{L^p(u)} satisfies liminf_NB_N^p ≥ c_pI_1.*

Construction. P_k = [0,4^{−k}) for 0 ≤ k ≤ N, P_{N+1} = ∅, u = 4^N1_{P_N}, t_j = sup{t : Φ(t) ≤ 4^j}, λ_k = 4^N/t_{N−k}, v = Σ_{k≤N}λ_k^{1−p}1_{P_k∖P_{k+1}}. Since Φ(t) ≥ t, we have t_0 = 1 and t_j ≤ 4^j, so λ_k ≥ 4^k. If t > t_j, then Φ(4t) ≥ 4Φ(t) > 4^{j+1}; so t_j ≤ t_{j+1} ≤ 4t_j and λ_k ≤ λ_{k+1} ≤ 4λ_k.

*The two conditions.* Let Q be an interval with u(Q) > 0 and ℓ = |Q|. Let k = −1 if ℓ ≥ 1, k = N if ℓ < 4^{−N}, and otherwise 4^{−k−1} ≤ ℓ < 4^{−k}. Put λ_j = λ_0 for j < 0 and λ_{N+1} = λ_N. As Q meets P_N, every x ∈ Q satisfies x < 4^{−N}+ℓ; so Q∩[0,∞) ⊂ P_{k−1} for k ≥ 1, and v ≤ λ_{k−1}^{1−p} on Q in all cases. Next, ⟨Φ(u/λ)⟩_Q ≤ Φ(4^N/λ)min(1, 4^{−N}/ℓ) gives ‖u‖_{Φ,Q} ≤ λ_{k+1} (recall Φ = 0 on [0,1) if k = N), and ⟨u⟩_Q ≤ min(4^N, 1/ℓ) ≤ 4^{k+1}. So ‖u‖_{Φ,Q}^{p−1}⟨v⟩_Q ≤ (λ_{k+1}/λ_{k−1})^{p−1} ≤ 16^{p−1}. If Φ_2 = 0 on [0,1), then ‖v‖_{Φ_2,Q} ≤ sup_Qv, and ⟨u⟩_Q‖v‖_{Φ_2,Q}^{p'−1} ≤ 4^{k+1}/λ_{k−1} ≤ 16, because (p−1)(p'−1) = 1 and λ_j ≥ 4^j.

*The lower bound.* For x ∈ P_k∖P_{k+1}, k < N: Hu(x) = π^{−1}∫_{P_N}4^N(x−y)^{−1}dy ≥ 1/(πx) ≥ 4^k/π. So for f = 1_{P_0}, with ∫f^pu = 1,
∫|H(fu)|^pv ≥ π^{−p}Σ_{k<N}4^{kp}λ_k^{1−p}·¾·4^{−k} = ¾π^{−p}Σ_{k<N}(4^k/λ_k)^{p−1} = ¾π^{−p}Σ_{j=1}^N(4^{−j}t_j)^{p−1}.
On the other hand Φ > 4^j on (t_j,t_{j+1}), and Φ = ∞ beyond sup_jt_j if this is finite, so I_1 ≤ Σ_{j≥0}4^{−j(p−1)}∫_{t_j}^{t_{j+1}}t^{p−2}dt ≤ (4^{p−1}/(p−1))Σ_{j≥1}(4^{−j}t_j)^{p−1}. ∎

So for these Φ_1 with I_1 = ∞ there is no estimate (a) with a constant that depends only on p, Φ_1, Φ_2, K_1, K_2, however strong the bump on v is; and for I_1 ≥ 1 the dependence of (a) on I_1 has the right order. We do not claim that this example is new.

## 9. Numerical checks (not used in the proofs)

`code_blind_A2/check_lemma3.py`: Lemma 3 on 400 random 2^{-9}-thin trees (8344 pairs, 55542 jumps): no violation; the quotient of the two sides reaches 1 only for τ = 1 (the trivial equality case), and for τ ≤ 1/2 it is at most 0.87. The same file evaluates the testing integral for the chain of 8.2 with the exact worst v (the condition K_1 ≤ 1 is imposed on the cubes of the chain): for p = 2, Φ = t(1+log t)² (I = 1) it is 2.94, 3.29, 3.35, 3.36, 3.36, 3.36 for 4, 16, 64, 256, 1024, 4096 cubes, and for Φ = t(1+log t) (I = ∞) it is 3.77, 5.68, 7.46, 9.17, 10.85, 12.52.

`code_blind_A2/stress_testing.py`: random local search (default setting: 2500 steps, fixed seeds) for trees with 8, 16, 32, 64 cubes, in which the children fill at most 1/4 of the parent, and for u, with the exact worst v for given u and S (nested constraints, greedy choice).

| Φ on [1,∞), p | I | 8 cubes | 16 | 32 | 64 |
|---|---|---|---|---|---|
| t(1+log t)², p = 2 | 1 | 1.43 | 1.64 | 1.63 | 1.53 |
| t(1+log t)^{1.2}, p = 2 | 5 | 0.74 | 0.84 | 0.77 | 0.88 |
| 2^{4k}(1+k)² on (2^{4k−4}, 2^{4k}], p = 2 | 0.60 | 1.24 | 1.11 | 1.01 | 1.09 |
| t(1+log t), p = 3 | 1 | 3.40 | 3.56 | 2.20 | 2.91 |
| t(1+log t)³, p = 3/2 | 2 | 0.99 | 1.02 | 1.10 | 1.12 |
| comparison: t(1+log t), p = 2 | ∞ | 3.50 | 4.62 | 5.03 | 4.58 |

The table shows the largest ratio ∫(Σ⟨u⟩_Q1_Q)^pv / ((1+I)u(R)) that was found (in the last row the factor 1+I is omitted). The program integrates I only up to t = 2^{400} and uses 3.38 and 1.88 instead of 5 and 2, so the ratios in these two rows are larger than the true ones. For I < ∞ the ratios do not grow with the number of cubes. For I = ∞ the random search is too weak to show the growth, but the chain above shows it.

`code_blind_A2/check_example.py`: the example of 8.2 for four pairs (Φ,p) and N ≤ 160: over 4000 random intervals each, K_1 and K_2 stay below the bounds 16^{p−1} and 16; ∫|Hu|^pv is bounded in N when I = 1 (0.70 for p = 2; 1.18 for p = 3) and grows when I = ∞ (0.94, 1.26, 1.58, 1.79 for p = 2 and N = 4, 16, 64, 160).

## 10. Literature

Searched after the proofs were complete; only abstracts, listings and bibliographic data were read (Section 11).

- **p = 2: not new.** [Z] (24 October 2026, revised 8 November 2026) announces for L², for positive operators given by Carleson sequences on a probability space with a general filtration, a separated entropy bump theorem with the first power of the entropy penalty and, from it, separated Orlicz bump estimates; its last section is said to remove the doubling and monotonicity assumptions on the Young function and to discuss other exponents. According to the abstract this covers the strong type in Corollary A′ and, up to possible regularity assumptions on α, in Theorem B for p = 2. The priority for p = 2 belongs to [Z].
- **p ≠ 2: to be decided by a reader who may open [Z].** The abstract does not say which statements are proved for other exponents. We found no other paper that announces the separated bump theorem for all 1 < p < ∞. Earlier abstracts describe it as a conjecture ([Lac] credits it to Cruz-Uribe and Pérez, and to Cruz-Uribe, Reznikov and Volberg) and give partial results: separated logarithmic bumps [ACM], see also [CRV]; 1 < p < ∞ under a stronger hypothesis [Lac], which is the result of [NRV] for p = 2; entropy bumps [TV], [LS]. (The joint bump theorem is older: arXiv:1202.1860, arXiv:1202.2406.)
- **Theorem A with arbitrary growth functions** (no convexity, no doubling, explicit dependence on I_1, I_2) and the weak type part (b): no source found in the abstracts.
- **Theorem C** must be compared with the condition of [RS], which was improved in [Ler], and with [Ra]; the abstracts do not state the conditions.
- [W] (abstract, 15 December 2026) disproves a conjecture of Li on quotients of local Lebesgue and Orlicz norms. It also says that each of two logarithmic exponents is sharp regardless of the size of the other one, which agrees with 8.2.
- [C] (abstract, 17 November 2026) states for all 1 < p < ∞ that the one-supremum conjecture for A_p weights fails by a power of a logarithm, and that a bound with logarithmic corrections of powers 1/p' and 1/p holds. This fits Theorem B: if sup_Qρ_Q(u) ≤ A_0, then α(t) = max(1, t/A_0) is admissible with ∫_1^∞dt/(tα(t)) = 1 + log A_0, so the first term of the bound is C(2 + log A_0)^{1/p}(sup_Q⟨u⟩_Q^{p−1}⟨v⟩_Qρ_Q(u))^{1/p}. For p ≠ 2 the reader of [Z] should also compare [C].
- Titles of the papers since 2018 that cite [Lac], [TV], [Ler], [RS], [NRV], [CRV] or [Z] were checked in a citation database; no other title announces the separated bump theorem.

**References.** Statements checked in the text (arXiv version):
[L] A. K. Lerner, On pointwise estimates involving sparse operators, New York J. Math. 22 (2016), 341–349, arXiv:1512.07247 (Theorem 3.1, Remark 4.3).
[LN] A. K. Lerner, F. Nazarov, Intuitive dyadic calculus: the basics, Expo. Math. 37 (2019), 225–265, arXiv:1508.05639 (Theorem 3.1, Remark 3.2; Lemma 6.6 is another splitting lemma).
[LSU] M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, Two weight inequalities for discrete positive operators, arXiv:0911.3437 (Theorems 1.8 and 1.11).
[T] S. Treil, A remark on two weight estimates for positive dyadic operators, Abel Symposia (2014), 185–195, arXiv:1201.1455 (Theorem 2.1).

Known to us only through abstract and bibliographic data:
[ACM] T. C. Anderson, D. Cruz-Uribe, K. Moen, Publ. Mat. 59 (2015), 17–43, arXiv:1308.2026.
[C] X. Cen, A counterexample to the one-supremum conjecture and sharp logarithmic weighted bounds for Calderón–Zygmund operators, arXiv:2611.22097.
[CRV] D. Cruz-Uribe, A. Reznikov, A. Volberg, Adv. Math. 255 (2014), 706–729, arXiv:1112.0676.
[Lac] M. T. Lacey, On the separated bumps conjecture for Calderón–Zygmund operators, Hokkaido Math. J. 45 (2016), 223–242, arXiv:1310.3507.
[Ler] A. K. Lerner, On separated bump conditions for Calderón–Zygmund operators, Proc. Amer. Math. Soc. 150 (2022), 1197–1208, arXiv:2008.05866.
[LS] M. T. Lacey, S. Spencer, On entropy bumps for Calderón–Zygmund operators, Concr. Oper. 2 (2015), 47–52, arXiv:1504.02888.
[NRV] F. Nazarov, A. Reznikov, A. Volberg, arXiv:1306.2653.
[Ra] R. Rahm, arXiv:2101.02123.
[RS] R. Rahm, S. Spencer, arXiv:1609.08214.
[TV] S. Treil, A. Volberg, Entropy conditions in two weight inequalities for singular integral operators, Adv. Math. 301 (2016), 499–548, arXiv:1408.0385.
[W] Y. Wu, Sharp logarithmic thresholds in two-weight quotient estimates, arXiv:2612.24322.
[Z] Y. Zhou, The separated Orlicz bump theorem in L², arXiv:2610.35949.

## 11. Record

- Times are Pacific time, 22 December 2026. The first version with the verdict table was saved at 03:26, not at 03:00 as asked, because a first attempt was interrupted.
- The proofs (1.2–7) were complete before the first look at any source (03:36). After that only 1.1 (exact statement of [L] and the dyadic form), one sentence in Section 2 (“We may take K > 0”) and Sections 8–11 were written.
- 03:36–03:54: the four sources of the first list were downloaded, and only definitions, statements and the text next to them were read; listings and abstracts were searched on arXiv, and bibliographic and citation data in public databases. No text with a proof of a separated bump theorem was opened. The abstract of [Z] names its tools in one sentence; it was read after our proofs were complete.
- No search result came from a public copy of this repository.
