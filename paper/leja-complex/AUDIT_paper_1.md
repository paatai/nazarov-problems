STATUS: COMPLETE (paper auditor 1; started 2026-12-07 20:40 UTC; finished 21:11 UTC). VERDICT: PASS WITH MINOR REVISIONS (R1–R5).

# Paper audit 1 — `paper/leja-complex/main.tex` (md5 ec66bcd9bb0309b8a33145205486b6a7)

Author: Curated by Paata Ivanisvili. Role: paper auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read).

Scratch: /tmp/la1 (build, downloaded sources, test build of the proposed changes) and `paper/leja-complex/code_audit1/`
(`audit_checks.py` and its output `audit_checks.txt`: independent numerical checks, single-threaded, 16 KB in total).

## Duty 6 — build, PDF, metadata, names

- `main.tex` md5 is ec66bcd9bb0309b8a33145205486b6a7, as required.
- Three pdflatex passes on a copy in /tmp/la1/build: all exit 0. The log has no LaTeX or package warnings, no undefined references or
  citations, no "Rerun" request, and no overfull or underfull boxes.
- The rebuilt PDF has 15 pages and the same size (465273 bytes) as the committed `main.pdf`. A byte comparison shows that the two files
  differ only in `/CreationDate`, `/ModDate` and the trailer `/ID`; `pdftotext -layout` output is identical. So the committed PDF matches
  the source.
- `pdfinfo`: Title "Polynomial Lebesgue constants for Leja points on circles and discs via a Moebius transfer"; Author "Curated by Paata
  Ivanisvili"; Creator and Producer empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. It prints as "Curated by Paata Ivanisvili" on p. 1 and in the running
  heads; there is no affiliation, address or e-mail.
- The prescribed acknowledgment sentence appears exactly as required (`main.tex` line 647), and it is the last text before
  `\begin{thebibliography}` (under the unnumbered heading "Acknowledgments").
- A case-insensitive search of `main.tex`, the PDF text, `STATUS.md` and `code/` finds no other company, lab, product or agent names.
  `code/` and `STATUS.md` name the open-source libraries numpy and mpmath, which are not company products.

Verdict: PASS.

## Duty 5 — numerics

- Reran `code/checks.py` and `code/lebesgue_table.py` (single-threaded) in /tmp/la1/code. Both outputs are byte-identical to the
  committed `code/checks.txt` and `code/lebesgue_table.txt`. Run times are 2.1 s and 6.8 s, as stated in §8.
- Every number quoted in the paper that comes from these files was compared:
  - Table 1: all 56 entries agree with `lebesgue_table.txt`. The row "arc |θ| ≤ 3, Leja, x_0 near 1" is the script's "x0=mid" row; the
    three other arc rows are its "x0=end" rows.
  - §8, Theorem C: |Q(a)| ∈ [0.700, 7.549], so "[0.70, 7.55]" (and "between 0.7 and 7.6" in Remark 6.1) is correct. The inequality of
    Theorem C(ii) holds with a large margin in all nine cases.
  - §8, Möbius transfer: max log-error 5.36·10⁻¹³ (< 6·10⁻¹³); max of log I_τ(y) − log I_τ(φy) is 2.2·10⁻¹⁶.
  - Remark 7.10: log I_1 = 4.0209, 6.2468, 8.0038, 8.8822 at q − 1 = 88, 986, 6764, 17710; log I_1/log q ∈ [0.8958, 0.9080] for
    54 ≤ q − 1 ≤ 17710; the optimal compositions are the Zeckendorf digits in all listed cases; min_{N≤10⁵} P_N^{1/z(N)} = P_1.
  - Remark 7.9: min_{N≤21} P_N^{1/z(N)} = P_1 = 1.86406… in 50 digits.
  - Corollary 7.6: P_1 = 1.864064…, P_2 = 2.518315…, P_1² = 3.474737….
- Small inconsistency (not in the paper): the docstring of `code/checks.py` says "about 15 s"; the script runs in about 2 s, as the paper
  and `STATUS.md` say (optional O-item below).

Verdict: PASS (evidence only; nothing numerical is used in a proof).

## Duty 3 — citations against the sources

Sources were downloaded to /tmp/la1/src only. The writer had not read [CT], [TT], [To] or [Ra]; each statement attributed to them was
checked against the text where it could be obtained.

