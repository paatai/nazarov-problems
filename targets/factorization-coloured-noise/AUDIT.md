Curated by Paata Ivanisvili

# AUDIT — target `factorization-coloured-noise` (N215: factorization formula for Brownian polymers in random fields that are correlated in time; 22 December 2026, PT)

## Files
| file | md5 |
|---|---|
| `constructor_A.md`, audited version (finished 02:43 PT) | 8544290422190f2e8ba70050a2686d4d |
| `constructor_A.md`, with the section "Errata after the audit" | eaac0ce51b9a8615466fec991429bdb4 |
| `constructor_A2.md` (class M; no errata) | 344fc597c47ae6d9879806c65708d341 |
| `audit_hostile_A.md` | 696bfacb4f966343679d174a8c216f0d |
| `blind_statements_A.md`, `blind_statements_A2.md` | 62bfb34f7af1792761f39791c6a79f1c, 9b86799f512cc776d5d28a3e72e98f8d |
| `blind_reconstruction_A.md` | 1406e9579c168961640f010c529cf1e8 |
| `../polymer-uniqueness-weak-disorder/remark_L1_failure.md`, `second_check_remark_L1.md` there | 03fd53f126d9137d914575757110327c, a3d31a373458786ee460216ebdb57e97 |

`code_A/`, `code_audit_A/`, `code_blind_A/` are evidence only.

## Claims
d ≥ 3, small β, ξ stationary in space-time, Z^{y,t}_{x,s} = p_{t−s}(y−x)·E(bridge) exp(β∫ξ(r,B_r)dr). Classes: **F** finite range of dependence in time, exponential moment, decorrelation in space faster than |x|^{−2}; **G** Gaussian, covariance ≤ C e^{−c|t|}(1+|x|)^{−q}, q > 2; **M** functionals of a space-time noise with exponential approximation in time and approximation of order q > 2 in space.
- **(A)** local limit theorem for ⟨Z^{y,t}_{x,s}⟩, with a drift m and a renormalized diffusion matrix Σ; m = 0 under x → −x or t → −t.
- **(B)** L² limits of the exponentially tilted point-to-line functions, with a rate.
- **(C)** Z/⟨Z⟩ = (product of the two tilted limits) + error, L¹ error ≤ C(t−s)^{−ϑ₀}, for all velocities near m.
- **(D)** the formula of the source with ⟨Z⟩ in place of p: ⟨|δ|⟩ ≤ C(t−s)^{−ϑ(σ)} for |y−x−m(t−s)| ≤ (t−s)^σ, every σ < 1; error → 0 for |y−x−m(t−s)| = o(t−s).
- **(E)** no Gaussian kernel can replace ⟨Z⟩ beyond |y−x| = (t−s)^{3/4}. **(F)** sufficient conditions for the decorrelation hypothesis. **(X)** examples for class M.

## Checks
- **Hostile audit A** (bc-6680529d; 02:52–03:24 PT): (A)–(F) VALID; `constructor_A2.md` (Theorem M, examples) VALID. No gap. Five minor fixes. Section 11 (03:44 PT) was added after the comparison with the blind reconstruction. Own exact tests of the expansion identities for the three classes, and an exact computation for a lattice model in d = 3 with noise correlated in time.
- **Blind reconstruction A, level 1** (statements only; bc-68ab8397; proofs complete at 03:16 PT, final version 03:39 PT): (A)–(F), (M), (X) VALID with complete own proofs, no correction of a statement. The route is similar (cluster expansion in time blocks, renewal equation, second moments), with other clusters, a pointwise bound for the tilted kernels and windows of length (t−s)/3.
- **Better exponents.** With γ = (min{q,d}−2)/2 (any smaller γ if q ≤ d), the blind reconstruction proves (C) with the exponent min{γ,1}/2 and (D) in the form ⟨|δ|⟩ ≤ C((t−s)^{−1/2}+|v−m|)^{min{γ,1}}, v = (y−x)/(t−s), γ ≠ 1; the constructor has min{γ/(2+2γ), 1/4} and |v−m|^{γ/(1+γ)}. The auditor checked these proofs line by line (Section 11 of the audit) and wrote the steps in the constructor's notation (E6 of the errata). So the better exponents have an author and a second reader; the sheet uses them.

## Fixes
F1 (a factor N in two estimates that are exponentially small), F2 (Gaussian kernels whose matrix depends on t−s), F3 (all statements are for fixed end points; positivity of the limits is not claimed), F4 (references), F5 (the heat kernel itself cannot be used; m ≠ 0 in general): written out as E1–E5 in "Errata after the audit" of `constructor_A.md`, used on the sheet.

## Known and new
*Known:* for lattice polymers in discrete time with an environment that is Markov in time, d ≥ 3 and small randomness, an almost sure central limit theorem (Boldrighini–Minlos–Pellegrinotti 2002; only the abstract was read); for Gaussian fields of finite range in space and time and small β, the L² limit of the untilted point-to-line function with the rate T^{−(d−2)/4} (Dunlap, Gu, Ryzhik, Zeitouni 2021, Theorem 1.1); the path measure with the mean weight and its central limit theorem (Betz–Spohn 2005; Gu–Ryzhik–Zeitouni 2018; Mukherjee 2022); annealed renewal structure and second moments of two paths for stretched polymers (Ioffe–Velenik 2012); the scheme for the point-to-point function (Sinai 1995, Vargas 2006). Hurth, Khanin and Navarro Lameda (arXiv:2605.23222, remark 3 after Theorem 3) say, without proof, that whiteness in time is a technical condition.
*New as far as we can tell:* (A), (C), (D), and (B) in this generality. Searches of 22 December 2026: `audit_hostile_A.md`, Section 8, and the literature section of `blind_reconstruction_A.md`; nothing on point-to-point functions for noise correlated in time, also not from December 2026.

