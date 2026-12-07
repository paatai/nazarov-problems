# Paper audit 1 — paper/dilation-lifting

Status: COMPLETE (2026-12-07, 19:40–20:25 UTC). Audited `main.tex` md5 726572534a34a98a71691c7f4a83aa7e and `main.pdf` md5
44e8d4f36099df12fe7dd9bef982430d (21 pages); both were unchanged at the end of the audit. Independent audit: `AUDIT_paper_2.md`
was not opened. Scratch: `code_audit1/` (five scripts, about 13 kB) and /tmp/audit1.

**Verdict: PASS WITH MINOR REVISIONS.** Required changes R1–R6 (exact text at the end); optional changes O1–O7.

Summary. Every theorem, proposition, lemma and corollary is on the verified list or among the 13 BEYOND items of `STATUS.md`,
and all 13 BEYOND items are VALID. No withdrawn statement is used, and the barrier is not claimed for nonlinear combinations.
All proofs check. Citations, numerics and the build are in order. The required changes are textual:
- two passages present the right-truncation route as a (Mix⁺) route (F8 is incomplete);
- four passages state numerical failures without saying that they are numerical;
- the last sentence of §1.5 overclaims;
- Theorem D(b) calls the target value 10/11 "the sharp value";
- the paraphrase of [FGu, Theorem 2] puts Ψ on a set that is not convex.

## Duty 1. Statements, withdrawn items, fixes, proofs

### 1.1 Statements against the verified list

| Paper | Verified item (`targets/dilation-lifting/AUDIT.md`, `STATUS.md`) | Finding |
|---|---|---|
| Thms 1.1, 1.2 | cited: [NSV]; [BN, Thm 1.1] with μ(A_δ) > 0 | correct |
| Lemmas 2.1–2.4 | standard or cited; BEYOND 12 for 2.2(b), 2.3(d) | proofs correct |
| Lemmas 2.5, 2.6 | ingredients of constructor B, Thm 3.3; BEYOND 3 | proofs correct |
| Defs 3.1–3.3, 3.6, 3.7; Lemma 3.4; Prop 3.5; Lemma 3.8; Rem 3.9 | first-pass classes; constructor B Def 2.1, Facts 1.1–1.2, §1 reduction, (2.1); BEYOND 9 | match |
| Lemma 4.1 = Thm A(a) | A1 (known) | correct; credited to [BM, Lemma A.3], [NSV], [DT] |
| Prop 4.2 = Thm A(b) | A2 with fixes; BEYOND 10 | fixes applied (μ(A_δ) > 0; Dirac case) |
| Rem 4.3 | A8 with fixes | [DT, Prop 8.2], monotone C² maps only: applied |
| Thm 5.1 = Thm B; Rem 5.2 | A3 with fixes; BEYOND 11 | 0 < μ(A_δ) < 1 and configurations with 0 < \|A_δ\| < \|K\|: applied |
| Props 6.1, 6.2 | A4, A5 | correct |
| Rem 6.3 | A6 withdrawn, kept as a numerical finding; BEYOND 13 | labelled in its title and text; used in no proof |
| Props 7.1, 7.3–7.5; Cor 7.2 | constructor B Props 2.2, 2.4 (F5), 3.1, 3.2; Cor 2.3 | correct; the paraphrase of [FGu] needs R6 |
| Thm 7.6 = Thm C; Cor 7.7 | constructor B Thm 3.3 (hostile B and blind B); BEYOND 2 | correct; F4 present (Lemma A.1, "Compare [Bor74, Theorem 2.2]") |
| Rem 7.8 | constructor B Rem 3.4(a)–(d), F3; BEYOND 4 | F3 applied |
| Rem 7.9 | hostile B, fairness section, F1, F7; BEYOND 5 | correct |
| Lemma 8.1; Lemma 8.2, Rem 8.3; Prop 8.4; Cor 8.5 | constructor B Lemma 4.1, Lemma 5.1, Rem 5.2, Prop 5.3, Cor 5.4; BEYOND 7 | correct |
| Ex 8.6 | constructor B Cor 5.4 (margin); BEYOND 8 | exact values confirmed |
| Prop 8.7 | constructor B Prop 5.5 with F2 | retitled "(BG_κ) for two-piece V on the line"; b ≤ 0 by Prop 7.5(a) |
| Lemma 8.8, Cor 8.9 | constructor B Lemma 5.6, Cor 5.7 | correct; F8 incomplete elsewhere (R1, R2) |
| Rem 8.10 | constructor B Rem 5.8 with F6; BEYOND 6 | Fatou argument and "right extensions": applied |
| Conj 8.11 | Conjecture H (open) | stated as a conjecture; evidence only in §9 |
| Lemma A.1 | BEYOND 1 | correct |

