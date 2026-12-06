# Verdict: PASS WITH MINOR REVISIONS

*Paper audit 2 (independent referee).* Paper: "Tails of the number of neighbouring basins for the gradient flow of the
Gaussian entire function potential", by Paata Ivanisvili (`paper/basin-tails/main.tex`, 555 lines, md5 `c8ace7e1...`,
last changed in commit `a1c7f12`; compiled `main.pdf`, 13 pages).

Both theorems are correctly proved. I found no mathematical error. I re-derived every inequality and numerical constant in
Sections 3–5 by hand. The cited results (Theorems 1.2 and 1.4 of NSV07, the companion paper's Lemma NS and toolkit lemmas,
and Krishnapur's Theorem 1) are used within their exact hypotheses. I recomputed the numerical claims of Section 6 with my own
code: the separatrix tracing of Table 1, the margins, and the constants of (4.1). I checked the Monte Carlo values against the
companion paper's raw output; the only numbers I did not recompute are the grid areas of Figure 1. My own separatrix tracer
confirms the flower configuration for N = 20–60 (and N = 100) under perturbations of the
stated size: all 1680 perturbed configurations behaved as Proposition 3.7 predicts. The three required revisions are wording
corrections; none of them affects a theorem or a proof.

### Required revisions

**R1. Lines 485 and 497 (Section 6, separatrix tracing, and the caption of Table 1): the stress-test claim is stated more
generally than the test supports.** The sentence "That perturbations of size up to 3000ε_N do not break the configuration
indicates that the radius ε_N of Proposition 3.7 is conservative" is based on one random perturbation per row. Those
perturbations were also normalised by Σ_k|h_k| = sε_N, which is an upper bound for the sup norm, not the sup norm itself.
For these random polynomials (independent Gaussian coefficients, degree N+30), the true value of sup_{|z|≤1}|h| is only about
sε_N/4: at N = 100, over 200 samples, the median is 0.25·sε_N and the maximum 0.33·sε_N. On the circle |z| = 0.47, where the
saddles lie, max|h| is about sε_N/80 (median 0.013·sε_N). So the s = 3000 row of Table 1 tests one perturbation whose sup
norm is about 750ε_N. Requested change:
- On line 485, replace the sentence with, for example: "For N = 100 the configuration survived these random perturbations
  (one per row; their sup norm on the closed unit disc is about sε_N/4) up to s = 3000, which indicates that the radius
  ε_N of Proposition 3.7 is conservative; ...".
- On line 497, replace "with sup_{|z|≤1}|h| ≤ sε_N" with "with Σ_k|h_k| = sε_N (so that sup_{|z|≤1}|h| ≤ sε_N)".

My own stress test (§5.1 below) supports the conclusion at N = 100, even for adversarial perturbation types normalised by the
true sup norm. It also shows that the threshold depends on N: at N = 20 and N = 40, some perturbations with true sup norm
3000ε_N do break the configuration. So the factor 3000 must be stated for N = 100, as in the table. The author may cite
stronger evidence if desired, but the wording must match the test actually reported.

**R2. Line 367 (Remark 3.8(i)): the cross-reference does not prove the claim it is attached to.** The text says "although
some of them must have diameter at least ½√N (Remark 5.3(ii))". Remark 5.3(ii) only produces some long basin whose closure
meets D̄(0,ρ), and that basin need not be B(o) or one of the B(b_k). The claim itself is true: apply the argument of Lemma 5.1
directly to the N+1 basins B(o), B(b_0), …, B(b_{N−1}). They are disjoint and have area π; 0 lies in B(o); and the closure
of each B(b_k) contains the saddle s_k, which also lies in the closure of B(o). This gives a diameter of at least ½√(N+1).
Requested change: replace "(Remark 5.3(ii))" with, for example, "(by the argument of Lemma 5.1, since the closures of B(o)
and B(b_k) share the saddle s_k)".

