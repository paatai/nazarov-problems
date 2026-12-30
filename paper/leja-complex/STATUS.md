Curated by Paata Ivanisvili

## Version 3.8 (10:09 PT, 30 December 2026): the general question is answered; the paper stays FINAL

Note added that polynomial growth is false for some uniformly perfect sets in the plane (N162, Main Theorem of the sheet; paper leja-superpolynomial-uniformly-perfect). No theorem or proof changed. Places: abstract; Section 1.4 (one sentence, and the new item (7) of the note on later results); a note after Problem 10.1; the version line. The answers to Question 1 and to Problem 10.1 are no in general; for connected sets Question 1 is open. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 d62912c6d6b7897eb150cec2c8900c9a (before: dc866cd44c5da5cff18dacdd5613f091), `main.pdf` 22 pages.

**Later result (30 December 2026, 10:38 PT; the paper stays FINAL and is not changed).** Not in a paper: `targets/leja-general-3/constructor_B5_v2.md`, Sections 4, 5, 7 (sheet N162, result (h), second part). The paper shows that a Key Lemma for mutually separated points fails on the disc, with log I_1 ≥ c log²(D/Δ). Now the size is known up to a logarithm: log I_τ ≤ C(1 + log(1/τ))(D/Δ) log(eD/Δ) for all points of the plane with mutual distances ≥ Δ and |y_j − y_0| ≤ D, and log I_1 ≥ c·D/Δ occurs for arbitrarily large D/Δ. Checks: hostile audit and blind reconstruction (level 1) for greedy chains and weights; the translation into I_τ has one reader.

## Version 3.7 (06:16 PT, 30 December 2026): one later result; the paper stays FINAL

New item (6) in the note on later results at the end of Section 1.4, and short notes after Problems 10.2 and 10.3: the Key Lemma holds, with other constants, on all analytic Jordan curves and arcs (Problem 10.3: yes) and on two circles that lie outside each other (Problem 10.2: yes in this case); for two nested circles Problem 10.2 is open. Source: Corollary 6 of `paper/leja-graphs-cantor`, version 1.1 (final, two independent paper audits; problem N162). One reference added; new version line.
No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 dc866cd44c5da5cff18dacdd5613f091 (before: 486299a65e501cd080bff4c2eb5bb4e2), `main.pdf` 22 pages.

## Version 3.6 (19:40 PT, 29 December 2026): two later results; the paper stays FINAL

New item (5) in the note on later results at the end of Section 1.4: polynomial growth of Λ_n for the Leja sequences of all sets whose outer boundary is a finite union of piecewise C^{1,1} curves with convex corners and arcs without cusps, and Λ_n ≤ exp(C log⁴n) for all τ-Leja sequences of all uniformly perfect sets (`paper/leja-planar-sets` (final, passed two independent paper audits; problem N162, `targets/leja-general-2/AUDIT.md`)). New reference [LPS26]; new version line. Question 1.1 stays open for general K.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `486299a65e501cd080bff4c2eb5bb4e2`, `main.pdf` md5 `1037254750f871a694e52656015a27d6`, 22 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `77739f2847ee38e7b21edbd51d573965`, `main.pdf` md5 `5652d8e2410d5344b67e99b6053cc03e`. The record of that text follows.

# Status — paper/leja-complex

- Target: leja-complex (P129-Q1; problem N162). The question is whether the Andrievskii–Nazarov bound for Lebesgue constants of Leja and
  τ-Leja sequences (Λ_n ≤ 2τ⁻²n[diam(K)e^{nG(δ)}/(τδ)]^κ, κ = 9/8 + (2/λ)log(1/τ)) extends to regular compact sets K ⊂ ℂ.
  The source is V. Andrievskii and F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*
  (arXiv:2111.04607; J. Approx. Theory 275 (2022) 105699). The authors' sentence is quoted verbatim from `data/src/P129/and.naz.21.1.tex`,
  line 201 (§2 "Main results", p. 5 of the arXiv v1 PDF). Theorem 2, Lemma 1 (Separation Lemma) and Lemma 2 (Key Lemma) are restated from
  lines 211–218, 299–304 and 309–320.