Nothing else is stated as proved. §9 opens with "Nothing in this section is used in a proof … none is certified."

### 1.2 Withdrawn items
- Lemma M′ (A6) appears only as Remark 6.3, titled "a strengthened mixture lemma also fails; numerical finding". No proof uses
  it. Four later references drop the word "numerical" (R3).
- A7 (the κ < 0 theorem that rested on Lemma M′) is absent. The case κ < 0 is presented as open (Conjecture 8.11, §10 item 1,
  and "We conjecture" in the abstract).
- Remark 3.4(e) is absent. Its corrected content (hostile audit B, §2.3) is Remark 7.9(2)(ii): for sets the premises are
  equivalent to B′ ∈ 𝓑_b and give the exact value without (LC); (Mix⁺) uses the premises linearly and is dual to the functional
  relaxation (D1)–(D3); and "We do not claim that Theorem 7.6 covers nonlinear combinations of the premises." §1.5(iii) agrees.
  No passage claims that the barrier covers nonlinear combinations.

### 1.3 Fixes A2, A3, A8 and F1–F8
- A2, A3, A8: applied (table above).
- F1: applied (Remark 7.9(2)(ii); no extension claim in §1 or §7).
- F2: applied (title of Prop 8.7; Theorem D(c) says "Mix⁺ certificates, or derivations from (LC) through right extensions").
- F3: applied (last sentence of Remark 7.8(b): "We do not claim attainment (part (c)) for this extended class"; §1.4: "without
  the attainment statement").
- F4: applied (Lemma A.1 cites [Bor74, Theorem 2.2] and gives its own proof).
- F5: applied (Prop 7.3 uses the lower semicontinuous regularization; "a finite search does not certify (D1)").
- F6: applied (Remark 8.10: Fatou's lemma along x_k ↑ c; "right extensions").
- F7: applied (§1.5(ii): "guaranteed by the closed core uniformly in the set"; Remark 7.9(2)(iii): set-adapted decompositions
  are tautological; §9 says "numerical", never "certified").
- F8, first half: applied. The paper uses 0.99883251… for K = (−∞, 10). Recomputed with `code_audit1/rem63ii.py`: (−∞, 10)
  gives 0.998832509467 against 0.998889013442 (difference −5.65·10⁻⁵); (−1000, 10) gives 0.998838010719, which the paper
  does not use.
- F8, second half (right truncations are derivations of (BG_κ) from (LC), not (Mix⁺) cases): correct in Theorem D(c),
  Corollary 8.9(i) and the paragraph after Corollary 8.9, but violated twice:
  - the last sentence of Remark 6.3 says that (BG) is "reached within Mix⁺ … for (ii) see Example 8.6 and Corollary 8.9(ii)".
    Example 8.6 is a (Mix⁺) certificate, but Corollary 8.9(ii) is the right-truncation route (R1);
  - the paragraph after Conjecture 8.11 lists "through Lemma 8.8, also for all right truncations of these measures" among
    "Certificates of other forms" (R2).

### 1.4 Proofs (own line-by-line check)
I checked every proof line by line and found no gap. Besides the BEYOND items (Duty 2), the points checked in detail were:
- Lemma 2.1: power means, convexity and superadditivity of χ_κ, and χ_κ(Zu) ≤ Zχ_κ(u). Lemma 2.4: S^κ is affine; the core of
  (a, c_κ) is [a/δ, c_κ); the sections of the cone have volume p_{1/n}.
- Lemma 3.4: (a) [b, β) lies in the core of K∖B′ by the endpoint form, with relative cores handled by Lemma 2.3(b); (b) the
  layer-cake argument for nondecreasing densities. Lemma 3.8: the masses add up to 1.
- Prop 3.5: K ⊂ K′, the Dirac case, and the reduction to the one-dimensional theorem; the [DT] and [BN] locators are correct.
- Thm 5.1: Jensen's inequality, then the strict power-mean inequality; examples with 0 < |A_δ| < |K| (cube; cone minus slab).
- Prop 6.1: ν_κ = ∫E_{s/m} γ_m(ds) and the value S(δb) via the Laplace transform. Prop 6.2: √2(π+2)/8 = 0.908914… < 10/11
  (recomputed).
- Prop 7.1: Fubini's theorem over the superlevel intervals of g, (D2) at their left endpoints, and boundedness of f for α = −∞.
  Cor 7.2: f_{B′} satisfies (D1)–(D3); closure under bounded pointwise limits by dominated convergence.
- Prop 7.3: [FGu, Theorem 2] is applied with h = 1_{[b,β]} − u (upper semicontinuous) and Ψ(ρ) = −∫f dρ. This Ψ is affine and
  upper semicontinuous on all probability measures on [α, β], because f is lower semicontinuous and bounded below. So the
  application is correct; only the paraphrase of the theorem needs R6.
- Props 7.4, 7.5: B′_0 = (0, δb] ∈ 𝓑_b; the Jensen–Hölder bound (7.2); ℓ ≤ ℓ_max; the example 0.6036 > 0.5625 (recomputed).
- Thm 7.6(b): identity (7.3) with three nonnegative terms; the equality case via Lemma 2.6 and the strict decrease of p_κ.
- Lemma 8.1, Lemma 8.2 and Remark 8.3(a)–(f). Prop 8.4: ψ_c′(v) = (1 − cv^{m+1})^{−(m+2)/(m+1)}, so V_c = ψ_c∘V is convex;
  the mixture identity; Z_c(s) < ∞. Cor 8.5. Prop 8.7: h(t) > 0 for t > 1. Lemma 8.8: vχ_κ(t)/t ≤ χ_κ(v) by Lemma 2.1(c).
  Cor 8.9(i): the extension V_k with slope max(V′₊(β_k), 1).

Two harmless slips, both optional:
- Remark 5.2 cites Lemma 2.3(b), but the log-concavity of μ_θ comes from Lemma 2.2(b) (O3).
- The paragraph after Corollary 8.9 says the dominating measure is "controlled through (LC) only", but for b ≤ 0 the certificate
  of Proposition 8.7 is the monotone bound (O4).

## Duty 2. The 13 BEYOND items (blind check, own arguments)

| # | Item | Verdict | Reason |
|---|---|---|---|
| 1 | Lemma A.1 | VALID | tX^ε + (1−t)Y^ε is open and contained in F_ε. The portmanteau theorem applies to F_ε ∩ [0,c] (closed) and to X^ε ∩ [0,c], Y^ε ∩ [0,c] (relatively open); letting ε ↓ 0 gives compact X, Y; inner measure and inner regularity handle Borel X, Y. Agrees with [Bor74, Theorem 2.2] (weak closedness of the s-concave measures), which the paper cites with "Compare". |
| 2 | Thm 7.6(c) | VALID | Tightness in K via the portmanteau theorem gives the homeomorphism onto the image. Then: Prokhorov on the compact metrizable closure; Helly for the densities 0 ≤ g_k ≤ sup p_κ = 1, with convergence in total variation on the bounded J; the weak limit λ_0 is ≥ 0; ν_κ({0,c}) = 0 puts w on LC(K); Λ(ρ) = ρ([b,c])^δ is upper semicontinuous, so limsup ∫Λ dw_k ≤ ∫Λ dw; λ_0({b}) = 0, and there is no atom at c. |
| 3 | Lemmas 2.5, 2.6 | VALID | T/f is nonincreasing by the convexity of U; concavity extends across u_1 by comparing one-sided derivatives. Equality in Lemma 2.6 forces log T to be affine on [0, b], and an exponential piece cannot be continued log-concavely inside (0, c): T(b) ≤ e^{−λb} − e^{−λc} < e^{−λb}. |
| 4 | Remark 7.8(b) | VALID | The guaranteed core is [b′, t) with b′ = s + (δ/δ′)(b − s); nothing more is guaranteed, by (s, s + δ(b − s)) ∈ 𝓑_b and small sets around points x < b. The identity x* = δb + (1−δ)s = δ′b′ + (1−δ′)s holds, and the case analysis is complete. In the sub-case "log T affine on [s, b′]", the alternative ρ([b′, c)) = 1 cannot occur, because T < 1 on (s, t); so only ρ((0, δb]) = 1 remains, which is harmless. No attainment is claimed. |
| 5 | Remark 7.9(2)(ii), (iii) | VALID | λ = γ1_{(y,b)}dx with γ ≤ inf p has a nondecreasing density and λ ≤ μ\|_J, and it turns the second family of premises into B′ ∈ 𝓑_b. The first family holds on 𝓑_b by Lemma 3.4(a). The functional form is (D1)–(D3) with f = 1 − h. For (iii): the normalized restrictions of ν_κ to the components are log-concave, each component I of A is its own relative core, and the bound is exactly ν_κ(A). |
| 6 | Remark 8.10 | VALID | ν_κ((x, c)) = κ^{1/κ}(c − x)^{1/κ}. Fatou's lemma along x_k ↑ c, with 1/κ − 1 > 0, rules out pieces with c inside their support interval. Then val = Z·val_0 + 1 − Z, and the contradiction follows from χ_κ(Zu) ≤ Zχ_κ(u) (Lemma 2.1(c)). |
| 7 | Prop 8.4 with x_m ∈ [α, β] | VALID | If x_m = α, the interval (α, x_m) is empty and min(p, c) = c on J; x_m < b rules out x_m = β. K_c is an interval by unimodality, and bounded for c > 0 since c\|K_c\| ≤ 1. |
| 8 | Example 8.6 | VALID | Exact rational arithmetic (`code_audit1/exact_checks.py`): G(b) = 9000/10001, μ(J) = 1001/10001, ∫_J(p − p(b))₊ = 1111/11102220111, φ₋₁(G(b)) = 900000/901001, margin 366739335600/3334370474077037 = 1.0998757…·10⁻⁴; {p > p(b)} ∩ J = (−10⁻⁴, b). |
| 9 | Prop 3.5, Def 3.6 as worded | VALID | K′ ∩ K is convex and of full measure in K, hence dense, hence contains K. The Dirac case and Lemma 2.3(b) are handled; the locators [DT, Theorem 1.2, Lemmas 3.1–3.3, Props 4.4, 5.1] and [BN, Lemma 4.2] are correct. The tools that Def 3.6 excludes match [DT, §4] and [BN, §5]; Remark 3.9(d) correctly calls the definition informal. |
| 10 | Prop 4.2 details | VALID | K₀ ⊂ K′ as in item 9. For d = N, p is constant and Lemma 2.3(d) passes to cl K₀. For d < N, f = p^{1/m} is concave and bounded, K̃ (with Q = [−½, ½]^m) is convex with \|K̃\| = 1 and P_#(Lebesgue on K̃) = μ, and Lemmas 4.1(a) and 2.3(d) pass to cl K̃. |
| 11 | Cube example; Remark 5.2(i) | VALID | A_δ = {x_1 ≤ (a − 1 + δ)/δ}. In (i), the relative cores give a, while the global core gives a^{1−δ}u^δ < a, because u < a. |
| 12 | Lemma 2.2(b), Lemma 2.3(d) | VALID | Affine images are handled via compact sets and inner regularity. For 2.3(d): y_k = x + (1 − 1/k)(y − x) ∈ int C, and the boundary of a convex set is Lebesgue-null. |
| 13 | Remark 6.3(i), closed form | VALID | Z(s) = e^{−s}(1/s + R) and W(ds) = e^{−s}(1 + Rs)ds/(1 + R). The substitution s = a(cosh t − 1)/2 and DLMF 10.32.8 give ∫₀^∞ e^{−s}√(s(s + a)) ds = (a/2)e^{a/2}K₁(a/2); with a = 1/R this yields e^{1/(2R)}K₁(1/(2R))/(2(1 + R)). At R = 5 the closed form and quadrature both give 0.9075152235…; at R = 2 the value is 0.80188… > 0.8. |

## Duty 3. Citations

| Reference | Locators used in the paper | Checked against | Finding |
|---|---|---|---|
| [BN] | quote of §1, pp. 54–55 (verbatim, including the source's "opposit"); A_δ, p. 54; endpoint form, p. 57; Thm 1.1, (1.4), Lemma 3.1, Borell's description, pp. 59–60; Lemmas 3.3, 4.2; (4.6)–(4.7); §§4–6 | `data/pdf/P051_bobkov.txt` | all correct |
| [NSV] | §1 Proposition (LC); Claim in §1; Remark at the end of §1 | `data/src/P020/main.tex` (title identical) | all correct |
| [Fra] | Theorem 1; remarks after Theorem 1 (bounded support for s > 0); s-affine extremal measures | published version: Electron. J. Probab. 14 (2009), Paper no. 71, 2068–2090 | all correct |
| [FGu] | Theorem 2 (case n = 1, s = 0) | published text, Discrete Comput. Geom. 31 (2004), 327–335 | Theorem 2 takes Ψ convex and upper semicontinuous on P(K), the set of all probability measures on K. The paper's "on P_h" is not meaningful, because P_h is not convex: R6. The paraphrase omits one further property of the maximizer, which is harmless. The proof of [FGu, Theorem 2] uses [Bor74, Theorem 2.2], consistent with the paper. |
| [Bor74] | Theorem 2.2 | published text | weak closedness of the s-concave measures; supports "Compare" in Lemma A.1 |
| [Bor75] | description of κ-concave measures; affine images | bibliographic data (DOI registry) | correct |
| [BM] | Lemma A.3 (published numbering); Lemma 5.3 (arXiv) | published text and arXiv:1405.2961 | correct: enlargement form for continuous linear maps, dual to the core form (Lemma A.2), as the paper says |
| [Bob07] | Theorem 4.1; remark after Theorem 4.1 | published text, Electron. J. Probab. 12 (2007), paper no. 39, 1072–1100 | Theorem 4.1 is non-sharp. The remark sharpens (4.2) to (4.3) for convex F by applying (4.2) to μ^N and F^N (tensorization), as in §1.5(iv) |
| [DT] | Lemmas 2.1, 2.2, 2.4, 3.1–3.3; Props 4.4, 5.1, 8.1 (Steps 1–2), 8.2; Theorem 1.2; title; author "Curated by Paata Ivanisvili" | `paper/dilation-transport/main.tex` (compiled in scratch) | all correct |
| [LS], [Tsu], [Kla] | bibliographic data only | DOI registry | correct |

## Duty 4. Novelty
- §1.6 says:
  - Theorem A(a) is known [BM, NSV, DT];
  - Theorems A(b) and D(a) are "elementary consequences of known facts";
  - Theorem B ("which is elementary"), Theorem C, Theorem D(b) and (c), and the duality of §7 are "new as far as we can tell";
  - the ingredients of Theorem C are credited to [Fra] and [BN, §6].
  The word "new" occurs only in this sentence, and always with "as far as we can tell".
- This is consistent with the audits:
  - A1 (Thm A(a)) is known;
  - A2 (Thm A(b)) and A4 (Thm D(a)) are partly known, matching "elementary consequences of known facts" (and "classical" for
    the gamma mixture of the Lomax law);
  - A3 (Thm B), A5 (Thm D(b)) and Thm 3.3 (Thm C) are new as far as we can tell, with ingredients in Fradelizi 2009;
  - hostile audit B found no LP or certificate formulation, which supports the novelty claim for the duality.
- The search sentence ("works that cite [BN] or [Fra] in an open bibliographic citation index") is supported. The hostile audits
  list the 20 works citing [BN]. I listed the 29 works citing [Fra] in an open citation index (work W2122977648) and found no
  derivation of a dilation inequality with κ ≠ 0 from κ = 0 and no certificate formulation.
- Optional O6: Theorem D(c) includes the case of a nondecreasing density, which is the bound of [BN, (4.6)–(4.7)].

## Duty 5. Numerics
- `code/check_values.py` was rerun; its output is identical to `code/check_values_output.txt`. The values are:
  - √2(π+2)/8 = 0.908914…;
  - Remark 6.3(i): at R = 5 the closed form and quadrature both give 0.9075152235…; at R = 2 the value is 0.80188… > 0.8;
  - Remark 6.3(ii): 0.9988325094… against 0.9988890134…;
  - Example 8.6: exact;
  - after Prop 8.7: 0.663358… against 0.662251…;
  - after Prop 7.5: 0.6036.
  My independent checks (`code_audit1/exact_checks.py`, exact and arbitrary-precision arithmetic) agree with all of them.
- Spot check of §9.3(ii), with my own implementation (`code_audit1/spot_scan.py`, `scan360.py`, `scan360_best.py`): closed forms
  for c = 0 and c = p(b), and nested quadrature in v = V(x) for interior levels.
  - At (ε, a, b, δ, h) = (3, 0.03, 0.1, 0.01, 10), m = 1, K = (−1000, 10): Z_μ = 8.02552995155461, G(b) = 0.946056751495752,
    target 0.999430134523917.
  - Margins at that point: c = 0 gives −5.43904·10⁻⁶; c = p(b) gives −6.72072·10⁻⁶; c = p(b)/2 gives +2.89391·10⁻⁵; c = 0.9p(b)
    gives +2.94926·10⁻⁵. The paper has −5.44·10⁻⁶, −6.72·10⁻⁶ and "up to +2.95·10⁻⁵".
  - Over all 360 configurations, c = 0 fails in 96, c = p(b) fails in 89, and both fail only at this configuration.
  - The best of nine levels never fails. Its smallest relative margin is 0.1074%, at (3, 0.003, 0.003, 0.2, 1000); the paper
    says 0.107%. I evaluated interior levels only where both endpoint relative margins were below 0.2%, 25 configurations; at all
    the others the best margin is at least 0.2%.
  - All counts and margins match the paper.
  - A note on reproducing these numbers: quadrature at interior levels needs a guard at the end of K_c. Without it, tanh–sinh
    nodes rounded onto or past the singular endpoint gave spurious values.
- Labelling: §9 is labelled as evidence ("Nothing in this section is used in a proof … none is certified"), and so is Remark 6.3.
  Outside them, four statements of numerical failures carry no label (R3).

## Duty 6. Build and hygiene
- I ran three pdflatex passes in /tmp/audit1/build on a copy of `main.tex` with the same md5. There were no LaTeX or package
  warnings, no undefined references or citations, and no overfull or underfull boxes. Output: 21 pages, 483403 bytes.
- The rebuilt PDF has the same text as the committed one (identical pdftotext output) and the same size. Only 70 bytes differ
  (creation date and document ID). The committed PDF matches the source.
- Metadata of the committed PDF: the title is the paper's title and the author is "Curated by Paata Ivanisvili"; Subject,
  Keywords, Creator and Producer are empty. The source's author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The prescribed acknowledgment sentence appears verbatim under `\subsection*{Acknowledgments}`, immediately before
  `\begin{thebibliography}`.
- I searched the source and the PDF text and found no other company, lab, product or agent names. The PDF info dictionary
  contains the TeX engine's version string (PTEX.Fullbanner), which is not a name of the excluded kind; see optional O7.

## Duty 7. Writing quality
The paper is written in precise, plain mathematical English. Definitions come before use, and every result says which class it
concerns. Several passages state clearly what the barriers do not exclude: §1.5, Remark 5.2, Remark 7.9(3) and §10 item 4 list
other sets and parameters, iterated cores, several gaps at once, tensorization, nonlinear operations, non-cylindrical subsets of
the cone, and localization. The abstract ends with "Derivations outside these classes are not excluded." Two corrections are
required:
- The last sentence of §1.5 turns the list of mechanisms that are not excluded into an exhaustive list (R4).
- Theorem D(b) calls 10/11 "the sharp value". For that measure, however, the text after Prop 6.2 gives the better bound
  μ(B′) ≤ 1/12 < 1/11, so 10/11 is only the value that (BG) requires (R5).

Optional improvements: O1 (the comparison with Theorem B in §1.4), O2 (abstract) and O5 (§10 item 5).

## Required changes (exact replacement text)

Each text to be replaced occurs exactly once in `main.tex`. I applied all of R1–R6 and O1–O6 to a scratch copy
(/tmp/audit1/build_rev); three pdflatex passes give 21 pages with no warnings and no overfull or underfull boxes.

R1. Remark 6.3, last sentence (F8). Replace
"In both examples \eqref{BG} is nevertheless reached within \Mixp: in (i) the density is increasing on $J$
(Proposition~\ref{prop:gap-jensen}(a)), and for (ii) see Example~\ref{ex:cap} and Corollary~\ref{cor:halfline}(ii)."
by
"In both examples \eqref{BG} is nevertheless reached within \Mixp: in (i) the density is increasing on $J$
(Proposition~\ref{prop:gap-jensen}(a)), and in (ii) the small-cap certificate of Example~\ref{ex:cap} reaches it.
Corollary~\ref{cor:halfline}(ii) gives a second derivation of \eqref{BG} in (ii) from \eqref{LC}, through a right extension of
the measure; it is not a \Mixp\ certificate for the measure of (ii)."

R2. Paragraph after Conjecture 8.11, second sentence (F8). Replace
"Certificates of other forms reach \eqref{BG} when the density is nondecreasing on the gap (Proposition~\ref{prop:gap-jensen}(a)),
when $\mu$ is log-concave (Remark~\ref{rem:class}(c)), and for the class of Lemma~\ref{lem:T}; through
Lemma~\ref{lem:truncation}, also for all right truncations of these measures."
by
"Certificates of other forms reach \eqref{BG} when the density is nondecreasing on the gap (Proposition~\ref{prop:gap-jensen}(a)),
when $\mu$ is log-concave (Remark~\ref{rem:class}(c)), and for the class of Lemma~\ref{lem:T}. Through
Lemma~\ref{lem:truncation}, \eqref{BG} also follows from \eqref{LC} for all right truncations of these measures, by way of a
certificate for the untruncated measure; this derivation is not a \Mixp\ certificate for the truncated measure (see the
paragraph after Corollary~\ref{cor:halfline})."

R3. Label the numerical failures stated outside Remark 6.3 and §9.
- (a) Theorem D(c). Replace "In particular \BG\ is reached at both counterexamples to a strengthened mixture lemma
  (Remark~\ref{rem:Mprime})." by "In particular \BG\ is reached at both examples of Remark~\ref{rem:Mprime}, at which a
  strengthened mixture lemma fails numerically."
- (b) Example 8.6, last sentence. Replace "although the gamma mixture fails there." by "although the gamma mixture fails there
  numerically (Remark~\ref{rem:Mprime}(ii))."
- (c) Corollary 8.9(ii). Replace "where the gamma mixture of $\mu$ itself fails." by "where, numerically, the gamma mixture of
  $\mu$ itself fails."
- (d) Paragraph after Conjecture 8.11. Replace "where the gamma mixture fails and a positive level $c$ is needed" by "where,
  numerically, the gamma mixture fails and a positive level $c$ is needed (Section~\ref{sec:numerics})".

R4. §1.5, last sentence (overclaim). Replace
"So Question~\ref{q:main}, which Bobkov and Nazarov pose informally, remains open; a positive answer would have to use one of
these mechanisms."
by
"So Question~\ref{q:main}, which Bobkov and Nazarov pose informally, remains open; a positive answer would have to use arguments
outside the classes above, such as the mechanisms listed here."

R5. Theorem D(b), last sentence. Replace
"it gives $\sqrt2(\pi+2)/8<10/11$, where $10/11$ is the sharp value."
by
"it gives $\sqrt2(\pi+2)/8<10/11=\varphi_\kappa(G(-2))$, the value required by \BG."

R6. Paraphrase of [FGu, Theorem 2], before the proof of Proposition 7.3. Replace
"and $\Psi$ a convex upper semicontinuous function on $P_h$ \textup{(}weak topology\textup{)}."
by
"and $\Psi$ a convex upper semicontinuous function on the set of Borel probability measures on $C$ \textup{(}weak
topology\textup{)}."

## Optional changes

- O1. §1.4, after Theorem C. Replace "Compared with Theorem~\ref{thm:B}, the decomposition may depend on $\mu$, $b$ and $\delta$,
  the elementary monotone bound is included, and limits of certificates are covered." by "Compared with Theorem~\ref{thm:B},
  the pieces may live on subintervals and use the part of their relative cores that is guaranteed for all admissible sets of the
  gap, the elementary monotone bound is included, and limits of certificates are covered." Reason: Definition 3.2 does not forbid
  (Lin) decompositions that depend on μ, A and δ, so this dependence is not a difference.
- O2. Abstract. Replace "and answer it within these classes." by "and, for $\kappa>0$, answer it negatively within the precisely
  defined classes." Reason: (1D+) is informal (Remark 3.9(d)), and the case κ < 0 is conjectural.
- O3. Remark 5.2, first sentence. Replace "By Lemma~\ref{lem:cores}(b), each instance" by "By Lemma~\ref{lem:borell}(b) and
  Lemma~\ref{lem:cores}(b), each instance".
- O4. Paragraph after Corollary 8.9. Replace "is controlled through \eqref{LC} only" by "is controlled through \eqref{LC} and the
  elementary monotone bound only".
- O5. §10 item 5. Replace "and Remark~\ref{rem:fairness}(2) shows that the obvious nonlinear enlargements are tautological." by
  "and Remark~\ref{rem:fairness}(2)(ii) shows that the obvious nonlinear enlargement, which uses the premises together with the
  fact that $B'$ is a set, is trivially complete." Reason: of the three enlargements in Remark 7.9(2), only (ii) is nonlinear.
- O6. §1.6, novelty sentence. Replace "Theorem~\ref{thm:D}(b) and~(c)" by "Theorem~\ref{thm:D}(b) and~(c) (except the case of a
  nondecreasing density, which is the bound of \cite[(4.6)--(4.7)]{BN})".
- O7. Add `\pdfsuppressptexinfo=-1` to the preamble, to drop the engine's version string from the PDF info dictionary.

Verdict: PASS WITH MINOR REVISIONS — required changes R1–R6, optional changes O1–O7.

## Re-review (round 1)

Checked 2026-12-07, 20:28–20:40 UTC. Pre-round source: /tmp/dl_before_rev.tex (md5 726572534a34a98a71691c7f4a83aa7e, the version
audited above). New: `main.tex` md5 d363057a89469acc5eb4055bff4d6b26, `main.pdf` md5 ffb9216c236d117a2eec3fe37a07f0cd.
`AUDIT_paper_2.md` was again not opened; I checked auditor 2's changes from the diff and from `REVISIONS.md`, Round 1.

- **Inserted text.** The diff touches only lines 51, 148, 154–155, 171, 177, 433, 503, 542, 606, 721, 748, 756, 772, 774 and 813.
  I compared the new source with my scratch copy, which has R1–R6 and O1–O6 applied. R1–R5 and O1–O5 appear verbatim; the
  only differences are these:
  - R6 now reads "on the set of all Borel probability measures on $C$" (merged with auditor 2's R2). Correct: [FGu, Theorem 2]
    takes Ψ on all probability measures on K.
  - Paragraph after Theorem C: "(in both cases without the attainment statement)" now covers both per-piece δ′ and
    n-dimensional pieces. Correct: Remark 7.8(c) is reduced to Remark 7.8(b), for which attainment is not claimed.
  - Corollary 7.7, last sentence: "no certificate whose pieces are $n$-dimensional log-concave measures … reaches
    (BG_{1/n}) either; for this class we do not claim attainment." Correct by Remark 7.8(c) and (b), which give the strict
    inequality for each certificate.
  - First paragraph after Conjecture 8.11: the analytic inputs now include "the elementary bound of Lemma 3.4(b)". Correct:
    Proposition 7.5(a) (for b ≤ x_m) and the part λ_inc in Proposition 8.4 use that bound.
  - §1.6: "the certificate formulation of Section 7, with its weak duality (the duality argument itself is standard), are new as
    far as we can tell". This is consistent with the audits, which found no LP or certificate formulation, and it is still
    qualified.
  - My optional O6 and O7 were not applied, which is acceptable.

  All inserted sentences are grammatical and accurate.
- **Build.** Three pdflatex passes on a copy of the new `main.tex` in /tmp/audit1/build_r1 give no warnings, no undefined
  references or citations, no errors and no overfull or underfull boxes; 21 pages, 484682 bytes.
- **Committed PDF.** It matches the source: same size, identical pdftotext output, and only 64 bytes differ (creation date and
  document ID).
- **Unchanged items.**
  - The diff does not touch the preamble (including the metadata in `\hypersetup`) or the author line
    `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
  - PDF metadata: title as before, Author "Curated by Paata Ivanisvili"; Subject, Keywords, Creator and Producer are empty.
  - The acknowledgment block, with the prescribed sentence immediately before `\begin{thebibliography}`, is byte-identical to
    the pre-round source.

Re-review verdict: PASS.
