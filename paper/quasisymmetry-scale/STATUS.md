Curated by Paata Ivanisvili

## Version 2.1 (04:17 PT, 22 December 2026): the preprint of Wang has been read; the paper stays FINAL

One sentence in Section 1.6 said that we have not refereed this preprint. It now says that it is not refereed and that two readers of this project have read the proofs of the theorem. New: the version line and one entry of the bibliography ([N227]).
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.1".
Acknowledgments: standard acknowledgment sentence.
28 pages. `main.tex` md5 `03c5fc439e4421b90dccf1164032de45`, `main.pdf` md5 `74f4ef0976e3d3ede9b3ad4e2373dc47`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `1c7e74e15e1a04de7d245d38cd6a8b14`, `main.pdf` md5 `3ec073d470800b949d4a1bc3f1b25ad2`; its record follows.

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

# Version 2 (kinked backgrounds)

Written 2026-12-08, finished 13:34 UTC by the system clock; the writer performed no git operations. The version-1 record above
(FINAL; `main.tex` 027c8ed2…, `main.pdf` 07bde101…, 14 pp.) is kept as it was. Version 2 edits `main.tex` in place. Revision 1
of version 2 (the fixes from the two version-2 paper audits) is recorded below and in `REVISIONS.md`.

- Paper: `main.tex` / `main.pdf`, **28 pp.**, same title. Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, PDF
  Author "Curated by Paata Ivanisvili", no affiliation, address or e-mail; Creator and Producer empty. The acknowledgment line is
  byte-identical to version 1 and is still the only mention of companies or software agents in the paper, this file,
  `REVISIONS.md` and `code/`.
- Build: four pdflatex passes (in /tmp, then in place; version 2 at 13:19 UTC, revision 1 at 14:06 UTC); no warnings, no
  undefined references, no over- or underfull boxes. Auxiliary files removed.
- md5 (version 2, audited): `main.tex` 8980155f1b81fc4c17b6fa508e216ef5 (1190 lines); `main.pdf`
  62a9038816bc6bf38d777a3aa66d0d2a; 28 pp.
- **md5 (version 2, revision 1; current files): `main.tex` ba78288bd008a1f1d3719bb80039b0c3 (1190 lines); `main.pdf`
  8592ac02a074bf792f73fe5448fa506b; 28 pp.** Revision 1 applies required fixes 1 and 2 of paper audit 2 and optional notes O1
  and O2 of paper audit 1 (`REVISIONS.md`, "Version 2, revision 1"); no statement, proof or constant changes.