| Ref. | Source used | What the paper attributes to it | Result |
|---|---|---|---|
| [AN] | `data/src/P129` TeX and arXiv v1 PDF (19 pp.) | Theorem 2 (eq. (1.4) of the paper), Lemma 1 (R2), Lemma 2 (Key Lemma, D ≥ Δ > 0, constant 2/τ², κ = 9/8 + (2/λ)log(1/τ)), §3 (R1), §4, the universal bound τ⁻¹(2/τ)^{q−1}, "[3, pp. 562–563]" for uniformly perfect sets, Λ_n = O(n^{13/4}); the quote | All correct. The quote is verbatim, in "2. Main results", on p. 5 of v1. JAT 275 (2022) 105699 confirmed (Crossref). |
| [Po] | arXiv:2607.01836v2 TeX and .bbl | Lemma 1.1 (q ≥ 2, constant 2τ⁻², γ_τ = γ* + (2/λ)log(1/τ), γ* ≈ 0.6304), Remark 1.1 (log₂(3/2)), Theorem 1.1 (lower bound with the Widom factor, every τ-Leja sequence, every non-polar K ⊂ C), Theorem 1.2 (finite unions of intervals, γ_τ < 1), quote "requires significantly new ideas" | All correct; all uses are labelled as from an unrefereed preprint (F3 applied). |
| [Ha] | arXiv:2111.12974v1 TeX and PDF (37 pp.; v1 is the only version) | Remark 7.9: §§2.2, 2.3, 3; "(28)–(32)" for the decomposition and the shifts ε_i ∈ (−0.19, 0.3); "(49)" for the minorant P; "§3, proof of (54)" for ρ_H ≈ 1.13; Theorem 2(ii); N < 21 by computation | **Content correct, three equation numbers wrong** (see below). Theorem 2(ii) (= (7): min_N P_N(β) = P_1(β), 1 ≤ b ≤ 5), the notation φ = [0;1,1,…], F_1 = F_2 = 1, and "verify (31)–(33) for all n ≤ 7 and hence N < F_8 = 21 … assume n ≥ 8, N ≥ 22" are as stated. |
| [CT] | Acta Sci. Math. (Szeged) 70 (2004) 557–608, journal PDF (open at acta.hu) | Theorem 1.7 ends with "b) implies a) for any compact set E"; pp. 562–563 show that uniformly perfect sets satisfy b), using Pommerenke's capacity bound; issue "no. 3–4" | All correct (F2 applied). Theorem 1.7 is on p. 562; the discussion runs to p. 563 and uses [14] = Pommerenke, "Uniformly perfect sets and the Poincaré metric", Theorem 1 (cap(E ∩ D_r) ≥ c₁r). The proof of Theorem 1.7, (5.3), gives g(w) ≤ C r^κ for |w − z| = r, z ∈ E, which is the form used in Lemma 2.7. |
| [TT] | zbMATH review (Zbl 1193.41003); Andrievskii, arXiv:1612.00519, which restates [TT, Theorem 6.3] | subexponential growth for Leja points on [−1,1] and on compact sets with piecewise C² outer boundary | Correct ("outer boundary a finite union of C² or C^{1+α} arcs"; Theorem 6.3 is the case [−1,1]). IMA J. Numer. Anal. 30(2) 462–486 confirmed. |
| [To] | abstract (publisher record) and MTMT record | Λ_n^{1/n} → 1 for Leja and τ-Leja sequences on every compact set of positive capacity | Correct ("on a set of positive logarithmic capacity …; the same result is verified for the so-called τ-Leja points"). JAT 287 (2023) 105863 confirmed. Full text not obtained. |
| [Ra] | table of contents | standard facts in Chapters 2–5; regularity criterion in §4.2 | Consistent: Ch. 2–5 are Subharmonic functions, Potential theory, The Dirichlet problem, Capacity; §4.2 is "Criteria for regularity". Book text not obtained; the facts used are standard. |
| [CP] | zbMATH review (Zbl 1222.41003); restatement in [Ou] | Λ_k = O(k log k), Λ_{2^m−1} = 2^m − 1 | Correct. **But [CP] also proves a polynomial bound in a setting the novelty paragraph says was not covered** (see below). |
| [BCC] | zbMATH review; restatement in [Ou] | pseudo Leja sequences of Edrei growth M_n (M_n|w_n(a_n)| ≥ max_K|w_n|); structure of disc Leja sequences | Correct: τ-Leja = constant Edrei growth 1/τ; the structure statement matches [Ou, §1]. |
| [Ch13] | zbMATH review; [Ou]; abstract of [Ch15] | Λ_k ≤ 2k | Correct (indirectly: [Ou] and [Ch15] both state it). |
| [Ch15] | arXiv:1503.01731 TeX | Λ_k ≤ 3√(k(2^{σ₁(k)} − 1)) | Correct, with E_k = (e_0, …, e_{k−1}) (k points). ([Ou] restates it as √(3k(2^{s+1} − 1)); the paper follows [Ch15].) |
| [Ou] | arXiv:1607.02006 TeX; zbMATH review | Λ_k ≤ 2^{−p₀/2}k, 2^{p₀} the largest power of 2 dividing k; confirms Λ_k ≤ k of [CP] | Correct; [Ou] sums over k points, so the indexing agrees with Λ_n of the paper. JAT 213 (2017) 70–77 confirmed. |
| [Ir] | arXiv:1411.5527 TeX | sup_{j<k}‖L_{j,k}‖ ≤ πe^{3π} | Correct (Theorem 1 of [Ir]). The bibliography truncates the title (optional fix). |
| [BP], [Le], [Ze] | Crossref; zbMATH | bibliographic data | J. London Math. Soc. (2) 18 (1978), no. 3, 475–483 confirmed; [Le] confirmed via the zbMATH review of [Ou]. |

Findings.

