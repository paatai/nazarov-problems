Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N183: shock profiles at every Mach number, BGK model and finite velocity models)

- Audited: `constructor_A.md`, md5 `b511e44d9949eb1b91339e7752fcdb05`, 432 lines, read completely twice.
- Tuesday 22 December 2026, PT. Start 04:00; first full version with verdict 04:55; Section 7, the numerics and three credits added later, final 05:49.
- No `blind_*` file of the target was opened before this version was saved.

## 1. Verdict

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem 1** (BGK equation in ℝ^d, d ≥ 1, every Mach number > 1; (a), (b), (c); every real δ ≥ 0) | **VALID**; one sentence of the proof of (b) has to be corrected (F1) | new as far as I can tell |
| **Theorem 2** (finite systems with conserved fluxes and a Lyapunov function) | **VALID** | the index argument is standard; the computation of the exit set by visibility from one point I have not found anywhere |
| **Theorem 3** (discrete velocities, BGK term) | **VALID**; one hypothesis has to be moved into the statement (F2) | new as far as I can tell for general models |
| **Theorem 4** (discrete Boltzmann equation under (E); generic J) | **VALID** | new as far as I can tell for general models |

No step of a proof has a gap. The fixes are text only (F1–F6 in Section 3, the credit F7 in Section 5). The Boltzmann equation itself (hard spheres, strong shocks) is not touched; the file says so correctly.

## 2. The points named in the task

**(1) From finite velocity sets to continuous velocities.** Correct.
- *Large velocities* (Lemma 6.1): the proof uses only T ≤ Θ, which holds on the whole polytope, and the momentum flux P. It does not use a bound for ρ. Recomputed: ξ²F ≥ e^{-1}∫_0^1 M(x−τ,ξ)dτ for ξ ≥ a+2; (ξ−w)² − (ζ−w)² ≥ (ξ−a−3)² for w < ζ ≤ ξ; Σe^{-i/ξ} ≤ 1+ξ; the same with ζ ∈ [−2,−1] for ξ < 0.
- *Lower bound of the pressure* (Lemma 6.2): the identity ∫ξ((ξ−u)²F+G) = c_0 + j(u−a)² and the sign of the part ξ < 0 are right.
- *Upper bound of the density* (Proposition 6.3): Step 1 is right, constants 4r_0C_1R^{3/2} = R/8, 3/(16e) > 1/16, D(x_1) ≤ 32C_1HR^{1/2}, so κ ≤ 512C_1HR^{-1/2}. In Step 2 the regime T ≲ ε² is covered, because Lemma 5.1 is stated with s² = T+ε² and ε² ≤ 4P/ρ. Steps 3, 4: Gibbs' inequality with the weight |ξ−u|²/32s², t ≤ 4λ(t)+4, r = c_0/4C_4. The bound depends on (j,P,E,δ,H) only, not on N.
- *Velocities near 0*: the Hölder bound 1/2 for ρ, ∫G, hence for u and T, uses only |∂_xF| ≤ Γ/|ξ| and μ(|ξ|<r) ≤ 4r. Compactness of the moments is strong and locally uniform, so the limit in M[f] is immediate.
- *No splitting, no loss*: the limit has the three fluxes, and ρ(0) = (ρ_−+ρ_+)/2 is neither ρ_− nor ρ_+. Translates at ±∞ have constant entropy flux, so they are constant Maxwellians with the fluxes (j,P,E), i.e. M_− or M_+. As the entropy flux decreases and is not constant, the end states are M_− at −∞ and M_+ at +∞. There are only two possible states, so the orbit cannot break into several profiles.

**(2) Exactly two discrete Maxwellians, hyperbolicity, convergence.** Correct (Lemma 7.1). The a priori bounds of Section 6 with H = 0 exclude other rest points in the whole polytope, also those with T ≲ ε² or with large ρ. Then C¹ convergence Ψ_N → Ψ on a compact set and the invertibility of DΨ at the two solutions suffice. Numerics: for Mach 1.2, 3, 8 and the coarse grids ε = 1/2, 1/4 there are exactly two, with parameters equal to the exact ones to five digits. Hyperbolicity: the linearization is ξY′ = ΠY − Y with an orthogonal projection Π; recomputed. Numerics (ε = 1, 28 nodes, dim Λ = 53, Mach 3): 28 unstable directions at M_−, 26 stable ones at M_+, sum 54 = dim Λ + 1.