**R3. Line 69: the description of the omitted part of the quotation is incomplete.** The text says "the omitted passage
concerns the mean of N_z". The passage replaced by "[…]" (NSV07 §12.3; `data/src/P037/section12.tex`, lines 52–68) also
contains the sentence "Clearly, N_z equals the number of saddle points of the potential U connected with the sink a_z by
gradient curves". The companion paper shows that this sentence is false as stated (its section "Where the word 'Clearly'
fails"), and Lemma 2.1 (Lemma NS), on which Proposition 3.7 rests, is its corrected form. A reader of the quotation should be
told this. Requested change, for example: "the omitted passage describes N_z through the saddle points connected with a_z
(a description corrected in [Iva]; see Lemma 2.1) and asks for the mean of N_z; both are the subject of the companion paper
[Iva]."

### Optional suggestions

- **O1 (bibliography, lines 536 and 545).** Add the publishers: for HKPV09, "Amer. Math. Soc., Providence, RI, 2009"; for
  NS10, "Hindustan Book Agency, New Delhi, 2010".
- **O2 (line 507).** The value −10.96 is the logarithm of the unrounded estimate 1.736·10⁻⁵ (20 of 1,152,023 zeros, with
  standard error 0.39·10⁻⁵, from `paper/gef-basins/code/montecarlo/analyze_output.txt`). A reader who recomputes it from
  the printed 1.7·10⁻⁵ gets −10.98. It would help to say this and to give the standard error of that logarithm (about
  ±0.22). That error makes the second difference "−1.7" uncertain by about ±0.2.
