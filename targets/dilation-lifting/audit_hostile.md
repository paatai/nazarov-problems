# Hostile audit (with literature check) — target dilation-lifting (N104 / P051-Q1), constructor_A

STATUS: COMPLETE (2026-12-07, 16:10 UTC). **Fatal error: Lemma M′ (A6) is false, also in case (b) of Theorem 5.1, the only
place it is used; Theorem 5.1 (A7) therefore establishes nothing and Q2 is open again.** A1, A4, A5, A9 VALID; A2, A3, A8
VALID WITH FIXES; the κ > 0 negatives (A3) are correct but follow from the definition of the classes.

Auditor role: hostile auditor + literature check (`targets/ROLES.md`). Version audited: `constructor_A.md`, `NOTE.md` as of
2026-12-07 15:38 UTC (repository HEAD 1982771 + working tree). [DT] = `paper/dilation-transport/main.tex` (numbering checked in
the compiled `main.pdf`). Own code: `code_audit/` (single-threaded; mpmath, sympy, scipy). Outputs: `/tmp/dl_host/*_out.txt`.

## 0. Verdicts

| Item | Verdict | Reason (details in §1–§2) |
|---|---|---|
| A1 Lemma 2.1 | VALID | complete proof; KNOWN (Bobkov–Melbourne 2016, Lemma A.3) |
| A2 Prop. 2.2 | VALID WITH FIXES | add μ(A_δ) > 0 in (b); 0-dimensional case |
| A3 Prop. 3.1, Cor. 3.2 | VALID WITH FIXES | one citation; content is immediate from the definition of (Lin) |
| A4 Prop. 4.1 | VALID | recomputed exactly |
| A5 Lemma M false | VALID | recomputed exactly |
| A6 Lemma M′ | **INVALID (false)** | explicit counterexamples, closed form, also with V′(b−) > 0 |
| A7 Thm 5.1 (conditional) | implication VALID; hypothesis false where used ⇒ no result | Step 1(b) fails for an explicit μ |
| A8 | VALID WITH FIXES | cite [DT] Prop. 8.2 (not 8.3); monotone C² maps only |
| A9 | VALID (moot) | reduction correct; M′ is false anyway |
| §6 | (i) wrong citation, "only" unproved; (ii), (iii) correct | |

## 1. The fatal error: Lemma M′ is false

Statement audited (constructor_A §5): m > 0, κ = −1/m, V > 0 convex on K = (α,β), ∫_K V^{−(m+1)} < ∞, b ∈ K, V nondecreasing
on (b,β); then E_π[G_S(b)^δ] ≥ φ_κ(G(b)) = (δG(b)^{−1/m} + 1 − δ)^{−m} for all δ ∈ (0,1). Notation as in (4) there.

**Counterexample 1 (closed form).** m = 1, K = (−∞,R), V(x) = max(1, 1−x), b = 0 (V ≡ 1 on (b,β), so the hypothesis holds).
Then Z_μ = 1+R, G(0) = R/(1+R), Z(s) = e^{−s}(1/s + R), G_s(0) = Rs/(1+Rs), π(ds) = e^{−s}(1+Rs) ds/(1+R), hence

  E_π[G_S(0)^δ] = (1+R)^{−1} ∫_0^∞ (Rs)^δ (1+Rs)^{1−δ} e^{−s} ds,   φ_κ(G(0)) = R/(R+δ).

For δ = ½ (substitute s = (t−1)/(2R) and use DLMF 10.32.8, K_1(z) = z∫_1^∞ e^{−zt}(t²−1)^{1/2} dt):
E_π[G_S(0)^{1/2}] = e^{1/(2R)} K_1(1/(2R)) / (2(1+R)). For R = 5:
**LHS = e^{1/10}K_1(1/10)/12 = 0.90751522358747471452… < RHS = 10/11 = 0.90909090…** (difference −1.5757e−3; the Bessel form
and direct 30-digit quadrature agree to all digits). At δ = ½ the lemma holds for R = 2 (0.80188 > 0.8) and fails for R ≥ 3.
First order in δ: Lemma M′ requires E_π[log(1/G_S(0))] ≤ m(G^{−1/m} − 1) = 1/R. Closed form:
E(R) = R e^{1/R}E_1(1/R)/(R+1) − (log R − γ). Then E(R) − 1/R = −6.6e−4 (R = 2), +1.29e−2 (R = 3), +6.1e−3 (R = 10),
+1.76e−4 (R = 100), ~ (log R − γ − ½)/(2R(R+1)) as R → ∞. So the lemma fails for every R ≥ 3 and all small δ. Failures also
occur for m ∈ {0.05, 0.25, 0.5, 2, 5}, finite L (V = 1−x on (−10⁴, 0]), and δ from 0.001 to 0.5 (`verify_M2_out.txt`).