- Answer and scope: N083 stays **PARTIAL** (coordinator's verdict on the second pass, `AUDIT.md`, 2026-12-08 04:13 PT). New:
  Question (b_c) (caps of radius c/n centred at a zero, in particular r√λ_n = c, ratio ≤ C/log λ) has a positive answer for
  every c > 0, with C = 8.1k(c) ≍ c (Corollary C); on caps of radius c_n/n with c_n → ∞ the ratio is at most
  4.04 max{1, log log n}/log n → 0 (Corollary D), which is not of the form C/log λ with a fixed C. Open: Question (a) with a
  fixed C on caps of radius much larger than λ^{−1/2}, and the slowest admissible rate of decay. The abstract, §1.7 (Scope)
  and §11 say this.
- Sources: `targets/quasisymmetry-scale/constructor_B.md` (Lemmas 1.1, 1.2, 2.1, Proposition 3.1 and the Remarks after it,
  Lemma 4.1, Theorem B_k, Corollaries C and D, Lemmas 5.1, 5.2, Proposition 5.3, Corollary 5.4, Proposition 5.5, §6),
  `audit_hostile_B.md` (checks of §2, literature of §4, fixes F1–F8 and the cosmetic item of §5), `blind_reconstruction_B.md`
  (W1–W5; statements in `blind_statements_B.md`), and the coordinator's verdict on the second pass in `AUDIT.md`. Scripts from
  `code_B/` and `code_auditB/`.

## Version 2: numbering
| Version 1 | Version 2 |
|---|---|
| Theorems A, A′ (§1.3 "Results") | Theorems A, A′ (§1.3, now "Results below j_{0,1}") |
| — | Theorems B, B_k and Corollaries C, D (new §1.4); Proposition E (new §1.5) |
| Proposition B and Lemma C (stated in §1.3, proved in §6); Corollary B′ (§6) | Proposition 9.1, Corollary 9.2, Lemma 9.3 (stated and proved in §9 only) |
| §1.4 Method, §1.5 Scope, §1.6 Organization | §1.6, §1.7, §1.8 |
| §§2.1–2.2, displays (2.1)–(2.6) | unchanged; new §2.3 with display (2.7) and Lemmas 2.8, 2.9 |
| §§3–5 (Definition 3.1 to Lemma 5.3), Table 1 | unchanged |
| — | §6 The jump function ((6.1)–(6.6), Lemma 6.7, (6.8), (6.9)); §7 Proof of Theorem B ((7.1), (7.2), Proposition 7.3, (7.4), Remark 7.5); §8 Proofs of Theorem B_k and Corollaries C and D (Lemmas 8.1, 8.2, (8.3)–(8.5), Proposition 8.6, Remarks 8.7, 8.8) |
| Remark 6.1 | Remark 9.4 |
| §7 What happens beyond j_{0,1}: Proposition 7.1 (§7.1), Proposition 7.2 (§7.2), Heuristics (§7.3) | §10 Obstructions and heuristics: Proposition 10.1 and new Remark 10.2 (§10.1); new §10.2 (Lemmas 10.3–10.5, proof of Proposition E, Corollary 10.6, Remark 10.7); Proposition 10.8, new Proposition 10.9 and Remark 10.10 (§10.3); Heuristics (§10.4) |
| §8 Open questions, Problems 1, 2, 3 | §11: version-1 Problem 1 (radii K/n with K ≥ j_{0,1}) removed, since Corollary C answers it; Problems 2, 3 are now Problems 1, 2; new Problem 3 |
| Appendix A, (a)–(f) | unchanged; new subsection "The kinked constructions" with (g), (h) and Table 2 |

The letters changed meaning: version-1 Proposition B and Lemma C are now Proposition 9.1 and Lemma 9.3, and in version 2 the
letters B and C denote Theorem B and Corollary C. The version-1 record above and the version-1 audit files use the old numbers.

## Version 2: new results and their sources
"VERIFIED" means in the coordinator's verified list for the second pass (`AUDIT.md`, after hostile audit B and blind
reconstruction B). "Item n" refers to the next list.

