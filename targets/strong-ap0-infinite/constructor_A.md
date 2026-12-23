Curated by Paata Ivanisvili

# N002: what the strong (A_{p,0}) condition is sufficient for when dim E is infinite

Problem: N002 (Nazarov–Treil 1996, §11.5.4, item 3). Role: constructor A, fourteenth pass.
Started 12:50 PT, 21 December 2026; target chosen 13:05 PT; report complete 13:36 PT, 21 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** The question of the source is "we do not know whether it is sufficient for anything
there" (there = dim E = ∞). The answer given here has a positive and a negative half, both with complete proofs.

* *Positive, dimension-free, every 1<p<∞.* The strong (A_{p,0}) condition is equivalent to an A_∞ property of all one-dimensional
  quotients of the norms ρ_t; it implies uniform scalar A_∞ for t ↦ ρ_t(x)^p, a reverse Hölder inequality and a self-improvement; the pair
  "strong (A_{p,0}) for ρ and strong (A_{q,0}) for ρ*" is equivalent to (A_{p,q}), with constants that do not see dim E (Theorem 1). It implies
  three estimates in L^p(W) with constants independent of dim E: a maximal inequality, the Carleson imbedding theorem for scalar Carleson
  sequences, and the control of sparse sums by a maximal function (Theorem 2).
* *Negative and sharp, p=2.* The theorem for which (A_{2,0}) was introduced in the source, the imbedding
  Σ_I |I| |⟨W⟩_I^{-1/2} c_I(φ)|² ≤ C ∫|W^{-1/2}φ|², fails in infinite dimensions, even under the full condition (A_{2,2}). The loss over N dyadic
  generations is determined: under strong (A_{2,0}) with constant C the worst constant is N^{β+o(1)} with β = (2/π) arccos(1/C) < 1 (Theorem 3);
  under (A_{2,2}) with constant Q it is of the exact order N^β, β = (2/π) arccos(Q^{-1/2}), and the same is true for Haar multipliers on L²(W)
  (Theorem 4). For arbitrary weights the trivial bound is N, and uniform scalar A_∞ does not improve it (Theorem 3(b)). The failure of the
  imbedding and of Haar multipliers holds for every 1<p<∞, with one and the same family of norms ρ_t on ℓ² (Theorem 4(d)).
* *Correction of the coordinator's hint.* Strong (A_{p,0}) is not equivalent to uniform scalar A_∞ (already for dim E = 2).
* *By-product.* For n×n matrix weights with bounded A_2 characteristic (all intervals) the norm of the Hilbert transform on L²(W) grows
  at least like a power n^β, where β>0 for every bound >1 of the characteristic and β → 1 as the bound grows (Theorem 5). Published lower
  bounds are logarithmic in n.
* *Second by-product.* For bases of Hilbert spaces whose partial sum projections have norm ≤ b, the unconditional constant of N vectors is at most
  C_b N^{1−ε}, ε=(2/π)arcsin(1/b), and this ε is sharp (Corollary A.1); the order of ε (1/b or 1/b²) was recorded as unclear in 2014.

*Not claimed:* upper bounds for p≠2 in Theorems 3 and 4, and p≠2 in Theorem 5; the exact order in the dimension n (only in the number N of generations); the exact order in
Theorem 3 (only the exponent: a factor 1+log N is not removed); a single operator weight for *all* intervals in Theorem 5 (a single dyadic one
is given in Theorem 4(c)).

**Choice of the target (triage, 13:05 PT).** N002 is a red sheet whose question ("sufficient for anything?") admits a definite answer with short complete proofs, and no paper was found that studies the strong (A_{p,0}) condition in infinite dimensions. Rejected: N026 (exact equality of two
constants, a five-variable Bellman function), N012, N013, N016, N019, N028 (no precise statement), N010, N021, N027 (research level, or covered by a recorded claim), N029, N033, N034 (what is left is about constants).

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1(i): strong (A_{p,0}) ⇔ the same inequality for all quotient distances dist(x,G;ρ_t) | [proved] |
| C2 | Theorem 1(ii): uniform scalar A_∞ for ρ_t(x)^p and for ρ*_t(y)^{-p} (first part known in substance: Volberg 1997) | [proved] |
| C3 | Theorem 1(iii): reverse Hölder; ⟨ρ*⟩_{I,δ} ≤ C⟨ρ⟩*_{I,p} for some δ>0; averaging operators L^q → L^δ | [proved] |
| C4 | Theorem 1(iv): (A_{p,q}) ⇔ both strong conditions, constants independent of dim E | [proved] |
| C5 | Theorem 1(v),(vi): strong ⇔ scalar A_∞ + (A_{0,0}); scalar A_∞ does not imply strong, dim E = 2 | [proved] |
| C6 | Theorem 2: maximal inequality ⇔ scalar Carleson imbedding ⇔ its dual ⇔ reverse Hölder; sparse sums | [proved] |
| C7 | Theorem 3: under strong (A_{2,0}) with constant C the imbedding over N generations holds with constant N^{β+o(1)}, β=(2/π)arccos(1/C); the exponent is exact; no saving under uniform scalar A_∞ | [proved] |
| C8 | Proposition A: sharp growth N^{β(Q)} for Schauder decompositions of a Hilbert space; Corollary A.1 | [proved] |
| C9 | Theorem 4: exact order N^{β(Q)} under (A_{2,2}^{dy}) for the imbedding and for Haar multipliers (p=2); one operator weight on ℓ²; lower bounds for every p | [proved] |
| C10 | Theorem 5: all intervals; Hilbert transform; power growth in the dimension | [proved] |
| C11 | Numerical checks of W_N, of its A_2 constant, of K_N(W_N)=‖G‖/g_0, of (9.2) and the lacunary version, of the examples, of (7.1), of the lifting in Section 7 and of the extremal values in Proposition A (`code_A/`) | [numerical] |

## 2. Setting and statements

**Weights.** E is a separable real or complex Hilbert space, 1 ≤ dim E ≤ ∞, |·| its norm, 1<p<∞, 1/p+1/q=1. An operator weight is a strongly
measurable W: ℝ → B(E) (or on an interval) such that W(t) is positive and boundedly invertible for a.e. t and ∫_I |W(t)^{1/p}x|^p dt < ∞ for all
x ∈ E and bounded I. Put ρ_t(x)=|W(t)^{1/p}x|, ρ*_t(y)=|W(t)^{-1/p}y| (the dual norm), and for a bounded interval I and s>0
⟨ρ⟩_{I,s}(x) = (|I|^{-1}∫_I ρ_t(x)^s dt)^{1/s}, ⟨ρ⟩_{I,0}(x) = exp(|I|^{-1}∫_I log ρ_t(x) dt), ⟨u⟩_I = |I|^{-1}∫_I u.

*⟨ρ⟩_{I,p} is a norm on E equivalent to |·|.* The map x ↦ W^{1/p}(·)x from E to L^p(I;E) is linear and closed (pass to an a.e. convergent
subsequence), hence bounded. Conversely ρ_t(x) ≥ m(t)|x| with m(t)=‖W(t)^{-1/p}‖^{-1}>0 a.e., so ⟨ρ⟩_{I,p}(x) ≥ ⟨m^p⟩_I^{1/p}|x|. Its dual norm
is ⟨ρ⟩*_{I,p}(y)=sup{|(x,y)|: ⟨ρ⟩_{I,p}(x) ≤ 1}. For p=2: ⟨ρ⟩_{I,2}(x)=|⟨W⟩_I^{1/2}x|, ⟨ρ⟩*_{I,2}(y)=|⟨W⟩_I^{-1/2}y|, where ⟨W⟩_I is
defined by (⟨W⟩_I x,x)=⟨(W x,x)⟩_I. The integral of log ρ*_t(y), y≠0, is well defined in (−∞,∞], because |y|² ≤ ρ_t(y)ρ*_t(y) gives
log^-ρ*_t(y) ≤ ρ_t(y)/|y|². The functions W^{±1/p} are strongly measurable (on the sets where ‖W‖,‖W^{-1}‖ ≤ k approximate the power uniformly by
polynomials). "For all g" means: for all strongly measurable E-valued g for which the right side is finite.

*Textbook facts used without proof:* closed graph theorem; Hahn–Banach theorem; Lebesgue's differentiation theorem; Jensen, Hölder, Minkowski, Chebyshev inequalities; Hoeffding's inequality P(|Σε_kx_k|>u) ≤ 2exp(−u²/(2Σx_k²)) for independent
signs ε_k; the Kahane–Khinchin inequality (E|Σε_kv_k|^r)^{1/r} ≤ κ_r(E|Σε_kv_k|²)^{1/2} for vectors v_k of a Hilbert space, κ_r depending only on r, κ_r=1 for r ≤ 2; boundedness of the dyadic and the Hardy–Littlewood maximal operator on L^s, s>1; Douglas' lemma (AA* ≤ BB* implies A=BV, ‖V‖ ≤ 1; Proc. Amer. Math. Soc. 17 (1966), Theorem 1); Schur's product theorem (the entrywise product of positive semidefinite matrices is positive
semidefinite); the Poisson formula and the Schwarz–Pick inequality in the disc.

**The conditions.** 𝓘 is either the family of all bounded intervals or the family of dyadic intervals (of ℝ or of [0,1)).
* *Strong (A_{p,0}) with constant C:* ⟨ρ*⟩_{I,0}(y) ≤ C⟨ρ⟩*_{I,p}(y) for all y ∈ E, I ∈ 𝓘. (S)
* *(A_{p,q}) with constant C:* ⟨ρ*⟩_{I,q}(y) ≤ C⟨ρ⟩*_{I,p}(y) for all y, I. For p=2 this is ‖⟨W⟩_I^{1/2}⟨W^{-1}⟩_I^{1/2}‖² ≤ Q=C², i.e.
  ⟨W^{-1}⟩_I ≤ Q⟨W⟩_I^{-1}; the number Q is the A_2 constant.
* *Uniform scalar A_∞ with constant Q:* ⟨ρ_t(x)^p⟩_I ≤ Q exp⟨log ρ_t(x)^p⟩_I for all x, I.
* *Strong (A_{q,0}) for ρ*:* ⟨ρ⟩_{I,0}(x) ≤ C⟨ρ*⟩*_{I,q}(x) for all x, I (it presupposes ∫_I ρ*_t(y)^q dt<∞).

For a norm ν and a closed subspace G put dist(x,G;ν)=inf_{z∈G} ν(x−z).

**Theorem 1 (what the condition says).** Let 1<p<∞. All constants below depend only on p and the constants in the hypotheses, not on dim E.
(i) For a fixed interval I, (S) holds for all y with constant C if and only if for every closed subspace G ⊂ E and every x ∈ E
 dist(x,G;⟨ρ⟩_{I,p}) ≤ C exp⟨log dist(x,G;ρ_t)⟩_I.
(ii) If (S) holds for all I ∈ 𝓘 with constant C, then for all x, G and all y≠0 the scalar functions u = dist(x,G;ρ_t)^p, in particular
 u=ρ_t(x)^p (G={0}) and u=ρ*_t(y)^{-p} (G=y^⊥), satisfy ⟨u⟩_I ≤ C^p exp⟨log u⟩_I for all I ∈ 𝓘.
(iii) If (S) holds for all I ∈ 𝓘 with constant C, there are s>0, δ>0, C_1, depending only on C and p, such that for all I ∈ 𝓘, x, y ∈ E
 (RH) ⟨ρ⟩_{I,p(1+s)}(x) ≤ C_1⟨ρ⟩_{I,p}(x),  (SI) ⟨ρ*⟩_{I,δ}(y) ≤ C_1⟨ρ⟩*_{I,p}(y).
 Conversely (SI) for one δ>0 implies (S) with constant C_1. Moreover (SI) is equivalent to the uniform boundedness of averaging
 operators from L^q to L^δ: ⟨ρ*_t(⟨g⟩_I)^δ⟩_I^{1/δ} ≤ C_1⟨ρ*_t(g(t))^q⟩_I^{1/q} for all g.
(iv) (A_{p,q}) with constant C implies strong (A_{p,0}) for ρ and strong (A_{q,0}) for ρ*, both with constant C. If strong (A_{p,0}) holds for ρ with
 constant C_a and strong (A_{q,0}) for ρ* with constant C_b, then (A_{p,q}) holds with constant C_aC_b.