Counterexample 1 has V′(b−) = −1, so Theorem 5.1 treats it by case (a), which is correct. The next one hits case (b).

**Counterexample 2 (case (b) of Theorem 5.1: V′(b−) > 0).** m = 1, K = (−∞,10), V(x) = 1 − x for x ≤ 0 and 1 + 0.01x for
0 ≤ x < 10, b = 0.01, δ = 0.01. Then G(b) = 0.899910009…, LHS = 0.99883250946715175…, RHS = 0.99888901344171649…,
LHS − RHS = −5.650e−5 (x-integrals in closed form with adaptive s-quadrature at 40 digits, and an independent 2-D quadrature,
agree to 15 digits). More case-(b) failures: m = 1, ε = 0.001, b = 0.1 (−4.9e−5); m = 2, δ = 0.05, R = 20, ε = 0.005,
b = 0.05 (−2.2e−6). In the family V = 1 − x (x < 0), 1 + εx (0 < x < R), b = η, relative defects (LHS − RHS)/(1 − RHS) reach
−22% (m = 0.5, ε = 0.01, b = 0.1, R = 30, δ = 0.01). So the failures are large, not rounding effects (`probe_repairs2_out.txt`).

**Consequence for Theorem 5.1.** In Step 1(b) the proof obtains μ′(B′) ≤ 1 − E_{π′}[G′_S(b)^δ] and then needs
≤ 1 − φ_κ(μ′((b,β))) = χ_κ(μ′(J)). For μ ∝ V^{−2} of Counterexample 2 (a (−1)-concave probability on K), with a left boundary
gap J = (−∞, 0.01) and K′ = K, the first bound exceeds χ_κ(μ(J)) by 5.65e−5. The only inputs are the per-s bounds
ν′_s(B′) ≤ 1 − G′_s(b)^δ, so no argument that integrates the per-s (LC) gap bounds against π′ can give (5) here. The defect is in
the route, not in a missing proof. (K_κ) itself is of course true [BN Thm 1.1; DT Thm 1.2].

**Where it fails, and what survives.** Every failure we found has the same shape:
- b at, or just right of, the left end x₀ of argmin V (in the scanned family, V′(b−)(b − x₀)/V(b) ≤ 0.01);
- a long, nearly flat part to the right of b;
- a heavy, decreasing part to the left of x₀.

For V nondecreasing on all of K, a Nelder–Mead search found no failure (best relative margin +5.9e−11). The search used 17
random starts with V(0) = 1, log-parameters bounded by 8, V ≤ 10⁶, and m, δ free. That restricted lemma does not cover the gaps
in Theorem 5.1. No repair is known. Splitting J at x₀ (monotone-density bound on the left, mixture on the right)
does not combine to χ_κ(μ(J)), because χ_κ is not additive. Combining such pieces is what the transfer lemma of [DT] §4 does,
and that lemma is excluded from (1D+). This is not a minor fix.

**Why the constructor's numerics missed it.** The 15 structured shapes of `code_A/lemmaM2.py` include no V that decreases on the
left and is flat or slowly increasing on a long stretch to the right of b. `code_A/stress_M2.py` draws slopes uniformly from
(−5,5) and b at random to the right of argmin V. The failure set (near-zero right slope relative to V(b) over a long stretch,
b near argmin V) was not hit in its 36 255 cases.

## 2. Item-by-item audit

**A1 (Lemma 2.1): VALID.** I checked both inclusions, the degenerate case Pỹ = x (ratio 1 or 0), the affine parametrization (3),
the endpoint form [BN p. 57], and the use of P(K̃) = K in (⊆). The proof does not need K̃ open.

