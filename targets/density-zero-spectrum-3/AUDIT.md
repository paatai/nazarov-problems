Curated by Paata Ivanisvili

# AUDIT — target `density-zero-spectrum-3` (N161; 22 December 2026, PT)

**Question.** F. Nazarov, A. Olevskii, *A function with support of finite measure and "small" spectrum* (arXiv:1701.09114; 2018), Remark at the end of Section 2: can the spectrum Q of a nonzero F ∈ L²(ℝ) that vanishes off a set of finite measure have *uniform* density zero, that is, sup_x|Q∩(x−R,x+R)|/(2R) → 0?

This file has three parts: the answer (here), what is known about indicator functions, and the stronger forms (A)–(E).

## Verdict (22 December 2026, 06:09 PT): VERIFIED — solved, the answer is **yes**
**Theorem 1′.** For every ω : (0,∞) → (0,∞) with ω(R) → ∞ there are a real-valued F ∈ L¹(ℝ)∩C₀(ℝ), F ≢ 0, that vanishes off a set of finite measure, and R₀ such that |spec F∩(x−R,x+R)| ≤ ω(R) for all x ∈ ℝ and all R ≥ R₀. For given ε, X > 0 one can also have |{F ≠ 0}| < ε and spec F∩(−X,X) = ∅.
- With ω(R) = √R this answers the question as it is posed (Theorem 1). Best possible: ω cannot be bounded (Benedicks 1985).
- **Not an indicator function.** For F = 1_S the question of uniform density, and even D*(spec 1_S) < 1, stays **open**.

The literature status stays STILL OPEN; the status of the project changes from partial to **solved**.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | f6318f021dd425e08c7101a9f5a1877b (audited), ade56f80fe65ddbc37523fc101e0a694 (now) | first proof (pulse trains), Theorem 1; since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | dbff49b7fb04176da965d45393de49c7 | hostile audit of the first proof |
| `blind_statements_A.md` | 8f116a013612421a2402ba52943b403d | Theorem 1, given to reconstruction A |
| `blind_reconstruction_A.md` | a9a6df81a8eb49b9e12fdcd86b668825 | reconstruction A (level 1): second proof (tree), and Theorem 1′ |
| `audit_hostile_B.md` | c3ac564dec99168a5167a573265660fc | hostile audit of the second proof and of Theorem 1′ |
| `blind_statements_B.md` | f58fde78bd4faad7eaded487dc4b4f88 | Theorem 1′, given to reconstruction B |
| `blind_reconstruction_B.md` | b01175956c6187aef114caaa6e9b5d5f | reconstruction B (level 1): third proof |

`code_A/`, `code_audit_A/`, `code_audit_B/`, `code_blind_A/`: numerical tests; no proof uses them. The files `constructor_A2*.md`, `audit_hostile_A2.md`, `blind_*_A2.md` (indicator functions) belong to the second part at the end of this file. `NOTE_indicators.md` was not checked.

## Checks
- **Hostile audit A** (05:18–05:49 PT). Theorem 1 with the first proof: VALID; four small fixes (a factor 2, one missing reason, wording).
- **Blind reconstruction A** (level 1; first complete proof 05:26 PT, final 05:41 PT). Theorem 1 VALID with another proof. New: Theorem 1′.
- **Hostile audit B** (05:49–06:03 PT). The second proof and Theorem 1′: VALID, no correction. Credits to be added (B1).
- **Blind reconstruction B** (level 1, Theorem 1′ from the statement alone; 05:30–05:56 PT). VALID, third proof; also the exact condition for a prescribed R₀ (its Section 6.1).
- **Third reading of reconstruction B** by the recorder, who is the author of both hostile audits and opened it after the second verdict was saved: read line by line, Section 6.1 included; correct.

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 1 (uniform density zero, real values, gap) | A: VALID | A: VALID | contained in the theorem |
| Theorem 1′ | B: VALID | B: VALID | theorem with proof |
| ω cannot be bounded | B: VALID | A and B: VALID | yes |
| Given ε and X; prescribed R₀ | third reading: VALID | B: proved | theorem; Remark (c) |

