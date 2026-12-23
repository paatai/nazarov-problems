Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (problem N214, almost sure uniqueness of global solutions, small coupling)

Audited file: `constructor_A.md`, md5 be4d7404cd2a91c26a6c875bdcd89669 (unchanged during the audit). Started 23:32 PT, Monday 21 December 2026; final version 23:50 PT, Monday 21 December 2026.
No `blind_*` file was opened before this report was final. `constructor_A2.md` (a second report, on the whole L² region) appeared at 23:39 PT; only its Sections 1–3 were read; it is **not** audited here.

## 1. Verdict

| Item | Verdict | Remarks |
|---|---|---|
| Lemmas 1–6, Propositions 7, 8 | **VALID** | every inequality derived again (Section 2) |
| Theorem D (deterministic classification) | **VALID** | Section 3 |
| **Theorem 1** (0)–(v) | **VALID** | one event for all b, all solutions, all data; no measurability in ω is used |
| **Theorem 2** | **VALID** | β₀ depends on σ only through the method (Section 4) |
| Corollaries 3, 4 | **VALID** | |
| Text around the theorems, proposed sheet text | VALID WITH FIXES | F1–F6 (Section 7), all minor; none concerns a proof |
| Novelty | NEW AS FAR AS WE CAN TELL | Section 5 |

No error was found in any proof.

**Is the conjecture of the sheet proved in full?** *For the forcing treated here, yes; for the forcing as the sheet words it, no.* For d ≥ 3, small β and Gaussian forcing that is white in time and white noise mollified by a bounded kernel of compact support, every reading of the conjecture that is not already disproved is now a theorem (table in Section 6). But the sheet, like the source, speaks of "a space-time stationary random potential"; forcing that is correlated in time or not Gaussian is not covered. So the sheet may say "solved for Gaussian forcing that is white in time", not "solved". Recommended status in the index: Section 6.

## 2. The probabilistic part, line by line

**4.0.** R = φ⋆φ̃ is continuous, supported in B(0,ϱ), |R| ≤ R(0) by Cauchy–Schwarz: this is all that is used about φ, so its sign plays no role (R may be negative; every exponential moment is bounded through |R| ≤ V). (4.1) by Tonelli. The joint measurability of (X,ω) ↦ W(h_{I,X}) follows from continuity in probability on a separable metric space.

**Lemma 1.** ab/(a+b) ≥ ½min(a,b) gives the conditional covariances for the three types; for type (−) the process after r₁ is a bridge to y given X_{r₁} and is independent of the past (Markov property; the drift disappears). Covariances add up for X−X′. g(min) ≤ g(r−r₁)+g(t₀−r), so the inner integral is ≤ 2R(0)∫g = K also if J is unbounded. Splitting at r: the two halves are again pairs of the three types. Correct; the constants do not depend on end points or drifts. This is the point where "uniform in space and time" is decided.

**Lemma 2.** (a) 𝐄𝓩_{I′}𝓩_I = 𝐄𝓩_I², and |e^A−e^B| ≤ |A−B|e^{max(A,B)}, max ≤ β²∫_JV; β₁² = 1/(4K) ≤ 1/(2K). (b) The cross terms may have any sign; |(ρ−1)(ρ̃−1)| and Cauchy–Schwarz give the factor (𝐄e^{2β²∫V})^{1/2} ≤ 2. Correct.

**Lemma 3.** (b) Cameron–Martin, ‖ρ−1‖² = e^{h²τ}−1 with τ = 1/h. (c) The formula for ρ was checked by hand and numerically (`code_audit_A/check_identities.py`, error 10^{−14}); T ≥ 16 gives τ ≤ T/4; rate τ^{−(d−2)/4} ≤ T^{−1/8}. (d) The windows, the lower bound r₂−r₁ ≥ T−2h−2ε₁ ≥ η/2, the three logarithms: with ε₁ = A₀(1+|q|)²h^{1/2} the term |v|²h is absorbed because (1+|v|)²h/ε₁ ≤ C_ηh^{1/2}/A₀; if ε₁ is not small the bound is trivial by (a). So the constants grow only like 1+|q|, also for steep bridges. (e) k = (y−y′)+(a′−a)θ′+a(θ′−θ) checked; ρ₁, ρ₂ independent. Correct.

