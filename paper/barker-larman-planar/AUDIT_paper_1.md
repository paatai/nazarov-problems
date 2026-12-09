# Paper audit 1 — barker-larman-planar (N116)

- Paper: `paper/barker-larman-planar/main.tex` / `main.pdf`, "The planar Barker–Larman problem: rigidity near odd discs
  and rigorous near-counterexamples", 14 pp., commit 85bca35a.
- md5 checked at the start (2026-12-09 00:53 UTC): `main.tex` 223c85047ad12b5d3bc52fdf6c812cda (matches),
  `main.pdf` f9ac0ddbc2a026a9514dbe8662a3fda4 (matches); rechecked at the end, unchanged.
- Independent of paper audit 2 (not read).
- Scratch outputs: `code_audit1/` (`doi_check.txt`, `arxiv_check.txt`, `independent_rerun.txt`, `coeff_slopes.txt`,
  `data_format_check.txt`). All builds and reruns were done in copies under `/tmp`, at nice 10 on at most 2 cores.
- Status: **COMPLETE**

## Verdict: PASS WITH FIXES

Theorems A, B, C and D and Corollary E are correct as stated, and their proofs are complete. I checked every line of
§§2–7. The computer-assisted proof of Theorem D is rigorous for all real θ, and the paper describes the code
accurately. All twelve certificates and the independent δ = 0.08 check reran with exit code 0 and reproduced every
logged bound digit for digit. All 49 checksums in `code/MD5SUMS` pass. The paper compiles cleanly, and the rebuilt PDF
is byte-identical to the committed one once dates and /ID are masked. The problem is quoted verbatim with a correct
source, the problem is correctly stated to be open, and the author line, acknowledgment and metadata are as required.
The flagged items check out: Corollary E (new) is correct, the new proof of Lemma 6.2 is correct, the paragraph after
Proposition 7.1 is correct, the (†) labels are used consistently, the claim that the independent check covers only
δ = 0.08 is accurate, and L*₁ and L*₂ are stated as open.

There are two required fixes, both about wording or sourcing, not mathematics. (1) The last sentence of Remark 7.2
lists schemes that bound sup‖I − A·DF‖ directly as "not excluded", but the paragraph just before (after
Proposition 7.1) excludes them. (2) Two statements attributed to [BL01] (that Barker and Larman credit the area
argument to C. A. Rogers, and the label "Lemma 2") do not appear in any of the summaries the paper cites, although
§1.5 says that all such attributions follow those summaries.

## Required fixes

**Fix 1 (misleading wording; Remark 7.2 "fixed-space schemes", last two sentences, main.tex line 501).**
The paragraph after Proposition 7.1 (line 498) proves that at an exact solution K ≠ R_{π/2}K with C¹ boundary, no
injective bounded A satisfies ‖I − A·DF(K)‖ < 1, so a Newton–Kantorovich scheme for F that bounds ‖I − A·DF‖ < 1 on a
ball containing the solution is impossible. Remark 7.2 then lists "schemes that bound sup‖I − A DF‖ directly" among
the approaches that are "not excluded". This is literally true of the remark's own argument ("by it"), but in context
it tells the reader that this route is still open. (The sentence matches the adversarial audit's wording, which
predates the paragraph after Proposition 7.1.)

Old:
```
This rules out only the fixed-space scheme with a Lipschitz bound on $DF$. Schemes that bound $\sup\|I-A\,DF\|$ directly, other formulations of the equation such as the one in Remark~\ref{rem:desing}, and a posteriori Nash--Moser arguments are not excluded by it.
```
New:
```
This rules out only the fixed-space scheme with a Lipschitz bound on $DF$. Schemes for $F$ that bound $\sup\|I-A\,DF\|$ directly, with $A$ injective, on a ball containing the solution are excluded by the paragraph after Proposition~\ref{prop:coker}; other formulations of the equation such as the one in Remark~\ref{rem:desing}, and a posteriori Nash--Moser arguments, are excluded by neither argument.
```