| Item (v2 numbering) | Statement | Source | Status |
|---|---|---|---|
| Thm. B | 0 < c < j_{1,1}, n ≥ n₀(c), every r ∈ (0, c/n]: u ∈ H_n, u ≢ 0, u(𝐧) = 0, ratio(u, B(𝐧, r)) ≤ 4.04/log n ≤ 8.1/log λ_n | constructor B §3 | VERIFIED (hostile B; blind B W1). Cosmetic item applied: n log n ≥ 202 is part of (B1) |
| Thm. B_k | k ≥ 1, 0 < c < j_{k,1}, n ≥ n₀(k, c), every r ∈ (0, c/n]: ratio ≤ 4.04k/log n ≤ 8.1k/log λ_n | constructor B §4 | VERIFIED (hostile B; blind B W2); n log n ≥ 202 is part of (B1_k) |
| Cor. C | k(c) = min{k ≥ 1 : j_{k,1} > c} ≤ max{1, ⌈c⌉}; ratio ≤ 4.04k(c)/log n ≤ 8.1k(c)/log λ_n for every c > 0 and large n | constructor B Cor. C | VERIFIED (hostile B; blind B W2) |
| Cor. D | k_n → ∞, c_n = j_{k_n,1} − 1: ratio(u_n, B(𝐧, c_n/n)) ≤ 4.04k_n/log n ≤ 4.04 max{1, log log n}/log n | constructor B Cor. D | VERIFIED with F2 (hostile B; blind B W3) |
| Prop. E (proof in §10.2) | rays R_1, …, R_m, largest gap α, α_* = min{α, π}, n > c/π, f ≤ 0 on Ψ_{x,n}(D(0,c) \ N_w) ⇒ c < w/sin(α_*/2) + j_{π/α_*,1}/a_n, a_n = (n/c) sin(c/n) | constructor B Prop. 5.3 | VERIFIED with F1 and F4; this form and the written proof are item 2 |
| Lemma 2.8 | uniform Mehler–Heine for F_{n,j} on [0, c]; Λ_j decreasing on [0, j_{j,1}] | constructor B Lemma 1.1 | correct as written (hostile B) |
| Lemma 2.9 | erfc as ∫_0^∞ e^{−(Z+t)²}dt; bounds (i)–(iii) | constructor B Lemma 1.2 | correct as written (hostile B) |
| Lemma 6.7, (6.8), (6.9) | S entire, odd, S(ζ̄) = −conj S(ζ); (S1)–(S4); bounds for g and v | constructor B Lemma 2.1 | verified with F3 (hostile B; blind B W1) |
| Prop. 7.3 | off the strip: \|u + 2\|Im ζ_1\|F_{n,1}(ξ)\| ≤ 5πμ_1/16 and u ≤ −3πμ_1/16 | constructor B Prop. 3.1 | sign: correct as written (hostile B); the two-sided bound is item 1 |
| Remark 7.5 | size of u | constructor B §3, Remark (2) | F6; item 6 |
| Lemmas 8.1, 8.2 | geometry of the strips (O = ∪T_j, \|Im ζ^k\| ≥ kr^{k−1} on T_j); S_k entire, (8.3) | constructor B Lemma 4.1 and §4 | Lemma 8.1: correct as written (hostile B); Lemma 8.2: part of the verified proof of Theorem B_k |
| Prop. 8.6 | off the strips: \|u + 2\|Im ζ_1^k\|F_{n,k}(ξ)\| ≤ (k/2)μ_k r_1^{k−1} and u ≤ −(k/2)μ_k r_1^{k−1} | constructor B §4 | sign: verified (hostile B); the two-sided bound is item 1, M_k is item 3 |
| Remark 8.7 | k(c) = c − (1.8557… + o(1))c^{1/3} | — | item 4 |
| Remark 8.8 | size of n₀(k, c); M_1 ≤ 1.05, M_2 < 4.3; expectation for k ≥ 3 | constructor B §4; hostile B F8 | item 3 |
| Remark 10.2 | the construction of §7 fails beyond j_{1,1} | constructor B §3, Remark (1) | item 5 |
| Lemma 10.3 | Barta's inequality | constructor B Lemma 5.1 | correct as written (hostile B); KNOWN (Barta 1937), cited with Allegretto, Piepenbrink, Moss–Piepenbrink |
| Lemma 10.4 | λ₁^D(Ψ_{x,n}(U)) ≤ n²λ₁^D(U)/a_n² for open U ⊂ D(0, c), n > c/π (λ₁^D(U) Euclidean) | constructor B Lemma 5.2 | verified with F1 (the a_n form); written proof item 2 |
| Lemma 10.5 | open sector V of radius R and opening α ∈ (0, 2π]: λ₁^D(V) ≤ (j_{π/α,1}/R)² | classical | written proof item 2 |
| Cor. 10.6 | (i) k lines; (ii) m ≥ 2 rays; (iii) one ray; (iv) one ray with widths → 0: c ≤ π; (v) Theorem B_k satisfies (i) with w_n = πc/ρ_n | constructor B Cor. 5.4 | (i), (ii), (v) verified with F1, F4; the forms of (ii)–(v) and their proofs are item 2 |
| Remark 10.7 | vein width | constructor B Cor. 5.4(ii), last sentence | heuristic (F4), "The following is not a statement." |
| Prop. 10.9 | L¹ limits of rescaled harmonics are real analytic solutions of Δb + b = 0; positive part forces a positive ratio; ratio → 0 forces b ≤ 0, and b = 0 if c > j_{0,1} | constructor B Prop. 5.5 | verified with F7; written proof item 7 |
| Remark 10.10 | kinked limits b_1 = −(4/c)J_1(\|Y\|)\|sin φ\|; no L¹-convergent subsequence; the hypothesis of Prop. 10.8 (b ∈ C²(B_K), Δb + b = 0 on B_K) cannot be weakened to b ∈ C(B_K) ∩ C²(B_K∖V), Δb + b = 0 on B_K∖V (wording of revision 1) | hostile B F7 (reading) | item 7 |
| §10.4 | veins, why our constants grow with c, networks of veins, superpositions | constructor B §6 | heuristic; begins "Nothing in this subsection is proved." |
| Problem 3 | is m_n(K) comparable to min{1, K/log n}? | constructor B Conjecture B.1 | open; posed as a question (item 8) |
| Appendix A (g), (h), Table 2 | the jump function for A = 1.5; certified signs of T_n of the surrogate for k = 1, 2, 3 | `code_auditB/`, `code_B/` | evidence only, for k = 1, 2 only (F8) |