**A2 (Prop. 2.2): VALID WITH FIXES.** (a) is correct (marginals of log-concave measures are log-concave: Prékopa). In (b) I checked
the K̃ construction: p^{1/m} concave makes K̃ convex, the fibre volume is ω_m p(x), and κ > 0 forces bounded support and bounded
density. Fixes:
- A2-1: (K_{1/N}) and (1.3) hold only under μ(A_δ) > 0 (BN Thm 1.1); for A = ∅ the right side is (1−δ)^N > 0. State (b) under
  μ(A_δ) > 0. Lemma 2.1 gives |Ã_δ| > 0 ⟺ μ(A_δ) > 0.
- A2-2: if the supporting affine subspace is a point (μ a Dirac mass), the inequality is trivial (μ(A_δ) > 0 forces μ(A) = 1).
  "We may assume n′ = n" needs this case set aside.

**A3 (Prop. 3.1, Cor. 3.2): VALID WITH FIXES.** Jensen for u ↦ u^δ is correct, and strictness follows from the strict power-mean
inequality (2).
- A3-1 (citation): the last sentence of Cor. 3.2 needs BN (6.1) for ν_{1/n} *together with* Lemma 2.1 (the cone is the cylinder
  lift of ν_{1/n}), not BN (6.1) alone.

Two comments that are not errors:
- The statement is definitional. NOTE §2 defines the output of (Lin) as ∫ μ_θ(A_δ)^δ π(dθ), and one application of Jensen ends
  the argument.
- The same line disposes of (Push). One pushforward with core transfer gives μ(A) = ν(T^{-1}A) ≥ ν(T^{-1}(A_δ))^δ = μ(A_δ)^δ.
  So A8 is not needed for the κ > 0 negative.

**A4 (Prop. 4.1): VALID.** Recomputed with sympy and mpmath (`code_audit/exact_checks.py`; maximum error ≤ 1.5e−50 after the
substitution s = r^{1/m}).

**A5: VALID.** Recomputed exactly: Z_μ = 2, G(−2) = 5/6, Z(s) = 2e^{−s}/s, π = Exp(1), G_s(−2) = 1 − e^{−2s}/2,
LHS = √2(π+2)/8 = 0.9089137578…, RHS = 10/11, RHS − LHS = 1.7715e−4.

**A6 (Lemma M′): INVALID.** See §1. NOTE C5′ should read [failed].

**A7 (Theorem 5.1, as a conditional statement): the implication is VALID; the hypothesis is false where it is used.** I checked
the proof line by line:
- Step 0: closed core, reduction to gaps, superadditivity of the convex χ_κ with χ_κ(0) = 0.
- Case (a): the Stieltjes/Tonelli computation, and p′(α′+) = 0 when α′ = −∞.
- Case (b): the core of A′ contains [b,β); (LC) for ν′_s; integration against π′.
- Step 2: z with F(z) = u/s lies in [a,b] because v(1−u−v) ≥ 0; μ_L((a,z)) = μ_R((z,b)) = 1 − s, and the sum is χ_κ(1 − s).

Assuming Lemma M′, the conclusion follows. But Lemma M′ is false also in case (b) (Counterexample 2), the only case where it is
used, so Theorem 5.1 proves nothing; the n ≥ 2 extension via [BN Lemma 3.3] inherits this. Required changes:
- NOTE C5″ → [failed route].
- Withdraw the sentence "For κ < 0 a derivation from (LC) is possible modulo one explicit lemma" (constructor §0).

**A8: VALID WITH FIXES.** I re-checked the proof of [DT] Prop. 8.2 line by line: an increasing C² diffeomorphism with T″(x′) ≠ 0
admits A = V∖(open interval) with T^{-1}(A_δ) ⊄ (T^{-1}A)_δ. Fixes:
- A8-1: cite **[DT] Proposition 8.2** in compiled numbering ("8.3" is Corollary 8.3, the higher-dimensional corollary). Correct
  this in constructor §0 and in NOTE §3, §5 and C4.
- A8-2: state A8 for monotone C² diffeomorphisms between intervals, as NOTE C4 already does. Decreasing T reduces to increasing
  T by x ↦ −x, which commutes with A ↦ A_δ. Non-smooth, non-monotone or multi-dimensional pushes are not covered.

**A9: VALID (moot).** For each s, Hölder in v with any coupling is correct. (v₁,v₀) ↦ (δv₁+(1−δ)v₀)^{−(m+1)} has mixed second
derivative δ(1−δ)f″ ≥ 0 (supermodular), so the comonotone coupling is optimal and (Q) is the strongest consequence. Lemma M′
being false, it follows from nothing true.

