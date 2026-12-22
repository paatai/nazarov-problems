Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target separated-bumps, problems N020 and N021)

Audited file: `constructor_A.md`, md5 921c8fd713edf7754d0ffd481501bc64 (checked against `MAIN_READY.txt`). Started 21:46 PT, 21 December 2026.
**FINAL VERSION, finished 23:44 PT, 21 December 2026.** Not read: `blind_reconstruction_*`, `code_blind_*`. The verdict on the preprint
(Section 5) was written down before the first check in `catalog/recheck/sweep2_A.md` was opened.

## 0. Verdicts

| Claim | Verdict | Novelty / credit |
|---|---|---|
| Theorem 1 (p = 2, every Young function with ∫^∞dt/Φ < ∞, every CZO with Dini kernel) | **VALID** | theorem of Y. Zhou: proved in his preprint for a subclass of Φ, stated and outlined there for all Φ; first complete proof for all Φ: this project |
| Theorem 2 (1 < p < ∞) | **VALID** | the same (stated and outlined in Zhou's Section 8, less detail) |
| Theorem 3 (weak type (p,p) from one condition) | **VALID** | not in Zhou's paper; new for general Φ as far as I can tell; short corollary of the one-sided testing estimate and of a known theorem (Lacey–Sawyer–Uriarte-Tuero, Theorem 1.8) |
| Prop. 5.5 / 6.5 (one-sided testing), Lemmas 3.1–3.3, 4.1–4.3, 5.1–5.3, 6.1–6.3, Prop. 5.4 / 6.4 | **VALID** | every inequality re-derived; also checked by independent code |
| Lemma 7.1, Prop. 7.2, Section 8 | **VALID** | Lemma 7.1 is known; proof correct |
| Section 9 (edge cases), Section 12.3 (relation to Conjectures 1, 2 of Cruz-Uribe–Reznikov–Volberg) | **VALID** | |
| Sections 11 (open points), 12.1, 12.2, 12.4 (literature, credit), 14 (sheet text) | **VALID WITH FIXES** | five textual fixes, Section 1 |

No mathematical gap was found, and no known counterexample is contradicted. All required fixes are textual.

**Status of the sheets (question 4 of the task).**
- *N020:* solved, positively. "Solved in the literature (preprint)" alone is **not** exact for the verbatim statement ("Φ satisfies integrability condition (4)", nothing
  else): Zhou's proof is complete only for doubling Φ with Φ(t)/(t log t) increasing for large t, and the general case does not reduce to this class (Section 5.4).
  For all Φ he states the result and gives a correct outline with all the choices, but no proof in detail. The justified label is: **solved; theorem and method of Y. Zhou
  (unrefereed preprint, 2026); complete proof for all Φ in this project, following his outline.**
- *N021:* the same label. The preprint does not mention Theorem 3.1 of the source or its ε-condition; the answer ("the restriction can be removed") follows from the theorem for
  all Φ. The class of regular bumps is not covered by Zhou's completely proved Theorem 2.5 (Section 5.4), so here too the general case is needed.

## 1. Required fixes (all textual; none touches a proof)

1. *Header ("What is added here") and 12.2.* "Weights with zeros and Young functions vanishing near 0" are not an addition: Zhou sets ρ_n = 1 where u_n = 0 (his Section 3), and his
   Section 8 treats every finite Young function normalized by Φ(1) = 1, which includes those vanishing near 0. Replace by: "What is added here: a complete proof, in the dyadic setting,
   of what is only outlined there (all Φ for p = 2; 1 < p < ∞); cubes on which ‖u‖_{Φ,Q} = ∞; the testing theorem for all p with proof; Theorem 3."
2. *12.1.* Cruz-Uribe–Reznikov–Volberg: log bumps are Theorems 1.2 (strong) and 1.3 (weak type); loglog bumps with sufficiently large exponent are Theorems 1.4 and 1.5
   (numbering of arXiv:1112.0676). Quote all four.
3. *12.1 / 12.4.* Add four papers that a referee will ask about: K. Li, *Two weight inequalities for bilinear forms*, Collect. Math. 68 (2017), 129–144 (arXiv:1511.07250; Conjecture 5.1, a
   strengthening of the separated bump conjecture); Y. Wu, *Sharp logarithmic thresholds in two-weight quotient estimates*, arXiv:2612.24322 (15 December 2026; disproves Li's conjecture; quotes
   Zhou); X. Cen, arXiv:2611.22097 (17 November 2026; quotes and uses Zhou's Theorem 2.6); S. Kakaroumpas, *Two-weight estimates for sparse square functions and the separated bump
   conjecture*, Trans. Amer. Math. Soc. (2022), DOI 10.1090/tran/8524. Wu's result is the sharpest test of the new theorem: see Section 3.
4. *Section 14.* Use the wording of Section 8 below ("unrefereed", "following his outline", the remark on the more general functions A of Cruz-Uribe–Reznikov–Volberg, the link to N022).
5. *Section 11, "What stays open", (i).* Whether the Bellman function scheme of the source can avoid the ε-condition is problem N022, and it is settled in this project: a function B with the properties (27) does not exist (`targets/bellman-bump`, verified). Replace "(i) Whether the *method* of the source …" by this statement.

Optional: in Section 9 the case 0 < Φ(0) < 1 is the case Φ(0) < 1 (negative values are possible for a "convex increasing function"; the same formula works).

## 2. Line-by-line check of `constructor_A.md`

| Item | Verdict | What was checked |
|---|---|---|
| (O1)–(O5) | VALID | Φ continuous, Φ(t)/t nondecreasing; Amemiya norm between ‖·‖ and 2‖·‖; A_Q ≥ u_Q from Jensen and 1+Φ(s) ≥ s, which uses only Φ(1) ≥ 1 |
| (O6) | VALID | dilation Φ(κ·): norms are multiplied by κ, J_q by κ^{−(q−1)}; Φ > 0 on [κ,∞) and [t_0,∞), so the integral over the gap is finite. Functions vanishing on [0,t_1] are covered |
| Lemma 3.1 | VALID | no doubling: only A(t)/t nondecreasing and → ∞. Ψ(s) ≤ s t(s); t(s) > τ ⇒ s ≥ A(τ)/τ; Tonelli; substitution w = τ^{p′}: exponent (p−1)/p′+1/p′−1 = p−2. This is the only place where the integrability of Φ enters, and it enters exactly as ∫_1^∞(w/Φ(w))^{p−1}dw/w |
| Lemma 3.2 | VALID | maximal cubes exist because all cubes lie in R; |Q_j| ≤ 2∫_{Q_j∩{h>cλ}}Ψ(h/λ) needs only Ψ(c) ≤ 1/2; the integral over [c,1] is finite. Ψ need not be doubling |
| Lemma 3.3 | VALID | the shifted grid is a dyadic lattice (endpoint identity recomputed); distance of endpoints ≥ 2^{−k}/3 ≥ h; multiplicity ≤ 6^n/η; (m+1)|G_m| ≤ Λ|P_0| ≤ (m/2)|P_0|; constants independent of the finite subfamily |
| Lemma 4.1 | VALID | (a) the same λ on all subcubes, then the infimum on the large cube. This superadditivity of |Q|A_Q(u) is the decisive property (Section 3). A_{Q′} < ∞ inside R because v(R) > 0. (c) from A ≤ 2‖·‖ |
| Lemma 4.2 | VALID | 𝒯_N is closed under ancestors in Q, so ∂_N is a finite partition; telescoping with finite terms; the bracket is ≤ 0 by 4.1(a) for the partition ∂_N, and G′ ≥ 0; the terms of 𝒬 beyond generation k_0+N+1 are added by N → ∞ |
| Lemma 4.3 | VALID | (i)–(iii) checked; (iv): Q̂, the smallest cube of S_R containing Q, has s(Q̂) = s(Q), and s(Z) ≤ 4λ because Z ∈ S^P, so Q̂ ⊊ Z and Q̂ is under a cube of 𝒞(Z)∪𝒩(Z). Hence the trees 𝒯(Z) live in {λ < s ≤ 4λ} and are disjoint for all Z and P |
| Lemmas 5.1, 6.1 | VALID | Hölder (O2) with u = u^{1/p}u^{1/p′}, ‖u^{1/p′}‖_{A,Q} = ‖u‖_{Φ,Q}^{1/p′}; p/p′ = p−1; |E_Q| ≥ |Q|/2 |
| Lemmas 5.2, 6.2 | VALID | d_r(s) = s^{−a}[1−(1+a)θ^a+aθ^{a+1}], decreasing in θ, value 1−2^{−a}(1+a/2) at θ = 1/2, positive because log 2 > 1/2 |
| Lemmas 5.3, 6.3 | VALID | v(Q) ≤ q|Q|u_Q^{−(p−1)}, |Q| = u(Q)/u_Q; exponents 2m+3−k and (m+1)p+1−k; sums 12h and 4(p+1)h. No A_∞-type quantity enters |
| Prop. 5.4, 6.4 | VALID | E_λ∩P ⊂ ∪_Z{T_Z > t_Z} from λ/2+λ < 5λ/2; bp−(p−1) = −a with b = 1/(2p′), a = (p−1)/2; the term Z = P is paid by u(P)ρ_P^{−(p−1)} (Carleson), the others by the potential |
| Prop. 5.5, 6.5 | VALID | ∫1{P∈𝒫_λ}dλ/λ ≤ u_P/(2u_P); ∫1{λ<s≤4λ}dλ/λ = log 4; L-part: ΣL-terms = Σu(Q)u_Q^{p−1}v_Q. All sums have nonnegative terms, S is finite: no absorption, no a priori bound is used |
| Lemma 7.1(a) | VALID | principal cubes for both functions; π_𝓕(G) = F in the case G ⊂ F; constant 4·2^{1/p}p′·2^{1/p′}p = 8pp′ |
| Lemma 7.1(b) | VALID | v(G_i) small or v(R_i) ≤ (ελ)^{−p}B_2^{p−1}∫_{R_i}f^pu; absorption 2^pε = 1/2 is legitimate because m(Λ) ≤ Λ^pv(∪S) < ∞ for finite S |
| Prop. 7.2 | VALID | exchange (p,Φ_1,u,v) → (p′,Φ_2,v,u): (4.1) becomes ‖v‖_{Φ_2,Q}^{p′−1}⟨u⟩_Q ≤ K; homogeneity in u and v and in K_1, K_2 checked for the three theorems |
| (8.1) | VALID | word by word equal to Theorem 3.1 of A. K. Lerner, New York J. Math. 22 (2016), 341–349 (journal version opened): class of kernels, half-open cubes, definition of sparse, constant 1/(2·3^n) |
| Section 8 | VALID | fu ∈ L¹ with compact support; S countable; bounds uniform in N; monotone convergence; dv ≪ dx |
| Section 9 | VALID | the cases Φ(0) ≠ 0 recomputed |
| 12.3 | VALID | Φ(t) = ∫_0^tA(τ^{1/p})dτ/τ, A((t/2)^{1/p}) ≤ Φ(t) ≤ A(t^{1/p}); the equivalence of B_{p′} and (I_{p′}) in both directions |

Points of the task that were attacked specially: *zeros of the weights* (ρ_Q = 1 if u_Q = 0; such cubes have weight 0 in all sums; ‖u‖_{Φ,Q} = ∞ is excluded inside R by v(R) > 0); *p ≠ 2* (the
potential G(r) = 1−r^{−(p−1)/2} has the exponent that makes both the gain and the thresholds summable, for every p > 1); *a priori finiteness* (not needed in Sections 4–6); *order of the choices* (Φ enters C_2 only).

## 3. Why the earlier arguments lost a factor, and why the new one does not

**3.1 The exact place.** Let ρ_Q be the ratio (bump average)/(average). About ρ_Q the older proofs use two facts: (i) the bound of u_Q^{p−1}v_Q in terms of ρ_Q (with an extra penalty), (ii) the Carleson packing Σ_{Q∈S,Q⊂R}u(Q)ρ_Q^{−(p−1)} ≤ Cu(R). For the cubes with ρ_Q ≈ 2^k they get the
sharp bound ‖Σu_Q1_Q‖^p_{L^p(v)} ≤ C sup(u_Q^{p−1}v_Q)Σu(Q), and then they must combine infinitely many values of k. There they lose:
- Treil–Volberg 2016, Section 7.2: T = ΣT_{k,n} and the triangle inequality in L²(v); Σ_kα(2^k)^{−1} < ∞ needs α² in the hypothesis.
- Lerner 2022, Proposition 3.1 (it contains the Orlicz bounds of Lacey and of K. Li): triangle inequality in L^p(v) over 2^k ≤ λ_Q < 2^{k+1}, then Hölder in k: factor φ^{1/p′}, ∫dt/(tφ(t)) < ∞.
- Lacey 2016, Lemma 4.17: the hard cubes lie in chains along which ρ falls geometrically; Hölder's inequality is used pointwise on the chain, (4.21): Σε_p(ρ(Q))^{−p′}1_Q ≤ C. This is the condition ∫ε_p^{−p′}dt/t < ∞.
- Cruz-Uribe–Reznikov–Volberg 2014, Section 3: the levels are those of ⟨u⟩^{1/p}⟨σ⟩^{1/p′} ≈ 2^a, a → −∞; "This would complete the proof except that we must now sum over a"; the decay in a comes from the self-improvement of log bumps, (22)–(23).
- Nazarov–Reznikov–Volberg (the source), Section 7: ε is needed for the convergence of the integral that defines B_2.
The packing gives an ℓ^p-sum over k of the norms of the pieces, the triangle inequality needs an ℓ¹-sum. In L² the pieces would have to be almost orthogonal; in general they are not.

**3.2 With the packing alone the loss is real.** The following example is mine; it shows that an argument which uses only (i) and (ii) cannot give the theorem.

> **Proposition A.** For every N ≥ 1 there are weights u, v in the plane, a finite ½-sparse family S of dyadic squares with top square R, and numbers ρ_Q ≥ 1 (Q ∈ S), max ρ_Q = 4^N, such that u_Qv_Q ≤ 1/ρ_Q for Q ∈ S and
> Σ_{Q∈S,Q⊂Q′}u(Q)/ρ_Q ≤ 2u(Q′) for all Q′ ∈ S, but ∫_R(Σ_{Q∈S}u_Q1_Q)²v ≥ c(N+1)u(R), c > 0 absolute.

*Proof.* A *block* with top Q_0 and average λ: Q_0 ⊋ Q_1 ⊋ … ⊋ Q_N, Q_{j+1} a child of Q_j, all in S, u_{Q_j} = λ, ρ_{Q_j} = 4^{N−j}. A second child of each Q_j is the top of a block of the next level, with average 3λ; it
is in S. For j < N these two children carry all the mass of Q_j (λ/4+3λ/4 = λ); in Q_N the remaining quarter of the mass is put on a third child. Put v-mass (8/9)4^{−N}|Q_0|/λ on the fourth child of Q_N. Start with R (λ = 1) and
make K = ⌊4^N/(N+1)⌋ levels. S is ½-sparse. *Weights:* suppose v(top) ≤ 4^{−N}|top|/(average) at the deeper levels. The tops inside Q_j contribute at most Σ_{i≥j}4^{−N}(|Q_i|/4)/(3λ) ≤ (1/9)4^{−N}|Q_j|/λ, so
v(Q_j) ≤ 4^{−N}|Q_0|/λ = |Q_j|/(u_{Q_j}ρ_{Q_j}); induction from the last level. *Packing:* one block contributes Σ_ju(Q_j)4^{−(N−j)} = (N+1)4^{−N}u(Q_0), and the tops of one level have total mass at most the mass of any cube containing them; so the sum is
≤ K(N+1)4^{−N} ≤ 1 for tops, and for Q_j one adds (N−j+1)4^{−(N−j)} ≤ 1. *Lower bound:* on the v-mass of a block the sum is ≥ (N+1)λ, so the block gives ≥ (8/9)(N+1)²4^{−N}u(Q_0). The tops of level k have total mass (1−4^{−N−1})^ku(R) ≥ (7/8)u(R)
for k ≤ K. Total ≥ (7/9)K(N+1)²4^{−N}u(R) ≥ (7/18)(N+1)u(R). ∎

(Exact values by recursion, `value_function.py carleson`: N = 5, 8, 11: packing constant 1.73, 1.74, 1.74; testing constant 6.42, 9.11, 11.77.) So a factor log(max ρ) is lost: this is the factor φ in the p-th power of Lerner's
bound for p = 2. For true weights the same phenomenon is in the literature since 15 December 2026: Wu (arXiv:2612.24322, Theorem 1.5) shows, with Reguera–Thiele weights, that for Li's ratio λ_Q(u) = ⟨u⟩_Q/‖u^{1/p}‖_{A,Q}^p, which satisfies the packing
condition for every A ∈ B_p, the logarithmic factor with exponent 1/p′ cannot be lowered.

**3.3 What the new proof uses in addition.** Lemma 4.1(a): |Q|A_Q(u) is superadditive, i.e. ρ is a supermartingale for the measure u dx. In Proposition A this fails: the children of Q_j satisfy Σu(Q′)ρ_{Q′} ≥ (3/4)4^ju(Q_j)ρ_{Q_j}. For Li's ratio on the
Reguera–Thiele weights it fails by a factor of order 3^k (computed in `examples_p2.py rt`). For A_Q(u) it is true for every Φ. The mechanism: a chain along which ρ falls from 2^N to 1 with constant averages really gives N times more than its packing sum (this is
why the pieces are not orthogonal), but each fall must be paid for by the decrease of ∫(1−ρ^{−(p−1)/2})u, and because of the supermartingale property the mass cannot return to the high values of ρ for free. Between the levels λ and 4λ of the partial sums every
fall is counted once, and ∫dλ/λ over a window of fixed length is finite. This is really the point where the factor is gained: for large N, Prop. 5.4 is
*false* for the family of Proposition A. Indeed Σe_Q ≤ u(R) holds there too (it only telescopes), and ∫_RL²v ≤ Σu(Q)/ρ_Q ≤ 2u(R), so the integrated right side of 5.4 is ≤ Cu(R), while the integrated left side is ≥ cNu(R). The step that breaks is Lemma 4.2(b), because e_Q < 0 on the chains.

**3.4 Consistency with the other side.** For X. Cen's weights (arXiv:2611.22097, Section 2) and p = 2 the first-power theorem gives ‖H‖² ≲ m²log m, and this order is attained by the Hilbert transform; so the first power cannot be improved, and the theorem passes a test in which nothing is wasted. For the point-mass type example (u on a Cantor set,
v maximal) the testing constant is Σ_j1/ρ_j up to a constant, so it is bounded exactly under the integrability condition. Treil and Volberg wrote (arXiv:1408.0385, end of Section 1) that they were "inclined to think that this [the square] is essential"; it is not.

## 4. Theorem 3 and the known counterexamples of Muckenhoupt–Wheeden type

- *What is false:* that boundedness of M(·v): L^{p′}(v) → L^{p′}(u) (in the present notation) implies T(·u): L^p(u) → L^{p,∞}(v) (Cruz-Uribe–Reznikov–Volberg, Section 6, p = 2, from Reguera–Scurry). The hypothesis of Theorem 3 implies the boundedness of M(·v) (Pérez) and is strictly stronger.
- *Test on these weights (p = 2).* Reguera–Thiele weights in the form of Wu, Section 3: w = Σr^{j+1}1_{P_K}, δ = 3^{−k}, |Hw| ≥ (k/3)w on a third of each platform P_K; u = w, v = 1/w on the platforms. (i) sup_Iu_I‖v‖_{L^∞(I)} ≤ 9 for every k: let j be the smallest generation of a
  platform P_K meeting I, so ‖v‖_{L^∞(I)} = r^{−(j+1)}. If |I| < δ^{j+1}/4 = |P_K|/4, no other part of the support meets I (Wu, (3.9)), and u_I ≤ r^{j+1}. If |I| ≥ δ^{j+1}/4 ≥ δ^{j+2}, let m be the least integer with δ^m ≤ |I|, m ≤ j+2; I is covered by at most 3|I|/δ^m triadic intervals of length δ^m, each of mass ≤ r^mδ^m (Wu, (3.8)), so u_I ≤ 3r^{j+2}.
  So K_2 ≤ C(Φ_2) for every Φ_2, and Theorem 3 predicts a weak type bound for H(·u) that is uniform in k.
  This is compatible with ∫|H(u)|²v ≥ ck²u(R): the strong norm comes from ~3^k generations, each with a share 3^{−k} of the mass, and λ²v{|H(u)| > λ} feels essentially one of them. (ii) K_1 ≥ c3^k (take I = P_K ∪ (adjacent canonical interval); table in Section 7), much larger than k²: no conflict with Theorem 1.
  (iii) The weak type inequality that fails uniformly for these weights is the one for H(·v): L²(v) → L^{2,∞}(u); for it Theorem 3 needs K_1 < ∞.
- *One condition does not give the strong type:* u = 1_{[0,1)}, v(x) = x on [1,2^M): K_2 ≤ 1 even with ‖v‖_{L^∞(Q)}, weak constant 2, strong constant ≈ 1.5M (Section 7). So Theorem 3 cannot be improved to strong type, as it should be.
- *One-weight corollary, against known results:* u = (M_Φv)^{1−p′} has K_2 ≤ 1, so Theorem 3 gives ‖Tg‖^p_{L^{p,∞}(v)} ≤ C∫|g|^pM_Φv for Φ ∈ (I_{p′}). For doubling Φ even the strong type is known, under literally the same condition ∫^∞(t/Φ(t))^{p′−1}dt/t < ∞ (Pérez–Trujillo-González, Tohoku Math. J. 55 (2003), 109–129,
  Theorem 1.1). As p → 1 the condition (I_{p′}) excludes Φ(t) = t loglog t, so there is no conflict with the failure of ‖Tf‖_{L^{1,∞}(v)} ≤ C∫|f|M_Φv for Φ(t) = o(t loglog t) (Caldarelli–Lerner–Ombrosi).

## 5. Second check of the preprint (Y. Zhou)

**5.1 Citation and versions.** Yuekai Zhou, arXiv:2610.35949 [math.CA]. v1, 24 October 2026, *A Separated Bump Theorem in L²*: Theorems 2.5, 2.6 and Remark 7.2, no general Φ, no p ≠ 2. v2, 8 November 2026, *The Separated Orlicz Bump Theorem in L²*, 32 pp.: introduction,
Section 8 (all Φ; general p) and a disclosure of automated assistance added, minor corrections. No v3 on 21 December 2026. Unrefereed; no withdrawal or objection found; quoted by Cen (17 November) and Wu (15 December 2026).

**5.2 Table of the proof (v2; TeX read completely).**

| Item | Verdict | What was checked |
|---|---|---|
| Definitions (Section 2) | VALID WITH FIX | conditional Luxemburg norm: allow λ = ∞ on the set where v_n = 0 (otherwise the essential infimum may run over the empty set); irrelevant if v > 0 |
| Lemma 3.2 (Orlicz ⇒ entropy bump) | VALID (cited) | = Lemma 3.3 of Treil–Volberg, Adv. Math. 301 (2016), same hypotheses; proof read (convex minorant of Ψ(e^{−t}), Jensen) |
| u_n^M ≤ ‖u‖_{L log L}^{𝓕_n}; min{α_1,α_2} | VALID | ∫_0^1min(1,x/s)ds = x log(e/x); 1/(tα) ≤ 1/(tα_1)+1/(tα_2) |
| ψ, C_ψ = 2α(1)C_α, t²ψ(t) increasing | VALID | recomputed; also numerically (`check_zhou.py`), including a staircase α |
| Lemma 3.5, d(s,r) ≥ sψ(s)/48 | VALID | r > √2 s > 4s/3, then ∫_s^{4s/3}(9/16−1/2)ψ(s); r = ∞ by the limit rψ(r) → 0 |
| Supermartingale, defects e_n, Corollary 3.7 | VALID WITH FIX | on {τ = ∞} the term G(ρ_τ) is not defined; replace τ by τ∧N, use the concavity of G and E_μ(ρ_{τ∧N}|𝓕_σ) ≤ ρ_σ, let N → ∞ |
| Theorem 4.1, Lemma 4.2 (embedding) | VALID | Bellman function x²m(y) of Treil–Volberg, Lemma 4.3, re-derived: x²r/(r+y) is convex, −∂_y ≥ 1/(4r) for y ≤ r, constant 4C_φ |
| Lemma 5.1 (testing on a general filtration, p = 2) | VALID | stated as "if and only if"; only the sufficiency is proved and used; principal sets; 128S_u², 8√2S_u, 64S_u recomputed |
| Lemma 6.2, Corollary 6.3, Lemma 6.4 | VALID | Corollary 6.3 is stated without proof: E_τ(v1_{σ_k<∞}) = E_τ(v_{σ_k}1_{σ_k<∞}) ≤ d2^{−(k−1)}P_τ(σ_1<∞) ≤ 2^{−(k−1)}(d/a)u_τ |
| Lemma 6.5 (good λ), Prop. 7.1 | VALID | {γ_m < ∞} ⊂ {γ_m < τ}; ρ_{γ_{m+1}} < 2^{−1/2}ρ_{γ_m}; Σt_m ≤ λ; blocks inside {λ < s_n ≤ 4λ} |
| Theorem 5.2 from Prop. 7.1 | VALID | stopping u_k > 4u_{τ_j} or Σa_i > 4K; ½-sparse by Doob and Carleson |
| Theorems 2.5, 2.6 | VALID, proof complete | |
| Remark 7.2 (all CZOs) | VALID | Lerner, J. Anal. Math. 121 (2013), Theorem 1.1 (Hölder kernels, X = L²(v), v > 0). Missing sentence: a finite sparse family in R^d splits into families in finitely many maximal cubes, each a probability space |
| Prop. 8.1, 8.2 | VALID | Φ(t²) is an N-function because Φ(1) = 1; ∫_1^∞Φ^{−1}(s)s^{−2}ds = 1+∫_1^∞dt/Φ |
| Section 8, all Φ, p = 2 | Props. 8.1, 8.2 proved; the rest an outline: **correct, short to complete, not written out** | see 5.3 |
| Section 8, 1 < p < ∞ | outline: **correct, not a complete proof** | see 5.3 |

**5.3 What is missing in Section 8, and is supplied by `constructor_A.md`.** Zhou gives in full Props. 8.1 and 8.2 (p = 2), and then the potential G, the stopping rule and the thresholds; he announces that he will "outline the remaining changes, which require no new proof ideas". This is true: I went through his Sections 3, 6, 7 with these data and met no obstacle.
*For p = 2* Lemma 3.5 applies to ψ = G′ = t^{−3/2}/2 (its proof uses only that ψ decreases and t²ψ(t) increases), Lemma 6.4 with q = 2/ρ_{γ_m}, and Corollary 3.7, Lemma 6.5, Prop. 7.1 are repeated with ρ^Φ; also the supermartingale property of ρ^Φ is stated without proof (one line). So for p = 2 about one page of routine work is left to the reader.
*For 1 < p < ∞* more is missing: the maximal and packing estimates with exponent p (constructor: Lemmas 3.1, 3.2, 6.1) are not even stated; the gain for p > 3 needs a separate computation (t²G′(t) is then no longer increasing; constructor: Lemma 6.2); the weak and good-λ estimates with p-th powers (Lemma 6.3, Prop. 6.4); "the L^p Sawyer-type testing lemma" (Lemma 7.1;
in his setting the proof of Lemma 5.1 works with A_n = {u_n(E_n^uf)^p ≥ v_n(E_n^vg)^{p′}}). So the general statement is *claimed* in v2 (abstract and running text of Section 8), not as a numbered theorem; its complete proof is in `constructor_A.md`. A weak type statement does not occur in the paper.

**5.4 The general case is not a formality.** If Φ_0 ≤ Φ is a doubling Young function with ∫^∞dt/Φ_0 < ∞ and Φ_0(t)/(t log t) increasing, Theorem 2.5 for Φ_0 gives the theorem for Φ. Such a Φ_0 need not exist. Let x_j = e^{j²} and Φ(t) = ∫_0^tφ(log⁺s)ds with φ nondecreasing, φ = j²x_j on
[x_{j−1}+j⁴,x_j], and log φ linear between these intervals (j ≥ 3). Φ is convex and doubling, Φ(t) ≤ tφ(log t), and Φ(t) ≥ ctφ(log t) if log t ∈ [x_{j−1}+j⁴+1,x_j]. So ∫^∞dt/Φ ≤ CΣ_j[(x_j−x_{j−1})/(j²x_j)+(j⁴+1)/((j−1)²x_{j−1})] < ∞. But if Φ_0 ≤ Φ and θ_0(x) = Φ_0(e^x)/(xe^x) is nondecreasing for
x ≥ x_*, then θ_0(x) ≤ θ_0(x_j) ≤ φ(x_j)/x_j = j² for x ≤ x_j, and ∫^∞dt/Φ_0 = ∫^∞dx/(xθ_0(x)) ≥ Σ_jj^{−2}log(x_j/x_{j−1}) = Σ_j(2j−1)/j² = ∞. Moreover ρ(t) = Φ(t)/t satisfies tρ′(t)log ρ(t)/ρ(t) = O(1/j) → 0, the sufficient condition for a "regular bump" quoted in the source (Remark 1). So neither
N020 nor N021 follows from the completely proved part of the preprint; the direct Orlicz argument is needed.

## 6. Match with the sheets (question 5)

**N020**, verbatim: "suppose (5) holds for all intervals (cubes), and suppose Φ satisfies integrability condition (4), then any Calderón–Zygmund operator is bounded from L²(u) into L²(v) in the sense (1)". (Source opened: u, v positive a.e.; (1) is ‖T(fu)‖_{L²(v)} ≤ C‖f‖_{L²(u)}, f ∈ C_0^∞; (4) is "Φ is convex increasing function such that ∫_1^∞dt/Φ(t) < ∞".)
Theorem 1 with Φ_1 = Φ_2 = Φ is exactly this: all Φ, all standard (Hölder, even Dini) kernels, all dimensions, C independent of f. **Completely answered: yes.** The source works with p = 2 only; Theorem 2 is the extension mentioned in the sheet.
**N021**, verbatim: "This is the restriction one would wish to get rid of. Or to prove that it is actually needed." The conclusion of Theorem 3.1 (and of Theorem 3.2, by Theorem 3 with p = 2) of the source holds for every Φ with (4). **Completely answered: the restriction can be removed**, together with Φ_0, ε and the regularity. About the *method*: the Bellman function that would do
this inside the scheme of the source does not exist (N022, this project); no contradiction, because the present proof uses the maximum of the averages along a branch and the numbers ρ_Q, which are not functions of (u,v,L,A).
**Not covered (must be said on the sheet):** Conjectures 1 and 2 of Cruz-Uribe–Reznikov–Volberg bump u^{1/p′} by an arbitrary Young function A with complementary function in B_p. If A(t^{1/p′}) is equivalent to a convex function near infinity (all log and loglog bumps), this is Theorem 2. For other A (possible, since only A(t)/t is
monotone) superadditivity fails and the question is open as far as I know. The first check says that the L^p version *is* that conjecture; this is slightly too strong.

## 7. Numerical tests (my own code in `code_audit_A/`; evidence only, no part of a proof)

1. **All steps of Sections 4–6** (`check_lemmas.py`, `tree_lib.py`). Random ½-sparse trees with 11–17 generations; p = 1.3, 2, 3.5; Φ: t(1+log⁺t)^β with β just inside (I_p) and loglog type for p = 2, e^t−1 (not doubling), 4(t−½)₊² (vanishes near 0), a convex staircase (not doubling, Φ/(t log t) not monotone). v is the *worst* admissible weight: maximising ∫H^pv, or v(E_λ) for each
   λ, under (4.1) is a linear programme with nested constraints, solved exactly by the greedy algorithm. The cubes of 𝒫_λ, 𝒞(Z), 𝒩(Z), 𝒯(Z) are built explicitly and every claim of Lemmas 4.1–4.3, 6.1–6.3 and Prop. 6.4 is asserted: no violation (120 trees, 250 nonempty sets E_λ, up to 11 nested principal cubes). Largest ratios to the proved bounds: weak estimate 0.022,
   Lemma 6.2 0.20, Prop. 6.4 with C_4 replaced by 1: 0.007; largest testing constant ∫H^pv/u(R): 1.1 (p = 1.3, 2) and 7.6 (p = 3.5).
2. **The core inequality as an optimal control problem** (`value_function.py`, p = 2). For ALL ½-sparse trees, sup of ∫H²v−κΣ_Su(Q)/ρ_Q per unit of u(R) under u_Qv_Q ≤ 1/ρ_Q, by value iteration in the state (ρ, (partial sum)/u_Q, u_Qv_Q); the number of steps is the depth of S; every printed value is attained by a tree (tangent lines, no interpolation in favour of the adversary).
   *With superadditivity* of u(Q)ρ_Q: κ = 4, ρ ≤ 4: converges exponentially to −1.333, 1.490, 4.678 (ρ = 1, 2, 4); κ = 4, ρ ≤ 8: increment 0.043 at depth 60 and falling; κ = 8, ρ ≤ 8 and ρ ≤ 32: converged at depth 20; κ = 6, ρ ≤ 64: increments at depth 40 between 0 (ρ = 1, value −4.000) and 0.036, falling. *Without it:* κ = 4, ρ ≤ 8: the value grows by 0.336 per generation in every state, ρ = 1 included, without end; κ = 4, ρ ≤ 16: by 0.352; κ = 6, ρ ≤ 64: by 0.11 to 0.13 (depth 12).
   So the bounded constant is due to superadditivity, exactly as in Section 3. (κ > 3 is necessary: for ρ ≡ 1 the best ratio of ∫H²v to the packing sum is 3.)
3. **True Orlicz norms, adversarial search** (`chain_opt.py`, p = 2). Chains of M cubes with free averages, sizes and heights of the lost mass, v optimal; maximum of ∫H²v/u(R) over all parameters for M = 3, 6, 12, 24: Φ = t(1+log⁺t)²: 6.5, 10.7, 14.2, 16.3; exponent 1.5: 6.6, 11.0, 15.8, 18.7; Φ = e^t−1: 6.8, 11.4, 15.5, 16.6. The maxima saturate together with the packing sum (ratio 2.4 to 3.9).
4. **Cantor sets** (`examples_p2.py cantor`), Φ = t log t(loglog t)^{1+ε}, v maximal, depth 10 … 10⁵: ε = 1: 8.3, 9.4, 9.7, 9.8, 9.9; ε = 0.1: 9.4, 12.5, 13.9, 14.8, 15.5; ε = 0 (outside the theorem): 9.6, 13.0, 14.7, 15.8, 16.8, unbounded like log log(depth). The ratio to Σu(Q)/ρ_Q is 3.
5. **Reguera–Thiele / Wu weights** (`examples_p2.py rt`), p = 2, k = 3 … 12. Needed by Theorem 1: K_1+K_2 ≥ ck² (k²/27 = 0.33 … 5.3). Computed on I = P_K ∪ K′: K_1 ≥ 8.6, 37, 149, …, 8.6·10⁵ (growth 3^k). Li's ratio on the same interval stays at 1.4 … 1.9, and Σu(Q′)λ_{Q′}/(u(I)λ_I) for its two halves grows from 1.5 to 1.6·10⁴: superadditivity fails.
6. **One condition only** (`examples_p2.py weak`): u = 1_{[0,1)}, v(x) = x: weak constant 1.65 … 2.00, strong constant 5.1, 12.5, 27.5, …, 477.5 for M = 5, 10, 20, …, 320.
7. **Lemma 7.1 and Prop. 7.2** (`check_norms.py`): exact norms on random trees, p = 2: norm/(B_1^{1/2}+B_2^{1/2}) ≤ 0.74 (proved: 32), norm² ≤ 2.8(K_1+K_2), weak constant (search over sets) ≤ 1.7B_2.
8. **The Hilbert transform itself** (`check_hilbert.py`, 512 cells, cascades, powers, a point mass; K_1, K_2 over intervals of all lengths): ‖H‖² ≤ 9.4(K_1+K_2) for all four Φ.
9. **Zhou's objects** (`check_zhou.py`): ψ, C_ψ = 2α(1)C_α, Lemma 3.5 (best constant ≥ 0.087 instead of 1/48), supermartingale property of u^M/u, embedding, testing constant ≤ 0.6C_ψ with the worst v; four functions α, one of them a staircase.

## 8. Wording I would accept

**N020.**
```latex
\textbf{Literature status:} SOLVED, positively. Theorem and method: Y.~Zhou \cite{Zh} (unrefereed preprint, 2026), who proves the case of doubling $\Phi$ with
$\Phi(t)/(t\log t)$ increasing and outlines the general case. Complete proof for every $\Phi$ with (4), following his outline: this project.
% Our progress
\emph{Theorem.} Let $1<p<\infty$ and let $\Phi_1,\Phi_2$ be Young functions with $\int^\infty(t/\Phi_1(t))^{p-1}\frac{dt}{t}<\infty$ and
$\int^\infty(t/\Phi_2(t))^{p'-1}\frac{dt}{t}<\infty$ (for $p=2$: $\int^\infty dt/\Phi_i(t)<\infty$). (i) If $\sup_Q\|u\|_{L^{\Phi_1}_Q}^{p-1}\langle v\rangle_Q<\infty$ and
$\sup_Q\langle u\rangle_Q^{p-1}\|v\|_{L^{\Phi_2}_Q}<\infty$, then $\|T(fu)\|_{L^p(v)}\le C\|f\|_{L^p(u)}$ for every Calder\'on--Zygmund operator $T$ (with a Dini-continuous kernel).
(ii) The second condition alone gives $\|T(fu)\|_{L^{p,\infty}(v)}\le C\|f\|_{L^p(u)}$. For $p=2$ and $\Phi_1=\Phi_2=\Phi$, (i) is the conjecture; no doubling or regularity of $\Phi$ is needed.
\emph{Credit.} Part (i) and its method (principal cubes, a concave potential of $\rho_Q=\|u\|_{L^\Phi_Q}/\langle u\rangle_Q$, a good-$\lambda$ inequality) are due to Zhou \cite{Zh}; the details for general $\Phi$ and $p$
and part (ii), which follows from the same estimate and a testing theorem of Lacey, Sawyer and Uriarte-Tuero, were written out in this project.
\emph{Not covered.} The version of \cite{CURV} with an arbitrary Young function $A$ applied to $u^{1/p'}$ is covered only when $A(t^{1/p'})$ is equivalent to a convex function for large $t$ (all log and loglog bumps are of this kind).
```
**N021.**
```latex
\textbf{Literature status:} SOLVED: the restriction can be removed. The conclusions of Theorems~3.1 and~3.2 of \cite{NRV} hold for every convex increasing $\Phi$ with
$\int_1^\infty dt/\Phi(t)<\infty$; $\Phi_0$, $\varepsilon$ and the regularity of $\Phi$ are not needed. Theorem and method: Y.~Zhou \cite{Zh} (unrefereed preprint, 2026; the general case is outlined there, and Theorem~3.1
of \cite{NRV} is not discussed); complete proof in this project, see N020. The proof uses no Bellman function: inside the method of \cite{NRV} the function $B$ with the properties (27), which would remove $\varepsilon$, does not exist (N022).
```
Bibliography: \[Zh\] Y. Zhou, *The Separated Orlicz Bump Theorem in L²*, arXiv:2610.35949v2 (2026), preprint. The label "verified" may be used only after the blind reconstruction. The text of Section 14 of `constructor_A.md` is acceptable with these changes; it does not overclaim otherwise.

## 9. Literature search and comparison with the first check

**Searches** (21 December 2026, 21:50–22:20 PT). arXiv, abstracts: "separated bump(s)" (5 hits), "entropy bump(s)" (6), "one-sided bump" (1), "bump conjecture" (7), "bump condition" with weights (21), "bump conditions" with two weight (17), "separated" with "bump" and Orlicz (2: Zhou, Kakaroumpas); all titles read. OpenAlex: works
citing Treil–Volberg (43), Cruz-Uribe–Reznikov–Volberg (43), Lerner 2022 (9), Rahm–Spencer (10), all titles read; the lists for Lacey 2016 and Lacey–Spencer were refused (rate limit). Web: 4 queries (general proof; weak type for one bump; counterexamples; one-weight case). Crossref for the bibliographic data. Opened in full text: the source, Zhou v1 and v2, Treil–Volberg,
Cruz-Uribe–Reznikov–Volberg, Lacey 2016, Lacey–Spencer, Lerner 2013, 2016 (also the journal version), 2022, Lacey–Sawyer–Uriarte-Tuero, Li, Kakaroumpas, Reguera–Scurry, Hoang–Moen, Cen, Wu.
**Result.** *Theorems 1, 2:* the only claim is Zhou's; nobody claims or uses a complete proof for all Φ (Cen: Section 8 "outlines a direct Orlicz argument"; Wu: "derived separated Orlicz bump estimates in L² from a separated entropy bound"). *Theorem 3:* known for log bumps (Cruz-Uribe–Pérez 1999; Cruz-Uribe–Reznikov–Volberg, Theorem 1.3), for loglog bumps with large
exponent (there, Theorem 1.5) and under the ε-condition (the source, Theorem 3.2); for all Φ ∈ (I_{p′}) I found no statement: new as far as I can tell, but a short corollary. *Proposition A* above: elementary; I did not find it in the literature, and I claim nothing for it.
**Comparison with the first check** (`catalog/recheck/sweep2_A.md`, blocks N020, N021; read after my verdict was saved). Same mathematical verdict and the same reading of the preprint; its complete proof for p = 2 is the proof of `constructor_A.md` in short form. Differences: (1) it proposes "SOLVED (preprint; proof checked and completed)"; I agree with the substance and ask that
the sheet says separately what is proved in the preprint and what is only outlined there; (2) it calls the L^p version "the separated bump conjecture of Cruz-Uribe–Reznikov–Volberg … for all Young functions with the natural integrability": too strong for functions A that are not of the form Φ(t^{p′}) up to equivalence (Section 6); (3) it says that Cen and Wu "use or quote it as a theorem":
true for the L² theorem, not for the general case; (4) the remark that Theorem 2.5 cannot be reduced to monotone Φ (Section 5.4) and the role of superadditivity (Section 3) are additions of this audit.