**The proof on the sheet** is a short version written by the recorder. It takes the tree and the order of the choices from the second proof, and the quasi-norm Σ|c|^{1/4} for the sizes from the third. Every step is a step of one of the two checked texts, but this arrangement itself has not yet been read by a second person.

## Fixes
F1–F4 of audit A and the credits of audit B are listed as errata at the end of `constructor_A.md` and respected on the sheet.

## Known and new
- **New as far as we can tell:** Theorem 1′ and Theorem 1. No earlier example with uniform density zero was found, neither on ℝ nor on the circle.
- **Known:** the case x = 0, even with indicator functions (Nazarov–Olevskii). ω cannot be bounded (Benedicks 1985; Amrein–Berthier 1977). The single step, a product with a polynomial q(λt) of mean value 1, and separate frequencies for single pieces: Men'shov's correction method (Olevskii 1985, Section 1). Correction theorems with sparse spectrum (Arutyunyan 1984; Kislyakov; Ivanisvili–Kislyakov 2010; Kislyakov 2019 for ℝⁿ): the prescribed set contains arbitrarily long intervals. A separate frequency for each piece of bounded bandwidth, for approximation in L^p with p < 1: Aleksandrov 2008, Theorem 5.12. Almost everywhere convergent series with almost lacunary spectrum: Kozma–Olevskii 2001. Trains of short intervals at the integers: Kargaev–Volberg 1992.
- Searches of 22 December 2026 by three readers: arXiv, Crossref, OpenAlex, Semantic Scholar, zbMATH, web, preprint servers; all works that cite the source.

## Open
(1) Indicator functions. (2) Whether the spectrum can lie in Λ+[−W,W] for a Riesz skeleton Λ (Problem 1 of `paper/density-zero-spectrum`).

## Outdated statements (not changed)
`paper/density-zero-spectrum/main.tex`: l. 53 (abstract, "We do not answer this question"), l. 144 and l. 799 ("remains open, and our results are partial"), l. 811 ("A positive answer for one such skeleton answers Question …"; the implication is correct, but the question is now answered). Its theorems and its Problems 1, 1′ and 2 are not affected. `targets/density-zero-spectrum/NOTE.md` and `AUDIT.md` (state of 9 December 2026).

## Recorded
22 December 2026, 06:09 PT: sheet N161, index entry `/tmp/coord/yaml/N161.yaml`, `/tmp/coord/log/N161.md`, `/tmp/coord/progress/N161.md`, `catalog/openness/E2_approx_fourier.md` (one line).

# Second part: what is known about indicator functions (22 December 2026, PT)

**Verdict (06:35 PT): VERIFIED — two restrictions. They do not answer the question for F = 1_S, which stays open.** The status of N161 does not change (solved for functions F ∈ L²(ℝ)).

**(a) No additive correction of finite energy** (Theorem 2). Let 0 < |S| < ∞ and Q = {x : (1_S)^(x) ≠ 0}. Let α: Q → ℝ be measurable, α(0) = 0, α(x)+α(y) = α(x′)+α(y′) whenever x, y, x′, y′ ∈ Q and x+y = x′+y′. If ∫_Q|x−α(x)||(1_S)^(x)|²dx < ∞, then α(x) = x on Q.

**(b) Free frequencies** (Theorem 1, version 2). Let B_N ∈ H¹(ℝ), N ∈ ℤ^{(∞)}, not all 0, Σ‖B_N‖²_{H¹} < ∞. Let λ^{(k)} ∈ ℝ^ℕ with |N·λ^{(k)}| → ∞ for every N ≠ 0, and for every k let the numbers N·λ^{(k)} with B_N ≠ 0 have mutual distances ≥ 1. Then F_k = ΣB_Ne^{i(N·λ^{(k)})t} converges in L²(ℝ), and at most finitely many F_k are indicator functions. So a construction with square summable pieces of bounded bandwidth that works for all large frequencies gives no indicator functions. A single function is not restricted: every 1_S is of this form for special frequencies.