**§6.**
- (i) "[DT, Prop. 4.3 and Lemma 2.2(d)]" does not exist. [DT] Lemma 4.3 is the bathtub lemma and Proposition 4.4 treats
  boundary gaps. "Tight only for the exponential model" is not proved in any cited source.
- (ii) The identity E[(1 − x/T)_+^N] = e^{−x} for T ~ Gamma(N+1) is correct. "Never the other way" holds only within (Lin).
- (iii) Correct; the radial bound |A| ≥ (1−δ)^n|K| was checked (prefix condition, increasing weight r^{n−1}).

## 3. Is the formalization of "deduce" fair? (duty 2)

- **As a first cut, yes.** (K_κ) is a theorem, so "deduce" must restrict what may be used. (Cyl), (Lin) and (Push) allow only:
  - (LC) at the same δ;
  - applied to lifts of A, or to A restricted to sub-bodies;
  - using only the inclusion of cores;
  - combined linearly.

  Under these rules the κ > 0 negative is two lines of Jensen. It says little about the question as posed.
- **Not faithful to the Brunn–Minkowski analogy.** The deduction (1.1) ⇒ (1.3) applies the multiplicative inequality to the
  rescaled sets A/|A|^{1/n} and B/|B|^{1/n}, with a parameter chosen from the data. It uses three things: a data-dependent
  parameter, a set operation other than lifting (homothety), and homogeneity. The dilation analogues are all outside the
  three classes:
  - (LC) at δ′ = δ′(μ(A), μ(A_δ));
  - (LC) for measures or sets built from A (sub-bodies chosen from A, extensions K ⊂ K′, products);
  - nonlinear combination of instances of (LC).

  Constructor §3 Remark (ii) and §7.2 admit this, but the summary "within (Cyl), (Lin), (Push) the answer is no" must be read
  as being about these narrow classes only. The affine-invariance remark at the end of §2 (no free scaling parameter in a
  fixed dimension) is a heuristic, not a theorem.
- **The κ < 0 versus κ > 0 contrast compares different classes**: (1D+) for κ < 0 against (Lin) for κ > 0. No (1D+) barrier for
  κ > 0 is proved, and after §1 the κ < 0 side is unproved too. The "mechanism" of §6 is a heuristic.

## 4. What the results show and do not show about Q1–Q3

- **Q1 (κ > 0, in particular (1.3)): no in (Cyl), (Lin) and (Push).** This is immediate (A3; Push by the same line, not by A8).
  It says nothing about classes with a data-dependent δ′, other sets, or nonlinear combination. The question as posed in P051
  remains open.
- **Q2 (κ < 0 via the gamma mixture): OPEN again.** The reduction to Lemma M′ fails, because Lemma M′ is false where it is
  needed. Surviving pieces:
  - exactness at the model (A4);
  - the case (a) bound;
  - Lemma M′ for V nondecreasing on all of K (numerical only).

  A (1D+) derivation would need a new argument for gaps J with argmin V close to b.
- **Q3 (precise negatives for (1.3)): partly answered.**
  - Proved: (Lin)/(Push) output ≤ μ(A_δ)^δ, with strict loss for 0 < μ(A_δ) < 1. (Cyl) is neutral. The small-core value
    (1−δ)^{1/κ} cannot come from bounds that are continuous at μ(A_δ) = 0 with value 0.
  - Not proved: the "equality in (LC) needs exponential configurations" mechanism.

## 5. Literature check (duty 3)

Queries (web search unless marked) and results:

1. "Bobkov Nazarov sharp dilation-type inequalities fixed parameter of convexity log-concave deduce dimensional" found BN (Zap.
   Nauchn. Sem. POMI 351 (2007); J. Math. Sci. 152 (2008)), Bobkov's publication list, and H. Tsuji's 2022 survey note
   (Hokkaido young researchers' workshop, in Japanese). No derivation of (K_κ) from (LC).
2. "Fradelizi concentration inequalities s-concave measures dilations Borel sets localization" found Fradelizi, EJP 14 (2009)
   2068–2090. He proves the s-concave case directly by Fradelizi–Guédon localization (s-affine extremal needles). His
   historical section (Borell, LS, KLS, Guédon, Bobkov, NSV) contains no derivation from s = 0.
3. OpenAlex, BN = W2031568495, `filter=cites:W2031568495`: 20 citing works. Those relevant to the question:
   - Bobkov–Melbourne, Probab. Surveys 13 (2016): "all proofs are essentially based on [localization] to reduce (1.8) to
     dimension one"; their **Lemma A.3 is A1**.
   - Bobkov–Ledoux, AOP 37 (2009) and IMS Collections 5 (2009): weighted Poincaré and isoperimetry for V^{−β}; nothing on
     dilation.
   - Tsuji, AGMS 9 (2021) and EJP 29 (2024): needles; analytic form for symmetric convex sets.
   - Klartag, Mem. AMS 249 (2017): proves the CD(0,N) dilation inequality "by a direct generalization of the proofs in [BN],
     [Fr]" through needles, with no N ↔ ∞ relation.
   - Guédon–Nayar–Tkocz lecture notes (2014); Marsiglietti–Melbourne (2023); Lafi–Zvavitch (2025); Ganzburg (2016, 2018);
     Bogachev et al.; Adamczak–Guédon–Latała–Litvak (2012); Kalinin (2021); Melbourne (thesis, 2015); Nouy–Pasco (2026).

   None derives a κ ≠ 0 dilation inequality from κ = 0.
4. "Bobkov Ledoux weighted Poincaré Cauchy convex measures V^{−β} log-concave e^{−tV} representation" found Bobkov–Ledoux 2009
   and Bobkov–Madiman, JFA 262 (2012). The class V^{−β} is standard; no dilation mixture argument.
5. "dilation inequality κ-concave derived from log-concave case mixture / Laplace transform / gamma mixture" found Bobkov, EJP 12
   (2007) 1072–1100, Thm 4.1: a non-sharp κ-version, with "we do not know whether (4.1) can be sharpened" (later settled by BN
   and Fradelizi). Also Eskenazis–Nayar–Tkocz, Ann. Probab. 46 (2018), on Gaussian mixtures (not dilation). No mixture derivation
   of dilation inequalities.
6. "Lomax Pareto II mixture of exponentials gamma rate" found the representation classical: Maguire–Pearson–Wynn, Biometrika 39
   (1952); B. C. Arnold, J. Stat. Distrib. Appl. 1 (2014) 11, §2.
7. Tsuji "Analytic aspects of the dilation inequality for symmetric convex sets" (arXiv 2305.07268, EJP 2024): unrelated.
8. "Tkocz dilation inequality …": no paper by Dubuc and Tkocz on dilation was found. [DT] in NOTE is the project's own
   `paper/dilation-transport`.
9. Jensen-barrier-type remark: not found in any of the works above.

Conclusions per claim:
- A1: **KNOWN.** Bobkov–Melbourne 2016, Lemma A.3 (any continuous linear T, also infinite-dimensional, enlargement form;
  equivalent by their Lemma A.2); NSV 2002 Claim (rank one); [DT] Prop. 8.1. The constructor's "general P written here" is
  not new.
- A2: **PARTLY KNOWN.** 1/N-concave measures as marginals of uniform measures on convex bodies go back to Borell and are used in
  NSV §1. The equivalence (b) as stated is new as far as we can tell, and elementary.
- A3: **NEW AS FAR AS WE CAN TELL** (simple and definitional).
- A4: **PARTLY KNOWN.** The Lomax law as a gamma mixture of exponentials, and the Laplace representation of V^{−β}, are classical.
  "Lossless at the model" for dilation is new as far as we can tell (immediate).
- A5, A9: **new as far as we can tell** (internal to this project).
- A7: the route fails. No derivation of (K_κ), κ ≠ 0, from (LC) exists in the literature found. The known proofs are BN
  (localization plus a 1-D argument), Fradelizi (Fradelizi–Guédon localization) and [DT] (1-D transport).
- A8: own result of [DT]; no external source found.
- §6(ii): the identity is a Williamson-type representation (classical); its use here is new as far as we can tell.

## 6. Reproducibility (`targets/dilation-lifting/code_audit/`)

- `exact_checks.py`: A4, A5 exact recomputation.
- `verify_M2.py`: Counterexamples 1–2, closed form E(R), 2-D cross-check.
- `attack_M2.py`, `inspect_best.py`: optimizer search with cancellation-free defects.
- `probe_repairs.py`, `probe_repairs2.py`: δ = ½ instance, monotone-V restriction, case-(b) family scan.

The monotone-V "failure" printed by `probe_repairs.py` is an underflow artifact (V ≈ 5e19); `probe_repairs2.py` supersedes it.