- **O3 (line 501).** The margins of Part B are computed in `check_constants.py` with the pointwise bound |h|·|1−P|. This is
  valid, since E = (zh' − h(1−P))/f, and sharper than the bound |h|(1+|P|) displayed in Lemma 3.1(d). With 1+|P| the margins
  change only in the third or fourth decimal (for example 0.2464 instead of 0.247 for −∂_xx W_f on Q at N = 100), and all
  remain positive (§5.3). One clause saying which bound was used would make the quoted numbers reproducible from the text.
- **O4 (Remark 4.2(i), line 422).** One could add that (right side of (4.1) − ½N² log N)/N² tends to 2 log 2 − ¼ ≈ 1.136
  as N → ∞. The convergence is slow: the value is 1.232 at N = 3·10⁴ and 1.206 at N = 10⁶ (§5.2).

---

## 1. What was done

- I read `targets/ROLES.md` first and consulted the verified record `targets/basin-tails/AUDIT.md` and `NOTE.md`.
  `AUDIT_paper_1.md` appeared in the paper folder during this audit; I did not read it.
- I compiled a copy in `/tmp` with three pdflatex runs. The result has no errors, no warnings (including no undefined
  references and no over- or underfull boxes) and 13 pages, and its extracted text is identical to the repository PDF. The
  `.tex` file in my copy has the same md5 as the committed file, and the working tree has no uncommitted changes to it.
- All scratch code is in `/tmp/audit_bt2` (`tracer.py`, `experiments.py`, `gauss_constants.py`, `margins_check.py`) and
  used at most 2 cores. The only file written in the repository is this report.

## 2. Independent outlines (formed before reading the proofs) and comparison

**Lower bound.** One needs an explicit configuration that forces N_0 ≥ N and costs exp(−O(N² log N)). My plan:
1. Take a polynomial model with a central zero and N zeros on a small circle, with N saddles, each saddle's two descending
   separatrices going to the centre and to one ring zero. The symmetric choice is z(z^N − r^N).
2. Prove that the separatrix pattern survives every perturbation of sup norm ≤ ε on a fixed disc, with ε only exponentially
   small in N relative to the scale r^{N+1}.
3. Convert separatrix connections into neighbours. This cannot be done naively, because "common boundary curve" is not the
   same as "saddle connected to both sinks"; it needs a statement like the companion paper's Lemma NS on the full-measure set
   P_0.
4. Bound the probability that the GEF lies in the ε-neighbourhood of λg by fixing the first ~N coefficients ξ_k within
   δ_k ≈ ε'√(k!)/m and controlling the tail with Markov's inequality. The cost is Σ_k log(1/δ_k²) ≈ ½N² log N + O(N²),
   which is Krishnapur's overcrowding cost of N+1 zeros in a fixed disc.

The main expected difficulty was uniformity in N of step 2. The paper follows the same scheme. For step 2 it uses the
logarithmic coordinate v = N log(z/r), in which the saddle region has size O(1) uniformly in N. It then combines a degree
argument in a saddle box, a trapping region (the funnel K = T ∪ Δ) and a zero disc around the centre. This is cleaner than
the implicit-function plus Lyapunov-function route I had planned, and every constant stays explicit.

**Upper bound.** If N_0 ≥ N, the N+1 disjoint basins of area π (B(a_0) and its neighbours) all touch B(a_0) ∋ 0. If every
basin near 0 had diameter ≤ ρ, they would all lie in D̄(0, 2ρ), so N+1 ≤ 4ρ². Hence some basin near 0 has diameter ≥ ½√N,
and the diameter tails of NSV07 give exp(−c√N (log N)^{3/2}). My first plan was to apply Theorem 1.3 of NSV07 at the points
of a grid with a union bound. That does not work directly: a long basin whose closure meets D̄(0,ρ) need not contain any grid
point. The paper's Lemma 5.2 avoids this. It applies the long gradient curve theorem (Theorem 1.4) to a square around the
sink b when |b| ≤ 3ρ, and to a square around a point of B near the origin when |b| > 3ρ. This is the right argument.

## 3. Line-by-line verification of the proofs

**Section 2.**
- The notation and almost-sure structure match the companion paper, `paper/gef-basins/main.tex`. I checked the definition of
  P_0 (§7 there), its invariance under T_w and under unimodular constants, and the properties quoted from §2.3, Proposition
  4.1 and §6.2. I also checked that 0 lies in a basin almost surely, and that N_0 is measurable (Lemma 7.6 there).
- Lemma 2.1 is the companion's Lemma 7.3, with the same hypotheses (f ∈ P_0, a ∈ Z_f) and the same conclusion; the
  "in particular" clause is immediate.
- Lemma 2.2(a)–(d) are the companion's Lemmas 2.1, 2.2, 8.2 and 8.3, as stated there.

**Lemma 3.1 (coordinate).**
- (a) and (b): the chain rule gives ∇W_f = N·conj(φ')·(∇U_f)∘φ = conj(z f'/f) − |z|², and
  d/dτ φ⁻¹(Z) = −(N/|Z|²)∇W_f.
- (c): z g'/g = 1 − P. With W_g = x + N log|1−e^v| − (N/2) r² e^{2x/N} + const and Φ = N log(1−e^v), we have Φ' = −P and
  Φ'' = −P_2, which gives all four derivatives.
- (d): W_f − W_g = Re Ψ with Ψ' = E. The bound on |E| and the Cauchy estimate for E' are correct.

**Lemma 3.2 (estimates).** I re-derived every number:
- (i): on Q', e^x ≤ 2.6178/N ≤ 0.0262, |P| ≤ 2.69, |e^v − 1| ≥ 0.9738, |z| ≥ 0.9404r, |g| ≥ 0.9146 r^{N+1}, and
  |E| ≤ 4.75/(90.99N) ≤ 0.053/N. With δ = ¼, |E'| ≤ 0.212/N.
- (ii): on T, e^x ≤ 0.49659, |P| ≤ 0.98645N, |z| ≥ 0.9618r, and |E| ≤ (2.05 + 0.99N)/(47.99N) ≤ 0.0211 at N = 100,
  tending to 0.0206.
- (iii): Σ_{k≥2} 2ζ(2k)/(2π)^{2k} ≤ 0.001425, so Re β ≥ 0.4152 and |β| ≤ 1.5848. Also |e^v − 1| ≥ 0.2321 and
  |E| ≤ 0.0700 at N = 100.
- (iv): p ≤ 3/(4e) = 0.27591, |P| ≤ 0.27676, |g| ≥ 0.4985 r^{N+1}, and |E| ≤ 0.0468/N. On ∂D_0, |g| > ε.

**Lemma 3.3 (sign conditions).**
- τ ≤ 0.02081 and τ_2 ≤ 0.04293.
- (C): ∂_yy W_f ≥ 0.2759 × 0.8346 − 0.0022 = 0.228 (this is also what `check_constants.txt` reports). The left side gives
  ≥ 0.4726, the right side ≤ 0.774 − 1.7465 + 0.0006, and the top side ≥ 0.127.
- (D): ψ is unimodal (ψ' = (a − (a+2)t)/(1+t)³). Nψ(3e/(4N)) ≥ 1.678 and Nψ(e^{−0.7}) ≥ 8.4; the top side gives ≥ 0.9387.
- (E): |(N+1)e^v − 1| ≥ 0.3616N, |z||f| ≤ 0.4474 r^N, and ⟨∇W_f, v⟩ = x(1−|z|²) + N Re β(v) + Re(Ev) ≥ −1.071 + 0.415N.
- (A): the margin is 0.4727.
- (B): |f'| ≥ 0.98 r^N and |z||f| ≤ 0.0625 r^N.

**Lemmas 3.4–3.6.**
- Lemma 3.4 (saddle box): the degree argument is correct. The comparison field A = (x̄ − x, y − ȳ) has degree −1, and every
  zero in Q_0 is a nondegenerate saddle of index −1, so there is exactly one. The exit argument for the separatrices is also
  correct: x > x_s along δ, the ω-limit is impossible, and the top and bottom sides are entry-only.
- Lemma 3.5 (funnel) and Lemma 3.6 (centre): correct. The first-exit-time argument uses Lemma 3.1(b) on φ(S) and the trap
  lemma. The monotonicity of |Z|² on A_0 is correct. Lemma 2.2(b) applies because the zeros are simple.
- The "four corners" remark in the proof of Lemma 3.5 is correct. At the two corners where the segments of T meet the arc,
  the interior angle is reflex (240°), and a field that points into both half-planes points into K there.

**Proposition 3.7.**
- The case k = 0 and the rotation f_k(z) = ω^{−k} f(ω^k z) are correct; f_k ∈ F_N because g(ωz) = ωg(z).
- The zeros b_k are distinct: the closed sectors |arg(ω^{−k}z)| ≤ 1/N are disjoint since 2π/N > 2/N, and φ(Δ) lies outside
  D_0.
- The consequence follows from Lemma 2.1, using 0 ∈ D_0 ⊂ B(o).

**Lemma 4.1.**
- The events G_k are independent and P(G_k) ≥ δ_k² e^{−4}.
- Markov's inequality gives P(G_∞^c) ≤ 2√π/(ε'√((m+1)!)) ≤ ½ by the choice of m.
- Σ_{k≤m} δ_k/√(k!) ≤ ε'/2, and δ_k < 1 in both cases m > N+1 and m = N+1.
- The four bullet bounds hold:
  - Δ_N ≤ 14.52 + 1.3863N + 2 log N ≤ 1.7N, and m + 1 ≤ 138.9 ≤ 1.4N at N = 100.
  - Λ ≤ ½N log N + 0.1931N + 2.75 log N + 6.84 ≤ ½N log N + 0.44N.
  - 2(m+1)Λ ≤ N² log N + 3.015N² at N = 100, and the excess decreases with N.
  - Σ log k! ≥ ½N² log N − 0.76N² for N ≥ 50, and log 2 + 4(m+1) ≤ 0.06N².
- The total is 3.85 ≤ 4.

**Theorem 1.**
- (a): λ_N F_N is closed, hence Borel, and Proposition 3.7 applies to f/λ_N on the full-measure set.
- (b): 63025.85 ≤ 63026 ≤ 63009 + 2 log 2 + 16. At N = 2, 63026.4 ≤ 22735·4·log 2 = 63034.2, and the gap increases with N.

**Lemmas 5.1, 5.2 and Theorem 2.**
- Lemma 5.1 is correct.
- In Lemma 5.2, case |b| ≤ 3ρ: |z − w|_∞ > ρ/(2√2) − ½ > ρ/4 for ρ > 4.83. Case |b| > 3ρ: |b − w|_∞ > (2ρ − 2)/√2 > ρ/2
  for ρ > 1.55.
- Lattice counts: π(3ρ + 1.7071)² ≤ 33ρ² for ρ ≥ 7.08, and π(ρ + 2.7071)² ≤ 6ρ² for ρ ≥ 7.09. Monotonicity of R(log R)^{3/2}
  gives the factor 39.
- Theorem 2: ρ = √N/2 ≥ 128, log(√N/16) ≥ ¼ log N for N ≥ 16⁴, and c = c_0/256.
- The event {N_0 ≥ N} is contained in E_ρ up to a null set, and the outer-probability reading of (LC) is all that is needed.

**Remarks and Section 7.**
- Remark 5.3(ii) is correct as stated (ρ < ½√(N+1) ⇔ 4ρ² − 1 < N). Remark 3.8(i) is the subject of R2.
- §7.2 is a correct deterministic argument: the discs D(s_k, ½) are disjoint, at most one contains a_0, and each separatrix
  to a_0 has length ≥ ½ inside its own disc.
- The exponent bookkeeping of the §7.3 heuristic is right: θ = α/(κ+α), and the improvement condition is κ(2α − 1) > α.

## 4. Cited results and their hypotheses

- **NSV07 Theorem 1.2 (partition).** Quoted verbatim (`data/src/P037/`). It is used only through the area π of the basins and
  the covering property, both contained in the companion's P_0.
- **NSV07 Theorem 1.4 (long gradient curve).** The hypothesis is R ≥ 1, with Q(w,s) the square of side 2s (NSV's convention,
  correctly quoted). The paper applies it with R = ρ/8 ≥ 1 and R = ρ/4 ≥ 2 (ρ ≥ 8 in Lemma 5.2; ρ ≥ 128 in Theorem 2). The
  translation to E(w,R) uses the γ-preserving homeomorphisms T_w (NSV07 Lemmas 2.4–2.6). The bound is read for the outer
  probability, so no measurability is assumed.
- **NSV07 Theorems 1.3 and 1.5, and §9.** Theorem 1.3 is used only in the introduction and in §7 (M2); Theorem 1.5 only in the
  conditional Remark 4.3; §9 only in the heuristic §7.4. All are stated correctly.
- **The companion paper `paper/gef-basins/main.tex`.** I checked that the statements cited match: Lemmas 2.1–2.3, 7.3 (NS),
  7.6, 8.1–8.3, Proposition 4.1, §6.2, Proposition 6.3 (Palm law, used for the "typical zero" reading), §11 (Monte Carlo) and
  §12.3 (the earlier conditional sketch).
- **Krishnapur [Kri06, Theorem 1].** I checked it against the arXiv abstract of math/0510588: "for any ε > 0 there is C_2
  (depending on ε, r) such that for every m ≥ 1, e^{−½m² log m + O(m²)} ≤ P[n(r) ≥ m] ≤ C_2 e^{−(½−ε)m² log m}". This is
  identical to Remark 4.3.

## 5. Numerical checks

### 5.1 Own separatrix tracer

**Method.** The code (`/tmp/audit_bt2/tracer.py`) is written independently of the paper's `sim_flower.py`.
- Coordinates and field: work in u = z/r with p(u) = u^{N+1} − u + h(ru)/r^{N+1}. Gradient curves of U_f are integral curves
  of X = r²u − conj(p'/p).
- Saddles: real 2-D Newton on p' − r² ū p (residuals ≤ 3.3·10⁻¹⁴), with the exact Hessian. Descending separatrices start at
  ±10⁻⁷ along the eigenvector of the negative eigenvalue.
- Integration: a vectorised adaptive Dormand–Prince 5(4) on X/|X| (rtol 10⁻⁹, atol 10⁻¹²), stopped within 10⁻⁶/N of a zero.
- Zeros: Newton started at the model zeros plus companion-matrix roots, verified by residual and deduplicated. The first
  version used companion-matrix roots only; for degree-130 perturbations at N = 100 it missed zeros (the trajectories then
  stalled), so it was replaced.
- Success is counted as in the paper: the saddle lies in ω^kφ(Q) with Hessian signature (−,+), and its two separatrices end
  at {o, b_k}. The Lemma 2.1 count (distinct ring zeros joined to o) is also recorded.

**Perturbations.** Each h is normalised by its true sup norm on the closed unit disc (FFT maximum on |z| = 1), so
sup_{|z|≤1}|h| = sε_N exactly. Seven types are used:
- a constant;
- z^j with j random in [0, N+5];
- GEF-type, ξ_k/√k! for k ≤ 90;
- independent Gaussian coefficients of degree N+30 (the paper's type);
- a random polynomial of degree 5;
- a Blaschke factor with its zero at or near a model saddle (largest |h'| there);
- a Blaschke factor with a random zero in D(0, 0.51).

**Validation.**
- h = 0 gives N/N for N = 20 and N = 60.
- An independent z-plane integration with an 8th-order Dormand–Prince solver (`DOP853`) agrees on test saddles (N = 30).
- The Horner and power-table polynomial evaluators agree to 9·10⁻¹⁵ relative, with identical endpoints and arc lengths.
- A constant perturbation moves the central zero to |o| ≈ s·r/(100N), as predicted analytically (|o| = 0.250 at N = 20,
  s = 1000), and the configuration breaks once o leaves the region inside the ring (s = 10⁴ at N = 20: 2/20).

**Part A: the stated size (s = 1), 40 independent draws per (N, type).** Every one of the 1680 configurations was fully
successful: N = 20, 30, 40, 50, 60 and 100, all seven types, all N saddles joining o to the N distinct b_k.

**Part B: stress test, true sup norm sε_N.** Each entry is the worst of 5 draws: the number of saddles joining o to b_k.
Every type and draw survives up to s = 1000 for N ≤ 40 and up to s = 3000 for N ≥ 60.

| N | s = 3000 | s = 10⁴ | s = 3·10⁴ |
|---|---|---|---|
| 20 | const 4, mono 20, GEF 16, iid 20, deg-5 17, Blaschke@saddle 2, Blaschke random 2 (of 20) | 0–20 | 0–3 |
| 40 | all 40 except Blaschke@saddle 31 (of 40) | const 2, GEF 1, deg-5 4, Blaschke 0, mono 27, iid 40 | 0–30 |
| 60 | all 60/60 | const 3, Blaschke@saddle 1, Blaschke random 8, GEF 44, deg-5 49, mono 60, iid 60 | 0–60 |
| 100 | all 100/100 | const 21, Blaschke@saddle 65, Blaschke random 53, others 100 | const 2, GEF 0, Blaschke 0, deg-5 48, mono 36, iid 100 |

So the true robustness radius is of order r^{N+1}: it breaks near s ≈ 100N, where a constant pushes o out of the ring. The
1/(100N) factor in ε_N is therefore the conservative part, consistent with Remark 4.2(ii). At N = 100 the paper's s = 3000
claim holds for every type tested. At N = 20 and 40 it does not hold for all types (see R1).

**Part C: the paper's normalisation.** With Σ|h_k| = sε_N, the ratio true sup/(sε_N) has median 0.326, 0.280 and 0.248 at
N = 30, 60 and 100 (maximum ≤ 0.454). On |z| = 0.47 the ratio is 0.026, 0.017 and 0.013. Rerunning the paper's N = 100 scales
s = 1, 30, 300 and 3000 with both normalisations (3 draws each) gives 100/100 in all 24 runs, so Table 1 is reproduced.

### 5.2 Gaussian ball constants (Lemma 4.1, (4.1))

I computed the right side of (4.1) exactly (`gauss_constants.py`): m is minimal with (m+1)! ≥ 16π/ε'², and the sum is exact.
I also computed the exact product of the disc probabilities. The values of (value − ½N² log N)/N² are:

| N | m | RHS of (4.1) | exact discs, P(G_∞) ≥ ½ | exact discs, P(G_∞) = 1 |
|---|---|---|---|---|
| 100 | 135 | 1.9003 | 1.8460 | 1.8459 |
| 200 | 256 | 1.6058 | 1.5801 | 1.5801 |
| 1000 | 1202 | 1.3394 | 1.3346 | 1.3346 |
| 10⁴ | 11498 | 1.2478 | 1.2473 | 1.2473 |
| 3·10⁴ | 34013 | 1.2319 | 1.2317 | 1.2317 |
| 10⁶ | 1099996 | 1.2058 | 1.2058 | 1.2058 |

These agree with every number on line 503 and in Remark 4.2(i): 1.900, 1.606, 1.339, 1.248 and 1.232, and a maximum of
1.9003 ≤ 1.91 over 100 ≤ N ≤ 2000, attained at N = 100. The inequality RHS ≤ ½N² log N + 4N² holds for every N in
[100, 20000]. My asymptotic derivation, with m + 1 ≈ N + 2N log 2/log N, gives the limit 2 log 2 − ¼ = 1.1363, consistent
with the slow decrease in the table (O4).

### 5.3 Margins of Lemma 3.3 (line 501)

My grid check (`margins_check.py`) uses the model g minus the worst-case perturbation terms with |h| ≤ ε,
|h'| ≤ ε/(1−|z|), the bound |h|(1+|P|), and |E'| from the Cauchy estimate on circles of radius ¼. At N = 100:

| condition | margin |
|---|---|
| ∂_yy W on Q | 0.2420 |
| −∂_xx W on Q | 0.2464 |
| top of Q | 0.1327 |
| left of Q | 0.5009 |
| right of Q | 1.0425 |
| −∂_x W on T | 1.0425 |
| top of T | 1.0128 |
| ∂Δ | 0.5743N |
| A_0 | 0.5009 |
| φ(Δ) | 0.3600 N r^N |
| D_0 | 0.9374 r^N |

The saddle of W_g is at x = ℓ + 0.0228. All of these match the paper's values. The only difference, 0.2464 against 0.247, is
explained by the paper's sharper factor |1−P| (O3). All margins are positive for N = 100, 101, 150, 300, 1000, 10⁴, 10⁵ and
10⁶.

### 5.4 Other numerical statements

- **Monte Carlo (line 507).** The values match the companion paper's raw output
  `paper/gef-basins/code/montecarlo/analyze_output.txt`:
  - The probabilities are 0.025364, 0.384381, 0.491338, 0.095943, 0.002957 and 1.736·10⁻⁵. The saddle-incidence count and
    the neighbour count differ at only one of 1,152,023 zeros.
  - No zero had more than 6 neighbours.
  - The logarithms are −0.711, −2.344, −5.82 and −10.961; the second differences are −1.85 and −1.66.
- **Figure 1.** Panel (a) is consistent with 13 basins of area π (a disc of radius √13 ≈ 3.6). In panel (b) the box Q spans
  [ℓ − 1, ℓ + 1] ≈ [−5.89, −3.89], the cross is at ℓ + 0.023 ≈ −4.87, and the line x = ℓ − 1 is where the text puts it.
  Both panels are labelled as illustrations. I did not recompute the grid areas 3.153 and 3.140–3.142 quoted on line 505.

## 6. Labelling of unproved material

- Remark 4.3 is headed "conditional on [Kri06]; not part of Theorems 1 and 2", and its more general statement is introduced
  as one "whose proof we have not written out".
- Section 7 opens with "Nothing in this section is used elsewhere, and the statements labelled heuristic are not proved".
  (M1) and (M2) are introduced as estimates "neither of which we can prove", the combination argument is labelled
  "Heuristic", and the candidates in §7.4 are examined "(heuristically)".
- Section 6 states that its results are numerical evidence and that nothing in Sections 3–5 depends on them.
- Nothing unproved is used in a proof.

## 7. Quotation, bibliography, novelty

- **Quotation (lines 71–75) and page reference (line 77).** The quotation is verbatim: compare
  `data/src/P037/section12.tex`, lines 49–52 and 70–73. The numbering "Question 12.4" and the location "page 50 of
  arXiv:math/0510654v3" are correct (printed page 50, PDF page 52 of
  `data/pdf/P037.pdf`). The description of the omission is the subject of R3.
- **Bibliography.** All six entries are cited, and the volume, issue, pages and years are correct (GAFA 17(3) 887–935;
  J. Stat. Phys. 124(6) 1399–1423; Israel J. Math. 144, 125–149; ICM 2010 Vol. III 1450–1484; Univ. Lecture Ser. 51).
  Publishers are missing in two entries (O1).
- **Novelty.** I searched the web and the citing literature of NSV07, including the 2010 ICM survey, which restates the N_z
  definitions but not the tail question, and a 2022 paper on critical points of white-noise spectrograms, which discusses
  only E N_z. I also checked the repository catalog (`catalog/openness/C1_random_zeros.md`, P037-Q4 "STILL OPEN"). I found no
  bound on the tails of N_z. The claim "As far as we can tell, Theorems 1 and 2 are new" is fair. Theorem 2 is honestly
  described as a short consequence of NSV07, and the leading term of Theorem 1 is correctly attributed to Krishnapur's
  overcrowding cost.

## 8. Writing rules

- The author line and the PDF metadata give only Paata Ivanisvili; the Creator and Producer fields are empty.
- The tools used are named only in the acknowledgment sentence on line 531, the last line of the text before the
  bibliography, as required. No other company or product name appears in `main.tex`, the PDF text or the `code/` directory.
- All files in `code/` are small (92 KB in total).