**Fix 2 (sourcing; §1.2 item "Poncelet polygons and a necessary condition", line 76, and §1.5, line 170).**
§1.5 says "we could not consult its full text, and the statements we attribute to \cite{BL01} follow the summaries
cited above". Two attributions do not follow those summaries. The zbMATH review Zbl 0999.52002, YZ17 §1, HR26 §1,
FRSY26 §§1 and 6 and the ANRY23 preprint do not mention C. A. Rogers (I searched all five texts). The review refers
to "the lemma" without a number, so "their Lemma 2" is not sourced either. I also could not reach the full text of
[BL01]: the publisher and the open repository copy both block automated access. Minimal fix: delete the two
unsupported details.

Line 76, old:
```
and in a counterexample $N(K_1)=N(K_2)$ is even; Barker and Larman credit the area argument behind the parity to C.~A.~Rogers.
```
New:
```
and in a counterexample $N(K_1)=N(K_2)$ is even.
```
Line 170, old:
```
are due to Barker and Larman \cite{BL01}, who credit the area argument to C.~A.~Rogers; Theorem~\ref{thm:A} reproves and slightly extends their Lemma~2, and the rest
```
New:
```
are due to Barker and Larman \cite{BL01}; Theorem~\ref{thm:A} reproves and slightly extends their parity result, and the rest
```
Acceptable alternative: if the authors read [BL01] itself (it is in the journal's open archive and readable in a
browser), they may keep both details, add the page number, and replace "we could not consult its full text, and the
statements we attribute to \cite{BL01} follow the summaries cited above" with an accurate statement of what was read.

## Optional suggestions

1. **Corollary E.** Add "computer-assisted" to its heading, as for Theorem D, since it rests on the certified bounds.
   In §1.5 ("Corollary E follows directly from Theorem D") one could add that it is new and was checked by the paper
   audits only. In the sentence after it, C/log(1/ε) is defined and nondecreasing only for ε < 1; say "for small ε"
   (e.g. ω(ε) = C/log(1/ε) for ε ≤ e^{−1}, extended monotonically).
2. **§1.5, last sentence** ("nothing else in the paper depends on them"). The unlabelled paragraph after
   Proposition 7.1 depends on the (†) Proposition 7.1, and the paragraph after L*₂ depends on the (†) Remark 6.8.
   Suggest "none of Theorems A–D and Corollary E depends on them". Also, the paragraph after Proposition 7.1 is new and
   was not seen by the adversarial audit; it is correct (see §1 below), but it could be marked accordingly.
3. **Paragraph after Proposition 7.1.** For "maps into a closed hyperplane", say why the functional f ↦ ∫ s f is
   nonzero on the target spaces: mollifying s preserves f(θ + π/2) = −f(θ) and gives smooth f with ∫ s f → ∫ s² > 0,
   because r_{K₁} − r_{K₂} is continuous and nonzero on an open set.
4. **Abstract**, "the difference of the two tangent-length functions changes sign along every orbit". On orbits in the
   zero set Z it vanishes identically. "alternates in sign along every orbit" matches Theorem A(b).
5. **Step 5**, "an interval Φ of radius 2^{-(P-38)} around a floating-point approximation of the root". In the code the
   centre is a binary64 start refined by Newton's method at P bits. Say "a P-bit approximation", since a binary64
   approximation alone would not be within 2^{-(P-38)}.
6. **Step 4** cites Lemma 6.1 for ρ_{R_{π/2}K}(φ) = ρ(φ − π/2), but Lemma 6.1 states the identity for r and ℓ only.
   The radial identity is immediate from the definition, so cite it that way.
7. **Notation.** In §6.4, a = arccos(1/ρ) is a function of φ, while in Step 5 and Lemma 6.5, a and a(θ) denote a chord
   endpoint. Renaming one would avoid the clash.
8. **Step 7.** "f(τ) = D(τ/2) is 2π-periodic … on the strip" uses that the π-periodicity of D on ℝ extends to the strip
   (identity theorem); one clause would make this explicit.
9. **L*₂**, "For some δ, for instance δ = 0.2". δ does not enter the statement. Either drop it, or tie K_M to δ, e.g.
   "with c₂ = δ" or "near K_{δ,256}".
