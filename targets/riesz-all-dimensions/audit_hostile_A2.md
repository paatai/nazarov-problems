Curated by Paata Ivanisvili

# Hostile audit of `targets/riesz-all-dimensions/constructor_A2.md` (N041, N045): Theorem 1, Corollary 2, Theorem 3

Target md5 0478c683dfdf18344d68a26203097711. Started Tuesday 29 December 2026, 20:21 PT.
Status: FINAL. This version 20:33 PT.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 4 (positivity, Σ≤I) | **VALID** |
| Theorem 1 (a), (b) | **VALID**. Not "equality only for flat measures": see F1 |
| Corollary 2 | **VALID** |
| Lemma 5 (no regular reflectionless measures, s∉ℤ) | **VALID** (known) |
| Theorem 3 | **VALID**; L, c do not depend on the norm of R^s_μ. Known method, minor; F5 gives the better (packing) form |
| Section 8 (text for the sheets) | usable after F2 and F6 |
| Theorem 1 here / Theorem R of constructor B | both correct; **neither form is the best one: use the common form in Section 3** (statement in terms of dim span supp ν; Step 2 of B, Lemma 4 of A) |

No fatal error. Nothing here changes the status of N041, N045, N050, N058.

## 1. Step table

| Step | What I checked | Result |
|---|---|---|
| ν=0 or 0∈supp ν | h=1{0∉supp ν}h₁ in (1.0) | correct |
| Reversible chain | (1.0) with h(ν,y)e^{-\|y\|²/2}: law of (ν,X₁) = law of (ν-X₁,-X₁) under P̃=F(ν,0)P/e(1) | correct; the state is ν-X_n, the increments D_j are functions of the path, (ν-X_{j-1},D_j)_j is stationary |
| Martingale | (1.1) holds P̃-a.s. at every step because ν-X_{j-1} has the law P̃≪P | correct |
| Invariant σ-field | invariant events of a stationary Markov chain are functions of the state, 1_A(ν)=1_A(ν-y) for ν-a.e. y | correct; for lattices the state is constant and the D_j are still random, so Σ must be defined with D₁, as in the text. The mean of D_j⊗D_j has the same limit Σ as that of Ŝ_j (martingale differences) |
| Lemma 4 | ∫f_ν(x)f_ν(x-y)dx=-(a·∇)²(G*G)(y); \|h\|≤Ce^{-3\|y\|²/8}; exchange of 0 and y with a(ν-y)=a(ν) | correct; equality ⇒ (a·∇)(G*ν)=0 ⇒ invariance (ν has bounded local mass, so it is tempered) |
| H_n finite | t log⁺t convex; Ê\|log F\|<∞ since F\|log F\| is bounded; Gibbs inequality from above | correct |
| δ_n≥0, decreasing | conditional mutual information of X₁ and X_n given ν; data processing | correct |
| (2.1) under P̂=P̃(·\|A) | A∈𝓘, so stationarity and martingale property stay; Jensen for log | correct |
| Step 2, KL | δ_{n-j+1}=ÊKL(Q_j‖Q'_j) by stationarity; variational formula with an ℱ_j-measurable φ_j | correct |
| Step 2, S₁–S₄ | truncation error KMn^{1/2}n^{-3/4}Ê\|D₁\|⁴; independence of D_j and w∼Q'_j given ℱ_{j-1}; \|φ_j\|≤KMn^{-1/4} | correct |
| Step 2, joint limit | nested σ-fields, conditional variances → ηb·Σb+(1-η)b'·Σb'; stable convergence, so jointly with Σ | correct (Hall–Heyde, Theorem 3.2 and Corollary 3.1) |
| Step 2, from sums to every n | mδ_{n-m+1}≥½ηk-o(1), n'=n-⌊ηn⌋+1 runs through all large integers | correct; this gives liminf, not only limsup |
| Step 3 | H_n≥(k/2-o(1))log n; e increasing; k≥s₁ with P̃(rank Σ=k)>0 | correct for every real ρ→∞; s₁=0 included |
| (b) | tr Σ≤rank Σ≤s₁=Ẽtr Σ ⇒ Σ projection; equality case of Lemma 4 with a=Σe | correct |
| Corollary 2 | compactness of 𝒦 (closed balls), (1.0) for continuous h passes to the limit, uniform Gaussian tails; e(1)≥1/Λ prevents that all mass escapes; ν=0 with positive probability is allowed | correct; s≥⌈s₁⌉≥⌈s⌉>s |
| Lemma 5 | (i) bound T for truncated sums; (ii) nearest point, blow-up in a half-space, second blow-up | correct; if supp σ=P(σ) then s=m, m=0 included |
| Theorem 3, choice of r_n | first n, then h_n∈L²(μ_n), then x_n, then r_n | the norm of R_{μ_n} may tend to ∞; r_n is chosen after h_n, so it does not matter |
| Theorem 3, Claim | light set {\|y'-y\|<η}×(ρ-η,ρ), lower limits on open sets, upper limits on closed balls | correct |
| Test (not in the text) | three atoms per period on a line with weights such that the force is 0 at the scale 1 but not at other scales (n041A2_audit_code/one_scale_test.py; the constructor tested only lattices, which have no force at any scale) | s₁=0.956, 0.499, 0.083, 0.998, 0.010, always ≤1; nδ_n→½ (0.5008, 0.5011, 0.527, 0.5008 at n=300; slowly for the last one); inequality (1) of Section 3 holds |

## 2. Issues and fixes (no fatal issue)

**F1 (to be fixed wherever the result is summarized). Equality in (a) does not characterize flat measures.** The short description "liminf 2log e(ρ)/log ρ≥⌈s₁⌉, equality only for flat measures" is false. The text itself is correct: rigidity needs liminf≤s₁, not liminf=⌈s₁⌉. *Example:* ν=counting measure on aℤ^k. It is unimodular (ν-y=ν for y∈aℤ^k, and aℤ^k=-aℤ^k), has no force at any scale, liminf=k, and s₁=k·σ(a) with σ(a)=Σ(an)²e^{-a²n²/2}/Σe^{-a²n²/2}, which takes every value in (0,1). For s₁∈(k-1,k) we have liminf=k=⌈s₁⌉, and ν is not flat. The example shows at the same time that (a) is sharp for every s₁. *Fix:* "…≥⌈s₁⌉ (sharp: lattices); and if the lower limit is ≤s₁, then ν is flat."

**F2 (to be fixed; Remark (2) and Section 8). "The growth bound at large scales cannot be omitted, by the same example".** The midpoints of the edges of ℤ^D show this only for some large s. *Fix (complete):* "For every s∉ℤ, k=⌈s⌉≤d: choose a with kσ(a)=s and let μ_R be the counting measure on aℤ^k∩[-R,R]^k. As R→∞ the force energy is o(μ_R(ℝ^d)) (only points near the boundary contribute), the effective dimension tends to s, the mean density has a positive limit, but μ_R(B(x,r)) is of the order r^k for 1≤r≤R. So δ(s,d,Λ)→0 as Λ→∞, and the growth bound for large r is needed for every s."

**F3 (to be fixed; missing credit for Theorem 1).**
(a) *The same statement for measures without force at all scales is known:* Jaye–Nazarov–Tolsa, arXiv:1612.04754, Lemmas 4.3 and 4.4 (after Mattila–Preiss): if ν is φ-symmetric and supp ν spans a k-dimensional space, then ν(B(0,R))≥cR^{k-ε}. Theorem 1 is the one-scale version, in the mean.
(b) *The same principle in geometry:* P. Li, L.-F. Tam, J. Differential Geom. 29 (1989), 421–425: on a complete manifold with Ric≥0 and V(r)=O(r^k) the space of linearly growing harmonic functions has dimension ≤k+1; the case of equality: Cheeger–Colding–Minicozzi, Geom. Funct. Anal. 5 (1995), 948–954. Here the coordinates are the harmonic functions of linear growth.
(c) Benjamini–Duminil-Copin–Kozma–Yadin (arXiv:1111.4853), Theorem 3: E|B(n)|≤Cn^d and diffusive behaviour exclude non-constant *sublinear* harmonic functions. The entropy method is theirs; the bound with the sharp constant k/2 is not in that theorem.
(d) J. R. Lee, *Spectral dimension, Euclidean embeddings, and the metric growth exponent* (Israel J. Math., 2023), Theorem 1.3: for reversible random networks the growth exponent of every embedding with finite second moments is at least the spectral dimension. Related (growth from below), different hypothesis.
(e) Constructor B's Theorem R (`one_scale_rigidity.md`, complete at 19:45 PT) and this Theorem 1 (20:00 PT) are two independent proofs; the question is due to B.
(f) (1.0) is the *Mecke equation*; "unimodular" means that ν is a Palm version of a stationary random measure (J. Mecke, Z. Wahrsch. Verw. Gebiete 9 (1967), 36–58, Satz 2.5; mass-stationarity: G. Last, H. Thorisson, arXiv:0906.2062, Theorem 6.3). Satz 2.5 is also the exact reference that is missing in B's Step 4.
(g) Related, not overlapping: A. Pigati, *Gaussian rigidity and width of measures* (arXiv:2610.20385, October 2026): Gaussian densities that are constant on the support up to o(R^{-2}) as R→∞, together with one flat blow-down, force the support into a plane (deterministic, all large scales). It should also be cited next to Theorem 3 of `constructor_A.md`, whose step (3.2) is a statement of this kind.

**F4 (cosmetic).** (i) In the proof of Theorem 3 the set E_n need not be shown to be measurable; positive outer measure is enough. (ii) Lemma 5 is known in this generality: Vihtilä, Theorem 5, with Jaye–Nazarov I, Lemma 7.1 (sheet N052, Section "Previous results"); say so, and keep the proof as a self-contained one. (iii) In Step 2 say that n^{-1}Σ_{j≤m}D_j⊗D_j and n^{-1}Σ_{j≤m}Ŝ_j have the same limit. (iv) Theorem 1(a) for s₁=0 is trivial; k≥1 in Steps 1 and 2.

**F5 (recommended; Theorem 3). A cleaner and stronger form (packing), same proof.** Call (x,r), x∈supp μ, r>0, *rigidly dense* if μ(B(x,r))≥ε₀r^s and ∫_{B(x,2r)}∫_{r/L}^r1{μ(B(y,ρ))<ε₀ρ^s}(dρ/ρ)dμ(y)<cμ(B(x,r)).
> **Theorem 3'.** Let 0<s<d, s∉ℤ, Λ≥1, 0<ε₀≤1. There are L, A>1 and c, δ>0, depending only on s, d, Λ, ε₀, such that for every finite μ with μ(B(x,r))≤Λr^s for all balls:
> (α) for every rigidly dense (x,r) there is a Lipschitz φ with supp φ⊂B(x,Ar), |φ|≤A, Lip φ≤A/r, ∫φdμ=0 and |⟨Rμ,φ⟩|≥δr^s;
> (β) if R^s_μ is bounded on L²(μ), then ∬1{(x,r) rigidly dense}(dr/r)dμ(x)≤C‖R^s_μ1‖²_{L²(μ)}, C=C(s,d,Λ,ε₀).

*Proof.* (α) Otherwise there are counterexamples μ_n, (x_n,r_n) with L=A=n, c=δ=1/n. The rescaled measures ν_n satisfy |⟨Rν_n,ψ⟩|≤1/n for all ψ with supp ψ⊂B(0,n), |ψ|≤n, Lip ψ≤n, ∫ψdν_n=0; the rest is word for word the end of the proof of Theorem 3. (β) For k∈ℤ let {x_i} be a maximal 2^{-k}-separated subset of {x: (x,r) rigidly dense for some r∈[2^{-k},2^{1-k})}, r_i the radii, φ_i as in (α). The functions 2^{ks/2}φ_i (all k, i) form a Riesz family: Σ2^{ks}|∫fφ_idμ|²≤C‖f‖² (Jaye–Nazarov, arXiv:1309.6661, Lemma 5.1). With f=R^s_μ1 (weak limit): Σ_{k,i}r_i^s≤Cδ^{-2}‖f‖². The balls B(x_i,2^{-k}) cover the set of level k and have measure ≤Λr_i^s. ∎
Theorem 3 is (α) together with Lebesgue points of R^s_μ1: ∫φ(h-h(x))dμ=o(r^s). No statement "for almost every x" and no boundedness of R is needed in (α). The method is that of Jaye–Nazarov II, Section 7 (there for the failure of weak convexity); so the credit is theirs.

**F6 (to be fixed; Section 8, sheet text).** (i) Add 0<ε₀≤1. "near every dense ball" → "near every small dense ball around μ-almost every point". Better: state (β) of F5, "the dense balls without a positive proportion of light balls satisfy a packing condition". (ii) After "The growth bound at large scales cannot be omitted" add "(lattices)". (iii) Say that Vihtilä's theorem is the qualitative form of (i): the lower density is 0 almost everywhere. *Derivation, not in the text:* if the lower density is >ε₀ on a set of positive measure, then there are a set G', μ(G')>0, and r₀>0 with μ(B(y,ρ))≥ε₀ρ^s for y∈G', ρ<r₀; at a density point x of G' the left side in Theorem 3 is ≤log L·μ(B(x,2r)∖G')=o(r^s), but the right side is ≥cε₀r^s.

**F7 (remark). What is Gaussian and what is not.** The growth part of Theorem 1 does not need the Gaussian kernel. Let g>0 be even with ∫g dν≤Λ' and ∫yg(y)dν(y)=0 almost surely, and E∫(|y|⁶+|log g(y)|)g(y)dν<∞. Then Section 3 below, with p(x,dy)∝g(x-y)dν(y), gives liminf 2log e(ρ)/log ρ≥ess sup dim span supp ν. Only the comparison with s₁ (Lemma 4) uses that y⊗y·g=g·I+∇²g for the Gaussian.

## 3. Which form for a paper? A common form with a complete proof

Both texts prove the same thing in different coordinates. In the notation of A: rank Σ(ν)=dim span supp ν (Step 3 below; this is in B, not in A). With it A's inequality (2.2) becomes the natural statement (i), which contains A's (a) and B's (a), and Lemma 4 gives (ii), which contains A's (b) and B's (b).

> **Theorem.** Let ν be unimodular, almost surely ν(B(x,1))≤Λ for all x, P(ν≠0)>0 and ∫ye^{−|y|²/2}dν(y)=0. Put V(ν)=span supp ν, k(ν)=dim V(ν), F(ν)=∫e^{−|y|²/2}dν, e(ρ)=E∫e^{−|y|²/(2ρ)}dν, Q=F·P/e(1), s₁=e(1)^{−1}E∫|y|²e^{−|y|²/2}dν.
> (i) liminf_{ρ→∞}2log e(ρ)/log ρ≥ess sup k(ν).
> (ii) s₁≤E_Q k(ν), with equality if and only if almost surely ν=0 or ν=c·ℋ^{k(ν)}|_{V(ν)}.

*A's Theorem 1:* (i), (ii) and k∈ℤ give (a); if the lower limit is ≤s₁, then s₁≤E_Qk≤ess sup k≤s₁, so (ii) gives (b). *B's Theorem R:* if the upper limit is ≤γ, then k≤γ; if also s₁≥γ, then s₁=E_Qk=γ. *Sharpness:* lattices (F1).

*Proof.* **0.** Chain X_n, D_j, 𝓘 as in A (Preliminaries), under Q. For y∈supp ν: V(ν−y)=V(ν), since 0,y∈supp ν. It is enough to show (i') liminf≥E_Qk(ν): for P(k(ν)=k)>0 apply (i') to P(·|k(ν)=k); this law is unimodular, satisfies the hypotheses, and its e is ≤e/P(k(ν)=k).
**1. (B)** p_n(x,·) = density of n steps with respect to ν, H_n=−E_Qlog p_n(0,X_n), I_n=E_QKL(p_{n−1}(X₁,·)‖p_n(0,·)). log p₁(0,X₁)=−|X₁|²/2−log F is integrable (F|log F| is bounded), H₁=s₁/2+E_Qlog F. By stationarity and induction H_n=H_{n−1}+I_n (n≥2). Gibbs' inequality with the weight |y|²/(2N) and E_Q|X_N|²=Ns₁ give H_N≤s₁/2+E_Qlog F_N, F_N=∫e^{−|y|²/(2N)}dν. Hence
(1) Σ_{n=2}^N I_n=H_N−H₁≤E_Qlog(F_N/F)≤log(e(N)/e(1)).
**2. (B; no central limit theorem)** Σ₀(ν)=E_Q[X₁⊗X₁|ν], A=E_Q[X₁⊗X₁|𝓘], V_n(ν)=E_Q[X_n⊗X_n|ν]=Σ_{j<n}𝒫^jΣ₀ (martingale; 𝒫 = operator of the chain on L²(Q)); V_n/n→A in L² by the mean ergodic theorem. For ε>0 let B=A+εI, θ=n^{−1}B^{−1}X₁, ψ(u)=max(−1,min(u,1)). The variational formula with y↦ψ(θ·y), |ψ(u)−u|≤|u|³, e^u≤1+u+u²/2+|u|³ (|u|≤1), ∫y p_{n−1}(X₁,dy)=X₁, ∫y p_n(0,dy)=0 and E_Q|X_n|⁶≤Cn³ give
nI_n≥E_Qtr(B^{−1}A)−½E_Qtr(B^{−1}(V_n/n)B^{−1}Σ₀)−C_εn^{−1/2} → E_Qtr(B^{−1}A−½B^{−1}AB^{−1}A),
and with ε→0: liminf nI_n≥½E_Q rank A.
**3. (B)** D₁∈V(ν), so range A⊂V. If Π is the projection onto ker A, then E_Q|ΠX₁|²=E_Qtr(ΠAΠ)=0, so Πy=0 for ν-a.e. y and V⊂range A. So rank A=k(ν); with (1) and since e increases, (i') follows.
**4. (A)** Lemma 4 of A gives A≤I. So s₁=E_Qtr A≤E_Q rank A=E_Qk(ν). In the case of equality tr A=rank A, so A is the projection onto V(ν); Lemma 4 with a=A(ν)e is an equality, ν is invariant under V(ν) and carried by V(ν), so ν=c·ℋ^k|_V. The converse is a computation. ∎

*The proof gives more:* by (1), E_Qlog F_N≥(½E_Qk(ν)−o(1))log N, a bound for the typical (not only for the mean) growth.

**Comparison, point by point.**

| Point | A (`constructor_A2.md`) | B (`one_scale_rigidity.md`, Theorem R) | Better |
|---|---|---|---|
| Hypotheses | ν(B(x,1))≤Λ for all x; lower limit | F≤Λ, upper limit ≤γ | equivalent bounds; the lower limit is the right one |
| Conclusion | growth ≥⌈s₁⌉ | dim span supp ν≤γ | common form (i), (ii) |
| Entropy from above | with respect to Fν, error C | with respect to ν, exact inequality (1) | B |
| Entropy from below | m=⌊ηn⌋ steps, truncated test functions, central limit theorem, monotone δ_n (one page) | one step, mean ergodic theorem (six lines) | B |
| Σ≤I | Lemma 4, elementary, with the case of equality | Mecke's theorem and Bochner–Schwartz | A |
| Rigidity | equality in Lemma 4 | second use of the Palm formula, rotation of V | A |
| Finite measures | Corollary 2 | – | A |

I read B's proof as well: Steps 0–3 are correct. Steps 4 and 5 are correct in outline but quote Mecke's theorem without an exact reference (it is Satz 2.5, F3(f)); with Lemma 4 they are not needed. **Recommendation:** one theorem (the common form), Corollary 2, F1 and F2 as examples, both constructors credited; for integers s the companion of Corollary 2 (below); Theorem 3 in the form of F5, as a separate remark with credit to Vihtilä and Jaye–Nazarov.

*Companion of Corollary 2 for s∈ℤ (same proof, with (b) instead of (a)).* Let 1≤s≤d be an integer, Λ≥1, ε>0, and let dist be a metric for the vague topology on 𝒦={ν: ν(B(x,r))≤Λr^s for all x and r≥1}. There is δ=δ(s,d,Λ,ε)>0 such that every μ with the hypotheses of Corollary 2 and with force energy <δμ(ℝ^d) satisfies ∫dist(μ−x,{cℋ^s|_V: c≥0, dim V=s})dμ(x)≤εμ(ℝ^d). (A limit law has s₁≥s and growth exponent ≤s, so it is flat by (b).)

## 4. The points that decide the validity

1. *Growth for every large ρ.* In A the lower bound is proved for sums Σ_{j≤⌊ηn⌋}δ_{n−j+1}; it passes to every single δ_n because δ_n decreases (I(X₁;X_{n+1}|ν)≤I(X₁;X_n|ν) by the Markov property). In B it is proved for every I_n directly. In both cases log e(N)≥Σ_{n≤N}(k/2−o(1))/n−C for *every* N, so the lower limit is controlled.
2. *Non-ergodic laws.* Σ (or A) is random. Conditioning on an invariant event of positive probability changes e only by a factor; this is where "ess sup" instead of a mean comes from. Example: a line with probability p and a plane with probability 1−p; s₁ is not an integer, the growth exponent is 2=⌈s₁⌉.
3. *Corollary 2.* The limit law can only fail to be admissible if mass escapes (excluded by e(1)≥1/Λ) or if second moments are lost (excluded by ν(B(x,r))≤Λr^s for r≥1, uniformly). The bound e(ρ)≤CΛρ^{s/2} for all ρ≥1 is inherited. Without the growth bound at large r the conclusion is false for every s∉ℤ (lattices, F2).
4. *Theorem 3.* The order is: n (that is L=n, c=1/n) → μ_n → h_n → x_n (in the exceptional set, Lebesgue point of h_n) → r_n. Only after that the limit is taken. The limit measure has growth Λ and satisfies the weak equation; no L²-bound is used for it, and Lemma 5 does not need one (its step (i) derives the bound of the truncated sums from regularity).

## 5. Relation to the sheets; novelty

(1) None of the statements answers N041, N045, N050 or N058, and the text says so. Theorem 1 concerns a force at one scale; the Riesz field is a sum over all scales, and the central step (increments with finite second moment) fails for it. Theorem 3 is a quantitative form of a known necessary condition for a counterexample to N045.
(2) *Theorem 1 / Theorem R / common form:* I found no such statement for random or finite measures (short search on 29 December 2026: entropy method, stationary random graphs, mass-stationary measures, Gaussian rigidity); known analogues are listed in F3 and must be cited, above all Jaye–Nazarov–Tolsa (Lemma 4.4) and Li–Tam. *Corollary 2:* not found; new as far as I can tell. *Theorem 3:* known ingredients and method (Vihtilä 1996; Jaye–Nazarov II, Section 7); the explicit statement was not found; minor. In Tolsa's papers I know only results for principal values (Ruiz de Villa–Tolsa) and for codimension one, none on the frequency of light balls.
Not checked: Section 5 of the target (heuristics M1–M6, bridge formulas), the numerical outputs. Blind reports were not opened.
