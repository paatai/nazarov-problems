Curated by Paata Ivanisvili

*Final text of 31 December 2026: `ONE_SMALL_DEFECT_FINAL_A.md` (md5 1b1524a741928dd07d983257992722ef) with the remark C1 of the hostile audit (reports/smalldefect_audit_hostile.md). No statement and no constant has changed.*

# N131: one small defect is enough (fourth round, constructor A)

**Status.** 30 December 2026, version 2. Complete proofs, no computer, relative to: Nazarov's inequality, removal, `../one_set_D/DECOUPLING_FINAL_D.md` ("[Dec]", Theorem 1), Lemma 18 of near_intervals.md, the one-interval theorem A(K,T) = |K|m(T), and (only for Corollary 9) SMALL_DEFECTS_ABSOLUTE_FINAL_A.md, Theorem 5. Theorems 7 and 8 do NOT use the induction hypothesis (H). Version 1 (J an interval, without part (b)) was read by two internal readers independently, reading_ONE_SMALL_DEFECT_a.md and _b.md: correct. New in version 2: J is any finite union of intervals, and part (b) (due to the first reader; the change concerns only the number B in (2) and P).

**Notation.** S, T finite unions of compact intervals; A(S,T), exponents A_y(S,T) (y ∈ S), A_ξ(T,S) (ξ ∈ T), T_ε = T+[−ε,ε] as in [Dec]. d(S) = |S|−2m(S), m(S) = max u_S. The *content* of a component Q of S is the infimum of the β with A_y(S,T) ≤ β uniformly on Q; in the same way for the components of T with A_ξ(T,S). C_0 ≥ 1: the constant of Nazarov's inequality, A_y(S,T) ≤ C_0|S||T| uniformly on S for all finite unions.
*Removal:* A_y(S,T) ≤ w+A_y(S,T∖T_b), if T_b is a union of components of T with contents ≤ w.

**Theorem 7 (light parts have small contents, for every partner).** *Let c_1 := 10^{−5}C_0^{−3}. Let |S|, |T| ≤ 1, 0 < s, η ≤ 1, let J be a finite union of intervals such that every component of S is contained in J or disjoint from J, and B := max{1, ⅛|J+[−3s,3s]|}. If* |S∖J| ≤ c_1·ηs·min{η,s}/B, *then*
 (a) *every component of S at a distance ≥ s from J has a content ≤ η;*
 (b) *the components of T with contents > η/2 lie in at most 771C_0B·max{1/η,1/s} intervals of length 3+4C_0/s.*
There is no condition on T and no condition on the numbers of components. If J is an interval of length ≤ 2, then B = 1; if J consists of n intervals of total length ≤ 1, then B ≤ 1+ns. *Consequence:* if ONE of the sets lies in such a set J up to a small mass, then light parts of BOTH sets can be removed: A(S,T) ≤ 3η/2+A(S_1,T_1) with S_1 ⊂ J+[−2s,2s] and T_1 contained in a bounded number of intervals of bounded length.

**Theorem 8 (different defects).** *There is an absolute c_2 > 0 such that for all finite unions with |S| = |T| = 1 and d(T) > 0*
  d(S) ≤ c_2·d(T)³/log(2/d(T)) ⇒ 2A(S,T) ≤ 1−d(T)/5.