**(3) The topological argument.** Correct. Checked separately: (i) entrance and exit facets; an orbit that stays in 𝒦 for all times is positive; (ii) y_k = g_k/ξ_k lies in Λ, r(z) ∈ 𝒦^−, r = id on 𝒦^−, segments stay in 𝒦; (iii) openness of W and continuity of τ, including points with τ(z) = 0; (iv) H_*(𝒦,𝒦∖Z) = 0; (v) A is open and closed in Z if M is not connected: the chain E_1 → E_2 → … must stop because h decreases strictly and ℛ is finite; (vi) one time t_0 with φ^{t_0}(A) ⊂ S for all of A; (vii) Φ^{-1}(0) = A near A, the degree of Φ∘σ is ±1, also for dim T^u = 0. The use of a finite set ℛ is essential and is a hypothesis.

**(4) Lyapunov function and the limits x → ±∞.** Correct. In the finite system the ω-limit sets lie in the open polytope, where h is continuous. In the continuous model LaSalle's argument is done with compactness of translates; no spectral information is used, so no centre manifold appears. The sonic case u_−² = γT_− is excluded by hypothesis (there the two states coincide), and nothing is claimed for it.

**(5) (a), (b), (c), smoothness.** (a) and (c) are correct; sup T ≤ a²/4 follows from (1+δ)T ≤ a²/4 + δ sup T, with the supremum over x of the *limit* solution, which is finite. (b) needs F1. The bootstrap for ν ≡ 1 (|∂_xf_k| ≤ C|ξ|^{-1/2}e^{-c|v|²}) is correct.

**(6) General ν.** Correct: ν is evaluated on a compact set, so x(y) is a bijection of ℝ and the profile is only reparametrized. ν must not depend on v; the file says so.

**(7) Literature.** Section 5.

## 3. Required fixes (text only)

**F1 (8.6, last sentence).** (8.2) is the inequality for the entropy η of the reduced pair (F,G). This is not the entropy of f, since f(x,ξ,·) is in general not a Gaussian in v′. Replace the sentence by: "Theorem 1(b): by 8.5 all integrals converge and we may differentiate under the integral sign. As ∫(M[f]−f)(1,ξ,|v|²)dv = 0 and log M[f] is a combination of 1, ξ, |v|², d/dx ∫ξ f log f dv = ∫(M[f]−f) log f dv = −∫(M[f]−f) log(M[f]/f) dv ≤ 0. If the entropy flux were constant, then f = M[f] for all x, so ∂_xf = 0, a contradiction. For general ν multiply by ν."

**F2 (Theorem 3, last sentence).** "Velocities with ξ_i = 0 may be added without any change" holds if the velocities with ξ_i ≠ 0 satisfy the hypotheses of the theorem by themselves (this is said in 9.2, not in the statement). Add: "provided the vectors φ_i with ξ_i ≠ 0 span ℝ^m".

**F3 (header; `MAIN_READY.txt`).** "under an exact condition on boundary equilibria" → "under an explicit sufficient condition on boundary equilibria". Necessity of (E) is not proved.

**F4 (Section 11, "Every amplitude, before this note"; `MAIN_READY.txt`).** For finite models the statement is too narrow. Shock structures of arbitrary strength are also known for other models with few velocities, where the system can be integrated or is very small: J. E. Broadwell, Phys. Fluids 7 (1964) 1243–1247 (infinite Mach number); R. Gatignol, Phys. Fluids 18 (1975) 153–161 (six coplanar velocities). Write "some models with few velocities (Broadwell 1964, Gatignol 1975, Caflisch 1979)" instead of "Broadwell model".

**F5 (Section 13).** "the question has a positive answer" → "the existence question has a positive answer": the sheet also asks for the structure of the profiles. My wording is in Section 6.

**F6 (5.1).** Say that N is an integer; the reflection ξ ↦ 2w_0−ξ in Lemma 5.2 uses it.

*Remark 2 in 9.4 (lattices)* is only sketched, but correct. My direct argument for Maxwellians on V_N with flux J, N → ∞: as shown there, they are products with one parameter T ∈ (0,Θ), symmetric in the transverse directions. (i) If s²= T+ε² ≥ 144ε², the density bound 3/s of Lemma 5.1 gives V_N(u,T) ≥ cs². So ρs² ≤ C in all cases, because ρV_N(u,T) = j(a−u) and ρε² ≤ 4P. (ii) If ρ → ∞ along a sequence, then s → 0 by (i). If ρ is bounded and T → 0, then also s → 0. In both cases the three parts of the left side of (6.2) tend to 0: ρ∫(ξ−u)³ = O(ρs³), uρV_N(u,T) (= uj(a−u) with u → 0, or bounded factors times V_N → 0), and j times the transverse variance ≤ Cs². This contradicts ≥ c_0. So the parameters stay in a compact set, and Lemma 7.1 applies. It should stay a remark.

## 4. Record of the line-by-line check

