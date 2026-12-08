# Status — paper/quasisymmetry-scale

- Target: quasisymmetry-scale (P034-Q3; problem N083).
  - The question is §7.2, "At which scale does quasisymmetry break?", of Nazarov, Polterovich and Sodin, *Sign and area in
    nodal geometry of Laplace eigenfunctions* (arXiv:math/0402412; Amer. J. Math. 127 (2005)).
  - The paper quotes §7.2 verbatim from `data/src/P034/main.tex`, lines 1602–1624 (p. 31 of the arXiv v2 PDF).
  - Also taken from the source and checked there:
    - the footnote on p. 3 (lines 201–206: the bound a/log λ on discs of radius less than (λ log log λ)^{−1/2});
    - Theorem 1.4 (the lower bound a/(log λ √(log log λ))) and §7.1 (quasiconformal change of variables);
    - §6: Lemma 6.1 (the basis e_j and the numbers A_{jN}), Theorem 6.1 (the polynomials P_N, without constant term),
      §6.1 with (6.2)–(6.3) (the entire function E), and §6.2 (the radius condition δ_N M_N < κ_N, lines 1505–1550).
- Answer, with the scope of `targets/quasisymmetry-scale/AUDIT.md` (coordinator's verdict, 2026-12-07 15:49 PT): **N083 is
  PARTIAL.**
  - Question (b), "can the bound C/log λ hold on the wavelength scale r ∼ λ^{−1/2}?", is answered YES for every
    c ∈ (0, j_{0,1}): Theorem A (and Theorem A′ for each smaller radius).
  - Question (a), the slowest admissible rate of decay of the radii, is open: radii c/n with c ≥ j_{0,1}, and radii much larger
    than λ^{−1/2}.
  - The abstract, §1.5 (Scope) and §8 (Open questions) all say this.
  - Proved:
    - Theorem A and Theorem A′: new as far as we can tell.
    - Proposition B: folklore. Corollary B′ (only for r ≤ π/2) and Lemma C: elementary consequences.
    - Lemma 5.3, Propositions 7.1 and 7.2: proved here; beyond the verified list (see below).
- Paper: `main.tex` / `main.pdf`, **14 pp.**, titled "Logarithmic sign asymmetry of spherical harmonics at the wavelength
  scale" (`main.tex` md5 dca18737d18801b4c9b54360b8f1b478, `main.pdf` md5 4cdf7bc9c38d9ebf7e6c10164b0eed8f).
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or email. The PDF
    Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty. hyperref is loaded with `hidelinks` and
    `hypertexnames=false`. The preamble is that of `paper/disc-capacity/main.tex`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording.
  - Structure:
    - §1: the question (verbatim quote), its precise form (Questions (a) and (b)), the results (Theorems A, A′, Proposition B,
      Lemma C), method and relation to earlier work, scope, organization;
    - §2: notation (stereographic coordinate, cap areas, Legendre polynomials, Mehler–Heine);
    - §3: the map T_n (Definition 3.1, Lemma 3.3), the integral formula (Lemma 3.5), the kernel bound (Lemma 3.8),
      Remarks 3.9 (classical context) and 3.10 (the examples of NPS);
    - §4: proof of Theorem A (Lemmas 4.1–4.3, parameters (R1)–(R3) and (N1)–(N4), Proposition 4.8, Corollary 4.11,
      Remarks 4.12 and 4.13);
    - §5: proof of Theorem A′, Remarks 5.1–5.2, Lemma 5.3;
    - §6: proofs of Proposition B, Corollary B′ and Lemma C; Remark 6.1;
    - §7: the range c ≥ j_{0,1}: Proposition 7.1, Proposition 7.2 with the b ≡ 0 caveat, and a heuristics subsection that
      begins "Nothing in this subsection is proved";
    - §8: open problems (Problems 1–3);
    - Appendix A: numerical evidence (Table 1).
- Written from `targets/quasisymmetry-scale/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md` and `blind_statements.md`.
  - The proof of Theorem A follows the constructor (§§2–4: its Lemmas 2.1–2.3 are Lemmas 3.3, 3.5, 3.8 here; its Lemmas
    3.1–3.3 are Lemmas 4.1–4.3; its Steps 2a–2c are Steps 1–3 of Proposition 4.8). Every constant was re-derived. The
    construction is written for an arbitrary radius r ≤ c/n and scaling parameter 1 < ρ ≤ ½ log n (Corollary 4.11:
    ratio ≤ (1+ε²)(ρ+1)/ρ²). Theorem A takes r = c/n and ρ = (log n)/8 (16.16/log n ≤ 17/log n); Theorem A′ takes
    ρ = ½ log n (2.53/log n ≤ 3/log n), which is the per-radius form found by the blind reconstruction.
  - Proposition B(i) is proved by the strong maximum principle and Green's second identity against Z = P_n(cos ϑ), as in the
    blind reconstruction but without its ODE-uniqueness step. B(ii), ϑ_{n,1} < j_{0,1}/(n+½), is the blind's Sturm
    comparison, written as a Wronskian argument for √(sin ϑ) P_n(cos ϑ) and √ϑ J_0((n+½)ϑ). The constructor's appeal to
    Cheng's comparison theorem is not used.
  - Lemma C is the constructor's Lemma 6.1 (hypothesis on B(x, 2s), conclusion on B(y, s)), stated for every δ ≥ 0.
  - The hostile fixes:
    - F1: Corollary 4.11 states u ≢ 0 and proves it from u(−ε) ≤ −µ/16, which uses ρ > 1;
    - F2: the constructor's Remark 3 (size of u_n and doubling) is Remark 4.13, titled "heuristic, not used", whose first
      sentence says that it is not proved;
    - F3: Lemma C is stated and proved for every s ∈ (ϑ_{n,1}, π]; the case 2s > π is treated separately;
    - F4: constraint (ii) is Proposition 7.2, a precise statement whose conclusion is b ≡ 0. The paragraph after it says that
      b ≡ 0 is allowed and that the proposition does not say that a nonzero limit must fail to be smooth. The informal
      corollary is not stated;
    - F5: Bauer [Ba1, Ba2], Bauer–Peschl [BP], Bauer–Ruscheweyh [BR] and Vekua [Ve] for the classical background of the
      integral formula (§1.4 and Remark 3.9); Muirhead–Wigman [MW] as the closest known result, which neither implies nor
      is implied by Theorem A (§1.4); Wang [Wa] as an unrefereed preprint with a contour deformation in another setting;
    - F7 (the blind statement Q3 had the radii of Lemma 6.1 backwards): Lemma C has the correct order. Remark 6.1 adds that
      the radii cannot be interchanged, supported by the computation (f) of Appendix A.
  - The blind's fix for Corollary B′ is applied: Corollary B′ is stated only for 0 < r ≤ π/2, and the proof uses r ≤ π/2 to
    compute the distance from y₀ to the great circle.
  - The constructor's Remark 2 (every r ≤ c/n, with u_n depending on r, ratio ≤ 17/log n) is contained in Theorem A′.
- Not claimed:
  - one function for all radii r ≤ c/n at once, as in the wording of the blind statement Q1. This is false by Lemma 5.3. The
    paper has Theorem A′ (u depends on r) and Remark 5.2 (one function for all radii in [r/K, r], constant 2K + o(1));
  - the constructor's missing lemma (V / L_K) and its evidence for it. They appear only in the heuristics subsection §7.3
    and in Problem 1;
  - the constructor's informal corollary of constraint (ii) ("the off-vein limit must be non-smooth").

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`, that is, the hostile audit together with the blind
reconstruction. "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [NPS, §7.2]; the footnote of p. 3; [NPS, Theorem 1.4] | from the source (`data/src/P034/main.tex`, lines 1602–1624 and 201–206) |
| §1.2 | Questions (b) (wavelength scale, C/log λ, caps centred at zeros, r_i√λ_i ∈ [1/K, K]) and (a) (slowest rate of decay); f ≢ 0 is part of "eigenfunction"; a nonzero eigenfunction takes positive values near each zero | faithful reading (as in `NOTE.md`); the remark on positive values near zeros is elementary (maximum principle and unique continuation) |
| Thm A | 0 < c < j_{0,1}, n ≥ n₀(c): u_n ∈ H_n, u_n ≢ 0, u_n(𝐧) = 0, ratio(u_n, B(𝐧, c/n)) ≤ 17/log n ≤ 35/log λ_n; constants independent of c | NEW as far as we can tell; verified (hostile; blind Q1; coordinator's verdict). The proof follows the constructor with F1 |
| Thm A′ | Same n₀(c); for every r ∈ (0, c/n] some u (depending on n and r) with ratio(u, B(𝐧, r)) ≤ 3/log n ≤ 7/log λ_n | NEW as far as we can tell; verified (blind Q1; coordinator's verdict). The derivation from Corollary 4.11 with ρ = ½ log n is the paper's |
| Prop. B | (i) f ≢ 0 is not ≤ 0 on B(x, s) for s > ϑ_{n,1}; optimal. (ii) ϑ_{n,1} < j_{0,1}/(n+½) < j_{0,1}λ_n^{−1/2} | folklore; verified (hostile; blind Q2). The written proofs follow the blind reconstruction (Green's identity; Sturm comparison, written with a Wronskian), without its ODE-uniqueness step |
| Cor. B′ | 0 < r ≤ π/2: if {f > 0} ∩ B(x, r) lies in the w/2-neighbourhood of a diameter and ½(r − w/2) > ϑ_{n,1}, then f ≡ 0; in particular if w ≤ r and r ≥ 4j_{0,1}/(n+½) | elementary; verified with the restriction r ≤ π/2 (blind Q2; coordinator). The "in particular" clause is an immediate consequence of Prop. B(ii) |
| Lemma C | f ≢ 0, ϑ_{n,1} < s ≤ π, ratio(f, B(x, 2s)) ≤ δ ⇒ a zero y ∈ B(x, s) with ratio(f, B(y, s)) ≤ 4δ | elementary; verified (constructor's Lemma 6.1; blind Q3 corrected; hostile F3 for all s ≤ π) |
| Def. 3.1, Lemma 3.3 | T_n[p]; z^jF_{n,j}(\|z\|²/(1+\|z\|²)) = (j!(n−j)!/(n+j)!) P_n^{(j)}(x₃)(x₁+ix₂)^j; T_n[p] ∈ H_n | classical; verified (hostile, DLMF identities). Checked numerically (Appendix A(a)) |
| Lemma 3.5 | T_n[p](z) = 2Re p(z) − p(0)P_n(cos ϑ) − 2Re ∫_γ R_z′(t)p(t) dt, R_z(t) = P_n((1−\|z\|²+2tz̄)/(1+\|z\|²)), any path | classical in substance (Vekua); verified (hostile; blind). Checked numerically (Appendix A(b)) |
| Lemma 3.8 | \|P_n′(1+w)\| ≤ (λ_n/2)I₀(2√(λ_n\|w\|/2)); \|R_z′(t)\| ≤ λ_n\|z\|I₀(2√(λ_n\|z\|\|t−z\|)) | verified (hostile; constructor's Lemma 2.3). Checked numerically (Appendix A(c)) |
| Remark 3.9 | Riemann function 𝓡(z, w; z₀, w₀) = P_n(1 − 2(z−z₀)(w−w₀)/((1+zw)(1+z₀w₀))), R_z(t) = 𝓡(t, 0; z, z̄); Bauer–Peschl | interpretive; the explicit Riemann function is BEYOND (not used) |
| Remark 3.10 | u = e^{−e^R} Re f_N (N = n, r_N replaced by ρ, δ_N = 2 tan(r/2)); NPS need δ_N M_N < κ_N, M_N ≳ Σ\|α_j\| ≥ max_{\|w\|=1}\|P_N\| ≥ exp(N^{c′}) | the identification is verified (constructor's Remark 4; hostile). The description of the NPS radius condition was checked against the source (lines 1505–1550); the bound exp(N^{c′}) is BEYOND as written |
| Lemmas 4.1–4.3 | NPS function E; \|F_R\| ≤ κ_R + b_R; \|φ_j\| ≤ 3(27/(16 log j))^j for j ≥ j₀(R) | verified (hostile; constructor's Lemmas 3.1–3.3) |
| §4.2–4.4, Prop. 4.8, Cor. 4.11 | (R1)–(R3), (N1)–(N4); u ≤ −µ/16 off the rescaled half-strip H; u ≢ 0; ratio ≤ (1+ε²)(ρ+1)/ρ² for 1 < ρ ≤ ½ log n and every r ≤ c/n | verified (hostile, every constant; blind Q1). Written for general (r, ρ) as in the blind's per-radius version |
| Remark 4.12 | Role of c < j_{0,1} (background −P_n(cos ϑ)) | interpretive; content as in the hostile audit |
| Remark 4.13 | Size of u_n, about exp(e^R n^{1/8}) on the cap; cancellation factor 10^{21}–10^{37} in the experiments | heuristic, labelled "heuristic, not used" (F2); the numbers are from Appendix A |
| Remark 5.1 | ratio ≤ (1+η)/((1−η) log n) for n ≥ n₀(c, η) | BEYOND |
| Remark 5.2 | One u for all r′ ∈ [r/K, r], ratio ≤ (2K + o(1))/log n | BEYOND in this form (the blind's "one u covers [c/(8n), c/n] within 17/log n" is essentially the case K = 8) |
| Lemma 5.3 | Fixed u ≢ 0 with u(𝐧) = 0: ratio(u, B(𝐧, r)) → ½ as r → 0 | BEYOND as written (the blind reconstruction states it at a regular zero; the paper proves it at every zero via the leading homogeneous term Re(αz^k)) |
| Remark 6.1 | Centring costs factors 2 and 4 beyond 2j_{0,1}/(n+½); the radii in Lemma C cannot be interchanged (−P_n, s = 1.01ϑ_{n,1}: ratio ≈ 0.02 on B(𝐧, s), > 0.49 on every B(y, 2s), n ∈ {20, 50, 200}) | the first part is elementary; the second part is numerical evidence (Appendix A(f); the blind's zonal counterexample to Q3) |
| Prop. 7.1 | For c > j_{0,1} the construction of §4 (any a ≥ a₁, R ≥ R₁(a), ρ_n → ∞) has u_n > 0 on the annulus y₁/n ≤ ϑ ≤ y₂/n off the rescaled half-strip, and lim inf ratio ≥ (y₂² − y₁²)/c² | BEYOND (the failure beyond j_{0,1} is predicted by the constructor and seen numerically in the hostile audit; this statement and proof are the paper's) |
| Prop. 7.2 | K > j_{0,1}, V null and relatively closed, F_n = M_n^{−1} f_n ∘ Ψ_n with \|{F_n > 0}\| → 0 and F_n → b locally uniformly off V, b ∈ C²(B_K), Δb + b = 0 ⇒ b ≡ 0; followed by the caveat on b ≡ 0 | the content is the constructor's constraint (ii), VALID WITH FIXES (hostile, F4). The precise statement and the written proof (strong maximum principle and Green identity against J₀(\|y\|)) are BEYOND |
| §7.3 | Slit disc (J_{1/2}, K < π), sectors (j_{m/2,1}), superpositions | heuristic; the subsection begins "Nothing in this subsection is proved" |
| §8, Problems 1–3 | Radii K/n with K ≥ j_{0,1}; radii with n r_n → ∞; a lower bound a(c)/log n at the wavelength scale | open (coordinator's verdict, constructor §6). Problem 3 and the remark after it are the paper's formulation |
| Appendix A | Identities (a)–(f) and Table 1 (surrogate F(ζ) = exp(e^R(e^ζ − 1)), n = 480, 600, 1000) | evidence only; the n = 600 and n = 1000 rows certify the sign at each grid point in ball arithmetic and agree with the hostile audit's numbers |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Remark 3.9: the explicit Riemann function 𝓡(z, w; z₀, w₀) = P_n(1 − 2(z−z₀)(w−w₀)/((1+zw)(1+z₀w₀))) of
   (1+zw)²G_{zw} + n(n+1)G = 0, and R_z(t) = 𝓡(t, 0; z, z̄). Not used in any proof.
2. Remark 3.10: M_N is at least a constant multiple of Σ_j|α_j|, and max_{|w|=1}|P_N(w)| ≥ exp(N^{c′}) for some c′ > 0 and
   all large N; hence the radii of [NPS] decay at least like exp(−N^{c′}). The same claim, in words, is in §1.4.
3. Remark 5.1: for every η ∈ (0, 1), ratio ≤ (1+η)/((1−η) log n) for n ≥ n₀(c, η), via |φ_j| ≤ 3(θ/log j)^j for
   j ≥ j₀(R, θ), θ = (1−η/2)/(1−η), ρ = (1−η) log n, and the tail bound (3/η)(1−η/2)^n.
4. Remark 5.2: one function for all radii r′ ∈ [r/K, r], with ratio ≤ (1+ε′²)(ρ′+1)/ρ′² and ρ′ ≥ ρ cos²(r/2)/K, hence
   (2K + o(1))/log n uniformly in r ≤ c/n.
5. Lemma 5.3: ratio(u, B(𝐧, r)) → ½ as r → 0 for every fixed u ∈ H_n, u ≢ 0, u(𝐧) = 0 (at every zero, not only regular ones).
6. Proposition 7.1 and its proof: Steps 1–3 of Proposition 4.8 do not use (R1), (R3), (N3), (N4); the bound for
   |u_n + P_n(cos ϑ)| off the half-strip; the choice of a₁ and R₁(a); the lower bound (y₂² − y₁²)/c² for the lim inf of the
   ratio (with y₁ < y₂ < min{c, j_{0,2}}).
7. Proposition 7.2: the precise formulation (V relatively closed and null, convergence locally uniform off V, b ∈ C²(B_K)
   solving Δb + b = 0 on B_K) and its proof. Also the sentence after it that the conclusion b ≡ 0 is consistent with the
   hypotheses, for instance when M_n is the maximum of |f_n| on the cap and this maximum is attained near V.
8. Corollary B′, the "in particular" clause: w ≤ r and r ≥ 4j_{0,1}/(n+½) imply ½(r − w/2) ≥ r/4 > ϑ_{n,1}.
9. Lemma C for δ ≥ ¼ (trivial for the ratio; the existence of the zero y ∈ B(x, s) uses only Proposition B(i)), and the case
   2s > π (B(x, 2s) = S², quotient 1/sin²(s/2) < 2).
10. Remark 6.1, the last sentence: the numerical comparison (Appendix A(f)), which is evidence, not proof.
11. Problem 3 and the remark after it: Theorem A′ would make such a bound sharp up to the constant; the footnote bound of [NPS]
    applies below (λ log log λ)^{−1/2}.

## References
Twelve items. Each was checked against a primary source (DOI record, zbMATH record, or the arXiv PDF).
- [NPS]: Crossref, doi:10.1353/ajm.2005.0030: Amer. J. Math. 127 (2005), no. 4, 879–910. Content checked against
  `data/src/P034/main.tex` and `data/pdf/P034.txt` (the quote, the footnote on p. 3, Theorem 1.4, §6, §7.1, §7.2).
- [DF]: Crossref, doi:10.1007/BF01393691: Invent. Math. 93 (1988), no. 1, 161–183. Cited only as in [NPS, §7.2].
- [Na]: Crossref, doi:10.5802/aif.1256: Ann. Inst. Fourier (Grenoble) 41 (1991), no. 1, 259–265. Cited only as in
  [NPS, §7.2].
- [Ba1]: zbMATH Zbl 0173.08901: Bonn. Math. Schr. 23 (1965), 98 pp.
- [Ba2]: Crossref, doi:10.1515/crll.1966.221.48 and doi:10.1515/crll.1966.221.176: J. Reine Angew. Math. 221 (1966),
  48–84 (Teil I) and 176–196 (Teil II).
- [BP]: zbMATH Zbl 0162.15801: Bayer. Akad. Wiss. Math.-Natur. Kl. Sitzungsber. 1965, 113–146 (1966).
- [BR]: Crossref, doi:10.1007/BFb0103468 (1980); the series volume, Lecture Notes in Mathematics 791, was checked on zbMATH.
- [Ve]: zbMATH Zbl 0146.34301: North-Holland Series in Applied Mathematics and Mechanics 1, Amsterdam, 1967.
- [Sz]: zbMATH Zbl 0305.42011: 4th ed., AMS Colloquium Publications 23, Providence, RI, 1975. §3.3 (zeros) and Theorem 8.1.1
  (Mehler–Heine) are cited by number from the verified documents; they were not checked against the book.
- [DLMF]: the cited formulas 15.9.7, 14.3.1, 14.6.1, 14.9.3 and 15.10.1 were checked on the saved pages, kept in /tmp only.
  §15.2 is cited only for the definition of the hypergeometric series. Release 1.2.8 of 2026-09-15 is from the page footer.
- [MW]: arXiv:2604.22567v2 [math.PR], 21 May 2026 (checked on the arXiv PDF, kept in /tmp only). The paper describes its
  Proposition 5.4(b) as a sign imbalance of a fixed, not centred, kind at radii between C/√λ and λ^{−1/4}/C, as in the
  hostile audit.
- [Wa]: arXiv:2609.11444v2 [math.AP], 22 Sep 2026 (checked on the arXiv PDF, kept in /tmp only); harmonic functions in
  ℝ^n, n ≥ 3. Cited as an unrefereed preprint.

## Reproducibility (`code/`)
All scripts run single-threaded (mpmath, python-flint, numpy, scipy, sympy). Each output file is next to its script. The
directory is 76 KB.
- `code/check_transmutation.py` (output `check_transmutation_output.txt`): Lemma 3.3 against the Ferrers function
  expression and the eigenvalue equation (finite differences), Lemma 3.5 along straight and deformed paths, and the kernel
  bound of Lemma 3.8.
- `code/independent_checks.py`, with the subcommands:
  - `lemma21`, `lemma22`, `lemma23` (output `independent_lemmas_output.txt`, about 30 s in total): Appendix A(a)–(c);
  - `p3` (output `independent_p3_output.txt`): Appendix A(d), property (P3);
  - `terms` (output `independent_terms_output.txt`): Appendix A(e), the three terms of (4.6) at n = 400;
  - `q3` (output `independent_q3_output.txt`, about 5 min): Appendix A(f), Remark 6.1;
  - `sign 600 2.5 ...` and `sign 1000 3.0 ...` (outputs `independent_sign600_output.txt`, `independent_sign1000_output.txt`):
    the n = 600 and n = 1000 rows of Table 1, in ball arithmetic.
- `code/demo_sign_pattern.py` (output `demo_sign_pattern_output.txt`): the n = 480 rows of Table 1 (70 digits).
- The scripts were adapted from `targets/quasisymmetry-scale/code_A/` and `code_audit/`. Only comments and docstrings were
  changed. One printed label in `lemma22` was renamed, and that output was regenerated: all numbers are identical.
  Evidence only.

## Status
**Awaiting paper audits.** Draft complete: 14 pp., builds cleanly, author line and PDF metadata as required, fixes F1–F5
and the restriction r ≤ π/2 in Corollary B′ applied. Weakened or restricted relative to the constructor: Corollary B′ only
for r ≤ π/2; constraint (ii) only in the precise form of Proposition 7.2, which allows b ≡ 0; the size and doubling remark
is labelled heuristic; "one function for all radii at once" is not claimed (it is false by Lemma 5.3), and Theorem A′ and
Remark 5.2 are stated instead.