## Version 2: credits (as printed in the paper)
- §1.6: "As far as we know, Theorems A, A′, B and B_k and Corollaries C and D are new: we found in the literature no
  construction of eigenfunctions whose positivity set occupies a fraction o(1) of a cap centred at a zero and of radius
  comparable to λ^{−1/2} or larger." Hostile audit B screened 54 works citing [NPS] and made targeted searches.
- The theorems are sharp up to the factor √(log log λ) and the value of the constant, by [NPS, Theorem 1.4] (§1.6).
- The ∂̄-gluing of §6 is the technique of [NPS, §6.1], and the transplantation is that of [NPS, §6.2] in the quantitative form
  of §3; the jump function erf(−2iA sinh(ζ/2)) and the product S_k were not found in the literature (§1.6).
- Lemma 10.3 is Barta's inequality [Bar], in the form for positive supersolutions due to Allegretto [Al], Piepenbrink [Pi], and
  Moss and Piepenbrink [MP] (§1.6, §10.2).
- Proposition E and Corollary 10.6 are new as far as we know, but routine consequences of Barta's inequality, domain
  monotonicity and the Dirichlet eigenvalues of circular sectors (§1.6).
- Proposition 10.9 combines standard ingredients by the mechanism of Proposition 10.8 (§1.6).
- The paper does not cite internal documents. Recorded here: the a_n form of Lemma 10.4 and Proposition E (F1), the
  sub-sector of opening π and the slit-disc limit (F4), and the regularity argument of Proposition 10.9(i) and the reading of
  the kinked limits (F7) are from hostile audit B.

## Version 2: items beyond the double-verified list (flagged for the paper audits)
1. **Two-sided error bounds.** Propositions 7.3 and 8.6 state |u − b| ≤ 5πμ_1/16, resp. ≤ (k/2)μ_k r_1^{k−1}, off the strips,
   with b = −2|Im ζ_1^k|F_{n,k}(ξ). The constructor states only the sign conclusion; the bound is the inequality that its proof
   establishes before the sign of F_{n,k} is used. Uses: §1.4 ("off these strips u differs from b by at most ⅝|b|", from
   F_{n,k} ≥ μ_k/2 by (B3), (B3_k), |Im ζ_1| ≥ π/2 for k = 1, and |Im ζ_1^k| ≥ kr_1^{k−1} by Lemma 8.1(iii)), Remark 10.2,
   Remark 10.10, and the comparison of u with b in Appendix A(h).
2. **Barta part (§10.2).** (a) Proposition E with α_* = min{α, π} for every m ≥ 1 (for α > π a sub-sector of opening π, as
   suggested in F4) and with strict inequality; the proof (sector W, vertex Q = (w/sin(α_*/2))e^{iβ}, convex set Q + W, then
   Lemmas 10.3–10.5). (b) Lemma 10.4: proof in geodesic polar coordinates; since a_n ≤ sin t/t ≤ 1 for 0 < t < c/n, the round
   Dirichlet integrand is at most 1/a_n times the Euclidean one and the round area element at least a_n times the Euclidean
   one, so Rayleigh quotients grow at most by the factor a_n^{−2}. (c) Lemma 10.5: the test function J_ν(j_{ν,1}t/R) cos νθ,
   ν = π/α, truncated as (φ − δ)_+ and mollified; α = 2π (slit disc) included. (d) Corollary 10.6: (ii) and (iii) via α_*
   (for (ii): sin(α_*/2) ≥ sin(π/m) and π/α_* ≤ m/2); (iv), one ray with widths w_n → 0 forces c ≤ π, via a compactly
   supported test function on the slit disc (j_{1/2,1} = π, DLMF 10.16.1); (v), the harmonics of Theorem B_k satisfy the
   hypothesis of (i) with w_n = πc/ρ_n, via the radial map Y = h(|z|)z, h(τ) = 2n arctan(τ)/τ ≤ 2n, and nε_n ≤ c. (e) The
   paragraph after Corollary 10.6 (star thresholds, about 2c veins needed, one thin vein reaches at most (π + o(1))/n).
