Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `strong-ap0-infinite`, problem N002)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N002-*/problem.tex`;
- the literature: Nazarov–Treil, *The hunt for a Bellman function* (archived TeX draft of 1 May 1996); Volberg, J. Amer. Math. Soc. 10 (1997); Gillespie–Pott–Treil–Volberg, J. London Math. Soc. 64 (2001) and J. Operator
  Theory 52 (2004); Lauzon–Treil, Indiana Univ. Math. J. 56 (2007); Pott 2007; Limani–Pott, arXiv:2103.17005; arXiv:2604.18303; Nikolski, St. Petersburg Math. J. 25 (2014); McCarthy–Schwartz (1965),
  Gurarii–Gurarii (1971); and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/strong-ap0-infinite/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/strong-ap0-infinite/blind_reconstruction_A.md` and code in `targets/strong-ap0-infinite/code_blind_A/`.

## Setting
E is a separable real or complex Hilbert space, 1 ≤ dim E ≤ ∞, 1 < p < ∞, 1/p + 1/q = 1. W is an operator weight: W(t) is positive and boundedly invertible for a.e. t, strongly measurable, and
∫_I|W^{1/p}x|^p < ∞ for all x and bounded I. ρ_t(x) = |W(t)^{1/p}x|, ρ*_t(y) = |W(t)^{−1/p}y|; ⟨ρ⟩_{I,s}(x) = (|I|^{−1}∫_Iρ_t(x)^s)^{1/s}, ⟨ρ⟩_{I,0}(x) = exp(|I|^{−1}∫_I log ρ_t(x)dt); a star on a norm
means the dual norm. 𝓘 is the family of all bounded intervals or of all dyadic intervals.
- Strong (A_{p,0}) with constant C: ⟨ρ*⟩_{I,0}(y) ≤ C⟨ρ⟩*_{I,p}(y) for all y and I ∈ 𝓘. (A_{p,q}) with constant C: ⟨ρ*⟩_{I,q} ≤ C⟨ρ⟩*_{I,p}. For p = 2 the A_2 constant is Q = C², i.e. ⟨W^{−1}⟩_I ≤ Q⟨W⟩_I^{−1}.
- Uniform scalar A_∞ with constant Q: ⟨ρ_t(x)^p⟩_I ≤ Q exp⟨log ρ_t(x)^p⟩_I for all x and I.
- For p = 2: 𝓓 = dyadic subintervals of [0,1), gen(I) = log_2(1/|I|), c_I(φ) = (⟨φ⟩_{I_+} − ⟨φ⟩_{I_−})/2, h_I the Haar functions, and K_N(W) is the best constant K in
  Σ_{gen(I)<N}|I| |⟨W⟩_I^{−1/2}c_I(φ)|² ≤ K∫_0^1|W^{−1/2}φ|²dt (for dim E < ∞, Nazarov and Treil prove boundedness in N under (A_{2,0})). β(Q) = (2/π)arccos(Q^{−1/2}).

## Claims
**C1 (what the condition says; all constants depend only on p and the constants in the hypotheses, not on dim E).** (i) For a fixed I the strong inequality holds for all y with constant C if and only if
dist(x,G;⟨ρ⟩_{I,p}) ≤ C exp⟨log dist(x,G;ρ_t)⟩_I for every closed subspace G and every x. (ii) If it holds for all I ∈ 𝓘, then the scalar functions u = ρ_t(x)^p and u = ρ*_t(y)^{−p} satisfy ⟨u⟩_I ≤ C^p exp⟨log u⟩_I
for all I ∈ 𝓘. (iii) Then there are s, δ > 0 and C_1 with ⟨ρ⟩_{I,p(1+s)} ≤ C_1⟨ρ⟩_{I,p} and ⟨ρ*⟩_{I,δ} ≤ C_1⟨ρ⟩*_{I,p}. (iv) (A_{p,q}) is equivalent to strong (A_{p,0}) for ρ together with strong (A_{q,0}) for ρ*.
(v) Uniform scalar A_∞ does not imply strong (A_{p,0}), already for dim E = 2 and p = 2 (no bound for the constant).