10. **Remark 7.4**, "the certified defects lie 38–46 orders of magnitude below this scale". Add "for M = 256". I get
    46.2 orders at δ = 0.2 and 38.7 at δ = 0.35. For M = 128 the figure at δ = 0.35 is only 18.6.
11. **§1.2, "One body a disc"**, "concentric with it … (as recalled in [YZ17, §1])". YZ17 says only "must itself be
    a disk". Concentricity is immediate: for a disc with centre c and radius R, the chord on L_θ has length
    2(R² − (1 − ⟨c, u(θ)⟩)²)^{1/2}, so constant chords force c = 0. Optionally say so.
12. **§1.2, "Higher dimensions"**, "the convergence of his construction is left open". Suggest "is left open in
    [Had26]". Haddad's paper says exactly this, but later unrefereed preprints (cited in the 2026 three-dimensional
    preprint) make claims about this convergence.

## 1. Statements and proofs

I read §§1–8 line by line, re-deriving each step.

- **§2, Lemmas 2.1–2.2** (two tangent lines; tangent-line chart). Correct. Lemma 2.1: x(θ, s) = sec(a)u(θ − a) with
  a = arctan s, and every point outside B lies on exactly two tangent lines. Lemma 2.2: (a) continuity and positivity
  of r_K and r̃_K; (b) P_K and Q_K are homeomorphisms onto ∂K; (c) σ_K = P_K⁻¹∘Q_K, r_K∘σ_K = r̃_K, and
  rot ∈ [c/2π, ½ − c/2π] from c ≤ σ̂_K − id ≤ π − c; (d) C^k regularity through the implicit function theorem; (e) the
  chord map T_ℓ preserves dθ dr by Fubini, as a fibrewise reflection followed by a fibrewise translation, which is
  valid for continuous ℓ. The facts (R1)–(R3) about rotation numbers (KH95, Ch. 11) are stated correctly.
- **§3, Theorem A.** The sign lemma (Lemma 3.1) and Lemma 3.2 (P₁ maps Z homeomorphically onto ∂K₁ ∩ ∂K₂) are
  correct. Step 1 (alternation, from r̃₁ − r̃₂ = −d) and Step 2 (equal rotation numbers, since the two lifts agree on
  the invariant lifted set Ẑ, then (R1)) are correct. Step 3 is correct: T(D) = D in both directions, the D_I are the
  components of D, T(D_I) = D_{σ₁(I)}, and because T preserves measure and the D_I have equal positive measure inside
  a set of finite measure, σ₁^m(I) = I for some m ≥ 1. Step 4 is correct: σ₁^m fixes the endpoints of I, (R2) gives
  rot = p/N with N | m, and minimality gives m = N; alternation gives N even, and rot ∈ (0, ½) excludes N = 1, 2. In
  the count, the N complementary closed arcs each contain a point of Z, and no connected subset of Z meets two of
  them, so Z (hence ∂K₁ ∩ ∂K₂) has at least N components. The last sentence of Theorem A follows since N ≥ 4.
- **§4, Theorem B.** (a): r̃_K = r_K∘σ_K (Lemma 2.2(c)) transfers the bound to r̃_K. Since arctan is 1-Lipschitz,
  |σ̂_K(θ) − θ − 2β| ≤ 2η; induction and (R1) give |rot − β/π| ≤ η/π. (b): rot = p′/N with N even (Theorem A), so p′ is
  odd, p′q − pN is odd and hence nonzero, and |p′/N − p/q| ≥ 1/(qN); with (a), N ≥ π/(qη), and Theorem A(c) applies.
  (c): a nonzero trigonometric polynomial of degree ≤ d has at most 2d zeros, so ∂K₁ ∩ ∂K₂ has at most 2d components,
  while (b) gives at least π/(qη) > 2d. All correct. Remark 4.1 is correct.