3. **M_k over the crossing segments.** (B5_k) uses M_k = max|S_k| on the union of the segments [0, P_j]. Remark 8.8 proves
   M_1 ≤ 1.05 and M_2 ≤ 2.05² < 4.3 independently of A (for k = 2: Re Z ≥ 0 and Re(Z²) = 2A²(1 − cosh x cos x) ≥ 0 on the
   segment, then Lemma 2.9(i)), and for k ≥ 3 says "We expect, but have not proved," that M_k is exponentially large in A²,
   which would make n₀(k, c) at least doubly exponential (F8; the value 1.15 for k = 3 is a computed maximum).
4. **Remark 8.7.** k(c) = c − ac^{1/3} + O(1), a = 1.8557571…, from DLMF 10.21.40 and j_{k−1,1} ≤ c < j_{k,1}. New; used only
   in the sentence after Corollary C.
5. **Remark 10.2.** For c > j_{1,1}, j_{1,1} < y_1 < y_2 < min{c, j_{1,2}}, m_1 = min_{[y_1,y_2]}(−Λ_1) and A chosen with
   (A1), (A2) for m_1, the construction of §7 has u_n ≥ 3πm_1/16 on the annulus off the strip, and the lim inf of the ratio is
   at least (y_2² − y_1²)/c². The constructor's Remark (1) asserts this; the argument is written here, parallel to
   Proposition 10.1.