**C2 (estimates in L^p(W) without the dimension).** Under strong (A_{p,0}) on the dyadic intervals of ℝ, with constants depending only on p and C, for all g with finite right side:
‖sup_{I∋t}⟨ρ⟩*_{I,p}(⟨g⟩_I)‖_{L^q(dt)} ≤ C_2(∫ρ*_t(g(t))^q dt)^{1/q}, and Σ_Iβ_I[⟨ρ⟩*_{I,p}(⟨g⟩_I)]^q ≤ C_3∫ρ*_t(g(t))^q dt for all scalar Carleson sequences β (β_I ≥ 0, Σ_{J⊂I}β_J ≤ |I|). Each of these two
estimates is equivalent to the reverse Hölder inequality ⟨ρ⟩_{I,p(1+s)} ≤ C_1⟨ρ⟩_{I,p} for some s > 0.

**C3 (strong (A_{2,0}) alone, p = 2: the exact exponent).** (a) Always K_N(W) ≤ N. If W satisfies strong (A_{2,0}) with constant C on 𝓓, then for every ε > 0, K_N(W) ≤ C_ε N^{β(C²)+ε} for all N and all dim E, with C_ε
depending only on C and ε; here β(C²) = (2/π)arccos(1/C) < 1. The exponent is best possible for every C > 1, even if W and W^{−1} both satisfy the condition with constant C. (b) Uniform scalar A_∞ gives no saving: there are
weights W_N on ℝ^N with uniform scalar A_∞ constant bounded by an absolute constant and K_N(W_N) ≥ (N+1)/2.

**C4 (the exact order under (A_{2,2})).** Let Q > 1, β = β(Q). (a) If the A_2 constant of W on 𝓓 is at most Q, then K_N(W) ≤ C_QN^β and every Haar multiplier T_σf = Σσ_I(f,h_I)h_I, |σ_I| ≤ 1, σ_I = 0 for gen(I) ≥ N,
has norm at most Q^{1/2}C_QN^β on L²(W), in every dimension. (b) For every N ≥ 2 there is an N×N matrix weight with A_2 constant at most Q on 𝓓, K_N ≥ cN^β and ‖T_σ‖ ≥ cN^β for σ_I = (−1)^{gen(I)}, c > 0 absolute.
(c) There is one operator weight on ℓ², bounded and boundedly invertible for every t, with A_2 constant at most Q on 𝓓, K_N(W) ≥ c_βN^β for all N ≥ 4, and T_σ, σ_I = (−1)^{gen(I)}, unbounded on L²(W). So the imbedding theorem of the
source fails in infinite dimensions although W and W^{−1} satisfy strong (A_{2,0}). (d) For every 1 < p < ∞ the norms ρ_t(x) = |W(t)^{1/2}x| of the same weight satisfy (A_{p,q}) on 𝓓, and T_σ is unbounded on L^p(ρ).

**C5 (bases of Hilbert spaces).** Let a Hilbert space be a direct sum of closed subspaces 𝓚_0, …, 𝓚_{N−1}, let P_m be the projection onto 𝓚_0 ∔ … ∔ 𝓚_{m−1} along the others, and ‖P_m‖² ≤ Q for all m, Q > 1. Then
‖Σx_k‖² ≤ C_QN^{β(Q)}Σ‖x_k‖² for x_k ∈ 𝓚_k, and the exponent β(Q) is best possible for every Q > 1. The unconditional basis constant of every basis of an N-dimensional Hilbert space with sup‖P_m‖ ≤ b is at most
C_bN^{1−ε}, ε = (2/π)arcsin(1/b), and this ε is sharp for every b > 1.

**C6 (all intervals; Hilbert transform).** For every β ∈ (0,1) there is Q_β < ∞ such that for every n ≥ 2 there is an n×n matrix weight on ℝ, bounded with bounded inverse, whose A_2 constant over all intervals is at most Q_β and for
which the Hilbert transform has norm at least n^β/π on L²(W) (claimed value: Q_β = (1+ε)²(1+ρ)/(1−ρ), ρ = sin(πβ/2)); so the growth in the dimension is at least a power, for every bound > 1 on the A_2 constant a positive power.

**C7 (literature).** C3, C4 (orders), C5 (sharp exponent) and C6 (power growth) are not in print; published lower bounds for the growth in the dimension are logarithmic; the order of ε in C5 (1/b or 1/b²) is described as unclear in Nikolski's 2014
paper. Check this, including the literature after 2014.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: C5 (upper bound with the sharp exponent), C4, C3, C1, C6, C2, C7.
- Constants are not to be chased. Only the exponents matter.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