Corollary 3 (no indicator function with spectrum in Λ+[−W,W] if distinct points of Λ+Λ differ by more than 4W) is correct, but equivalent to the theorem on separated skeletons of the first pass (item (1) of the sheet). New is only its half-page proof.

## Files of the second part
| File | md5 | Remark |
|---|---|---|
| `constructor_A2_v2.md` | 6f2236ec843005b53e631b2275573eff (audited), 5fa027772d16130ddcbd5c68307db2fa (now) | since the audit only the section "Errata after the audit" was added |
| `constructor_A2.md` | 0138a118dde4b0fed2d68ec6967f732b | superseded: its Theorem 1 assumed Σ‖B_N‖_{H¹} < ∞ and was trivial (the F_k are then continuous) |
| `audit_hostile_A2.md` | d226428379a3f078789e380d4ea2caf2 | hostile audit of version 2 |
| `blind_statements_A2.md` | 0c678f5a763ffa24ac25832c4b3e32e3 | Theorem 1 (version 1), Theorem 2, Corollary 3 |
| `blind_reconstruction_A2.md` | 86103aeee820c079452a90f0dcf88f74 | reconstruction (level 1); Section 6 treats Theorem 1, version 2 |

## Checks of the second part
| Statement | Hostile audit A2 (final 06:22 PT) | Blind reconstruction A2 (level 1) | On the sheet |
|---|---|---|---|
| Theorem 1, version 2 | VALID | VALID, own proof (addendum of 06:13 PT, from the statement in `MAIN_READY_A2.txt`) | (b) |
| Theorem 2 | VALID | VALID (06:03 PT); conclusion for every x ∈ Q | (a) |
| Corollary 3 | VALID, equivalent to item (1) | VALID; "at least 4W" suffices | mentioned |

Both checks therefore cover version 2 of Theorem 1. The two proofs differ: the constructor compares Fourier coefficients (Φ² = Φ) and uses the continuity of Φ(·,ω); the reconstruction bounds the distance of the partial sums from {0,1} and applies the subdivision argument of (a) to t ↦ G(t,·). The recorder, who is the author of the audit, read the reconstruction completely after his verdict was saved: correct.

**Fixes** F1–F6 of the audit and the improvements of the reconstruction are listed as errata at the end of `constructor_A2_v2.md` and respected on the sheet.

**Known and new.** (a) and (b) are elementary, and new as far as we can tell. Known: a {0,1}-valued function in H^{1/2} is constant (Hardt–Kinderlehrer–Lin 1988; Bourgain–Brezis–Mironescu 2000, Theorem B.1). Step 1 of (a) is a variant of Proposition 2.7 of Jaming–Kolountzakis, New York J. Math. 9 (2003), 149–164. Their Problem 2(b) (is a set of finite measure determined up to translation by its triple correlation?) seems to be open and is closely related.

**Not on the sheet, not verified.** `audit_hostile_A2.md`, Section 7 (Theorem X and its corollary): an extension by the auditor that would answer Remark 5.8(4) of `paper/density-zero-spectrum` (separation of Λ+Λ only outside a bounded set). It has no second reader.

**Open.** Is there S with 0 < |S| < ∞ and D*(spec 1_S) = 0, or at least D*(spec 1_S) < 1?

**Recorded** (06:35 PT): sheet N161 (one new paragraph with proofs in brief, two references, two small changes of wording; `problem.tex` md5 ed267444137336cf71f1898320fb7fad, `problem.pdf` md5 08f45d0f0ee2d222638145a5b55e64ab), `/tmp/coord/yaml/N161.yaml`, `/tmp/coord/log/N161.md`, `/tmp/coord/progress/N161.md`, `catalog/openness/E2_approx_fourier.md` (one line).

# Third part: stronger forms (22 December 2026, PT)

**Verdict (08:59 PT): VERIFIED — statements (A)–(E).** The status of N161 does not change: solved for functions F ∈ L²(ℝ), open for indicator functions.