1. **[Ha] equation numbers (required, R3).** In arXiv:2111.12974v1 the decomposition of P_N(φ) is the unnumbered display in §2.2,
   the explicit shifts are (19) and the bounds ε_i < 0.3 and ε_i > −0.19 are (20) and (21). The pseudo-concavity is (28); the
   minorant P is (29) (with P* in (30)), with its parameters fixed in Corollary 5 and the bound P_{q_k}(β, ε) ≥ min{P(a), P(b)} in the
   unnumbered display after (29). The value min{P(−0.19), P(0.3)} ≈ 1.13 appears in §3 in the proof of (32). In v1, (49) is an
   estimate for 2|sin π(ℓβ + (−β)^{n+2})| in §4 (case b = 5) and (54) is a bound for ε̃_{2,0} in §4. So "(28)–(32)", "(49)" and
   "proof of (54)" are wrong for the version the bibliography names. The mathematical content of Remark 7.9 is right. `STATUS.md`
   (table row "Remark 7.9", item 11 and the sources list) repeats the wrong numbers and says they were "re-checked against the arXiv
   v1 text"; it also cites "definition (27), shifts (31)–(32)", which are not the right places either.
2. **[CP] and the novelty paragraph (required, R4).** According to the zbMATH review, [CP] also proves that if ∂K is an
   Alper-smooth Jordan curve and φ maps the exterior of the disc conformally onto the exterior of K, then the Lebesgue constants of
   φ(E_k), the images of a disc Leja sequence, grow at most polynomially. These are interpolation sequences of Leja type on sets that
   are neither real nor the disc. The sentence "polynomial bounds for Lebesgue constants of Leja-type sequences were known only on
   subsets of the real line [AN,Po] and for Leja sequences (τ = 1) of the closed unit disc started on the unit circle
   [CP,Ch13,Ch15,Ou]" is therefore too broad. Replacing "Leja-type sequences" by "Leja and τ-Leja sequences" and mentioning the [CP]
   result fixes it. The list of new results is not affected: arcs, finite unions of arcs and uniformly perfect proper subsets of
   circles are not bounded by Jordan curves, and for K = T or the closed disc the map φ is the identity, so the [CP] result concerns
   Leja sequences (τ = 1) started on T, which the paper already lists as known.
3. **[AN] bibliography note (optional, O2).** The bibitem says "Page and line references are to arXiv version 1", but the paper gives
   no line references.
4. **[Ir] title (optional, O3).** The arXiv title is "A uniform bound for the Lagrange polynomials of Leja points for the unit disk
   and applications in multivariate Lagrange interpolation" (title of the TeX source); the bibitem omits the second half.

Verdict: PASS WITH FIXES (R3, R4, and R5 under Duty 7).

## Duty 1 — statements and proofs (§§2–5 line by line; §§6–7 checked)

Scope. No statement exceeds the verified list or the BEYOND list. The paper does not claim polynomial growth for general regular
K ⊂ C: Question 1.1 stays open, Proposition 7.2 is conditional on CKL_sep, and the abstract says the separated Key Lemma "would give"
polynomial growth. "We answer Question 1.1 affirmatively for all regular compact subsets of circles" is Theorem B(i), with
A_τ = 2κ and C_τ = 2·65^{κ/2}/τ².

§2. Lemma 2.1 (Bernstein–Walsh): correct (deg p ≤ n, u bounded above at ∞, maximum principle on Ω and on the bounded
components). Lemma 2.2 (R1): the telescoping with n′ = n_l, w = x_{n_{l+1}} and the case n′ = 0 are correct; every switching sequence
of (x_k, …, x_n) arises. Lemma 2.3 (R2): correct; deg p = k < n and g ≥ 0 give |p| ≤ Me^{nG(δ)} on {|w − x_k| ≤ 2δ}; Δ ≤ δ; Cauchy's
estimate on discs of radius δ. Theorem 2.4 is AN's Lemma 2 verbatim (q ≥ 1, D ≥ Δ > 0, separation from t_0 only, t_q free).
Remark 2.5: correct; the q = 1 case uses D ≥ Δ. Lemma 2.6: Step 1 (T⁻¹(E) = A), Step 2 (v = u − g_A harmonic on the connected set
Ĉ∖(A ∪ {0}), v → 0 on A, v → +∞ at 0), Step 3 (|Y| = b√(1 − X²/a²) ≥ b²/a ≥ a − 1 and focal distance a − |X|/a ≥ a − 1, so
dist ≥ cosh s − 1 ≥ s²/2; scaling by |ψ′| = 2/L) and Step 4 (|z| ≥ ½, |1 − 1/(zx)| ≤ 3, L = 2 sin²(θ_0/2)) are all correct, as are
the extension to unions (sin(x/4) increases on [0, 2π)) and G_S(δ) = log(1 + 2δ/r). Numerically, max g_E(T(z)) over
dist(z, A) ≤ 2δ is at most 0.82 times the bound (`code_audit1/audit_checks.py`, check 4). Lemma 2.7: correct and faithful to [CT]
(Duty 3); the nearest point z_0 lies on ∂Ω because [z, z_0) is a connected subset of C∖E meeting Ω.