**Lemma 4.** Every difference in (a)–(e), also Ẑ^+Ẑ^− (disjoint windows, product law), is an L²-integral of :e^{βW(h)}: against a finite signed measure that does not depend on β, so it equals P_ϑ of the same expression at β′ = β/ϑ; Nelson's inequality ‖P_ϑF‖_p ≤ ‖F‖₂ for ϑ²(p−1) ≤ 1. The product Z^+Z^− over overlapping windows is treated by Hölder's inequality in L^{2p}, which is where β√(2p−1) ≤ β₁ is needed. Correct.

**Lemma 5.** ue^u ≤ e^{2u}; Paley–Zygmund 1/8, Markov 1/16, so γ(𝒜) ≥ 1/16 > P(N > 2) = 0.0228; 14² > 192. The bound does not depend on β because 𝒪 ≤ 192β^{−2} and the shift costs β|k|𝒪^{1/2}. The passage to 𝓩_J by Fatou. Correct; sub-Gaussian lower tail, uniform over all laws of the three types.

**Lemma 6.** κ = ε/(4C₁), γ = c₁κ, pγ ≥ 2k > k: Kolmogorov's criterion on cubes of fixed side with a constant independent of the cube; Σ_Q(1+|Q|)^{−εp/2} < ∞ because εp/2 ≥ 2k. p₀ is a function of (k,C₁,c₁,ε) only, and it is fixed before β₀; p₀ is increasing in k, so one p₀ serves all fields. Correct.

**Proposition 7.** (a) The inverse field: exponents 1/(2p₀)+1/(4p₀)+1/(4p₀) = 1/p₀, so Lemma 4 is needed up to 4p₀: β₀ = β₁(8p₀)^{−1/2} is right. Positivity for *all* q: the two continuous versions have product 1 on a dense set. (c) |v₀−v| = |y−vt|/(t+T) ≤ C_ϖT^{−1/2} for |x| ≤ 2T^{3/2}, so (4.2) gives T^{−1/8}; increments of −x/T cost one more factor 1+|q|, C₁ = 2 suffices; loss (1+|q|)^{1/100} ≤ CT^{3/200}. (d), (e) for fixed parameters by Fubini and independence of disjoint time windows (L¹ convergence as S → −∞, uniformly in x), then for all parameters by dominated convergence with (a), (b). Correct.

**Proposition 8.** |v| ≤ T^{1/2}: the factor Z^+_{x,−T,v} cancels, errors T^{−19/200} against G_v ≥ cT^{−1/200}. |v| > T^{1/2}: |q| ≤ C(1+|v|)³ and the crude bound (a) is enough, because polynomial factors in |v| are harmless in Theorem D. Correct. So the Martin kernels converge for almost every ω, for all sequences (x,s) with x/s → v, not only in probability for each x.

## 3. The deterministic part (Theorem D)

*Step 1.* h_T checked by hand and numerically. *Step 2.* The only input about u is that u(0,t′) < ∞ for some t′ ∈ (max(t,t_*),t₀). The quotient k_T(v;y,t)/k_T(v;0,t′) is ≤ C(1+|v|)^{4m}exp(2|v||y|−¼(t′−t)|v|²) for large T; this gives tightness of ν_T and uniform integrability of k_T(·;y,t). No growth condition, no measurability in ω, no independence. This is why **anticipating** solutions are covered: for fixed ω there is nothing left that could anticipate. The limit ν is taken along one subsequence for all (y,t). *Step 3.* μ is locally finite because 𝒢_v(0,t_*) is continuous and positive in v; for fixed v the mass of 𝒢_v(x,−T)Z^{0,t_*}_{x,−T}dx concentrates at x = −vT+O(δT) by the polynomial bounds; dominated convergence in v. So all of ν_T converges and μ is unique. *Step 4.* Lower bound of u on a ray by the mass near v₀ ∈ supp μ; the condition is needed only along one sequence for each of the 2d directions, at one time. *Step 5.* Laplace's method with an arbitrary modulus ψ(r) = o(r): the exponent (2ε|b|+ε−δ²/8)T is negative if ε < δ²/(32(1+|b|)). All constants depend on ω and ψ, but the event does not: **one null set for all b, all solutions and all data.** All steps correct.

At β = 0 Theorem D is Widder's theorem; 𝒢_{b₁}+𝒢_{b₂} shows that (iv) needs its condition; u = 𝒢_{b(ω)} with a velocity b(ω) that depends on the whole noise is an anticipating solution; it is covered by (iii) and (iv).

## 4. Theorem 2, and why β₀ depends on σ