## Is N215 solved? Decision: yes (progress full, result solved), for small β and with the hypotheses named

*What the source prints* (HKNN 2023, Section 1, remark 2): "We believe that a similar factorization formula can be proved in the fully continuous case. For this, one would need to assume that the correlations of the disorder field {ξ(x,t)} are decaying sufficiently fast." This is an existence statement: under some assumption of fast decay a formula like Theorem 2.3 of the source holds. The assumption is left open. "Similar" means: L¹ error with a polynomial rate, uniformly for |x−y| < (t−s)^σ, every σ < 1, in the regime of Theorem 2.3, which is α_dλ < 1, the L² region of the lattice model.

| natural reading | answer | where |
|---|---|---|
| finite range of dependence in space and time, any law with an exponential moment, small β | yes | class F (Lemma 1(a)) |
| Gaussian field, exponential decay in time, decay faster than \|x\|^{−2} in space, small β | yes | class G |
| field that is not Gaussian, infinite range, exponential decay in time, small β | yes for functionals of a noise (moving averages, Lipschitz functions of them) | class M |
| noise white in time (the continuous setting of Kifer), in the whole region of the source (L²) | yes | `targets/continuous-factorization` |
| Poisson points, L² region | yes | `targets/polymer-factorization-poisson` |
| the whole weak-disorder phase | the L¹ form is false strictly between the L² threshold and β_c, for the Gaussian noise and for the lattice model of the source; true with finite time windows and in probability (β < β_c, Gaussian noise) | `targets/polymer-uniqueness-weak-disorder` |

*Objections of a strict referee, and why they do not change the decision.*
1. "Fields that are not Gaussian and have an infinite range are covered only if they are functionals of a noise." True. But two-point correlations of a field that is not Gaussian do not control exponential functionals, so some structural assumption is unavoidable, and the source leaves it open. In the strongest sense of "sufficiently fast", a finite range of dependence, there is no restriction on the law except an exponential moment. An abstract mixing condition is an extension; the sheet names it as open.
2. "For fields correlated in time β is only small, not in the whole L² region." True, and named as open. The source introduces its condition by "Let β be so small that α_dλ < 1", and its two successors are for "β sufficiently small"; the first one (arXiv:2605.09377, after Theorem 2.4) states the whole L² region for its semi-discrete model only as a conjecture. So a factorization theorem for small β is what these authors themselves count as the formula.
3. "The formula has ⟨Z⟩ and not the heat kernel, and the range is centred at m(t−s)." Both changes are necessary (counterexample and example in remarks (i), (ii) of the sheet). They are part of the answer.
4. "β = β_c and β = β_{L²} are missing." The source has the strict inequality α_dλ < 1; at β_c the L¹ form is not to be expected.
5. "Slow decay in time is missing." It is excluded by "sufficiently fast". The sheet does not claim that exponential decay is necessary.

So every natural reading of the printed sentence has an answer, and what is open goes beyond it. Whoever wants to reserve the word "solved" for the whole L² region also for fields correlated in time can change the word to "partial"; every other sentence of the sheet stays correct.

## Remark on L¹ outside the L² region
`remark_L1_failure.md` (02:50 PT; second reading by bc-dc66cac4, `second_check_remark_L1.md`, verdict VALID, 03:21 PT) is on the sheet with its proof. The recorder read the proof as a third reader (conditional independence of the two limits, the formula with the kernel of e^{t(Δ+γR)}, positivity of the top of the spectrum) and the paragraph on the lattice model of the source, which had one check only (conditional expectations; each point-to-line function is at least the point-to-point function; renewal argument for y = x and even t−s): both correct. That the interval between the two thresholds is not empty for the present Gaussian model is not claimed (Proposition S of the second check has had one check only); on ℤ^d it is known.

## Open
For fields correlated in time: all β in the L² region; larger β in weak disorder with factors on finite windows; fields that are not Gaussian and satisfy only a mixing condition in time; decay in time like a power; positivity of the limits; optimal exponents. For Gaussian noise white in time: β = β_{L²} (L¹, infinite limits) and β = β_c. Model (P) outside the L² region.

## Verdict
**VERIFIED** (both checks positive for `constructor_A.md` and `constructor_A2.md`). Recorded on the sheet N215 on 22 December 2026, 03:44 PT: progress full, result solved; literature status unchanged (PARTIALLY SOLVED).

**Sentences elsewhere that are now outdated** (not changed): `paper/continuous-factorization/main.tex`, abstract (line 39, last sentence), line 80, and Section "Open problems", Problem "Fields correlated in time" (line 401), which asks exactly for class G and is now answered (yes, with the range centred at m(t−s) if the covariance is not even in x). `paper/global-solutions-weak-disorder/main.tex`, line 167, and the sheet N214 stay correct (they concern uniqueness of global solutions); (D) may be a tool for that problem.