- Answer, with the scope of `targets/leja-complex/AUDIT.md` (coordinator's conclusion, 11:52 PT): **partial**.
  - The bound holds, with exponent κ and an extra factor 2r/d*(K), for antipode-free regular compact subsets of circles (Theorem A).
    Arcs of angle < π give Λ_n = O(n^{1+2κ}), which is O(n^{13/4}) for Leja.
  - It holds with exponent 2κ for every regular compact subset of a circle (Theorem B). This covers τ-Leja sequences on 𝕋 for every τ,
    finite unions of arcs, and uniformly perfect subsets of circles.
  - Leja sequences on 𝕋 ⊂ K ⊂ 𝔻̄ started at a ∈ 𝔻 have Λ_n = O(n^{(1+2κ_a)(1+|a|)/(1−|a|)}) (Theorem C).
  - **Negative result (revision 2, §8):** the separated complex Key Lemma CKL_sep(τ;A,C) fails on the closed unit disc, hence on ℂ, for
    every τ ∈ (0,1], A ≥ 0 and C > 0, without any hypothesis (Theorem 8.7). Binary Leja blocks with centre 0 on circles of radii 3^{k−L}
    give I_1 = (2/3)^{L−1}2^{pL} with D/Δ = 2^p3^{L−1}; L = p gives I_1 ≥ exp(c(log(D/Δ))²) (Theorem 8.8). The stacks are not tails of
    τ-Leja sequences of 𝔻̄, or of any compact K ⊃ 𝕋, once 3^{1−L} < τ (Remark 8.9(1)), so the result does not decide Question 1.1. They
    are tails of τ-Leja sequences of suitable finite unions of discs (Remark 8.9(4)), so Problem 10.1 needs constants depending on K.
  - **Open:** polynomial growth for general regular (or uniformly perfect) K ⊂ ℂ. The reduction to CKL_sep is no longer available in the
    plane; the remaining route through Lemma 2.2 is a Key Lemma restricted to τ-Leja configurations (Problem 10.1). Next cases of CKL_sep:
    two circles and analytic curves (Problems 10.2, 10.3); τ-Leja sequences of the disc (Problem 10.4).
  - **Not claimed:** polynomial growth for general regular K; that (P) holds on 𝔻̄; that CKL_sep is strictly stronger than (P).
  - The abstract, §1.4, §8 and §10 all say this.
- Paper: `main.tex` / `main.pdf`, **20 pp.**, titled "Polynomial Lebesgue constants for Leja points on circles and discs via a Möbius transfer".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with Creator and
    Producer empty. hyperref is loaded with `hypertexnames=false`.
  - Built with three pdflatex passes (revision 2 built with TZ=America/Los_Angeles): no warnings, no undefined references, no over- or
    underfull boxes. The build ran in /tmp, so there are no auxiliary files in the repository.
  - The only mentions of companies or software agents are the required last line before the bibliography and the required attribution
    sentence that opens §8. Pouchol's preprint is called "an unrefereed 2026 preprint".
- Written from `targets/leja-complex/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
  `blind_statements.md`) and the AN source.
  - Lemma 5.1, Proposition 5.2 and the constants of Theorem B follow the blind reconstruction (Lemma V, improved constants 16rD/Δ², 32r²/Δ²,
    √65·D²/Δ²). The hostile audit checked the constructor's weaker constants (2.6, 50π, 17π).
  - The arc Green-function bound (Lemma 2.6) is the blind's Lemma G.
  - Theorem C uses the blind's sharper exponent 1/τ_a = (1+|a|)/(1−|a|). The constructor had 1 + 4|a|/(1−|a|²); that version was
    hostile-checked.
  - The Sudler part (Lemma 7.7, Proposition 7.8, the q = 3 example) follows the blind's L5 (Lemma Z, Proposition 5.1, elementary remark).
  - §8 (revision 2) is written from `blind_reconstruction_B.md` (Lemmas 2.1, 2.2, 2.4, Corollary 2.5, Theorems 3.1, 4.1, §5.4, and its
    "Errata after hostile audit C" for F1–F4), `audit_hostile_C.md` §10, `blind_reconstruction_B2.md` (τ-form of the block identity,
    b ≥ 3, the b = 6/5 example), `audit_hostile_B.md` §5.5 and §8, and the last two sections of `AUDIT.md`.
  - Literature tags are those of `audit_hostile.md`:
    - The Möbius distance identity is KNOWN (classical); its one-signed use for the AN ratio is new as far as we can tell.
    - The polynomial bounds for τ-Leja on 𝕋, arcs, unions of arcs and Cantor subsets of circles, and for the disc with x_0 ∈ 𝔻∖{0}, are new
      as far as we can tell.
    - Only subexponential growth was known before (Taylor–Totik, Totik 2023).
- Conditional statements, tagged as such in the paper:
  - Pouchol's exponent γ_τ (Remark 2.5: 1 + 2γ* ≈ 2.261 and 1 + 4γ* ≈ 3.522).
  - The unboundedness of I_1 for the golden rotation (Proposition 7.8, under (H); (H) is read off Hauke's computer-assisted proof,
    Remark 7.9). Without (H), only the identity and the q = 3 example are proved, and the growth I_1 ≈ q^{0.9} is numerical.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the coordinator's conclusion in `AUDIT.md` (hostile audit + blind reconstruction).
"Hostile-only" means verified by the hostile audit only. "BEYOND" means beyond the verified list: these items need a blind check by the paper
audits.

| Item | Statement | Status |
|---|---|---|
| §1.3 | Verbatim quote (AN line 201); AN Theorem 2 restated; Question 1.1 | from the source |
| Lemma 2.1 | Bernstein–Walsh inequality on ℂ | standard (proof included; hostile W4) |
| Lemmas 2.2, 2.3 | AN reductions in ℂ: (R1) \|L_{k,n}(x)\| ≤ I_τ(x_k,…,x_{n−1},x); (R2) mutual separation Δ = τδe^{−nG(δ)} | from [AN] (planar proofs repeated); VALID in ℂ (hostile and blind) |
| Thm 2.4 | AN Key Lemma (real), the notion of an admissible exponent | cited [AN, Lemma 2] |
| Remark 2.5 | Pouchol's γ_τ [Po, Lemma 1.1]; q = 1 makes γ_τ admissible; exponents 2.261, 3.522 | conditional (F3); arithmetic BEYOND (trivial) |
| Lemma 2.6 | Arc Green function G_A(δ) ≤ √(6δ/r)/sin(Θ/4) (δ ≤ r/4); unions of arcs; G_S(δ) = log(1+2δ/r) | blind (Lemma G); written proof BEYOND |
| Lemma 2.7 | Uniformly perfect ⟹ regular and G(δ) ≤ Mδ^β (δ ≤ ½) | cited Carleson–Totik (F2); the passage to G(δ) BEYOND |
| Lemma 3.1 | Möbius covariance of R_n with exponents e_i ≥ 0, Σe_i = q−1 | verified (Lemma 1) |
| Lemma 3.2 | Finite pole p: factor ∏(\|y_i−p\|/\|y_0−p\|)^{e_i}; I_τ(y) ≤ μ^{q−1}I_τ(φy); antipodal pole on a circle gives I_τ(y) ≤ I_τ(φy) | verified (Lemma 2) |
| Thm A(i) | AN bound with exponent κ and factor 2r·diam(K)/d*(K) for antipode-free regular K ⊂ S | verified (Theorem A) |
| Cor 4.1 | Hölder Green function ⟹ Λ_n ≤ C n^{1+κ/β} | hostile-only (Cor. A1) |
| Thm A(ii) | Unions of non-degenerate arcs inside an arc of angle Θ < π: Λ_n ≤ (2/τ²)[2tan(Θ/2)e^C/τ]^κ n^{1+2κ}, C = √6/sin(θ_min/4); O(n^{13/4}) for Leja | verified for one arc (Cor. A2); unions of arcs and the explicit constant BEYOND |
| Remark 4.2 | 2r/d* ≤ 1/cos(Θ/2) | elementary |
| Lemma 5.1 | Pole choice on a circle (q ≥ 2): (V1) \|y_i−p\| ≤ \|y_0−p\|, (V2) \|y_i−p\| ≥ Δ/8 | blind (Lemma V); BEYOND for the hostile audit |
| Prop 5.2 | Separated Key Lemma on circles (q ≥ 2): (a) (2/τ²)(16rD/Δ²)^κ ≤ (2/τ²)(32r²/Δ²)^κ; (b) antipodal pole for D < 2r, (2D/Δ)^κ for D ≤ √3r; (c) (2/τ²)(√65 D²/Δ²)^κ | verified qualitatively (Prop. 4.1 with q ≥ 2, F1); the constants are the blind's, BEYOND for the hostile audit |
| Remark 5.3 | q = 1 must be excluded (F1) | verified (F1) |
| Thm B(i) | Every regular K ⊂ S: Λ_n ≤ (2n/τ²)[65^{1/4}diam(K)e^{nG(δ)}/(τδ)]^{2κ} | verified (Theorem B); constant 65^{1/4} from the blind |
| Thm B(ii)–(iv) | K = S: (2/τ²)(2·65^{1/4}e²/τ)^{2κ}n^{1+2κ}; unions of arcs: n^{1+4κ} with e^C; uniformly perfect: (2/τ²)(2·65^{1/4}diam(K)e^M/τ)^{2κ}n^{1+2κ/β} for all n ≥ 2 | hostile-only (Cor. B1–B3, F2); explicit constants BEYOND |
| Remark 5.4 | Middle-third Cantor set on an arc; bi-Lipschitz maps keep uniform perfectness (constant γℓ/L) | BEYOND (elementary) |
| Remark 5.5 | Source of 2κ; if ρ ≥ c r^{1−s}Δ^s could be arranged, the exponent would be (1+s)κ | BEYOND (conditional remark) |
| Thm C(i) | x_k ∈ 𝕋 for k ≥ 1, and (x_k)_{k≥1} is τ_a-Leja on 𝕋 | verified |
| Thm C(ii) | Λ_n ≤ (1+Λ′_{n−1})^{1/τ_a} + Λ′_{n−1}/τ_a, via ‖Q‖_𝕋 ≤ 1+Λ′ and the Poisson bound ‖Q‖/\|Q(a)\| ≤ ‖Q‖^{1/τ_a} | verified (blind's sharper exponent; hostile checked 1+4\|a\|/(1−\|a\|²)) |
| Thm C(iii) | Λ_n ≤ (1+τ_a⁻¹)(2c_a)^{1/τ_a}n^{(1+2κ_a)/τ_a} | verified polynomial growth; explicit constant BEYOND |
| Remark 6.1 | (1) \|Q(a)\| ≥ n^{−C} would give exponent 1+2κ_a+C; (2) for τ ≤ ½, τ-Leja sequences of 𝔻̄ can leave 𝕋 | BEYOND (elementary) |
| Def 7.1, Prop 7.2 | CKL_sep(τ;A,C) ⟹ Λ_n ≤ max(C,1/τ)n[diam(K)e^{nG(δ)}/(τδ)]^A; uniformly perfect ⟹ O(n^{1+A/β}) | hostile-only (Prop. 7.1, F2) |
| Prop 7.3 | Packing q ≤ 9(D/Δ)²; equivalence with C(qD/Δ)^A up to (A,C) ↦ (3A, 9^A C) | hostile-only (Prop. 7.2, F4) |
| Prop 7.4 | CKL_sep on lines (AN) and circles (2κ, 2·65^{κ/2}/τ²); D ≤ √3r: 2^{1+κ}τ⁻²(D/Δ)^κ | hostile-only (Prop. 7.3); constants from Prop 5.2 BEYOND |
| Prop 7.5 | Sudler identity I_1(y) = f_α(q−1) for y_0 = 0, y_j = e^{2πi(j−1)α} | verified (Prop. 7.4 identity; empty composition for q = 1) |
| Cor 7.6 | q = 3, golden α: I_1 = P_2(α) = 2.5183… > 2, so the AN constant fails for four complex points | BEYOND (blind's elementary remark; not hostile-checked) |
| Lemma 7.7 | Zeckendorf count is subadditive (rewriting rules; termination by lexicographic order) | blind (Lemma Z); written termination argument BEYOND |
| Prop 7.8 | Under (H): I_1(y) ≥ ρ^{z(q−1)}; q = F_m: ≥ ρ^{−1/2}q^{log ρ/(2 log φ)} | blind (Prop. 5.1), conditional on (H); explicit power BEYOND |
| Remark 7.9 | (H) with ρ = ρ_H = min{P(−0.19), P(0.3)} ≈ 1.13 from Hauke (N ≥ 22: decomposition §2.2 with shifts (19)–(21), minorant (29) with (28) and Corollary 5(i), evaluation in the proof of (32), Thm 2(ii)); N ≤ 21 finite check | blind's reading; re-checked against the arXiv v1 text; computer-assisted part not re-verified |
| Remark 7.10 | Numerics: log I_1 = 4.021, 6.247, 8.004, 8.882 at q−1 = 88, 986, 6764, 17710; ratio 0.89–0.91; Zeckendorf-optimal compositions; min P_N^{1/z(N)} = P_1 for N ≤ 10⁵ | numerical evidence (reproduced by `code/checks.py`) |
| §8 (opening) | Pairing R_n = ∏ξ_j (8.1); I_τ ≥ τ⁻¹I_1; scale pairs; the canonical scale pair has the smallest D/Δ | verified (B Fact 1.3; audit C) |
| Lemma 8.1 | \|ω_k\| ≤ 2^{σ_1(k)} on 𝔻̄ with equality at v_k (bit reversal); cited [Ch15, Thm 2.2], formula (2.4) v1 / (2.3) v2 | verified (B Lemma 2.1; F3 applied) |
| Lemma 8.2 | I_τ(V_q) = τ⁻¹2^{σ_1(q−1)}; I_1(V_{2^p}) = 2^p | verified (B Lemma 2.2 for τ = 1; B2 Theorem 1.2 for all τ) |
| Remark 8.3 | (0,v_0,v_1,…) is a Leja sequence of 𝔻̄ and Lemma 2.2 is an equality for it; separation from y_0 allows no bound without (H); V_{2^p} alone has D*/Δ* ≍ q (p ≥ 3) | verified (B Remark 2.3; "p ≥ 3" is the editor's precision: for p = 2, Δ* = 1) |
| Lemma 8.4 | Stacking: (a) separation b^{1−L}min{d(w), 1−b⁻¹} over all pairs; (b) b ≥ 3 ⟹ I_1(Y) ≥ (1−b⁻¹)^{L−1}I_1(w)^L | verified (B Lemma 2.4; F4 applied) |
| Remark 8.5 | b ≥ 3 used only in Step 3; b = 6/5, L = 3 example: ratio² = 286049569/1008189504 | B2 (exact computation, `code_blind_B2/check_U2.py` Part F); reproduced by the editor in scratch; not hostile-audited |
| Cor 8.6 | Binary stacks: Y ⊂ 𝔻̄, separation 3^{1−L}2^{−p}, I_1 = (2/3)^{L−1}2^{pL}; canonical pair for L ≥ 2 | verified (B Corollary 2.5; F2 applied) |
| Thm 8.7 | CKL_sep(τ;A,C) fails on 𝔻̄ (every set containing a closed disc) for all τ, A, C | verified (B Theorem 3.1; F1 applied to the remark after it) |
| Thm 8.8 | L = p: I_1 = (2/3)^{p−1}2^{p²} ≥ exp(c(log(D/Δ))²), c = log2/(2(log6)²); also with D*/Δ*; I_1 ≥ exp((log2/8)(log q)²) | verified (B Theorem 4.1; c′ = log2/8 from audit C) |
| Remark 8.9 | Scope: (1) not tails of τ-Leja sequences of 𝔻̄, or of any compact K ⊃ 𝕋, once 3^{1−L} < τ; for other compact sets this fails, see (4) (audit 4 R1.3); (2) Leja sequences of the disc; (3) on {0} ∪ L circles every exponent is ≥ L; (4) for τ < ∏_{j=1}^{L−2}(1−3^{−jN}) the stack Y_{L,3}(V_N) is a tail of a τ-Leja sequence of a regular finite union of discs (smallness constants depending on N, L and τ), so Problem 10.1 needs constants depending on K (audit 4 R1.6) | verified ((1), (2): B §5.4; (3): B §5.2(iii), also B2 and `AUDIT.md`). R1.3 and R1.6: applied in full (revision 3.2); R1.6 blind-checked in `blind_T1.md` (T1 VALID; the threshold is exactly what the proof gives and is sharp for this family) |
| §8, one sentence | Golden-ratio blocks on concentric circles also refute CKL_sep under (H) | verified (B Theorem 4.3; not reproduced) |
| §9, Table 1 | Lebesgue constants of discrete Leja/τ-Leja sequences; \|Q(a)\| ∈ [0.70, 7.55]; random checks of (3.1) and of the antipodal transfer | numerical evidence (`code/`) |
| §10 | Problems 10.1–10.5; Problem 10.1 is now a Key Lemma restricted to τ-Leja configurations, with A, C depending on τ and K. The paragraph after it says that the constants must depend on K, by Remark 8.9(4) and Theorem 8.7 (audit 4 R1.5). It also records the version with A, C independent of K for the scale pair (diam K, τδe^{−nG(δ)}) of Lemma 2.3, which is all that the proof of Proposition 7.2 uses; the tails Y_{L,3}(V_N) of Remark 8.9(4) satisfy it with A = 1, C = 1/τ (audit 4 O2) | open. R1.5 and O2: applied in full (revision 3.2); the last O2 sentence is the coordinator's precise form, limited to the tail. The statements about Remark 8.9(4) rest on R1.6, blind-checked in `blind_T1.md` (T2 VALID; T3) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma 2.6, as written: Steps 1–4 (Joukowski comparison g_A ≤ g_E∘T, the bound g_{[−1,1]}(w) ≤ √(2 dist(w,[−1,1])) via the ellipse
   distance, |T(z)−T(x)| ≤ 3δ), and the extension to unions of arcs and to regularity.
2. Lemma 2.7: the passage from Carleson–Totik's uniform Hölder continuity to G_E(δ) ≤ 2^βCδ^β for δ ≤ ½ (r_0 = 1 by boundedness; the nearest
   point of E lies on ∂Ω).
3. Lemma 5.1 (pole with (V1) and (V2) |y_i − p| ≥ Δ/8), in the written form: Thales reformulation, reflection so that y_+ ≠ y_q, the arc P of
   length θ_Δ/2, the covering argument with ε = θ_Δ/8, and sin(x/8) ≥ sin(x)/8.
4. Proposition 5.2: constants 16rD/Δ² and 32r²/Δ² in (a), the antipodal bound (b) with 2rD/(Δ√(4r²−D²)) and (2D/Δ)^κ for D ≤ √3r, and the
   crossing at s² = 256/65 giving √65 in (c). This includes Proposition 7.4(ii), (iii) and the constant 65^{1/4} in Theorem B(i).
5. Theorem A(ii) for finite unions of non-degenerate arcs inside an arc of angle Θ < π, with the constant (2/τ²)[2tan(Θ/2)e^C/τ]^κ,
   C = √6/sin(θ_min/4).
6. Theorem B(ii)–(iv), explicit constants. This includes the small-n case of (iv): δ = ½ for 2 ≤ n < 2^β.
7. Theorem C(ii) with the exponent 1/τ_a (Poisson argument with dominated convergence, |ρζ − x|² = (1−ρ)² + ρ|ζ − x|²), and the explicit
   constant in Theorem C(iii).
8. Remark 6.1: (1) the effect of a bound |Q(a)| ≥ n^{−C}; (2) for τ ≤ ½, x_{2^m} = 0 continues a τ-Leja sequence of 𝔻̄.
9. Corollary 7.6: I_1(y_0,…,y_3) = min(P_2, P_1²) = P_2(α) = 2.5183… > 2.
10. Lemma 7.7 (rewriting rules, termination by lexicographic order of multiplicities) and Proposition 7.8's explicit lower bound
    ρ^{−1/2}q^{log ρ/(2 log φ)} along q = F_m. This uses z(F_m − 1) = ⌊m/2⌋ and F_m ≤ φ^m.
11. Remark 7.9: the reading of Hauke. N ≥ 22 is the standing assumption of [Ha, §3], with N < 21 checked there by explicit computation.
    The shifted factors are ≥ ρ_H = min{P(−0.19), P(0.3)} ≈ 1.13 (decomposition §2.2, shifts (19)–(21), minorant (29) with (28) and Corollary 5(i), evaluation in the proof of (32)), and
    min_N P_N = P_1 (Theorem 2(ii)). Hence P_N(α) ≥ P_1(α)ρ_H^{z(N)−1} ≥ ρ_H^{z(N)} for N ≥ 22; the finite check covers N ≤ 21.
12. Remark 5.4 (Cantor subset of an arc; bi-Lipschitz invariance with constant γℓ/L) and Remark 5.5 (conditional exponent (1+s)κ).
13. Remark 2.5: the arithmetic 1 + 2γ* ≈ 2.261 and 1 + 4γ* ≈ 3.522 (conditional on [Po]).
14. Remark 8.5 (revision 2): the b = 6/5, L = 3 example with ratio² = 286049569/1008189504, from B2's exact computation (reproduced by the
    editor in scratch); not hostile-audited. Not used in any proof.
15. Remark 8.3 (revision 2): the canonical pair of V_{2^p} alone is stated for p ≥ 3 (for p = 2 the adjacent chord √2 exceeds 1, so Δ* = 1).

## References
Sixteen items.
- Checked against sources kept outside the repository (arXiv TeX in /tmp, and `data/src/P129/` for AN):
  - [AN]: the quote (line 201), Theorem 2 (lines 211–218), Lemma 1 (lines 299–304), Lemma 2 (lines 309–320). §3 contains (R1), the universal
    bound τ⁻¹(2/τ)^{q−1} and the exponential example (lines 273–296). §2 cites Carleson–Totik pp. 562–563 (line 197), and the n^{13/4}
    remark is at lines 197–199.
  - [Po] (arXiv:2607.01836v2, TeX and .bbl): title; Lemma 1.1 (γ_τ, q ≥ 2), Remark 1.1 (log₂(3/2)), Theorem 1.1 (lower bound with the
    Widom factor), Theorem 1.2 (n^{1+γ_τ}); the phrase "requires significantly new ideas". Its .bbl gives the bibliographic data of [AN],
    [BCC], [CP], [Ou], [Ch13], [TT], [To].
  - [Ou] (arXiv:1607.02006 TeX): title; the statements of [BCC] (structure of disc Leja sequences), [CP] (O(k log k), Λ_{2^n−1} = 2^n − 1,
    conjecture Λ_k ≤ k), [Ch13] (2k), [Ir] (π e^{3π}; title from its bibliography) and its own bound 2^{−p_0/2}k.
  - [Ch15] (arXiv:1503.01731 TeX): title; Λ_k ≤ 3√(k(2^{σ_1(k)} − 1)) with σ_1(k) the number of ones in the binary expansion of k.
  - [Ha] (arXiv:2111.12974v1 full text): §§2.2, 2.3, 3; (19)–(21), (28)–(29), Corollary 5(i), proof of (32), Theorem 2(ii), N ≥ 22. It is cited with its journal data (Acta Arith. 204 (2022), 41–82) and the numbering of arXiv v1.
- Not inspected directly; statements taken from `NOTE.md` and `audit_hostile.md`, which checked them:
  - [CT]: Theorem 1.7 and pp. 562–563, as read by the hostile audit.
  - [TT]: subexponential growth on [−1,1] and on sets with piecewise C² outer boundary.
  - [To]: Λ_n^{1/n} → 1 for Leja and τ-Leja sequences on every compact set of positive capacity.
  - [BP], [Le], [Ra] and [Ze]: standard. [Ra] is cited by chapter and section only (§4.2 for regularity of continua).

## Reproducibility (`code/`)
Both scripts are single-threaded (numpy, mpmath) and each output file reproduces exactly on rerun.
- `code/lebesgue_table.py` runs in about 7 s; its output is `code/lebesgue_table.txt` (Table 1). It is an adaptation of the constructor's
  `code_A/leja_num.py` with an edited docstring; the output is identical.
- `code/checks.py` runs in about 2 s; its output is `code/checks.txt`. It checks:
  - λ, the crossing √65 and P_1, P_2 (Cor 7.6);
  - the identity (3.1) and the antipodal transfer by brute force over all switching sequences (max log-error 5·10⁻¹³);
  - the Sudler identity against a direct O(q²) evaluation of I_1 for q ≤ 119;
  - (H) for N ≤ 21 in 50 digits and min P_N^{1/z(N)} for N ≤ 10⁵;
  - the golden-rotation growth up to q − 1 = 17710, with optimal compositions;
  - |Q(a)|, Λ′ and Λ_n for disc Leja sequences started at a ∈ {0.3, 0.7, 0.9}.

## Status
**FINAL (revision 3.5: dated note on later results)** (2026-12-22 07:23 PT). Paper audits 3 and 4 both confirmed revision 3.3;
revision 3.4 changes only the acknowledgments sentence, and revision 3.5 adds only the note and the sentences that point to it (no
mathematical change; `REVISIONS.md`, Revision 3.5). main.tex md5 6a2bb6d10cb8ed0e24014af23028b4a3, main.pdf md5 c56144059b7b47d508a4185ee5cc3f0e, 21 pp.
- **What has been settled since** (details in the note, Section 1.4): Question 1.1 for 𝕋 ⊂ K ⊂ 𝔻̄, Problem 10.4 and the second question of
  Problem 10.5 (`paper/leja-plane`, Theorem 1); Problem 10.3 for analytic convex arcs of turning at most π/4 (Theorem 2 there). Still open:
  Question 1.1 and Problem 10.1 for general K, Problem 10.2, and Problem 10.3 for other curves. The section "Answer" at the top of this
  file describes the state before these results.
- **Revision 2** (2026-12-20 23:27 PT; `REVISIONS.md`, Round 2): main.tex md5 21b81314…, main.pdf md5 c0b04691…, 20 pp.
  - The verified negative answer to the former Problem 9.1 (CKL_sep fails on 𝔻̄ for every τ, A, C) is recorded in the new
    §8, with complete proofs.
  - Problem 10.1 is rewritten as a Key Lemma restricted to τ-Leja configurations.
- **Paper audit 3** (bc-eab44888, 2026-12-21 00:03 PT): **PASS WITH MINOR REVISIONS** (`AUDIT_paper_3.md`, md5 c6d0f37a…;
  `code_audit3/`, all checks PASS).
  - §8 is correct and fully proved, except one unproved sentence: R5, the Sudler-route sentence at l.718.
  - R1–R6 are scope wording: "not tails of τ-Leja sequences *of the closed disc*", Theorem 8.8 refutes only a sufficient
    condition, Remark 8.9(1), the Problem 10.1 paragraph, and Remark 7.10 made consistent with §8.
- **Paper audit 4** (bc-1fd6cbe1, 2026-12-21 00:18 PT): **PASS WITH MINOR REVISIONS** (`AUDIT_paper_4.md`, md5 69c679a3…;
  `code_audit4/`). Every §8 proof re-derives from the text alone.
  - R1.1–R1.5: scope wording (the non-tail property is disc-only, Lemma 2.2 is an upper bound), and Problem 10.1 with
    constants depending on K.
  - R2: a proof of the (H) sentence, independent of audit 3's R5 argument.
  - R1.6: a NEW CLAIM (finding F1), with a proof sketch and 320-digit numerics. The stacks Y_{L,3}(V_{2^p}) are tails of
    τ-Leja sequences of suitable finite unions of discs, for every τ < ∏(1−3^{−j2^p}). So Problem 10.1 with K-independent
    constants has a negative answer for every τ < 1.
- **Revision 3** (2026-12-21 00:27 PT, bc-4e2592b0; `REVISIONS.md`, Round 3): main.tex md5 ed96ee32…, main.pdf md5 9cc7b1ec…, 20 pp.
  The build is clean: three passes, no warnings, no undefined references.
  - Applies audit 3 R1–R6 merged with audit 4 R1.1–R1.5 and R2. The (H) sentence carries audit 3's two-line Diophantine
    proof as a parenthesis.
  - Also applies audit 3 O3 (wording only).
  - R1.6 and the two sentences that depend on it are not applied.
- **Round-3 confirmations:**
  - Paper audit 4 (2026-12-21 00:34 PT): **CONFIRMED**, no required changes (`AUDIT_paper_4.md`, md5 a19a58f8…). Every applied item is
    correct, and the combined (H) proof at l.718 is consistent; it was checked exactly for j ≤ 10⁶ and N = F_m ≤ 832040.
    No new error, overclaim or inconsistency; the text and metadata of the rebuilt PDF match the committed main.pdf.
  - Paper audit 3 (2026-12-21 00:35 PT): **CONFIRMED**, conditional on one verbatim wording fix (N1, l.785: the answer
    without the restriction is negative "for K = 𝔻̄", since CKL_sep holds on lines and circles). Every other item is
    correctly applied (`AUDIT_paper_3.md`, md5 820fb33c…). N1 was applied verbatim in revision 3.1 (2026-12-21 00:37 PT; main.tex md5
    1eb6ff5d…, main.pdf md5 2ab63e73…, 20 pp.; the PDF text differs only in that sentence).
- **Blind check of R1.6** (bc-a22b74a9; `blind_T1.md`, md5 2cd2f0c2…; brief `blind_T1_statements.md`):
  - T1 **VALID**, with explicit parameters ϑ = min{3^{−4L²N}, (1−τ/T)/(12LN)}, ε_m = ϑ^{L−2+m}, η = 3^{1−L}ϑ^{2L}, where
    T = ∏_{j=1}^{L−2}(1−3^{−jN}). The threshold T is exactly what the proof gives, and it is sharp for this family.
  - T2 **VALID**: Problem 10.1 with constants independent of K has a negative answer for every τ < 1.
  - T3: no bearing on Question 1.1, on τ = 1, or on Problem 10.1 with constants depending on K. The tails satisfy the
    inequality used in the proof of Proposition 7.2, for the scale pair (diam K, τδe^{−nG(δ)}), with A = 1 and C = 1/τ.
- **Revision 3.2** (2026-12-21 01:08 PT, bc-4e2592b0; `REVISIONS.md`, Round 3.2; amended in place 01:18 PT, "Round 3.2,
  amendments"): main.tex md5 3f8c9779…, main.pdf md5 fb6edbec…, 20 pp. (as committed in a81a9fe1, before the amendments:
  8a3701a7…, 069f81b0…). The build is clean: three passes, no warnings, no undefined references, no over- or underfull boxes.
  - Audit 4 R1.6 (new Remark 8.9(4)), the R1.3 clause and the R1.5 sentence are applied in full, with blind T1's τ wording
    fix: the smallness constants depend on N, L and τ, and the sets on L, p and τ.
  - Audit 4 O2 is applied after Problem 10.1. Its last sentence is the coordinator's precise form, limited to the tail
    Y_{L,3}(V_N).
  - Amendments (editor's flags, accepted by the coordinator): in Remark 8.9(4), "Choose 0 < η < ε_L < ⋯ < ε_2 ≪ 1", so that
    ε_2 is small also for L = 2, as the τ-Leja property and the disjointness of the discs need; "the conclusion can fail" in
    Remark 8.9(1) and in (4); in (4) the index of the levels above m is ℓ (j is already used in (4)).
- **Round-3.2 confirmations:**
  - Paper audit 4 (2026-12-21 01:26 PT): **CONFIRMED**, no required changes (`AUDIT_paper_4.md`, "Round 3.2 confirmation",
    md5 daba61ab…). The amendments are correct. In particular, the L = 2 failure without ε_2 ≪ 1 is reproduced, and
    nothing else changed between the revisions. Optional O3 (a clause on the discs B_{ℓ,t} in Remark 8.9(4)) is deferred
    unless audit 3 requires changes.
  - Paper audit 3 (2026-12-21 01:37 PT): **CONFIRMED**, conditional on one verbatim scope fix (N2, the paragraph after
    Problem 10.1: the dependence of the constants on K is claimed for τ < 1 only, since the configurations of Remark
    8.9(4) are never 1-Leja). Everything else is intact: the diff from 3.1 has exactly the three recorded hunks, and Remark
    8.9(4) was re-derived, with an exact and sharp threshold. The O2 sentences are correct. The build is clean
    (`AUDIT_paper_3.md`, md5 1d7981da…; `code_audit3/check_remark89_4.py`, PASS).
- **Revision 3.3** (2026-12-21 01:39 PT; `REVISIONS.md`, Round 3.3): N2 applied verbatim by the coordinator, with nothing
  else changed. main.tex md5 bfd8307b… (identical to audit 3's patched copy), main.pdf md5 bbb21ad8…, 20 pp. The build is
  clean, and the PDF text differs from 3.2 only in that sentence.
- **Round-3.3 check:** paper audit 4 (2026-12-21 01:39 PT): **CONFIRMED**, no objection (`AUDIT_paper_4.md`, "Round 3.3
  check", md5 d19af67c…). The diff from 3.2 is the single N2 hunk, and the sentence is correct and consistent with Remark
  8.9(4), Problem 10.1, O2 and Problem 10.4. The rebuilt text is identical to the committed PDF.
- **FINAL** (2026-12-21 01:42 PT): revision 3.3, main.tex md5 bfd8307b…, main.pdf md5 bbb21ad8…, 20 pp. The N162 sheet
  records the τ-Leja tails of Remark 8.9(4).
- **Revision 3.4** (2026-12-21 02:55 PT; `REVISIONS.md`, Revision 3.4): acknowledgments only. main.tex md5
  0e2a464f28ca80e9e730026f4fdb413f, main.pdf md5 86b530b19c9e015c9232b10bb5278114, 20 pp. (unchanged). The build is clean
  (three runs of `TZ=America/Los_Angeles pdflatex`, aux files removed, Author "Curated by Paata Ivanisvili"), and the PDF
  text differs from 3.3 only in the acknowledgments line.
- N1, the acknowledgments line: since revision 3.4 it follows `targets/ROLES.md` lines 7–9 (continuation-run rule for new
  versions). The Acknowledgments subsection reads exactly the sentence prescribed there, which replaces the first-run
  sentence of line 67; that exception does not apply to the versions made in this run.

Previous status: **FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 c2799049…, main.pdf md5
ae7d9cee…, 15 pp.). All required changes of both audits are applied (see `REVISIONS.md`); novelty restricted to Leja and τ-Leja sequences,
crediting Calvi–Phung and Irigoyen for conformal images of disc Leja sequences; Hauke-dependent statements conditional. Marked final
2026-12-07 13:22 PT.
