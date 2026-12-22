# Openness check E2 — approximation theory / Fourier analysis candidates

- Checked on 2026-12-06 by the openness-check subagent E2. All searches below are dated 2026-12-06. Hit counts are the totals reported by each API: OpenAlex `cites:` counts, arXiv `totalResults`, zbMATH `nr_total_results`. For WebSearch, the count is the number of results returned.
- Tools: OpenAlex API (citing works, title search, full-text search); arXiv API (search and e-print sources, grepped); zbMATH Open API; WebSearch/WebFetch, which also covered MathOverflow and erdosproblems.com.
- WebSearch strings marked "(paraphrased)" come from an earlier part of this session; their exact wording was not preserved.
- Status counts:
  - SOLVED: 1 (P048-Q2).
  - PARTIALLY SOLVED: 4 (P062-Q1, P065-Q1, P129-Q1, P138-Q1).
  - STILL OPEN: 6 (P038-Q2, P045-Q1, P057-Q1, P057-Q2, P065-Q2, P113-Q1).
  - UNCLEAR: 4 (P028-Q1 and P038-Q1 because they are vague; P048-Q1 and P062-Q2 because full solutions are claimed in unrefereed 2026 work).
- 2026-12-22: P048-Q1 and P062-Q2 are now SOLVED (preprint), each after two complete independent readings of the proof, and P028-Q1 is PARTIALLY SOLVED; see the last lines of each block. The counts above are those of the check of 2026-12-06.

---

### P028-Q1: Jacobi counterpart of Simon's higher-order Szegő conjecture via ⟨A(J₀)dj, dj⟩
- Statement: For two-sided Jacobi matrices J = J₀ + dJ (J₀ = S + S*) and a nonnegative polynomial A, characterize the finiteness of the generalized (NPVY / Killip–Simon type) sum-rule functional by the quadratic condition ⟨A(J₀)dj, dj⟩ < ∞ together with suitable ℓ^p conditions on dj. This would be a Jacobi analogue of Simon's conjecture for OPUC.
- Status: PARTIALLY SOLVED, since 2026-12-21; see the last lines of this block. Earlier: UNCLEAR (the question is vague, and the OPUC conjecture it imitates is false in general; no Jacobi-matrix characterization of this quadratic-form type had been found).
- Evidence:
  - Simon's OPUC conjecture was disproved by M. Lukic, "On a conjecture for higher-order Szegő theorems", Constr. Approx. 38 (2013), arXiv:1210.6953. The counterexample has critical points {0, π} with multiplicities (2, 1) and α_n = (1+(−1)^n)/(3(n+1)^{1/4}). Lukic replaced it with a decomposition conjecture.
  - Lukic 2013, verbatim: "Necessary and sufficient conditions … have been proved by Denisov–Kupin, following work of Nazarov–Peherstorfer–Volberg–Yuditskii for Jacobi matrices. However, these conditions are in a more complicated form which hasn't been successfully related to conditions such as those discussed here. For Jacobi matrices, analogs of the cases Σm_k=1,2 have been proved by Laptev–Naboko–Safronov and Kupin."
  - Partial results on Lukic's conjecture, all for OPUC only:
    - Lukic, Constr. Approx. 44 (2016), arXiv:1310.6712, single critical point: if (S−1)α ∈ ℓ², then ∫(1−cos θ)^m log w > −∞ ⇔ α ∈ ℓ^{2m+2}.
    - Breuer–Simon–Zeitouni, Duke Math. J. 167 (2018) 2857–2902, arXiv:1703.00653: half of the (2,1) case under a-priori assumptions, via large-deviation sum rules. They add: "we believe our sum rules are the same as those of Denisov–Kupin obtained using the method of Nazarov et al."
    - J. Yan, Constr. Approx. (2018), arXiv:1706.07925: one direction of Lukic's conjecture for a single critical point of any order.
    - Z. Du, arXiv:2312.01323 (2023).
    - D. Piao, arXiv:2604.23032 and arXiv:2605.06722 (2026, unrefereed): the necessity direction for one critical point, all m.
  - Jacobi side:
    - Laptev–Naboko–Safronov (CMP 2003) and Kupin (C. R. Acad. Sci. Paris 2003; J. Funct. Anal. 2005) give sufficient conditions, e.g. a−1, b ∈ ℓ^{m+1} with ∂a, ∂b ∈ ℓ², for weights of the type (4−x²)^{m−1/2}.
    - Gamboa–Nagel–Rouault, J. Funct. Anal. 2021, arXiv:2004.13566, re-derive sum rules by large deviations.
    - Neither gives a ⟨A(J₀)dj, dj⟩ characterization.
- Most recent confirmation of openness: Piao, arXiv:2605.06722 (2026), works only in the OPUC setting and calls the Jacobi works (NPVY, Kupin, Laptev–Naboko–Safronov) "an important parallel perspective". No paper relates the NPVY / Denisov–Kupin conditions to a quadratic form, as the Lukic 2013 quote above says.
- Best known results now:
  - OPUC: Lukic's conjecture is known for one critical point. Sufficiency is due to Lukic 2016 and Yan 2018 (under hypotheses); necessity is claimed by Piao 2026 (preprint). The (2,1) case is half-known (Breuer–Simon–Zeitouni).
  - Jacobi: only the analogues of Σm_k = 1, 2 (Killip–Simon, Laptev–Naboko–Safronov, Kupin), plus the implicit NPVY / Denisov–Kupin criteria.
- Searches done:
  - OpenAlex citing works: W2126009529 (NPVY IMRN 2005), 21; W2063068296 (Laptev–Naboko–Safronov), 44; W2035127178 (Kupin JFA 2005), 18; W1832313199 (Kupin 2003), 23.
  - OpenAlex title searches (noise only): "On new relations between spectral properties of Jacobi matrices and their coefficients" (10692); "Spectral properties of Jacobi matrices and sum rules of special form" (8225); "Szego's theorem and its descendants…" (50).
  - arXiv: `all:"higher order Szego"` (4); `all:"higher-order Szego"` (4); `all:"sum rules" AND all:Jacobi AND all:"higher order"` (0); `abs:"sum rule" AND abs:Jacobi` (16).
  - WebSearch ×2 (paraphrased: "Simon higher order Szegő conjecture Jacobi matrices quadratic form sum rules"; "Lukic conjecture higher-order Szegő theorems resolved").
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=there is no well-defined target, because the OPUC model statement is false and a correct Jacobi version would need a Lukic-type decomposition at the band edges ±2; suggested angle=first formulate the Jacobi analogue of Lukic's decomposition conjecture for a single band edge (A = (2−x)^m-type), then test it with the Breuer–Simon–Zeitouni large-deviation sum rules.
- Update 2026-12-22 (literature status PARTIALLY SOLVED since 2026-12-21: A = U_l², Theorem 6.4 of the source; A = (4−x²)², S. Kupin, Proc. Amer. Math. Soc. 132 (2004), Theorem 0.1). Results of this project, partial (sheet N149; `targets/jacobi-simon-counterpart/AUDIT.md`, `targets/jacobi-simon-counterpart-2/AUDIT.md`): if all zeros of A in [−2,2] are double, Λ_A(J) < ∞ ⇔ (r2) and dj ∈ ℓ⁴; for an interior zero of multiplicity ≥ 4 (one exceptional configuration apart) no condition "(r2) and dj ∈ ℓ^r" is a characterization; if the first differences of p_n, q_n are in ℓ², Λ_A(J) < ∞ ⇔ 2(p_n−1)±q_n ∈ ℓ^{μ(±2)+2}, μ the multiplicity; for bounded variation modulo a period an exact condition through the gaps of the local periodic matrices. Added to the references: Kupin, J. Funct. Anal. 227 (2005), Theorem 3 and Corollary 4 (sufficiency for A = (4−x²)^{2k} and differences in ℓ²; by Section 6.2 necessary and sufficient conditions were not known); Z. Du, arXiv:2312.01323, Theorem 4.19 (circle, multiplicities (2,1), equivalence if α ∈ ℓ⁶ and (S²−1)α ∈ ℓ³). A search on 2026-12-22 (arXiv, web, works citing the source, Kupin 2005, Lukic 2016 and Breuer–Simon–Zeitouni) found nothing new on the Jacobi side. Open: general J when A has a zero of multiplicity ≥ 4 in [−2,2].
- Update 2026-12-22, 02:17 PT (literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 8 and 9; `targets/jacobi-simon-counterpart-2/AUDIT.md`): if 0 is the only zero of A in [−2,2] and has multiplicity 4, then for all J in the class Λ_A(J) < ∞ ⇔ p_n−1, q_n ∈ ℓ⁶, q_{n−1}+2q_n+q_{n+1} ∈ ℓ², p_n+2p_{n+1}+p_{n+2}−4+½q_n² ∈ ℓ²; on the circle, for the critical points 0, π with multiplicities 2, 1 and complex Verblunsky coefficients, Lukic's conditions are necessary and sufficient (sufficiency for real coefficients: Breuer–Simon–Zeitouni 2018, Theorem 9.1). Not found in the literature (third search of the day). Open: general J for all other A with a zero of multiplicity ≥ 4 in [−2,2].
- Update 2026-12-22, 05:56 PT (literature status unchanged, PARTIALLY SOLVED). New results of this project (sheet N149, Theorems 10 and 11; `targets/jacobi-simon-counterpart-3/AUDIT.md`): the analogue of Lukic's modified conjecture for matrices with spectrum [−2,2] is false in both directions, for example for A = (x−√2)⁶ and for A = (2−x)²(x−1)⁴; so on the circle Lukic's condition is not necessary either, also for real coefficients (that it is not sufficient: J. Yan, arXiv:2607.26419, July 2026, unrefereed, multiplicities (3,3); Lukic himself had doubted the conjecture). If the zeros of A in (−2,2) have multiplicity ≤ 6 and those at ±2 multiplicity ≤ 2, then for Verblunsky coefficients of bounded variation modulo a period the exact condition is Lukic's decomposition with one explicit cubic term added. Not found in the literature (three searches on this day). Open: general J for all other A with a zero of multiplicity ≥ 4 in [−2,2].