6. **Remark 7.5 (F6).** |f(ε)| = ρ|S(ρ)| = exp((1+o(1))A²√n) (from s(x) = −i erfi(2A sinh(x/2)) and log erfi y ~ y²);
   |u| ≤ exp((4+o(1))A²√n) on B(𝐧, r) (by (S3) and Cauchy's inequality); |u| ≤ 2ρI + 1 off the strip. The audit's
   replacement text says "in fact ≈ exp((1+o(1))A²√n)"; the paper proves this for |f(ε)| only and states it for max|u| as
   expected, not proved.
7. **Proposition 10.9 and Remark 10.10 (F7).** (i) is proved in exponential coordinates: the metrics G_n → δ in C^∞, the weak
   form passes to the L¹ limit, and Weyl's lemma is applied to b(Y)e^{y_3} on D(0,c) × ℝ. (ii) has the explicit bound
   liminf ratio ≥ β/(2πc²), β = |{b > δ}|, using the area factor n^{−2} sin(|Y|/n)/(|Y|/n) ∈ [n^{−2}a_n, n^{−2}]. The
   paragraph after it is the audit's replacement sentence in substance. Remark 10.10: for Theorem B with r = c/n,
   ρ_n^{−1}u_n ∘ Ψ_{𝐧,n} → b_1 = −(4/c)J_1(|Y|)|sin φ| uniformly on |Im Y| ≥ δ, the normal derivative of b_1 jumps across the
   diameter, so no subsequence converges in L¹; for j_{0,1} < c < j_{1,1} this shows that the hypothesis of Proposition 10.8
   that b ∈ C²(B_K) satisfies Δb + b = 0 on B_K cannot be weakened to b ∈ C(B_K) ∩ C²(B_K∖V) with Δb + b = 0 on B_K∖V
   (revision 1, audit 2 fix 2; version 2 said that the hypothesis b ∈ C²(B_K) "cannot be dropped", which b_1 does not show,
   since Δb_1 + b_1 is a nonzero measure on V); for Theorem B_k the limit is −2^{k+1}k! c^{−k}J_k(|Y|)|sin kφ|. Also new: the sentence
   "Limits that are singular across V do occur (Remark 10.10 below)." after Proposition 10.8.
8. **Text.** The abstract, §1.2 (the name Question (b_c)) and §§1.3–1.8 rewritten for the new results; the commentary after
   Problems 1–3 (Problem 3: "for all K and n ≥ 2" for
   [NPS, Theorem 1.4]; a positive answer to Problem 3 would give a negative answer to the first part of Problem 1); §10.4
   (veins, the Phragmén–Lindelöf heuristic for the growth of S along a vein, networks of veins with modulus at most e^{o(n)},
   superpositions), all labelled heuristic; §1.6's informal description ("erf(−2iA sinh(ζ/2)) has these properties in the
   strip |Im ζ| ≤ 3π/2"), made precise by Lemmas 2.9 and 6.7.
9. **Appendix A (g), (h), Table 2.** Numbers taken from the outputs in `code/` (see "Version 2: code"); the sentences "off the
   strips u differs from the background b by at most 0.18" (k = 1, 2), "sign changes between c = 3.82 and 3.83 (k = 1) and
   between 5.12 and 5.16 (k = 2)", and "deviation about 0.10 and 0.033, roughly in the ratio (2.5/1.5)²". Revision 1 (audit 2
   fix 1, the auditor's text) replaced three sentences of version 2 that were wrong: "negative below the Bessel zero and
   positive above it" (contradicted by +0.0072 at c = 3.82, A = 1.5, and +0.0018 at c = 3.83, A = 2.5), "these intervals
   contain j_{1,1} and j_{2,1}" (false for k = 1, since j_{1,1} ≈ 3.8317 > 3.83) and "rim background about −0.002 at c = 3.83"
   (too large in absolute value). They now say: the maximum of u off the strips is negative at the tabulated values
   c ≤ j_{k,1} − 0.03 and positive at those with c ≥ j_{k,1} + 0.03; for A = 2.5 the k = 1 sign change lies just below j_{1,1},
   and the k = 2 interval (5.12, 5.16) contains j_{2,1}; the rim background at c = 3.83 (k = 1, n = 2000) is less than 10⁻³ in
   absolute value (F_{2000,1}(sin²(3.83/4000)) = 1.574·10⁻⁴ and |Im ζ₁| ≤ 3 give |b| ≤ 9.45·10⁻⁴). Both entries +0.0072 and
   +0.0018 are declared unresolved.
10. **Renaming and moves.** The constant I₀(2c) of §4 and §10.1, called A in version 1, is now I (A is the parameter of the
    jump function); no value changes. Proposition B, Corollary B′ and Lemma C of version 1 are now unlettered in §9
    (Proposition 9.1, Corollary 9.2, Lemma 9.3), with unchanged statements and proofs.

## Version 2: fixes of hostile audit B
- F1: Lemma 10.4 and Proposition E use a_n = (n/c) sin(c/n) (the audit's alternative) and keep n > c/π; Corollary 10.6 and the
  paragraph after Proposition E inherit it.
- F2: Corollary D reads ≤ 4.04k_n/log n ≤ 4.04 max{1, log log n}/log n (statement and proof in §8.3).
- F3: Lemma 6.7 states that S is odd, with the proof (s odd and χ even give g(−w) = g(w), hence v odd); Lemma 8.2 uses it. The
  gluing-length remark of §6: the transition interval [2π/3, 4π/3] has length 2π/3 > 1, so a cut-off with |χ′| ≤ 1 exists;
  Appendix A(g) reports max|χ′| = 0.955 for the cut-off of `jump_S.py`.
- F4: Proposition E uses α_* = min{α, π}; Corollary 10.6(ii), (iii) cover gaps larger than π; for one ray with widths → 0,
  Corollary 10.6(iv) gives c ≤ π (slit disc). The vein-width sentence is Remark 10.7, titled "vein width; heuristic".
- F5: done in version 2's copy of `kinked_sign.py` (docstring only): the code uses the surrogate s; |S − s| ≈ 8·10⁻⁶ on |ζ| ≤ 3
  and 5·10⁻⁵ on |ζ| ≤ 3.8 for A = 1.5; u is an exact element of H_n but not the harmonic of the theorems. Appendix A(h) says
  the same.
- F6: Remark 7.5 (item 6).
- F7: Proposition 10.9(i) (regularity automatic) and the paragraph after it ("every L¹ limit of every normalization … is 0";
  the rescaled harmonics of Theorems B and B_k converge to the kinked backgrounds only locally uniformly off the diameters); the
  kinked-limit alternative is gone; Remark 10.10.
- F8: Appendix A(h) ends "So these experiments are evidence for k = 1 and k = 2 only"; Remark 8.8 explains why k ≥ 3 differs;
  the k = 3 rows of Table 2 show that the pattern is absent at n = 2000.
- Cosmetic: n log n ≥ 202 is listed in (B1) and (B1_k).

## Version 2: weakened or not included
- Nothing from version 1 is weakened. The statements and proofs of Theorems A, A′, Proposition 9.1, Corollary 9.2, Lemma 9.3
  and Propositions 10.1, 10.8 are those of version 1 (only the name I of I₀(2c) changed).
- Version-1 Problem 1 (radii K/n with K ≥ j_{0,1}) is removed: Corollary C answers it for every K, with C(K) = 8.1k(K). The
  version-1 heuristic that m veins should give ratios of order m/log n is now a theorem for stars of 2k veins (Theorem B_k).
- Corollary C's constant grows linearly in c, and Corollary D has no fixed C (F2); neither answers Question (a).
- Not included: the constructor's missing lemma (L_grid) and its claimed consequence (only the heuristic paragraph "Networks of
  veins", ending "We do not know whether such functions exist."); Conjecture B.1 as a conjecture (it is Problem 3, followed by
  "Apart from the heuristics of §10.4, we have no evidence for the lower bound."); the constructor's Remark (3) after
  Proposition 3.1 (the variants (2+o(1))/((1−η) log n) and one u for all radii in [r/K, r] for Theorem B); a one-vein
  construction for c < π (heuristic only); any bound for M_k with k ≥ 3; the numerics of blind reconstruction B.
- Corollary 10.6(iv) is only the necessary condition c ≤ π for one thin vein; whether it is attained is open (§10.4).

## Version 2: code
New in `code/` (version 2): `jump_S.py`, `sign_check.py`, `kinked_sign.py` and ten output files. The folder `code/` is now
140 KB on disk (75 KB of data). The new scripts are single-threaded (python-flint for `sign_check.py` and `kinked_sign.py`;
numpy and scipy, elementwise only, for `jump_S.py`). Each script differs from its source only in the docstring, and
`jump_S.py` in addition in one printed reference constant (revision 1).
- `jump_S.py` (from `code_auditB/jump_S.py`; output `jump_S_A1.5_output.txt`): Appendix A(g). In version 2 it printed the
  reference bound 1.71e^{−3A²}/A² for ‖g‖₁, while (6.8) has 1.72e^{−3A²}/A², and its output was byte-identical to
  `code_auditB/out_jump_S_A1.5.txt`. In revision 1 (audit 1, note O1) line 114 prints 1.72e^{−3A²}/A²; the script was rerun as
  `python3 jump_S.py 1.5` (2 min 36 s), and the new output differs from the old one only in "(bound 8.899e-04)" →
  "(bound 8.951e-04)". The measured value 3.6·10⁻⁵ is far below both, and the paper does not quote it. The run's stderr (not
  saved) has two numpy divide-by-zero warnings at the end points of the cut-off, where exp(−1/0) = 0 is the intended value.
