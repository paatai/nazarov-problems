# Paper audit 1 — paper/rough-burgers (N170 = P046-Q3)

**Status line:** COMPLETE (VM clock; saves at 15:50, about 16:03, and 16:10 UTC). **Verdict: PASS WITH MINOR REVISIONS.**
Required: R1 (a heuristic is stated as a fact in §1.4) and R2 (journal numbering of KNS (85) omitted in §1.1).
Optional: O1–O5.
**Re-review (round 1), 16:16 UTC: PASS.** R1, R2 and O2–O5 are applied correctly, audit 2's changes are correct, and the
build is clean. See the last section.

Auditor: paper auditor 1 (independent of paper auditor 2). Paper audited: `paper/rough-burgers/main.tex` / `main.pdf`
as found on 2026-12-07 15:40 (main.tex 92 531 bytes, 783 lines; main.pdf 475 421 bytes).
Own check code: `code_audit1/check_audit1.py` (mpmath, single-threaded, about 7 s), output `code_audit1/check_audit1.txt`.
Scratch: `/tmp/rbp_audit1/` (blind derivations written before the proofs were read; compiled companion paper).

---

## Duty 1. Blind checks of items 1–8 of "Statements beyond the verified list"

Procedure. For each item I read only the statement (plus the definitions of §1.2, the notation of §2.1, (H1)–(H4), and
the companion facts (S1)–(S8), which are hypotheses), wrote a derivation in `/tmp/rbp_audit1/blind_derivations.md`, and only
then read the paper's proof. Caveat: (P1)–(P5) and (H5) are one-line items whose proofs sit in the same sentence as the
statement, so the first words of those proofs were visible when I read the statements; I derived them independently anyway.
The companion facts were checked against `paper/burgers-continuity/main.tex`, compiled in /tmp to read the numbers off its
aux file: Lemma 2.2 (Λf ≥ 0 at a maximum), Lemma 2.3 (positivity, for **every** non-decreasing φ and w ∈ C²), Def. 2.4,
Lemma 2.6, Lemma 4.1 (uniqueness of U_ψ), Prop. 4.2(a)–(f), Remark 4.3, Lemma 4.4(ii) (stated for **every** u₀ ∈ L¹) and
Theorem 8.2(d) all have exactly the numbers and contents used in (S1)–(S8).

**Item 1 — Lemma 2.1 (time traces, incl. restart (c)). VALID.**
My derivation: (a) test with φ(x)η(t/ε) and use continuity of g(t) = ∫v(t)φ at t = 0; (b) test with χ_ε(t)φ(x,t),
χ_ε ∈ C_c^∞((t₁,t₂)) a smoothed double ramp, so that the product extended by zero is in C^∞(𝕋×ℝ) and no extension theorem
is needed; g is continuous on [t₁,t₂]; (c) apply (b) to ψ(x,t) = φ(x,t−t₁) on [t₁,t₁+S′] with ψ(t₁+S′) = 0. The written
proof is the same argument with mollified piecewise-linear ramps ζ_δ∗η_n. Checked: the mollification facts stated at the
start (ζ Lipschitz with ζ′ ∈ L¹(ℝ)); admissibility (support in t ≤ δ+1/n < T in (a), in [t₁+δ/2, t₂−δ/2] in (b), vanishing
near t = 0 when t₁ = 0); the two limits n → ∞, δ → 0; boundedness of Λφ via the third x-derivative (§2.1); in (c) the
choice t₁ + T″ < t₂ < T exists and the L²_loc claim holds. No gap.

**Item 2 — Lemma 2.2 (Galilean invariance) and its uses. VALID.**
My derivation (ψ(y,t) = φ(y+λt,t), cross terms ∓λuψ_y cancel, ∫ψ_y = ∫Λψ = 0, λ∫∫ψ_t = −λ∫ψ(·,0) cancels the extra datum
term) coincides line by line with the written proof; all signs checked. (Trivial omission: w ∈ L²_loc because
(x,t) ↦ (x−λt,t) preserves measure; not worth a change.) Use in Remark 5.1(b): λ = −c gives u(x+ct,t) − c = W(x) − c, a
stationary distributional solution with datum W − c, so Theorem 1.4 applies to W − c ∈ L²; the converse V(x−ct)+c uses
λ = c. Correct. Use in Remark 6.4(a): see Duty 2 (invariance of (1.5) under a joint boost with c ↦ c + λ).