The coordinates (z,s,y,t,b) ∈ R^{3d+2}, x = y−b(t−s)+z, make the estimate (4.7) uniform in b, s, y, t, z at once; |(x,s,y,t)| ≤ C(1+|q̃|)², increments cost (1+|q̃|)^{9/4}, so C₁ = 3 suffices. The exponents were checked: (1−δ)(2−σ)−1 = (1−σ)(2+σ)/4 > 0, 1−2δ = (1+σ)/2 > σ, 3ε−δ/4 = −7δ/40. The shift from z to z′ = z+y moves only mass e^{−T^{1−2δ}/8}. So the theorem holds on one event for all b, s, A, ϖ and all f. Correct.

*Dependence on σ.* The data |x|^σ move the relevant velocity at time T = t−s by up to T^{−δ}, δ = (1−σ)/4; the L² error is then only T^{−δ/4}, and a union bound over polynomially many cells needs moments of order p ≈ C(d)/(1−σ), which hypercontractivity gives only for β ≲ p^{−1/2}. So β₀(d,φ,σ) ≈ c(1−σ)^{1/2}. This is a feature of the method. It is **not** shown that a dependence is necessary, and Remark (1) of Section 5 ("the answer is probably no") is not convincing: a rare cell with a large local partition function changes the *normalised* function 𝒢_v, but it changes 𝒢_v(y,t) and 𝒢_v(0,t) by almost the same factor, and only the quotient enters Theorem 2. (The author withdraws the remark in `constructor_A2.md`.) For the sheet: say that β₀ may depend on σ in this proof.

*Consistency with item (D) of the sheet.* (D) gives, for every 0 < β² < β²_{L²} and φ ≥ 0, a Ψ with ∇Ψ → 0 for which almost sure convergence as t → ∞ fails. There Ψ decreases its slope slower than every power; no Ψ with |Ψ| ≤ A(1+|x|)^σ, σ < 1, is of this kind. No contradiction with Theorem 2, and none with Theorem 1(v): in (v) the end time is fixed, so only one realisation of the noise near the end point is seen.

## 5. Novelty

Searches (21 December 2026): arXiv interface, 17 queries by topic (global/eternal/ancient solutions, one force one solution, weak disorder, Martin boundary and random environment, infinite-volume polymer and Gibbs measures, Busemann functions, synchronization, random Hamilton–Jacobi equation) and 13 by author (Khanin, Lygkonis, Zygouras, Junk, Lacoin, Rassoul-Agha, Janjigian, Bakhtin, Dunlap, Cosco, Nakashima, Mukherjee, Alberts), titles read; three web searches. Opened: the source; Bakhtin–Khanin (arXiv:1708.02134), Section 2 and Conjecture 1; Hurth–Khanin–Navarro Lameda (arXiv:2605.23222), Sections 1–2; H. Chen (arXiv:2602.16126v5), Section 1; L. Li (arXiv:2611.08355), all theorems; Junk (arXiv:2307.05097), introduction. Only title and abstract were read of Junk–Lacoin (arXiv:2611.02998), Lygkonis–Zygouras (arXiv:2005.12706) and the d = 1 papers.

- *Hurth–Khanin–Navarro Lameda 2026* (and the thesis of 2020): lattice, b = 0, small β, |ln f| ≤ c‖x‖^{1−ε}, convergence in probability; uniqueness for time-stationary solutions measurable with respect to the past. They quote the conjecture as "almost surely, for all b ∈ R^d". No continuous-space sequel was found.
- *Chen 2026*, Theorem 1.2: invariant **laws** with bounded second moments correspond to bounded harmonic functions (on R^d: constants). The paper formulates a "Martin representation" for the linear equation with unbounded harmonic functions as a conjecture; Theorem 1(iii) is a quenched statement of this type on R^d for small β. Worth a citation (F5).
- *Li 2026*: existence for every velocity in every dimension; uniqueness, almost sure pullback attraction and uniqueness of infinite-volume polymers only for d = 1.
- *Junk; Junk–Lacoin; Lygkonis–Zygouras; Cosco–Nakajima–Nakashima*: local limit theorems and fluctuations; nothing on global solutions. *Alberts–Janjigian–Rassoul-Agha–Seppäläinen; Janjigian–Rassoul-Agha–Seppäläinen; Bakhtin–Li; Bakhtin–Cator–Khanin*: d = 1 (order, strong disorder); there "all slopes at once" may have exceptional slopes (discontinuities of the Busemann process), which for small β in d ≥ 3 do not occur because v ↦ 𝒢_v is continuous. *Groathouse–Janjigian–Rassoul-Agha 2025*: existence of generalized Busemann functions in all dimensions, no uniqueness.
- *Rassoul-Agha–Sweeney 2026* (arXiv:2605.21366, "The Martin boundary of the Directed Landscape", abstract read): every eternal solution of the directed landscape is a max-plus combination of countably many Busemann functions. This is the analogue of Theorem 1(iii) for d = 1 at temperature zero, by different methods; it should be cited (F5).