- `sign_check.py` (from `code_auditB/sign_check.py`; outputs `sign_check_k1_n600`, `_k2_n600`, `_k1_n2000`, `_k1_n2000_A2.5`,
  `_k2_n2000_A2.5`, `_k3_n2000` `_output.txt`): Table 2. Regenerated; every printed value agrees with the auditor's outputs in
  `code_auditB/`, which in addition contain shell timing lines. One field differs: for k = 1, n = 600 the maximal ball radius
  of the coefficients is printed as 3.2·10⁻²⁷⁵ instead of 0. The auditor's A = 2.5, k = 1 output was produced by an earlier
  version of the script (coefficients by a discrete Fourier transform); the regenerated file combines its c values with those
  of the auditor's threshold run (`out_sign_k1_n2000_A2.5_thr.txt`), and all values agree with both.
- `kinked_sign.py` (from `code_B/kinked_sign.py`, docstring corrected per F5; outputs `kinked_sign_k1_n600`, `_k1_n2000`,
  `_k2_n600` `_output.txt`): the cross-check in Appendix A(h). The k = 1, n = 2000 and k = 2, n = 600 outputs are
  byte-identical to `code_B/`; the k = 1, n = 600 output was regenerated because `code_B/out_k1_n600.txt` came from an earlier
  version of the script: all values of u, |u − b| and the fractions agree, and only the ball radii (now about 7·10⁻⁶¹) and an
  added count of off-strip points differ.
- md5: `jump_S.py` d4c37c4b… (1e946ef0… in version 2), `jump_S_A1.5_output.txt` f6428187… (15c20cae… in version 2),
  `sign_check.py` 7f683a24…, `kinked_sign.py` 3fe02f9a…. The version-1 scripts and outputs are unchanged.

## Version 2: references
Sixteen items (twelve in version 1). New, each checked against zbMATH and, where noted, the publisher's page:
- [Al]: W. Allegretto, Pacific J. Math. 55 (1974), no. 2, 319–328, doi:10.2140/pjm.1974.55.319 (Zbl 0279.35036; MSP page).
- [Bar]: J. Barta, C. R. Acad. Sci. Paris 204 (1937), 472–473 (JFM 63.0762.02; the note itself was not read).
- [MP]: W. F. Moss and J. Piepenbrink, Pacific J. Math. 75 (1978), no. 1, 219–226, doi:10.2140/pjm.1978.75.219
  (Zbl 0381.35026; MSP page).