### P038-Q1: Common approach to BM1 (positive majorants) and BM2 (majorants vanishing on Λ)
- Statement: Find a single method, ideally the real-variable Hilbert-transform method of Havin–Mashreghi–Nazarov, that proves both:
  - BM1: admissibility of ω with log(1/ω) ∈ L¹(dP) and Lipschitz log(1/ω);
  - the hard half of BM2: for r > BM(Λ) there is a nonzero ψ ∈ PW_{2πr} vanishing on Λ.

  The method should not pass through the multiplier theorem.
- Status: UNCLEAR. The question is vague and programmatic, as the instructions require for this status. In substance it has not been achieved: every known proof of BM2 still goes through BM1 or the multiplier theorem.
- Evidence:
  - Makarov–Poltoratski, "Beurling–Malliavin theory for Toeplitz kernels", Invent. Math. 180 (2010), arXiv:math/0702497, reformulate BM2 through Toeplitz kernels and meromorphic inner functions. They say BM1 is "(so far) a necessary step in the proof of BM2".
  - Related work that does not address Q1:
    - Vasilyev, Anal. PDE 17 (2024) 3355–3369, arXiv:2203.16674: a real-variable BM majorant theorem for log(1/ω) ∈ L¹(dP) ∩ V_β.
    - Vasilyev, Math. Ann. 391 (2025), arXiv:2306.12397: a multidimensional (radial) BM theorem.
    - Bergman, arXiv:2512.07271 (radial BM multiplier theorem via a lifting trick) and arXiv:2509.21229 (inner approximations of doubling weights, with applications to BM theory in Toeplitz kernels).
    - L. Wei, arXiv:2611.35593: characterization of weights admitting radial BM multipliers in ℝ^d.
- Most recent confirmation of openness:
  - A. Poltoratski, arXiv:2608.28801 (2026 lecture notes): "The non-triviality half of the theory passes through a generalization of the famous Beurling-Malliavin multiplier theorem."
  - Limani, arXiv:2604.24900 (2026 lecture notes): the BM2 proof "hinges on the BM-Multiplier Theorem".
- Best known results now:
  - BM1 has many proofs: Beurling–Malliavin, Redheffer, de Branges, Kargaev, Koosis, Havin–Mashreghi–Nazarov (real-variable), Makarov–Poltoratski.
  - Every BM2 proof (Beurling–Malliavin, Redheffer, Koosis, de Branges, Makarov–Poltoratski) uses BM1 or the multiplier theorem.
- Searches done:
  - OpenAlex title search "Beurling-Malliavin multiplier theorem: the seventh proof" (46); the paper is W1608799198 (DOI 10.1090/S1061-0022-06-00926-5).
  - OpenAlex citing works of W1608799198: 43, all scanned.
  - arXiv `all:Beurling AND all:Malliavin`: 27.
  - OpenAlex full text "Beurling-Malliavin": 237.
  - WebSearch ×1 (paraphrased: "new proof second Beurling-Malliavin theorem without multiplier theorem").
- Attack assessment: precision=vague; tractability in a 2-day intense effort=low; key difficulty=the hard half of BM2 needs a multiplier that kills a Cartwright-class function on Λ, which is exactly what BM1 supplies; suggested angle=run the Havin–Mashreghi–Nazarov "pits and hills" construction directly on majorants of the form min(1, dist(x, Λ))·(smoothing), with the logarithmic integral controlled by the BM density.
- 2026-12-22: **SOLVED by this project (verified: hostile audit and blind reconstruction; sheet N150, `targets/beurling-malliavin-common-method/AUDIT.md`; second proof, printed on the sheet: `targets/bm-common-approach/AUDIT.md`).** One formula, u(x) = ∫ k((x−t)/L(t)) (Σ_{λ∈Λ} δ_λ + dt) with an explicit kernel k and a scale function L, and a one-sided test in the pattern of Mashreghi–Nazarov–Havin give, for Ω ≥ 0 Lipschitz with finite logarithmic integral and σ > D*(Λ) (= 2BM(Λ)), a nonzero f ∈ L² with spectrum in [0, σ], f|_Λ = 0 and |f| ≤ e^{−Ω}. Λ = ∅ is BM1, Ω = 0 the hard half of BM2; neither BM1 nor the multiplier theorem is used. Also: finite energy with prescribed zeros, and a criterion for full admissibility of smoothed majorants by heavy dyadic intervals. The question asks for a method, so "solved" is a judgement. The literature status stays UNCLEAR: in print every proof of BM2 that we found uses BM1 or the multiplier theorem. Added to the evidence: R. M. Redheffer, Adv. Math. 24 (1977), 1–62 (after Theorem 78, which follows from BM2 and implies it: "doubtful that an elementary proof of Theorem 78 will be found"); B. N. Khabibullin, monograph (Russian), Ufa, 2011, pp. 40–41 (all known proofs of BM2 use the multiplier theorem; Redheffer had posed the problem of a direct elementary proof); dual criteria for zero sets by Khabibullin and coauthors (arXiv:1104.2683; St. Petersburg Math. J. 26 (2015), 319–340; arXiv:2012.12660); P. Koosis, Ann. Sci. École Norm. Sup. 16 (1983), 375–407 (criterion for even positive majorants) and Ann. Inst. Fourier 44 (1994), 729–766 (scale of variable width for BM1).

### P038-Q2: Real-variable proof of the Beurling–Malliavin "energy" theorem
- Statement: Using the real-variable (Hilbert-transform) method of Havin–Mashreghi–Nazarov, prove the Beurling–Malliavin theorem in the form stated in P038 (§3.4, p. 730): if Ω = |log ω| ∈ L¹(dP) and the Dirichlet-type energy E(Ω/x) < ∞, then for every p ∈ [1, ∞) the space L^p_ω contains a nonzero function with spectrum of arbitrarily small width, and (p = ∞) for every ε > 0 the regularized majorant ω_ε(x) = |Ext ω|(x + iε) is fully admissible (ω itself if Ω ∈ Lip₁(ℝ)).
- Status: STILL OPEN.
- Evidence:
  - No elementary or real-variable proof of the energy theorem has been found in the literature (for the solution of this project see the last line of this block).
  - The real-variable method has been extended only from Lipschitz Ω to the classes V_β: I. Vasilyev, "A generalization of the Beurling–Malliavin majorant theorem", Anal. PDE 17 (2024) 3355–3369, arXiv:2203.16674. Theorem 1.1 covers Ω ∈ L¹(dP) ∩ V_β, meaning Ω is β-Hölder on each dyadic block J_j with constants κ_j satisfying Σ_j 2^{−|j|} κ_j^{1/(1−β)} < ∞. This class does not contain general finite-energy Ω.
  - The Belov–Havin survey, arXiv:1309.7130, gives no elementary proof.
- Most recent confirmation of openness: Limani, arXiv:2604.24900 (April 2026), on BM1 under the energy condition: "The proof is, again, long, and we refer the reader to [Koosis] and [Havin–…] for details."
- Best known results now:
  - The energy theorem is known only by the original energy and potential-theoretic proofs (Beurling–Malliavin; Koosis, *The Logarithmic Integral II*; Havin–Jöricke).
  - The real-variable method covers Lipschitz Ω (Havin–Mashreghi–Nazarov 2005) and V_β (Vasilyev 2024).
- Searches done:
  - OpenAlex citing works of W1608799198: 43, scanned.
  - OpenAlex full text: "energy theorem of Beurling and Malliavin" (0); "elementary proof of the Beurling-Malliavin" (0); "Beurling-Malliavin" (237).
  - arXiv `all:Beurling AND all:Malliavin`: 27.
  - WebSearch ×1 (paraphrased: "elementary proof Beurling Malliavin theorem energy condition Dirichlet integral").
