# Literature check — target energy-chain (W001-Q7: uniform L^∞ bound for Nazarov's forced energy-preserving chain)

Date: 2026-12-06. Role: literature checker (`targets/ROLES.md`). All downloads went to `/tmp` (36 arXiv sources, 2 PDFs); nothing
third-party was added to the repository. Claim labels as in `NOTE.md` / `AUDIT.md` (A0, B1, B2, C1–C6, ML-T).
"AFAWCT" = as far as we can tell. Theorem numbers marked "(arXiv)" are from the arXiv version; journal numbering may differ.

## 0. Verdicts

**Openness: STILL OPEN (checked up to 2026-12-06).** No work cites Nazarov's problem 7. No work studies the chain with constant
coefficients (λ = 1, k_n ≡ 1) and bounded data of infinite energy, with or without forcing. Every dyadic or shell model found has
growing coefficients (k_n = λ^n with λ > 1, or k_n = 2^{βn} with β > 0). The 2023 survey confirms this. The one partial exception, the
C. R. note [BFM10], allows 0 ≤ k_n ≤ C2^n (so k_n ≡ 1), but only for unforced data of finite energy.

| Claim | Verdict | Closest literature |
|---|---|---|
| A0 existence/uniqueness/positivity in ℓ^∞, sup ≤ 1/(1−t) | PARTIALLY KNOWN | positivity [BFM10, Lemma 2.2], [KZ05, Prop. 2.2]; global ℓ² theory for k_n ≤ C2^n [BFM10, Thm 2.1, Cor. 2.4] (finite energy, unforced) |
| B1 sup ≤ 1+t | NEW AFAWCT | only the partial-energy flux identity is known [BFM11, Thm 3(i) (arXiv)] |
| B2 sup ≤ 3/4+√(9/16+1.122t) | NEW AFAWCT | — |
| C1 weighted relative-entropy identity | PARTIALLY KNOWN | θ = 1/2: [BFM10] identity with v ≡ c; θ = 1: λ = 1 analogue of [CFP10, Lemma 4.1, Thm 4.2 (arXiv)]; general θ ∈ [1/2,1]: new |
| C2 u_k ≤ 1+1.2√(k+5) ∀t | NEW AFAWCT | — (only X_n ≤ √E(0) for finite energy, [BFM10, eq. (4)]) |
| C3 constant forcing | PARTIALLY KNOWN | decay = corollary of [BFM10] identity; λ > 1 analogue [CFP10, Thm 4.4 (arXiv)]; cones / weighted topology new |
| C4(a)(b) ℓ²(2^{−k}) contraction | **KNOWN** | [BFM10, proof of Thm 2.1]: same model, k_n ≡ 1 allowed, same weight 2^{−i}; reused in [BMR11, Prop. 3.2], [BM13, Thm 14 (arXiv)] |
| C4(c)(d) | NEW AFAWCT (variants) | (d) = [BFM10] identity applied to time translates |
| C5 dam regress | NEW AFAWCT | — |
| C6 no orthant comparison principle | NEW AFAWCT (for dyadic chains) | an instance of the Kamke sign condition [Smi95]; the literature's "monotonicity" is something else (§3) |
| ML-T | NEW AFAWCT | — (elementary) |
| Fronts, speed 2c, peak ≈ 1.40c | NEW AFAWCT for λ = 1 | travelling waves of renormalized shell models [DG98], [Mai12], [Kim26]; self-similar solutions [BFM11]; lattice shocks [SCOHKH24], [HM16] |

## 1. Source and provenance

- Problem: F. Nazarov, *Unsolved problems* web page, problem 7 "L^∞-bound for an energy-preserving chain". Wayback captures dated
  2006-09-02, 2008-08-28 and 2010-06-16 (local copies `data/pdf/W001/unsolvedbody_*.html`; the text is quoted verbatim in `NOTE.md` §1).