- **§5, Theorem C.** (i): the implicit function theorem applied to φ_t = id − 2arctan R(t,·) = σ̂_t⁻¹, the chain rule,
  and 2r′/(1 + r²) = 1 − φ₀′ give ∂_tℓ = h + (h∘σ)σ′. Correct. (ii): for h ∈ ker L_σ, μ = h dθ satisfies σ_*μ = −μ;
  hence σ_*|μ| = |μ|, σ²_*μ = μ and μ(S¹) = 0. Irrational case: σ² is uniquely ergodic (R3), the Jordan parts μ^± are
  σ²-invariant, so μ^± = c_±ν, and c₊ = c₋ gives μ = 0. Rational case: on each component J of S¹ ∖ Fix(σ^N), the
  arcs [x_k, x_{k+1}) are wandering with equal |μ|-measure, so |μ|(J) = 0; then ∫ f dμ = (−1)^N ∫ f dμ. N odd gives
  μ = 0. For N even, h ≠ 0 forces the open set {h ≠ 0} into Fix(σ^N). The converse construction (transport h₀ along
  J, σJ, …, σ^{N−1}J with signs (−1)^j and derivative factors) satisfies the kernel equation, including at j = N − 1,
  where (σ^N)′ = 1 on J₀ and N is even. Correct. (iii): the multiplier 1 + e^{2imβ} vanishes iff 2mβ/π is an odd
  integer, i.e. iff β/π = p/q with q even and m ≡ q/2 (mod q). Correct.
- **§6.1–6.2, Lemmas 6.1–6.6.** Lemma 6.1 (rotation): correct. **Lemma 6.2 (new proof)**: correct line by line.
  w = 1/ρ gives w + w″ = κ̃/ρ³. The variation-of-constants formula for g = w − λ is positive for 0 < |φ − φ₀| ≤ π, hence
  for φ ≢ φ₀ by periodicity. K is the intersection of the half-planes H₀, hence a convex body with radial function ρ
  and boundary γ(ℝ), and γ is regular. ⟨γ(φ), n₀⟩ < 1 for φ ≢ φ₀ gives a unique contact point on each supporting
  line, hence strict convexity. Lemma 6.3 (polar endpoints): correct. Lemma 6.4 (interval Newton): correct, with the
  uniqueness and the inclusion from the mean value theorem. Lemma 6.5 (holomorphic continuation): correct. The
  principal branches avoid their cuts under the two hypotheses; f_∓ map U into U and are λ-Lipschitz on the convex
  set U, so Banach's theorem applies and uniform limits give holomorphy; uniqueness identifies the real fixed points
  with the geometric endpoints; |ℓ_K| ≤ 2 sup_U|E|. Lemma 6.6 (interpolation): correct. The contour shift gives
  |f̂_k| ≤ M e^{−s′|k|}; aliasing gives 2Σ_{|k|>N}|f̂_k| ≤ 4M e^{−s′(N+1)}/(1 − e^{−s′}); and the Lebesgue sum is at most
  2 + H_N (two nearest nodes contribute ≤ 1 each, and the k-th further node on each side ≤ 1/(2k)).
- **§6.3, Theorem D, Steps 1–7.** All correct (see §2 for the numbers). Step 2's symmetry argument extends the interval
  bounds from [0, π/2] to ℝ, and Lemma 6.2 applies. Step 3 bounds max ρ ≤ Σ|c_k|, computed exactly. Step 4 is
  |ρ(π/2) − ρ(0)| ≤ ‖ρ_K − ρ_{R_{π/2}K}‖_∞. Step 5 uses D(θ) = ℓ_K(θ) − ℓ_K(θ + π/2) (Lemma 6.1) on the balls around
  the nodes. In Step 6, the hypotheses of Lemma 6.5 hold on the full strip U by π-periodicity. Step 7 applies
  Lemma 6.6 with s′ = 2s to f(τ) = D(τ/2). Remark 6.7 is consistent with §6.4.
- **§6.4–6.6.** The description of the independent check is accurate (§2 below). **Corollary E (new)**: correct. For
  δ ∈ {0.08, 0.12, 0.2, 0.25}, K_{δ,256} and R_{π/2}K_{δ,256} lie in 𝒞: they are centrally symmetric (only even k),
  analytic, strictly convex (Step 2), and satisfy 1.2B ⊂ K ⊂ 2B because r_in ≥ 1.20012 and r_out ≤ 1.70212.
  Monotonicity gives ω(ε_{δ,256}) ≥ ‖ρ_{K₁} − ρ_{K₂}‖_∞ ≥ g. The four ε values round up the rerun bounds: 2.43760e-90,
  2.78304e-86, 1.79466e-72 and 1.81530e-59, against stated values 2.44e-90, 2.79e-86, 1.80e-72 and 1.82e-59. The four
  g values are 0.1599, 0.2399, 0.4002 and 0.4994. The constants are right: 0.1599·(2.44e-90)^{−1/4} = 4.05e21 > 4e21;
  0.1599/2.44e-90 = 6.55e88 ≥ 6.5e88; for C/log(1/ε), δ = 0.25 gives 0.4994·135.25 = 67.55 > 67.5 and is the best of
  the four (the others give 66.1, 47.3 and 33.0).
