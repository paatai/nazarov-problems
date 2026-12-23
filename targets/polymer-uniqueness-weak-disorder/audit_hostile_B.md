Curated by Paata Ivanisvili

# Hostile audit B of `constructor_A2.md`, `constructor_A3.md`, `constructor_A4.md`, `constructor_A5.md` (problem N214)

Audited files (unchanged during the audit):
A2 = `constructor_A2.md`, md5 4af7a80ea285b92c0f114df952868405 (whole L² region; reduction to (W1)–(W3));
A3 = `constructor_A3.md`, md5 1fd373a2508a717f1d87fad0b6ae8c42 ((W1)–(W3) for every β < β_c);
A4 = `constructor_A4.md`, md5 15148269bd346e1e5a4cb717be70ba7f (Z^d, continuous time, all velocities);
A5 = `constructor_A5.md`, md5 02763f17d3cee26ffe3cc6e7f8e82159 (Poisson environment, β > 0).
[A] = `constructor_A.md` (audit A). Started 00:13 PT, final version 00:47 PT, Tuesday 22 December 2026. No `blind_*` file of these parts was opened before this report was final.

## 1. Verdict

| Item | Verdict | Remarks |
|---|---|---|
| **A3, Theorem 7** (p* ≥ 1+2/d; strict for β < β_c) | **VALID** | known on Z^d; credits have to be corrected (Section 6) |
| **A3, Theorem 8** ((W1)–(W3) for β < β_c) | **VALID** | one trivial restriction of a supremum (F5) |
| **A3, Theorem 9** | **VALID** | from Theorem 8 and A2, Theorem 6(a) |
| **A2, Theorem 6(a)** (reduction to (W)) | **VALID** | every step derived again (Section 3) |
| **A2, Theorems 6(b), 5** | **VALID** | |
| **A4, Theorem 10** | **VALID** | the L² region of velocity 0 is an L² region for every tilt: correct in continuous time |
| **A5, Theorem 11** | **VALID** | Reitzner's theorem is quoted and used correctly |
| Text around the theorems, sheet texts | VALID WITH FIXES | F1–F8 (Section 8); none concerns a proof |
| Novelty | main theorems NEW AS FAR AS WE CAN TELL | Section 6; several ingredients of A3 are known and not credited |

No error was found in any proof. **Status:** the source names no class of forcings for the conjecture; for the weak-disorder case it names the parabolic Anderson model as the setting of the proof. In this setting (A4, independent Brownian motions as in the sequel of the source), and for the Hamilton–Jacobi equation on R^d with Gaussian forcing that is white in time and of finite range in space (A3), nothing is missing. I recommend **"solved", with the class of forcings in the same sentence** (Section 7).

## 2. A3, line by line

**(T1)** R ≥ 0 and 0 ≤ Φ ≤ 1 give d⟨Z[Φ]⟩ ≤ d⟨Z⟩; Burkholder–Davis–Gundy for continuous martingales holds for all exponents, Doob for p > 1. **(T2)** needs only A2, Lemma B1 and translation invariance. **(T3)** P_ϑ is a Markov operator; Nelson: q−1 ≤ (p−1)/ϑ². So β²(p*(β)−1) is nonincreasing in β.