- [Pi]: J. Piepenbrink, J. Differential Equations 15 (1974), no. 3, 541–550, doi:10.1016/0022-0396(74)90072-2
  (Zbl 0289.35026). The issue number was added in revision 1 (audit 1, note O2), from the registration metadata of the DOI.
- [DLMF]: the newly cited 10.2.2, 10.6.6, 10.21.2, 10.21.3 (which gives j_{ν,1} > ν), §10.21(iv), 10.21.40, 10.16.1, 7.2.1
  and 7.2.2 were checked on saved pages (Version 1.2.8, release date 2026-09-15), kept in /tmp only.

## Version 2: audit record
| Version | Files | Paper audit 1 | Paper audit 2 | Status |
|---|---|---|---|---|
| Version 2 | `main.tex` 8980155f…, `main.pdf` 62a90388…, 28 pp. | PASS (`AUDIT_paper_1_v2.md`): no required fixes; optional notes O1 (reference constant printed by `jump_S.py`) and O2 (issue number of [Pi]) | PASS WITH FIXES (`AUDIT_paper_2_v2.md`): the mathematics of version 2 is correct; two required wording fixes (Appendix A(h), paragraph after Table 2; Remark 10.10) | required fixes and notes O1, O2 applied in revision 1 |
| Version 2, revision 1 (`REVISIONS.md`) | `main.tex` ba78288b…, `main.pdf` 8592ac02…, 28 pp. | PASS (re-review in `AUDIT_paper_1_v2.md`: only the five listed lines changed; byte-identical pinned rebuild; md5 match) | PASS (re-review in `AUDIT_paper_2_v2.md`: both fixes verbatim; `jump_S.py` output reproduced; clean build) | **FINAL** |

The optional suggestions of audit 2 (§13: the wording of the abstract; the word "roughly" in Appendix A(h), which the auditor
says needs no change) are not applied; see `REVISIONS.md`.

## Version 2: status
**Version 2 FINAL** (passed two independent paper audits; both confirmations of revision 1 PASS on `main.tex` md5 ba78288b…, `main.pdf`
md5 8592ac02…, 28 pp.). Credit as recorded in `targets/quasisymmetry-scale/AUDIT.md` (second pass): Theorems B, B_k, Corollaries C, D new as far as we can
tell; question (b) and its refined form (b_c) answered for every c > 0; question (a) with a fixed constant beyond the wavelength scale open (N083 PARTIAL).
Marked final 2026-12-08 06:16 PT. Version 2 replaces version 1 as the paper of N083.

(History) **Version 2: awaiting confirmation of revision 1 by both paper auditors** (revision 1 finished 2026-12-08 14:10 UTC by the
system clock; the writer performed no git operations).

(History) Version 2: awaiting two independent paper audits (version 2 finished 13:34 UTC); audit 1 returned PASS, audit 2 PASS
WITH FIXES. Items 1–10 above were flagged for the auditors.

## Note added on 21 December 2026 (16:22 PT)

Two notes were added to the final version (end of Section 1.2 on the scope, and Section "Open questions"), together with one reference: the companion paper `paper/local-asymmetry-sharp` answers Question (a) and the first two open problems. No theorem or proof changed.
Current files: `main.tex` md5 a9fb7b963573b7f8c5defd9e828ae815, `main.pdf` md5 3cd40d038d58112da77def1dbbcfa260, 28 pages. The paper stays FINAL.

**18:02 PT.** The last sentence of the abstract still called this question open. It now says that it has been answered since and points to the note in the section "Scope" (found by the third reader of `paper/local-asymmetry-sharp`). Nothing else was changed. `main.tex` md5 d5bdb1b51141e565d8f4ade525a01876, `main.pdf` md5 e048aaecab9f45341fbd3cf2bbf0e315, 28 pages.

**Acknowledgments (22 December 2026, 00:26 PT).** The earlier acknowledgment sentence is replaced by the standard one, "The proofs in this paper were generated using Grok Bot using Grok Build." Nothing else changed. `main.tex` md5 1c7e74e15e1a04de7d245d38cd6a8b14, `main.pdf` 28 pages, md5 3ec073d470800b949d4a1bc3f1b25ad2; four runs, clean log. The paper stays FINAL.