- *Section 4.* E/j − a² = T_−(1+δ−T_−/u_−²); e(u) = (3+δ)au − (2+δ)u²; u_+ > a/(2+δ); d𝗁/du = −je′/2T; T(u_*−s) − T(u_*+s) = 2s(2u_*−a). (4.3)–(4.5) recomputed, also det of the Hessian δ/2G². Uniqueness of bounded solutions of ξ∂_xF = M−F.
- *Lemma 5.1*: both cases; constants √(2e), √2e^{1/4} < 3 (numerically the supremum is about 1.1). *Lemma 5.2*: ∂_κ of the second moment at fixed mean; least variance (u−ζ_−)(ζ_+−u). *Lemma 5.3*: e ≤ Θ/2+δΘ < V_N(u,Θ)+δΘ on the whole polytope; e = V_N^0 would give E ≤ P²/j + ε²j/4.
- *Lemma 5.4*: the coordinates f_{(ξ,1)} = εG/δΘ, f_{(ξ,0)} = ε(F−G/δΘ); positivity of both source terms is T < Θ; (3.1) for large N by the position of (a,E/j) between the two boundaries of the hull.
- *Section 8*: T_N is a Lipschitz function of (u_N,e_N) uniformly in N, since ∂_T(V_N+δT) → 1+δ; Riemann sums; dominated convergence.
- *Section 9*: 9.1 (separation), 9.2, 9.3: H-theorem with factor 1/4; (P), (Q) including the terms with one index outside A; the ω-limit set; finiteness of the set of hyperplanes.

**Numerics (`code_audit_A/`, no proof uses them).**
- `finite_system.py` (output `finite_system_out.txt`): for Mach 1.2, 3, 8 and grids ε = 1/2, 1/4 the finite system has exactly two rest points; T/Θ ≤ 0.83 at 400 vertices of the polytope; D ≥ relative entropy ≥ 0 at 400 random points; the dimensions quoted in Section 2.
- `lemma51.py`: Lemma 5.1 (supremum about 1.06, claim 3), Lemma 5.2 (no violation), (5.1).
- `small_systems.py`: random systems with 5–7 velocities and invariants 1, ξ, energy. For all 59 admissible fluxes J there are exactly two Maxwellians, the sum of their indices is 0, and dim W^u(M_−)+dim W^s(M_+) = dim Λ+1. In 3 of these cases the second Maxwellian is very cold (κ = 1/T about 17 to 74) and was found only by a second search. In all 39 cases in which one of the two manifolds is one-dimensional and the numbers fit into double precision, the connecting orbit was computed; 6 systems were too cold for the integration. For 82 fluxes that are *not* admissible the sum of the indices is ±1 in 75 cases: the hypothesis that J is a positive combination of the φ_i is essential.
- Profiles for d = 1, 3 with flux errors ≤ 6·10⁻⁴: `code_blind_A/`.

## 5. Literature and novelty

Searches: arXiv API (25 queries: BGK, kinetic shock profiles, Boltzmann shock, large amplitude, Conley index, discrete velocity, heteroclinic, stationary BGK, every Mach number), zbMATH Open (10 queries), OpenAlex (7 queries and the works that cite Holway 1964, Caflisch–Nicolaenko 1982, Bose–Illner–Ukai 1998, Bernhoff–Bobylev 2007, Khachatryan–Khachatryan 2016, Cuesta–Hittmeir–Schmeiser 2010), web (12 queries). Bibliographic data of Section 11 checked with Crossref: correct.

| Source | What it says | Bearing |
|---|---|---|
| C. Cuesta, S. Hittmeir, C. Schmeiser, review 2009 (read) | includes the gas dynamics BGK model (Section 2.3); "For systems of nonlinear conservation laws only results for small amplitude shock waves are available"; large amplitude only for scalar laws (Theorems 6.2, 6.6), by a comparison principle | supports novelty of Theorem 1; the quotation is verbatim. Section 4 (Theorem 4.3 and the example "gas dynamics") proves *weak* shock profiles for the full BGK model; this has to be credited |
| C. Cuesta, S. Hittmeir, C. Schmeiser, Kinet. Relat. Models 3 (2010) 255–279 | isentropic BGK model, weak shocks | same |
| A. Pogan, K. Zumbrun 2018/2019, K. Zumbrun 2018 (read) | treat steady Boltzmann and BGK equations; "we do not here establish existence of large-amplitude profiles"; "one of the fundamental open problems in the theory" | same |
| D. Wynter, dissertation 2024, and arXiv:2411.00971; arXiv:2402.01581; arXiv:2608.23056 | small amplitude | same |
| L. Holway 1964; W. Weiss 1996; arXiv:1909.06157 | convergence of moment expansions, not existence for the kinetic equation | as stated in Section 11 |
| A. Kh. Khachatryan, Kh. A. Khachatryan, TMF 189 (2016); Trans. Moscow Math. Soc. 2016, 87–106 (abstracts) | "an iterative method for constructing an approximate solution", decoupled scalar equations; the second paper concerns a channel and a half-space | no existence theorem for the coupled system on the line |
| S. Ukai 1992 | BGK in a finite interval, large boundary data | different problem; the lower bound of the energy is a related idea |
| C. Bose, R. Illner, S. Ukai 1998; N. Bernhoff, A. Bobylev 2007; N. Bernhoff 2012, 2016 | general discrete models: weak shocks; Broadwell: explicit | supports novelty of Theorems 3, 4 |
| J. Broadwell 1964, R. Gatignol 1975, R. Caflisch 1979 | few velocities, every strength | F4 |
| A. Vasseur, SIAM J. Numer. Anal. 38 (2001) 1886–1901 (abstract and introduction read; missed by my own reading of the search results, found in `literature_A2.md`) | time-discrete kinetic scheme for isentropic gas dynamics, γ = 3: "existence of shock profiles for every admissible limit values" | a *system* at every strength, two fluxes, equilibria with bounded support, discrete time. Does not contain Theorems 1–4, but must be credited (**F7**: add to Section 11, "Every amplitude") |
| S. Takahashi, A. Sakurai, in: Shock Waves (2009), doi 10.1007/978-3-540-85181-3_57 (summary read) | "even for any approximated equation, e.g., BGK model, no satisfactory answer has obtained" | supports novelty of Theorem 1 |
| B. Kaźmierczak, K. Piechór 2000, 2002 | Conley index, four velocities, phase boundaries | to be credited for the method, as done |
| Open-problem lists of 2026 | "Hard-sphere Boltzmann shock profiles at arbitrary Mach number" open | the Boltzmann equation stays open |