(v) (S) is equivalent to the conjunction of uniform scalar A_∞ and the condition (A_{0,0}): ⟨ρ*⟩_{I,0}(y) ≤ C sup_x |(x,y)|/⟨ρ⟩_{I,0}(x).
(vi) Uniform scalar A_∞ does not imply (S): for E=ℝ² and n(t)=(cos t, sin t) the weights W_δ(t)=δ²n(t)⊗n(t)+n(t)^⊥⊗n(t)^⊥, 0<δ≤1, p=2, satisfy
 uniform scalar A_∞ for all intervals with one absolute constant, while the constant in (S) is at least 1/(2√2 δ).

**Theorem 2 (estimates in L^p(W) without the dimension).** Let 1<p<∞ and 𝓓 the dyadic intervals of ℝ. A sequence β=(β_I)_{I∈𝓓}, β_I≥0, is
called Carleson if Σ_{J⊂I}β_J ≤ |I| for all I ∈ 𝓓. The following are equivalent, with constants depending only on each other and on p:
(a) (RH) holds for some s>0, C_1 and all I ∈ 𝓓;
(b) ‖sup_{I∋t}⟨ρ⟩*_{I,p}(⟨g⟩_I)‖_{L^q(ℝ,dt)} ≤ C_2 (∫ρ*_t(g(t))^q dt)^{1/q} for all g;
(c) Σ_I β_I [⟨ρ⟩*_{I,p}(⟨g⟩_I)]^q ≤ C_3^q ∫ρ*_t(g(t))^q dt for all g and all Carleson sequences β;
(d) ‖Σ_I β_I|I|^{-1}χ_I x_I‖_{L^p(W)} ≤ C_3 (Σ_I β_I⟨ρ⟩_{I,p}(x_I)^p)^{1/p} for all finite families x_I ∈ E and all Carleson sequences β.
All of them hold under strong (A_{p,0}), in every dimension, with constants depending only on p and the constant in (S). Under strong
(A_{p,0}) one has in addition
(e) if 𝒮 ⊂ 𝓓 is sparse (there are pairwise disjoint E_I ⊂ I, I∈𝒮, with |E_I| ≥ |I|/2), then for all finite families x_I ∈ E
 ‖Σ_{I∈𝒮}χ_I x_I‖_{L^p(W)} ≤ C_4 ‖sup_{I∈𝒮, I∋t} ρ_t(x_I)‖_{L^p(dt)}.

For p=2, (c) reads Σβ_I|⟨W⟩_I^{-1/2}⟨g⟩_I|² ≤ C∫|W^{-1/2}g|². With x_I=⟨f⟩_I, (e) is a Coifman–Fefferman type inequality for sparse operators.

**The imbedding theorem of the source.** From now on p=2, 𝓓 = dyadic subintervals of [0,1), 𝓓_k = those of length 2^{-k}, gen(I)=log_2(1/|I|) is the
generation, h_I=|I|^{-1/2}(χ_{I_+}−χ_{I_-}) (I_± the right and left half), c_I(φ)=(⟨φ⟩_{I_+}−⟨φ⟩_{I_-})/2, so that |I|^{1/2}c_I(φ)=(φ,h_I). In
finite dimensions Nazarov and Treil prove: (A_{2,0}) implies Σ_{I}|I||⟨W⟩_I^{-1/2}c_I(φ)|² ≤ C∫|W^{-1/2}φ|², C depending on dim E and on the
(A_{2,0}) constant. Let K_N(W) be the best K in
 (Imb_N) Σ_{gen(I)<N}|I||⟨W⟩_I^{-1/2}c_I(φ)|² ≤ K∫_0^1|W^{-1/2}φ|² dt for all φ,
equivalently (Lemma 3 below) the best K in ∫(Wf,f) ≤ KΣ_{gen(I)<N}(⟨W⟩_I f_I,f_I) for all f=Σ_{gen(I)<N}f_I h_I, f_I ∈ E. For *every* operator
weight K_N(W) ≤ N, and N is attained in the limit for scalar weights (Remark 6.1).

**Theorem 3 (strong (A_{2,0}) alone: the exact exponent).** For Q ≥ 1 put β(Q)=(2/π)arccos(Q^{-1/2})∈[0,1).
(a) Let C ≥ 1. For every ε>0 there is C_5=C_5(C,ε) such that K_N(W) ≤ C_5N^{β(C²)+ε} for all N ≥ 1 and all operator weights W on [0,1), dim E
arbitrary, that satisfy the strong (A_{2,0}) condition with constant C on 𝓓. If C>1, then also K_N(W) ≤ C_6(C)(1+log N)N^{β(C²)}. The exponent
β(C²)=(2/π)arccos(1/C) is best possible for every C>1, even if W and W^{-1} both satisfy the condition with constant C (Theorem 4(b)). Consequently,
for every γ'>β(C²),
 Σ_{I∈𝓓}(1+gen(I))^{-γ'}|I||⟨W⟩_I^{-1/2}c_I(φ)|² ≤ C_7(C,γ')∫_0^1|W^{-1/2}φ|² dt.
(b) Uniform scalar A_∞ gives no saving: W_N(t)=Id+r(t)⊗r(t) on ℝ^N, r=(r_0,…,r_{N-1}) the Rademacher functions, satisfies uniform scalar A_∞ on 𝓓
with constant 18 for all N, but K_N(W_N) ≥ (N+1)/2; its constant in (S) is at least √(N+1)/2.

**Proposition A (Schauder decompositions of a Hilbert space).** Let 𝓗 be a Hilbert space, 𝓗=𝓚_0∔…∔𝓚_{N-1} a direct sum of closed subspaces, P_m
(1≤m≤N−1) the projection onto 𝓚_0∔…∔𝓚_{m-1} along 𝓚_m∔…∔𝓚_{N-1}, and suppose ‖P_m‖² ≤ Q for all m, Q>1. Let
 β=β(Q)=(2/π)arccos(Q^{-1/2}) ∈ (0,1), ρ=(1−1/Q)^{1/2}=sin(πβ/2).
Then ‖Σx_k‖² ≤ C_Q N^{β}Σ‖x_k‖² for all x_k ∈ 𝓚_k, with C_Q=2e·2^β(1+ρ)/(1−ρ). The exponent β(Q) is best possible for every Q>1.

**Theorem 4 (the exact order under (A_{2,2})).** Let Q>1 and β=β(Q) as above.
(a) If W is an operator weight on [0,1), dim E ≤ ∞, with (A_{2,2}) on 𝓓 with A_2 constant ≤ Q, then K_N(W) ≤ C_Q N^β for all N, and every Haar
multiplier T_σf=Σσ_I(f,h_I)h_I with |σ_I| ≤ 1 and σ_I=0 for gen(I) ≥ N satisfies ‖T_σ‖_{L²(W)→L²(W)} ≤ Q^{1/2}C_Q N^β.
(b) For every N ≥ 2 there is a real N×N matrix weight W_N, constant on the intervals of 𝓓_N, with A_2 constant ≤ Q on 𝓓 (hence with both strong
constants ≤ Q^{1/2}) such that K_N(W_N) ≥ (2/π²)N^β and ‖T_σ‖_{L²(W_N)→L²(W_N)} ≥ N^β/π for σ_I=(−1)^{gen(I)} (gen(I)<N).
(c) There is one operator weight W on E=ℓ², bounded and boundedly invertible for every t, with A_2 constant ≤ Q on 𝓓, such that
K_N(W) ≥ cN^β for all N ≥ 4, c=c(β)>0, and the multiplier σ_I=(−1)^{gen(I)} is unbounded on L²(W). In particular the imbedding theorem of the source fails for W, although W
and W^{-1} satisfy the strong (A_{2,0}) condition.
(d) (every 1<p<∞) Let ρ_t(x)=|W(t)^{1/2}x| with W from (b) or (c); in the exponent p this is the family of norms of the operator weight W^{p/2}. It satisfies (A_{p,q}) on 𝓓 with constant ≤ κ_pκ_qQ^{1/2} (κ_r the Kahane–Khinchin constant), hence strong (A_{p,0}) for ρ and
strong (A_{q,0}) for ρ*. The multiplier σ_I=(−1)^{gen(I)} has norm ≥ N^β/π on L^p(W_N^{p/2}) and is unbounded on L^p(W^{p/2}), W from (c). The imbedding (Volberg 1997, Theorem 3.2, for dim E<∞; for p=2 it is the one of the source)
 ‖(Σ_{I∋t}|I|^{-1}[⟨ρ⟩*_{I,p}((g,h_I))]²)^{1/2}‖_{L^q(dt)} ≤ K(∫ρ*_t(g(t))^q dt)^{1/q}
requires K ≥ (√2/π)N^{β/2} for W_N, and fails for W from (c).

**Theorem 5 (all intervals; Hilbert transform; dimension).** Let β∈(0,1), ρ=sin(πβ/2), ε∈(0,1). For every n ≥ 2 there is an n×n matrix weight W on ℝ,
bounded with bounded inverse, with sup over *all* intervals ‖⟨W⟩_I^{1/2}⟨W^{-1}⟩_I^{1/2}‖² ≤ (1+ε)²(1+ρ)/(1−ρ), such that the Hilbert transform satisfies
‖H‖_{L²(W)→L²(W)} ≥ n^β/π, and the constant in the imbedding theorem of the source for W is at least n^β/(4π²).

## 3. Scalar lemmas

"Weight" means a.e. positive locally integrable function; J is a fixed dyadic interval (or any interval, with 𝓓(J) its dyadic subintervals),
v(A)=∫_A v.

**Lemma 1.** Let v be a weight on J.
(1) If ⟨v⟩_I ≤ Q exp⟨log v⟩_I for all I∈𝓓(J), then there are s>0, C depending only on Q with ⟨v^{1+s}⟩_I^{1/(1+s)} ≤ C⟨v⟩_I for all I∈𝓓(J).
(2) The same conclusion, with s, C depending only on τ, holds if |A| ≤ τ|I| implies v(A) ≤ v(I)/2 for all I∈𝓓(J) and measurable A ⊂ I.
(3) The conclusion of (1) implies v(A) ≤ C(|A|/|I|)^{s/(1+s)}v(I) for measurable A ⊂ I ∈ 𝓓(J).
(4) Under the hypothesis of (1): v(A) ≥ c v(I) whenever A ⊂ I, |A| ≥ |I|/2, with c=c(Q)>0; and there are δ>0, C depending only on Q with
⟨v⟩_I⟨v^{-δ}⟩_I^{1/δ} ≤ C for all I∈𝓓(J).

*Proof.* (0) *A preliminary bound under the hypothesis of (1).* Let u=v/⟨v⟩_I on I. Then ⟨log(1/u)⟩_I ≤ log Q and
log^+(1/u)=log(1/u)+log^+u ≤ log(1/u)+u, so ⟨log^+(1/u)⟩_I ≤ log Q+1. By Chebyshev's inequality
|{t∈I: v<e^{-M_0}⟨v⟩_I}| ≤ |I|/4 with M_0=4(1+log Q). (3.1)