**Verdict: Theorem 1(ii)–(v), Theorem 2 and Corollary 3 are new as far as we can tell.** The ingredients (factorization, hypercontractivity, concentration for the lower tail, Widder's representation) are known; the combination was suggested in one sentence of the previous audit (`targets/global-solutions-she/audit_hostile_A.md`, end of Section 5). Existence (i) is known for each fixed b.

## 6. What is settled; recommended status

| Reading of the conjecture (forcing as above, β ≤ β₀(d,φ)) | Status |
|---|---|
| existence, for all b, almost surely | proved (Theorem 1(i)) |
| uniqueness up to a constant, almost every fixed ω, all b at once, anticipating solutions included, sublinear correction at one time | proved (Theorem 1(iv)); all positive global solutions are mixtures (iii) |
| attraction, data at time −T, T → ∞, all sublinear Ψ, almost surely | proved (Theorem 1(v)) |
| attraction, t → ∞, all sublinear Ψ, in probability | proved, for φ of any sign: see the remark below |
| attraction, t → ∞, |Ψ| ≤ A(1+|x|)^σ, almost surely | proved for β ≤ β₀(d,φ,σ) (Theorem 2) |
| attraction, t → ∞, all sublinear Ψ, almost surely | false (item (D) of the sheet, φ ≥ 0) |

*Remark (added in this audit).* Convergence in probability as t → ∞ follows from Theorem 1(v) by stationarity: for fixed b and Ψ the pair (u(·,t)/u(0,t), 𝒢_b(·,t)/𝒢_b(0,t)) for data at time 0 has the same law as the pair (u_t(·,0)/u_t(0,0), 𝒢_b(·,0)/𝒢_b(0,0)) for the same data at time −t, because the law of W is invariant under time shifts and 𝒢_b(y,t)/𝒢_b(0,t) = e^{−b·y}Z^−_{y,t,b}/Z^−_{0,t,b}. So sup_{|y|≤ϖ}|ln[u(y,t)/u(0,t)]−ln[𝒢_b(y,t)/𝒢_b(0,t)]| → 0 in probability, for every b and every Borel Ψ = o(|x|), locally bounded. (The earlier proof needs φ ≥ 0.)

**Not covered:** forcing correlated in time, non-Gaussian forcing, Z^d, larger β.

**Decision.** The source does not specify the forcing. Its authors regard a proof for forcing that is white in time and independent in space (parabolic Anderson model) as "the proof of the uniqueness conjecture itself", and arXiv:2605.23222 says that the potential "is usually assumed to be white in time". So the headline "the conjecture is proved in full for small coupling and Gaussian forcing that is white in time" is justified. But as long as the restatement on the sheet says "Let ξ be a space-time stationary random potential", the word "solved" without this restriction would be an overstatement; for the companion problem N215, with the same restriction on the forcing, the index says "partial". I recommend: **index entry `partial` (as N215), with the headline above.** If the coordinator prefers `solved`, the restatement must first be specialised to this forcing, with one sentence saying that the source leaves the class of forcings open and that other forcings remain open; then N215 should be treated in the same way.

## 7. Fixes (all minor)

**F1** (Section 5, Remark (1), and "(d) … "). Delete the remark; its exponent is also wrong (for |Ψ| ~ |x|^σ the velocity at time t is of order t^{−(1−σ)/(2−σ)}, not t^{−(1−σ)/2}). Replace (d) by: "(d) whether in Theorem 2 one β works for all σ < 1; the dependence comes from the union bound."
**F2** (Section 5, last row of the table). "in probability: yes" holds here for φ of any sign, by the remark in Section 6 above; cite Theorem 1(v) and stationarity instead of the earlier target, which needs φ ≥ 0. The almost sure counterexample is proved for φ ≥ 0.
**F3** (Section 5, "So for small coupling and this class of forcing nothing of the question remains open."). Replace by: "So for this class of forcing and small coupling all readings of the question are answered; for almost sure attraction as t → ∞ the bound on β may depend on σ."
**F4** (Section 1, first line). After "PROVED" insert "for the following class of forcings"; the conjecture is stated in the source without a class of forcings.
**F5** (Section 6). Add to the row on Theorem 1(iii): "[Ch26, Section 1] formulates a Martin representation of the invariant measures of the linear equation as a conjecture (annealed form, general spaces); for d = 1 at temperature zero (directed landscape) eternal solutions are classified by Rassoul-Agha and Sweeney, arXiv:2605.21366."
**F6** (Section 8, LaTeX). The environment `theorem*` is not defined on the sheet; in item 4 write "β₀(d,φ,σ), which in this proof depends on σ". Say in the first line which forcings are covered. Use the text of Section 8 below.

## 8. Accepted wording

*Head of the sheet:* "verified (passed hostile audit and blind reconstruction) --- the conjecture is proved in full for small coupling when the forcing is Gaussian, white in time and mollified in space by a bounded kernel of compact support (d ≥ 3): on one event of probability one, for all velocities b at once and for every fixed realisation of the noise, there is exactly one global solution with average velocity b up to an additive constant, also among solutions that anticipate the noise; solutions started at time −T from b·x+Ψ, Ψ sublinear, converge to it almost surely as T → ∞; as t → ∞ they approach each other in probability, and almost surely if |Ψ(x)| ≤ A(1+|x|)^σ, σ < 1, and β is small depending on σ. Partial in two respects: other forcings (correlated in time, not Gaussian) are open, and for larger β in the L² region only the earlier results for a fixed b, in probability, are proved."

*Theorem for the sheet:*
Let d ≥ 3, φ bounded and measurable with compact support, of any sign, and Z^{y,t}_{x,s} the fundamental solution of ∂_tu = ½Δu+βuξ, ξ = φ∗W. A positive global solution for a fixed realisation ω is a function u > 0 on R^d×R, Borel in space, with u(y,t) = ∫u(x,s)Z^{y,t}_{x,s}(ω)dx for all s < t; nothing is assumed about its dependence on ω. There is β₀ = β₀(d,φ) > 0 such that for 0 ≤ β ≤ β₀ the following holds for all ω in one event of probability one.
 (1) For every v ∈ R^d there is a positive global solution 𝒢_v with −ln𝒢_v(x,t) = v·x−½|v|²t+O(ln(2+|x|+|t|)), and Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒢_v(y,t)/𝒢_v(0,0) as s → −∞, x/s → v.
 (2) Every positive global solution is ∫𝒢_vμ(dv) with exactly one measure μ. If −ln u(x,t₁) = b·x+o(|x|) at one time t₁, then u = c𝒢_b with a constant c > 0.
 (3) If u_T has the data e^{−b·x−Ψ(x)} at time −T, Ψ Borel, locally bounded, Ψ(x) = o(|x|), then u_T(y,t)/u_T(0,0) → 𝒢_b(y,t)/𝒢_b(0,0) locally uniformly as T → ∞, for all b and Ψ.
 (4) For every σ < 1 there is β₀(d,φ,σ) > 0 such that for 0 ≤ β ≤ β₀(d,φ,σ), almost surely, for all b, all Ψ with |Ψ(x)| ≤ A(1+|x|)^σ and the solution u with data e^{−b·x−Ψ} at time 0, ln[u(y,t)/u(0,t)]−ln[𝒢_b(y,t)/𝒢_b(0,t)] → 0 as t → ∞, locally uniformly in y.

*Not acceptable:* "solved" without the class of forcings; "in weak disorder" without "small coupling"; any statement about the lattice.

## 9. Tests

`code_audit_A/check_identities.py` (output in `check_identities_out.txt`): 2000 random tests of the ten explicit formulas used in Lemma 3(c)–(e), Proposition 7(e), Theorem D Steps 1, 3, 5 and Section 4.6; largest error 4·10^{−13}; exponents for four values of σ. `code_audit_A/lattice_ratio.py` (output in `lattice_ratio_out.txt`; illustration only: lattice polymer, d = 3, β = 0.3 and 0.6): the weighted standard deviation over |x| ≤ 1.5√T of ln[𝒵^{y,0}_{x,−T}/𝒵^{0,0}_{x,−T}] falls from 0.22 (T = 8) to 0.05 (T = 128) for β = 0.3 and from 0.44 to 0.12 for β = 0.6, while that of ln𝒵^{0,0}_{x,−T} stays at 0.37, respectively 0.75; for start points with velocity 0.25 the quotient tends to a different constant. This is Proposition 8.