Let δ > 0 and a > 0. D*(Q) = lim_R sup_x|Q∩(x−R,x+R)|/(2R); spec F is the closed support of the Fourier transform of F.
- **(A)** Let f: ℝ → ℂ be measurable, |{f ≠ 0}| < ∞. There is F ∈ L¹(ℝ)∩C₀(ℝ) with |{F ≠ f}| ≤ δ, D*(spec F) = 0 and spec F∩(−a,a) = ∅.
- **(B)** Let f be a Schwartz function and ω(R) → ∞. There are F ∈ L¹(ℝ)∩C₀(ℝ) and R₀ with |{F ≠ f}| ≤ δ, spec F∩(−a,a) = ∅ and |spec F∩(x−R,x+R)| ≤ ω(R) for all x and all R ≥ R₀.
- **(C)** Without the gap (−a,a) one can have in addition |F−f| ≤ δ on ℝ, in (B) for every f, in (A) for continuous f with compact support. For every S of finite measure and every δ ∈ (0,1] there is a real-valued F ∈ L¹(ℝ)∩C₀(ℝ) with values in [−δ,1+δ], F = 1_S off a set of measure at most δ, D*(spec F) = 0.
- **(D)** There is a Schwartz function F ≠ 0 that vanishes off a set of finite measure, with |spec F∩(x−R,x+R)| ≤ C(log R)^C for all x and all **R ≥ 3**. More generally, every continuous f with |f(t)|+|f̂(t)| ≤ C′exp(−c|t|^{1/2}) can be changed on a set of measure at most δ into a Schwartz function F with such an estimate and with spec F∩(−a,a) = ∅; this F vanishes off a set of finite measure if and only if f does.
- **(E)** Let F ∈ L²(ℝ), F ≠ 0, vanish off a set of finite measure, and let ∫|x|^{2s}|F̂(x)|²dx < ∞ for some s > 0. Then |spec F∩(−R,R)| ≥ c log R for large R, with some c > 0. For a Schwartz function F the quotient by log R tends to ∞.

## Files of the third part
| File | md5 | Remark |
|---|---|---|
| `MAIN_READY_A3.txt` | 583c93aa373cc8d02fd069b1fa6a9555 (checked), 3622240e3ba47058dd60e76897effa5f (now) | the statements; since the checks only the errata at the end were added |
| `paper/uniform-density-zero-spectrum/main.tex` | f62bc7b28ce7e754944c16a339c26422 (checked) | first set of proofs: Theorem 1 (A), Theorem 2 (B), Proposition 5.1 (C), Theorem 3(a) (D), Theorem 3(b) (E). This is draft 1, the version that was checked. The merged version (09:00 PT) contains the corrections of both paper audits and F1, F2, F4; for its md5 see the `STATUS.md` of the paper |
| `audit_hostile_A3.md` | 7459119fbc780189c13afee248156799 | hostile audit of these proofs |
| `blind_reconstruction_A3.md` | b3e7fad4c8e1812435dd8652a3e4fbca | second set of complete proofs; `code_blind_A3/` has numerical tests, no proof uses them |
| `AUDIT_paper_1.md`, `AUDIT_paper_2.md` in the folder of the paper | b9cb0ed3a7541feced6e0844aeb6a3b7, e61bc11f56dfdce68164fc96dcefcfa6 | the two paper audits; each read every proof line by line |

## Checks of the third part
| Statement | Hostile audit A3 (final 07:38 PT) | Blind reconstruction A3 (final 08:00 PT) | Paper audits 1 and 2 | On the sheet |
|---|---|---|---|---|
| (A) | VALID | VALID, complete, level 2; another proof (Theorem A′) | correct | (A), main ideas of both proofs |
| (B) | VALID | VALID, complete, level 2; same method (Theorem MR) | correct | (B), main idea |
| (C) | VALID | VALID, complete, level 2 | correct | (C), main idea |
| (D) | VALID with R ≥ 3 | VALID, complete, level 2; own bookkeeping (Theorem D′: C′(log R)^100 for R ≥ 2), with the clarification on f | correct with R ≥ 3 (M1 of paper audit 2) | (D), main idea |
| (E) | VALID | VALID, complete, level 1 | correct | (E), with proof |