- **Remark 6.8 (†, compactness)**: correct (Blaschke selection plus continuity of ε and of the class conditions).
- **§7.** Proposition 7.1 (†): correct. (a) uses s∘σ = −s (Theorem A(b)) and the substitution φ = σ(θ); (b) uses
  s(θ + π/2) = −s(θ). **The paragraph after Proposition 7.1 (unaudited before)** is correct, given that the solution
  has C¹ boundary (needed for Proposition 7.1(a)). The functional ∫ s· is bounded and nonzero (optional suggestion 3),
  so DF(K) maps into a proper closed hyperplane. If ‖I − A·DF(K)‖ < 1, then A·DF(K) is invertible, so A is onto, A is
  an isomorphism by the open mapping theorem, and DF(K) is onto, a contradiction. Remark 7.2 (†): its argument (the
  composition operator is not Lipschitz in σ in fixed spaces) is correct; its last sentence is Fix 1. Remark 7.3 (†):
  consistent with the audit record. Its claims are labelled and used only for orientation and in L*₁.
- **L*₁ and L*₂** are labelled "open" in their headings and in §8 item 2. The text after them correctly says what
  each would give. The audit-only statements in Remark 7.4 and in §8 item 5 are flagged inline. Remark 7.4's arithmetic
  is correct: e^{−3π/(4δ²)} ≈ 10^{−159.9} at δ = 0.08, and the margins at δ = 0.2–0.35 are 38.7–46.2 orders of magnitude
  for M = 256. §8 item 5 (defects ≤ 7·10⁻¹⁵ at differences 0.16–0.24, 40 digits) matches the adversarial audit's table
  (6.8e-15 at 0.160 and 5.1e-15 at 0.237).
- **(†) labelling.** Remark 6.8, Proposition 7.1 and Remarks 7.2 and 7.3 carry (†), and the inline audit-only claims
  say so. Every audit-only item I could identify is marked; see optional suggestion 2 for the one dependency issue.

## 2. Certification

- **Rerun of `code/run_certificates.sh`** (copy in /tmp, nice 10, 2 cores; Python 3.12.3, python-flint 0.9.0 with
  FLINT 3.6.0, NumPy 2.5.5). All 12 runs exited with code 0, between 00:54:42 and 00:57:52 UTC. They took 7.2–114.5 s
  each (the paper reports 6.6–108 s) and about 3 min in total, as stated. Every log is identical to the committed log
  apart from timing fields.
  RESULT bounds: 3.28931e-57, 2.43760e-90 (δ = 0.08); 3.29696e-55, 2.78304e-86 (0.12); 9.41813e-43, 1.79466e-72 (0.2);
  2.14225e-33, 1.81530e-59 (0.25); 1.76841e-34, 2.86034e-56 (0.3); 1.10915e-27, 9.78997e-48 (0.35). Each rounds up to
  the ε of Table 1. `md5sum -c code/MD5SUMS`: 49/49 OK.
- **Tables 1–3**, checked entry by entry against the logs. Checked: r_in; r_out (exact rational Σ|c_k|, rounded up);
  κ; g; max_j|D(θ_j)|; λ; sup|Im α|; M_D; 2 + H_N; the tail; and (2 + H_N)·max + tail ≤ ε in every row. Table 1 gives
  one r_in, r_out, κ and g per δ for both M, and the M = 128 and M = 256 logs agree at the printed precision. The Step 6
  claims are min_U|ρ| ≥ 1.124
  (I find ≥ 1.12496), min Re(1 − ρ^{−2}) ≥ 0.209 (≥ 0.209758), and margin ≥ 0.0027 (smallest 0.00276, at δ = 0.2).