**Verdict on novelty.** I found no earlier existence theorem for the full BGK equation (three conservation laws) at large Mach number, and none for general discrete velocity models at large amplitude. Write "new as far as we can tell".

## 6. Wording that I accept for the sheet

> **Our progress:** verified --- partial: *for the BGK model* of the Boltzmann equation shock profiles exist at every Mach number M > 1. The Boltzmann equation itself (hard spheres, hard cutoff potentials) remains open for strong shocks.
>
> **Theorem.** Let d ≥ 1, let ν(ρ,u,T) > 0 be continuous, and let M_−, M_+ be the Maxwellians on ℝ^d with parameters (ρ_±,u_±e_1,T_±) that satisfy the jump conditions, u_− > 0, u_−² > ((d+2)/d) T_−. Then v_1∂_xf = ν(ρ,u,T)(M[f]−f) has a solution f > 0 on ℝ × ℝ^d with f(x,·) → M_± as x → ±∞, uniformly with a Gaussian weight. The entropy flux ∫v_1 f log f dv is nonincreasing, and with a = u_− + T_−/u_− one has ρ(x) ≥ ρ_−u_−/a, 0 < u(x) ≤ a, 0 < T(x) ≤ a²/4 for all x.
>
> **Theorem (finite velocity sets).** As Theorems 3 and 4, with all hypotheses (exactly two Maxwellians with admissible flux J, one of them nondegenerate; for the Boltzmann term condition (E)).
>
> *Not proved:* uniqueness, monotonicity, stability of the profiles; anything for the Boltzmann collision operator with continuous velocities at large amplitude.

"Solved" or "positive answer to the question" must not be used without the words "for the BGK model".

## 7. Added after the verdict: comparison with the blind reconstruction

`blind_reconstruction_A.md` (md5 c8678e6638b5522f4fbabbc526375a02, final 04:45 PT) was opened at 04:56 PT, after the verdict above had been saved. I read it completely as the third reader.
- *Theorem 2:* the same point y = (g_k/ξ_k) and the same retraction; the conclusion once with the Conley index and once with homology only. Both correct.
- *Theorem 1:* a different proof. It replaces ξ by ω = ξ+σ sgn ξ and v by a bounded set. Recomputed: Step 2 (β ≥ (log 2)/36a², with P(|ξ| > 2a) ≥ 1/3 against 1/4), Step 3, (5.1), (5.2), the identity H = ∫ωMℓ(f/M)+α·J with α·J = j[S−β((c−a)²+g_0)], the estimate (5.3) of β by the entropy production, (5.6), (5.7), Lemma 4 with the three cases (A), (B), (C) and the numbers e^{-3}, e^{-s_1}, Step 7 (κ_* ≤ C(log(2+κ_*))^{3/2}), the upper bound β ≤ C/g_0 in Lemma 5, the compactness principle (∗), Proposition 6, (7.1), Lemma 7. No gap.
- *Theorems 3, 4:* the same route, details different (zero sets on intervals instead of analyticity). Correct. The Broadwell example in its Section 8 is right (flux (1.595, 2.3025, 0), density ratio 2.3).
- Its statement file agrees with Section 1 of the audited file. It reads "with some g_i > 0" as "with positive numbers g_i"; the sheet uses this wording.