*Level.* Level 1: from the statements alone. Level 2: the reader had also the file of the verified base theorem (`blind_reconstruction_A.md`) and a hint of one sentence (start the tree from infinitely many roots, F = f − Σ corrections, use only the sizes of the Fourier transforms). For (A) the division into n+1 classes of frequencies modulo n+1 at stage n, without the auxiliary function Ψ of the paper, is the reconstruction's own; it gives also |F(t)−f(t)| ≤ C sup_s(1+|s|)⁴|f(s)|·δ^{−1.1}(1+|t|)^{−1.6} for continuous f with compact support.

*Third reading.* The recorder is the author of the hostile audit. He read the final version of the reconstruction line by line after his verdict was final: correct. Its quotation of Nazarov's inequality is from memory; the source was opened (Section 2.2 there): two sets of finite measure, an absolute constant.

**Fixes.**
- F1: reference to Kargaev 1985 (below).
- F2: O(log R) in the place of o(log R) in two sentences of the paper on smooth functions.
- F3: in (D), "into a Schwartz function with this estimate" in the place of "into such an F". The reconstruction gives the example exp(−(1+t²)^{1/2}), which has no zeros.
- F4: in (D), R ≥ 3 in the place of R ≥ 2, if one constant C is the factor and the exponent; C(log 2)^C ≤ 1.004 for every C.

F3 and F4 are the errata of `MAIN_READY_A3.txt`. For the paper: F1 and F2 are in `code_audit2/fixes_from_audit_A3.diff` (the part of F2 in the abstract is in `code_audit1/fixes.diff`), F4 is in `code_audit2/fixes.diff`. All four are respected on the sheet.

**Known and new.** (A)–(D) are new as far as we can tell (searches of 22 December 2026 by four readers). They are correction theorems in the sense of Men'shov. In the earlier theorems of this kind with sparse spectrum the prescribed set contains arbitrarily long intervals: Arutyunyan 1984; Kislyakov 1984, 2019; Ivanisvili–Kislyakov 2010; for absolutely convergent Fourier series P. P. Kargaev, Mat. Sb. 128 (1985), 133–142 = Math. USSR-Sb. 56 (1987), 131–140, Theorem 2. Kargaev's construction also gives nonzero functions on the circle that vanish on a set of positive measure and have arbitrarily few frequencies in (−R,R); it says nothing about windows with other centres. No function with a small support and a spectrum of uniform density zero was found, neither on ℝ nor on the circle; the searches included gap series and the completeness of exponentials. (E) is a direct consequence of Nazarov's inequality (St. Petersburg Math. J. 5 (1994), 663–717); it was not found stated.

**Open.** (1) Indicator functions. (2) Spectra in Λ+[−W,W] for a Riesz skeleton Λ. (3) The smallest growth of sup_x|spec F∩(x−R,x+R)| for Schwartz functions F ≠ 0 that vanish off a set of finite measure: faster than log R by (E); a power of log R is possible by (D).

**Not part of this record.** Remark 8.4 of the merged paper goes back to optional remarks of the two paper audits: (B) holds for every f of class C⁴ with compact support; the function F of this proof has an integrable Fourier transform, so the method does not apply to every continuous f with compact support. It is not on the sheet. The recorder read it (09:02 PT) and compared the quoted Theorem 2.1 of Olevskii 1985 with the source: correct.

**Recorded** (08:59 PT): sheet N161 (item "Stronger forms" with the main ideas and a proof of (E); open question (3); one new reference, two references completed; 10 pages; `problem.tex` md5 3b1201b299d70dbce0f3c4cd535f7045, `problem.pdf` md5 750d19e4cf0cddc2cf93c03092e38951), `/tmp/coord/yaml/N161.yaml`, `/tmp/coord/log/N161.md`, `/tmp/coord/progress/N161.md`, `catalog/openness/E2_approx_fourier.md` (one line).

**Note (22 December 2026, 15:52 PT).** The proof on the sheet, as arranged by the recorder (paragraph "The proof on the sheet"), has been checked since: status audit 3, sheet check c (steps (1)–(6)) and forward audit 4 (line by line) found it correct (`catalog/recheck/status_audit_3.md`, `sheetcheck_c.md`, `forward_audit_4.md`).