- **Description versus code.** 320-bit balls (M = 128) and 512-bit balls (M = 256): matches `run_times.txt` and the
  logs. Interval Newton at the nodes: matches Lemma 6.4 and Step 5. The nodes are n = 2N + 1 enclosed points, with
  intervals of radius 2^{−(P−38)} around Newton-refined midpoints, and the endpoint conditions are checked. Holomorphy
  strip: the code covers [0, π] × [−t, t] with 300 × ⌈600t/π⌉ boxes enlarged by 1.001 and encloses all quantities of
  Lemma 6.5 in complex ball arithmetic. Interpolation and aliasing: the final bound is exactly Lemma 6.6 with s′ = 2s,
  evaluated in ball arithmetic and rounded up. The program raises an error if any check fails. The argument covers all
  θ ∈ ℝ: Lemma 6.6 bounds the supremum over ℝ from the node values and the strip bound, and the node enclosures contain
  the exact node values.
- **Data.** The 12 coefficient files contain only even k (65 or 129 coefficients) with 92 (M = 128) or 148 (M = 256)
  significant digits, and c₂ is exactly the binary64 number nearest δ. This matches §1.3
  (`code_audit1/data_format_check.txt`).
- **Independent check** (`code/independent/run_independent.sh iv`; copy in /tmp, nice 10, 2 processes). Exit code 0,
  00:57:52 to 01:14:49 UTC (about 17 min on a shared machine; the paper says about 14 min). All 10 logs are identical
  to the committed ones apart from timing lines (`code_audit1/independent_rerun.txt`).
  - M = 256: sup ≤ 2.7214517e-91 with Arb, ≤ 2.721449962e-91 with mpmath; at θ = 0.770263671875, |D| ≥ 2.7174334e-91.
    M = 128: sup ≤ 3.7629181e-58 and ≤ 3.762917996e-58; at θ = 0.776611328125, |D| ≥ 3.7620759e-58. The largest
    remainder is 3.933e-105 < 4e-105.
  - Global checks: min ρ ≥ 1.33797753917, max ρ ≤ 1.49796830216, κ̃ ≥ 1.3999355, sup|α′| ≤ 0.1409363, and
    ρ(0) − ρ(π/2) = 0.15999015725786396653…, for both bodies.
  - Every figure stated in §6.4 and in §1.3 (2.73e-91, 2.717e-91) holds.
  - The code matches the description. There are 1609 intervals of half-width 2^{−12} (an assertion checks that they
    cover [0, π/4]), Taylor degree 29 with a 30th-coefficient Lagrange remainder enclosed over each interval, and four
    Horner sub-intervals. The bracket for Φ is certified by sign tests plus the monotonicity of id ± a. In the mpmath
    version, both chord endpoints are expanded at θ and the rotated body uses (−1)^{k/2}c_k. The independent code
    imports only its own module and the two interval libraries, not `rigorous_defect.py`. It treats only δ = 0.08
    (M = 128 and 256), so the paper's statement that the independent check covers only δ = 0.08 is accurate.
- **Remark 7.4 / §8 numbers.** The least-squares slopes of log|c_k^{(δ,256)}| over 128 ≤ k ≤ 256 are −0.4813 (δ = 0.2)
  and −0.3471 (δ = 0.35), against the paper's −0.48 and −0.35. The defect decay rates from M = 128 to M = 256 are
  0.5346 and 0.3608 per unit of M, against "e^{−0.53·128}" and "e^{−0.36·128}" (`code_audit1/coeff_slopes.txt`).

## 3. Problem, source, credits, novelty