(1),(2) Fix I∈𝓓(J); let a=8 in case (1), a=max(8,2/τ) in case (2). For k ≥ 0 let Ω_k be the union of the maximal I'∈𝓓(I) with ⟨v⟩_{I'}>a^k⟨v⟩_I. Then
Ω_{k+1}⊂Ω_k, I itself is not selected, and v ≤ a^k⟨v⟩_I a.e. on I∖Ω_k by Lebesgue's theorem. Let I' be a component of Ω_k. Its parent is contained in I
and not selected, so ⟨v⟩_{I'} ≤ 2a^k⟨v⟩_I. Every component of Ω_{k+1} in I' has average >a^{k+1}⟨v⟩_I, so
|Ω_{k+1}∩I'| ≤ v(I')/(a^{k+1}⟨v⟩_I) ≤ (2/a)|I'|. In case (2) this gives v(Ω_{k+1}∩I') ≤ v(I')/2. In case (1), |Ω_{k+1}∩I'| ≤ |I'|/4, and by (3.1) for I'
the set {t∈I': v ≥ e^{-M_0}⟨v⟩_{I'}} has measure ≥ 3|I'|/4; hence its part outside Ω_{k+1} has measure ≥ |I'|/2 and
v(I'∖Ω_{k+1}) ≥ e^{-M_0}v(I')/2. In both cases v(Ω_{k+1}∩I') ≤ ϑv(I') with ϑ=ϑ(Q or τ)<1. Summing, v(Ω_k) ≤ ϑ^k v(I). Also |Ω_k| ≤ a^{-k}|I| → 0.
Choose s>0 with a^s=ϑ^{-1/2}. Then
∫_I v^{1+s} ≤ ⟨v⟩_I^s v(I)+Σ_{k≥0}(a^{k+1}⟨v⟩_I)^s v(Ω_k) ≤ ⟨v⟩_I^s v(I)(1+a^sΣ_kϑ^{k/2}).
(3) Hölder: v(A) ≤ (∫_I v^{1+s})^{1/(1+s)}|A|^{s/(1+s)}.
(4) The first claim: by (3.1), |{t∈A: v ≥ e^{-M_0}⟨v⟩_I}| ≥ |I|/4, so v(A) ≥ e^{-M_0}v(I)/4. For the second, first let I',I'' be the
children of I∈𝓓(J). Then exp⟨log v⟩_I ≤ (⟨v⟩_{I'}⟨v⟩_{I''})^{1/2} ≤ (2⟨v⟩_I⟨v⟩_{I'})^{1/2}, so ⟨v⟩_I ≤ 2Q²⟨v⟩_{I'}. (3.2)
Fix I and let b∈(0,1) be defined by log(1/b)=2(log Q+1). Let I_i be the maximal I'∈𝓓(I) with ⟨v⟩_{I'}<b⟨v⟩_I, Ω=∪I_i, u=|I∖Ω|/|I|. By Jensen's
inequality on each I_i and on I∖Ω (if u>0; there v(I∖Ω)/|I∖Ω| ≤ ⟨v⟩_I/u),
log⟨v⟩_I−log Q ≤ ⟨log v⟩_I ≤ log⟨v⟩_I+(|Ω|/|I|)log b+u log(1/u), and u log(1/u) ≤ 1. Hence |Ω| ≤ |I|/2. On I∖Ω, v ≥ b⟨v⟩_I a.e.; by (3.2) applied to the
parent of I_i, ⟨v⟩_{I_i} ≥ κ⟨v⟩_I with κ=b/(2Q²)<b. Iterating inside each I_i we get sets I=Ω^{(0)}⊃Ω^{(1)}⊃…, |Ω^{(k)}| ≤ 2^{-k}|I|, such that v ≥ κ^{k+1}⟨v⟩_I a.e. on
Ω^{(k)}∖Ω^{(k+1)}. With δ given by κ^{-δ}=√2: ⟨v^{-δ}⟩_I ≤ Σ_k 2^{-k}2^{(k+1)/2}⟨v⟩_I^{-δ}=C⟨v⟩_I^{-δ}. ∎

**Lemma 2 (scalar square function).** Let v be a weight on J such that, for some τ>0, |A| ≤ τ|I| implies v(A) ≤ v(I)/16 for all I∈𝓓(J), A⊂I. Then there is C_3=C_3(τ)
with ∫_J|h|²v ≤ C_3Σ_{I∈𝓓(J)}|a_I|²⟨v⟩_I for all finite sums h=Σ_{I∈𝓓(J)}a_I h_I.

*Proof.* (Standard good-λ argument, given because no doubling is assumed.) Let h*(t)=sup_{I∈𝓓(J),I∋t}|⟨h⟩_I|, S_I²=Σ_{I⊂I'∈𝓓(J)}|a_{I'}|²/|I'|, S(t)=sup_{I∋t}S_I;
∫_J S²v=Σ|a_I|²⟨v⟩_I and |h| ≤ h* a.e. Let 0<ε≤1/2, 4ε² ≤ τ, λ>0. {h*>λ} is the union of the maximal I_i∈𝓓(J) with |⟨h⟩_{I_i}|>λ; I_i≠J since ⟨h⟩_J=0. Let
A_i={t∈I_i: h*(t)>2λ, S(t) ≤ ελ}, and suppose A_i≠∅. If I_i^ is the parent of I_i, |⟨h⟩_{I_i}| ≤ |⟨h⟩_{I_i^}|+|a_{I_i^}||I_i^|^{-1/2} ≤ λ+S(t) ≤ (1+ε)λ (t∈A_i). Put
g=Σ_{I∈𝓓(I_i),S_I≤ελ}a_I h_I. For each t the intervals I∋t with S_I ≤ ελ form an initial segment of the chain, so ∫_{I_i}|g|²=∫_{I_i}Σ_{I∋t,I⊂I_i,S_I≤ελ}|a_I|²/|I|dt ≤ ε²λ²|I_i|. If t∈A_i,
then S_I ≤ ελ for all I∋t, so ⟨g⟩_I=⟨h⟩_I−⟨h⟩_{I_i} for I∋t, I⊂I_i; an interval I∋t with |⟨h⟩_I|>2λ lies in I_i by maximality, so sup_{I∋t,I⊂I_i}|⟨g⟩_I| ≥ (1−ε)λ. By the weak type (2,2) bound for the
dyadic maximal function (constant 1), |A_i| ≤ ε²(1−ε)^{-2}|I_i| ≤ 4ε²|I_i| ≤ τ|I_i|, so v(A_i) ≤ v(I_i)/16. Summing over i, v{h*>2λ, S≤ελ} ≤ v{h*>λ}/16. Therefore
∫h*²v=∫_0^∞8λ v{h*>2λ}dλ ≤ 8∫_0^∞λ[v{h*>λ}/16+v{S>ελ}]dλ=¼∫h*²v+4ε^{-2}∫S²v. All integrals are finite (h* is bounded), so ∫h*²v ≤ (16/3)ε^{-2}∫S²v. ∎

By Lemma 1(1),(3) the hypothesis of Lemma 2 holds with τ=τ(Q) if ⟨v⟩_I ≤ Q exp⟨log v⟩_I for all I∈𝓓(J).

## 4. Proof of Theorem 1

(i) *⇒.* Let ν=⟨ρ⟩_{I,p}, d=dist(x,G;ν)>0 (otherwise nothing to prove). By the Hahn–Banach theorem for the equivalent norm ν there is y∈E with (z,y)=0 for z∈G, (x,y)=d and
ν*(y)=1. For z∈G: d=|(x−z,y)| ≤ ρ_t(x−z)ρ*_t(y); hence dist(x,G;ρ_t) ≥ d/ρ*_t(y) and exp⟨log dist(x,G;ρ_t)⟩_I ≥ d/⟨ρ*⟩_{I,0}(y) ≥ d/(Cν*(y))=d/C.
*⇐.* Let y≠0, G=y^⊥ and (x,y)=1. For every equivalent norm ν, dist(x,G;ν)=inf{ν(z):(z,y)=1}=1/ν*(y). So the inequality for this G reads
1/⟨ρ⟩*_{I,p}(y) ≤ C exp⟨log(1/ρ*_t(y))⟩_I, which is (S). (t ↦ dist(x,G;ρ_t) is measurable: infimum over a countable dense subset of G.)

(ii) For z∈G, dist(x,G;ρ_t) ≤ ρ_t(x−z), so ⟨dist(x,G;ρ_t)^p⟩_I^{1/p} ≤ inf_z⟨ρ⟩_{I,p}(x−z)=dist(x,G;⟨ρ⟩_{I,p}) ≤ C exp⟨log dist(x,G;ρ_t)⟩_I by (i). For G=y^⊥, (x,y)=1 the function is ρ*_t(y)^{-1}.

(iii) (RH): apply Lemma 1(1) to v=ρ_t(x)^p, Q=C^p (any I∈𝓘 with its dyadic subintervals, which belong to 𝓘). (SI): apply Lemma 1(4) to v=ρ*_t(y)^{-p}: ⟨v^{-δ_1}⟩_I^{1/δ_1} ≤ C'/⟨v⟩_I with δ_1,C' depending on C^p,
and ⟨v⟩_I ≥ exp⟨log v⟩_I=⟨ρ*⟩_{I,0}(y)^{-p} ≥ (C⟨ρ⟩*_{I,p}(y))^{-p}. With δ=pδ_1 this is ⟨ρ*⟩_{I,δ}(y)^p ≤ C'C^p⟨ρ⟩*_{I,p}(y)^p. Conversely ⟨ρ*⟩_{I,0} ≤ ⟨ρ*⟩_{I,δ} by Jensen.
Averaging operators: if ∫_Iρ*_t(g)^q<∞, then |⟨(x,g)⟩_I| ≤ ⟨ρ_t(x)ρ*_t(g(t))⟩_I ≤ ⟨ρ⟩_{I,p}(x)⟨ρ*_t(g)^q⟩_I^{1/q}, so there is a vector ⟨g⟩_I∈E with (x,⟨g⟩_I)=⟨(x,g)⟩_I for all x (this is the
definition of ⟨g⟩_I used throughout) and
 ⟨ρ⟩*_{I,p}(⟨g⟩_I) ≤ ⟨ρ*_t(g(t))^q⟩_I^{1/q}. (4.1)
So (SI) implies the averaging bound. Conversely, for every y there is g with ⟨g⟩_I=y and equality in (4.1): x ↦ (constant function x) is an isometry of (E,⟨ρ⟩_{I,p}) into L^p(I,dt/|I|;ρ), F ↦ W^{1/p}F maps this space
isometrically onto L^p(I;E), whose dual is L^q(I;E), and the functional (·,y) on constants extends with the same norm. So the averaging bound implies (SI).

(iv) If (A_{p,q}) holds: ⟨ρ*⟩_{I,0} ≤ ⟨ρ*⟩_{I,q} ≤ C⟨ρ⟩*_{I,p}; dualizing, ⟨ρ⟩_{I,p} ≤ C⟨ρ*⟩*_{I,q}, so ⟨ρ⟩_{I,0} ≤ ⟨ρ⟩_{I,p} ≤ C⟨ρ*⟩*_{I,q}. Conversely, by (ii) with G={0} and the second hypothesis,
⟨ρ⟩_{I,p}(x) ≤ C_a⟨ρ⟩_{I,0}(x) ≤ C_aC_b⟨ρ*⟩*_{I,q}(x) for all x. Taking dual norms (all norms here are equivalent to |·|: apply Section 2 to W^{-q/p} and q), ⟨ρ⟩*_{I,p} ≥ (C_aC_b)^{-1}⟨ρ*⟩_{I,q}, which is (A_{p,q}).

(v) If (S) holds, scalar A_∞ is (ii), and since ⟨ρ⟩_{I,0} ≤ ⟨ρ⟩_{I,p}, sup_x|(x,y)|/⟨ρ⟩_{I,0}(x) ≥ ⟨ρ⟩*_{I,p}(y) ≥ C^{-1}⟨ρ*⟩_{I,0}(y). Conversely, if ⟨ρ⟩_{I,p} ≤ C_a⟨ρ⟩_{I,0} and (A_{0,0}) holds with constant C_b, then
⟨ρ*⟩_{I,0}(y) ≤ C_b sup_x|(x,y)|/⟨ρ⟩_{I,0}(x) ≤ C_aC_b⟨ρ⟩*_{I,p}(y).

(vi) For x=|x|(cos α,sin α), ρ_t(x)²=|x|²(sin²(t−α)+δ²cos²(t−α)). *Scalar A_∞.* The geometric mean is superadditive on positive functions (exp⟨log(u_1+u_2)⟩ ≥ exp⟨log u_1⟩+exp⟨log u_2⟩, by the inequality between geometric and
arithmetic means applied to u_1/(u_1+u_2) and u_2/(u_1+u_2)). Since ρ_t(x)²/|x|²=(1−δ²)sin²(t−α)+δ², it is enough to show ⟨sin²⟩_I ≤ Q_0 exp⟨log sin²⟩_I for all intervals I with an absolute Q_0 (constants have ratio 1). Let
d(t)=dist(t,πℤ), so (2/π)d ≤ |sin t| ≤ d, and d_0=max_I d ≤ π/2. Claim: |{t∈I: d(t) ≤ s d_0}| ≤ 8s|I| for 0<s<1. If |I| ≥ π, at most |I|/π+2 ≤ 3|I|/π points of πℤ are within π/2 of I, and each contributes at most 2sd_0 ≤ πs. If |I|<π and
d_0 ≥ 2|I|, then d ≥ d_0/2 on I and the set is empty for s<1/2, while 8s ≥ 1 for s ≥ 1/2. If |I|<π and d_0<2|I|, at most two points of πℤ are within sd_0 ≤ π/2 of I (the enlarged interval has length <2π), and the measure is
≤ 4sd_0 ≤ 8s|I|. Hence ⟨log(d_0/d)⟩_I ≤ ∫_0^∞min(1,8e^{-u})du=1+log 8 and exp⟨log sin²⟩_I ≥ (4/π²)d_0²e^{-2-2log 8}, ⟨sin²⟩_I ≤ d_0². *(S) fails:* for I=[0,π], ⟨W_δ⟩_I=(1+δ²)/2·Id, so ⟨ρ⟩*_{I,2}(y)=(2/(1+δ²))^{1/2} ≤ √2 for
|y|=1, while W_δ^{-1}=δ^{-2}n⊗n+n^⊥⊗n^⊥ gives ρ*_t(y) ≥ δ^{-1}|cos(t−α)|, and exp⟨log|cos|⟩_{[0,π]}=1/2. So C ≥ 1/(2√2δ). (Complex E=ℂ²: write x=a+ib and use superadditivity.) ∎