§3. Lemma 3.1: I re-derived −2 log W = Σ_{j<q}(ℓ(X_j) + ℓ(y_j)) − Σ_{j≥1}(ℓ(y_0) + ℓ(y_j)) = Σ_i e_iℓ(y_i) − (q − 1)ℓ(y_0) with
c_{n_l} = n_l − n_{l−1} (1 ≤ l ≤ m) and e_i = c_i − [i = q]; so e_{n_l} ≥ 1 for l ≤ m − 1, e_q = n_m − n_{m−1} − 1 ≥ 0 and
Σe_i = q − 1. Lemma 3.2: |φ′| = |A|/|z − p|², so the factor is ∏(|y_i − p|/|y_0 − p|)^{e_i}. It is ≤ 1 exactly when the pole is
at least as far from y_0 as from the other points, which is the direction used throughout. The factor τ^{−m} does not depend on the
points. Cayley map: the two forms agree (A = −2i(p − c), |A| = 2r), and φ_p(c + (p − c)e^{iθ}) = −cot(θ/2). A random test of
Lemma 3.1 and Lemma 3.2(ii) over 2000 configurations (q ≤ 11, random poles and switching sequences) gives agreement to 4·10⁻¹³ and min e_i = 0
(check 1).

§4. Theorem A(i): B ≥ 1; the case k = n − 1 by the τ-Leja property; for k ≤ n − 2, p = y_0^* ∉ K, |y_0 − p| = 2r, the upper bound
|t_i − t_0| ≤ diam(K)/d* holds for all 1 ≤ i ≤ q including the unseparated y_q = x ∈ K, and the lower bound Δ/(2r) is needed only for
i ≤ q − 1, which is all that Theorem 2.4 asks. Separation from t_0 survives the transfer because |y_i − p| ≤ 2r. Corollary 4.1 and
Theorem A(ii) are correct (angular distance from x^* to y ≥ π − Θ, diam(K) ≤ 2r sin(Θ/2), δ = r/n² ≤ r/4, nG(δ) ≤ C,
1 + 2κ(1) = 13/4). Remark 4.2 is correct in substance; its wording "differs … only by the factor" should be "exceeds … by at most
the factor" (O4).

§5. Lemma 5.1: correct. Since q ≥ 2, the first points met counterclockwise and clockwise differ, so after a reflection the first
counterclockwise neighbour of y_0 is a separated point y_{i*}, i* ≤ q − 1. This is what handles the unseparated last point: every
y_i, including y_q, lies at counterclockwise angle ≥ θ_+ ≥ θ_Δ. The covering argument (open arc of length ¾θ_Δ contains at most one
separated point; two open arcs of length 2ε cannot cover the closed arc P of length 4ε ≤ π/2) and sin(x/8) ≥ sin(x)/8 (concavity) are
correct. A direct implementation of the proof on 464 random and antipode-clustered configurations always gives (V1) and gives
min_i|y_i − p| ≥ 0.133Δ ≥ Δ/8 (check 2). Proposition 5.2: (a) the bound I_τ ≤ (2/τ²)(16rD/Δ²)^κ is correct (D′/Δ′ = 16rD/Δ² ≥ 8,
y_q controlled by (V2)), and so is I_τ ≤ (2/τ²)(32r²/Δ²)^κ; but the statement writes these as a chain
"… (16rD/Δ²)^κ ≤ … (32r²/Δ²)^κ", whose second inequality fails when D > 2r, which the hypotheses allow (|y_i − y_0| ≤ D with D
arbitrary). The proof only says "D ≤ 2r may be assumed", which justifies each bound but not the displayed chain (R1). (b) Thales
|y_i − y_0^*|² = 4r² − |y_i − y_0|², ratio 2rD/(Δ√(4r² − D²)) ≥ D/Δ ≥ 1, and the case D ≤ √3r are correct. (c) 16/s and 2/√(4 − s²)
cross at s² = 256/65 with value √65 (check 3); the use of D/Δ ≥ 1 in (b) is correct. Exact computation of I_τ by dynamic
programming shows each of (a)–(c) holds in all tested configurations, for τ = 1 and ½ (check 2). Remark 5.3 (F1) is correct.
Theorem B(i)–(iv), Remarks 5.4 and 5.5: correct (see Duty 2).

§§6–7. Theorem C(i)–(iii), Remark 6.1, Definition 7.1, Propositions 7.2–7.5, Corollary 7.6, Lemma 7.7, Proposition 7.8 and
Remark 7.9 are correct (see Duty 2). In Proposition 7.3, q(Δ/2)² ≤ (D + Δ/2)² and (1 + 2D/Δ) ≤ 3D/Δ give the constants
(3A, 9^A C).