- Context: Nazarov's unpublished note *Global well-posedness of Katz–Pavlovich dyadic model* (AMS-TeX), hosted on the same site as
  `papers/nets.tex` (captures 2006-09-03 and 2010-06-21; local copy `data/pdf/W001/nets.tex`).
  - Model: du_j/dt = A^j(u_{j−1}² − A u_ju_{j+1}) − a^j u_j.
  - Result: super-geometric decay (bounded discrete C^k norm) is preserved when a > A^{2/3} and A is large.
  - Closing remark: "For A close to 1, the L^∞-norm is not quite the right thing to consider with respect to time because of the
    'Gibbs effect'." Problem 7 is the endpoint A = 1 with no dissipation. The overshoot of the fronts found by our numerics
    (peak ≈ 1.40 for data ≤ 1) is consistent with this remark.
- Two published works cite the note:
  - [KP05], ref. [9], "F. Nazarov: Personal communication, (2001)". The end of §3 describes the argument: with enough dissipation
    the solution stays bounded in C^k.
  - [Tao16], a footnote in the introduction: the Katz–Pavlović equation "enjoys global regularity (by an unpublished argument of
    Nazarov)".

  Neither work mentions the A = 1 chain.

## 2. Openness re-check (to Dec 2026)

1. **arXiv API**: 43 queries on abstract/title fields (§5). Every relevant hit has λ > 1. Three 2026 preprints were read in full text;
   none treats λ = 1:
   - Cheskidov–Dai–Palasek, arXiv:2609.26790: Obukhov model, N_k = λ^k, λ > 1.
   - Palasek, arXiv:2605.13827: super-exponential N_k.
   - Kim, arXiv:2611.32870: blow-up for GOY/Sabra via a travelling wave of the renormalized system.
2. **OpenAlex citation sweep**: 475 works citing 22 core dyadic-model papers (125 of them from 2025–2026, the newest from 2026). On
   screening titles and abstracts, none concerns constant coefficients, ℓ^∞ data or Nazarov's problem.
3. **Citation contexts from a second scholarly index**: 770 citation contexts from 232 papers citing 21 core papers. No context
   mentions λ = 1, constant coefficients, bounded or infinite-energy data, or Nazarov.