**Item 3 — Lemma 2.3 and (P5). VALID.**
My derivation: by Tonelli both {(x,h): f(x+h)−f(x) > κh} and its image under (x,h) ↦ (x+h,h) are null; integrate
f(x+h) ≤ f(x)+κh and f(x) ≤ f(x−h)+κh over h ∈ (0,1). Identical to the written proof. The constant is sharp (sawtooth
κ(x − ½) on [0,1)). (P5) = (S6) + Lemma 2.3 with κ = 1/t + (P2); (S6) is [Iva26, Lemma 4.4(ii)], which holds for every
u₀ ∈ L¹(𝕋) (checked in the companion), so (P5) holds as stated for every u₀ ∈ L¹ and t > 0. Consequence in Theorem 1.3(c):
u_KNS(t) = −S(t)V, ∫V = 0, so ‖u_KNS(t)‖_∞ ≤ 1/(2t); and u^{t₀}(t) bounded ≠ U unbounded for t₀ < t ≤ t₁. Correct.

**Item 4 — (P2)–(P4). VALID.**
(P2): d/dt∫U_ψ = 0 on (0,∞), continuity at 0 in H¹, then (S1) — as written. (P3): q = 1 from (S1) with v₀ = 0 and (P1);
q > 1: the written proof uses [Iva26, Lemma 2.3] with φ(s) = |s|^{q−2}s, which is non-decreasing (no continuity or Lipschitz
hypothesis is needed in that lemma; w = U_ψ(t) ∈ C^∞), then Fejér means and Fatou. Correct. (I had an alternative route:
Crandall–Tartar from (S1)+(P1), since |s|^q is a superposition of (s−c)_+ and (c−s)_+; either works.) (P4): (S1) with the
constant v₀ = M₀, (P1). Correct.

**Item 5 — Lemma 2.4 (a)–(c). VALID.**
(a) For 1 < p < 2: ‖u(t)‖₂² ≤ ‖u(t)‖_∞^{2−p}‖u(t)‖_p^p ≤ (|m| + 1/(2t))^{2−p}‖u₀‖_p^p, integrable at 0 since 2 − p < 1.
Distributional identity: the written proof integrates by parts on [ε, T₁] using (S5) and lets ε → 0 with (S1) and the
integrable bound C_φ(‖u‖₁ + ‖u‖₂²); this is cleaner than my approximation argument and correct. (b) weak convergence in L^p
(bounded by (P3), L¹-convergent by (S1), bounded functions dense in L^{p′}) plus convergence of norms plus uniform convexity
(Radon–Riesz): correct; continuity at t₀ > 0 from (S5). The attribution "this is the argument of [KNS, p. 31]" is checked in
Duty 4. (c) energy identity for the smooth solution on [ε,τ], (S3), and |û(0,t)|² = |∫u₀|² ≤ ‖u₀‖₂²: gives exactly
(T + 1/(4π))‖u₀‖₂² with the paper's H^{1/2} norm (|f̂(0)|² + Σ_{k≠0}|k||f̂(k)|²). Correct.

**Item 6 — (H5). VALID.** My derivation (|F|² ≤ h = P[|F*|²], h∘ω harmonic, mean value property, Parseval) is the written
proof; the bound h(ω(0)) ≤ (1+|ω(0)|)/(1−|ω(0)|)‖F*‖₂² follows from P_z ≤ (1+|z|)/(1−|z|). ("h is positive": non-negative
suffices; immaterial.)

**Item 7 — Theorem 3.3(c) ‖V‖₂ = 1; Remark 4.2(ii) BMO bound. VALID.**
Integrating ½V² + H̃V = ½ with ∫H̃V = 0 gives ‖V‖₂ = 1 (written proof, same). Independent cross-checks:
∫₀^{π/2} log²tan θ dθ = π³/8 gives ‖V‖₂² = (4/π²)(π²/4) = 1; numerically ‖V‖₂² − 1 ≈ 10⁻³¹ by quadrature, and the Fourier
form (32/π⁴)Σ O_n²/n² = 1 to 2·10⁻³¹ (Euler–Maclaurin summation with O_n = ψ(2n+1) − ½ψ(n+1) + ½γ). BMO:
(1/r)∫₀^r log(√2/(πx))dx = log(√2/(πr)) + 1 for 0 < r ≤ ½, the mean of the odd U over (−r,r) is 0, and |U| = |V| is even;
checked numerically (lhs − rhs ≈ 0.17–0.22 > 0 for r = ½, 10⁻¹, 10⁻³, 10⁻⁶).

