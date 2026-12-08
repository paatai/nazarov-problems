# Status — paper/quasisymmetry-scale

- Target: quasisymmetry-scale (P034-Q3; problem N083).
  - The question is §7.2, "At which scale does quasisymmetry break?", of Nazarov, Polterovich and Sodin, *Sign and area in
    nodal geometry of Laplace eigenfunctions* (arXiv:math/0402412v2; Amer. J. Math. 127 (2005)).
  - Every number cited from [NPS] is a printed number of arXiv:math/0402412v2, and the bibliography entry says so. The
    numbering and pagination of the journal version were not checked.
  - The paper quotes §7.2 verbatim from p. 31 of arXiv v2 (checked against the source in `data/src/P034/`).
  - Also taken from arXiv v2 and checked there:
    - Theorem 1.4 (the lower bound a/(log λ √(log log λ))), with its hypotheses λ ≥ 3 and, by footnote 1 on p. 2, radius
      less than the injectivity radius;
    - footnote 2 on p. 3 (the bound a/log λ on discs of radius less than (λ log log λ)^{−1/2});
    - §7.1 (quasiconformal change of variables);
    - §6: Lemma 6.6 (the basis e_j and the numbers A_{jN}), Theorem 6.1 (the polynomials without constant term, written
      𝒫_N in the paper), §6.1 with (6.3)–(6.4) (the entire function E; (6.5) is the Cauchy transform), and §6.2 (the
      definition of M_N and the radius condition δ_N M_N < κ_N).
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
    - Lemma 5.3, Propositions 7.1 and 7.2: proved here; beyond the list verified before the paper, and checked by both paper
      audits (see below).
- Paper: `main.tex` / `main.pdf`, revision 1, **14 pp.**, titled "Logarithmic sign asymmetry of spherical harmonics at the
  wavelength scale" (`main.tex` md5 027c8ed299e0a01dd2da715c4b7311a7, `main.pdf` md5 07bde101451d1d5464130e435bb4b66d).
  - Revision 0 had `main.tex` md5 dca18737d18801b4c9b54360b8f1b478 and `main.pdf` md5 4cdf7bc9c38d9ebf7e6c10164b0eed8f,
    also 14 pp. The changes are listed fix by fix in `REVISIONS.md`.
  - The author line is "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), with no affiliation, address or email. The PDF
    Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty. hyperref is loaded with `hidelinks` and
    `hypertexnames=false`. The preamble is that of `paper/disc-capacity/main.tex`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered
    Acknowledgments subsection), in the required wording; revision 1 left it unchanged.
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
      the proposition does not say that the limit off V is nonzero, so it does not force that limit to be singular across
      V, and that b ≡ 0 is allowed (wording of revision 1). The informal corollary is not stated;
    - F5: Bauer [Ba1, Ba2], Bauer–Peschl [BP], Bauer–Ruscheweyh [BR] and Vekua [Ve] for the classical background of the
      integral formula (§1.4 and Remark 3.9); Muirhead–Wigman [MW] as the closest known result, which neither implies nor
      is implied by Theorem A (§1.4); Wang [Wa] as an unrefereed preprint with a contour deformation in another setting;
    - F7 (the blind statement Q3 had the radii of Lemma 6.1 backwards): Lemma C has the correct order. Since revision 1,
      Remark 6.1 proves that the radii cannot be interchanged, even with a larger constant; the computation (f) of
      Appendix A is kept as an example.
  - The blind's fix for Corollary B′ is applied: Corollary B′ is stated only for 0 < r ≤ π/2, and the proof uses r ≤ π/2 to
    compute the distance from y₀ to the great circle. Since revision 1 the paraphrases of Corollary B′ in §6 and §7.2 also
    require r ≤ π/2.
  - The constructor's Remark 2 (every r ≤ c/n, with u_n depending on r, ratio ≤ 17/log n) is contained in Theorem A′.
