Curated by Paata Ivanisvili

# Second literature sweep, batch C1 (N062, N064, N066, N067, N068, N069, N076, N078, N080, N082, N084, N099, N100)

Report of the batch worker, 21 December 2026 (Pacific time). Corrected at 21:58 PT after five audits commissioned by the batch worker (N062, N064, N068, N076/N078, N080: no gap found, minor fixes; they do not replace the project's own audits). Complete proofs of the six results: `targets/{bergman-angular-mass-2, rademacher-exponent-2, skeleton-topology-2, jlm-constants-2, gef-linear-statistics-2, gradient-curve-tail-2}/constructor_A.md`; where the text below is shorter, those files are the reference.

## Summary table

| Problem | Verdict | One line |
|---|---|---|
| N062 | SOLVED BY COROLLARY (own short derivation, positive answer; needs the second check) | The inequality holds for every ε ∈ (0,π) and every f ∈ L¹_a with f(0)=0; one-page proof from Kolmogorov's weak-type inequality, normal families and a count over Whitney boxes; the threshold p(2−2ε/π) < 2+β for |f|^p(1−|z|²)^β is sharp. No prior proof found in the literature. |
| N080 | SOLVED BY COROLLARY (own derivation from the project's lemmas; needs the second check) | κ* = 2: ‖f‖² ≤ exp(C log²(2/μ(E))·log log(2/μ(E)))∫_E\|f−b\|²; patterns inside progressions (pigeonhole) make every step gain a constant factor. |
| N068 | SOLVED BY COROLLARY (own derivation + the project's Theorem "isthmus"(b); needs the second check) | Question 12.5, for vertex degrees or patches with marked faces: yes (for bare unmarked subgraphs, the reading of the sheet's restatement, it stays open). Almost surely no vertex has degree one: the Neumann problem ΔV = −2 with a boundary point sink has no interior critical point on any simply connected domain (explicit formula + Cauchy–Schwarz). Degree two occurs, and so do isthmuses (loop saddles with zeros in the bulb): explicit entire functions, no numerics. The second half of the conjecture in the project's paper (no isthmuses) is false. |
| N076 | SOLVED BY COROLLARY for 1 < α ≤ 2 (own short derivation; needs the second check); α = 1 open | L(α,δ) = −(2/3)δ³ for every α ∈ (1,2), and the tail version at α = 2 with Ghosh–Nishry's Z_p; proof by Jensen's formula and a Gaussian determinant with only ~4√s·r sample points. |
| N078 | SOLVED BY COROLLARY for the limit at t = cr³ (Butez 2017, Thm 5.2 = Zeitouni–Zelditch LDP for Weyl polynomials, plus truncation); t ≍ r: lead | The limit exists for every fixed c and is given by a variational problem. |
| N064 | PARTIAL – NEW RESULT (own derivation; needs the second check) | P{ℓ_z > R} ≤ exp(−cR^{4/3}/log R): the exponent is superlinear; window now R^{4/3−o(1)} to R^{3/2+o(1)}. |
| N066 | NO CHANGE | No tail bounds in print; lead 5. |
| N067 | NO CHANGE | No result on the mean or the tail in print; lead 4 (order m^{1+o(1)}). |
| N069 | NO CHANGE (new name and new references) | Weinstein skeleton of ℂP¹∖{N points}, Tyurin 2015–2025; his statement that the generic skeleton for N = 3 is the theta graph is not correct. |
| N082 | NO CHANGE | General factorization is Alessandrini–Magnanini 1994; no bi-Lipschitz version. |
| N084 | NO CHANGE | Part (b) for smooth metrics: Mangoubi 2008 is still the best bound; lead 6. |
| N099 | NO CHANGE | Kriventsov–Li 2025 leave infinite-order vanishing at conical points open; no counterexample known. |
| N100 | NO CHANGE (new name found) | "Modified Bers conjecture", Escauriaza 1997; open for general Lipschitz domains, d ≥ 3. |

## N062 (P031-Q2): Marshall–Smith angular-mass inequality without univalence

**Verdict: SOLVED BY COROLLARY (derivation below, positive answer).** No paper with this statement was found; the derivation uses only classical facts. It should get the independent second check before the sheet is changed.

### Statement proved
Let 0 < ε < π, Σ_ε = {w ≠ 0 : |arg w| < ε}. There is δ = δ(ε) > 0 with

  ∫_{f^{-1}(Σ_ε)} |f| dA ≥ δ ∫_𝔻 |f| dA  for every f ∈ L¹_a(𝔻) with f(0) = 0.

This is exactly the Question of the sheet (all ε, no univalence). By Marshall–Smith §1 it is equivalent to the Ortel–Smith conjecture: the arguments of an extremal dilatation that is not of the form k·f̄/|f| (f ∈ L¹_a) are dense in the unit circle.

More generally, for p > 0, β > −1 the same holds with |f|^p (1−|z|²)^β dA in place of |f| dA **if and only if** p(2 − 2ε/π) < 2 + β. (For p = 1, β = 0 the condition is 2ε/π > 0: every ε. This explains Marshall–Smith's Example 4.3, failure for p > 1 and small ε, and the failure for −1 < β < 0 found by Ramos Fernández and Pérez-González.)

### Proof (p = 1, β = 0)
Put α = 2 − 2ε/π ∈ (0,2). C, C_k, c_k denote constants depending on ε (and k) only.

*Half-plane model.* F(w) = f(e^{iw}), w = u+iv, is 2π-periodic and holomorphic in ℍ = {v > 0}, and ∫_𝔻|f|dA = ∫_0^{2π}∫_0^∞ |F| e^{−2v} dv du. For E ⊂ 𝔻 write m(E) = ∫_E |f| dA, S = f^{-1}(Σ_ε). Generation n consists of the 2^n boxes [2πj2^{−n}, 2π(j+1)2^{−n}) × [2π2^{−n}, 2π2^{1−n}); D_k(Q) is the union of the 2^k boxes k generations below Q in its shadow, Q^{(k)} is the box k generations above Q. B(Q,K) is the K-neighbourhood of Q in the hyperbolic metric. Affine maps w ↦ rw+x do not change arguments, so every box can be rescaled to Q_0 = [0,1)×[1,2).

*Lemma 1 (functions omitting the sector).* Let G ≢ 0 be holomorphic in B(Q_0, k+6) with G^{-1}(Σ_ε) = ∅. Then
(i) ∫_{D_k(Q_0)}|G| ≤ C (k+1) 2^{−k min(1, 2ε/π)} ∫_{Q_0}|G|;  (ii) ∫_{Q_0^{(k)}}|G| ≥ c_k ∫_{Q_0}|G|.
Proof. By the open mapping theorem G has no zeros. −G takes values in {|arg| ≤ π−ε}, so φ = (−G)^{1/α} is holomorphic with |arg φ| ≤ (π−ε)/α = π/2, i.e. Re φ ≥ 0, and |G| = |φ|^α. The Schwarz–Pick lemma for maps into the right half-plane gives |φ(z)| ≤ e^{d(z,z')}|φ(z')| (d = hyperbolic distance of the domain); this gives (ii), and |φ| ≍ b on Q_0, |φ(x+iy)| ≤ Cb/y for x ∈ [0,1], 2^{−k} ≤ y ≤ 1. Kolmogorov's weak-type inequality for functions of positive real part, on the rectangle (−1,2)×(y,4) with lower side at height y, gives |{x ∈ [0,1] : |φ(x+iy)| > λ}| ≤ Cb/λ. Hence ∫_0^1 |φ(x+iy)|^α dx ≤ ∫_0^{Cb/y} αλ^{α−1} min(1, Cb/λ) dλ ≤ C b^α y^{−(α−1)} if α > 1 (≤ C b^α log(e/y) if α = 1, ≤ C b^α if α < 1). Integrate over 2^{−k} ≤ y ≤ 2^{1−k}: for α > 1 the result is C b^α 2^{−k(2−α)} and 2−α = 2ε/π. ∎

Fix k with C(k+1)2^{−k min(1,2ε/π)} ≤ 1/(4e²), and K = k+6.

*Lemma 2 (compactness).* For every A there is δ' > 0 such that: if F is holomorphic in B(Q_0,K), ∫_{B(Q_0,K)}|F| ≤ A∫_{Q_0}|F| and ∫_{B(Q_0,K)∩F^{-1}(Σ_ε)}|F| ≤ δ'∫_{Q_0}|F|, then ∫_{D_k(Q_0)}|F| ≤ (1/(2e²))∫_{Q_0}|F| and ∫_{Q_0^{(k)}}|F| ≥ (c_k/2)∫_{Q_0}|F|.
Proof. Otherwise there are F_j with ∫_{Q_0}|F_j| = 1, ∫_B|F_j| ≤ A and sector mass → 0. A subsequence converges locally uniformly in B(Q_0,K) to G with ∫_{Q_0}|G| = 1. If L is a compact subset of the open set G^{-1}(Σ_ε), then F_j(L) ⊂ Σ_ε for large j, so ∫_L|G| = lim∫_L|F_j| = 0; thus G^{-1}(Σ_ε) = ∅ and Lemma 1 contradicts the choice of F_j. ∎

*Step 3 (no escape of mass to the boundary).* Claim: there are δ > 0 and ρ < 1, depending on ε only, such that m(S) ≤ δ m(𝔻) implies m({|z| ≤ ρ}) ≥ ¼ m(𝔻).
Let n_0 = n_0(K) be such that for n ≥ n_0 the sets B(Q,K), Q of generation n, lie in {v < 1} and are embedded in ℍ/2πℤ, and let N be the maximal number of them containing a point. Let η > 0. Call Q (generation ≥ n_0) *bad* if m(B(Q,K)) > (N/η) m(Q) or m(B(Q,K)∩S) > δ' m(Q), where δ' is given by Lemma 2 for A = e²N/η (the density e^{−2v} lies in [e^{−2},1] there; decrease δ' by the factor e^{−2}). By Chebyshev and bounded overlap, Σ_{Q bad} m(Q) ≤ η m(𝔻) + (N/δ') m(S) ≤ 2η m(𝔻) if δ ≤ ηδ'/N. Now take a box Q' of generation ≥ n_0+k and Q = Q'^{(k)}.
– Q good: the sum of m(Q') over these Q' is Σ_Q m(D_k(Q)) ≤ ½ m(𝔻).
– Q' good, Q bad: m(Q') ≤ C_k m(Q), and each Q has 2^k such Q'; the sum is ≤ 2^k C_k·2η m(𝔻).
– Q' bad: the sum is ≤ 2η m(𝔻).
Choose η with (2^k C_k + 1)·2η ≤ ¼. Then the boxes of generation ≥ n_0+k carry at most ¾ m(𝔻). ∎

*Step 4 (conclusion).* If the theorem fails there are f_n with ‖f_n‖_1 = 1, f_n(0) = 0, m_n(S_n) → 0. By Step 3, ∫_{|z|≤ρ}|f_n| ≥ ¼ for large n, so a subsequence converges locally uniformly to some f ≢ 0 with f(0) = 0. By the open mapping theorem f^{-1}(Σ_ε) is a nonempty open set; for a compact L ⊂ f^{-1}(Σ_ε) of positive area, m_n(S_n) ≥ ∫_L|f_n| → ∫_L|f| > 0, a contradiction. ∎

*General p, β.* The same proof with |F|^p v^β: in Lemma 1 the generation-k mass is ≤ C(k+1)2^{−k(1+β)}2^{k(pα−1)_+}, which tends to 0 iff pα < 2+β (β > −1). Sharpness: if pα ≥ 2+β, then f_r(z) = 1 − (1−rz)^{−α} has f_r(0) = 0, −(1−rz)^{−α} never lies in Σ_ε (|α arg(1−rz)| < απ/2 = π−ε), ‖f_r‖ → ∞ as r → 1, and f_r ∈ Σ_ε only where |1−rz|^{−α} is bounded or arg(−(1−rz)^{−α}) is within C|1−rz|^α of ±ε; so the ratio tends to 0. The functions f_r are univalent, so the threshold is the same for univalent f.

### Checks made on the derivation
- Known cases are reproduced: failure for p > 1 (Marshall–Smith, Example 4.3) and for −1 < β < 0 (Ramos Fernández–Pérez-González), truth for β ≥ 0 and univalent f.
- Numerical sanity check (not a proof): the generation masses of random functions omitting Σ_ε decay at the rate 2^{−2kε/π}; for f_r with p = 1.5, ε = 0.4 (pα = 2.62) the sector ratio falls to 0.000 as r → 1, and stays bounded below when pα < 2.
- Points that the second check should look at: Lemma 2 needs the mass bound on B(Q,K) (this is why boxes with much heavier neighbourhoods are declared bad); the constant c_k depends on k only, not on K, η or δ', so the order of choices k → K → η → δ' → δ is not circular.
- The constant δ(ε) is not explicit (compactness is used in Lemma 2 and in Step 4).

### Translations used and searches
- Quasiconformal extremal problems (Hamilton sequences, arguments of an extremal dilatation, Teichmüller mappings); Bergman spaces (dominating sets, inverse images of sectors); value distribution (equidistribution of the argument, sign and area); martingales (conformal martingales with discount).
- OpenAlex, citing works: Marshall–Smith 13, Ortel–Smith 10 (Reich's and Krushkal's handbook chapters, Huang 1994 and 1995, Shen 2000 included): none proves or refutes the conjecture. OpenAlex full text: "extremal dilatation" "Ortel" 25; "argument of an extremal dilatation" 5; "Hamilton sequence" "argument" "extremal" "Teichmüller mapping" 7; "degenerating Hamilton sequence" "argument" 5. arXiv: abs:"Bergman space" AND abs:sector 1 (reachable states of the heat equation; unrelated); abs:"Hamilton sequence" AND abs:extremal 0. MathOverflow and Math StackExchange: 0. Two web searches: only the known papers.
- Papers opened: Marshall–Smith (author's copy, §1, §3, Example 4.3 quoted by them), Ortel–Smith (Theorem 1, Lemma 1), Ramos Fernández–Pérez-González (Divulg. Mat. 12 (2004) 65–86, Theorem 1.2 and the statement on α < 0).

### What remains open
Nothing in the question as stated, if the derivation passes the second check. Not done: an explicit δ(ε) (e.g. polynomial in ε), and general domains or Riemann surfaces.

## N080 (P090-Q2): Sharp exponent in the distributional inequality for Rademacher Fourier series

**Verdict: SOLVED BY COROLLARY (own derivation on top of the project's lemmas and of Nazarov–Nishry–Sodin; needs the second check): κ\* = 2.** In the literature the exponent 6 is still the only one in print; the project had 2 ≤ κ\* ≤ 3.

### Statement
There is an absolute C such that for f ∈ L²_RF, every random constant b with ‖b‖_∞ < ‖f‖/20 and every measurable E ⊂ Q with ν = μ(E) > 0,
  ‖f‖² ≤ exp( C log²(2/ν) · max{1, log log(2/ν)} ) ∫_E |f−b|² dμ.
So the inequality of the Problem holds for every κ > 2; with the lower bound κ\* ≥ 2 of the source, κ\* = 2. Still open: the inequality with exponent exactly 2 (no log log).

### What is new
Notation and lemmas of `paper/rademacher-exponent/main.tex`: D(·) (Def. 2.4), Δ_t(E) = μ(E∖(E−t)), d(ϱ) = ⌊c_0^{−1} log(6/ϱ)⌋+1 and the bad subspace (Cor. "bad"), the class Exp(n,τ,ε), the white-part lemma (Lemma C.1 of the source), the gain lemma (Lemma "gain"). The project needed all n+1 points of a progression in E, which by a union bound forces Δ_s(E) ≤ x/2n (x = μ(E)) and gives a gain of only x/4n per step; its heuristics said that single-scale steps cannot give a power below 3. But membership in Exp only needs *some* relation Σ a_k f_{kt} ≈ 0, and the a_k may vanish off a pattern J ⊂ {0,…,n}. By pigeonhole a constant density is enough.

*Lemma A.* Let t > 0, ϱ ∈ (0,1], J ⊂ {0,…,n}, |J| ≥ d(ϱ)+1 and μ(⋂_{k∈J}(E−kt)) ≥ ϱ. Then there are a_k with a_k = 0 for k ∉ J, Σ|a_k|² = 1 and ‖Σa_kf_{kt}‖² ≤ (2(n+1)/ϱ)∫_E|f−b|².
Proof: as in the project's small-shifts lemma: E' = ⋂_{k∈J}(E−kt), dim V_{E',b} ≤ d(ϱ) < |J|, so some nonzero (a_k)_{k∈J} makes g = Σa_kf_{kt} orthogonal to V_{E',b}, and ‖g‖² ≤ (2/ϱ)∫_{E'}|Σa_k(f_{kt}−b)|² ≤ (2/ϱ)Σ_{k∈J}∫_{E−kt}|f_{kt}−b|². ∎

*Lemma B.* Let h(p) = p log(e/p), 0 < η ≤ 1/8, x = μ(E), and Δ_{kt}(E) ≤ ηx for 1 ≤ k ≤ n. Then there is J with |J| ≥ (1−2η)(n+1) and μ(⋂_{k∈J}(E−kt)) ≥ (x/2)e^{−h(2η)(n+1)}.
Proof: for q = (ω,θ) ∈ E let J(q) = {0 ≤ k ≤ n : (ω,θ+kt) ∈ E}. Then ∫_E(n+1−|J(q)|)dμ = Σ_kΔ_{kt}(E) ≤ nηx, so |J(q)| ≥ (1−2η)(n+1) on a part of E of measure ≥ x/2. There are at most e^{h(2η)(n+1)} sets J with complement of size ≤ 2η(n+1); one of them occurs as J(q) on measure ≥ (x/2)e^{−h(2η)(n+1)}. ∎

*Constants.* Fix an absolute η ≤ 1/16 with c_0^{−1}h(2η) ≤ 1/8, L = L(x) = log(12/x), n = ⌈B'L⌉ with B' large absolute, ϱ = (x/2)e^{−h(2η)(n+1)}. Then d(ϱ)+1 ≤ c_0^{−1}L + (n+1)/8 + 2 ≤ (1−2η)(n+1). Consequence: **if Δ_s(E) ≤ ηx for 0 ≤ s ≤ nτ, then f ∈ Exp(n,τ,ε) for every ε > ε_0, ε_0² = (2(n+1)/ϱ)∫_E|f−b|², and log(2(n+1)/ϱ) = O(n).**

### One step (x small, (E,f,b) admissible, μ(E) = x)
*Case 0: Δ_t(E) < ηx for all t.* Take τ = ½ and the trivial partition (N = 1, M = 2), γ = ½ in the white-part lemma: with Ω' = {m(E_ω) ≥ ½}, ∫_{Ω'×𝕋}|f−b|² ≤ (2C_W)^{2n+1}[∫_E|f−b|² + 2^{2n+1}(C_2n)^{4n}ε²]. Since ∫_Ω m(E_ω)(1−m(E_ω))dP = ∫_𝕋Δ_t dt ≤ ηx, one has P(Ω') ≥ x/2, and for almost every ω ‖f(ω,·)−b(ω)‖_{L²(𝕋)} ≥ (19/20)‖f‖. So ‖f‖² ≤ e^{O(n log n)}∫_E|f−b|².
*Otherwise* let s_0 ∈ (0,½] be the least s with Δ_s(E) = ηx, τ = s_0/n. Fix γ_0 = 2^{−j_0} (absolute, 2^{j_0/2} ≥ 51/η), M_n = 4n/(ηγ_0); choose N ∈ ℕ and M = 1/(Nτ) with M_n ≤ M < 2M_n (or N = 1, M = 1/τ < M_n if M_nτ > 1). So the intervals have length Mτ ≥ s_0.
*Case C: μ(E∩B_{γ_0}) ≤ ηx/8.* The gain lemma with s = s_0, γ = β = γ_0 gives μ(W_{γ_0}∖E) ≥ ηx − ηx/8 − ηx/8 − (n/(Mγ_0))x ≥ ηx/2. The set Ẽ = E∪W_{γ_0} has μ(Ẽ) ≥ (1+η/2)x, and the white-part lemma gives ∫_Ẽ|f−b|² ≤ e^{O(n log n)}∫_E|f−b|².
*Case S: μ(E∩B_{γ_0}) > ηx/8.* For j ≥ j_0 let e_j be the measure of the part of E in (ω,interval) pairs of density in [2^{−j−1},2^{−j}). As Σ_{j≥j_0}e_j > ηx/8, some j has e_j ≥ (1−2^{−1/4})2^{−(j−j_0)/4}ηx/8. Take Ẽ = E∪W_{2^{−j−1}}: μ(Ẽ) ≥ 2^je_j ≥ 2^{j/2}x, and the white-part lemma gives ∫_Ẽ|f−b|² ≤ e^{O(nj+n log n)}∫_E|f−b|². (The project filled all sparse intervals with threshold x², at cost e^{O(n²)}; choosing the dyadic density makes the cost proportional to the gain.)

### Recursion
For 0 < x ≤ x_*: D(x) ≤ max{ D(x_*), e^{O(L log L)}, e^{O(L log L)}D((1+η/2)x), sup_{j≥j_0, 2^{j/2}x≤1} e^{O(L(j+log L))}D(2^{j/2}x) }. With F(x) = Λ_*+C_6L²log L: in Case C, L drops by log(1+η/2) and F drops by ≥ cC_6L log L; in Case S, L drops by (j/2)log 2 ≤ L − log 12 and F drops by ≥ cC_6 jL log L. For C_6 large the supremum argument of the project's Prop. "three" gives log D(x) ≤ F(x). ∎
The number of steps per doubling is now O(1) instead of O(n), each at cost e^{O(n log n)}: Σ over the O(L) doublings gives L²log L. Consequence for the source: ∫_Q|log|f||^p dμ ≤ (Cp)^{2p}log^p(e+p) for ‖f‖ = 1, close to the lower bound (cp)^{2p}.

### Checks
The step works on the sets that blocked the project's scheme (Example "holes", Cantor-type products Ω_1×⋂G_j with hole density log n/n): there Δ_s(E) stays below ηx up to a scale at which about ηn/log n levels are filled in one step, which multiplies the measure by about 1+η; so O(L) steps suffice. The source was re-read for this (arXiv:1301.0529, Definition 2.2, Lemmas 2.1, 2.2, C.1 and Appendices A–C): the definition of the class puts no condition on a_k(t) besides Σ|a_k|² = 1, and the lemmas impose no relation between n, τ, the error and μ(E). Points for the second check: if a_0 = 0 or a_n = 0 the polynomial Σa_kz^k in Appendix A is degenerate; perturb the a_k slightly (the inequality defining the class is strict); case N = 1 (there M < M_n, and the second inequality of the gain lemma, without the last term, must be used); monotonicity in the recursion when μ(E) > x.

### Literature searched
Translations: Remez and Turán–Nazarov inequalities on product spaces; small-ball and inverse Littlewood–Offord estimates; local Khinchine inequalities; anti-concentration of multi-affine polynomials.
Opened or read in abstract: A. Nishry, thesis, arXiv:1310.7542, §5 ("(probably) not the best possible", only the lower bound 2); O. Friedland, arXiv:2606.24823 (one exponential polynomial, no randomness); E. Abakumov, O. Friedland, Y. Yomdin, arXiv:2609.19473 (multi-affine polynomials on [0,1]^n, no joint (ω,θ) statement); Yu–Huang, arXiv:2607.17505 (deterministic).
Searches: OpenAlex full text "Log-integrability of Rademacher Fourier series" 21 (all titles read; 2026 items: Michelen–Yakir, Kawada twice, Dostoglou–Valettas, Angst–Mansanarez–Pham–Poly 2612.30202; none changes the exponent); "Rademacher" "Turán lemma" "log-integrability" 2; arXiv abs:"Turán" AND abs:"exponential polynomials" 4; abs:"random Fourier series" AND abs:"measurable set" 0.

## N068 (P037-Q6, P067-Q12): Almost-sure topological restrictions on finite parts of the skeleton

**Verdict: SOLVED BY COROLLARY (own derivation + the project's Theorem "isthmus"(b); needs the second check): Question 12.5 has the answer YES.** Almost surely the skeleton has **no vertex of degree one** (and no loop saddle has a zero-free bulb), although admissible configurations with such a vertex exist. Moreover vertices of degree two do occur with positive probability. Isthmuses also occur with positive probability (consequence 4), so the second half of Conjecture "A" of `paper/skeleton-topology` (almost surely no isthmus) is false and its question "Does K have an isthmus with positive probability?" has the answer yes. The complete description of the possible finite parts stays open.

### Theorem (the hot-spot property (H) holds for every domain)
Let D be a bounded simply connected domain, a_0 a boundary point (prime end), and let V solve ΔV = −2 in D, ∂_nV = 0 on ∂D∖{a_0}, with V − log|z−a_0| bounded near a_0 (more generally, all the flux 2|D| leaves at a_0). For z_0 ∈ D let Φ = Σ_{n≥0} φ_nζ^n map 𝔻 conformally onto D with Φ(0) = z_0, Φ(s_0) = a_0. Then
  2∂_zV(z_0)·Φ'(0) = Σ_{n≥1}(2n+1)φ_{n+1}φ̄_n − 2 s̄_0 Σ_{n≥1} n|φ_n|²,
and the right-hand side is never 0. So **V has no critical point in D**.

*Proof of the formula.* v = V∘Φ satisfies Δv = −2|Φ'|² in 𝔻, with zero normal derivative off s_0 and a boundary sink of flux 2|D| at s_0. (Uniqueness up to constants: a difference is harmonic, extends by reflection to ℂ∖{s_0}, is O(|log|ζ−s_0||) there and finite at ∞, hence constant.) With the Neumann function N(ζ,η) = −(1/2π)(log|ζ−η|+log|1−ζη̄|)+(|ζ|²+|η|²)/4π one has v = const + ∫_𝔻N(·,η)2|Φ'(η)|²dA(η) − 2|D|N(·,s_0), and 2∂_ζN(0,η) = (1/2π)(1/η+η̄). So 2∂_ζv(0) = (1/π)∫_𝔻(1/η+η̄)|Φ'|²dA − (2|D|/π)s̄_0. Insert Φ' = Σnφ_nη^{n−1}: ∫η̄|Φ'|²dA = πΣn φ_{n+1}φ̄_n, ∫η^{−1}|Φ'|²dA = πΣ(n+1)φ_{n+1}φ̄_n, |D| = πΣn|φ_n|². ∎
*Proof that it does not vanish.* Let S = Σn|φ_n|² = |D|/π, T = Σ_{n≥1}(2n+1)φ_{n+1}φ̄_n, and put φ_0 := 0 in this step. After a rotation of ζ, T ≥ 0, and T = Re Σ_{n≥1}n(φ_{n−1}+φ_{n+1})φ̄_n ≤ S^{1/2}(Σn|φ_{n−1}+φ_{n+1}|²)^{1/2}. By the parallelogram identity Σn|φ_{n−1}+φ_{n+1}|² = 2Σn(|φ_{n−1}|²+|φ_{n+1}|²) − Σn|φ_{n−1}−φ_{n+1}|² = 4S − Σn|φ_{n−1}−φ_{n+1}|². So |T| ≤ 2S, with equality only if φ_{n+1} = φ_{n−1} for all n ≥ 1, i.e. φ_2 = φ_4 = … = 0 and φ_1 = φ_3 = …; as S < ∞ this gives φ_1 = 0, which is impossible. ∎

(Origin: this is the multiplier argument of the 2026 proofs of the hot spots property for simply connected planar domains — multiply the boundary trace of ∇V by the coordinate functions Re s, Im s — which for this problem becomes an identity. Only |Φ'|² = a sum of squares of holomorphic functions is used; so the theorem also holds for domains in the hyperbolic plane.)

### Consequences
1. Every pair in the class 𝒟 of `paper/skeleton-topology` has the hot-spot property (H) (Definition "hot"). By Theorem "isthmus"(b) there, almost surely the skeleton has no vertex of degree one; by (a), almost surely no loop saddle has a zero-free bulb. The project had this only for convex (and star-shaped) D.
2. *In which sense this answers the question.* In the reading of the project's paper (patches with marked faces) this is a restriction: a marked face with a pendant edge inside is an admissible configuration (all marked faces simply connected, every edge and vertex on the boundary of a marked face), and it almost surely never occurs. **In the sheet's "Precise restatement" finite parts are unmarked finite subgraphs; there the theorem excludes nothing, since a vertex of a subgraph may have further edges in the skeleton, and that reading stays open.** The restriction is neither topological nor a flux effect: if |Φ'|² is replaced by a general positive density concentrated near an interior point, the same boundary value problem has an interior maximum.
3. *Degree two occurs* (item left open on the sheet). Take g_δ(z) = (2−z²)exp(δz²/2+3z⁴/16) with small δ > 0. For δ = 0 the origin is a degenerate saddle of U = log|g|−|z|²/2 (U = log 2 − x² + (x⁴−6x²y²+y⁴)/16 + O(|z|⁶)), and on (0,√2) one has −U_x(x,0) ≥ (3/2−δ)x. For small δ > 0 the origin is a nondegenerate maximum (Hessian diag(−2+δ, −δ)), the only other critical points near the segment [−√2,√2] are two nondegenerate saddles ±iy_δ, y_δ ~ 2√δ, and their four descending separatrices stay in the strip |y| ≤ Cy_δ and end at the simple zeros ±√2 (along such a curve (log y)' ≤ Cx as long as y ≥ y_δ). They bound a domain in which 0 is the only critical point; so exactly two ascending separatrices end at 0. This is stable, hence occurs with positive probability. (An earlier numerical example, a strip with a narrow waist, is no longer needed.)
4. *Isthmuses occur.* For β_1,…,β_n ∈ 𝔻 put P(z) = (z−1)Π(z−β_j)(1−β̄_jz), R² = n+½ and U(z) = log|P(z)| − R²|z|²/2 (this is the potential of the polynomial P(w/R), w = Rz). On |z| = 1, z ≠ 1, Re(zP'/P) = ½+n, so ∂_{|z|}U = 0: the circle is invariant under the gradient flow, and ∂_θU = ½cot(θ/2) + Σ_j Im[(1+β̄_jz)/(1−β̄_jz)] at z = e^{iθ}. Let F(z) = ((1+z)/(1−z))^{1/2}; Re F > 0 in 𝔻, Im F > 0 in the upper half disc. Choose r < 1 with c = rF'(−r) = r(1+r)^{−3/2}(1−r)^{−1/2} > 2, r < ρ < 1, and β_j = ρe^{iφ_j}, φ_j the quantiles of order (j−½)/n of the probability density Re F(rρ^{−1}e^{iφ})/2π. The trapezoidal rule for analytic periodic functions and Herglotz' formula give Σ_j(1+β̄_jz)/(1−β̄_jz) = nF(rz) + O(ne^{−κn}), with derivatives, on |z| ≤ 1, the error being real on the real axis. So ∂_θU = ½cot(θ/2) + n Im F(re^{iθ}) + O(ne^{−κn}|sin θ|) is positive on (0,π) and negative on (π,2π), and at z = −1: ∂²_{|z|}U = −(2n+1) − ∂_θ²U = n(c−2) − ¾ − o(1) > 0. Hence for large n the point −1 is a nondegenerate saddle whose two descending separatrices are the two half circles; both end at the simple zero 1. It is a loop saddle with n zeros in its bulb. This persists for entire functions close to P on a large disc, hence occurs with positive probability, and by the project's Theorem "structure"(b) it gives an isthmus of K. (With no zero in the bulb this is impossible, by consequence 1.)

### Checks
The formula agrees with a direct Fourier solution of the Neumann problem to 10 digits for random Φ of degree 8 and random s_0. The largest value of |T|/2S over sequences of length d is 0.530, 0.885, 0.9913, 0.99965, 0.999997 for d = 2, 5, 20, 100, 1000 (< 1, supremum 1 not attained). A search over 9 families of nonconvex domains found no interior maximum.

### Still open
The full list of restrictions; the natural guess is now that an admissible configuration occurs if and only if its graph has no vertex of degree one (lead 9). For the sphere (N069) see lead 10.

### Literature
- Yutian Li, *Strict hot spots and absence of interior critical points on simply connected planar Hölder domains*, arXiv:2611.29324 (22 November 2026, opened): no interior critical point for the first Neumann eigenfunction on simply connected planar domains; it extends an unrefereed AI-generated 2026 preprint for smooth domains, and K. Burdzy, arXiv:2610.12622 (October 2026). These papers treat eigenfunctions, not the point-sink problem, and are not used in the proof above.
- Earlier: C. Judge, S. Mondal, Ann. of Math. 191 (2020) 167–211; K. Burdzy, W. Werner, Ann. of Math. 149 (1999) 309–317; L. Hatcher, J. Spectr. Theory 15 (2025) 1367–1382 (small Dirichlet part). Narrow escape literature (M. J. Ward and coauthors) asks where the mean first passage time is largest; for one small window on the boundary of a simply connected domain the theorem says: at a boundary point, and the leading term has no interior critical point.
- Another name for the skeleton: **Weinstein skeleton**, see N069.

## N076 (P067-Q6): Exact constants in the Jancovici–Lebowitz–Manificat law

**Verdict: SOLVED BY COROLLARY for 1 < α ≤ 2 (derivation below, tail version, exact constants). Only α = 1 remains** (for ½ < α < 1 the constant is the project's own verified result). No paper with the range 1 < α ≤ 4/3 was found; Ghosh–Nishry (Constr. Approx. 48 (2018), §5) call it "plausible". The derivation uses only Jensen's formula, the density of a Gaussian vector and Rouché's theorem. It should get the second independent check.

### Statement proved
Let n(r) be the number of zeros of the GEF F(z) = Σ ξ_k z^k/√k! in {|z| < r}.
(a) For 1 < α < 2 and δ > 0: lim r^{−(3α−2)} log P{n(r) − r² > δr^α} = lim r^{−(3α−2)} log P{n(r) − r² < −δr^α} = −(2/3)δ³. Hence **L(α,δ) = −(2/3)δ³ for every α ∈ (1,2)**.
(b) For α = 2: log P{n(r) ≤ pr²} = −(Z_p+o(1)) r⁴ (0 ≤ p < 1) and log P{n(r) ≥ pr²} = −(Z_p+o(1)) r⁴ (p > 1), with Ghosh–Nishry's Z_p. Hence **L(2,δ) = −min(Z_{1−δ}, Z_{1+δ}) for 0 < δ < 1 and L(2,δ) = −Z_{1+δ} for δ ≥ 1** (tail version, no uniformity assumption needed).

### Proof
Notation: λ_k = e^{−r²}r^{2k}/k! (so Σλ_k = 1), g_r(θ) = F(re^{iθ})e^{−r²/2} = Σ ξ_k√λ_k e^{ikθ} (up to phases), A_r = ∫_0^{2π} log|g_r| dθ/2π, ψ(x) = x log x − x + 1 (ψ(0) = 1). Stirling: −log λ_k = r²ψ(k/r²) + ½ log(2πk) + O(1/k) for k ≥ 1.

*Step 1 (Jensen).* For t < r one has n(t) ≤ n(r), for t > r one has n(t) ≥ n(r). If n(r) ≤ m < r², put ρ = √m; if n(r) ≥ m > r², put ρ = √m > r. Jensen's formula ∫log|F(r_2e^{iθ})| − ∫log|F(r_1e^{iθ})| = ∫_{r_1}^{r_2} n(t)dt/t gives in both cases
  A_r ≤ A_ρ − s_0,  s_0 = (r²/2) ψ(m/r²).
(Check: deficiency, A_r − A_ρ ≤ m log(r/ρ) − (r²−m)/2 = −½(m log(m/r²) − m + r²); excess, A_ρ − A_r ≥ m log(ρ/r) − (m−r²)/2 = the same quantity.) For m = r² ± br^α, α < 2: s_0 = (b²/4) r^{2α−2}(1+o(1)). For m = pr²: s_0 = (r²/2)ψ(p).

*Step 2 (A_ρ is not large).* 2A_ρ ≤ log Σλ_k|ξ_k|² by Jensen's inequality, and E exp(½Σλ_k|ξ_k|²) = Π(1−λ_k/2)^{−1} ≤ e. So P{A_ρ ≥ 3 log r} ≤ e^{1−r⁶/2}, negligible. (Sharper, for α = 1: λ_k ≤ 1/(√(2π) r)(1+o(1)), so E exp(κrΣλ_k|ξ_k|²) ≤ e^{Cr} for κ = 1, and P{A_ρ ≥ u} ≤ exp(−r e^{2u} + Cr).)

*Step 3 (main bound).* For s ≥ 1 and every M ≥ 1: P{A_r ≤ −s} ≤ e^{−2Ms+M}(1+2s)^M / det Γ, where Γ is the covariance matrix of G_j = g_r(2πj/M), 0 ≤ j < M.
Proof. A_r is the average over φ of (1/M)Σ_j log|g_r(φ+2πj/M)|. For 0 < τ < 2, convexity of exp and rotation invariance give E e^{−τMA_r} ≤ E Π_j|G_j|^{−τ}. Expand Π(|G_j|^{−τ}1_{|G_j|≤1}+1) over subsets J; the density of G_J is at most (π^{|J|}det Γ_J)^{−1} and ∫_{|w|≤1}|w|^{−τ} = 2π/(2−τ), so E Π|G_j|^{−τ} ≤ Σ_J (2/(2−τ))^{|J|}/det Γ_J ≤ (1+2/(2−τ))^M/det Γ, because det Γ ≤ det Γ_J (Fischer's and Hadamard's inequalities, Γ_jj = 1). Take τ = 2−1/s and use Chebyshev. ∎
Γ is circulant with eigenvalues M Σ_{k≡l (mod M)} λ_k ≥ Mλ_k. Choose the window W of M consecutive integers k ≥ 0 with r²ψ(k/r²) ≤ 2s (one k for each residue class). Then −log det Γ ≤ Σ_{k∈W}(r²ψ(k/r²) + ½log(2πk) − log M + O(1/k)), and with M ≥ r (true for s ≥ 1) the last terms are O(M). Hence
  log P{A_r ≤ −s} ≤ −Σ_{k≥0} (2s − r²ψ(k/r²))_+ + O(M log(2+s)), M = |W|.
Only M sample points are used, not ≈ r²; this is what removes the error O(r² log² r) that restricted earlier work to α > 4/3.
– If 1 ≪ s ≪ r²: ψ(1+x) = x²/2+O(x³), M ~ 4√s r, and the sum is (16/3)s^{3/2}r(1+o(1)). The error O(√s r log s) is of smaller order as s → ∞. With s = s_0 − 3log r = (b²/4)r^{2α−2}(1+o(1)) (here α > 1 is used) the bound is exp(−(16/3)(b³/8)r^{3α−3}·r(1+o(1))) = exp(−(2/3)b³r^{3α−2}(1+o(1))).
– If s = (r²/2)ψ(p) − 3log r: the sum is r⁴∫_0^∞(ψ(p)−ψ(x))_+dx + O(r² log r), and ∫_0^∞(ψ(p)−ψ(x))_+dx = |∫_p^{q}x log x dx| = Z_p, with q as in Ghosh–Nishry (q(log q−1) = p(log p−1); q = e for p = 0, q = 0 for p ≥ e): with c = p log p − p = q log q − q, both sides equal ½|c(q−p)+(q²−p²)/2|.

*Step 4 (lower bound, 1 < α < 2).* Let m = ⌊r²+br^α⌋, b ≠ 0. On the event |ξ_m| ≥ 1, |ξ_k|√λ_k ≤ √λ_m/(4(k−m)²) for all k ≠ m, the term k = m dominates on |z| = r, so n(r) = m (Rouché). The probability is e^{−1}Π_{k≠m}(1−e^{−t_k²}), t_k² = λ_m/(16(k−m)⁴λ_k). The k with r²ψ(k/r²) ≤ r²ψ(m/r²)+C log r are those with |k−r²| ≤ |b|r^α(1+o(1)) + C'r^{2−α}log r; they contribute −Σ(r²ψ(m/r²)−r²ψ(k/r²))_+ − O((r^α+r^{2−α}log r)log r) = −(2/3)|b|³r^{3α−2} − o(r^{3α−2}), since α > 1. All other k contribute a factor ≥ ½ if C is large. So P{n(r) = m} ≥ exp(−(2/3)|b|³r^{3α−2}(1+o(1))), for every α ∈ (1,2). (This is the lower bound announced without proof by Ghosh–Nishry.) For α = 2 the same argument works with error O(r² log r), so their Theorem 6 is not needed. (For the tail events take the integer just inside the event: m = ⌊r²+δr^α⌋+1, m = ⌈r²−δr^α⌉−1, m = ⌊pr²⌋ for p < 1, m = ⌈pr²⌉ for p > 1.) ∎

### Checks
- Numerics (r = 40, 150, 400; s = 5…320): max_M(2Ms+log det Γ) divided by (16/3)s^{3/2}r is 1.21, 1.08, 1.02, 1.00 for s = 5, 20, 80, 320; after subtracting the error term M(1+log(1+2s)) it is 0.65, 0.89, 0.97, 0.99.
- ∫_0^∞(ψ(p)−ψ(x))_+dx = Z_p to five digits for p = 0, 0.3, 0.7, 1.4, 2.2, 3.5; p = 0 gives e²/4, Nishry's hole constant.
- Consistent with the known point-probability asymptotics for 4/3 < α < 2 (Ghosh–Nishry, Constr. Approx. 2018, Theorem 5.2) and α = 2 (Ghosh–Nishry, CPAM 2019, Theorem 6).

### What remains open
α = 1: existence of L(1,δ) should follow from a near-superadditivity argument (see "promising leads", 2); no explicit value is known, even in physics. Steps 1 and 3 with the sharper form of Step 2 (u = 2 log δ) give limsup_{r→∞} r^{−1} log P{|n(r)−r²| ≥ δr} ≤ −(2/3)δ³(1−O(log δ/δ²)) as δ → ∞, an upper bound for the probability only; the lower bound of Step 4 loses O(r log r) at α = 1, more than the main term. Near δ = 0 the rate should be Gaussian, δ²/(2c_1) (heuristic).

### Searches
Translations: one-component plasma (large charge fluctuations), full counting statistics, winding of stationary Gaussian processes, Toeplitz/circulant determinants. OpenAlex full text "Jancovici" "Lebowitz" "Manificat" from 2024: 23 (all titles read; Nishry–Yakir 2025 hierarchical gas; Waknin 2025 hyperbolic overcrowding; Kopelevitch 2026 Ginibre overcrowding; nothing on the GEF constants). OpenAlex search "large charge fluctuations two-dimensional one-component plasma": 49. "Weyl polynomials" "large deviation": 29. arXiv abs:Jancovici 18, abs:"counting statistics" AND abs:zeros AND abs:Gaussian 8. Papers opened: Ghosh–Nishry 2018 (§§2, 5, 6; Theorems 2.3, 5.1, 5.2, Remark 5.1), Ghosh–Nishry 2019, Butez 2017 (thesis, Chapter 5). Fenzl–Lambert (IMRN 2021) treat determinantal processes only.
Citations: S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268; S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019) 3–62, arXiv:1609.00084; F. Nazarov, M. Sodin, A. Volberg, Comm. Math. Phys. 284 (2008) 833–865, arXiv:0707.3863.

## N078 (P067-Q8): Large and huge deviations for smooth linear statistics

**Verdict: SOLVED BY COROLLARY for one of the two open points (the limit at t = cr³ for every fixed c > 0); the rate function for t ≍ r is a promising lead (3).**

### Statement (macroscopic regime)
Let h be real, continuous, compactly supported, M_± > 0, c > 0. Then lim_{r→∞} r^{−4} log P{±n̄(r,h) > cr²} exists and equals −J_±(c), where
  J_±(c) = lim_{a→∞} a² min{I_W(μ) − min I_W : μ probability on ℂ, ±(a∫h(√a z)dμ(z) − (1/π)∫h) ≥ c},
  I_W(μ) = 2 sup_z(∫log|z−w|dμ(w) − |z|²/2) − ∬log|z−w|dμdμ.
J_± is finite, convex and continuous on (0,∞). (In the units of the sheet, t = cr³.)

### Derivation
*Input 1.* LDP for Weyl polynomials P_N(z) = Σ_{k≤N}ξ_kz^k/√k!: the empirical measures of the zeros of P_N(√N z) satisfy an LDP in the weak topology with speed N² and good rate function I_W − min I_W. Source: R. Butez, thesis (Univ. Paris-Dauphine, 2017), Theorem 5.2, adapting O. Zeitouni, S. Zelditch, IMRN 2010, no. 20, 3935–3992; stated as Theorem 2.3 in Ghosh–Nishry, Constr. Approx. 48 (2018).
*Input 2.* n(R_0r) ≤ Ar² off an event of probability e^{−c(A)r⁴}, c(A) → ∞ (Krishnapur; also N076(b) above). So in the comparison of F with P_N below, h may be replaced by a smooth function within η; supp h ⊂ D(0,R_0), R_0 ≥ 1.
*Truncation.* Let N = ⌊ar²⌋, F = P_N + T_N. Fix B. (i) If a ≥ a_1(R_0), |T_N| ≤ e^{−ar²} on D(0,2R_0r) except with probability exp(−e^{cr²}). (ii) sup_{|z|≤r}|P_N| ≥ e^{−Br²} except with probability e^{−2Br⁴(1−o(1))}: by Cauchy's estimates the opposite forces |ξ_k| ≤ e^{−Br²} for all k ≤ r². (iii) sup_{|z|≤4R_0r}|P_N|, sup_{|z|≤4R_0r}|F| ≤ e^{(16R_0²+1)r²} except with probability exp(−e^{cr²}). Off these events v = r^{−2}log|P_N(r·)| and v_F = r^{−2}log|F(r·)| lie in a compact set of subharmonic functions (bounded above on D(0,4R_0), sup over the unit disc ≥ −B−1), hence are uniformly integrable on D(0,2R_0), and |{v ≤ −a/2}| → 0 as a → ∞, uniformly. Off {v ≤ −a/2} one has |v−v_F| ≤ 2e^{−ar²/2}. So |n(r,h;F) − n(r,h;P_N)| = (r²/2π)|∫Δh(v_F−v)| ≤ εr² for a ≥ a_0(ε,B).
*Contraction.* n(r,h;P_N) = N∫h(√N z/r)dμ_N(z), and μ ↦ a∫h(√a z)dμ is weakly continuous. Let J_a(c) be the minimum in the statement before the limit; I_W is convex and the constraint is linear, so J_a is convex, J_a(0) = 0. Hence, for every ε and B and a ≥ a_0(ε,B):
  −J_a(c+ε) ≤ liminf r^{−4}log(P{n̄ > cr²}+e^{−Br⁴}) and limsup r^{−4}log P{n̄ > cr²} ≤ −min(J_a(c−ε), B).
The known lower bound P{n̄ > c'r²} ≥ e^{−C(c')r⁴} (the project's Theorem; for h ≥ 0 also Krishnapur) with B > C(c') gives J_a(c'−ε) ≤ C(c') uniformly in a, so the convex functions J_a are uniformly Lipschitz near c, the two bounds differ by O(ε), and the limit exists. The case of −h is the same. ∎

*Explicit value* (proved in `targets/gef-linear-statistics-2/constructor_A.md`): J_±(c) = inf{(1/2π)∫|∇v|² + (2/π)∫|v| : v ≤ 0 compactly supported, Δv ≥ −2, ±(1/2π)∫hΔv ≥ c}. If M_± = 0, everything holds for 0 < c < ‖h‖₁/π, and the probability is 0 for larger c.

This settles "the existence and value of the limit at t = cr³ for fixed c" (value: an obstacle-type variational problem; explicit when h is close to the indicator of a disc, where it gives Z_p).

### Searches
Translations: large deviations of additive functionals of stationary Gaussian fields; process-level (level-3) LDP with specific relative entropy; Coulomb gas empirical fields; winding of Gaussian processes. Web searches: "large deviation principle zeros of Gaussian entire function linear statistics rate function process level" (5 results: Ghosh–Nishry 2018/2019, Tsirelson 2019, Leblé–Serfaty 2017); "large deviations level 3 stationary Gaussian random field continuous spectral density" (5: Donsker–Varadhan 1985, Bryc–Dembo 1995, Bolthausen–Deuschel 1993, Ciccone–Ferrante 2020; the ℤ^d-indexed case is Steinberg–Zeitouni 1992 as quoted by Bryc–Dembo). None treats t ≍ r for GEF zeros. New arXiv postings 14–22 December: nothing.

## N064 (P037-Q2): Tail of the length of the gradient curve to the sink

**Verdict: PARTIAL – NEW RESULT (own derivation with a tool from o-minimal geometry; needs the second check).** Nothing in the literature on ℓ_z itself. The derivation gives Λ(R) = −log P{ℓ_z > R} ≥ c R^{4/3}/log R, so **Λ(R)/R → ∞**, the point the sheet names as missing. With the project's upper bound the window becomes R^{4/3−o(1)} ≤ Λ(R) ≤ R^{3/2+o(1)}. The exact order stays open.

### Statement
There are c > 0, R_0 with P{ℓ_z > R} ≤ exp(−c R^{4/3}/log R) for R ≥ R_0. (The proof below is written with M = R^{2/3} and gives (log R)³ in the denominator. With M = R^{2/3}log R the time costs R²/M = R^{4/3}/log R and the depth M²/(log R)³ = R^{4/3}/log R; nothing else changes.)

### Proof
Take z = 0; Γ is the gradient curve from 0 to its sink a; M = R^{2/3}, d = R^{−12}, N = R^{10} (integer part). f* = f e^{−|z|²/2}. All exceptional events below have probability ≤ exp(−R^{1.9}) unless stated; in particular Γ ⊂ D(0,R²) (Nazarov–Sodin–Volberg 2007, Theorem 1.4), τ_0 ≤ R², sup_{D(0,R²+2)}|f*| ≤ R.

*Step 1.* U decreases along Γ. If the part of Γ with U > −M has length ≥ R/2, then R²/4 ≤ τ_0 (U(0)+M) by Cauchy–Schwarz, so τ_0 ≥ R^{4/3}/5 (unless U(0) > R^{0.1}, probability exp(−e^{R^{0.1}})). Since P{τ_0 > t} = e^{−2t}, this has probability ≤ e^{−(2/5)R^{4/3}}. Otherwise the part Γ' with U ≤ −M is a connected curve of length ≥ R/2 ending at a.

*Step 2: diam Γ' ≥ d.* Then |f*| ≤ e^{−M} on a continuum of diameter ≥ d. For x on it put G(w) = f(x+w)e^{−x̄w−|x|²/2}, so |f*(x+w)| = |G(w)|e^{−|w|²/2}. By the two-constants theorem (the harmonic measure of a continuum of diameter d in D(0,2), seen from D(0,1), is ≥ c/log(1/d)), |f*| ≤ exp(−cM/log R) =: e^{−M'} on a disc of radius ½ centred at a point of a fixed ¼-net of D(0,R²+2). By stationarity and Cauchy's estimates this forces |ξ_k| ≤ e^{−M'/2+1} for all k ≤ cM'/log M', which has probability ≤ exp(−cM'²/log M'). Total: ≤ R^5 exp(−c R^{4/3}/(log R)³).

*Step 3: diam Γ' < d* does not occur, off the exceptional events: then Γ' ⊂ D = D(a,d) has length ≤ 1.
*Lemma T.* Let P be a polynomial of degree ≤ N, U_N = log|P| − |z|²/2, and D a disc of radius d ≤ 1. For almost every v let μ_N(v) be the minimum of |∇U_N| on {U_N = v} ∩ D̄. Then ∫ dv/μ_N(v) ≤ C(N+1)d. Proof: the minimum is attained on ∂D or on the set T where ∇|∇U_N|² is parallel to ∇U_N. T is given by a polynomial of degree ≤ CN in (x,y); if this polynomial does not vanish identically (true almost surely below), then by Crofton's formula and Bézout's theorem the length of T∩D is ≤ CNd. The coarea formula on the curve T∪∂D gives ∫dv/μ_N(v) ≤ ∫_{T∪∂D}|∂_{tan}U_N|/|∇U_N| ds ≤ length(T∩D)+2πd. ∎ (This is the "talweg" argument of D'Acunto and Kurdyka.)
(Hypothesis to add: the polynomial defining T does not vanish identically. It does for P = cz^k, but not for P = z−1, hence almost surely not for f_N.) *Transfer to f.* The lower bound for |f*| off the small discs, the radial flow in them and the bound for the Hessian used here are proved in `targets/gradient-curve-tail-2/constructor_A.md`. Let f_N be the Taylor polynomial of degree N. Off the exceptional events: |f−f_N|e^{−|z|²/2} and the same for derivatives are ≤ e^{−N} on D(0,R²+1); zeros there are at mutual distance ≥ e^{−R²}; each D(b,e^{−2R²}), b a zero, lies in the basin of b with nearly radial flow; |f*| ≥ exp(−R^8) outside these discs. So Γ' avoids all D(b,e^{−2R²}), b ≠ a, and has length ≤ 1/10 inside D(a,e^{−2R²}). On the rest, |∇U−∇U_N| ≤ e^{−N/2}. The part where |∇U| ≤ e^{−N/8} has length ≤ τ_0e^{−N/8} ≤ 1/10. On the remaining part write Γ' as a function of u = U and put v(u) = U_N(Γ'(u)); there v' ∈ [½,2] and u ↦ v(u) is injective (it is within e^{−N/2} of u and strictly monotone on intervals of length e^{−N/3} around each such u), and |∇U_N| ≤ 2|∇U|. Hence its length is ∫du/|∇U(Γ'(u))| ≤ 4∫dv/μ_N(v) ≤ C(N+1)d ≤ 1/10. ∎

### Checks and remaining gap
The three costs (time R²/M, depth M², and M per visited unit square) balance at R^{4/3} because Step 2 uses only one unit square. If Γ' always visits ≥ R^{1−o(1)} unit squares, the cost of depth is M·R^{1−o(1)} and the balance gives R^{3/2−o(1)}, matching the project's upper bound: see "promising leads", 1.

### Searches
Translations: Morse–Smale complexes and cosmic web; steepest-descent lines on random surfaces; o-minimal geometry (lengths of gradient trajectories); Weinstein skeleta. OpenAlex searches: "length of steepest descent lines random Gaussian surface" 688 (first 8 read, none relevant); "Morse–Smale complex of random Gaussian field" 11; thesis search 57 (8 read); arXiv abs:"gravitational allocation" and abs:"critical points" AND abs:"Gaussian entire" (Haimi–Odelius–Romero 2510.06821, local repulsion of zeros and critical points; no trajectories). Web: D. D'Acunto, K. Kurdyka, Bull. Lond. Math. Soc. 38 (2006) 951–965, DOI 10.1112/s0024609306018911, and their preprint "Bounds for gradient trajectories of definable functions with applications to robotics and semialgebraic geometry" (Theorem 6.1: uniformly bounded length in definable families; Theorem 7.10: length ≤ rν(n)((3d−4)^{n−1}+2(3d−3)^{n−2}) in a ball of radius r for polynomials of degree d; trajectories may re-enter the ball), opened.

## N066 (P037-Q4) and N067 (P037-Q5, P067-Q11): number of neighbouring basins; basins meeting at a maximum

**Verdict: NO CHANGE for both** (no paper on the tails or on the mean); two strong leads (4 and 5 below): both upper bounds should improve to e^{−cN}, and for N067 the lower bound should improve from e^{−Cm²} to exp(−Cm(log m)^{3/2}), which would fix the order in N067(b) up to a power of the logarithm.
Translations: "connectivity of the cosmic web" (number of ridges per maximum: for a real Gaussian field in the plane the mean is 4, here 8), vertex degrees of Morse–Smale complexes, vortex stagnation points, Weinstein skeleta. Searches: OpenAlex "connectivity of the cosmic web number of filaments per maximum" (8 read; numerical distributions for real fields only), full text "gradient flow" "Gaussian entire function" "basins" from 2020, arXiv abs:"cosmic web" AND abs:connectivity AND abs:Gaussian; the author lists of Sodin, Nishry, Yakir, Wennman on arXiv since June 2025. New since the first sweep: nothing (all postings of 14–22 December in twelve categories, 2061 papers, filtered by keywords).

## N069 (P037-Q7, ATT-nsv-allocation-maxima-graph): skeletons on the sphere

**Verdict: NO CHANGE for the question, but the object is known under another name, and the sheets (N069, N068) should cite it.** For a holomorphic section s of a positive line bundle L over a compact Riemann surface X, the union of the separatrices of −log|s|_h is the **Weinstein skeleton** W(X∖D), D = {s = 0}. For X = ℂP¹, L = O(N) with the Fubini–Study metric this is exactly the skeleton of N069 (and N068 is its local limit). It is studied by N. A. Tyurin in "special Bohr–Sommerfeld geometry"; the equal areas of the faces are the Bohr–Sommerfeld condition.
- N. A. Tyurin, *Special Bohr–Sommerfeld geometry*, Russian Math. Surveys 80 (2025), no. 2, 299–334, DOI 10.4213/rm10219e; *Special Bohr–Sommerfeld geometry: variations*, Izv. Math. 87 (2023), no. 3, 595–615, DOI 10.4213/im9374e, arXiv:2104.12461; earlier arXiv:1508.06804, arXiv:1708.00723. (All opened; HTTP 200.)
- What he says: N = 2, one smooth loop. N = 3, for z_0³−z_1³ the skeleton is the theta graph (two minima, three saddles), and (Izv. 2023, §4, Example) "For generic holomorphic section, the corresponding Weinstein skeleton W(X∖D_α) is presented by a 3-valent graph on the 2-sphere with two vertices and three edges"; the 2025 survey repeats that "the same holds for an arbitrary smooth section".
- Match check: this is not correct for the Fubini–Study metric. Three zeros near one point (for instance −ε, 0, ε) give one maximum and two saddles, stably, i.e. the figure-eight. Our numerical count for 600 random triples (two charts): one maximum in about 95 %, two maxima in about 5 %. This agrees with the project's theorem (both graphs occur with positive probability; second pass: five candidate maps). No classification for N ≥ 4 is given, and no realization or exclusion theorem for general graphs.
- Not found: any result on isthmuses (loop saddles) in this language. Related tools: P. Biran's decomposition (discs of equal area in the complement of the skeleton); D. Auroux, D. Gayet, J.-P. Mohsen (isotropic submanifolds avoided by asymptotically holomorphic sections) concern large degree and do not fix N.
Searches: web "Tyurin special Bohr–Sommerfeld Weinstein skeleton CP^1 O(3)" (5 results, all opened), OpenAlex "gradient flow of log norm of holomorphic section Lagrangian skeleton" 25, "stagnation points streamline topology point vortices sphere" 7, arXiv abs:"Biran decomposition" 3, abs:"point vortices" AND abs:sphere AND abs:topology.
Sheet correction proposed (N069, "Previous results"; N068, one line): add the references above with the remark on N = 3.

## N082 (P034-Q2): Bi-Lipschitz choice of h in F = φ(U∘h)

**Verdict: NO CHANGE.**
Translations: representation u = h∘χ of solutions of div(A∇u) = 0 in the plane (Bers–Nirenberg, Bojarski); geometric critical points; Stoïlow factorization; bi-Lipschitz criteria for quasiconformal maps; similarity principle.
Papers opened:
- G. Alessandrini, R. Magnanini, SIAM J. Math. Anal. 25 (1994), DOI 10.1137/s0036141093249080, Theorem 2.1: for every bounded measurable elliptic A, u = h∘χ with h harmonic and χ quasiconformal, dilatation ≤ (1−λ)/(1+λ). This is the general (and earlier) form of Lemma 3.4 of Nazarov–Polterovich–Sodin; it should be cited in the sheet. No Lipschitz statement for χ, also not in Alessandrini–Magnanini 1992 (Ann. SNS Pisa 19, 567–589) or Alessandrini–Nesi (arXiv:1810.03003).
- J. Mateu, J. Orobitg, J. Verdera, arXiv:0802.1185 (J. Math. Pures Appl. 2009): χ is bi-Lipschitz if the Beltrami coefficient is Hölder on a C^{1,ε} domain and 0 outside; not applicable, because the phase \overline{u_z}/u_z jumps at every critical point.
- M. Cao, B. Du, arXiv:2612.27813 (17 December 2026), "Sharp smoothness in the Mateu–Orobitg–Verdera problem": maximal singular integrals; unrelated to the question.
- Y. Bian, arXiv:2612.27232 (17 December 2026): negative answer to a question of Semmes on bi-Lipschitz parametrizations of chord-arc hypersurfaces; same flavour (loss growing with the number of scales), no implication.
Searches: OpenAlex "quasiconformal map bi-Lipschitz Beltrami coefficient conjugate phase…" 9, "bilipschitz quasiconformal mappings Beltrami coefficient sufficient condition…" 5; full text "quasiconformal" "Lipschitz" "Nazarov, Polterovich and Sodin" "eigenfunctions" 1; arXiv abs:"bi-Lipschitz" AND abs:"Beltrami" 2, abs:"bilipschitz" AND abs:quasiconformal AND abs:elliptic 1.
Remark for the constructors: h must carry critical points of u to critical points of U with the same critical values, so a negative answer to (Q2-int) can be sought through a mismatch between distances of critical points and differences of critical values at several places where φ has different values (one normalization λ in c = φ²/λ cannot serve two clusters joined by a gradient line).

## N084 (P034-Q4, ATT-nps-higher-dim-positivity-volume): Vol{u > 0}, n ≥ 3

**Verdict: NO CHANGE** (part (a) as in the sheet; part (b), smooth metrics: nothing new; best refereed bound still Mangoubi's λ^{−(n−1)/2}).
- The Logunov–Nazarov work on the distribution of signs is still not public (web search; Muirhead–Wigman 2604.22567 cite it for smooth closed surfaces only; arXiv lists of Logunov since June 2025: 4 papers, none on this). D. Mangoubi's bound: arXiv:math/0703663, Theorem 1.2 (opened). Z. Wang, arXiv:2609.11444 v2: "No result for general variable-coefficient equations is asserted here" (opened).
- New related preprints on nodal and critical sets (Foster–Greilhuber–Jiang–Wang 2612.11442; Shen–Zhuge 2611.29500; Jiang–Wang 2609.17224, Dini coefficients; Liu–Tian–Yang 2612.22342) give upper bounds for sizes of sets, no lower bound for {u > 0}.
- Lead 6 below: for smooth metrics a bound λ^{−o(1)} seems within reach.
Searches: arXiv abs:"doubling index" OR "doubling indices" 69 (2026 items read), abs:"positivity set" … 153 (noise), abs:"quasi-symmetry" AND abs:eigenfunctions 0; two web searches.

## N099 (P132-Q1): Boundary doubling index in Lipschitz domains

**Verdict: NO CHANGE.**
- D. Kriventsov, Z. Li, Rev. Mat. Iberoam. 41 (2025) 837–866, arXiv:2307.10517, Theorem 1.3 and the remark after it (opened): at a conical point the doubling index has a limit, possibly +∞; "does not exclude the possibility that u vanishes to infinite order near 0, i.e., strong unique continuation property (SUCP) fails". No example with an infinite limit is given there, in Z. Li, arXiv:2305.00612, or elsewhere. One such example in a Lipschitz (or C¹) domain, d ≥ 3, would answer N099 negatively.
- Z. Li, arXiv:2612.29179 (17 December 2026, new): strong unique continuation at the boundary for zero Neumann data on C^{1,α} domains, by a Weiss-type monotonicity formula with two centres; not Dirichlet, not Lipschitz.
- Domingo-Pasarin, Hidalgo-Palencia, Martínez, Torres-Latorre, arXiv:2609.15923 (C¹ slit domains); Wang–Zhu, arXiv:2609.21988 (C^{1,Dini}); T. H. Wolff, Comm. Anal. Geom. 2 (1994) 79–102 (infinite-order vanishing for |Δu| ≤ C|∇u|/|x|, d ≥ 4; the technique closest to a possible counterexample).
Searches: arXiv (abs:"unique continuation" AND abs:"boundary") AND abs:Lipschitz 21; abs:"singular set" AND abs:boundary AND abs:"harmonic functions" AND abs:Lipschitz 1; OpenAlex full text "boundary unique continuation" "Lipschitz" from 2026: 31; web search "strong unique continuation at boundary point fails Lipschitz domain" (5 results).

## N100 (P132-Q2): Boundary uniqueness conjecture (Lin)

**Verdict: NO CHANGE** (open for general Lipschitz domains, d ≥ 3).
- Another name: the **"modified Bers conjecture"**. L. Escauriaza, *The modified Bers conjecture*, Current Developments in Mathematics 1997, no. 1, 225–226, DOI 10.4310/cdm.1997.v1997.n1.a14 (opened). It states the conjecture for connected Lipschitz domains and records what was known in 1997: it holds when the boundary is locally the graph of φ with (x−y)·∇φ(x) − (φ(x)−φ(y)) ≥ −M|x−y|^{1+α}, "in particular … when the functions φ are the sum of a C^{1,α} function and a convex function". Proposed addition to the sheet: this name, and credit for the class "C^{1,α} + convex", which is a sub-case of item (iii)(b),(c) of our progress.
- Harmonic-measure form (h = difference of two Green functions): "two harmonic measures of a Lipschitz domain with different poles have equal densities on a set of positive measure". Searched under this name: nothing (OpenAlex 10 read).
- G. Qin, W. Zhan, arXiv:2608.01683 (opened): vanishing jets on a nowhere dense set of positive measure in the half-space; no open vanishing patch. X. Tolsa's 2026 congress survey (arXiv:2607.16457, opened) does not discuss the conjecture. Lloret–Tolsa 2608.17838, Cai–Jeznach–Tolsa 2610.15805 and 2610.15759, Mourgoglou–Puliatti–Tolsa 2611.24519: other questions.
- Most recent confirmation of openness found: S. Vita, Bull. Lond. Math. Soc. 2026 (arXiv v4, March 2026): "The conjecture in its generality is still open."
Searches: as N099; OpenAlex full text "Lipschitz domains" "vanishes on a relatively open" from 2025: 5; "harmonic function vanishing on boundary piece normal derivative zero…" 237 (10 read); citing works of Escauriaza 1997: 0; web search on Lin's conjecture 2026 (5 results).

## Promising leads (each needs a proof of a page or more)

1. **N064, order R^{3/2+o(1)}.** Statement: −log P{ℓ_z > R} = R^{3/2+o(1)}. Missing lemma (packing): off an event of probability e^{−R^{3/2}}, a piece of a gradient curve of length ≥ R/4 with total drop of U ≤ R^{2/3} visits ≥ R/(log R)^C unit squares. Ingredients: (a) deviation bound, provable as in Step 2: a connected chain of m unit squares each crossed by a curve on which U ≤ −M, M ≥ C log R, has probability ≤ exp(−cMm) (separated points, Gaussian determinant, count of lattice animals); (b) thin zero-free strips between two adjacent passes: with width w and speed v = |∇U|, (wv)' = 2w and no flux through the long sides, hence log(wv) grows at rate 2/v; if the drop across the square is ≤ c/log R, all widths expand by a factor ≥ R^{100}, the passes are packed near one crest where U differs by O(w²) between neighbours, which is less than the drop of one pass; so two slow passes cannot be neighbours without a zero between them; (c) control of squares with many zeros. Lemma T gives length ≤ C(degree) per unit disc for all passes together, with effective degree about M/log M; what is needed is a bound R^{o(1)} (D'Acunto–Kurdyka, Theorem 6.1, gives uniform bounds in definable families, without control of the constant). Then max(M·R^{1−o(1)}, R²/M) gives 3/2.
2. **N076, α = 1.** Statement: L(1,δ) exists and equals −2πI(δ/2π), I the convex, even, finite rate function of the flux of −∇U/2π through a segment of length T, at speed T. Proof plan: near-superadditivity over blocks of length (log r)² with gaps C√log r (almost independence lemmas of Nazarov–Sodin–Volberg 2008), exponential moments of the flux through the gaps from the bound N076, Step 3. Expected: 2πI(δ/2π) ~ δ²/(2c_1) as δ → 0 and ~ (2/3)δ³ as δ → ∞.
3. **N078, t ≍ r.** Statement: with p(s) = lim L^{−2} log E exp(s∫_{[0,L]²}(U−EU)) (finite exactly for s > −2/π up to the end point), lim r^{−2} log P{r n̄(r,h) > κr} = −sup_{0≤θ≤4/A_+}(θκ − ∫_ℂ p(θΔh/2π)) for every κ > 0, and similarly for −. Ingredients: existence of p by near-superadditivity; the known theory for stationary Gaussian fields (Donsker–Varadhan 1985; Steinberg–Zeitouni 1992 for ℤ^d) applied to the lattice of commuting magnetic translations; beyond the last exposed point the rate is linear with slope 4/A_+ and is attained by adding the project's "well".
4. **N067(b), order m^{1+o(1)}.** Lower bound P⁰{M > m} ≥ exp(−Cm(log m)^{3/2}): along a crest of U of length Cm that descends from the maximum, every zero next to the crest has a strand of its basin that runs up the crest to the maximum (a point at distance e^{−2x/v} from the crest leaves it at distance x), so about m basins meet there; the cost is that of a long gradient curve (Nazarov–Sodin–Volberg 2007, §9; the crest event of the project's N064 paper). Only ascending separatrices, which contract towards the crest, have to be controlled, so the event is stable. Upper bound P⁰{M > m} ≤ Ce^{−cm}: the curves from the maximum to the m zeros cover a connected chain of ≥ cm/W² cells of side W, each crossed by a gradient curve of displacement ≥ W; each such event has probability ≤ e^{−cW(log W)^{3/2}} (Theorem 1.4 there); needs a decoupled (robust) version of that theorem for many separated cells.
5. **N066, upper bound e^{−cN}.** The same argument with the descending separatrices of the N boundary saddles (they join the zero of B_z to N other zeros) gives P{N_z ≥ N} ≤ Ce^{−cN} instead of e^{−c√N(log N)^{3/2}}. For the lower bound the crest does not help: here N curves must converge to one zero, while the flow expands areas (div(−∇U) = 2), so the true exponent is probably of order N² up to logarithms.
6. **N084(b), smooth metrics.** Statement: for every smooth closed (M^n,g), n ≥ 3, the ratio is ≥ exp(−C(log log λ)²). Plan: frequency layers as in the project's proof; replace the analytic step by Logunov's theorem that most subcubes have a smaller doubling index (it gives doubling index ≤ K^{1−ε} at scale δ/K for most points), and iterate: Φ(N) ≥ c(log N)^{1−n}Φ(N^{1−ε}). Missing: for smooth coefficients, that forced growth e^{K} across a ball of radius δ puts a zero within Cδ/K of a fixed proportion of the points.
7. **N099, negative answer.** Construct a Lipschitz (even C¹) domain in ℝ³ and h with N_h(0,r) → ∞. In log-polar coordinates h solves an elliptic evolution on spherical domains Σ_t with moving boundary; for modes of degree l that are not concentrated at ∂Σ_t the coupling produced by boundary speed τ is of order τl, larger than the gap between consecutive degrees, so lower modes might be cancelled exactly at each scale (as in the constructions of Pliš, Miller and Wolff for rough coefficients). For modes concentrated at the boundary the similarity principle seems to prevent this. Heuristic only.
8. **N082, positive answer by choosing the amplitude.** Write ∂u ≈ G/2 with G holomorphic (similarity principle) and c = 1+b in item (2) of the sheet. Admissible maps correspond to real 1-forms β = Re(bG dz) with dβ = Re(aG)dA, a = 2∂̄ log φ·(const), |a| ≤ C‖q‖. If at every point z_0 the amplitude |b| is summable over the dyadic scales around z_0 at which G has many zeros, h is bi-Lipschitz with a constant depending on ‖q‖ only. By duality and the coarea formula, a pointwise bound |b| ≤ w is possible if and only if |∫_{Ω'} Re(aG)dA| ≤ ∫_{∂Ω'} w|G||dz| for all domains Ω'. For the ring with a gap, G = (z^N−1)/(z−1), the choice w ≈ (local scale) violates this (take Ω' = {|z| < 1−1/N}), but b of size ‖q‖ at a single dyadic distance from the gap point suffices, and then the log N of the NPS map disappears. Question for the constructors: can the flux always be routed so that every point sees a bounded sum over scales? A fractal arrangement of rings is the natural test for a negative answer.
9. **N068, complete list of restrictions.** Statement: an admissible configuration occurs with positive probability if and only if its graph has no vertex of degree one. "Only if" is the theorem above. For "if" one needs, for every such plane graph, an entire function whose separatrices realise it. The proof of consequence 4 suggests a flexible method: with many zeros, −∇U on a given curve can be prescribed up to a small error by the density of zeros on both sides, so Neumann domains of prescribed shape can be glued along flow-invariant curves.
10. **N069, pendant edges on the sphere.** The spherical version of the theorem would exclude the two remaining candidates for N = 3 with a pendant edge. Needed: |∫_𝔻(1/η+η̄)ρ dA| < 2∫_𝔻ρ dA for ρ = |ψ'|²/(1+|ψ|²)², ψ univalent. It holds in all numerical tests; the proof above does not apply because ρ is not a sum of squares of moduli of holomorphic functions.