**Lemma 1.** (Z_t−K)^+ is a uniformly integrable submartingale closed by (Z_∞−K)^+; λ₀−K ≥ ¾λ₀; the strong Markov property at σ_n uses the continuity of the kernel in all parameters. Correct.
**Lemma 2.** For p > p*: (1−C_p^pu^pP(\barσ_u<∞))E\bar Z_T^p ≤ u^p while E\bar Z_T^p → ∞. Correct; C_p stays bounded as p ↓ p*.
**Lemma 3.** The first pair (n,z) is 𝒢_n-measurable, one unit of time separates it from the third factor, the laws of the last two factors do not depend on (n,z). g(u) = ½ζ(u/c₀) is supermultiplicative, and g(u)^k ≤ g(u^k) ≤ C_pu^{−kp} gives g(u) ≤ u^{−p}. Correct.
**Lemma 4.** The covariance of Z^{x,0}_{T₁}, Z^{x',0}_{T₁} decays like a Gaussian in x−x' for fixed T₁. Correct.
**Lemma 5.** (4.2): if at time \barσ_u no cube carries a fraction η of the mass, doubling has probability ≤ 2^{−q−1}; for u ∈ 𝒱 this leaves half of the probability to be used. The constants do not depend on u. The gaps: 2^{(q−p*)j} ≤ C because q > p*. (b) follows by iterating Lemma 3. Correct.
**Proposition 6.** The interval for α is non-empty exactly if p* < 1+2/d; the exponents were also checked numerically. P(A_n^c) → 0 needs only moments of order p₁ < p*. In the size-biased picture the block (t_i+1,t_{i+1}) of the noise is independent of the past and of X, and the unit of time before it makes the position of X in its cube uniform up to a constant; so P(O_i | past) ≥ cE[\bar Z_m;\bar Z_m ≥ n^α] ≥ cn^{−α(ζ'−1)}, and there are ≥ n/(C ln n) blocks. Contradiction to E[Z_n;A_n] → 1. Correct.
**Theorem 7.** For β < β' < β_c: p*(β) ≥ 1+(2/d)(β'/β)² > 1+2/d. Correct.

**Proposition 7.** (4.3): the density of the bridge on [0,T/2] is p_{T/2}(x)/p_T(0) ≤ 2^{d/2}. For pairs that do not meet in the slice the slice factor has mean exactly 1, because R vanishes outside the range; so E U₁^{p/2} ≤ E𝒴^p. If two paths meet in the slice, one of them moves by κ√T/4 there, or both are in a common box of side 2κ√T at time aT. All restricted partition functions are compared with those of a *fixed* horizon k by (4.1); order of the limits: T → ∞, k → ∞, ℛ → ∞, then δ → 0. Correct. The recursion g_T ≤ C_δ+½g_{T/2} closes.
**Lemma 8, (4.4), (4.5).** Σ_zE sup_rZ_r(Q_z)^p ≤ Ck^{−dp/2+d/2} = Ck^{−χ}, χ = d(p−1)/2 > 1 by Theorem 7: this is the only place where p > 1+2/d is used, and it gives the polynomial rate. At the end r → T−τ only ∫_{Q_z}H_r is used, so the singular kernel does no harm. Correct, with F5. (W2) even holds in L^p.
**(W3).** I derived the argument again in the form of a Riccati inequality: with G(γ) = −E ln F_n(γ), G' = γE𝒪_γ, the Poincaré inequality and P(F_n(γ) ≥ ½) ≥ c₁ give G' ≥ c₁G²/(4γ) as long as G ≥ 2 ln 2. A solution of this inequality blows up in finite time; as it exists up to β' > β₁, G(β₁) is bounded, uniformly in the law 𝐏 and in n. So E𝒪_γ is bounded for some γ ∈ [β,β₁], isoperimetry gives a sub-Gaussian lower tail at γ, and convexity of x ↦ x^{−q} brings it down to β. The bound c₁ needs only a p-th moment, p > 1, at β' < β_c. Correct. (Numerical test on a small polymer: Section 10.)

**β_c.** It is defined by uniform integrability. This is the usual critical value: if Z_∞ > 0 with positive probability, then E[Z_∞|𝒢_T] = Z_T·E Z_∞ and E Z_∞ > 0, so the martingale is uniformly integrable; hence Z_T → 0 almost surely for β > β_c.

## 3. A2, line by line

**Lemma B1.** For bounded time gaps all moments, positive and negative, are finite for every β; the windows and densities of [A], Lemma 3(d) are used without smallness of β. **Lemma B2.** Only the first moments of 𝒵 and 𝒵^{−1} at integer times are used; Σ_{k<l}(1+|k|+|l|)^{−4} < ∞; the Cauchy–Schwarz inequality for the lower bound. **Lemma B3.** ρ_k ≤ 1.05/2.05; 5.5·2^{0.55}+1 = 9.05 < 10; the bound is uniform in T', because the errors form a convergent series over the scales 2^kT. **Lemma B4.** With T ≥ A₀𝒩⁶ the Gaussian quotient (4.1) is constant up to e^{O(1)} on U. **Lemma B5.** The value at a later time k > t gives the domination. All correct; these lemmas are deterministic on one event.

**What replaces high moments (Section 4.2).** The attack was: a union bound over polynomially many parameters with a p-th moment, p > 1, only. There is none. The parameters are treated as follows.
- *Starting points x* (all of them, all T' ≥ 4T): no union bound. Every quenched polymer passes the levels −L_N,…,−L_0; outside the event 𝓑_T all of them, up to a fraction CT^{−c₂/4}, are at good points of *one* level i, and there K is constant up to 1+O(T^{−c₃}) by Lemma B7. The event does not depend on x.
- *Velocities:* the net V_T has T^{d/4} points; the probability of 𝓑_T is T^{−C'} for any C', because the bad events of M separated groups of levels are multiplied.
- *Points z at time l−T:* a first moment of the integral over |z| ≤ T² (Lemma B10): T^{2d−nc₂}.

*Lemma B6.* Badness of z at level j is measured against Θ^e_{j−1}, which belongs to 𝓕_{j−1}; D_j, A_j, B_j, 𝒵^w_z use only the noise between the levels j and j−1. So conditionally on 𝓕_{j−1} Markov's inequality gives P(bad) ≤ CT^{−c₁}, and Hölder's inequality with ‖𝒵^w_z‖_p ≤ C gives T^{−c₂}, c₂ = (1−1/p)c₁. This is the only use of p > 1, and any p > 1 is enough. It also works if Θ^e_{j−1} is concentrated at one point: the point is then independent of the noise in the window.
*Lemma B7.* The density ratio was derived again by hand and tested (error 10^{−13}): exponent −|ω−ζ|²/(2ℓ_j)+|ζ|²/(2(L_j+t_e)), so O(T^{2ϵ}(L_{j−1}/L_j)^{1/2}).
*Lemma B8.* Jensen's inequality for the probability measure Θ^e_{i−1}|_{𝕋}/mass and (W3): a lower bound relative to 𝓩^e_{i−1}.
*Lemma B9.* {i exceptional} ∈ 𝓕_{i+n}, and i_{r+1}−1 = i_r+n: the successive conditioning is correct. *Lemma B10.* The path meets the levels from the past to the present, the conditioning goes from the earliest noise to the latest: correct.
*Proposition B11.* (α) With L_j ≤ T^{1/2} the difference |v'−v| ≤ √dT^{−1/4} moves the line by ≤ CL_j^{1/2} only. (γ) The decomposition at the smallest good level above i covers all cases; (β) covers n bad levels in a row. The same i serves all x, T' and both end points. (δ) A_i(z) cancels. The order of the constants (c₁, c₂; M, C₅, n, N; then ϵ; then T_*) was checked for three choices of (p,θ,α,C').

**Sections 4.3, 4.4.** The Cauchy property along T = 2^k is uniform for |v'| ≤ ϖ and all real T'; Lemma B4 gives (K2), (K3) of [A], Theorem D, whose proof allows any exponent m. In (vi) the exceptional set of w has measure ≤ k^{−2m'−6}, and the crude bounds are k^{m'+1}; T(ω) is uniform in the base time |l| ≤ T^{1/α}. The same β serves all σ < 1. Correct.
**Section 4.6.** (a)–(e), (W1)–(W3): correct; φ ≥ 0 is used in (a) and in E[F²𝒪].

*Remark (mine): φ of any sign.* For β ≤ β₁(d,φ) of [A] hypothesis (W) holds for φ of any sign, with p = 2, θ = 1/8: (W1) is [A], Lemma 3(a); (W3) is [A], Lemma 5; (W2) is [A], Lemma 3(c) together with ‖Z^{±,τ}_a−Z^{±,τ}_{a'}‖₂ ≤ C|a−a'|^{1/4}, which follows as [A], Lemma 3(b) with the window min(τ,1/|a−a'|). So by Theorem 6(a) also for φ of any sign one small β works for all σ < 1; the dependence of β₀ on σ in [A], Theorem 2 disappears.

*Remark (mine): what is contained.* Under (W): (1) for fixed b and all Ψ = o(|x|), convergence in probability as t → ∞ (stationarity and (v), as in audit A). (2) Item (B) of the sheet, without the assumption that u does not anticipate the noise: if u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}dx only almost surely for each s < t, y, then ũ(y,t) = ∫u(x,−n)Z^{y,t}_{x,−n}dx does not depend on the integer n > −t, almost surely for all (y,t); it is finite (bounded quotients of kernels for a later end time) and a positive global solution, and (iv) applies. (3) The local limit theorem of item (C) for β < β_c.

## 4. A4, line by line

**(R4), the main claim.** The i-th coordinate of X^λ−X̃^λ jumps by +1 and by −1 at rate (e^{λ_i}+e^{−λ_i})/(2d) = ς_i each. So P(X^λ_r = X̃^λ_r) = ∏e^{−2ς_ir}I_0(2ς_ir), which decreases in every ς_i, and ς_i is minimal for λ = 0. For d = 3: G_λ = 0.758, 0.728, 0.491, 0.075 for λ = 0, (½,0,0), (1,1,1), (3,3,3). The potential is white in time, so its normalisation does not depend on the number of jumps. Hence β²G < 1 is the exact L² condition for λ = 0 and implies it for all λ, with uniform constants. Correct. (In discrete time a tilt makes the steps less random, collisions become more likely, and the claim would be false.)
**(R1)–(R3), (R5), (R6), (4.1)–(4.3)** were derived again and tested with exact Bessel formulas for |λ| ≤ 5, t ≤ 1000: all hold uniformly; (R3) with the exponent min(j²/(8ςt),|j|/2).
**Lemma L1.** For two bridges with any displacement D one gap is ≥ T/(n+1), and its factor is ≤ C(n+1)^dp^λ_T(D)² for λ = λ(D/T); the other factors are collision probabilities of the tilted walk. So the moments are uniform in D. Correct; (W2) is needed, and proved, for bounded velocities of the partition functions only.
**Lemma L2(a).** M_i is dominated by a Poisson variable with mean (T/2d)² (likelihood ratio); the affine change of time has the density (T/T')^N up to normalisation. Correct.
**Lemma B7 on the lattice.** Since bridges do not depend on the tilt, the first factor is evaluated at the mean up to O(L_{j−1}^{1/2}T^ϵ), where the additive error C/(ςt) of (R2) is a relative error (ςt)^{−1/2}; the second factor is an exact exponential. Tested: |log ratio| ≤ 2.6 times the claimed order for T = 10³, 10⁴, 10⁵.
**From lattice points to real velocities.** The quotients at x ∈ Z^d, v' = −x/T', form a uniform Cauchy family in (T',v'); the limit is continuous in v, and every v ∈ R^d is a limit of admissible v'. In (iii) the measures ν_T live on T^{−1}Z^d and converge weakly on R^d; the kernels converge uniformly on compact sets. Tightness: (4.2) gives e^{−(t'−t)|v|/2} instead of a Gaussian, uniformly in T ≥ T₀; this is enough because all other factors are polynomial in |v|. Correct.
**(vi).** There are only T^{dϵ} points w; for |w| > T^ϵ the factor (C/min(|w|₁,T'))^{|w|₁} beats everything. Correct.

## 5. A5, line by line

**Convexity.** Reitzner's Theorem 1.1 (Electron. Commun. Probab. 18 (2013), no. 96) holds for *every* measurable set 𝓑 of finite counting measures and every Poisson process with finite intensity measure; the name "convex distance" refers to the supremum over weights α ≥ 0, ∫α²dη ≤ 1. The definition of η∖ξ with multiplicities agrees. What has to be shown is a lower bound of the distance from η ∈ 𝒜 to 𝓑 = {𝓩 ≤ ε} with *one* weight for all ξ ∈ 𝓑, and α = h_η/(4K)^{1/2} does it: 𝓩(ξ) ≥ 𝓩(η∧ξ) by monotonicity (β > 0) and 𝓩(η∧ξ) = 𝓩(η)E^{μ_η}e^{−β(η∖ξ)(V)} ≥ 𝓩(η)e^{−β∫h_ηd(η∖ξ)} by Jensen's inequality. Correct. The truncation to finite intensity is monotone, and C₀, C₁, K do not depend on 𝐏, J. For β < 0 the first step fails, as stated.
**(W1), (W2).** The proofs in A2, Section 4.6 use the noise only through the second-moment formula, and here E[e_I(X)e_{I'}(X̃)] = e^{λ²|D|}. Correct.
**Crude bounds.** One unit time step is bounded above by the tube of radius r_d+2√d around the bridge between lattice points (all moments, Borel–Cantelli) and below by e^{−λ}; longer steps as in A2, Lemma B2. The Chapman–Kolmogorov equation holds for every configuration, because V_{s,t} is half-open in time. No continuity in time is used. Correct.
**Integer times.** The base time, t', T, T' and the levels L_j are integers; the local windows τ_j are not, but (W2), (W3) hold for real times. Lemma P3 replaces equicontinuity by dominated convergence. In (iii) the last time k₀−1 is reached by one step of the equation. Correct. *Real times:* a solution for all real times is determined by its restriction to Z, so uniqueness and classification carry over; (vi) is proved along integers.

## 6. Literature: quotations and novelty

Read for this audit: Junk–Lacoin, arXiv:2611.02998v1, Sections 1, 2; Junk–Lacoin, arXiv:2405.04335v3 (Comm. Math. Phys. 406 (2025), no. 3, Paper 48), Section 2 up to Corollary 2.11; Junk–Lacoin, arXiv:2612.34815v1 (21 December 2026), Section 1, Section 11 (statements), Appendix C; Junk, arXiv:2307.05097v3 (J. Eur. Math. Soc. 2025), the statements of Section 1 and the appendix on hypercontractivity; Junk, arXiv:2105.03107 (Comm. Math. Phys. 389 (2022)), Theorem 1.1; Junk–Nakajima, arXiv:2410.06801 (Probab. Math. Phys. 6 (2025), 819–856), Section 1.2 and Section 2; Bazaes–Mukherjee, arXiv:2212.06029, Section 1; Bazaes–Lammers–Mukherjee, Probab. Theory Related Fields 190 (2024), 753–801 (arXiv:2211.08996v3), Sections 1, 2.3; Lygkonis–Zygouras, arXiv:2005.12706, Theorem 1.2, Propositions 4.1, 4.2; Reitzner, arXiv:1306.0693, Section 1; the source, Section 1; arXiv:2605.23222, Sections 1, 2; the abstract and setting of arXiv:2605.09377. Cosco–Nakajima, arXiv:1903.00997, and the survey of Comets–Cosco, arXiv:1805.10899, were searched for lower tails and global solutions. 44 queries of the arXiv interface, two web searches.

**Quotations.** Correct: p* ≥ 1+2/d on Z^d (Junk for bounded, Junk–Lacoin, Corollary 2.8(ii), for general environments); Theorem 1 and display (21) of arXiv:2611.02998. **To be corrected:**
1. *"The critical point depends on the velocity (Junk–Lacoin, Section 1.3)"* (A3, Section 5; A4, Section 1). The source says "we *believe* that the critical point β_c(α) … satisfy β_c(α) < β_c for every α ≠ 0". It is an expectation, for discrete time.
2. *Strict inequality p*(β) > 1+2/d for β < β_c.* On Z^d now proved for general environments: arXiv:2612.34815, Proposition 1.1 and Theorem 11.1(v) (for Gaussian weights also directly, Proposition C.1). The method, hypercontractivity, is that of Junk, arXiv:2307.05097, Theorem 1.2(ii) (weights of finite support). A3 says that it was not found.
3. *Moments in the continuous model.* Bazaes–Lammers–Mukherjee, Theorem 2.3: for every β < β_c the limit has moments of some order p > 1 and of some order −q < 0, and all negative moments in the L² region. A3, Lemma 1 (p* > 1) is therefore known. **Their Remark 4 states: "It remains an open problem to extend (2.13) [all negative moments] in the full weak disorder regime."** A3, (W3) solves this for Gaussian noise. A3 does not say so.
4. *Negative moments on Z^d.* The right reference is Junk–Nakajima, Theorem 1.2 (all negative moments if p* > 1+2/d and the environment has a concentration property), not Junk–Lacoin 2025; in the L² region Lygkonis–Zygouras, Proposition 4.2.

**What the literature contains about the main question.** Junk–Lacoin 2024–2026, Junk–Nakajima, Cosco–Nakajima and Lygkonis–Zygouras treat moments, the local limit theorem and fluctuations; none of them treats global solutions, limits of Z^{y,t}_{x,s}/Z^{0,0}_{x,s} for a fixed environment, or uniqueness. For global solutions the state is that of audit A (arXiv:2605.23222: Z^d, b = 0, small β, in probability).

| Result | Novelty |
|---|---|
| A2, Theorem 6(a), Theorem 5(ii)–(vii); A3, Theorem 9; A4, Theorem 10; A5, Theorem 11 | new as far as we can tell |
| A3, Theorem 7 | known on Z^d; for the continuous model new as far as we can tell, as an adaptation |
| A3, (W1), (W2) for β < β_c | adaptation of Junk and Junk–Lacoin; the polynomial rate for every single pair of end points is new as far as we can tell |
| A3, (W3) for β < β_c | new as far as we can tell for the continuous model; answers a question of Bazaes, Lammers and Mukherjee; the proof by the differential inequality was not found |
| A5, Lemma P1 | new as far as we can tell for this model; method of Talagrand and Carmona–Hu |

**By-products for other sheets.** (1) The answer to Remark 4 of Bazaes–Lammers–Mukherjee (statement: Section 9). (2) N215: (W2) gives, for every β < β_c, the tilted factorization at all end points in L^p, 1+2/d < p < min(2,p*(β)), with a polynomial rate and with factors on the disjoint windows of length √T. This settles "weak disorder beyond the L² region" for white-in-time Gaussian noise in the form with finite windows.

## 7. Is the conjecture proved in the sense of the source?

**Which class of forcings does the source name?**
- *For the conjecture itself: none.* It is stated for the random Hamilton–Jacobi equation with "ξ^ω(x,t)", a time-dependent random potential (Section 1; "In this paper we are interested only in the case of non-stationary time-dependent random potentials"). In the reference given there (Bec–Khanin 2007) I found no formal statement of the conjecture; the uniqueness results quoted there in several dimensions are for periodic forcing that is delta-correlated in time.
- *For weak disorder ("when d ≥ 3 and |β| is small"): a model.* "[I]n order to prove the uniqueness conjecture for the stochastic heat equation in the weak-disorder regime, one needs to consider the parabolic Anderson model, which is discrete in space and continuous in time. … The proof of the uniqueness conjecture itself will be published separately as well." The papers that carry this out (arXiv:2605.09377, 2605.23222; three of the four authors) take for it "a random potential given by a field of two-sided Wiener processes", independent at different sites.
- *The general form* is Bakhtin–Khanin 2018, Conjecture 1: every potential with exponentially decaying space-time correlations. arXiv:2605.23222 says that the potential "is usually assumed to be white in time" and calls whiteness in time and independence in space "purely technical conditions".

**What is proved.**

| Setting | All readings of the conjecture that are not false |
|---|---|
| parabolic Anderson model on Z^d, independent Brownian motions (the setting that the source names) | proved for all b at once, in the whole L² region, which contains all small β (A4) |
| Hamilton–Jacobi equation on R^d, Gaussian forcing, white in time, finite range in space | proved for all b at once, for every β < β_c if φ ≥ 0 (A3), for small β if φ has any sign (Section 3, remark) |
| Hamilton–Jacobi equation on R^d with Poissonian kicks, β > 0 | proved in the L² region (A5) |

"Approach each other as t → ∞" holds in probability for all sublinear Ψ, and almost surely for |Ψ| ≤ A(1+|x|)^σ, σ < 1; almost surely for *all* sublinear Ψ it is false (item (D), proved in the L² region on R^d).

**Missing for the general form (Bakhtin–Khanin):** potentials that are correlated in time. No part of the method applies directly: independence of disjoint time windows and shear invariance are used throughout. Also open, but not asked in the source: β = β_c; the parabolic Anderson model outside the L² region; repulsive Poisson points (β < 0) and other non-Gaussian forcing.

**Recommendation.** The source itself does not say "white in time". But it reduces the weak-disorder case to the parabolic Anderson model, calls the proof for this model "the proof of the uniqueness conjecture itself", and its sequel takes the model with forcing that is white in time. In this sense white-in-time forcing is the setting of the problem in weak disorder, and the status word **"solved"** is justified, if (1) the class of forcings stands in the same sentence, (2) the restatement on the sheet no longer says "Let ξ be a space-time stationary random potential" without comment, but the text of Section 9, and (3) forcing correlated in time is named as open. If the coordinator prefers to measure the result against the general form of Bakhtin and Khanin, the word is "partial". *Correction to audit A:* there I wrote that N215 would have to be treated in the same way. That is not so: for N215 the source names the class (fields whose correlations decay fast), so N215 stays partial.

## 8. Fixes (text only)

**F1** (A3, title, Sections 1, 5, 8). Replace "the whole weak disorder phase" by "every β below the critical value β_c". On Z^d weak disorder holds at β_c as well (Junk–Lacoin), so the critical point may belong to the phase.
**F2** (A3, Section 5; A4, Section 1). "The critical point depends on the velocity" → "Junk and Lacoin expect that in discrete time the critical point decreases under a tilt".
**F3** (A3, Section 6). Credits according to Section 6, items 2–4; say that (W3) answers the question in Remark 4 of Bazaes–Lammers–Mukherjee (Gaussian noise).
**F4** (A3, Section 8, item 4 of the theorem). "For some Ψ = o(|x|) this fails, see (D)": (D) is proved only for 0 < β² < β²_{L²}. In A2, Section 8, add "if β > 0".
**F5** (A3, Section 4.5, first part of (4.4)). Take the suprema over r ∈ [k,k+1]∩[τ,T−τ]; otherwise the two factors of w_r(Q_z) are not independent for the last k.
**F6** (A2, Section 1 and [A], Section 5). For φ of any sign and small β one β works for all σ < 1 (Section 3, remark).
**F7** (A4, Sections 1, 5). Add: for merely sublinear Ψ the convergence as t → ∞ holds in probability, by (v) and stationarity.
**F8** (A5, Section 8). Say that attraction as time → ∞ is proved along integers, and that uniqueness holds for solutions in real time as well.

## 9. Accepted wording (for the case that the blind reconstructions are positive)

*Head line:* "verified (passed hostile audit and blind reconstruction) --- solved for Gaussian forcing that is white in time. (a) For the random Hamilton–Jacobi equation on R^d, d ≥ 3, with forcing βξ, ξ white in time and mollified in space by a bounded kernel φ ≥ 0 of compact support, and for every β below the critical value β_c of weak disorder: on one event of probability one, for all b ∈ R^d at once and for every fixed realization of the noise, there is exactly one global solution with average velocity b, up to an additive constant, also among solutions that anticipate the noise. It attracts all solutions with data b·x+Ψ(x), Ψ of sublinear growth: almost surely if the data are given at time −T and T → ∞; in probability as t → ∞, and almost surely if |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1. (b) The same holds for the parabolic Anderson model on Z^d with independent Brownian motions, for all b, in the whole L² region, which contains all small β. The source names no class of forcings; for weak disorder it refers to the parabolic Anderson model and announces a proof for it. For forcing that is correlated in time the question is open."

*Restatement:* "The source states the conjecture for a time-dependent random potential ξ^ω without naming a class. For the weak-disorder case (d ≥ 3, small β) it refers to the parabolic Anderson model on Z^d in continuous time and announces the proof for it; in the papers that carry this out the potential is a field of independent Brownian motions. We consider this model and the equation on R^d with Gaussian forcing that is white in time and of finite range in space. The general form of the conjecture (Bakhtin–Khanin, Conjecture 1) asks for all potentials whose space-time correlations decay exponentially."

*Theorem for R^d:* the statements (i)–(vii) of A2, Theorem 5, for φ ≥ 0 and 0 ≤ β < β_c := sup{β : the variables ∫Z^{y,T}_{0,0}dy, T ≥ 0, are uniformly integrable}; for φ of any sign for 0 ≤ β ≤ β₁(d,φ). *Theorem for Z^d:* A4, Theorem 10. *Theorem for Poissonian kicks:* A5, Theorem 11, "at integer times", β > 0, (e^β−1)² < γ_d.
*By-product:* "For d ≥ 3 and every β < β_c the total mass of the continuous directed polymer in Gaussian noise, white in time and mollified in space by a bounded φ ≥ 0 of compact support, has negative moments of all orders, bounded uniformly in the length. For the limit this was known in the L² region; for β < β_c it is stated as an open problem by Bazaes, Lammers and Mukherjee (2024, Remark 4)."

*Not acceptable:* "solved" without "white in time"; "for general stationary forcing"; "in the whole weak-disorder phase" for the lattice; "at β_c".

## 10. Tests (`code_audit_B/`)

`check_A2_A3.py`: 4000 random tests of the explicit formulas (largest error 4·10^{−13}); the constants of A2, Section 4.2; G' = γE𝒪_γ, the Poincaré bound, hypercontractivity and convex order for 40 random Gaussian mixtures by quadrature; the exponents of Proposition 6 for d = 3,…,8. `check_riccati.py`: the differential inequality on a polymer with 40 steps, 6000 samples: G' = gE𝒪 within the sampling error, 4gG'/G² ≥ P(Z ≥ ½) in all cases. `check_A4.py`: exact Bessel formulas, Section 4 above. `check_A5.py`: the Laplace functional, the comparison 𝓩(ξ) ≥ 𝓩(η)e^{−β∫h_ηd(η∖ξ)} for 18000 pairs, Reitzner's inequality in a small model. `sim_lattice.py` (illustration of A4, Theorem 10 (ii); d = 3, box 96³): max−min of ln K over *all* start points x with |x| ≤ 1.5(T/3)^{1/2} falls for β = 0.5 from 0.52 (T = 4, 27 points) to 0.11 (T = 128, 3887 points), and for β = 1, where β²G = 0.76, from 0.99 to 0.21; for start points with velocity 0.25 from 0.68 to 0.07 and from 1.26 to 0.14, with different limits (β = 1: 0.78 and 0.83). The spread of ln 𝒵^{0,0}_{x,−T} over the same points does not decrease (3.2 and 6.6 at T = 128). One realization of the noise for each β.