## 5. Proof of Theorem 2

*(a)⇒(b).* Let r=p(1+s), so r'<q. For x∈E and ψ(t)=ρ*_t(g(t)), Hölder's inequality and (RH) give |(x,⟨g⟩_I)| ≤ ⟨ρ_t(x)ψ⟩_I ≤ ⟨ρ⟩_{I,r}(x)⟨ψ^{r'}⟩_I^{1/r'} ≤ C_1⟨ρ⟩_{I,p}(x)⟨ψ^{r'}⟩_I^{1/r'}, i.e.
 ⟨ρ⟩*_{I,p}(⟨g⟩_I) ≤ C_1⟨ψ^{r'}⟩_I^{1/r'}. (5.1)
So the left side of (b) is at most C_1‖(M_dψ^{r'})^{1/r'}‖_{L^q}, M_d the dyadic maximal operator, which is bounded on L^{q/r'}, q/r'>1.
*(b)⇒(c).* Let a_I=⟨ρ⟩*_{I,p}(⟨g⟩_I), a*(t)=sup_{I∋t}a_I∈L^q. For λ>0 every I with a_I>λ lies in {a*>λ}, which has finite measure, hence in a maximal such interval; the maximal ones are disjoint, so Σ_{a_I>λ}β_I ≤ |{a*>λ}|. Integrate against qλ^{q−1}dλ.
*(c)⇒(d).* For the finite sum F=Σβ_I|I|^{-1}χ_I x_I, ‖F‖_{L^p(W)}=∫(F,g) with g=c|W^{1/p}F|^{p−2}W^{2/p}F, ∫ρ*_t(g)^q=1; and |∫(F,g)|=|Σβ_I(x_I,⟨g⟩_I)| ≤ Σβ_I⟨ρ⟩_{I,p}(x_I)⟨ρ⟩*_{I,p}(⟨g⟩_I) ≤ (Σβ_I⟨ρ⟩_{I,p}(x_I)^p)^{1/p}C_3.
*(d)⇒(a).* Fix x≠0 and w(t)=ρ_t(x)^p. Let K ≥ 1 be an integer, I_0∈𝓓, A⊂I_0, |A| ≤ 4^{-K}|I_0|, λ_k=4^{k−K}. For k=0,…,K−1 let 𝒮_k be the maximal J∈𝓓(I_0) with ⟨χ_A⟩_J>λ_k. I_0∉𝒮_k; so ⟨χ_A⟩_J ≤ 2λ_k for J∈𝒮_k (the parent is
not selected), and the 𝒮_k are pairwise disjoint families because 2λ_k<λ_{k+1}. For J∈𝒮_k, the members of 𝒮_{k+1} in J have total length ≤ |A∩J|/λ_{k+1} ≤ |J|/2; iterating, the members of 𝒮=∪𝒮_k contained in J have total length ≤ 2|J| (a member of
𝒮_l, l<k, contained in J∈𝒮_k would, by maximality in level l, be J itself, which is excluded). Hence β_J=|J|/2 (J∈𝒮), β_J=0 otherwise, is a Carleson sequence (for general I pass to the maximal members of 𝒮 in I). Almost every point of A lies in ∪𝒮_k for each k<K
(density points, λ_{K−1}=1/4). Apply (d) with x_J=x (finite subfamilies and monotone convergence): the function on the left is (Σ_{J∈𝒮}χ_J/2)x, so (K/2)^p w(A) ≤ C_3^pΣ_{J∈𝒮}|J|⟨w⟩_J/2=C_3^pΣ_{k<K}w(∪𝒮_k)/2 ≤ C_3^pK w(I_0)/2. So
w(A) ≤ C_3^p(K/2)^{1−p}w(I_0) ≤ w(I_0)/2 for K=K(C_3,p), since p>1. Lemma 1(2) with τ=4^{-K} gives (RH).
Under strong (A_{p,0}), (a) is Theorem 1(iii).
*(e).* β_I=|I|/2 (I∈𝒮) is Carleson, since Σ_{J⊂I,J∈𝒮}|J|/2 ≤ Σ|E_J| ≤ |I|. By (d), ‖Σχ_I x_I‖^p_{L^p(W)} ≤ C Σ_{I∈𝒮}∫_Iρ_t(x_I)^pdt. By Theorem 1(ii) and Lemma 1(4), ∫_Iρ_t(x_I)^p ≤ c^{-1}∫_{E_I}ρ_t(x_I)^p. The sets E_I are disjoint, so the sum is
≤ c^{-1}∫sup_{I∋t}ρ_t(x_I)^pdt. ∎

*Remark 5.1.* If (S) holds for all intervals, (b) holds with the supremum over all intervals I∋t (use the Hardy–Littlewood maximal operator). The proof of Theorem 1(i)–(iii) and of (a)⇒(b)⇒(c) uses only a measurable family of norms on a separable Banach space.

## 6. The imbedding theorem: reduction, and proof of Theorem 3(b)

For a finite Haar sum f=Σf_I h_I put ‖f‖_W²=∫(Wf,f), D(f)=D_W(f)=Σ(⟨W⟩_I f_I,f_I).

**Lemma 3.** The best K in (Imb_N) equals the best K in ‖f‖_W² ≤ K D(f), f∈V_N:={Σ_{gen(I)<N}f_I h_I}. The same holds for any finite set of intervals in place of {gen(I)<N}.
*Proof.* Let ∫|W^{-1/2}φ|²<∞, φ_I=(φ,h_I) and f=Σ_{gen(I)<N}⟨W⟩_I^{-1}φ_I h_I. Then D(f)=Σ|⟨W⟩_I^{-1/2}φ_I|²=∫(φ,f) ≤ ‖W^{-1/2}φ‖‖f‖_W ≤ ‖W^{-1/2}φ‖(K D(f))^{1/2}, so D(f) ≤ K‖W^{-1/2}φ‖². Conversely, for f∈V_N put φ=Wf:
‖f‖_W²=∫(φ,f)=Σ(φ_I,f_I) ≤ D(f)^{1/2}(Σ|⟨W⟩_I^{-1/2}φ_I|²)^{1/2} ≤ D(f)^{1/2}(K‖W^{-1/2}Wf‖²)^{1/2}. ∎

*Remark 6.1 (trivial bound).* If f=Σ_{k<N}f^{(k)}, f^{(k)}=Σ_{I∈𝓓_k}f_I h_I, then ‖f^{(k)}‖_W²=Σ_{I∈𝓓_k}(⟨W⟩_I f_I,f_I), so ‖f‖_W² ≤ NΣ‖f^{(k)}‖_W²=N D(f): K_N(W) ≤ N always. For the scalar weight w=1+Mχ_{[0,2^{-N})}
and f=−Σ_{k<N}|I_k|^{1/2}h_{I_k}, I_k=[0,2^{-k}), f=N on [0,2^{-N}) and ∫f²w/D(f) → N as M → ∞.

**Proof of Theorem 3(b).** r_k=Σ_{I∈𝓓_k}|I|^{1/2}h_I, r=(r_0,…,r_{N−1}), (W_N(t)x,x)=|x|²+(r(t)·x)². *Scalar A_∞.* Let x∈ℝ^N (complex x by superadditivity), I∈𝓓_m, a=Σ_{k<m}r_k x_k (constant on I), S=Σ_{k≥m}r_k x_k, σ²=⟨S²⟩_I ≤ |x|². Then w=(W_Nx,x)=|x|²+(a+S)²,
⟨w⟩_I ≤ 2|x|²+a². If a² ≤ 16|x|², w ≥ |x|² ≥ ⟨w⟩_I/18. If z:=a²/|x|²>16, Hoeffding's inequality gives |{t∈I:|S|>|a|/2}| ≤ 2e^{-z/8}|I|; off this set w ≥ a²/4, on it w ≥ a²/z. So ⟨log w⟩_I ≥ log(a²/4)−2e^{-z/8}log(z/4) ≥ log(a²/4)−0.4 (the
function 2e^{-z/8}log(z/4) decreases for z ≥ 16 and is <0.4 at z=16), and ⟨w⟩_I ≤ (9/8)a² ≤ 4.5·e^{0.4}exp⟨log w⟩_I<18 exp⟨log w⟩_I.
*K_N.* f=Σ_k r_k e_k∈V_N: ‖f‖_W²=N+N², and f_I=|I|^{1/2}e_k for I∈𝓓_k, (⟨W_N⟩_I e_k,e_k)=2, D(f)=2N. *The constant in (S).* Let m=⌊N/2⌋, I∈𝓓_m, y=m^{-1/2}Σ_{k<m}r_k|_I e_k (N ≥ 2). Then ⟨W_N⟩_I y=(1+m)y, so ⟨ρ⟩*_{I,2}(y)²=1/(1+m), while W_N^{-1}=Id−r⊗r/(1+N)
gives ρ*_t(y)²=1−m/(1+N) ≥ 1/2. So C² ≥ (1+m)/2 ≥ (N+1)/4. ∎

## 7. Proof of Proposition A and of Theorem 3(a)

We may complexify a real space (projection norms do not change). N ≥ 2.

**Step 0 (completion of a corner).** *Let A:H_1→L_1, B:H_2→L_1, T:H_2→L_2 be operators between Hilbert spaces, ‖[A B]‖ ≤ ρ and ‖[B;T]‖ ≤ ρ (row and column). Then there is Z:H_1→L_2 with ‖[A B; Z T]‖ ≤ ρ* (Parrott's lemma). Proof: let ρ=1. AA*+BB* ≤ 1 and B*B+T*T ≤ 1, so by
Douglas' lemma A=(1−BB*)^{1/2}V, T=U(1−B*B)^{1/2} with contractions V, U. With Z=−UB*V the matrix is diag(1,U)·[(1−BB*)^{1/2}, B; −B*, (1−B*B)^{1/2}]·diag(V,1), and the middle factor is unitary. ∎

**Step 1 (angles).** Let E_m=𝓚_0∔…∔𝓚_{m−1}, F_m=𝓚_m∔…∔𝓚_{N−1} (E_0=F_N=0, E_N=F_0=𝓗), closed subspaces. For a∈E_m, b∈F_m and scalars λ, ‖a‖² ≤ Q‖a+λb‖². Minimizing over λ, ‖a‖²‖b‖² ≤ Q(‖a‖²‖b‖²−|⟨a,b⟩|²), so |⟨a,b⟩| ≤ ρ‖a‖‖b‖. With Π_m the
orthogonal projection onto E_m: ‖Π_m|_{F_m}‖ ≤ ρ for 1 ≤ m ≤ N−1.

**Step 2 (lifting).** *There is X∈B(𝓗), ‖X‖ ≤ ρ, with Π_m X b=Π_m b for all b∈F_m, 1 ≤ m ≤ N−1.* Decompose the domain 𝓗=⊕_{j<N}D_j, D_j=F_j⊖F_{j+1}, and the range 𝓗=⊕_{i<N}R_i, R_i=E_{i+1}⊖E_i, and let Y_{ij}:D_j→R_i be the matrix of the identity. The requirement is
X_{ij}=Y_{ij} for i<m≤j, 1≤m≤N−1, i.e. for all i<j; the entries i ≥ j are free. For s ≥ 0 let B_m^s be the block with rows i ≤ m+s−1 and columns j ≥ m (0 ≤ m ≤ N−1); its entries have i−j ≤ s−1. For s=0, ‖B_m^0‖=‖Π_m|_{F_m}‖ ≤ ρ (B_0^0 is empty). Suppose that X_{ij} is defined for
i−j ≤ s−1 and all ‖B_m^s‖ ≤ ρ. For 0 ≤ m, m+s ≤ N−1 the block B_m^{s+1} consists of B_m^s, the row i=m+s, j ≥ m+1, and the one undefined entry X_{m+s,m} in the corner. Its rows i<m+s form B_m^s, its columns j ≥ m+1 form B_{m+1}^s (empty if m=N−1); both have norm ≤ ρ. By Step 0 (with
D_m, the domain of the unknown, as H_1 and R_{m+s} as L_2) we can choose X_{m+s,m} with ‖B_m^{s+1}‖ ≤ ρ. (If m+s>N−1, B_m^{s+1}=B_m^s.) After s=N−1 all entries are defined and X=B_0^N has norm ≤ ρ.

**Step 3 (a triangular form).** Let τ(a,b)=⟨(1−X)a,b⟩. Then |τ(a,b)−⟨a,b⟩| ≤ ρ‖a‖‖b‖, and τ(a,b)=0 if a∈𝓚_l, b∈𝓚_k, k<l: indeed a∈F_l, b∈E_l and ⟨Xa,b⟩=⟨Π_lXa,b⟩=⟨Π_la,b⟩=⟨a,b⟩.

**Step 4 (analytic continuation).** Let a=Σa_l, a_l∈𝓚_l, and φ(z)=Σ_{l≤k}z^{k−l}τ(a_l,a_k), a polynomial. For |z|=1, φ(z)=τ(a^{(z)},a^{(z)}) with a^{(z)}=Σz^{−l}a_l, so φ(z) lies in ‖a^{(z)}‖² times the closed disc of centre 1 and radius ρ=sin(πβ/2), hence in the closed
convex cone 𝒞={0}∪{|arg ζ| ≤ πβ/2}. By the Poisson formula φ(z)∈𝒞 for |z| ≤ 1. Also |φ(0)|=|Στ(a_k,a_k)| ≤ (1+ρ)Σ‖a_k‖². Claim: |φ(r)| ≤ |φ(0)|((1+r)/(1−r))^β for 0 ≤ r<1. If φ vanishes at a point of the open disc, the harmonic function Re φ ≥ 0 vanishes there, so
Re φ ≡ 0 and φ ≡ 0 (β<1). Otherwise Φ=φ^{1/β} (principal branch) is analytic with Re Φ ≥ 0, and the Schwarz–Pick inequality |Φ(z)−Φ(0)| ≤ |z||Φ(z)+\overline{Φ(0)}| gives |Φ(z)| ≤ |Φ(0)|(1+|z|)/(1−|z|).

**Step 5 (end).** Take r=1−1/N, so |φ(r)| ≤ M Σ‖a_k‖² with M=(1+ρ)(2N)^β, for every a. On the Hilbert space ⊕𝓚_k with norm ‖a‖_⊕²=Σ‖a_k‖², the sesquilinear form τ_r(a,b)=Σ_{l≤k}r^{k−l}τ(a_l,b_k) thus satisfies |τ_r(a,a)| ≤ M‖a‖_⊕², hence |τ_r(a,b)| ≤ 2M‖a‖_⊕‖b‖_⊕.
With a^+=Σr^l a_l, a^−=Σr^{−k}a_k we have τ(a,a)=Σ_{l≤k}τ(a_l,a_k)=τ_r(a^+,a^−), and r^{−(N−1)} ≤ e, so |τ(a,a)| ≤ 2eM‖a‖_⊕². Since |τ(a,a)| ≥ (1−ρ)‖a‖²,
 ‖Σa_k‖² ≤ (2e(1+ρ)/(1−ρ))(2N)^βΣ‖a_k‖².
Optimality of the exponent: Lemma 5 and (8.3) below, with 𝓚_k the span of e^{iks} in L²(w). ∎

**Corollary A.1.** Under the hypotheses of Proposition A, (4QC_QN^β)^{-1}Σ‖x_k‖² ≤ ‖Σx_k‖² ≤ C_QN^βΣ‖x_k‖² and ‖Σσ_kx_k‖ ≤ 2Q^{1/2}C_QN^{β}‖Σx_k‖ for |σ_k| ≤ 1. Let b>1. The unconditional basis constant of every basis of an N-dimensional
Hilbert space with max_m‖P_m‖ ≤ b is at most C_b N^{1−ε}, ε=(2/π)arcsin(1/b), and for no b can this ε be replaced by a larger one.
*Proof.* Let p_k=P_{k+1}−P_k (P_0=0,P_N=1) be the projection onto 𝓚_k, ‖p_k‖ ≤ 2Q^{1/2}, and y_k=p_k^*x_k. The ranges of p_k^* form a decomposition with partial sum projections P_m^*. As ⟨x_l,y_k⟩=⟨p_kx_l,x_k⟩=δ_{kl}‖x_k‖², Σ‖x_k‖²=⟨Σx_k,Σy_k⟩ ≤ ‖Σx_k‖(C_QN^βΣ‖y_k‖²)^{1/2} ≤ ‖Σx_k‖(4QC_QN^βΣ‖x_k‖²)^{1/2}.
The other claims follow with Q=b²; 1−β=1−(2/π)arccos(1/b)=(2/π)arcsin(1/b). Sharpness: Lemma 5 and (8.5). ∎

**Proof of Theorem 3(a).** Let W satisfy strong (A_{2,0}) with constant C on 𝓓. Let V_N, D(f), ‖f‖_W be as in Section 6, 𝓚_k={Σ_{I∈𝓓_k}x_I h_I} (0≤k<N), and P_m the projection of V_N=𝓚_0⊕…⊕𝓚_{N−1} onto the generations <m.

*Step I (coarse part against the whole).* There is C_3=C_3(C) such that for all f∈V_N and 1 ≤ m ≤ N−1
 ‖P_mf‖_W ≤ C‖f‖_W+C C_3^{1/2}D(f−P_mf)^{1/2}. (7.1)
On J∈𝓓_m, P_mf is a constant vector x and g=f−P_mf is a finite sum Σ_{I∈𝓓(J)}g_I h_I. Let x≠0, A=∫_J(Wx,x)=|J|(⟨W⟩_Jx,x), y=⟨W⟩_Jx; then (x,y)=(⟨W⟩_J^{-1}y,y)=A/|J|, i.e. ⟨ρ⟩*_{J,2}(y)²=A/|J|. Let u(t)=ρ*_t(y)^{-2}=1/(W(t)^{-1}y,y).
(F1) (W(t)z,z) ≥ |(z,y)|²u(t) for z∈E (Cauchy–Schwarz), and, averaging, (⟨W⟩_I z,z) ≥ |(z,y)|²⟨u⟩_I for I∈𝓓(J).
(F2) ⟨u⟩_I ≤ C² exp⟨log u⟩_I for I∈𝓓(J), by Theorem 1(ii). So by Lemma 1(1),(3) and Lemma 2 there is C_3=C_3(C) with ∫_J|h|²u ≤ C_3Σ|a_I|²⟨u⟩_I for all finite scalar Haar sums h=Σ_{I∈𝓓(J)}a_Ih_I.
(F3) ⟨u⟩_J ≥ exp⟨log u⟩_J=⟨ρ*⟩_{J,0}(y)^{-2} ≥ C^{-2}⟨ρ⟩*_{J,2}(y)^{-2}=C^{-2}|J|/A.
Apply (F2) to the scalar function (g,y)=Σ(g_I,y)h_I and then (F1): ∫_J|(g,y)|²u ≤ C_3Σ|(g_I,y)|²⟨u⟩_I ≤ C_3Σ(⟨W⟩_Ig_I,g_I). By (F1) for z=x+g(t), the triangle inequality in L²(J;u) and (F3),
 (∫_J(W(x+g),x+g))^{1/2} ≥ (∫_J|(x,y)+(g,y)|²u)^{1/2} ≥ (A/|J|)(|J|⟨u⟩_J)^{1/2}−(∫_J|(g,y)|²u)^{1/2} ≥ C^{-1}A^{1/2}−C_3^{1/2}(Σ(⟨W⟩_Ig_I,g_I))^{1/2}.
This is (7.1) on J (trivial if x=0); take ℓ²-sums over J∈𝓓_m and use Minkowski's inequality.

*Step II (a new norm).* Let 0<η ≤ 1, M²=(1+1/η)C²C_3 and |||f|||²=‖f‖_W²+M²D(f), a Hilbert norm on V_N, equivalent to D^{1/2}. As D(f)=D(P_mf)+D(f−P_mf), (7.1) gives
|||P_mf|||² ≤ (1+η)C²‖f‖_W²+(1+1/η)C²C_3D(f−P_mf)+M²D(P_mf)=(1+η)C²‖f‖_W²+M²D(f) ≤ (1+η)C²|||f|||².
So Proposition A applies to (V_N,|||·|||) and the 𝓚_k with Q_η=(1+η)C²>1. For f=Σf^{(k)}, f^{(k)}∈𝓚_k, we have |||f^{(k)}|||²=(1+M²)D(f^{(k)}) (Remark 6.1), hence
 ‖f‖_W² ≤ |||f|||² ≤ C_{Q_η}N^{β(Q_η)}Σ|||f^{(k)}|||²=C_{Q_η}(1+M²)N^{β(Q_η)}D(f). (7.2)
By Lemma 3, K_N(W) ≤ C_{Q_η}(1+(1+1/η)C²C_3)N^{β((1+η)C²)} for every η∈(0,1]. β is continuous, so a fixed small η=η(C,ε) gives the first claim. If C>1, take η=1/(1+log N). For Q>1, β'(Q)=1/(πQ(Q−1)^{1/2}) is decreasing, so
β((1+η)C²)−β(C²) ≤ η/(π(C²−1)^{1/2}) and N^{β(Q_η)} ≤ e^{1/(π(C²−1)^{1/2})}N^{β(C²)}, while C_{Q_η} ≤ C_{2C²} and 1+1/η=2+log N. This is the second claim. Optimality: the weights W_N of Theorem 4(b) with Q=C².

*Weighted form.* Let β(C²)+ε<γ'. For j ≥ 0 apply the bound with N=2^j to W on every J∈𝓓_{2^j} (rescaled to [0,1)): Σ_{2^j≤gen(I)<2^{j+1}}|I||⟨W⟩_I^{-1/2}c_I(φ)|² ≤ C_52^{j(β(C²)+ε)}∫|W^{-1/2}φ|². The term I=[0,1) is ≤ ∫|W^{-1/2}φ|², as K_1(W)=1. Multiply by (1+gen(I))^{-γ'} ≤ 2^{-jγ'} and sum over j. ∎

## 8. Proof of Theorem 4

**(a).** V_N with the norm ‖·‖_W is a Hilbert space: V_N ≅ E^{2^N−1}, and ‖·‖_W is equivalent to the norm of E^{2^N−1}, because each f∈V_N is constant on the intervals of 𝓓_N, where ⟨W⟩_I defines an equivalent norm. It is the direct sum of 𝓚_k={Σ_{I∈𝓓_k}x_I h_I}, 0≤k<N. For f_1∈𝓚_0∔…∔𝓚_{m−1} and
f_2∈𝓚_m∔…∔𝓚_{N−1}: on J∈𝓓_m, f_1 is a constant x_J and ⟨f_2⟩_J=0. For u∈L²(J;W): |(⟨u⟩_J,y)|² ≤ ⟨(Wu,u)⟩_J(⟨W^{-1}⟩_J y,y); with y=⟨W^{-1}⟩_J^{-1}⟨u⟩_J this gives (⟨W^{-1}⟩_J^{-1}⟨u⟩_J,⟨u⟩_J) ≤ ⟨(Wu,u)⟩_J, and (A_{2,2}) gives ⟨W⟩_J ≤ Q⟨W^{-1}⟩_J^{-1}. So
∫_J(Wx_J,x_J) ≤ Q∫_J(W(f_1+f_2),f_1+f_2). Summing over J, ‖f_1‖_W² ≤ Q‖f_1+f_2‖_W², i.e. ‖P_m‖² ≤ Q. Since Σ‖f^{(k)}‖_W²=D(f), Proposition A gives ‖f‖_W² ≤ C_QN^βD(f), i.e. K_N(W) ≤ C_QN^β.
Multipliers: let f∈L²(W). By (Imb_N) for the weight W^{-1} (same A_2 constant), Σ_{gen(I)<N}|⟨W^{-1}⟩_I^{-1/2}(f,h_I)|² ≤ C_QN^β∫|W^{1/2}f|². As ⟨W⟩_I ≤ Q⟨W^{-1}⟩_I^{-1}, D(T_σf) ≤ QΣ_{gen(I)<N}|⟨W^{-1}⟩_I^{-1/2}(f,h_I)|² ≤ QC_QN^β‖f‖_W², and ‖T_σf‖_W² ≤ C_QN^βD(T_σf).

**A scalar weight.** Let w(s)=|cot(s/2)|^β on (−π,π), and ds/2π the normalized measure; ‖f‖_w²=(1/2π)∫|f|²w. w is even, w and 1/w are integrable, and w(s−π)=1/w(s).

**Lemma 4.** (1/2π)∫w=(1/2π)∫1/w=1/cos(πβ/2)=Q^{1/2}, where Q=1/cos²(πβ/2). *Proof.* F(z)=((1+z)/(1−z))^β (principal branch) is analytic in |z|<1, F(0)=1, and F(e^{is})=(i cot(s/2))^β=w(s)e^{±iπβ/2}, + for s∈(0,π), − for s∈(−π,0). Since |1−z| ≤ 2|1−rz| on |z|=1, |F(re^{is})| ≤ 4^β|1−e^{is}|^{−β},
which is integrable; so F(re^{i·}) → F(e^{i·}) in L¹ and
 (1/2π)∫F(e^{is})ds=1, (1/2π)∫F(e^{is})e^{ins}ds=0 for n ≥ 1. (8.1)
The first identity and the evenness of w give cos(πβ/2)(1/2π)∫w=1; 1/w is a translate of w. ∎

**Lemma 5.** If f∈span{e^{iks}:k ≥ 0} and h∈span{e^{iks}:k<0}, then |(1/2π)∫f\bar h w| ≤ sin(πβ/2)‖f‖_w‖h‖_w. Consequently, for x_k=e^{iks}∈L²(w), 0 ≤ k<N, the projections P_m onto span{x_k:k<m} along span{x_k:k ≥ m} satisfy ‖P_m‖² ≤ Q=1/cos²(πβ/2).
*Proof.* f\bar h=Σ_{n≥1}c_ne^{ins}, so ∫f\bar hF=0 by (8.1). With c=cos(πβ/2), |w−cF|=w|1−ce^{±iπβ/2}|=w(1−2c²+c²)^{1/2}=w sin(πβ/2), and ∫f\bar hw=∫f\bar h(w−cF). For the second claim multiply by e^{−ims}: if u_1∈span{x_k:k<m}, u_2∈span{x_k:k ≥ m}, then
‖u_1+u_2‖_w² ≥ ‖u_1‖_w²+‖u_2‖_w²−2ρ‖u_1‖_w‖u_2‖_w ≥ (1−ρ²)‖u_1‖_w², ρ=sin(πβ/2). ∎

Let G=(G_{kl})_{0≤k,l<N}, G_{kl}=(1/2π)∫w e^{i(k−l)s}ds, a real symmetric positive definite matrix with diagonal g_0=Q^{1/2}, (Gc,c)=‖Σc_kx_k‖_w². Write M_{<m} for the upper left m×m block of a matrix M.

**Lemma 6.** (G^{-1})_{<m} ≤ Q(G_{<m})^{-1} for 1 ≤ m ≤ N, and g_0(G^{-1})_{kk} ≤ Q for all k. *Proof.* For c'∈ℂ^m, min over c'' of (G(c',c''),(c',c'')) is (((G^{-1})_{<m})^{-1}c',c') (Schur complement); by Lemma 5 it is ≥ Q^{-1}(G_{<m}c',c'). Take inverses. Next, 1/(G^{-1})_{kk} is the minimum of ‖u‖_w² over
u=x_k+Σ_{l≠k}c_lx_l; for such u, 1=|(1/2π)∫ue^{−iks}| ≤ ‖u‖_w((1/2π)∫1/w)^{1/2}. So (G^{-1})_{kk} ≤ Q^{1/2} by Lemma 4. ∎

**Lemma 7.** Let N ≥ 2, D_N(s)=Σ_{k<N}e^{iks}, 𝟏=(1,…,1), alt=((−1)^k)_{k<N}. Then
 (G𝟏,𝟏) ≥ (4/π²)2^{−β}N^{1+β}/(1−β), g_0 ≤ 1/(1−β), (8.2)
 (G𝟏,𝟏) ≥ (2/π²)N^β·N g_0, (8.3)
 (G alt,alt) ≤ 2N^{1−β}/(1−β), (8.4)
 (G𝟏,𝟏) ≥ π^{−2}N^{2β}(G alt,alt). (8.5)
*Proof.* For |s| ≤ π/N: |D_N(s)|=|sin(Ns/2)/sin(s/2)| ≥ 2N/π, and with x=|s|/2 ≤ π/4, cot x ≥ π/(4x) (x cot x decreases on (0,π/2)), so w(s) ≥ (π/(2|s|))^β. Hence (G𝟏,𝟏) ≥ (1/2π)(4N²/π²)·2(π/2)^β(π/N)^{1−β}/(1−β), which is (8.2). g_0=1/cos(πβ/2)=1/sin(π(1−β)/2) ≤ 1/(1−β). (8.3) follows (2^{−β} ≥ 1/2).
(8.4): (G alt,alt)=(1/2π)∫|D_N(s+π)|²w(s)ds=(1/2π)∫_{−π}^{π}|D_N(u)|²|tan(u/2)|^βdu. On |u| ≤ π/N: |D_N| ≤ N, |tan(u/2)| ≤ 2|u|/π, contribution ≤ 2N²(2/π)^β(π/N)^{1+β}/(1+β)=2π2^βN^{1−β}/(1+β) ≤ 2πN^{1−β}. On π/N<|u|<π: |D_N(u)|² ≤ sin^{−2}(u/2); substituting v=cot(u/2),
2∫_{π/N}^πsin^{−2}(u/2)tan^β(u/2)du=4∫_0^{cot(π/2N)}v^{−β}dv ≤ 4(2N/π)^{1−β}/(1−β) ≤ 4N^{1−β}/(1−β). The sum is ≤ (1/2π)(2π+4)N^{1−β}/(1−β). (8.5) follows from (8.2) and (8.4). ∎

**(b).** Let r_k=Σ_{I∈𝓓_k}|I|^{1/2}h_I=±1, D(t)=diag(r_0(t),…,r_{N−1}(t)) and W_N(t)=D(t)GD(t); D(t)^{-1}=D(t), so W_N^{-1}=DG^{-1}D. Let I∈𝓓_m, m<N. On I, r_k is constant for k<m, and ⟨r_kr_l⟩_I=δ_{kl} if max(k,l) ≥ m. With D_I=diag(r_0|_I,…,r_{m−1}|_I,1,…,1),
 ⟨W_N⟩_I=D_I𝒢_mD_I, 𝒢_m=G_{<m}⊕g_0Id; ⟨W_N^{-1}⟩_I=D_I𝒢'_mD_I, 𝒢'_m=(G^{-1})_{<m}⊕diag((G^{-1})_{kk})_{k≥m}. (8.6)
By Lemma 6, 𝒢'_m ≤ Q𝒢_m^{-1}, i.e. ⟨W_N^{-1}⟩_I ≤ Q⟨W_N⟩_I^{-1}. For gen(I) ≥ N, W_N is constant on I. So the A_2 constant is ≤ Q. (Every Q>1 is of the form 1/cos²(πβ/2), β=β(Q).) By Theorem 1(iv) both strong constants are ≤ Q^{1/2}.
For c∈ℝ^N let f_c=Σ_kc_kr_ke_k=D(t)c∈V_N. Then (W_Nf_c,f_c)=(Gc,c) for every t, so ‖f_c‖²=(Gc,c); the Haar coefficient of f_c at I∈𝓓_k is |I|^{1/2}c_ke_k and (⟨W_N⟩_Ie_k,e_k)=g_0, so D(f_c)=g_0Σc_k². With c=𝟏 and (8.3), K_N(W_N) ≥ (2/π²)N^β. For σ_I=(−1)^{gen(I)}, T_σf_{alt}=f_𝟏, and (8.5) gives
‖T_σ‖ ≥ N^β/π.

**(c).** E=⊕_{j≥1}ℂ^j=ℓ², I_j=[2^{−j},2^{−j+1})∈𝓓_j. For t∈I_j let W(t) act on the summand ℂ^j as W_j(affine image of t in [0,1)) (W_1=g_0), and as g_0Id on all other summands. (t=0: g_0Id.) Each W(t) is bounded and boundedly invertible. Let I∈𝓓. If I⊂I_j, the A_2 inequality for I is that of W_j. Otherwise
I=[0,2^{−m}) contains I_j for j>m. On the summand ℂ^j, j ≤ m, W is constant on I. On ℂ^j, j>m: ⟨W_j⟩_{[0,1)}=g_0Id and ⟨W_j^{-1}⟩_{[0,1)}=diag((G^{-1})_{kk}) ≤ Qg_0^{-1}Id by (8.6) with m=0 and Lemma 6, so ⟨W⟩_I=g_0Id and ⟨W^{-1}⟩_I is a convex combination of g_0^{-1}Id and a matrix ≤ Qg_0^{-1}Id. So the A_2 constant is ≤ Q.
The functions f_𝟏,f_{alt} of (b) for W_j, transplanted to I_j and to ℂ^j, have Haar support in the generations j,…,2j−1. So K_N(W) ≥ (2/π²)j^β for j=⌊N/2⌋ ≥ 2, and the multiplier (−1)^{gen(I)} maps f_{alt} to ±f_𝟏, so its norm is ≥ j^β/π for every j. The strong conditions for W and W^{-1} follow from Theorem 1(iv).

**(d).** *(A_{p,q}).* First let W=W_N, I∈𝓓_m, m<N. For t∈I, W(t)=D(t)GD(t) gives ρ_t(x)=|G^{1/2}D(t)x|=|v_0+Σ_{k≥m}r_k(t)v_k| with vectors v_0=G^{1/2}Σ_{k<m}r_k|_Ix_ke_k, v_k=x_kG^{1/2}e_k, and on I the r_k, k ≥ m, are independent signs. The function |v_0+Σr_kv_k| has the same distribution as
|ε_0v_0+Σr_kv_k| with a further independent sign ε_0. So ⟨ρ⟩_{I,p} ≤ κ_p⟨ρ⟩_{I,2} (Kahane–Khinchin; trivial for p ≤ 2), hence ⟨ρ⟩*_{I,2} ≤ κ_p⟨ρ⟩*_{I,p}; in the same way ⟨ρ*⟩_{I,q} ≤ κ_q⟨ρ*⟩_{I,2}. By (b), ⟨ρ*⟩_{I,2} ≤ Q^{1/2}⟨ρ⟩*_{I,2}, so
⟨ρ*⟩_{I,q} ≤ κ_pκ_qQ^{1/2}⟨ρ⟩*_{I,p}. For gen(I) ≥ N, ρ_t is constant on I. For W from (c) and I⊂I_j the same argument applies (on the other summands the norm does not depend on t). For I=[0,2^{−m}) we have, on every I_j⊂I, ⟨ρ²_t(x)⟩_{I_j}=g_0|x|² and ⟨ρ*_t(y)²⟩_{I_j} ≤ Qg_0^{-1}|y|², so by Kahane–Khinchin on each I_j
⟨ρ⟩_{I,p}(x) ≤ κ_pg_0^{1/2}|x|, ⟨ρ*⟩_{I,q}(y) ≤ κ_qQ^{1/2}g_0^{−1/2}|y|, and ⟨ρ⟩*_{I,p}(y) ≥ κ_p^{−1}g_0^{−1/2}|y|. Theorem 1(iv) gives the strong conditions.
*Multipliers.* ρ_t(f_c(t))=|G^{1/2}D(t)D(t)c|=(Gc,c)^{1/2} for every t, so ‖f_c‖_{L^p}=(Gc,c)^{1/2} for every p, and the lower bounds in (b) and (c) carry over from p=2.
*Imbedding.* Let g(t)=D(t)Gc. Then ρ*_t(g(t))=|G^{−1/2}Gc|=(Gc,c)^{1/2} for every t; for I∈𝓓_k, (g,h_I)=|I|^{1/2}(Gc)_ke_k, and ⟨ρ⟩_{I,p}(e_k)=|G^{1/2}e_k|=g_0^{1/2}, so ⟨ρ⟩*_{I,p}(e_k) ≥ g_0^{−1/2}. Hence the left side is ≥ g_0^{−1/2}|Gc| ≥ g_0^{−1/2}(Gc,c)/|c|, and with c=𝟏,
K² ≥ (G𝟏,𝟏)/(g_0N) ≥ (2/π²)N^β by (8.3). For W from (c) transplant g to I_j, j → ∞. ∎

*Remark 8.1.* For γ'<β(Q) the weighted imbedding of Theorem 3 fails for the weight in (c): by Lemma 3's duality it would give ‖f‖_W² ≤ CΣ(1+gen(I))^{γ'}(⟨W⟩_If_I,f_I), but f_𝟏 on I_j has ‖f_𝟏‖² ≥ (2/π²)j^β·(jg_0)|I_j| and right side ≤ C(2j)^{γ'}jg_0|I_j|. By Theorem 3 it holds for every γ'>β(Q) if W satisfies
strong (A_{2,0}) with constant Q^{1/2}. So β(C²) is exactly the critical exponent for strong (A_{2,0}) with constant C, and no exponent γ'<1 serves all weights with (A_{2,2}).

## 9. Proof of Theorem 5

Let N=n, G,Q,g_0,ρ as in Section 8 (Q=1/(1−ρ²)), R=2^L with L∈ℕ large, λ_k=2πR^{k+1}, μ_k=(−1)^kλ_k (0 ≤ k<N), D(t)=diag(e^{iμ_kt}), W(t)=D(t)GD(t)^*, W^{-1}=DG^{-1}D^*.

*Averages.* For I=[c−ℓ,c+ℓ], ⟨W⟩_I=D(c)(G∘S)D(c)^*, ⟨W^{-1}⟩_I=D(c)(G^{-1}∘S)D(c)^*, where ∘ is the entrywise product, S_{kl}=sinc((μ_k−μ_l)ℓ), sinc u=sin u/u. Hence ‖⟨W⟩_I^{1/2}⟨W^{-1}⟩_I^{1/2}‖²=λ_max((G∘S)(G^{-1}∘S)). Let j be the least k with λ_kℓ>R^{−1/2} (j=N if there is none). Then λ_kℓ ≤ R^{−1/2} for
k<j and λ_kℓ ≥ Rλ_jℓ>R^{1/2} for k>j. Let q=sinc(μ_jℓ)∈[−1,1] (if j<N) and let S^0 have entries: 1 on the diagonal and for k,l<j; q for {k,l}={k',j}, k'<j; 0 for k≠l, max(k,l)>j. Using |1−sinc u| ≤ u²/6, |sinc'| ≤ 1/2, |sinc u| ≤ 1/|u| and |μ_k−μ_l| ≥ λ_l/2 for k<l (R ≥ 2),
|S_{kl}−S^0_{kl}| ≤ 2R^{−1/2} for all k,l. S^0 is positive semidefinite: its block of indices ≤ j is vv^T+(1−q²)e_je_j^T, v=(1,…,1,q), and the rest is the identity. By Schur's product theorem G∘S^0 ≥ λ_min(G)Id and G^{-1}∘S^0 ≥ λ_min(G^{-1})Id. The matrices G∘(S−S^0), G^{-1}∘(S−S^0) have norm ≤ 2NR^{−1/2}max(‖G‖,‖G^{-1}‖). So as soon as 2NR^{−1/2}max(‖G‖,‖G^{-1}‖) ≤ ε min(λ_min(G),λ_min(G^{-1})), i.e. for
R ≥ R_0(N,β,ε), uniformly in I,
 G∘S ≤ (1+ε)G∘S^0, G^{-1}∘S ≤ (1+ε)G^{-1}∘S^0. (9.1)

*Pinching.* With 𝒢_j,𝒢'_j as in (8.6), G∘S^0 ≤ (1+ρ)𝒢_j and G^{-1}∘S^0 ≤ (1+ρ)𝒢'_j. (9.2)
For the first: only the cross terms between {k<j} and j matter; they are 2q Re⟨Σ_{k<j}c_kx_k,c_jx_j⟩_w, at most 2ρ‖Σ_{k<j}c_kx_k‖_w‖c_jx_j‖_w ≤ ρ(‖Σ_{k<j}c_kx_k‖_w²+|c_j|²g_0) by Lemma 5. For the second: G^{-1} is the Gram matrix of the basis x_k^* dual to x_k in span{x_k}. The adjoint P_j^* is the projection onto span{x_k^*:k<j} along
span{x_k^*:k ≥ j}, and ‖P_j^*‖²=‖P_j‖² ≤ Q=1/(1−ρ²), so by Step 1 of Section 7 the cosine of the angle between these two spans is ≤ ρ, and the same computation applies. (For j=N, S^0 is the all-ones matrix and there is nothing to prove; for j=0 the cross terms are empty.)

For 0 ≤ X ≤ X', 0 ≤ Y ≤ Y', λ_max(XY)=‖Y^{1/2}XY^{1/2}‖ ≤ ‖Y^{1/2}X'Y^{1/2}‖=‖X'^{1/2}YX'^{1/2}‖ ≤ λ_max(X'Y'). By (9.1), (9.2) and Lemma 6 (λ_max(𝒢_j𝒢'_j) ≤ Q), the A_2 constant of W over all intervals is at most (1+ε)²(1+ρ)²Q=(1+ε)²(1+ρ)/(1−ρ).

*Hilbert transform* (multiplier −i sgn ξ). Let φ≠0 be a scalar Schwartz function whose Fourier transform is supported in [−1,1], and f=Σ_k(−1)^ke^{iμ_kt}φ(t)e_k. The Fourier transform of e^{iμ_kt}φ is supported in μ_k+[−1,1], where sgn ξ=(−1)^k (λ_k ≥ 2π). So Hf=−iΣ_ke^{iμ_kt}φe_k, and since D(t)^*D(t)=1, ‖f‖²_{L²(W)}=(G alt,alt)∫|φ|²,
‖Hf‖²_{L²(W)}=(G𝟏,𝟏)∫|φ|². By (8.5), ‖H‖ ≥ N^β/π.

*Imbedding.* Let f=χ_{[0,1)}Σ_ke^{iμ_kt}e_k. As μ_k∈2πℤ∖{0}, ⟨f⟩_{[0,1)}=0, so f is an (infinite) Haar sum over 𝓓, convergent in L² and in L²(W), and ∫_0^1(Wf,f)=(G𝟏,𝟏). Let I∈𝓓_m, ℓ=2^{−m−1}, f_I=(v_k(I))_k, v_k(I)=∫e^{iμ_kt}h_I. By (9.1),(9.2) (constants ≤ 4), (⟨W⟩_If_I,f_I) ≤ 4(‖G‖Σ_{k<j}|v_k(I)|²+g_0Σ_{k≥j}|v_k(I)|²), j=j(ℓ). By Bessel's
inequality Σ_IΣ_k|v_k(I)|² ≤ N. For k<j(ℓ), i.e. λ_kℓ ≤ R^{−1/2}, |v_k(I)| ≤ |I|^{1/2}λ_kℓ (subtract the value at the centre), so Σ_{I∈𝓓_m}|v_k(I)|² ≤ (λ_k2^{−m−1})²; the sum over all such m is ≤ (4/3)R^{−1}. Hence D(f) ≤ 4N((4/3)‖G‖/R+g_0) ≤ 8Ng_0 for R ≥ 2‖G‖/g_0, and by (8.3) the best constant K in ‖f‖_W² ≤ KD(f), hence (Lemma 3 and a limit) in the
imbedding theorem, is ≥ (2/π²)N^β/8=N^β/(4π²). ∎

*Remark 9.1 (one operator weight, all intervals; not used elsewhere).* Suppose W satisfies (A_{2,2}) for all intervals with A_2 constant Q and the imbedding theorem holds for W and for W^{-1} with a constant K, uniformly over all dyadic lattices. Then, as in the proof of Theorem 4(a), ‖f‖_W² ≤ KD(f) and
D(f) ≤ QK‖f‖_W². The dyadic shift Ш h_I=(h_{I_-}−h_{I_+})/√2 satisfies D(Шf)=½Σ((⟨W⟩_{I_-}+⟨W⟩_{I_+})f_I,f_I)=D(f), so ‖Ш‖² ≤ QK² on L²(W) for every lattice, and H, a multiple of an average of such shifts (Petermichl, C. R. Acad. Sci. Paris 330 (2000), 455–460), is bounded on L²(W). So for an operator weight with (A_{2,2}) and unbounded H
(they exist by Gillespie et al. 2004 and arXiv:2604.18303, Theorem 10.1) the imbedding cannot hold, uniformly over the lattices, for both W and W^{-1}, although both satisfy strong (A_{2,0}) for all intervals.

## 10. How this bears on N002, and what stays open

The source asks whether the strong (A_{p,0}) condition is sufficient for anything when dim E=∞. It is: Theorems 1 and 2 give a dimension-free part of the scalar A_∞ theory, including estimates in L^p(W); in particular the sheet's "natural precise version", the weak reverse Hölder property of the 2026 preprint arXiv:2604.18303 (its Proposition 5.1, first inequality),
follows from strong (A_{p,0}) alone, and "alone or together with the dual condition" is settled by Theorem 1(iv): together they are exactly (A_{p,q}). For the purpose for which the source uses (A_{2,0}), the imbedding theorem, it is not sufficient, and Theorems 3 and 4 say exactly by how much it fails: strong (A_{2,0}) with constant C loses N^{β(C²)+o(1)}, no more than (A_{2,2}) with constant C² does. The sheet's second version (does it
imply Pott's sufficient condition?) has the answer no: Pott's condition (the Christ–Goldberg reverse Hölder property for W and W^{-1}) implies the boundedness of all T_σ on L²(W) (Pott 2007, abstract), which fails for the weight of Theorem 4(c), although W and W^{-1} satisfy strong (A_{2,0}) on dyadic intervals;
for all intervals Theorem 5 excludes any implication with uniform constants. (That even (A_2) does not imply the Christ–Goldberg property was known, see arXiv:2604.18303, beginning of §5.)
Open: whether the factor 1+log N in Theorem 3 is needed; the exact growth in the dimension n for n×n weights (lower bound n^β here; no attempt was made at upper bounds); upper bounds for p≠2 in Theorems 3 and 4; a description of the weights for which the imbedding holds with a finite constant in infinite dimensions.

## 11. Literature

*Read:* Nazarov–Treil, archived TeX draft of 1 May 1996 (sections on (A_{2,0}), the imbedding theorem, §11.4, §11.5.4); arXiv:2604.18303v1 (introduction, §5, §8–§10 statements); Volberg, J. Amer. Math. Soc. 10 (1997), §§0–3; Gillespie–Nazarov–Pott–Treil–Volberg, ESI preprint 719 (1999), full text; Gillespie–Pott–Treil–Volberg, J. Operator Theory 52 (2004),
103–112, introduction; Bu–Hytönen–Yang–Yuan, arXiv:2311.05974 (Definitions 3.1, 3.6, Lemma 5.3, Proposition 5.6); N. Nikolski, St. Petersburg Math. J. 25 (2014) (Kreiss matrix theorem; introduction, §§2.10, 3, 4 statements). *Abstract only:* Lauzon–Treil, Indiana Univ. Math. J. 56 (2007), 1989–2015 (full text not accessible today); Pott 2007; Limani–Pott, arXiv:2103.17005.
*Searched (13:00–13:30 PT):* web searches on dimension growth for matrix A_2 weights, operator weights and conditional bases, strong (A_{p,0}) / A_{p,∞} in infinite dimensions, sharp exponents for bases of Hilbert spaces (McCarthy–Schwartz, Gurarii–Gurarii, Kreiss matrix theorem); arXiv listing queries (matrix weights + dimension, operator weights, matrix weights + infinite-dimensional, matrix weight + Haar); titles and abstracts of
the 201 works that cite Volberg 1997, Gillespie et al. 2001 and 2004, Nazarov–Pisier–Treil–Volberg 2002, Pott 2007 or Lauzon–Treil 2007 (OpenAlex).

| Claim | Verdict |
|---|---|
| Thm 1(i),(ii) | (ii) for ρ_t(x)^p KNOWN in substance: Volberg 1997, (2.1)–(2.3); his argument is dimension-free. Quotient form: new as far as we can tell, elementary |
| Thm 1(iii) | in finite dimensions KNOWN (Bu–Hytönen–Yang–Yuan); dimension-free form from the strong condition: NEW AS FAR AS WE CAN TELL, routine |
| Thm 1(iv) | finite dimensions: KNOWN (Nazarov–Treil, Volberg), constants through dim E; dimension-free form NEW AS FAR AS WE CAN TELL, elementary |
| Thm 1(v),(vi) | the (A_{0,0}) condition is from Lauzon–Treil; (v) may be in their paper. Not claimed as new |
| Thm 2 | method KNOWN (reverse Hölder + Carleson; sparse operators under (A_p): Limani–Pott, arXiv:2604.18303 §8); that strong (A_{p,0}) suffices and the equivalence with (RH): NEW AS FAR AS WE CAN TELL |
| Thm 3 | NEW AS FAR AS WE CAN TELL (no statement about (A_{p,0}) or A_{p,∞} in infinite dimensions was found anywhere) |
| Prop. A, Cor. A.1 | power bounds with non-sharp exponents KNOWN (McCarthy–Schwartz 1965, Gurarii–Gurarii 1971); Nikolski 2014 (§§1, 3.6.8, 4) writes that it is "still unclear" whether the sharp ε in ub ≤ C N^{1−ε} is of order 1/b² (McCarthy–Schwartz) or 1/b (an example with ε ≤ 2/b) and gives an argument for the former. Corollary A.1 gives ε ≥ (2/π)/b, so the order is 1/b. Vitse 2004 (J. Funct. Anal. 210, Lemma 3.2) has the same gap. NEW AS FAR AS WE CAN TELL (three web searches; a full check of the literature after 2014 is still advisable) |
| Thm 4, Thm 5 | unboundedness KNOWN (Gillespie et al. 2001, 2004: norms ≥ c(log n)^{1/2}, c log n; arXiv:2604.18303 for all Banach spaces and p). Power growth, exact order in N: NEW AS FAR AS WE CAN TELL. The 1999 preprint says: "What exactly is the dependence on dimension? We do not know." |

*Credit for the methods:* conditional exponential bases in weighted L² (Babenko), the Helson–Szegő argument (Lemma 5), Parrott's lemma and the distance formula for triangular operators (Section 7; Steps 1–3 are a finite, non-stationary form of the Helson–Szegő and Cotlar–Sadosky lifting), good-λ inequalities (Lemma 2).

## 12. Steps an auditor should attack hardest

1. Section 7, Step 2: the order in which the free entries are filled, and that domain and range use *different* orthogonal decompositions. Step 4: the values of φ on |z|=1 lie in the sector (triangularity of τ is used there).
2. The proof of Theorem 3(a): in (7.1) the scalar weight u depends on J and x, but its A_∞ constant is C² for all of them; in the norm |||·||| the P_m are bounded by (1+η)^{1/2}C although they need not be bounded on L²(W).
3. Lemma 2 without a doubling hypothesis; Lemma 1(4) in the dyadic setting (doubling (3.2) follows from the exponential form of A_∞).
4. (8.6) and Lemma 6: the reduction of (A_{2,2}) for W_N to projection norms of exponentials in L²(w).
5. Section 9: uniformity of (9.1) in I (R depends on N, β, ε only), negative values q of the sinc function, and the pinching for G^{-1}.
6. The meaning of ⟨g⟩_I and of the dual norms when dim E=∞ (Sections 2 and 4).

`code_A/check_weights.py` (floating point, a few seconds) builds W_N from its definition and confirms: A_2 constant ≤ Q (e.g. β=1/2: 1.73 for N=6, 1.96 for N=256, Q=2), K_N(W_N)=‖G‖/g_0, alternating multiplier norm 19.8 for β=1/2, N=256 (N^β=16), the bounds of Theorem 5 on sampled intervals, and the examples in Theorems 1(vi) and 3(b).
`code_A/check_lifting.py` runs Section 7 numerically (random bases, N ≤ 10): the corner completion gives ‖X‖=ρ up to rounding, τ is triangular, φ stays in the sector, and the bound of Step 4 holds. `code_A/check_projection.py` checks (7.1) on random dyadic matrix weights (dim E ≤ 4, N ≤ 5); `code_A/check_all_intervals.py` checks (9.2) and the bound for D(f) in Section 9.
`code_A/sdp_growth.py` computes by semidefinite programming the exact extremal value K*(N)=max‖Σx_k‖²/Σ‖x_k‖² in Proposition A (one-dimensional 𝓚_k). For Q=2 (β=1/2): K*=1.7071, 2.8502, 4.6015, 6.0000, 7.2002, 9.2412 for N=2, 4, 8, 12, 16, 24, which fits 2.26 N^{1/2}−1.8 and not the exponent log_2(1+ρ)=0.77 that
the doubling argument K*(2N) ≤ (1+ρ)K*(N) would give.

## 13. Proposed sheet text

Replace "No progress yet." by (adjust the label after the audit):

```latex
\section{Our progress}
claimed, audit pending

\begin{quote}
\textbf{Answer.} When $\dim E=\infty$, the strong $(\mathcal A_{p,0})$ condition is sufficient for a dimension-free part of the $A_\infty$ theory, including
estimates in $L^p(W)$, but not for the imbedding theorem for which \cite{NT} uses $(\mathcal A_{2,0})$; the loss in that theorem is determined.
\begin{itemize}
\item[(i)] ($1<p<\infty$, constants independent of $\dim E$.) The strong condition holds if and only if all one-dimensional quotients satisfy
$\operatorname{dist}(x,G;\langle\rho\rangle_{I,p})\le C\exp\langle\log\operatorname{dist}(x,G;\rho_t)\rangle_I$. It implies that the scalar weights $\rho_t(x)^p$ and
$\rho_t^*(y)^{-p}$ are uniformly $A_\infty$ (for $\rho_t(x)^p$ this is in substance in \cite{V97}), the reverse H\"older inequality
$\langle\rho\rangle_{I,p(1+s)}\le C_1\langle\rho\rangle_{I,p}$, and $\langle\rho^*\rangle_{I,\delta}\le C_1\langle\rho\rangle^*_{I,p}$ for some $\delta>0$. Moreover
$(\mathcal A_{p,q})$ is equivalent to the strong $(\mathcal A_{p,0})$ for $\rho$ together with the strong $(\mathcal A_{q,0})$ for $\rho^*$.
\item[(ii)] Under the strong condition, $\sum_I\beta_I\,[\langle\rho\rangle^*_{I,p}(\langle g\rangle_I)]^q\le C\int\rho_t^*(g(t))^q\,dt$ for all scalar
Carleson sequences $\beta$, and $\|\sup_{I\ni t}\langle\rho\rangle^*_{I,p}(\langle g\rangle_I)\|_{L^q}\le C\|g\|_{L^q(\rho^*)}$; each of these is equivalent to
the reverse H\"older inequality in (i).
\item[(iii)] ($p=2$.) Let $K_N(W)$ be the best constant in
$\sum|I|\,|\langle W\rangle_I^{-1/2}c_I(\varphi)|^2\le K\int|W^{-1/2}\varphi|^2$, the sum over $N$ dyadic generations, $c_I(\varphi)=\frac12(\langle\varphi\rangle_{I_+}-\langle\varphi\rangle_{I_-})$.
Always $K_N(W)\le N$. Under the strong $(\mathcal A_{2,0})$ condition with constant $C$, in every dimension,
$K_N(W)\le C_\varepsilon N^{\beta+\varepsilon}$ for every $\varepsilon>0$, where $\beta=\frac2\pi\arccos\frac1C<1$ and $C_\varepsilon=C_\varepsilon(C)$. The exponent is exact for every $C>1$, even if
$W$ and $W^{-1}$ both satisfy the condition with constant $C$. Uniform scalar $A_\infty$ gives no saving ($K_N\ge(N+1)/2$ is possible).
\item[(iv)] If $\|\langle W\rangle_I^{1/2}\langle W^{-1}\rangle_I^{1/2}\|^2\le Q$ for all dyadic $I$, then $K_N(W)\le C_QN^{\beta}$,
$\beta=\frac2\pi\arccos Q^{-1/2}$, in every dimension, and this order is attained for every $Q>1$; the same holds for the norms of Haar multipliers
on $L^2(W)$ (up to $Q^{1/2}$). One operator weight on $\ell^2$, satisfying $(\mathcal A_{2,2})$ on dyadic intervals, has $K_N(W)\ge cN^\beta$ for all $N\ge4$, so the imbedding theorem fails
for it. For every $1<p<\infty$ the norms $\rho_t(x)=|W(t)^{1/2}x|$ of the same weight satisfy $(\mathcal A_{p,q})$ on dyadic intervals, while a Haar multiplier is unbounded on $L^p(\rho)$ and
the $L^q$ imbedding theorem of \cite{V97} fails.
\item[(v)] For $n\times n$ weights with $A_2$ characteristic (all intervals) at most $(1+\varepsilon)^2\frac{1+\sin(\pi\beta/2)}{1-\sin(\pi\beta/2)}$ the norm
of the Hilbert transform on $L^2(W)$ can be $\ge n^\beta/\pi$ $(0<\beta<1)$; the lower bounds in \cite{Gi01,Gi04} are logarithmic in $n$.
\end{itemize}
\end{quote}
Mechanism: a growth theorem for direct sums $\mathcal H=\mathcal K_0\dotplus\dots\dotplus\mathcal K_{N-1}$ in a Hilbert space whose partial sum projections have norm at most $Q^{1/2}$:
$\|\sum x_k\|^2\le C_QN^{\beta(Q)}\sum\|x_k\|^2$, $\beta(Q)=\frac2\pi\arccos Q^{-1/2}$ (a triangular lifting by Parrott's lemma and analytic continuation in a sector of angle $\pi\beta/2$; it also
gives the sharp exponent $1-\frac2\pi\arcsin\frac1b$ for the unconditional constant of bases with partial sum projections bounded by $b$, whose order was unclear in \cite{Ni14}). Under $(\mathcal A_{2,2})$ it applies in $L^2(W)$ to the Haar generations;
under the strong $(\mathcal A_{2,0})$ condition the scalar $A_\infty$ weights $\rho_t^*(y)^{-2}$ show that it applies in the norm $\|f\|_{L^2(W)}^2+M^2\sum(\langle W\rangle_If_I,f_I)$. The extremal weights are $W_N(t)=D(t)GD(t)$, $D$ the diagonal of the first $N$ Rademacher
functions, $G$ the Gram matrix of $e^{iks}$, $0\le k<N$, in $L^2(|\cot(s/2)|^\beta ds)$. New as far as we can tell, except where credited.
\emph{Open:} the exact growth in the dimension $n$; upper bounds for $p\ne2$ in (iii), (iv); which operator weights admit the imbedding theorem with a finite constant.

% bibliography entries to add
\bibitem{V97} A.~Volberg, \emph{Matrix $A_p$ weights via $S$-functions}, J. Amer.\ Math.\ Soc.\ \textbf{10} (1997), no.~2, 445--466; DOI 10.1090/S0894-0347-97-00233-6.
\bibitem{Gi01} T.~A. Gillespie, S.~Pott, S.~Treil and A.~Volberg, \emph{Logarithmic growth for matrix martingale transforms}, J. London Math.\ Soc.\ (2) \textbf{64} (2001), no.~3, 624--636; DOI 10.1112/S0024610701002599.
\bibitem{Gi04} T.~A. Gillespie, S.~Pott, S.~Treil and A.~Volberg, \emph{Logarithmic growth for weighted Hilbert transforms and vector Hankel operators}, J. Operator Theory \textbf{52} (2004), 103--112.
\bibitem{Ni14} N.~Nikolski, \emph{Sublinear dimension growth in the Kreiss matrix theorem}, St.\ Petersburg Math.\ J. \textbf{25} (2014), no.~3, 361--396; DOI 10.1090/S1061-0022-2014-01295-2.
```