- **Quotation.** Problem 5 and the sentence after it are verbatim from the ANRY23 preprint text in the repository
  (`data/pdf/P137.txt`, Section 7 "Some open questions", page 22, lines 1153–1158). There, [BL] is Discrete Math. 241
  (2001) 79–96. The open status is supported by FRSY26 §1 ("remains open even in the plane") and HR26 §1 ("Despite its
  simple formulation this problem remains open in general"); both quotations are exact. My own searches found no
  resolution of the planar problem and no previous numerical or validated work on it, so the paper's statement "We are
  not aware of previous numerical or validated work" is accurate as far as I can tell.
- **§1.2.** Each item checks against its source, except Fix 2:
  - The one-disc case is in YZ17 §1, and HR26 credits it to Santaló (1951), with the spherical analogue.
  - The zbMATH review confirms the single-touching-point case, the equal vertex number N(K), and that N is "equal and
    even" in a counterexample. It also confirms the codimension ≥ 2 result and the odd-dimensional many-balls result.
  - HR26 §1 confirms the planar 1 − ε variant, odd dimensions, and codimension > 1.
  - YZ17's abstract and Thm 3.1 confirm the two-discs result.
  - FRSY26 Theorem 6.2 is stated exactly as in the "Many distances" item, including a and T ⊂ (−a, a) with an
    accumulation point.
  - The HR26 Theorem 1 and Had26 Theorem 1 descriptions are accurate, and Had26 itself leaves convergence open.
- **§1.5 credits.** Crediting the chord map, its area preservation and the parity to [BL01] is consistent with the
  review. The lens/measure technique is classical: YZ17 uses the same Falconer–Gardner invariant-measure argument for
  two discs. The Rogers credit and the lemma number are Fix 2. "Theorem C(iii) is the classical linearization" and the
  link to the arithmetic conditions in HR26 and Had26 are fair; HR26 likewise reduces its problem to circle rotations.
- **Novelty.** The paper claims as new the kernel statement of Theorem C(ii) for general bodies, Theorem B(b)–(c),
  and Theorem D with Corollary E, "as far as we can tell". I found nothing that anticipates these. The closest work
  (YZ17's invariant measures, HR26's irrational rotations, Had26's 4D approximate solutions) is cited and correctly
  distinguished. The 2026 unrefereed three-dimensional preprint is mentioned correctly as a claim in ℝ³ that has no
  planar analogue.

## 4. Bibliography

There are 15 items, all cited, with no undefined citations. All nine DOIs resolve through the handle system, and the
Crossref metadata (title, authors, venue, volume, pages, year) matches each entry: ANRY23, BL01, Ham82, Joh17, KH95,
Mat26, MKC09, Yas11 and YZ17. Crossref gives 2010 for Yas11's online date; the print volume Math. Ann. 349 is 2011, as
cited. A fake control DOI is rejected (`code_audit1/doi_check.txt`). The arXiv entries are correct: 2610.10229 (Fish,
Ryabogin, Sun, Yaskin, 2026-10-07), 2609.10257 (Haddad, 2026-09-09) and 2605.00299 (Haddad, Ryabogin, 2026-05-01)
(`code_audit1/arxiv_check.txt`). San51's data (Math. Notae 11 (1951) 73–78) agrees with the reference lists of YZ17
and Had26. The software items (FLINT 3.6.0 with python-flint 0.9.0; mpmath 1.3.0) match the versions used in the reruns.

## 5. Author line, acknowledgment, writing rule

- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. PDF metadata: Author "Curated by Paata
  Ivanisvili", Title correct, Creator and Producer empty, 14 pages.
- The required acknowledgment line is present as the only text of the unnumbered "Acknowledgment" section. It is the
  only place in main.tex and in the PDF text where software tools or company names appear: the two names in the PDF
  text occur only in that line. The other software mentions are the open-source numerical libraries of the
  certification (Python, python-flint/FLINT/Arb, NumPy, mpmath) and the code directory.
- There are no e-mail addresses in main.tex or in the PDF text, and no `\thanks` or `\address`.

## 6. Compilation

I compiled a fresh copy of main.tex in `/tmp/audit1_build` (it has no other inputs) with four passes of
`timeout 900 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error`. All passes exited with code 0. The final
log has no warnings, undefined references or citations, multiply defined labels, overfull or underfull boxes, or rerun
requests; the only match for "warning" is a package name. The rebuilt PDF is 480234 bytes, the same as the committed
PDF. After masking /CreationDate, /ModDate and /ID the two files are byte-identical (masked md5
d6cf37f30c861bd7f4d81f9b7d94f79d for both). It has 14 pages, letter size, PDF 1.5.