- Attack assessment: precision=semi (the theorem is precise, but "elementary method" is informal); tractability in a 2-day intense effort=low–medium; key difficulty=finite energy gives only L²-type control of the oscillation of Ω, while the "pits" construction needs pointwise Hölder or Lipschitz control; suggested angle=split a finite-energy Ω into a V_β part plus a part of small energy, and handle the second part by an L² Hilbert-transform estimate (a Besov-type extension of Vasilyev's argument).
- 2026-12-22: **SOLVED by this project (verified: hostile audit and blind reconstruction; sheet N151, `targets/beurling-malliavin-real-variable/AUDIT.md`).** The energy theorem has a proof in the pattern of Mashreghi–Nazarov–Havin with real-variable means only: an explicit majorant Ω₁ with (hΩ₁)′ ≥ −η (bounded from below only), a test that needs no upper bound, and their formula for f. It gives 1 ≤ p < ∞ and full admissibility of every ω_ε. The literature status is unchanged (no such proof found elsewhere). To be added to the references: one-sided majorants in potential-theoretic form, P. Koosis, Ann. Inst. Fourier 33 (1983), 67–107, §2 (Lemma 5) and §5; N. Makarov, A. Poltoratski, Invent. Math. 180 (2010), 443–480, §5.1–5.2.

### P045-Q1: Does the set of respectable matrix functions have nonempty interior in L^p?
- Statement: Fix 2 < p < ∞, 1/p + 1/q = 1/2 and m, n ≥ 2. Call Φ ∈ L^p(𝕄_{m,n}) respectable if ‖H_Φ‖_{H^q→H²_−} = dist_{L^p}(Φ, H^p). Does the closed set of respectable functions have nonempty interior; in particular, is diag(z̄, 0) an interior point?
- Status: STILL OPEN.
- Evidence:
  - There is no follow-up work. Baratchart–Nazarov–Peller, J. Approx. Theory 158 (2009) 242–278 (arXiv:0805.4366), has 7 OpenAlex citing works.
  - The relevant ones, read in full: arXiv:2004.06415 (Trans. London Math. Soc. 2021) only restates the respectable/weird definitions; arXiv:1301.7209 and arXiv:0810.3425 do not touch the interior question.
- Most recent confirmation of openness: no paper after 2009 returns to the question. The latest citing work (arXiv:2004.06415, 2021) recalls the definitions without addressing it.
- Best known results now: all from Baratchart–Nazarov–Peller.
  - The respectable set is closed, and the weird set is open and nonempty. The explicit 2×2 weird example is U = z̄Q⁻¹A, built from a trace-one B for which no constant rank-one self-adjoint C has tr(BC) = 1.
  - Theorem 4.4: Φ is respectable ⇔ there is a dual extremal function of rank one.
  - diag(z̄, 0) is interior to the respectable set relative to the p-badly-approximable functions.
- Searches done:
  - OpenAlex: DOI 10.1016/j.jat.2008.08.009 gives W2082204263; citing works: 7.
  - OpenAlex title search "Analytic approximation of matrix functions in L^p" (804206, noise).
  - arXiv: `all:respectable AND all:matrix AND all:approximation` (1654, top hits irrelevant); `all:"badly approximable" AND all:matrix` (28, Diophantine or older).
  - zbMATH "respectable matrix functions": 2 (the paper and one unrelated item).
  - WebSearch ×1 (paraphrased: "respectable weird matrix functions Hankel operator L^p analytic approximation"): only the paper.
  - MathOverflow via WebSearch: nothing.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=an L^p-small perturbation can be large on a small arc, so a rank-one dual extremal function need not persist; suggested angle=either prove rank-one stability of dual extremal functions near diag(z̄, 0) by perturbing the maximizing vector of H_Φ, or glue a rescaled §5 weird block onto a small arc to produce weird functions L^p-close to diag(z̄, 0) (which would give empty interior).

### P048-Q1: Erdős–Herzog–Piranian lemniscate conjecture
- Statement: For every n ≥ 1 and every monic polynomial p of degree n, is length{|p| = 1} ≤ length{|zⁿ − 1| = 1} = 2^{1/n}B(1/2, 1/(2n)) = 2n + 4 log 2 + O(1/n)?
- Status: SOLVED (preprint), positive answer in every degree, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (a solution in every degree was claimed in unrefereed 2026 work; rigorously, the conjecture was settled for all sufficiently large n (Tao) and for n ≤ 2; n = 3 was covered by a preprint).
- Evidence:
  - T. Tao, "The maximal length of the Erdős–Herzog–Piranian lemniscate in high degree", arXiv:2512.12455 (v1 13 Dec 2025, v2 22 Dec 2025; cited as "J. Anal. Math. (to appear)" in arXiv:2611.12830, ref. [Tao25]; no journal version found on Crossref/zbMATH, 2026-12-07). Theorem 1.1(iv): for all sufficiently large n, ℓ(∂E₁(p)) ≤ ℓ(∂E₁(p₀)), with equality iff p = (z−z₀)ⁿ − e^{iθ}.
  - Tao's remark: "All implied constants in our arguments are effectively computable… reduces to checking the conjecture for an explicitly bounded number of n, although we have made no attempt to optimize this bound."
  - n = 2: C. Wang, Acta Math. Sci. Ser. A (Chin. Ed.) 18 (1998), 297–301; Eremenko–Hayman, Michigan Math. J. 46 (1999).
  - n = 3: B. E. Dahlke, "The cubic Erdős–Herzog–Piranian lemniscate inequality", Zenodo 2026, doi:10.5281/zenodo.20318611 (preprint).
  - All n: Teng Zhang, "A proof of the Erdős–Herzog–Piranian lemniscate conjecture", arXiv:2611.12830 (9 Nov 2026, 63 pp., unrefereed). Theorem 1.3: the conjecture holds in every degree, with equality iff p = (z−z₀)ⁿ − e^{iθ}.
    - Method: Möbius variations of critical values plus inverse-branch estimates.
    - Uniform estimates for n ≥ 256; rigorous rational/interval computer arithmetic for 4 ≤ n ≤ 255 (code: a public code repository zhangteng2000/ehp-lemniscate-verification-20261108); n = 3 via Dahlke.
- Most recent confirmation of openness (check of 2026-12-06, superseded by the last line of this block): the claim is not yet accepted.
  - erdosproblems.com/114 (fetched 2026-12-06) still credits only Tao's large-n theorem and lists "Proof claims (1)".
  - isitsolved.com audit iis:2612.00763 (an unreviewed audit by an AI agent with S. Keerthan) reports a Lean 4 formalization at commit f40d41fa with 0 `sorry`. The curator PR teorth/erdosproblems#562 is still open.
  - postcutoff.com (15 Nov 2026) records no expert reaction.
- Best known results now:
  - Rigorous: n ≥ n₀ (Tao; n₀ is effective but not computed), and n ≤ 2. In all degrees, ℓ ≤ 2n + 4 log 2 + o(1) (Tao).
  - Every n (Zhang + Dahlke): claimed at the check of 2026-12-06; the proof was checked twice since, see the last line of this block.
- Searches done:
  - arXiv `all:lemniscate AND all:Piranian`: 8.
  - OpenAlex title search "Erdős–Herzog–Piranian lemniscate": 34.
  - OpenAlex citing works of W4210728227 (Fryntov–Nazarov, DOI 10.1090/trans2/226/05): 13.
  - WebSearch ×1 (paraphrased: "Erdős Herzog Piranian lemniscate conjecture proof all degrees 2026").
  - WebFetch of erdosproblems.com/114, isitsolved.com and postcutoff.com.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium (as a verification task); key difficulty=the middle range of degrees rests on computer-assisted verification and on an unrefereed n = 3 preprint; suggested angle=re-run Zhang's interval-arithmetic code independently and check the hand casework for n = 4–8, or make Tao's n₀ explicit.
- 2026-12-22: **SOLVED (preprint).** T. Zhang, "A proof of the Erdős–Herzog–Piranian lemniscate conjecture", arXiv:2611.12830v1 (9 November 2026, 63 pp., the only version; unrefereed; automated assistance disclosed by the author), Theorem 1.3: for every n ≥ 1 and every monic polynomial p of degree n, length{|p| = 1} ≤ length{|zⁿ − 1| = 1}, with equality iff p(z) = (z − z₀)ⁿ − e^{iθ}. Degree 3 rests on a second unrefereed preprint (B. E. Dahlke, Zenodo, 21 May 2026, doi:10.5281/zenodo.20318611, Theorem 1.1). Complete proof, including degree 3, read line by line, independently, by two readers of this project, no gap (`catalog/recheck/second_check_N153.md`, `catalog/recheck/deep_check_N153_B.md`). For 4 ≤ n ≤ 255 it is computer-assisted; both readers redid the finite computations in all these degrees with their own programs. A machine-checked formal proof exists; it was not used. No objection or erratum found (22 December 2026). Before: n = 2 (C. Wang, Acta Math. Sci. Ser. A (Chin. Ed.) 18 (1998), 297–301, credit added, abstract read; Eremenko–Hayman 1999), local maximality of zⁿ − 1 (Fryntov–Nazarov 2009), all sufficiently large n (Tao 2025). Nothing of the question stays open.
- 2026-12-22 (03:10 PT): credit on sheet N153; status unchanged. A. Ranjan, "How fast does a lemniscate shrink? …", DOI 10.5281/zenodo.24894615 (6 December 2026, unrefereed): stability for cubics near z³ − 1 and, only in outline, a second computer-assisted proof for degree 3.

### P048-Q2: Error term below n^{1/2} in |L| ≤ 2n + O(n^{7/8})
- Statement: Prove sup over monic p of degree n of length{|p| = 1} ≤ 2n + O(n^α) with α < 1/2, improving Fryntov–Nazarov's α = 7/8.
- Status: SOLVED.
- Evidence: T. Tao, arXiv:2512.12455 (2025; J. Anal. Math., to appear), Theorem 1.1:
  - (i) ℓ(∂E₁(p)) ≤ 2n + O(√n);
  - (ii) ℓ(∂E₁(p)) ≤ 2n + O(1);
  - (iii) ℓ(∂E₁(p)) ≤ 2n + 4 log 2 + o(1).

  Bound (iii) is sharp, because ℓ(∂E₁(zⁿ−1)) = 2n + 4 log 2 + O(1/n). Tao quotes the Fryntov–Nazarov sentence about 7/8 and 1/2.
- Most recent confirmation of openness: not applicable. erdosproblems.com/114 notes that the [Va99] question "≤ 2n + O(1)" is answered by Tao.
- Best known results now: 2n + 4 log 2 + o(1) (sharp constant), and exact extremality of zⁿ − 1 for n ≥ n₀ (since 2026-12-22: for every n, see P048-Q1).
- Searches done: the same as for P048-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P057-Q1: Structure of the Bernstein extremal entire function (Conjecture 7.1)
- Statement: Show that the entire function F of exponential type 1 that best approximates |x|^p uniformly on ℝ has the form F(z) = z^p + (−1)^{[p/2]} E cos φ(z). Here φ maps the upper half-plane conformally onto the domain above a curve u + iv = φ(x) satisfying L sin v(x) sinh u(x) = x.
- Status: STILL OPEN.
- Evidence:
  - No paper proves or refutes Conjecture 7.1.
  - D. S. Lubinsky, "Scaling limits of polynomials and entire functions of exponential type" (Approximation Theory XV, Springer Proc. Math. Stat. 201, 2017), poses "Problem 2.2. Give an explicit description of the function H*_α" and refers to the comb-function approach (Eremenko; NPVY).
  - Eremenko–Yuditskii, "Comb functions", arXiv:1109.1464: extremal functions are represented through comb (MacLane-class) conformal maps, which in general have no simple closed form.
  - Ganzburg, arXiv:2103.09376, and Gorbachev, arXiv:2607.02669 (2026, Bernstein–Ganzburg limit theorems for weighted approximation), are limit and existence theorems, not structure results.
- Most recent confirmation of openness: Lubinsky 2017, Problem 2.2. No statement from 2023–2026 was found, and no claim of a solution.
- Best known results now:
  - Existence of F and of μ(p) (Bernstein).
  - A comb/MacLane representation of extremal functions (Eremenko–Yuditskii).
  - Explicit solution of the analogous two-interval (a > 0) problem, where the equation is linear (NPVY, Theorems 3.1 and 4.1).
- Searches done:
  - OpenAlex: DOI 10.1007/s00365-008-9007-1 gives W2057446625; citing works: 6.
  - arXiv: `all:"Bernstein constant"` (7); `au:Ganzburg` (14); `all:"exponential type" AND abs:"|x|" AND abs:approximation AND abs:Bernstein` (5).
  - zbMATH `ti:"Bernstein constant"`: 4 (Gal 2015, Lubinsky 2004, Ganzburg 2002, Bojanić–Elkins 1975).
  - WebSearch ×2 (paraphrased: "Bernstein extremal entire function |x| exponential type explicit"; "Bernstein constant closed form 2026").
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=the nonlinear Hilbert-transform equation L sin ρ sinh(ρ̃ + x) = x has an unknown constant L; suggested angle=prove the structural form without an explicit solution, by combining the Eremenko–Yuditskii comb representation with the alternation structure of the error.

### P057-Q2: Closed form of the Bernstein constant μ(p)
- Statement: Determine in closed form μ(p) = lim n^p E_n(|x|^p; [−1, 1]), in particular β = μ(1).
- Status: STILL OPEN.
- Evidence:
  - Varga–Carpenter, Constr. Approx. 1 (1985) 333–348, estimated β ≈ 0.28016 94990 23869 13303 64364 91230 67200 00424 82139 81236 (50 digits). This disproved Bernstein's guess 1/(2√π). They wrote: "It remains an open question whether the constant β … can be expressed in terms of known mathematical functions and/or constants."
  - Lubinsky 2017: "Problem 2.1. Give an explicit representation for Λ₁". See also Lubinsky, "Towards a representation for the Bernstein constant" (2004).
  - Hanyu Yang, 2026 certificate (Zenodo doi:10.5281/zenodo.22106775): 0.280169499016595460711186 ≤ β ≤ 0.28016949904799999998, i.e. ten certified digits.
  - Colbrook–Drysdale, arXiv:2610.31546 (Oct 2026), treat convex Bernstein limits, not a closed form.
- Most recent confirmation of openness: Lubinsky 2017, Problem 2.1. The 2026 certificate is purely numerical.
- Best known results now: the 50-digit numerical value (Varga–Carpenter) and a certified enclosure of β to 10 digits (Yang 2026).
- Searches done: the same as for P057-Q1.
- Attack assessment: precision=semi ("closed form" is undefined); tractability in a 2-day intense effort=low; key difficulty=there is no structural handle; suggested angle=high-precision computation followed by integer-relation (PSLQ) searches against candidate constants (unlikely to succeed).

### P062-Q1: Radial L^p multiplier characterization for all d ≥ 2, 1 < p < 2d/(d+1)
- Statement: For all d ≥ 2 and 1 < p < 2d/(d+1), is ‖T_m‖_{L^p(ℝ^d)→L^p} ≍ sup_{t>0} t^{d/p} ‖T_m[η(t·)]‖_{L^p} for every radial m, with η a fixed nonzero Schwartz function (the equivalence (1.1) of HNS, Theorem 1.1)? (For m supported in an annulus this says: T_m is bounded ⇔ \hat m ∈ L^p.)
- Status: PARTIALLY SOLVED.
- Evidence:
  - HNS, the paper itself: d ≥ 4 and p < (2d−2)/(d+1).
  - L. Cladek, "Radial Fourier multipliers in ℝ³ and ℝ⁴", Anal. PDE 11 (2018) 467–498, arXiv:1610.03201:
    - In ℝ⁴, for m supported in {1/2 < |ξ| < 2}: T_m is bounded on L^p ⇔ K = \hat m ∈ L^p, for 1 < p < 36/29 (HNS had 6/5).
    - In ℝ³: K ∈ L^p ⇒ T_m is of restricted strong type (p, p), i.e. ‖K∗f‖_p ≲ ‖K‖_p‖f‖_{L^{p,1}}, for 1 < p < 13/12.
    - Cladek's method uses tensor-product structure, so there is no general characterization and, as she notes, no local-smoothing corollaries.
    - She states the full question as the "Radial Fourier Multiplier Conjecture" (Conjecture 1.2) and notes that it implies Bochner–Riesz.
  - Denson, arXiv:2410.23505 (2024): the analogue for spherical-harmonic multipliers on S^d, in the HNS range 1/(d−1) < |1/p − 1/2| < 1/2.
  - J. Kim obtained versions in the same range: arXiv:1511.00019, arXiv:1501.07669, arXiv:1602.05978.
  - The unrefereed preprint of 25 Oct 2026 (unrefereed) claims the Bochner–Riesz conjecture, which is only a special case.
- Most recent confirmation of openness:
  - A. Seeger, Problem 10 in "Some problems in harmonic analysis", arXiv:1701.06637 (2017): inequality (7), which yields this characterization, "holds in dimensions d > (p+2)/(2−p). This gives a known nontrivial range of p in dimensions d > 3."
  - Gan–He–Li–Wu, arXiv:2502.05973 (2025): "It is open whether there are local smoothing estimates at the endpoint σ = 1/p for dimensions n = 2, 3."
  - The Oct 2026 preprint cites HNS as the only lossless result.
- Best known results now:
  - d ≥ 5: p < (2d−2)/(d+1) (HNS).
  - d = 4: p < 36/29 (Cladek, for compactly supported m).
  - d = 3: restricted strong type for p < 13/12 (Cladek).
  - d = 2: nothing beyond the L^p_rad characterization (Garrigós–Seeger) and the H^p results (HNS, Theorem 9.1).
- Searches done:
  - OpenAlex citing works of W1987289690 (HNS Acta): 75, all scanned. Citing works of W2530969107 (Cladek): 4.
  - arXiv: `all:"radial Fourier multipliers"` (18); `all:"radial multipliers" AND all:Lp` (0); `all:"radial multiplier" AND all:conjecture` (1).
  - OpenAlex full text "radial Fourier multiplier conjecture": 0.
  - zbMATH `ti:"radial Fourier multipliers"`: 14 (latest relevant: Cladek 2018).
  - WebSearch ×2 (see P062-Q2).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=controlling tangencies and multiple intersections of thin annuli in low dimensions, a Kakeya-type obstruction stronger than Bochner–Riesz; suggested angle=upgrade Cladek's ℝ³ restricted strong type to strong type (her remark: replace ‖K‖_{L^{p,1}} by ‖K‖_p), or feed newer circle/sphere tangency incidence bounds into her multiple-intersection lemma.
- 2026-12-21: **d = 2 SOLVED (preprint)**, status stays PARTIALLY SOLVED. X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`), Theorems A and B: the characterization for all bounded radial m on ℝ² and all 1 < p < 4/3. For d ≥ 3 and a fixed annulus the companion preprint 2612.04130v2 (same author and date) has the full range, conditional on two estimates from other unrefereed 2026 manuscripts (not counted). Open: d = 3 (beyond Cladek), d = 4 with 36/29 ≤ p < 8/5 (6/5 ≤ p < 8/5 for general m), d ≥ 5 with (2d−2)/(d+1) ≤ p < 2d/(d+1).
- 2026-12-22: **Solved by this project together with the literature: yes for every d ≥ 2, every 1 < p < 2d/(d+1) and every bounded radial m** (sheet N157, `targets/radial-multipliers-decoupling/AUDIT.md`). Literature status stays PARTIALLY SOLVED (preprints). It now also counts the case d ≥ 3, m supported in a fixed annulus, full range: X. Lai, Hexagon preprint 2612.04130v2, Theorem A (not refereed; proof checked independently twice, `catalog/recheck/second_check_N157_annulus_A.md` and `second_check_N157_annulus_B.md`), because its two inputs were checked twice as well: Theorem 1.2 of the manuscript of P062-Q2, and F. Temur, arXiv:2611.07085, Theorem 1, at the exponent 2d/(d−1) (`second_check_N157_annulus_B.md`, Section 6; `deep_check_N158_B.md`, Section 9). This project: the passage from an annulus to all bounded radial m, and, for d ≥ 3 and p < 2(d+1)/(d+3), a proof with refereed inputs only (ℓ² decoupling). Open: nothing of the question. Added to the literature: S. Lee, K. M. Rogers, A. Seeger, arXiv:1207.6582, Theorem 1.4 (sufficient Besov conditions for p < 2(d+1)/(d+3)).

### P062-Q2: Sogge's local smoothing conjecture
- Statement: For d ≥ 2, q > 2d/(d−1), α > d(1/2 − 1/q) − 1/2 and a compact interval I, is (∫_I ‖e^{it√−Δ}f‖_q^q dt)^{1/q} ≤ C_I‖f‖_{L^q_α} (inequality (1.2) of HNS; often stated with I = [1, 2])?
- Status: SOLVED (preprint), positive answer in every dimension, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (a solution in every dimension claimed by an unrefereed, AI-generated 2026 preprint that comes with a Lean formalization; rigorously, the conjecture was known for d = 2).
- Evidence:
  - d = 2: Guth–Wang–Zhang, Ann. of Math. 192 (2020), arXiv:1909.10693. Their sharp cone square-function estimate gives the conjecture for all p ≥ 4.
  - d ≥ 3, before the 2026 claim:
    - Bourgain–Demeter decoupling: p ≥ 2(d+1)/(d−1).
    - Gan–He–Li–Wu, arXiv:2502.05973 (Feb 2025): p ≥ p(n), where p(n) = 2 + 8/(3n−3) for odd n and 2 + 8/(3n−2−ω(n)) for even n, with ω(n) = 4(7n−2)/(3n²+5n+14).
    - X. Wang, arXiv:2609.34675 (2026): improvement for Fourier integral operators in even dimensions n ≥ 4.
  - Full claim: Unrefereed preprint, "Local smoothing for the Euclidean wave equation" (59 pp., dated 25 Oct 2026, released 26 Oct 2026 in a public repository).
    - Theorem 1.1: for n ≥ 2, 2 ≤ p < ∞ and ε > 0, ‖e^{−iT|D|}f‖_{L^p(ℝⁿ×[1,2])} ≤ C‖(1−Δ)^{(s₊(p)+ε)/2}f‖_p, where s₊(p) = max{0, (n−1)/2 − n/p}. This is exactly the conjecture.
    - The proof rests on a critical annular estimate at p_c = 2n/(n−1) with a [log(2+N)]^{2/p_c} loss, obtained from a quaternionic Monge–Ampère auxiliary equation.
    - Claimed consequences: Bochner–Riesz, Stein's square function, restriction in the interior of the range, and Kakeya/Nikodym.
    - Its authors report a Lean formalization of six target statements (lean/docs/079.md). [a public tracking website] counted 2,261 files with no `sorry` but did not build them.
    - Exposition: X. Wang, arXiv:2611.30274 (23 Nov 2026).
    - Status trackers: [a public tracking website] (checked 29 Nov 2026) says "Under expert review: None named … Peer reviewed: Not yet". [a second public tracking website] says "No verifications yet".
    - An earlier preprint by the same group (24 Sep 2026, 165 pp.) claimed only d = 3.
- Most recent confirmation of openness:
  - Gan–He–Li–Wu 2025, before the claim: "Prior to this work, the decoupling range p > 2 + 4/(n−1) is the best-known result … when n ≥ 3."
  - [a public tracking website], 29 Nov 2026: the claim is unreviewed.
- Best known results now:
  - Refereed: d = 2 is complete; for d ≥ 3, p ≥ 2(d+1)/(d−1).
  - Preprints: p ≥ p(n) (Gan–He–Li–Wu); all d and all p (Oct 2026 preprint, claimed).
  - Endpoint α = α(q): known only for d ≥ 4 and q > 2 + 4/(d−3) (HNS). The Oct 2026 preprint (§8) shows the endpoint fails for p ≤ p_c.
- Searches done:
  - OpenAlex citing works of W1987289690: 75.
  - arXiv `ti:"local smoothing"`: 110 (the 2025–26 hits were opened: 2502.05973, 2609.34675, 2611.30274, 2611.30520).
  - WebSearch "[lab name] proof local smoothing conjecture wave equation 2026 Sogge all dimensions" (5).
  - WebSearch "[lab name] Kakeya conjecture local smoothing Bochner-Riesz proof October 2026 verification experts reaction Lean formalization" (5).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for an independent proof, medium for partial verification; key difficulty=the claimed proof uses a new tool (a quaternionic Monge–Ampère PDE) that experts have not yet checked; suggested angle=check the n = 2 case of the Oct 2026 preprint's critical annular estimate against Guth–Wang–Zhang, and check that the Lean statements match the conjecture.
- 2026-12-22: **SOLVED (preprint).** "Local smoothing for the Euclidean wave equation", manuscript without named human authors, dated 25 October 2026, 59 pp., one version (unrefereed; automated generation disclosed by the authors), Theorem 1.1: for all d ≥ 2, q > 2d/(d−1), α > α(q) = d(1/2 − 1/q) − 1/2, ‖e^{it√−Δ}f‖_{L^q(ℝ^d×[1,2])} ≤ C‖f‖_{L^q_α} (and for 2 ≤ q ≤ 2d/(d−1) with every α > 0). Theorem 1.2: on one frequency annulus |ξ| ~ N, at q = 2d/(d−1), the constant is C(log N)^{2/q}. Complete proof (Sections 2–7, Appendix A) read line by line, independently, by two readers of this project, no gap (`catalog/recheck/second_check_N158.md` with a self-contained proof in `second_check_N158_proof.md`; `catalog/recheck/deep_check_N158_B.md`). The status does not rest on the formalization. Independent proof of the Dirichlet theorem that is used: Ma–Zhu, arXiv:2611.03214; d = 2 by the same method: Lai–Liu, arXiv:2611.30520; exposition: X. Wang, arXiv:2611.30274. No objection found (22 December 2026). Not covered: the endpoint α = α(q) (N219), variable coefficients, the sharp power of log N (between 1/q and 2/q).

### P065-Q1: Cone Bochner–Riesz conjecture (a) and its weak-type endpoint (b)
- Statement: For ρ_λ(ξ, τ) = (1 − |ξ|²/τ²)₊^λ on ℝ^{d+1}:
  - (a) ρ_λ ∈ M_p for λ > d(1/p − 1/2) − 1/2 and 1 < p < 2d/(d+1);
  - (b) at λ = d(1/p − 1/2) − 1/2, T_{ρ_λ} maps L^p to L^{p,∞} for p < 2d/(d+1).
- Status: PARTIALLY SOLVED.
- Evidence:
  - (a), d = 2: the Guth–Wang–Zhang sharp square-function estimate in ℝ³ (2020), combined with Mockenhaupt's reduction (1993), gives the cone multiplier conjecture in ℝ³. Chen–He–Li–Yan, "On pointwise convergence of cone multipliers", J. Funct. Anal. 288 (2025), 110853, DOI 10.1016/j.jfa.2025.110853, arXiv:2405.02607, §1, state: "The sharp reverse square function estimate in ℝ³ was recently obtained by Guth, Wang and Zhang, thereby resolving the cone multiplier conjecture and the local smoothing conjecture in ℝ³".
  - (a), d ≥ 3: the Wolff ℓ^{p′} plate inequality holds in the optimal range p′ > 2(d+1)/(d−1) (Bourgain–Demeter; see Seeger 2017, Problem 10). Combined with the Garrigós–Seeger plate-decomposition argument, this gives (a) for 1 < p < 2(d+1)/(d+3). This is my inference from standard reductions; I found no single paper stating it.
  - The Oct 2026 preprint claims cone restriction, not cone multipliers. No implication from local smoothing to the cone multiplier conjecture is known; both follow from the square-function conjecture.
  - (b): HNS (this paper), Corollary 1.3, proves the endpoint for d ≥ 4 and p < 2(d−1)/(d+1). Nothing is known for d = 2, 3.
- Most recent confirmation of openness:
  - Gan–He–Li–Wu, arXiv:2502.05973 (2025): "It is open whether there are local smoothing estimates at the endpoint σ=1/p for dimensions n=2,3."
  - Seeger 2017, Problem 10: endpoint cone-multiplier bounds in ℝ^{d+1} follow from (7), which is known only for d > (p+2)/(2−p).
  - The Oct 2026 preprint, §8 "Two obstructions to endpoint smoothing", does not address (b).
- Best known results now:
  - (a): complete for d = 2; for d ≥ 3, 1 < p < 2(d+1)/(d+3).
  - (b): only d ≥ 4 with p < 2(d−1)/(d+1).
- Searches done:
  - OpenAlex citing works of W2046144417 (HNS, J. Geom. Anal.): 22, scanned.
  - zbMATH: `ti:"cone multiplier" py:2019-2026` (2, both bilinear); `ti:"cone multipliers" py:2019-2026` (4, including "Maximal cone multipliers: sharp L^p estimates in ℝ³ and beyond", 2026, a maximal-function result).
  - WebSearch `"local smoothing conjecture" implies "cone multiplier" conjecture relation square function conjecture hierarchy` (5).
  - arXiv `ti:"local smoothing"`: 110.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=(b) needs lossless estimates whose only known source is the Sph inequality, which requires d ≥ 4; (a) for d ≥ 3 is of square-function strength; suggested angle=test whether the Oct 2026 preprint's critical annular estimate (with its log loss), combined with Mockenhaupt-type arguments, gives new cone-multiplier ranges for d ≥ 3.
- 2026-12-21: **(b) for d = 2 SOLVED (preprint)**, status stays PARTIALLY SOLVED. X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`), (13.1), gives Sph(p₁, 2) for all p₁ < 4/3, and Corollary 1.3 of the source then gives (b) for d = 2 and 1 < p < 4/3. A claim of (a) for every d (D. Goel, Hexagon preprint 2612.02023v1, 14 Dec 2026; unrefereed; automated assistance disclosed by the author; uses the unrefereed local smoothing claim of P062-Q2) was not checked and is not counted. Open: (a) for d ≥ 3, p ≥ 2(d+1)/(d+3); (b) for d = 3, and for d ≥ 4 with p ≥ 2(d−1)/(d+1).
- 2026-12-22: **Partial result of this project: (a) for all d ≥ 3 and (b) for all d ≥ 4, in the whole range 1 < p < 2d/(d+1)** (sheet N159, `targets/radial-multipliers-decoupling/AUDIT.md`). For p < 2(d+1)/(d+3) with refereed inputs only; beyond, (a) rests on the manuscript of P062-Q2 and (b) also on F. Temur, arXiv:2611.07085. Correction of the evidence above: local smoothing does imply the bounds in (a) (dual local smoothing for each fixed value of the last variable, then a sum over dyadic shells; proof on the sheet). Literature status unchanged; the claim of (a) for every d by D. Goel (same basis) was not checked. Open: (b) for d = 3 and 1 < p < 3/2.
- 2026-12-22, 04:12 PT (the line above is outdated): **ANSWERED by this project together with the literature: (a) and (b) hold for every d ≥ 2 and 1 < p < 2d/(d+1)** (sheet N159, `targets/radial-multipliers-decoupling/AUDIT.md`). The last case, (b) for d = 3, follows from Sph(p₁, 3) for all p₁ < 3/2 (see P065-Q2) and Corollary 1.3 of the source; for p < 4/3 with refereed inputs only, for 4/3 ≤ p < 3/2 on the manuscript of P062-Q2 and F. Temur, arXiv:2611.07085 (both preprints). Literature status unchanged (PARTIALLY SOLVED). Open: nothing.

