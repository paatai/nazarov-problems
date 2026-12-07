# Paper audit 1 — paper/rough-burgers (N170 = P046-Q3)

**Status line:** IN PROGRESS (started 2026-12-07 15:45 UTC; last save 16:15 UTC). Duty 1 DONE (items 1–8 all VALID);
duties 2–5 under way.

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