4. **Full-text greps** of 36 downloaded sources plus the [BFM10] PDF and the [KP05] PDF (author's page). The only mentions of Nazarov
   are [Tao16] and [KP05]. Apart from [BFM10] (0 ≤ k_n ≤ C2^n, unforced, ℓ²), no paper allows non-growing coefficients.
5. **Open-web search**, 8 queries: the problem's wording, "energy-preserving chain", constant-coefficient dyadic or λ = 1,
   Desnyansky–Novikov fronts, the lattice form u_{n−1}² − u_nu_{n+1}, and "Gibbs effect" with Katz–Pavlovich. Nothing discusses the
   problem. Earlier catalog searches (question-and-answer sites and others: `catalog/openness/W001_unsolved_page.md`) also returned
   nothing.
6. A full-text snippet search of the second index was attempted but was rate-limited (HTTP 429) throughout, so it is not counted.

**Closest known positive results.** All have λ > 1, and none says anything about λ = 1.

- **Time-uniform sup bounds from forward-invariant two-site regions.**
  - [BMR11], Lemma 2.1 and Theorem B: inviscid model, λ_n = 2^n, β = 5/2. They prove sup_t sup_n λ_n^γ X_n(t) < ∞ for γ > 1/2
    close to 1/2.
  - [BM13], Theorem 16 (arXiv), with δ = 1/12, c = θ = 1/2, m = 4/5 and all β ≥ 1: sup_n k_n^{1/3−1/(3β)} X_n(t) stays bounded
    uniformly in t.
  - After normalization both become chains whose loss/gain ratio is > 1 (in [BM13]: Y_{n−1}² − 2Y_nY_{n+1}), with faster time scales
    at higher sites.
  - Both proofs use the strict asymmetry. In [BMR11] they need λ^γ c = 1 with c < 1. In [BM13], at the corner Y_n = 1 they use
    Y_{n+1} ≥ 1/2, so the loss 2·(1/2) ≥ 1 offsets the incoming term.
  - At λ = 1 the ratio is exactly 1, and the overshoot rules out box-type invariant sets (`NOTE.md` §5). We found no variant of the
    method without the asymmetry.
  - **This is the nearest literature analogue of Nazarov's question and should be cited and contrasted.**
- **Forced inviscid model (λ > 1).**
  - [CFP07]: unique fixed point a_j ∝ λ^{−j/3}; regular solutions converge to it.
  - [CFP10]: the fixed point is the global attractor, with exponential ℓ² convergence for positive ℓ² data.
  - Both use the facts that the data and the fixed point lie in ℓ², which holds only because λ > 1. At λ = 1 the fixed point is the
    constant c ∉ ℓ².
- **Families that would contain λ = 1 but exclude it.** [Wal06] explicitly takes λ > 1. The survey [CDF23] reviews only models with
  λ_j = λ^j, λ > 1.

## 3. Per-claim details

**A0 (existence and uniqueness in ℓ^∞, positivity, sup ≤ 1/(1−t) for t < 1): PARTIALLY KNOWN.**
- Positivity by variation of constants is standard: [BFM10] Lemma 2.2, [KZ05] Prop. 2.2 (KP model), [BM13] Prop. 5 (arXiv), and the
  positivity lemma of Cheskidov–Dai–Palasek (arXiv:2609.26790).
- Local ℓ^∞ theory is Picard–Lindelöf, because the right-hand side is locally Lipschitz on ℓ^∞. Cheskidov–Dai–Palasek make the same
  observation for a normalized constant-coefficient Obukhov chain in the remark after their inviscid blow-up corollary, item (iv).
- Global existence and uniqueness with k_n ≡ 1 is known only for positive ℓ² data without forcing: [BFM10] Thm 2.1 (uniqueness in
  class K) and Cor. 2.4.
- We did not find bounded infinite-energy data with forcing at λ = 1. The bound 1/(1−t) is the elementary Riccati comparison.

**B1 (√(1+𝒮(t)) ≤ √(1+𝒮(0)) + t, hence sup ≤ 1+t): NEW AFAWCT.**
- The ingredient is known: the partial-energy flux identity d/dt Σ_{j≤n}X_j² = −2k_nX_n²X_{n+1}. See [BFM11] Thm 3(i) (arXiv), the
  proof of Lemma 2.3 in [BFM10], and the energy statement in [KZ05] Prop. 2.2. The windowed identity dE_{i,j}/dt is the
  two-boundary version of it.
- The supremum-over-windows excess functional and the √ growth law were not found.

**B2 (functional Ψ, c\* = 1.1219, √t growth): NEW AFAWCT.** We found no sub-linear-in-time a priori bound for any dyadic model with
infinite-energy data.

**C1 (exact identity for Σχ_k(u_k−c)², productions q_θ ≥ 0 for θ_k ∈ [1/2,1]): PARTIALLY KNOWN.**
- θ ≡ 1/2 (χ_k = 2^{−k}): formula (2.1) of `constructor_C.md` is exactly the [BFM10] identity (our C4(b)) applied to u and the
  constant solution v ≡ c, plus the forcing boundary term.
  - [BFM10] picked the weight 2^{−i} because the two cross terms "differ by a factor −2". This is the threshold θ = 1/2 in C1.
- θ = 1 (unweighted): the λ = 1 version of [CFP10] Lemma 4.1 and Theorem 4.2 (arXiv).
  - These bound |b|², with b_j = a_j − λ^{−j/3}, using the dissipation α∫|d|², where d_j = λ^{(j−1)/3}(λ^{1/6}b_j − λ^{−1/6}b_{j−1}).
  - At λ = 1, d_j = b_j − b_{j−1} and α = 2 − λ^{3/8} becomes 1, matching q_1 = c(x−y)².
  - [CFP10] state an inequality and need ℓ² data.
- Arbitrary non-increasing weights with ratios in [1/2,1] and the three-term decomposition of q_θ were not found.

**C2 (u_k(t) ≤ 1 + 1.2√(k+5) for all t and any f ∈ [0,1]; also C2′): NEW AFAWCT.** The only site-wise all-time bound in the literature
is X_n ≤ √E(0) for finite-energy data ([BFM10] eq. (4)), which is empty for infinite energy. The time-uniform weighted sup bounds of
[BMR11] and [BM13] need λ > 1 (§2).

**C3 (f ≡ c²; exponential decay of Σ2^{−k}(u_k−c)² at rate ≥ c; cones j ≤ vt with v < c/ln 2; boundedness in c+ℓ²): PARTIALLY KNOWN.**
- The decay follows at once from the [BFM10] identity with v ≡ c, since u_{k+1} + c ≥ c.
- The λ > 1 analogue is [CFP10] Thm 4.4 (arXiv): exponential ℓ² convergence to the fixed point. Its proof uses the Hardy-type sum
  Σλ^{1/3−2j/3}(j+1), which diverges at λ = 1.
- New AFAWCT: the weighted topology, the cone and front-speed consequences, and the bound max_{j≤K}|u_j−c| ≤ m√(K+2).
- Boundedness in c+ℓ² is the λ = 1 form of [CFP10] Thm 4.2.

**C4 (two solutions with the same forcing): (a)(b) KNOWN; (c)(d) NEW AFAWCT (variants).**
- (a)(b) are in the proof of [BFM10] Theorem 2.1. With Z = X^(1) − X^(2) and Y = X^(1) + X^(2) they set ψ_n = Σ_{i≤n}2^{−i}Z_i² and
  show dψ_n/dt = −Σ_{i≤n}k_iY_{i+1}Z_i²/2^i − (k_n/2^n)Y_nZ_nZ_{n+1}.
  - Same chain, with 0 ≤ k_n ≤ C2^n (so k_n ≡ 1 is included), unforced, X_0 = 0, used with Gronwall for uniqueness.
  - The same functional is reused in [BMR11] Prop. 3.2 (viscous) and [BM13] Thm 14 (arXiv).
  - Our version adds only the term 2(f−g)(u_0−v_0) and reads the identity as a contraction. **Cite [BFM10] for it.**
- (c) The general weighted symmetric identity and the unweighted contraction under a no-drop condition were not found.
- (d) Monotonicity of Σ2^{−j}(u_j′)² for constant f is the (b) identity applied to u(·+h) and u. This is immediate, but we did not
  find it stated.

**C5 (dam regress): NEW AFAWCT.**

**C6 (no orthant comparison principle in coordinates w_j = φ_j(u_j)): NEW AFAWCT as a statement about dyadic chains.**
- It is an instance of the classical sign-symmetry (Kamke) condition for systems that preserve an orthant order [Smi95]. Here
  ∂f_{j+1}/∂u_j = 2u_j > 0 while ∂f_j/∂u_{j+1} = −u_j < 0.
- In the dyadic literature, "monotonicity" means positivity and non-increasing partial energies, not order preservation:
  - [KZ05] Prop. 2.2 ("monotonicity properties of these models");
  - [BFM11], introduction ("a basic monotonicity property", i.e. Thm 3);
  - the stochastic dyadic paper (arXiv:1007.1004), which says deterministic proofs rest "on monotonicity and positivity properties".
- arXiv searches combining dyadic or shell model with comparison principle or monotone returned 0 relevant hits. Suggest citing
  [Smi95] for the criterion.

**ML-T (sup_{j,s}∫_s^{s+1}u_j² ≤ C implies u ≤ max(2, C+√C)): NEW AFAWCT** (elementary; nothing comparable found).

**Fronts (speed 2c, peak ≈ 1.40c; `killer.md`, W001 numerics): NEW AFAWCT for λ = 1.**
- At λ = 1 the chain is translation invariant in j, so a front is a genuine lattice travelling wave u_j(t) = U(j − st). The speed
  s = 2c follows from the energy Rankine–Hugoniot relation (density u², flux 2u_{j−1}²u_j); this is elementary.
- Analogues:
  - For λ > 1, self-similar blow-up becomes a travelling wave in shell index after the logarithmic-time renormalization: [DG98],
    [Mai12], and the computer-assisted construction for GOY/Sabra in Kim, arXiv:2611.32870.
  - Self-similar solutions of the λ > 1 dyadic model: [BFM11] §§5–6; Jeong, arXiv:1705.01456.
  - Lattice dispersive shocks and rarefaction waves for the symmetric discrete conservation law 2u̇_n + u_{n+1}² − u_{n−1}² = 0
    [SCOHKH24].
  - Discrete rarefaction waves in the constant-coefficient nearest-neighbour NLS toy model [HM16].
- None of these is the one-sided λ = 1 chain, and none gives an overshoot constant.

**Constructor D** (in progress, unaudited): not checked.

### Focus items
- (a) Energy and relative-entropy identities, ℓ²(2^{−k}) contractions at λ = 1:
  - the 2^{−k} contraction is [BFM10] (KNOWN; k_n ≡ 1 is explicitly allowed);
  - the relative energy around the fixed point is [CFP10] (λ > 1);
  - the interpolating weights of C1 are new AFAWCT.
  - [BM13] and [BMR11] reuse the [BFM10] functional; [BiM17]-type tree models were not relevant.
- (b) Global existence with constant coefficients: only finite-energy, unforced ([BFM10] Cor. 2.4). The ℓ^∞ / infinite-energy /
  forced case was not found.
- (c) Travelling fronts: not found for λ = 1; analogues as above.
- (d) Monotonicity and comparison failures: not discussed in the dyadic literature; the criterion is classical [Smi95].

## 4. References the paper should cite

**Core (10):** [Naz-U], [Naz-KP], [KP05], [KZ05], [CFP07], [CFP10], [BFM10], [BFM11], [BMR11], [CDF23].

**Optional:** [BM13] (invariant region, Thm 16; uniqueness, Thm 14), [Tao16] (footnote on Nazarov's argument), [Smi95] (C6),
[DG98], [SCOHKH24] (fronts), [Wal06] (the general λ > 1 family).

Wording advice: attribute the 2^{−k} difference identity to [BFM10] rather than presenting it as new. Present C3's decay as a corollary
of it at λ = 1, and present C1 as interpolating between [BFM10] (θ = 1/2) and the λ = 1 form of [CFP10] (θ = 1).

## 5. Searches done (2026-12-06)

- **arXiv API**, 43 queries; total hits in parentheses. Every hit had λ > 1 or was unrelated.
  - Dyadic and model-name queries:
    - abs:"dyadic model" (63); ti:"dyadic model" (30); abs:"dyadic models" (63); abs:"inviscid dyadic" (4);
    - Obukhov∧model∧turbulence (63); Obukhov∧"shell model" (5); Desnyansky variants (3, 3); Katz–Pavlovic variants (6);
    - dyadic∧Euler∧blow (5); "shell model"∧blow-up (4); "tree model"∧turbulence (3, 3); dyadic∧tree∧turbulence (6);
    - "Leith model" OR "Obukhov model" (16); "shell models"∧Desnyansky (2);
    - "dyadic model"∧forced (5); "dyadic model"∧"infinite energy" (0); dyadic∧bounded∧forcing∧inviscid (0).
  - Wording, energy and constant-coefficient queries:
    - "energy cascade"∧"infinite system" (3); "infinite system of ODEs"∧energy (0);
    - Nazarov∧dyadic (17); all:Nazarov∧(dyadic ∨ "shell model" ∨ cascade) (25, all harmonic analysis or unrelated);
    - "constant coefficients"∧dyadic (1, unrelated); "energy-preserving"∧chain (7, unrelated);
    - "anomalous dissipation"∧shell (4); "anomalous dissipation"∧dyadic (2); Onsager∧dyadic (4); "forward energy cascade"∧model (8);
    - "energy cascade"∧chain∧bounded∧quadratic (0); "toy model"∧"energy cascade"∧lattice (0).
  - Fronts, comparison and Lyapunov queries:
    - quadratic∧chain∧"traveling wave"∧lattice∧energy (0); "shell model"∧"traveling/travelling wave" (2, 2);
    - dyadic∧"traveling wave" (4, unrelated); "dyadic model"∧front (0); cascade∧lattice∧front∧energy (1, unrelated);
    - dyadic∧"comparison principle" (1, unrelated); "shell model"∧"comparison principle" (0); "dyadic model"∧monotone (0);
    - dyadic∧"relative entropy" (2, unrelated); "shell model"∧"relative entropy" (1); "dyadic model"∧Lyapunov (1: arXiv:2609.26790).
- **OpenAlex**: core works resolved by DOI and title; citing works of 22 core papers, 475 works screened.
- **Second citation index**: 232 citing papers with 770 citation contexts screened. Its snippet search returned HTTP 429 throughout.
- **Crossref**: DOI verification for all references below. Bibliographic search was used for [Wal06] and [DG98].
- **Open web**: 8 queries (§2 item 5).
- **Full text** (in /tmp): 36 arXiv sources and 2 PDFs, grepped for Nazarov, λ = 1, constant coefficient, ℓ^∞, infinite energy,
  travelling, monotone, comparison, and coefficient ranges.

## 6. Verified bibliography

Verification sources: Crossref (C), arXiv API (A), OpenAlex record (O), or the document itself (D).

- [Naz-U] F. Nazarov, *Unsolved problems*, web page, University of Wisconsin–Madison, problem 7.
  https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html (D).
- [Naz-KP] F. Nazarov, *Global well-posedness of Katz–Pavlovich dyadic model*, unpublished note (AMS-TeX).
  http://www.math.wisc.edu/~nazarov/papers/nets.tex, Wayback captures 2006-09-03 and 2010-06-21 (D).
- [KP05] N. H. Katz, N. Pavlović, Finite time blow-up for a dyadic model of the Euler equations, *Trans. Amer. Math. Soc.* 357 (2005),
  no. 2, 695–708 (electronically 2004). DOI 10.1090/S0002-9947-04-03532-9 (C, D).
- [KZ05] A. Kiselev, A. Zlatoš, On discrete models of the Euler equation, *Int. Math. Res. Not.* 2005, no. 38, 2315–2339.
  DOI 10.1155/IMRN.2005.2315; arXiv:math/0507129 (C, O, A).
- [CFP07] A. Cheskidov, S. Friedlander, N. Pavlović, Inviscid dyadic model of turbulence: the fixed point and Onsager's conjecture,
  *J. Math. Phys.* 48 (2007), no. 6, 065503. DOI 10.1063/1.2395917; arXiv:math/0610814 (C, A).
- [CFP10] A. Cheskidov, S. Friedlander, N. Pavlović, An inviscid dyadic model of turbulence: the global attractor, *Discrete Contin.
  Dyn. Syst.* 26 (2010), no. 3, 781–794. DOI 10.3934/dcds.2010.26.781; arXiv:math/0610815 (C, A).
- [BFM10] D. Barbato, F. Flandoli, F. Morandin, A theorem of uniqueness for an inviscid dyadic model, *C. R. Math. Acad. Sci. Paris*
  348 (2010), no. 9–10, 525–528. DOI 10.1016/j.crma.2010.03.007; arXiv:0910.4995, titled "Well posedness for positive dyadic model"
  (C, A, D).
- [BFM11] D. Barbato, F. Flandoli, F. Morandin, Energy dissipation and self-similar solutions for an unforced inviscid dyadic model,
  *Trans. Amer. Math. Soc.* 363 (2011), no. 4, 1925–1946. DOI 10.1090/S0002-9947-2010-05302-4; arXiv:0811.1689 (C, A).
- [BMR11] D. Barbato, F. Morandin, M. Romito, Smooth solutions for the dyadic model, *Nonlinearity* 24 (2011), no. 11, 3083–3097.
  DOI 10.1088/0951-7715/24/11/004; arXiv:1007.3401 (C, A).
- [BM13] D. Barbato, F. Morandin, Positive and non-positive solutions for an inviscid dyadic model: well-posedness and regularity,
  *NoDEA Nonlinear Differential Equations Appl.* 20 (2013), no. 3, 1105–1123. DOI 10.1007/s00030-012-0200-3; arXiv:1201.2693 (C, A).
- [CDF23] A. Cheskidov, M. Dai, S. Friedlander, Dyadic models for fluid equations: a survey, *J. Math. Fluid Mech.* 25 (2023), no. 3,
  Paper No. 62. DOI 10.1007/s00021-023-00799-3; arXiv:2209.10203 (C, A).
- [Tao16] T. Tao, Finite time blowup for an averaged three-dimensional Navier–Stokes equation, *J. Amer. Math. Soc.* 29 (2016), no. 3,
  601–674. DOI 10.1090/jams/838; arXiv:1402.0290 (C, D).
- [Wal06] F. Waleffe, On some dyadic models of the Euler equations, *Proc. Amer. Math. Soc.* 134 (2006), 2913–2922.
  DOI 10.1090/S0002-9939-06-08293-1; arXiv:math/0410380 (C, A).
- [Smi95] H. L. Smith, *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems*, Math.
  Surveys Monogr. 41, Amer. Math. Soc., 1995. DOI 10.1090/surv/041 (C).
- [DG98] T. Dombre, J.-L. Gilson, Intermittency, chaos and singular fluctuations in the mixed Obukhov–Novikov shell model of
  turbulence, *Physica D* 111 (1998), 265–287. DOI 10.1016/S0167-2789(97)80015-2; arXiv:chao-dyn/9510009 (C, A).
- [Mai12] A. A. Mailybaev, Renormalization and universality of blowup in hydrodynamic flows, *Phys. Rev. E* 85 (2012), 066317.
  DOI 10.1103/PhysRevE.85.066317 (C).
- [HM16] S. Herr, J. L. Marzuola, On discrete rarefaction waves in an NLS toy model for weak turbulence, *Indiana Univ. Math. J.* 65
  (2016), no. 3, 753–777. DOI 10.1512/iumj.2016.65.5815; arXiv:1307.1873 (C, A).
- [SCOHKH24] P. Sprenger, C. Chong, E. Okyere, M. Herrmann, P. G. Kevrekidis, M. A. Hoefer, Hydrodynamics of a discrete conservation
  law, *Stud. Appl. Math.* 153 (2024), no. 4, e12767. DOI 10.1111/sapm.12767; arXiv:2404.16750 (C, A).
- Preprints (arXiv metadata only; A):
  - A. Cheskidov, M. Dai, S. Palasek, Cascade mechanisms for Navier–Stokes blow-up, arXiv:2609.26790 (2026);
  - S. Palasek, Finite-time blow-up in an elementary model of the 3D Navier–Stokes equations, arXiv:2605.13827 (2026);
  - T. Kim, Finite-time blowup in the inviscid GOY and Sabra models, arXiv:2611.32870 (2026);
  - I.-J. Jeong, Self-similar solutions for dyadic models of the Euler equations, arXiv:1705.01456 (2017).