### P065-Q2: Range of validity of Hypothesis Sph(p, d)
- Statement: For which (p, d) does ‖∫∫ h(y, r) σ_r ∗ ψ(· − y) dr dy‖_{L^p(ℝ^d)} ≤ C‖h‖_{L^p(dy r^{d−1}dr)} hold? The conjecture is all d ≥ 2 and 1 ≤ p < 2d/(d+1).
- Status: PARTIALLY SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: STILL OPEN (2026-12-06).
- Evidence:
  - The only known range is the one in HNS (P062): d ≥ 4 and 1 ≤ p < 2(d−1)/(d+1), equivalently d > (p+2)/(2−p).
  - A. Seeger states the conjecture explicitly as Problem 10 of "Some problems in harmonic analysis", arXiv:1701.06637 (2017), for 1 < p < 2 and d > p/(2−p).
  - The ε-weakened version, with weight r^{d−1+ε}, holds for d ≥ (3p−2)/(2−p) by Bourgain–Demeter. This gives p ∈ [1, 6/5] for d = 2 and p ∈ [1, 4/3] for d = 3.
  - Cladek 2018 treats only product-structured sets and states: "we are currently not able to deduce any local smoothing results for the wave equation as corollaries, as was able to be done in [HNS]". So she gives no new Sph range.
  - No paper from 2018–2026 extends Sph.