- Not claimed:
  - one function for all radii r ≤ c/n at once, as in the wording of the blind statement Q1. This is false by Lemma 5.3. The
    paper has Theorem A′ (u depends on r) and Remark 5.2 (one function for all radii in [r/K, r], constant 2K + o(1));
  - the constructor's missing lemma (V / L_K) and its evidence for it. They appear only in the heuristics subsection §7.3
    and in Problem 1;
  - the constructor's informal corollary of constraint (ii) ("the off-vein limit must be non-smooth");
  - anything at c = j_{0,1}: Problem 1 includes K = j_{0,1}, and no sketch for that case is in the paper.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`, that is, the hostile audit together with the blind
reconstruction. "BEYOND" means beyond that verified list. Both paper audits checked every BEYOND item
(`AUDIT_paper_1.md` §2, `AUDIT_paper_2.md` §6) and found each correct or fixed.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [NPS, §7.2]; footnote 2 on p. 3; [NPS, Theorem 1.4] with its hypotheses λ ≥ 3 and radius below the injectivity radius (footnote 1 on p. 2) | from arXiv v2 (p. 31; pp. 2–3), checked against the source in `data/src/P034/`; the two hypotheses were added in revision 1 (audit 1 C4) |
| §1.2 | Questions (b) (wavelength scale, C/log λ, caps centred at zeros, r_i√λ_i ∈ [1/K, K]) and (a) (slowest rate of decay); f ≢ 0 is part of "eigenfunction"; a nonzero eigenfunction takes positive values near each zero | faithful reading (as in `NOTE.md`); the remark on positive values near zeros is elementary (maximum principle and unique continuation) |
| Thm A | 0 < c < j_{0,1}, n ≥ n₀(c): u_n ∈ H_n, u_n ≢ 0, u_n(𝐧) = 0, ratio(u_n, B(𝐧, c/n)) ≤ 17/log n ≤ 35/log λ_n; constants independent of c | NEW as far as we can tell; verified (hostile; blind Q1; coordinator's verdict). The proof follows the constructor with F1 |
| Thm A′ | Same n₀(c); for every r ∈ (0, c/n] some u (depending on n and r) with ratio(u, B(𝐧, r)) ≤ 3/log n ≤ 7/log λ_n | NEW as far as we can tell; verified (blind Q1; coordinator's verdict). The derivation from Corollary 4.11 with ρ = ½ log n is the paper's |
| Prop. B | (i) f ≢ 0 is not ≤ 0 on B(x, s) for s > ϑ_{n,1}; optimal. (ii) ϑ_{n,1} < j_{0,1}/(n+½) < j_{0,1}λ_n^{−1/2} | folklore; verified (hostile; blind Q2). The written proofs follow the blind reconstruction (Green's identity; Sturm comparison, written with a Wronskian), without its ODE-uniqueness step |
| Cor. B′ | 0 < r ≤ π/2: if {f > 0} ∩ B(x, r) lies in the w/2-neighbourhood of a diameter and ½(r − w/2) > ϑ_{n,1}, then f ≡ 0; in particular if w ≤ r and r ≥ 4j_{0,1}/(n+½) | elementary; verified with the restriction r ≤ π/2 (blind Q2; coordinator). The "in particular" clause is an immediate consequence of Prop. B(ii). Since revision 1 the paraphrases in §6 and §7.2 also require r ≤ π/2 (audit 1 P3, audit 2 M5) |
| Lemma C | f ≢ 0, ϑ_{n,1} < s ≤ π, ratio(f, B(x, 2s)) ≤ δ ⇒ a zero y ∈ B(x, s) with ratio(f, B(y, s)) ≤ 4δ | elementary; verified (constructor's Lemma 6.1; blind Q3 corrected; hostile F3 for all s ≤ π) |
| Def. 3.1, Lemma 3.3 | T_n[p]; z^jF_{n,j}(\|z\|²/(1+\|z\|²)) = (j!(n−j)!/(n+j)!) P_n^{(j)}(x₃)(x₁+ix₂)^j; T_n[p] ∈ H_n | classical; verified (hostile, DLMF identities). Checked numerically (Appendix A(a)) |
| Lemma 3.5 | T_n[p](z) = 2Re p(z) − p(0)P_n(cos ϑ) − 2Re ∫_γ R_z′(t)p(t) dt, R_z(t) = P_n((1−\|z\|²+2tz̄)/(1+\|z\|²)), any path | classical in substance (Vekua); verified (hostile; blind). Checked numerically (Appendix A(b)) |
| Lemma 3.8 | \|P_n′(1+w)\| ≤ (λ_n/2)I₀(2√(λ_n\|w\|/2)); \|R_z′(t)\| ≤ λ_n\|z\|I₀(2√(λ_n\|z\|\|t−z\|)) | verified (hostile; constructor's Lemma 2.3). Checked numerically (Appendix A(c)) |
| Remark 3.9 | Riemann function 𝓡(z, w; z₀, w₀) = P_n(1 − 2(z−z₀)(w−w₀)/((1+zw)(1+z₀w₀))), R_z(t) = 𝓡(t, 0; z, z̄); Bauer–Peschl | interpretive; not used. The explicit Riemann function is BEYOND; both paper audits checked it symbolically for n ≤ 5, and revision 1 adds the analytic-continuation reason (audit 1 O2) |
| Remark 3.10 | u = e^{−e^R} Re f_N (N = n, with R and r_N replaced by R and ρ, δ_N = 2 tan(r/2)); NPS need δ_N M_N < κ_N; M_N ≥ (1 − 2/(N+1)) Σ\|α_j\| ≥ ½ max_{\|w\|=1}\|𝒫_N(w)\| and \|𝒫_N(1)\| ≥ exp(N^{c′}) | the identification is verified (constructor's Remark 4; hostile). The bounds are block M4 of paper audit 2, checked there against the NPS source; they are in the paper since revision 1, with Lemma 6.6 and the notation 𝒫_N (audit 2 M4 and P3; C2 of both audits) |
| Lemmas 4.1–4.3 | NPS function E ([NPS, (6.3), (6.4)]); \|F_R\| ≤ κ_R + b_R; \|φ_j\| ≤ 3(27/(16 log j))^j for j ≥ j₀(R) | verified (hostile; constructor's Lemmas 3.1–3.3). The equation numbers were corrected in revision 1 (C1 of both audits) |
| §4.2–4.4, Prop. 4.8, Cor. 4.11 | (R1)–(R3), (N1)–(N4); u ≤ −µ/16 off the rescaled half-strip H; u ≢ 0; ratio ≤ (1+ε²)(ρ+1)/ρ² for 1 < ρ ≤ ½ log n and every r ≤ c/n | verified (hostile, every constant; blind Q1). Written for general (r, ρ) as in the blind's per-radius version |
| Remark 4.12 | Role of c < j_{0,1} (background −P_n(cos ϑ)); failure for c > j_{0,1} in the parameter range of Prop. 7.1 | interpretive; content as in the hostile audit |
| Remark 4.13 | Size of u_n, about exp(e^R n^{1/8}) on the cap; cancellation factor 10^{21}–10^{37} in the experiments | heuristic, labelled "heuristic, not used" (F2); the numbers are from Appendix A |
| Remark 5.1 | ratio ≤ (1+η)/((1−η) log n) for n ≥ n₀(c, η) | BEYOND; a correct sketch according to both paper audits. Revision 1 states the changes in (N1) and (N4) (audit 2 O3) |
| Remark 5.2 | One u for all r′ ∈ [r/K, r], ratio ≤ (2K + o(1))/log n | BEYOND in this form (the blind's "one u covers [c/(8n), c/n] within 17/log n" is essentially the case K = 8); correct according to both paper audits |
| Lemma 5.3 | Fixed u ≢ 0 with u(𝐧) = 0: ratio(u, B(𝐧, r)) → ½ as r → 0 | BEYOND as written (the blind reconstruction states it at a regular zero; the paper proves it at every zero via the leading homogeneous term Re(αz^k)); correct according to both paper audits |
| Remark 6.1 | Centring costs factors 2 and 4 beyond 2j_{0,1}/(n+½); the radii in Lemma C cannot be interchanged, even with a larger constant: for f = −P_n(⟨𝐧,·⟩), ratio(f, B(𝐧, s)) → 0 as s ↓ ϑ_{n,1}, while ratio(f, B(y, 2s)) ≥ m_n > 0 for every zero y; example s = 1.01ϑ_{n,1}, n ∈ {20, 50, 200}: about 0.02 against > 0.49 | the first part is elementary. The proof of the second part is audit 1's block P1 merged with audit 2's block M3 (revision 1); the example is numerical evidence (Appendix A(f)) |
| Prop. 7.1 | For c > j_{0,1} the construction of §4 (any a ≥ a₁, R ≥ R₁(a), ρ_n → ∞) has u_n > 0 on the annulus y₁/n ≤ ϑ ≤ y₂/n off the rescaled half-strip, and lim inf ratio ≥ (y₂² − y₁²)/c² | BEYOND (the failure beyond j_{0,1} is predicted by the constructor and seen numerically in the hostile audit; this statement and proof are the paper's); correct according to both paper audits. Since revision 1, §1.3, Remark 4.12, §7.1 and §8 refer to it only within its parameter range (audit 1 P5, O5; audit 2 S1) |
| Prop. 7.2 | K > j_{0,1}, V null and relatively closed, F_n = M_n^{−1} f_n ∘ Ψ_n with \|{F_n > 0}\| → 0 and F_n → b locally uniformly off V, b ∈ C²(B_K), Δb + b = 0 ⇒ b ≡ 0; followed by the remark that it does not say that the limit off V is nonzero, and that b ≡ 0 is allowed | the content is the constructor's constraint (ii), VALID WITH FIXES (hostile, F4). The precise statement and the written proof (strong maximum principle and Green identity against J₀(\|y\|)) are BEYOND; correct according to both paper audits. The sentence after it was rewritten in revision 1 (audit 1 P2, audit 2 M1) |
| §7.3 | Slit disc (J_{1/2}, K < π), sectors (j_{m/2,1}), superpositions | heuristic; the subsection begins "Nothing in this subsection is proved". Revision 1 corrects the reference to Prop. B to "every cap of radius larger than ϑ_{n,1}" (audit 1 P4, audit 2 M2) |
| §8, Problems 1–3 | Radii K/n with K ≥ j_{0,1}; radii with n r_n → ∞; a lower bound a(c)/log n at the wavelength scale | open (coordinator's verdict, constructor §6). Problem 3 and the remarks after Problems 1 and 3 are the paper's formulation. Since revision 1 these remarks use Prop. 7.1 only for K > j_{0,1} and Theorem A′ only for c < j_{0,1} (audit 1 P5, S1; audit 2 S1, S2) |
| Appendix A | Identities (a)–(f) and Table 1 (surrogate F(ζ) = exp(e^R(e^ζ − 1)), n = 480, 600, 1000) | evidence only; the n = 600 and n = 1000 rows certify the sign at each grid point in ball arithmetic and agree with the hostile audit's numbers |

## Statements beyond the verified list (checked by both paper audits)
1. Remark 3.9: the explicit Riemann function 𝓡(z, w; z₀, w₀) = P_n(1 − 2(z−z₀)(w−w₀)/((1+zw)(1+z₀w₀))) of
   (1+zw)²G_{zw} + n(n+1)G = 0, and R_z(t) = 𝓡(t, 0; z, z̄). Not used in any proof. Both audits: correct (symbolic check for
   n ≤ 5; the analytic-continuation reason is now in the remark).
2. Remark 3.10: M_N ≥ (1 − 2/(N+1)) Σ_j|α_j| ≥ ½ max_{|w|=1}|𝒫_N(w)| for N ≥ 3, and |𝒫_N(1)| ≥ exp(N^{c′}) with
   c′ = 1/(2c₆) for all large N; hence the radii of [NPS] decay at least like exp(−N^{c′}). The same claim, in words, is in
   §1.4. Audit 2: true, with the proof of block M4, which is in the paper since revision 1. Audit 1: correct.
3. Remark 5.1: for every η ∈ (0, 1), ratio ≤ (1+η)/((1−η) log n) for n ≥ n₀(c, η), via |φ_j| ≤ 3(θ/log j)^j for
   j ≥ j₀(R, θ), θ = (1−η/2)/(1−η), ρ = (1−η) log n, and the tail bound (3/η)(1−η/2)^n. Both audits: a correct sketch.
   Revision 1 states that j₀(R, θ) replaces j₀(R) in (N1) and that the tail bound replaces τ_n in (N4).
4. Remark 5.2: one function for all radii r′ ∈ [r/K, r], with ratio ≤ (1+ε′²)(ρ′+1)/ρ′² and ρ′ ≥ ρ cos²(r/2)/K, hence
   (2K + o(1))/log n uniformly in r ≤ c/n. Both audits: correct.
5. Lemma 5.3: ratio(u, B(𝐧, r)) → ½ as r → 0 for every fixed u ∈ H_n, u ≢ 0, u(𝐧) = 0 (at every zero, not only regular ones).
   Both audits: correct.
6. Proposition 7.1 and its proof: Steps 1–3 of Proposition 4.8 do not use (R1), (R3), (N3), (N4); the bound for
   |u_n + P_n(cos ϑ)| off the half-strip; the choice of a₁ and R₁(a); the lower bound (y₂² − y₁²)/c² for the lim inf of the
   ratio (with y₁ < y₂ < min{c, j_{0,2}}). Both audits: correct. Since revision 1 the text uses it only within its parameter
   range.
7. Proposition 7.2: the precise formulation (V relatively closed and null, convergence locally uniform off V, b ∈ C²(B_K)
   solving Δb + b = 0 on B_K) and its proof. Both audits: correct. The sentence after it now says that the proposition does
   not say that the limit off V is nonzero, so it does not force that limit to be singular across V, and that b ≡ 0 holds,
   for instance, if M_n is the maximum of |f_n| on the cap, this maximum is attained near V, and F_n → 0 locally uniformly on
   B_K \ V.
8. Corollary B′, the "in particular" clause: w ≤ r and r ≥ 4j_{0,1}/(n+½) imply ½(r − w/2) ≥ r/4 > ϑ_{n,1}. Both audits:
   correct, under r ≤ π/2.
9. Lemma C for δ ≥ ¼ (trivial for the ratio; the existence of the zero y ∈ B(x, s) uses only Proposition B(i)), and the case
   2s > π (B(x, 2s) = S², quotient 1/sin²(s/2) < 2). Both audits: correct.
10. Remark 6.1, the last part: since revision 1 a proof (the ratio on B(𝐧, s) tends to 0, and ratio(f, B(y, t)) has a
    positive minimum m_n on the compact set {f = 0} × [2ϑ_{n,1}, 2π]), with the numerical comparison of Appendix A(f) as
    an example.
11. Problem 3 and the remark after it: since revision 1, Theorem A′ makes such a bound sharp up to the constant only for
    c < j_{0,1}, and for c ≥ j_{0,1} a matching upper bound is Problem 1; the footnote bound of [NPS] applies below
    (λ log log λ)^{−1/2}, and the footnote is called "mentioned", not "quoted".

## Audit record
- Before the paper: `targets/quasisymmetry-scale/AUDIT.md` (hostile audit, blind reconstruction, coordinator's verdict
  2026-12-07 15:49 PT): PARTIAL.
- Paper audit 1 (`AUDIT_paper_1.md`, first-round md5 0603600fb7bf11befb0df6c78f16ec23; with the re-review section md5 f6c302e95c6d0b080cadf89e15b35ca2; 2026-12-08): **PASS WITH FIXES**. No mathematical
  error. 10 required fixes: S1 (scope), C1–C4 (citation), P1–P5 (presentation). 9 optional suggestions, O1–O9.
- Paper audit 2 (`AUDIT_paper_2.md`, first-round md5 ab9768ee2005e41f1f714e92e1c13396; with the re-review section md5 03518322528fbe0b0e3c59459e8f6867; 2026-12-08): **PASS WITH FIXES**. The main results
  are correct, and every proof and constant was re-derived. 13 required fixes: M1–M5 (mathematical statements in remarks and
  paraphrases), S1–S2 (scope), C1–C3 (citation), P1–P3 (presentation). 3 optional suggestions, O1–O3.
- Revision 1 (2026-12-07 17:20 PT): all 23 required fixes applied, with the auditors' texts. Where both audits address the
  same passage, the paper has one merged text; `REVISIONS.md` lists each fix with its location.
  - Optional suggestions applied: audit 1 O2–O5 and O7, and audit 2 O2–O3. Audit 1 O1 and O6 are covered by audit 2 M4
    and P2, and audit 2 O1 by audit 1 C4.
  - Not applied: audit 1 O8, a pointer into [Sz] that was not checked against the book, and audit 1 O9, the unchecked
    sketch for c = j_{0,1}.
- Pending: confirmation of revision 1 by both paper auditors.

## References
Twelve items. Each was checked against a primary source (DOI record, zbMATH record, or the arXiv PDF).
- [NPS]: Crossref, doi:10.1353/ajm.2005.0030: Amer. J. Math. 127 (2005), no. 4, 879–910. Content checked against
  `data/src/P034/main.tex` and `data/pdf/P034.txt`: the quote on p. 31, footnotes 1 and 2 on pp. 2–3, Theorem 1.4, §6
  (Theorem 6.1, Lemma 6.6, (6.3)–(6.4), §6.2), §7.1 and §7.2. These are the numbers of arXiv:math/0402412v2, and since
  revision 1 the bibliography entry says so.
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
  In revision 1 one docstring of `independent_checks.py` was corrected to "NPS Lemma 6.6"; no code or output changed.
  Evidence only.
- The auditors' scripts are in `code_audit1/` and `code_audit2/`; they were not changed.

## Status
**FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 027c8ed2…, main.pdf md5 07bde101…,
14 pp.). Credit as recorded in `targets/quasisymmetry-scale/AUDIT.md`: Theorems A and A′ new as far as we can tell; Proposition B folklore; question (a)
of NPS §7.2 remains open (N083 PARTIAL). Marked final 2026-12-07 17:30 PT.

(History) Revision 1 was awaiting confirmation of both paper auditors

Revision 1 (14 pp.) applies every required fix of both paper audits (PASS WITH FIXES), merged into one text where they
address the same passage; it builds cleanly, and the author line, the PDF metadata and the acknowledgment line are unchanged.
No statement of a theorem, proposition, lemma or corollary changed. Remarks 3.10 and 6.1 now contain proofs supplied by the
audits, and the remarks around Proposition 7.1, Corollary B′, Theorem A′ and Proposition 7.2 now match the scope of those
statements. Weakened or restricted relative to the constructor (unchanged from revision 0): Corollary B′ only for
r ≤ π/2; constraint (ii) only in the precise form of Proposition 7.2, which allows b ≡ 0; the size and doubling remark is
labelled heuristic; "one function for all radii at once" is not claimed (it is false by Lemma 5.3), and Theorem A′ and
Remark 5.2 are stated instead.