**Corollary 9 (one small defect is enough).** *There is an absolute d_* > 0 such that: if |S| = |T| = 1, (H_{#S+#T}) holds and min{d(S),d(T)} ≤ d_*, then A(S,T) ≤ ½.* So a minimal counterexample has d(S) > d_* AND d(T) > d_*.

## 1. A lemma on sequences
**Lemma 6.** *Let c_1 ≥ c_2 ≥ … ≥ 0, only finitely many ≠ 0, M_k ≥ 0, P ≥ 1 an integer, N(w) := #{k : c_k > w}, and suppose c_k ≤ w+M_k(P+N(w)) for all k and all w ≥ 0. Then c_{2P} ≤ 8ΣM_k.*
*Proof.* β_i := c_{2^iP}. Let i ≥ 1, 2^{i−1}P < k ≤ 2^iP, w = β_{i+1}. Then c_k ≥ β_i, N(w) < 2^{i+1}P, P+N(w) ≤ 2^{i+2}P, so β_i−β_{i+1} ≤ 2^{i+2}P·M_k. Add over the 2^{i−1}P numbers k of the block and divide by 2^{i−1}P: β_i−β_{i+1} ≤ 8·Σ_{k in the block}M_k. The blocks are disjoint and β_i = 0 for large i; add over i ≥ 1. ∎

## 2. Proof of Theorem 7
Put μ := |S∖J| (≤ s, since c_1, η, s ≤ 1), ρ := s/2, ρ′ := C_0/s. All exponents of (S,T) are ≤ C_0. (Exponents for an empty partner are 0; single points in the sets below are omitted.) *Outer components:* the components of S at a distance ≥ s from J; all components of S outside J have lengths ≤ μ.
*Selection.* Go through the outer components of S in the order of decreasing contents, select Q if it has a distance ≥ 2ρ = s from all components selected before. Result: Q_1, Q_2, … with contents a_1 ≥ a_2 ≥ …; m_j := |S∩(Q_j)_ρ|, (·)_ρ the closed ρ-neighbourhood. These neighbourhoods have at most end points in common and do not meet J, so Σm_j ≤ μ. In the same way go through ALL components of T, with 2ρ′ in the place of 2ρ: Q′_1, Q′_2, …, contents b_1 ≥ b_2 ≥ …, m′_l := |T∩(Q′_l)_{ρ′}|, Σm′_l ≤ 1. N_S(w) := #{j : a_j > w}, N_T(w) := #{l : b_l > w}. An outer component of S with content > w has a distance < 2ρ from a selected one with content > w, or is selected itself; the same for T with 2ρ′.
**(1)** *a_j ≤ w+(11C_0²/s)·m_j·N_T(w) for all j, w ≥ 0.* Let T̂ be T without its components with contents ≤ w; A_y(S,T) ≤ w+A_y(S,T̂). S∖(Q_j)_ρ (it contains S∩J) has a distance ≥ ρ from Q_j and exponents ≤ C_0, so 𝓜[m] ≤ (4/π)C_0/ρ < 2ε on Q_j for ε := 2C_0/s, and [Dec], Theorem 1, gives A_y(S,T̂) ≤ A_y(S∩(Q_j)_ρ,T̂_ε) ≤ C_0m_j|T̂_ε| uniformly on Q_j. The components of T̂ have lengths ≤ 1 and contents > w, so they lie in the (2ρ′+1)-neighbourhoods of N_T(w) selected components of lengths ≤ 1: |T̂_ε| ≤ N_T(w)(1+2(2ρ′+1)+2ε) = N_T(w)(3+8C_0/s) ≤ 11C_0N_T(w)/s.
**(2)** *b_l ≤ w+8C_0·m′_l·(B+sN_S(w)) for all l, w ≥ 0.* Let Ŝ be S without its outer components with contents ≤ w; A_ξ(T,S) ≤ w+A_ξ(T,Ŝ). T∖(Q′_l)_{ρ′} has a distance ≥ ρ′ from Q′_l, so 𝓜[m] ≤ (4/π)C_0/ρ′ = (4/π)s < 2s, and with ε = s: A_ξ(T,Ŝ) ≤ C_0m′_l|Ŝ_s| uniformly on Q′_l. The components of Ŝ that are not outer lie in J+[−2s,2s] (in J, or at a distance < s from J with a length ≤ μ ≤ s); they contribute ≤ |J+[−3s,3s]| ≤ 8B to |Ŝ_s|. The outer ones have contents > w and lie in the (s+μ)-neighbourhoods of N_S(w) selected components; they contribute ≤ N_S(w)(μ+2(s+μ)+2s) ≤ 7sN_S(w).
*Merging.* α := ⌈256C_0s/η⌉, P := ⌈αB/s⌉. Take each Q_j α times and each Q′_l once, and order the contents: c_1 ≥ c_2 ≥ …, N(w) = αN_S(w)+N_T(w). By (1), (2) and B+sN_S(w) ≤ (s/α)(P+αN_S(w)) the hypothesis of Lemma 6 holds with M_k = 11C_0²m_j/s for the copies of Q_j and M_k = 8C_0sm′_l/α for Q′_l. So
  c_{2P} ≤ 8(11C_0²αμ/s+8C_0s/α) ≤ 88C_0²αμ/s+η/4.
α ≤ 257C_0max{s/η,1}, so αBμ/s ≤ 257C_0·c_1η·min{η,s}·max{s/η,1} ≤ 257C_0c_1ηs, and the first term is ≤ η/4. Hence c_{2P} ≤ η/2, N_T(η/2) ≤ 2P−1 ≤ 2αB/s+1 ≤ 3αB/s ≤ 771C_0B·max{1/η,1/s}. This is (b), because the components of T with contents > η/2 lie in the (2ρ′+1)-neighbourhoods of the selected ones. And (1) with w = η/2 gives
  a_1 ≤ η/2+(11C_0²/s)·μ·3αB/s = η/2+33C_0²αBμ/s² ≤ η/2+33·257C_0³c_1η ≤ η. ∎

## 3. Proof of Theorem 8 and Corollary 9
Let δ := d(T), η = s = σ := δ/10, B = 1, u_S(x_0) = m(S). The *gap distance* of a point is the total length of the gaps of S between it and x_0. J := the hull of the components of S with gap distance < σ; |J∖S| ≤ 2σ, |J| ≤ 1+2σ ≤ 2. *The rest is light:* d(S) ≤ 1.5c_2 < 1/10, because x³/log(2/x) ≤ 1/log 2 on (0,1]. Let q_R > 0 be the measure of the components on the right with gap distance ≥ σ (for q_R = 0 nothing is to be shown), q := min{q_R,½} > 0, G := min{σ,q/40}. Lemma 18 of near_intervals.md: d(S) ≥ .29q/log(32q/G). So q ≤ 25d(S) (if G = q/40) or q ≤ 3.5d(S)log(16/σ); in both cases q ≤ 8d(S)log(160/δ), which is < ½ for small c_2, so q_R = q. The same on the left; hence
  μ = |S∖J| ≤ 16d(S)log(160/δ) ≤ 16c_2δ³·log(160/δ)/log(2/δ) ≤ 120c_2δ³ ≤ c_1δ³/1000 for c_2 := 10^{−6}c_1; also μ ≤ δ/10.
By Theorem 7 the components of S at a distance ≥ s from J have contents ≤ η. Let S_1 be the union of the other components: S_1 ⊂ J⁺, an interval of length ≤ |J|+2s+2μ. By removal and the one-interval theorem
  2A(S,T) ≤ 2η+2A(J⁺,T) = 2η+|J⁺|(1−δ) ≤ 2η+1+2σ+2s+2μ−δ ≤ 1−δ/5. ∎
*Corollary 9.* Let d_0 be the constant of Theorem 5, d_* := min{d_0, c_2d_0³/log(2/d_0)}, and d(S) ≤ d_* (the other case is the same). If d(T) ≤ d_0, use Theorem 5. If d(T) > d_0, then d(S) ≤ c_2d(T)³/log(2/d(T)), because x³/log(2/x) increases on (0,1); Theorem 8. ∎

## 4. Remarks
1. Theorem 8 is explicit up to C_0. The absolute constant d_0 of Theorem 5 is not computed, so d_* is not computed either.
2. The condition of Theorem 7 can be weakened to |S∖J| ≤ c·η²s/B, that is, contents ≤ C(B|S∖J|/s)^{1/2} (both readers, reading_ONE_SMALL_DEFECT_a.md, Section 5, and _b.md, Section 6; not used here).
3. *What remains for the finite case:* minimal pairs with d(S) > d_* and d(T) > d_*. If in addition one of the two sets is tight (up to a small mass contained in a set J of bounded size), Theorem 7 removes the light parts of both sets, for a small price η; the contradiction must then come with a margin > 3η.