- Most recent confirmation of openness: Seeger 2017, Problem 10 (quoted under P062-Q1); Gan–He–Li–Wu 2025 (the endpoint remark); the Oct 2026 preprint, which cites HNS as the only lossless result.
- Best known results now: Sph(p, d) for d ≥ 4 and p < 2(d−1)/(d+1); the ε-loss version for d ≥ (3p−2)/(2−p).
- Searches done:
  - OpenAlex citing works: W2046144417 (22) and W1987289690 (75), scanned; W2530969107 (4).
  - arXiv `all:"radial multiplier" AND all:conjecture`: 1.
  - The WebSearch listed under P065-Q1 surfaced arXiv:1701.06637, §8.1.
- Attack assessment: precision=precise (Seeger's formulation); tractability in a 2-day intense effort=low; key difficulty=bounding tangencies of spheres for general, non-product families; suggested angle=try to remove the product assumption from Cladek's multiple-intersection lemma in d = 4, 5.
- 2026-12-21: STILL OPEN → **PARTIALLY SOLVED (preprint): d = 2 solved.** X. Lai, "Radial Fourier multipliers in the plane", Hexagon preprint 2612.04146v2 (19 Dec 2026; not refereed; automated assistance disclosed by the author; complete proof checked independently twice by this project, `catalog/recheck/second_check_N157_plane_A.md` and `second_check_N157_plane_B.md`), (13.1): Sph(p, 2) holds for 1 ≤ p < 4/3; it fails for p ≥ 4/3. Correction: the ε-weakened version is known for d = 2 and all 1 ≤ p ≤ 4/3, by Guth–Wang–Zhang (not only for p ≤ 6/5). Open: d = 3, 1 < p < 3/2; d ≥ 4, 2(d−1)/(d+1) ≤ p < 2d/(d+1).
- 2026-12-22: **Partial result of this project: for every d ≥ 4, Sph(p, d) holds exactly for 1 ≤ p < 2d/(d+1)** (sheet N160, `targets/radial-multipliers-decoupling/AUDIT.md`). For p < 2(d+1)/(d+3) with refereed inputs only (ℓ² decoupling); beyond, it rests on the manuscript of P062-Q2 and on F. Temur, arXiv:2611.07085. By that manuscript the ε-weakened version holds for all d ≥ 2 and 1 ≤ p ≤ 2d/(d+1). Literature status unchanged. Open: d = 3 and 1 < p < 3/2.
- 2026-12-22, 04:12 PT (the line above is outdated): **ANSWERED by this project together with the literature: for every d ≥ 2, Sph(p, d) holds if and only if 1 ≤ p < 2d/(d+1)** (sheet N160, `targets/radial-multipliers-decoupling/AUDIT.md`). The last case was d = 3: for p < 4/3 with refereed inputs only (ℓ² decoupling), for 4/3 ≤ p < 3/2 on the manuscript of P062-Q2 and F. Temur, arXiv:2611.07085 (both preprints). The plan of the proof for d = 3 is that of X. Lai, Hexagon preprint 2612.04146v2, Sections 9 to 11; new are two counting lemmas for contacts of spheres. Literature status unchanged (PARTIALLY SOLVED: d = 2, and d ≥ 4 with p < 2(d−1)/(d+1)). Open: nothing.

### P113-Q1: Spectrum of uniform density zero for a function supported on a set of finite measure
- Statement: Is there a nonzero F ∈ L²(ℝ), supported on a set S of finite measure, whose spectrum Q has uniform density zero: lim_{R→∞} sup_x |Q ∩ (x−R, x+R)|/(2R) = 0?
- Status: STILL OPEN.
- Evidence:
  - Nazarov–Olevskii (arXiv:1701.09114; *50 Years with Hardy Spaces*, 2018) obtain centred density zero, even with F = 1_S. Their spectrum contains intervals k_n + 2Q_{n−1} whose lengths tend to infinity, so it never has uniform density zero.
  - Amit–Olevskii, "On the annihilation of thin sets", arXiv:1711.04131 (2017): if S has finite measure and periodic gaps, and Q has centred density zero, then (S, Q) is weakly annihilating. So any example must have S without periodic gaps. They also show that strong annihilation can fail.
  - Kislyakov (J. Math. Sci. 2019) and Kislyakov–Perstneva (J. Fourier Anal. Appl. 2021, arXiv:2006.02561) perturb any finite-measure set to E with spec χ_E ⊂ K ∪ ⋃ ±I_k, where the I_k are disjoint and |I_k| → ∞. Long intervals again make uniform density zero impossible.
- Most recent confirmation of openness:
  - Only the original paper states the question: "It remains an open question, however, if $Q$ can have uniform density $0$…"
  - None of its 7 citing works (2017–2024) addresses uniform density.
- Best known results now:
  - Centred density zero is possible, with |Q ∩ (−R, R)| growing arbitrarily slowly but necessarily unbounded (Benedicks; Amrein–Berthier).
  - Weak annihilation holds when S has periodic gaps (Amit–Olevskii).
- Searches done:
  - OpenAlex: DOI 10.1007/978-3-319-59078-3_19 gives W2583218964; citing works: 7, all read.
  - OpenAlex title search "Functions with spectrum of finite measure support uniform density Nazarov Olevskii": 5 shown, irrelevant.
  - arXiv: `abs:"finite measure" AND abs:spectrum AND abs:density AND abs:support` (1, the paper); `abs:"uniform density" AND abs:spectrum AND abs:Fourier` (2, irrelevant); `abs:"density zero" AND abs:spectrum AND abs:Fourier` (0); `abs:annihilating AND abs:Fourier` (108, noise).
  - zbMATH `ti:"small spectrum"`: 5 (the paper and Nitzan–Olevskii–Ulanovskii 2013).
  - WebSearch `function supported on set of finite measure spectrum "uniform density" zero Nazarov Olevskii open question solved` (5): no resolution.
  - MathOverflow via WebSearch: nothing.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium–low; key difficulty=the Nazarov–Olevskii iteration F_n = F_{n−1} + F_{n−1}(1−F_{n−1}) cos(k_n t) doubles spectral intervals, and a negative answer would need an uncertainty principle for thick sets ℝ∖Q with S unbounded (no Logvinenko–Sereda-type inequality is available for such S); suggested angle=for a positive answer, replace cos(k_n t) by sparse multi-frequency (Riesz-product-like) modulations whose spectra are spread at all scales; for a negative answer, use uniform density to manufacture "almost periodic" gaps of S and adapt Amit–Olevskii.
- 2026-12-22 (06:10 PT): **answered by this project: yes** (`targets/density-zero-spectrum-3/AUDIT.md`; two hostile audits, two blind reconstructions). For every ω(R) → ∞ there is a real F ∈ L¹(ℝ) ∩ C₀(ℝ), F ≢ 0, that vanishes off a set of finite measure, with |spec F ∩ (x−R, x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R₀; ω cannot be bounded (Benedicks). F is not an indicator function; for F = 1_S uniform density zero, and even D* < 1, stays open. The lines above are older. The literature status stays STILL OPEN: the 7 citing works were checked again, and no other paper treats uniform density. Related, added on the sheet: correction theorems with sparse spectrum, where the prescribed set contains arbitrarily long intervals (Olevskii, Russian Math. Surveys 40 (1985); Arutyunyan 1984; Ivanisvili–Kislyakov 2010; Kislyakov 2019); Kozma–Olevskii, J. Anal. Math. 84 (2001); Aleksandrov, St. Petersburg Math. J. 19 (2008), Theorem 5.12 (L^p, p < 1).
- 2026-12-22 (06:35 PT): the case F = 1_S stays open. Two restrictions for it are on the sheet (`targets/density-zero-spectrum-3/AUDIT.md`, second part): no additive correction of the frequencies of finite energy; no construction with free large frequencies and square summable pieces of bounded bandwidth. Related and, as far as we know, open: is a set of finite measure on ℝ determined up to translation by its triple correlation (Ph. Jaming, M. N. Kolountzakis, New York J. Math. 9 (2003), 149–164, Problem 2(b); called open again by T. Keleti and M. N. Kolountzakis, 2006)?

### P129-Q1: Lebesgue constants of Leja points in the complex plane
- Statement: Extend Andrievskii–Nazarov to compact K ⊂ ℂ: for Leja (and τ-Leja) sequences, prove subexponential growth of the Lebesgue constants on regular K. For uniformly perfect K, prove polynomial growth, for example Λ_n ≤ Cn[diam K · e^{nG(δ)}/δ]^C. This could come from a complex substitute for the Key Lemma.
- Status: PARTIALLY SOLVED. The subexponential part is solved; the polynomial part is open.
- Evidence:
  - V. Totik, "The Lebesgue constants for Leja points are subexponential", J. Approx. Theory 287 (2023) 105863, doi:10.1016/j.jat.2023.105863. Abstract: "It is shown that on a set of positive logarithmic capacity the Lebesgue constants associated with Leja points are subexponential. Actually, the same result is verified for the so-called τ-Leja points introduced by Andrievskii and Nazarov." That is, Λ_n^{1/n} → 1 for every nonpolar compact K ⊂ ℂ (as summarized by Pouchol 2026).
  - Polynomial bounds in ℂ exist only for the unit disk: Calvi–Phung 2011; Chkifa, arXiv:1503.01731; Ounaïes, arXiv:1607.02006 (a sharp bound confirming the Calvi–Phung conjecture).
  - C. Pouchol, arXiv:2607.01836 (July 2026):
    - On the real line, the Key-Lemma exponent improves from 9/8 to γ* ≈ 0.6304, giving Λ_n = O(n^{1+γ*}) ≈ O(n^{1.6304}) for finite unions of intervals (previously O(n^{13/4})).
    - For every nonpolar compact K ⊂ ℂ, limsup Λ_n √(W_n(K)/n) ≥ 1/√2, where W_n is the Chebyshev–Widom factor.
- Most recent confirmation of openness: Pouchol 2026, "Limitations and perspectives": "since our approach is grounded in the estimate … of [AN] which crucially requires $K \subset \R$, an extension to more general regular compact sets $K \subset \C$ requires significantly new ideas."
- Best known results now:
  - ℂ: subexponential for every nonpolar K (Totik 2023); polynomial bounds only for the disk.
  - ℝ: polynomial for uniformly perfect K (Andrievskii–Nazarov), and O(n^{1.6304}) for finite unions of intervals (Pouchol).
  - Lower bound: Λ_n ≳ √(n/W_n(K)) infinitely often.
- Searches done:
  - OpenAlex: DOI 10.1016/j.jat.2022.105699 gives W3212549763; citing works: 10, all scanned.
  - arXiv `all:Leja AND all:Lebesgue`: 11.
  - zbMATH: `ti:Leja py:2022-2026` (12); `ti:"Lebesgue constants for Leja points"` (2; the 2023 review is unavailable for licensing reasons).
  - WebSearch `Totik "The Lebesgue constants for Leja points are subexponential" Journal of Approximation Theory 2023 abstract compact set` (5).
  - MathOverflow via WebSearch: nothing. MO 406249 is the related Sudler-product question, already solved by Hauke, arXiv:2111.12974.
- Attack assessment: precision=semi (which class of sets is left open); tractability in a 2-day intense effort=medium for a special class; key difficulty=the Andrievskii–Nazarov Key Lemma, I_τ(x₀,…,x_q) ≤ C_τ(D/Δ)^{C_τ}, fails for arbitrary complex points; suggested angle=prove the Key Lemma for points on a chord-arc or C^{1+α} Jordan arc, where the geometry is locally real, to get polynomial bounds for Leja points on smooth arcs and curves (for example a circular arc or an ellipse).
- Update 2026-12-22 (literature status unchanged; second sweep, hostile audit and blind check): added I. E. Pritsker, Ark. Mat. 49 (2011), 149–173, arXiv:1307.6076, Corollary 2.3 (for Hölder continuous Green functions the Leja polynomials satisfy ‖w_n‖_K ≤ cap(K)^n exp(C√n log n)); L. Białas-Cież, J.-P. Calvi, Ann. Mat. Pura Appl. 191 (2012), 53–75 (pseudo Leja sequences; τ-Leja sequences are those of constant growth); Ounaïes is published (J. Approx. Theory 213 (2017), 70–77). Results of this project (`targets/leja-complex-2/AUDIT.md`): Λ_n ≤ n^{C_τ} for every τ-Leja sequence, 0 < τ ≤ 1, of every compact K between a circle and its closed disc; Λ_n ≤ exp(C√n log n) and ‖w_m‖_K ≤ cap(K)^m exp(C log² m) for every uniformly perfect K ⊂ ℂ. Earlier (`targets/leja-complex/AUDIT.md`): the bound of the source, with twice the exponent, on regular compact subsets of circles, hence polynomial growth on the uniformly perfect ones; a Key Lemma for mutually separated points fails on the disc. Still open: polynomial growth for general uniformly perfect K ⊂ ℂ.
- Update 2026-12-22 (literature status unchanged; `targets/leja-complex-3/AUDIT.md`, hostile audit and blind check): for every compact K ⊂ ℂ with a Hölder continuous Green function, in particular every uniformly perfect K, and every τ-Leja sequence, all but εN² of the pairs k < n ≤ N satisfy ‖L_{k,n}‖_K ≤ N^{C/ε}, and the geometric mean of ‖L_{k,n}‖_K over k < n equals ‖w_n‖_K/cap(K)^n up to a factor n^{±C}, so it is at most exp(C log² n) for every n. This gives no new bound for Λ_n. Polynomial growth of Λ_n for these K is equivalent to |w_n'(x_k)| ≥ n^{−C}‖w_n‖_K for all k < n, and it would imply ‖w_n‖_K ≤ cap(K)^n n^C; all three stay open for general uniformly perfect K, and so does Λ_n ≤ exp(C log^C n).
- 2026-12-22 (project result, `targets/leja-smooth-curves/AUDIT.md`): status word unchanged, PARTIALLY SOLVED. Polynomial growth of Λ_n for every Leja sequence of every compact K ⊂ ℂ whose outer boundary is a finite union of disjoint C^∞ Jordan curves and arcs (τ-Leja sequences: with x_j on this boundary for j ≥ 1); hostile audit VALID, blind reconstruction VALID (level 1, and a second one of level 2). Open: general uniformly perfect K, already outer boundaries with corners or cusps.
- 2026-12-22 (project result, `targets/leja-complex-3/AUDIT.md`, Part A2): status word unchanged, PARTIALLY SOLVED. On convex arcs of turning at most π/4 (graphs of convex functions, up to a rigid motion; any number of corners) the Key Lemma of the source holds with other constants, I_τ ≤ 4τ^{−2}(D/Δ)^{8+15 log(1/τ)}, and Λ_n grows at most polynomially for every τ-Leja sequence, 0 < τ ≤ 1, of every uniformly perfect compact subset, for example of [e^{iβ},0] ∪ [0,1] with 3π/4 ≤ β ≤ π. Hostile audit VALID and blind reconstruction VALID (level 1) for turning at most arctan(1/6); the range up to π/4 is proved in the blind reconstruction and was read by the auditor. Related numerics for other nodes on an arc of two segments: C. K. Chui, L. Zhong, J. Geom. Anal. 31 (2021), 9276–9294, arXiv:2209.04550. Open: general uniformly perfect K, already the boundary of a square, bent segments with a larger angle, and cusps.

### P138-Q1: Schwartz-convergent interpolation formula for supercritical pairs
- Statement: Let (Λ, M) be supercritical: limsup |λ_j|^{p−1}(λ_{j+1}−λ_j) < 1/2 and limsup |μ_j|^{q−1}(μ_{j+1}−μ_j) < 1/2, with 1/p + 1/q = 1. Is there a formula f = Σ f(λ)a_λ + Σ \hat f(μ)b_μ, with a_λ, b_μ ∈ 𝒮 independent of s, that converges in the Schwartz topology for every f ∈ 𝒮?
- Status: PARTIALLY SOLVED.
- Evidence: G. Cassese and J. P. G. Ramos, "On the regularity of Fourier interpolation formulas", arXiv:2503.15733 (Mar 2025, preprint).
  - Theorem 1.3: let {x_n}, {y_n} be even sequences with max(limsup |x_{n+1}|^D|x_{n+1}−x_n|, limsup |y_{n+1}|^D|y_{n+1}−y_n|) ≤ c, where D > 7/2 and c is small enough. Then there are h_n, g_n ∈ 𝒮 such that f = Σ f(x_n)h_n + Σ \hat f(y_n)g_n converges in 𝒮 for every f ∈ 𝒮. In their words, this answers the question "in the affirmative, at least for sufficiently dense sequences".
  - Corollary 4.2: for a general supercritical pair, an absolutely Schwartz-convergent formula exists ⇔ {(f(x_n), \hat f(y_n)) : f ∈ 𝒮} is complemented in 𝔰 ⊕ 𝔰.
  - Theorem 1.2: Schwartz-convergent formulas for perturbed Radchenko–Viazovska nodes √(n+ε_n), with |ε_n| < c(1+n)^{−5/4−δ}.
  - Better bounds on the Radchenko–Viazovska basis functions would automatically enlarge the range.
  - Related:
    - Berghaus–Bondarenko–Radchenko–Seip–Sun, arXiv:2512.18677: the Radchenko–Viazovska basis is not a Riesz basis in the KNS space.
    - Lysen, arXiv:2509.17600: critical and asymmetric pairs, and frames.
    - D. Radchenko's survey "Fourier uniqueness pairs and interpolation formulas" (9ECM proceedings, EMS 2026, doi:10.4171/9ecm/40) asks, for the critical case, "is it a tight uniqueness pair, and is there a well-behaved interpolation formula?"
- Most recent confirmation of openness: Cassese–Ramos 2025 call their result a "first partial answer". None of their 3 citing works goes further.
- Best known results now:
  - Schwartz-convergent formulas exist for the Radchenko–Viazovska pair, for its small perturbations (Ramos–Sousa; Cassese–Ramos Theorem 1.2), and for even sequences with gaps ≤ c|x|^{−D}, D > 7/2 (Cassese–Ramos Theorem 1.3).
  - For general supercritical pairs, only s-dependent H_{s,p,q}-convergent formulas are known (KNS Corollary 2: ‖a_λ‖ ≤ C(1+|λ|)^{(s−1/2)p+1/2}).
- Searches done:
  - OpenAlex: DOI 10.15407/mag21.01.04 gives W4406677856; citing works: 30 (all titles scanned, 7 abstracts read). Citing works of Cassese–Ramos (W4415286868): 3.
  - arXiv `abs:"Fourier interpolation"`: 41.
  - zbMATH `ti:"uniqueness pairs" py:2024-2026`: 11.
  - WebSearch "supercritical Fourier uniqueness pair interpolation formula convergent in Schwartz space Kulikov Nazarov Sodin question answered 2026" (5).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=passing from s-dependent frames on the Sobolev scale H_{s,p,q} to one Schwartz-convergent dual system needs an s-uniform (tame) right inverse, i.e. complementedness of the sampling image in 𝔰 ⊕ 𝔰; suggested angle=verify the Cassese–Ramos complementedness criterion with Vogt's (DN)/(Ω) splitting theory and the KNS frame bounds, starting with even pairs at p = q = 2.