**Item 8 — Theorem 1.4: ∫u = Im q(I(0)). VALID.**
My derivation: q ∈ H² (Lemma 3.1(a)), I(𝔻) ⊂ 𝔻, (H5) ⇒ G = q∘I ∈ H²; nontangential limit q(I*) because I* ≠ 1 a.e. ((H2)
applied to 1 − I) and q is continuous on 𝔻̄∖{1}; (H1) at z = 0 gives ∫G* = q(I(0)). The written proof (§5) is the same,
and the opening paragraph of §5 proves I* ≠ ζ₀ a.e. for every ζ₀ ∈ ∂𝔻. Numerical check with **complex** Möbius parameters
a = 0.3+0.4i, −0.55+0.2i, 0.8i (where Im q(−a) = −0.218, −0.424, −0.500 ≠ 0, so the check is not trivial, unlike the
repository's a = 0.4): ∫u − Im q(−a) ≈ 10⁻³⁰, and ½u² + H̃u − (Re q(−a) − ½) ≤ 6·10⁻³⁰ at three points each.

Summary of Duty 1: items 1–8 are all **VALID** as written; no fix required.

---

## Duty 2. Verified core as written

Procedure. Theorems 1.3–1.6, Proposition 1.7 and the proofs of §§3–8 were read line by line against
`targets/rough-burgers/constructor_A.md`, with the fixes listed in `targets/rough-burgers/AUDIT.md` (spelled out in
`audit_hostile_A.md` §K and `audit_hostile_B.md`).

Fixes. All are present.
- F-1 (constants are fixed points): (P1). The constant c lies in C([0,∞);L¹) and is a smooth solution, so U_c = c by
  [Iva26, Lemma 4.1], and S(t)c = U_c(t) by (S1).
- F-2: Theorem 3.3(e). The one-sided bound is attributed to S(t)u₀ for every u₀ ∈ L¹ (S6) and to entropy solutions only for
  order λ < 1 on ℝ [AA, Prop. 3.1]. It is not claimed for entropy solutions at λ = 1.
- C-1: proof of Theorem 4.1(b), l. 493: w ∈ C¹([0,T];H⁻¹), "since w ∈ C([0,T];L²) and the last identity holds across
  t = t₀, dw/dt has no singular part at t₀".
- C-2: Remark 4.2(i). u^∞ is excluded by boundedness at some t > 0, and the family by L^∞(𝕋×(ε,T)) for every ε, that is,
  by 𝒲^b_p(T); also by ℰ(T).
- C-3: Remark 4.2(ii). The δ < ½ statement: uniqueness fails in C([0,T];L²) ∩ L^∞(0,T;H^δ) for every δ ∈ (0,½).
- L-1: §1.4 credits TFH, JD, MM and Rønning, and the novelty sentence starts "As far as we can tell".
- Hostile B and blind B:
  - Cor. 6.2(b) has δ ∈ [δ₀, 4 − δ₀), with the sentence after the proof explaining why δ ≥ δ₀ is needed.
  - Theorem 1.6 (Step 0) and Proposition 1.7 (its proof in §8) derive v(0) = u₀ from Lemma 2.1(a).
  - There is no 𝒲^∞ clause: Remark 8.2 works in L^∞ ∩ C([0,T];L¹) and says that L¹-continuity is not automatic.
  - Remark 6.3 says "This norm is exactly 1 and it is not attained" and "we make no claim about the endpoint θ = 1".
- STATUS fixes F5 (Remark 6.4(c)), F6 (no entropy formulation of Lemma M) and F7 (Remark 7.2(c)) are present.
- **θ = 1 is not claimed anywhere.** Theorem 1.5 has θ ∈ [0,1), Cor. 6.2 has θ < 1, and the abstract says "less than 2".

Proofs (line by line; no gap found).
- §3. Lemma 3.1 covers the series of q, q ∈ H², the boundary values ½ + ½V² + iV, and Im q > M near 1. Lemma 3.2 is
  conformality onto Ω. Theorem 3.3:
  - (a): the two-sided bounds; e^{c|V|} is integrable iff c < π/2, since e^{c|V|} ≍ |x|^{−2c/π} near 0.
  - (b): the Fourier series, H^s iff s < ½.
  - (c): the identity and ‖V‖₂ = 1.
  - (d): V is a stationary distributional solution.
  - (e): the one-sided bound fails because of the upward jump from −∞ to +∞ at x = 0.
- §4. Theorem 4.1(a)–(c): u^{t₀} is a distributional solution by the restart Lemma 2.1(c) and Lemma 2.4(a). It is
  KNS-weak (C_w, du/dt ∈ L¹(H⁻¹), C-1), continuous in L^p by Lemma 2.4(b) and in H^s by (S8), and the u^{t₀} are distinct
  by (P5).
  - Remark 4.3 (other circles): the scaling u(Bx,Bt) is correct.
- §5. Theorem 1.4.
  - (i)⇔(i′)⇔(ii): test with φ(x)ψ(t) with ∫ψ = 1, and ∫uΛφ = −∫(H̃u)φ′. The constant C = ½‖u‖₂² comes from
    integrating (ii).
  - (ii)⇒(iii): G* = ½ + C − H̃u + iu has no negative modes, so G = P[G*] ∈ H², and G* ∈ ∂Ω a.e. by (ii).
    - G(𝔻) ⊂ Ω̄ by Cauchy–Schwarz for P_z, and G(𝔻) ⊂ Ω by openness and convexity.
    - I = q⁻¹∘G is then inner, with limits in ∂𝔻∖{1}.
  - (iii)⇒(ii): (H5), (H1) and (H4).
  - Bounded ⇒ constant: the harmonic-measure argument with h = P[𝟙_J] on the arc J around 1, using h∘I = P[(h∘I)*] and
    I* ≠ 1 a.e.
  - Remark 5.1(a): the Möbius family equals [JD, eq. (35)] with A = (1−a)/(1+a), via half-angle tangents (re-derived).
  - Remark 5.1(b): see item 2 of Duty 1.
- §6. Lemma 6.1 is the weak ODE with β ∈ L², h ∈ L¹, using the H¹ test functions e^Bχ.
  - Theorem 1.5: the per-mode Duhamel formula, then Young's inequality with ∫₀^Tρ_k = 1 − e^{−2π|k|T} ≤ 1, then Minkowski in
    ℓ²(L²), giving ‖w‖ ≤ T^{1/2}‖w₀‖₂ + θ‖w‖. The measurability and L²-integrability of c are checked.
  - Cor. 6.2: measurability of ess sup in t via L^j norms, c = ¼(m + M).
  - Remark 6.3: I rederived the ratio 1 − 2(1−e^{−L})/L + (1−e^{−2L})/(2L).
  - Remark 6.4(a)–(c): correct.
- §7. Lemma 7.1: Galerkin with H^m bounds (commutator −½∫b̃_x(∂^mφ)²), Arzelà–Ascoli, C^∞ up to the endpoints, the maximum
  principle via Danskin-type differentiation of max_x, and the bound on φ_x with Q ≥ 0 since ∫ϑ = 0.
  - Theorem 1.6 Steps 0–3: Step 0 gives v bounded on (ε,T) by Lemma 2.3. Steps 1–3 use the duality identity, the
    mollification a^μ with a^μ_x ≤ κ everywhere, the error term ‖w‖_∞‖a − a^μ‖₁e^{κ(τ−ε)}‖ψ′‖_∞ → 0, and ‖w(ε)‖₁ → 0.
  - Remark 7.2: correct.
- §8. Prop. 8.1, (b)⇒(a): ṽ ∈ 𝒪(t₂−t₁) with an L^∞ ⊂ L² datum, then Theorem 1.6 with p = 2.
  - Prop. 1.7: L¹-contraction (S1) and the semigroup (S2), then ε → 0.
  - Remark 8.2.
  - Evidence item (1): Cor. 6.2(a), with osc S(t)v(t₁) ≤ osc v(t₁) by (P4).
  - Items (3) and (4) are labelled heuristic; item (4) matches [AA] (see Duty 4).

Scripts in `code/`. `check_rough_burgers.py` was rerun single-threaded (OMP/OPENBLAS/MKL_NUM_THREADS=1) from a copy in
`/tmp/rbp_audit1/rerun/`, with output to /tmp. It takes 2.0 s, and its output is **byte-identical** to the stored
`code/check_rough_burgers.txt` ("all checks passed (42 checks)"), so the STATUS claim holds.
- The checks match the paper's numbering and statements: Lemma 3.1(a),(b), Lemma 3.2, Theorem 3.3(a)–(d), Remark 4.2(ii),
  Remark 5.1(a) with [JD, (35)], Theorem 1.4 for a Möbius member, and Remark 6.3.
- Coverage remark: the Möbius test of ∫u = Im q(I(0)) uses only real a = 0.4, where ∫u = 0 by symmetry. My
  `code_audit1/check_audit1.py` (3) adds complex a, where Im q(−a) ≠ 0; see Duty 1, item 8.

---

## Duty 3. Wording versus status

- **Abstract.** Consistent with the verified list:
  - non-uniqueness in C([0,T];L^p) for every p and among KNS-weak solutions;
  - U ∈ ⋂_{p<∞}L^p ∩ ⋂_{s<1/2}H^s, with the identity;
  - S(t)U is bounded for t > 0, and the switched family;
  - the classification and bounded ⇒ constant;
  - "sum stays within distance less than 2 of a function of time", which is Theorem 1.5 with 2θ < 2;
  - the Oleinik class for every L^p datum;
  - Lemma M and the energy class stated as open.

  No θ = 1 claim. A small imprecision (KNS construct the solution for real data of mean zero) is O1.
- **Introduction, Table 1, Remarks.** All table rows match the theorems:
  - "yes" for [Iva26, Remark 4.3], Theorem 1.6, Theorem 1.5/Cor. 6.2 and [KNS, Theorem 2.8];
  - "no" for Theorem 1.3;
  - "open" for 𝒲^b_p (Prop. 1.7 / Lemma M), bounded with large oscillation, and ℰ(T).

  The text after the table says "We do not know whether uniqueness holds in these classes". In the Results section,
  "The constant 1 in θ < 1 is the exact L² norm of the critical Duhamel operator" is correct, and it does not claim
  sharpness of θ < 1.
- **One overstatement (R1).** §1.4, l. 221: "At the critical order λ = 1 a stationary discontinuity must have infinite
  one-sided limits (Remark 3.4)". Remark 3.4 is titled "Why the singularity is logarithmic; heuristic" and ends "We do not
  use this remark". The introduction states as a fact what the paper only supports heuristically. The same sentence says
  "non-constant stationary solutions are unbounded"; Theorem 1.4 proves this for u ∈ L² only.
- **Novelty.** Only "As far as we can tell, ... are new" (§1.4), and for Theorem 1.5 "elementary; we did not find it in
  the literature". Theorem 1.6 carries no novelty claim; it is described as Oleinik's duality method ("a statement of this
  kind at the critical order on 𝕋"). Correct and suitably hedged.
- **Credits for V.** TFH [eq. (4.22)] and JD [Section IV, eq. (35)] are correct; details in Duty 4.
  - I verified TFH (4.22) in the HAL scan of J. Physique 46 (1985), p. 1492:
    u(x) ~ −(1/π²)∫cot((x−iy)/2) ln[coth(|y|/4)] dy.
  - Numerically this integral equals the JD closed form −(2/π) log cot(x/4) (difference ≤ 2·10⁻³¹ at x = 0.3, 1, 2.5;
    `code_audit1/check_audit1.py` (4)).
  - So "TFH obtained the slope ... as an integral against an explicit pole density" and "JD gave its closed form" are
    both accurate. JD (32) [= their (4.7)] says the ln coth density was "obtained by TFH via Fourier transformations"; it
    corresponds to the maximal pole number 2Nν = 1, hence "maximal amplitude".
  - "They checked the equation formally for x ≠ 0" is accurate, but the check is in JD **Section V** ("provided x ≠ 0
    (mod 2π)"), not Section IV (O2).
  - "These works ... give no proof" is accurate.
- **Credits for q.** Ma–Minda 1992 and Rønning 1993 are the standard references for the parabolic region
  {Re w > |w − 1|} = {(Im w)² < 2Re w − 1} and for UCV / parabolic starlike functions. Also
  (8/π²)(artanh√z)² = (2/π²)(log((1+√z)/(1−√z)))², the standard Ma–Minda/Rønning function. I could not download either
  paper (access was blocked), so the bibliographic data are checked from standard knowledge only.
- **Open problems** (§9, Problems 9.1–9.4 and the closing sentence) are stated precisely and consistently with
  Prop. 1.7, Remark 8.2 and Theorem 1.3. The "necessarily ... if Lemma M holds" in 9.4 is correct by Prop. 1.7.
- Minor wording (optional):
  - O3: Remark 4.2(i), "The whole family {u^{t₀}} is excluded": u⁰ itself belongs to 𝒲^b_p.
  - O4: §8 "the conditional uniqueness theorem quoted in Section 1.1": it is paraphrased there, not quoted.

---

## Duty 4. Citations and quotations

KNS. I checked against `data/src/P046/main.tex` (arXiv TeX), `data/pdf/P046.txt` (arXiv v1 PDF text, page breaks) and
the journal PDF text in /tmp (`/tmp/kns_journal.txt`, Dyn. PDE 5 (2008) 211–240).
- The Theorem 5.3 quote is verbatim (TeX l. 2036–2056), including "(79)", (95)–(97) and "Here F is defined in (85)". It is
  on arXiv p. 31, and the arXiv numbers (79), (85), (95)–(97) are correct.
- The introduction quote is verbatim (TeX l. 305–310) and on arXiv p. 4.
- The Remark 2 quote is verbatim (TeX l. 2065–2069). It is on arXiv p. 31 and journal p. 237 (both confirmed).
- The Definition quote is verbatim (TeX l. 214–222), equation (2) in both versions, on arXiv p. 2.
- "This is the argument of [KNS, p. 31]" is correct: weak convergence plus convergence of norms plus "uniform concavity"
  [sic] of L^p, just before Theorem 5.3. It is on arXiv p. 31 (journal p. 236).
- Theorems 1.2, 2.8, 3.1 and 3.2 are paraphrased correctly. 3.1: α = ½, H^s with s > ½, a global solution in
  C([0,∞),H^s) ∩ C((0,∞),C^∞), unique in C([0,T],L²) ∩ L^{3/(2δ)}(H^δ). 3.2: analyticity. 2.8: conditional uniqueness
  with s > 3/2 − 2α = ½ at α = ½.
- Theorem numbers are the same in the journal (checked: 1.2, 2.5, 2.8, 3.1, 3.2, 5.3, 6.2).
- Real data of mean zero: TeX l. 177–184.
- **Journal numbering (R2).** In the journal, Theorem 5.3 reads "of the equation (80)", (96)–(98), "Here F is defined in
  (86)". The sentence in §1.1 (l. 56) lists only "(79) and (95)–(97) ... are numbered (80) and (96)–(98)". It omits
  (85) → (86), although (85) is cited in the quote. The companion paper's corresponding sentence and this paper's own
  STATUS.md both include (85).

Other sources (downloaded to `/tmp/rbp_audit1/src/`):
- Kiselev survey (arXiv:1009.0540). The title is "Regularity and Blow up for Active Scalars". The quote is item 2 of
  "Conclusions and some open problems", the last section (TeX l. 1614), verbatim.
- Alibaud–Andreianov (arXiv:0907.3695v3, TeX).
  - The intro sentence is verbatim (l. 124). It follows the DGV sentence "For λ > 1 the notion of weak solution ... is
    sufficient to ensure the uniqueness", so "after recalling this result" and "For λ > 1 bounded weak solutions are
    unique [DGV]" are correct.
  - Reference numbers: counting the active \bibitem's gives [12] = ChCz08, [15] = DoDuLi09, [24] = KiNaSh08,
    [27] = MiWu08.
  - Numbering: counters are per environment type and numbered within sections, which gives:
    - Theorem 1.1 is non-uniqueness for λ ∈ (0,1) with L^∞ data.
    - Definition 2.2 is weak solutions in L^∞.
    - Proposition 3.1 is the Oleinik inequality ∂_x u ≤ 1/t for the entropy solution.
    - Remark 3.1 contains "we think that the Oleinik inequality gives a necessary and sufficient condition for a weak
      solution to be an entropy solution".
    - Proposition 5.2 is the bounded non-entropy stationary solution.
    - (5.3) is the third numbered equation of §5: the averages over (0,h) and (−h,0) tend to ±1.
  - "Odd" is from l. 540 ("an odd weak stationary solution").
  - "Entropy solutions are unique [Al]" is AA's Theorem 2.1 [Ali07].
- Joulin–Denet (arXiv:0806.4338, TeX). The title matches [JD08].
  - Section IV is "Mono-coalesced, periodic crest".
  - Eq. (35) is the 35th numbered equation (label eq:4.10):
    φ_x = −(1/π) sgn(ξ) log((cosh ξ+1)/(cosh ξ−1)), tan(x/2) = A sinh ξ, −π ≤ x ≤ π, with A = tanh(B_max/2) ≤ 1.
  - The TFH case πφ_x = −2 sgn(x) log|cot x/4| is stated just after (35).
  - The formal check is in Section V (see O2).
- TFH (HAL jpa-00210093): J. Physique 46 (1985) no. 9, 1485–1494, title correct; eq. (4.22) as in Duty 3.
- Coclite–di Ruvo (arXiv:1403.2349). The title is correct, and the abstract says "prove uniqueness via a nonlocal adjoint
  problem". This matches the paper's sentence.
- Chan–Czubak (arXiv:0810.3055). Main theorem: a global weak solution for L²(ℝ^N) data, locally Hölder; corollary: smooth.
  The words "unique/uniqueness" occur only for QG and an auxiliary λ. So "we found no uniqueness statement there" is
  correct.
- Miao–Wu (arXiv:0805.3465). The abstract states global well-posedness in Ḃ^{1/p}_{p,1}(ℝ), and the journal reference
  JDE 247 (2009) 1673–1693 matches. DDL is not checked: the paper itself says "abstract only". DDL's data match AA's
  bibliography.
- The [Iva26] title is identical to the companion's \title. Companion facts (S1)–(S8), Lemma 2.2 and Lemma 2.3 have the
  right numbers and contents (Duty 1).
- Bibliographic data of AA, Al, ChCz, CdR, DDL, DGV, KNS, Ki, MW and TFH are correct as far as checked (arXiv
  journal-refs, AA's bibliography, HAL). Du, MM, Ol and Rø are the standard data; I did not re-check them at source.

---

## Duty 5. Build and writing rules

- **Build.** I copied `main.tex` to `/tmp/rbp_audit1/build/` and ran three `pdflatex -interaction=nonstopmode` passes, all
  with exit 0.
  - Pass 1: undefined citations (no aux yet). Pass 2: the rerun note for `main.out`.
  - The final pass and `main.log` have **0** LaTeX, package or class warnings, **0** undefined references or citations,
    and **0** overfull or underfull boxes.
  - Output: 18 pages, 475 421 bytes.
- **Committed PDF vs source.** `main.tex` and `main.pdf` equal HEAD (read-only `git diff`). The committed `main.pdf` and my
  build have the same size, and they are **identical after removing /CreationDate, /ModDate and /ID**. The `pdftotext`
  output is identical. The page count is 18.
- **Metadata.** `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator empty, Producer empty, Title correct.
  - The info dictionary still carries the standard pdfTeX banner (`PTEX.Fullbanner`, naming the TeX engine and
    distribution). These are not company, lab or AI-product names, so this does not violate ROLES.md. The companion paper
    suppresses it with `\pdfsuppressptexinfo=-1` (O5).
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 42). It renders exactly as "Curated by Paata
  Ivanisvili" on p. 1 and in the running heads. There is no `\address`, `\email` or `\thanks`. The self-citation [Iva26]
  uses the same author line.
- **Acknowledgment.** l. 728–729: `\subsection*{Acknowledgments}` followed by the prescribed sentence, character for
  character. The next non-blank line is `\begin{thebibliography}`. In the PDF it is the last line of p. 17, and
  "References" follows on p. 18.
- **Names.** I grepped `main.tex` and the PDF text for company, lab, product, agent and e-mail/URL patterns (case
  insensitive, about 60 patterns). The only hit is the prescribed acknowledgment sentence; "notion" in the §1.2 heading is
  the ordinary word. There are no URLs and no e-mail addresses.

---

## Verdict: **PASS WITH MINOR REVISIONS**

There is no mathematical error.
- The eight BEYOND items checked blind are all VALID.
- The verified core (Theorems 1.3–1.6, Proposition 1.7, §§3–8) is correct as written, with every fix of
  `targets/rough-burgers/AUDIT.md` applied.
- θ = 1 is not claimed.
- The scripts reproduce byte-for-byte.
- The build is clean, and the writing rules are met.

Two wording and citation fixes are required.

**Required changes**

- **R1** (§1.4 "Relation to previous work", main.tex l. 221, p. 5; overstatement of a heuristic).
  - Replace: `At the critical order $\lambda=1$ a stationary discontinuity must have infinite one-sided limits
    (Remark~\ref{rem:heuristic}), and by Theorem~\ref{thm:stationary} non-constant stationary solutions are unbounded;`
  - By: `At the critical order $\lambda=1$ a heuristic computation (Remark~\ref{rem:heuristic}) indicates that a
    stationary discontinuity must have infinite one-sided limits, and by Theorem~\ref{thm:stationary} non-constant
    stationary solutions in $L^2$ are unbounded;`
  - Reason: Remark 3.4 is labelled heuristic and "We do not use this remark", and Theorem 1.4 assumes u ∈ L².
- **R2** (§1.1, main.tex l. 56, p. 1; journal numbering incomplete).
  - Replace: `in the journal version the equations (79) and (95)--(97) cited below are numbered (80) and (96)--(98)`
  - By: `in the journal version the equations (79), (85) and (95)--(97) cited below are numbered (80), (86) and (96)--(98)`
  - Reason: the Theorem 5.3 quote cites "(85)", which is (86) in the journal ("Here F is defined in (86)",
    `/tmp/kns_journal.txt`). The companion paper and this paper's STATUS.md both list it.

**Optional changes**

- **O1** (abstract, l. 48). KNS work with real data of mean zero. Possible wording: "constructed, for every real
  $u_0\in L^p$ of the circle with $1<p<\infty$ (of mean zero; general means follow by a Galilean transformation), ...".
  Very minor: the introduction already says this.
- **O2** (§1.4, l. 219). "they checked the equation formally for $x\ne0$" → "they checked the equation formally for
  $x\ne0$ \cite[Section~V]{JD}". The check is in JD §V, not §IV.
- **O3** (Remark 4.2(i), l. 505). "The whole family $\{u^{t_0}\}$ is excluded by the condition" → "All $u^{t_0}$ with
  $t_0>0$ are excluded by the condition". u⁰ = S(·)U itself belongs to 𝒲^b_p(T).
- **O4** (§8 "Literature", l. 706). "the conditional uniqueness theorem quoted in Section~\ref{sec:question}" → "... stated
  in Section~\ref{sec:question}". It is paraphrased there, not quoted.
- **O5** (preamble). Add `\pdfsuppressptexinfo=-1` as the first line, as in `paper/burgers-continuity/main.tex`, to drop
  the pdfTeX banner from the PDF info dictionary.

---

## Re-review (round 1)

Done 2026-12-07, 16:12–16:16 UTC (VM clock), against `REVISIONS.md` (round 1).
- Baseline: `/tmp/rbp_main_before_rev.tex` is byte-identical to the audited version
  (`git show 53bdd8f:paper/rough-burgers/main.tex`).
- Revised files: `main.tex` (md5 87c6befd…) and `main.pdf` (md5 a5513437…) equal HEAD and the values in `REVISIONS.md`.
- Scope of the diff: exactly ten changes (one added line, nine changed lines), all listed in `REVISIONS.md`. Nothing else
  changed, and `code/` is unchanged since the audited commit.

**(1) My requests: all applied correctly.**
- **R1** (l. 222). New text: "a heuristic computation (Remark 3.4) indicates that a stationary jump discontinuity must
  have infinite one-sided limits, and by Theorem 1.4 non-constant stationary solutions in L² are unbounded". This is my
  wording plus audit 2's "jump". "Jump" matches Remark 3.4 itself ("A jump of finite size J cannot be stationary ... only if
  the one-sided limits are infinite"). Correct.
- **R2** (l. 57). "(79), (85) and (95)–(97) ... are numbered (80), (86) and (96)–(98)". This agrees with the journal text.
- **O2** (l. 220). "they checked the equation formally for x ≠ 0 [JD, Section V]". I re-checked this in the compiled arXiv
  PDF; arXiv lists only v1. The check ("for x ≠ 0 at least", "provided x ≠ 0 (mod 2π)") is in Section V "Flame speed from
  continuous pole-density". Eq. (35) and Section IV are as cited.
- **O3** (l. 506). Applied, as audit 2's R1; see (2).
- **O4** (l. 707). "stated in Section 1.1".
- **O5** (l. 1). `\pdfsuppressptexinfo=-1` is the first line, and the PDF no longer contains the pdfTeX banner.
- **O1** was not applied. That is acceptable: it was optional, and §1.1 states the mean-zero convention.

**(2) Audit 2's changes: all correct; no new error.**
- **Abstract.**
  - "which appears at a formal level in flame-front theory" is consistent with §1.4 and with the TFH/JD check of Duty 3.
  - "within uniform distance less than 2 of a function of time" is exactly Theorem 1.5: |u + v − 2c(t)| ≤ 2θ a.e. with
    θ < 1.
  - No overclaim, no θ = 1 statement, no names.
- **Remark 4.2(i).** "All members u^{t₀} with t₀ > 0 are excluded ... They are also excluded by the energy class" is
  correct. It includes t₀ = ∞, and u⁰ = S(·)U lies in 𝒲^b_p(T) and, by Lemma 2.4(c), in ℰ(T).
- **After Corollary 6.2.** "since osc S(t)u₀ ≤ δ₀ by (P4) and ..." supplies the upper bound. The lower bound comes from
  osc f ≤ lim inf osc f_j along a.e.-convergent subsequences, so osc S(t)u₀ → δ₀ follows. Correct.
- **Remark 8.2, first new sentence: "‖v(t)‖_∞ ≤ ‖v‖_{L^∞(𝕋×(0,T))} for every t, by the continuity of v in L¹".**
  Correct.
  - By Fubini, the bound holds for a.e. t.
  - For any other t, take t_j → t in that set. Then v(t_j) → v(t) in L¹, and an a.e.-convergent subsequence gives the
    bound.
  - This is exactly what the interpolation ‖v(t) − v(s)‖_p ≤ (2K)^{1−1/p}‖v(t) − v(s)‖₁^{1/p} needs to give
    v ∈ C([0,T];L^p), and hence membership in 𝒲^b_p(T).
- **Remark 8.2, the parenthesis "(the definition gives weak continuity in L² after correction on a null set of times)".**
  Correct.
  - For ψ ∈ C^∞(𝕋), testing Definition 1.1 with ψ(x)η(t) shows that g_ψ(t) = ∫v(t)ψ has weak derivative
    ∫(½v²ψ′ − vΛψ) ∈ L^∞(0,T). So g_ψ has a Lipschitz representative.
  - Take a common null set for a countable dense set of ψ, and use ‖v(t)‖₂ ≤ K for a.e. t. This gives a weakly continuous
    L²-valued representative, with value u₀ at t = 0.
  - "Which we cannot derive from the definition" is an accurate statement of what is not known, and is more careful than
    the former "not automatic".
- **"(see the introduction of [AA])" after [DGV]** (l. 222 and l. 707). Correct: AA's introduction (TeX l. 120–123) says
  "For λ > 1 the notion of weak solution ... is sufficient to ensure the uniqueness and stability result, see ...
  [DrGaVo03]".
- **[JD08] "(equation and section numbers cited from the arXiv version)".** Correct: arXiv:0806.4338 has the single
  version v1, whose compiled PDF has (35), Section IV and Section V as cited.

**(3) Build and writing rules: all clean.**
- **Build.** Three pdflatex passes in `/tmp/rbp_audit1/build_r1/`, all exit 0. The final pass and `main.log` have
  0 warnings, 0 undefined references or citations, and 0 over/underfull boxes. Output: 18 pages, 476 670 bytes.
- **Committed PDF.** It equals the build except for /CreationDate, /ModDate and /ID, and the `pdftotext` output is
  identical.
- **Metadata.** `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty. There is no PTEX.Fullbanner
  and no other tool string.
- **Author and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are unchanged. The
  acknowledgment (l. 729–730) is unchanged and is still the last line before `\begin{thebibliography}`; in the PDF it sits
  directly above "References" on p. 18.
- **Names.** The scan of the source and the PDF text finds only the prescribed acknowledgment sentence.
- **Scripts.** A rerun of `code/check_rough_burgers.py` (single-threaded) is byte-identical to the stored output
  (42 checks).

Cosmetic, no action needed: §8 "Literature" now reads "... unique [DGV] (see the introduction of [AA]). The introduction of
[AA] states, after recalling this result: ...", which is slightly repetitive but harmless.

**Verdict (round 1): PASS.** There are no remaining required changes, and the paper may be marked final.