Fixes F1–F6 of the audits of the result:
- F1 (q ≥ 2): applied in Lemma 5.1, Proposition 5.2, Remark 5.3, Proposition 7.4 and Remark 2.5.
- F2 ([CT] Theorem 1.7, pp. 562–563, no. 3–4): applied; verified against the journal text (Duty 3).
- F3 ([Po] v2 conditional): applied (Remark 2.5, the sentence after Theorem A, Related work, bibliography "preprint (unrefereed)").
- F4 ("up to (A, C) ↦ (3A, 9^A C)"): applied in §9 and Proposition 7.3.
- F5 (failure of the AN form conditional on Hauke or on numerics): applied in the abstract, Proposition 7.8, Remark 7.9, Remark 7.10
  and §9, **but not in the first clause of the Sudler sentence of the introduction** ("The hypothesis of mutual separation cannot be
  weakened to the separation from y_0 assumed in [AN]:"), which states unconditionally what is proved only under (H); the
  unconditional result (Corollary 7.6) concerns the constant 2 of the Key Lemma for τ = 1 (R2).
- F6 (no overclaim for general K): applied.

Verdict: PASS WITH FIXES (R1, R2).

## Duty 2 — blind check of the 13 statements beyond the verified list

Each item was re-derived from the statement, without using the writer's notes; numerical cross-checks are in
`code_audit1/audit_checks.py` (output `audit_checks.txt`, about 15 s, single-threaded).

| # | Item | Verdict | Notes |
|---|---|---|---|
| 1 | Lemma 2.6, Steps 1–4, unions of arcs, regularity | VALID | Duty 1, §2; check 4 (worst ratio 0.82). |
| 2 | Lemma 2.7, passage from [CT] to G_E(δ) ≤ 2^βCδ^β | VALID | r_0 = 1 by boundedness of g_E on compact sets; nearest point on ∂Ω; matches [CT, (5.3)]. |
| 3 | Lemma 5.1, written form | VALID | Reflection handles y_q; covering argument; sin(x/8) ≥ sin(x)/8; check 2 (min ratio 0.133 ≥ 0.125). |
| 4 | Proposition 5.2 constants; Proposition 7.4(ii), (iii); 65^{1/4} in Theorem B(i) | VALID WITH FIXES | All bounds correct; the chain in (a) must be split (R1). √65 crossing and 2·65^{κ/2}/τ², 2^{1+κ}τ^{−2} correct. |
| 5 | Theorem A(ii) and its constant | VALID | (2/τ²)[2tan(Θ/2)e^C/τ]^κ n^{1+2κ}, C = √6/sin(θ_min/4). |
| 6 | Theorem B(ii)–(iv), small-n case of (iv) | VALID | δ = r/n with nG ≤ 2; δ = r/n² with nG ≤ C; for 2 ≤ n < 2^β, δ = ½ gives nG < M, and n ≤ n^{1+2κ/β}. |
| 7 | Theorem C(ii) with exponent 1/τ_a; constant in C(iii) | VALID | ‖Q‖_T ≤ 1 + Λ′ via z^N − Q = Σ x_k^N L′_k; |ρζ − x|² = (1 − ρ)² + ρ|ζ − x|²; dominated convergence; h(a) ≥ M_0(1 − 1/τ_a); c_a is Theorem B(ii) at τ_a; n = 2 case. |
| 8 | Remark 6.1 | VALID | (1) gives exponent 1 + 2κ_a + C; (2) x_{2^m} = 0 is admissible for τ ≤ ½ since max_{D̄}|z^k − 1| = 2. |
| 9 | Corollary 7.6 | VALID | f_α(2) = min(P_2, P_1²) = 2.518315… > 2. For τ < 1 the same configuration has I_τ = P_2/τ, which exceeds 2/τ² only for τ > 2/P_2 ≈ 0.794 (check 5); the corollary claims only τ = 1. |
| 10 | Lemma 7.7; Proposition 7.8 | VALID | Each rule raises the multiplicity of the largest index it changes; z(F_m − 1) = ⌊m/2⌋, F_m ≤ φ^m; exponent log ρ/(2 log φ) = 0.127 for ρ = 1.13 (check 6). |
| 11 | Remark 7.9, reading of Hauke | VALID WITH FIXES | Content agrees with [Ha] v1 (Duty 3); equation numbers wrong (R3). Conditional on Hauke's computer-assisted part, as stated. |
| 12 | Remarks 5.4 and 5.5 | VALID | Jordan's inequality gives ℓ = 2r/π, L = r; f(E) uniformly perfect with γℓ/L; 2rD/(ρΔ) ≤ (4/c)(r/Δ)^{1+s}. |
| 13 | Remark 2.5 arithmetic | VALID | 1 + 2γ* = 2.261, 1 + 4γ* = 3.522 (γ* ≈ 0.6304); conditional on [Po], as stated. |

Verdict: 11 VALID, 2 VALID WITH FIXES (items 4 and 11), 0 INVALID.

## Duty 4 — novelty

- The novelty paragraph uses only "as far as we can tell", and its list of new results (τ-Leja on T with τ < 1; Leja and τ-Leja on
  arcs, finite unions of arcs and uniformly perfect subsets of circles; Leja sequences of the disc started at a ∈ D∖{0}) is exactly
  the list judged "NEW AS FAR AS WE CAN TELL" in `targets/leja-complex/audit_hostile.md` §4.2. The Möbius identity is called classical
  and its use for I_τ is claimed only as "we have not found", as in the hostile audit (item (iv)).
- No other sentence claims priority; there is no "first", "novel" or "for the first time".
- The sentence on what was known needs R4: [CP] (not read by the hostile audit) also proves polynomial bounds for conformal images of
  disc Leja sequences on sets bounded by Alper-smooth Jordan curves. The papers found in the hostile audit and in this audit that
  postdate [AN] (Andrievskii 2017 on quasiconformal arcs, [To], [Po]) give only subexponential bounds in the plane, consistent with
  the paper.

Verdict: PASS WITH FIXES (R4).

## Duty 7 — writing quality

The writing is precise, plain and in complete sentences; hypotheses are stated where they are used, and the conditional status of
Proposition 7.8 and of every use of [Po] is clear. Points to change:
- R2 (overclaim in the introduction, see Duty 1, F5).
- R5 (Related work, real line): "they give a real configuration without separation for which I_τ grows exponentially in q
  [AN, §3]" misdescribes [AN]. In [AN, §3] the configuration is x_0 = 0, x_j = (−Λ)^{j−1}, Λ = 1 + τ^{−1}; it is separated
  (|x_j − x_0| ≥ 1, and all pairs are at distance ≥ 1), and its exponential growth comes from D/Δ = Λ^{q−1}. AN use it to show that
  no bound in terms of q alone can be subexponential.
- O1: §9 says "Without mutual separation the constant 2/τ² of Theorem 2.4 fails in the plane (Corollary 7.6)"; Corollary 7.6 is for
  τ = 1 only.
- O4: Remark 4.2 "differs … only by the factor" should be "exceeds … by at most the factor".
- O6: §1.3 "For Leja sequences (τ = 1) of the closed disc with an arbitrary starting point we obtain Λ_n = O(n^A)": the case of a
  starting point on T is [Ou], not a result of this paper.

Verdict: PASS WITH FIXES (R2, R5).

## Required changes (exact text)

R1. Proposition 5.2(a), `main.tex` line 399. Replace
`\item $I_\tau(y)\le\frac2{\tau^2}\bigl(16rD/\Delta^2\bigr)^\kappa\le\frac2{\tau^2}\bigl(32r^2/\Delta^2\bigr)^\kappa$;`
by
`\item $I_\tau(y)\le\frac2{\tau^2}\bigl(16rD/\Delta^2\bigr)^\kappa$ and $I_\tau(y)\le\frac2{\tau^2}\bigl(32r^2/\Delta^2\bigr)^\kappa$;`

R2. Introduction, paragraph "A missing lemma, and the failure of the Key Lemma in the plane", line 152. Replace
`The hypothesis of mutual separation cannot be weakened to the separation from $y_0$ assumed in \cite{AN}:`
by
`In the plane, the separation from $y_0$ assumed in \cite{AN} does not suffice for the conclusion of the Key Lemma, and under a lower bound for Sudler products it does not suffice for any bound $C(D/\Delta)^A$:`

R3. Remark 7.9, line 580: replace `\cite[(28)--(32)]{Ha}` by `\cite[\S2.2, (19)--(21)]{Ha}`; replace `\cite[(49)]{Ha}` by
`\cite[(28), (29) and Corollary~5]{Ha}`; replace `\cite[\S3, proof of (54)]{Ha}` by `\cite[\S3, proof of (32)]{Ha}`.
In `STATUS.md`, make the same corrections in the table row "Remark 7.9", in item 11 (replace "definition (27), shifts (31)–(32),
minorant (49)" by "decomposition and shifts §2.2, (19)–(21); minorant (28), (29), Corollary 5; ρ_H ≈ 1.13 in the proof of (32)")
and in the [Ha] line of the sources list.

R4. Introduction, paragraph "Novelty", line 155. Replace
`As far as we can tell, polynomial bounds for Lebesgue constants of Leja-type sequences were known only on subsets of the real line \cite{AN,Po} and for Leja sequences ($\tau=1$) of the closed unit disc started on the unit circle \cite{CP,Ch13,Ch15,Ou}; for general compact sets in the plane only subexponential growth was known \cite{TT,To}.`
by
`As far as we can tell, polynomial bounds for Lebesgue constants of Leja and $\tau$-Leja sequences were known only on subsets of the real line \cite{AN,Po} and for Leja sequences ($\tau=1$) of the closed unit disc started on the unit circle \cite{CP,Ch13,Ch15,Ou}; Calvi and Phung \cite{CP} also proved polynomial bounds for the images of such sequences under the conformal map of $\{|z|>1\}$ onto the exterior of a compact set bounded by an Alper-smooth Jordan curve. For general compact sets in the plane only subexponential growth was known \cite{TT,To}.`

R5. Introduction, Related work, item "The real line", line 159. Replace
`and they give a real configuration without separation for which $I_\tau$ grows exponentially in $q$ \cite[\S3]{AN}.`
by
`and they give a real configuration for which $I_\tau$ grows exponentially in $q$, so that no bound for $I_\tau$ in terms of $q$ alone is subexponential; in this configuration $D/\Delta$ also grows exponentially in $q$ \cite[\S3]{AN}.`

Each quoted original string occurs exactly once in `main.tex`. Applying R1–R5 and O1–O4, O6 to a copy in /tmp/la1/rtest gives a
clean build (three passes, no warnings, no overfull or underfull boxes, 15 pages). After the changes, rebuild with three pdflatex
passes and recommit `main.pdf` (the md5 of `main.tex` will change).

## Optional changes

O1. §9, line 626: replace `Without mutual separation the constant $2/\tau^2$ of Theorem~\ref{thm:KL} fails in the plane (Corollary~\ref{cor:q3})`
by `Without mutual separation the constant $2/\tau^2$ of Theorem~\ref{thm:KL} fails in the plane for $\tau=1$ (Corollary~\ref{cor:q3})`.

O2. Bibitem [AN]: replace `Page and line references are to arXiv version~1.` by `Page references are to arXiv version~1.`

O3. Bibitem [Ir]: replace the title by `\emph{A uniform bound for the Lagrange polynomials of Leja points for the unit disk and applications in multivariate Lagrange interpolation}`.

O4. Remark 4.2: replace `differs from the bound \eqref{eq:AN} for subsets of $\R$ only by the factor $\cos(\Theta/2)^{-\kappa}$`
by `exceeds the bound \eqref{eq:AN} for subsets of $\R$ by at most the factor $\cos(\Theta/2)^{-\kappa}$`.

O5. `code/checks.py` docstring: replace `(about 15 s)` by `(about 2 s)`.

O6. §1.3, line 99: replace `For Leja sequences ($\tau=1$) of the closed disc with an arbitrary starting point we obtain`
by `For Leja sequences ($\tau=1$) of the closed disc started at an arbitrary point of the open disc we obtain`.

## Final verdict

VERDICT: PASS WITH MINOR REVISIONS. Required: R1 (split the false chain in Proposition 5.2(a)), R2 (hedge the unconditional
"cannot be weakened" in the introduction), R3 (correct the [Ha] equation numbers in Remark 7.9 and `STATUS.md`), R4 (novelty
sentence: Calvi–Phung's conformal-image result), R5 (correct the description of the example of [AN, §3]). Optional: O1–O6.
All 13 BEYOND items: 11 VALID, 2 VALID WITH FIXES, 0 INVALID. Build, metadata and numerics: PASS.

## Re-review (round 1)

STATUS: COMPLETE (paper auditor 1; finished 2026-12-07 21:21 UTC). Scope as requested: the inserted text only (word diff of
/tmp/lc_before_rev.tex against `main.tex`), the build, the match of the committed PDF with the source, metadata, author line,
acknowledgment, and `STATUS.md`. `AUDIT_paper_2.md` was not read. Scratch: /tmp/la1/rr1 (build), /tmp/la1/src/cp (Calvi–Phung sources).

**Inputs.** /tmp/lc_before_rev.tex has md5 ec66bcd9bb0309b8a33145205486b6a7, the same as `main.tex` at commit 8ddebe8. `main.tex` has
md5 c2799049607de4b4d50018b4d792a810 and `main.pdf` has ae7d9ceee2080013c28cbc339395312f, both as stated. Both versions of the source
have 701 lines. The 14 changed hunks are at lines 99, 120, 152, 155, 159, 363, 399, 476, 580, 626, 652, 670, 672–673 and 675–676.
Each corresponds to a row of `REVISIONS.md`, Round 1, and nothing else changed.

**(1) Novelty (line 155).**
- The attribution to Calvi–Phung is accurate. Their 2011 paper is reprinted as Chapter 1 of Phung Van Manh's thesis (Toulouse), where
  §1.5 "Alper-smooth Jordan curves", Theorem 1.13, states the following. Let ∂K be an Alper-smooth Jordan curve, let φ be the
  conformal map of the exterior of the unit disc onto the exterior of K, and let E be a Leja sequence for the closed disc with
  e_0 = 1. Then Δ(φ(E_k)) grows at most like a polynomial in k. Irigoyen's published proof of his Theorem 1.3 cites this result as
  "[4, Theorem 13]", where [4] is Calvi–Phung 2011, and the zbMATH review of [CP] (Zbl 1222.41003) says the same. [CP] gives no
  explicit exponent, so attaching the exponent to [Ir] alone is right.
- Irigoyen: in the published version (Ann. Polon. Math. 119.1, 2017), Theorem 1.3 and Corollary 1.4 are as cited.
  - Theorem 1.3 assumes |η_1| = 1 and bounds the Lagrange polynomials of Φ(η_1),…,Φ(η_N) on K by O(N^{2A/ln 2}).
  - Corollary 1.4 gives Λ_N(K) = O(N^{1+2A/ln 2}), with A depending only on K.
  - His §1.3 says that the image "will not necessarily be a Leja sequence for K".
  - In arXiv:1411.5527v2 the same statements are numbered Theorem 2 and Corollary 2. The bibitem now leads with the journal, so the
    journal numbering is the right one.
  - The only other citation of [Ir] (line 161) has no theorem number.
- The restriction to "Leja and $\tau$-Leja sequences" is consistent with the rest of the paragraph and with `audit_hostile.md`.

**(2) Remark 7.9 (line 580).** All five pointers are correct against Hauke v1.
- §2.2 gives the decomposition, with the shifts in (19)–(21), ε ∈ (−0.19, 0.3).
- (29) defines the minorant P_β, which is "computable in finitely many steps".
- §3 takes P and P* "with parameters K_0, T, δ, γ determined by Corollary 5", and part (i) of Corollary 5 is the golden-ratio case,
  ε ∈ [a,b] ⊆ [−0.19, 0.3].
- (28) is pseudo-concavity, f(x) ≥ min{f(a), f(b)} on [a,b], and Hauke notes that it holds for P_β.
- The proof of (32) gives min{P(−0.19), P(0.3)} ≈ 1.13.

The [Ha22] bibitem keeps the sentence "Section and equation numbers refer to arXiv version~1."

**(3) The real line (line 159).** My R5 is applied verbatim, with \cite[\S\S3, 5]{AN}.
- In AN v1 the example x_0 = 0, x_j = (−Λ)^{j−1} is in §3 ("The idea of the proof of Theorem 2").
- The bound τ^{−q}2^{q−1} = τ^{−1}(2/τ)^{q−1} is announced there ("as we shall see in Section 5") and proved in §5 ("Proof of the Key
  Lemma"), so the citation is correct.
- "He also states the lower bound" is appropriate for an unrefereed preprint.

**(4) Other required changes.**
- R1 (line 399) and R2 (line 152) are applied verbatim.
- The Pouchol sentence (line 120), "If the improved exponent … stated in the unrefereed preprint \cite{Po} is admissible, … ; this is
  conditional on \cite{Po}", is correct. It is slightly redundant, but no change is needed.
- Published versions, checked with Crossref and zbMATH:
  - [Ha22]: Acta Arith. 204 (2022), no. 1, 41–82 (doi 10.4064/aa211129-23-3).
  - [Ir17]: Ann. Polon. Math. 119 (2017), no. 1, 23–47 (doi 10.4064/ap4027-2-2017), with the title as printed, so leaving my O3
    unapplied is right.
  - [Ch15]: Curves and Surfaces, Lecture Notes in Comput. Sci. 9213, 2015, 109–128 (doi 10.1007/978-3-319-22804-4_9).
- The new labels [Ha22] and [Ir17] render, and no stale label remains in `main.tex` or `STATUS.md`.
- The publisher imprint in [Ch15] is ordinary bibliographic data, like the publisher in [Ra]. It is not a technology company or an AI
  lab.

**(5) Optional changes applied.** All are correct.
- Remark 4.2 (line 363), "is at most the bound \eqref{eq:AN} … times the factor $\cos(\Theta/2)^{-\kappa}$", follows from
  2r/d*(K) ≤ 1/cos(Θ/2).
- §9 (line 626), "the bound of Theorem~\ref{thm:KL} fails in the plane already for $\tau=1$ and four points". Theorem 2.4 defines D
  and Δ as the maximal and minimal distances from t_0. In Corollary 7.6, D = Δ = 1, so the bound is 2, while I_1 = P_2(α) = 2.5183….
- Remark 6.1(2) (line 476), "For every $\tau<1$, points of $\D$ close to a point of maximum on $\T$ are admissible, by continuity",
  holds because |ω_k| is continuous with maximum M > 0 on T and τM < M.
- The [AN] bibitem now reads "Page references are to arXiv version~1."
- Line 99, "started at an arbitrary point of the open disc", matches Theorem C.

**Build.** I built a copy in /tmp/la1/rr1 with three pdflatex passes (each exits 0).
- The final log has 0 warnings, no overfull or underfull boxes, no undefined references or citations, and no rerun request.
- The PDF has 15 pages, and the text contains no "??".
- The rebuilt PDF has the same size as the committed `main.pdf` (466622 bytes). It is byte-identical once /CreationDate, /ModDate and
  /ID are masked, and its pdftotext output is identical, so the committed PDF matches the source.

**Metadata, author line, acknowledgment.**
- pdfinfo shows the title unchanged, Author "Curated by Paata Ivanisvili", and empty Creator and Producer.
- Lines 1–40 (preamble, \hypersetup, the \author line) and the acknowledgment (lines 646–648, directly before
  \begin{thebibliography}) are identical to the pre-round source.

**STATUS.md** (committed at ef27179). These are correct, and "re-checked against the arXiv v1 text" is now accurate.
- The table row for Remark 7.9 (line 82) and item 11 (lines 105–106) now cite §2.2, (19)–(21), (29) with (28) and Corollary 5(i),
  the proof of (32), and Theorem 2(ii).
- The [Ha] sources line (line 123) adds that the paper cites the journal data with the numbering of arXiv v1.

**Optional (non-blocking).**
- (a) In line 155, replace `Calvi and Phung \cite{CP}` by `Calvi and Phung \cite[Theorem~13]{CP}`.
- (b) In line 580, replace `with the parameters fixed in \cite[Corollary~5(i)]{Ha}, and the bound extends` by
  `with the parameters fixed in \cite[Corollary~5(i)]{Ha}; the bound extends`. This avoids two consecutive "and" clauses.

VERDICT (re-review round 1): PASS.
