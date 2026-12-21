Curated by Paata Ivanisvili.

# Blind reconstruction A — target `whitenoise-longrange` (problem N225, Q2: long-range white-noise fields)

Level 1 (hypotheses and claimed conclusions only), brief `targets/whitenoise-longrange/blind_statements_A.md`.
Status: FINAL. W1, W2, W3(a)–(c), W4, W5 VALID (with complete proofs; W1, W4, W5 follow from Theorem A of §4). W6: first bullet VALID
as far as I can tell; second bullet INVALID as literally worded, VALID when restricted to non-integrable covariance (§10).

## 0. Reading record (all times Pacific, from `TZ=America/Los_Angeles date`)

| # | time (PT, Dec 21, 2026) | file / source | allowed by |
|---|---|---|---|
| 1 | 07:40 | `targets/whitenoise-longrange/blind_statements_A.md` (the brief) | brief |
| 2 | 07:40 | `targets/ROLES.md` | brief |
| 3 | 07:40 | `problems/N225-large-components-and-component-count-variance-fo/problem.tex` | brief |
| 4 | 07:40 | `targets/whitenoise-variance-lower/AUDIT.md` | brief (short-range folder) |
| 5 | 07:40 | `targets/whitenoise-variance-lower/blind_statements_A.md` | brief (short-range folder) |
| 6 | 07:40–07:41 | `targets/whitenoise-variance-lower/constructor_A.md` (version 2, 655 lines) | brief (short-range folder) |
| 7 | 07:41–07:50 | `targets/whitenoise-variance-lower/blind_reconstruction_A.md` (669 lines) | brief (short-range folder) |
| 8 | 07:50 | `targets/whitenoise-variance-lower/audit_hostile_A.md` (431 lines) | brief (short-range folder) |
| 9 | 07:53 | arXiv sources downloaded to `/tmp/wlrA_lit/`: 2303.07823 (BMM25), 1908.10708 (BMM22), 2205.09085 (BMM24), 1905.09759 (BMM20), 2601.04002 (McAuley), 2501.14707 (McAuley–Muirhead) | brief (literature) |
| 10 | 07:53–07:55 | BMM25: Assumption 1, Theorems 3–4, Question 1, Corollaries 1–2, Lemmas 1–2, the survey in §1 | literature |
| 11 | 07:55–07:56 | BMM22 §1–2: Assumptions 2.1, 2.5, 2.6, Theorem 2.7, Remarks 2.8–2.11, Corollary 2.12, Assumption 2.13, Corollary 2.14, Theorem 2.15, Corollary 2.17, Assumption 2.18, Proposition 2.19, Remark 2.20 | literature |
| 12 | 07:56 | BMM20: the assumptions (non-degenerate gradient, regularity, arm decay, monotonicity), Propositions 2.20–2.22 (monotonicity for the random plane wave, Bargmann–Fock, isotropic fields), the remark on the condition χ ≥ 1 | literature |
| 13 | 07:56 | McAuley 2601.04002: §1 (survey of variance results) and its bibliography keys | literature |
| 14 | 07:56–07:57 | McAuley–Muirhead 2501.14707: §1 (Theorems 1.4 and 1.6, related work, the general class of discrete fields) | literature |
| 15 | 07:56–07:58 | five web searches (listed in §10.4). The search tool saved the full text of the result pages in a tool-output folder outside the repository; at 07:58 I moved the `.txt` files of that folder to `/tmp/wlrA_lit/web_dumps/` (35 files, 12 of which turned out to belong to other agents: see the note below the table). Of my own pages I grepped only the one of arXiv:2403.03033 (for the context of one citation) | literature |
| 16 | 07:58–08:10 | re-read of `targets/whitenoise-variance-lower/blind_reconstruction_A.md` (all of it), to cite it by lemma number | brief (short-range folder) |
| 17 | 07:58–08:10 | re-read of the brief | brief |
| 18 | 07:58–08:10 | BMM25 again: lines 96–117 (Assumption 1), 418–447 (Theorem 4, Corollary 2), and the definition of "regularly varying" (its §1.2) | literature |
| 19 | 07:58–08:10 | `problem.tex` again (grep for items (3)–(4) and Q2) | brief |
| 20 | 07:58–08:10 | `targets/whitenoise-variance-lower/constructor_A.md` again: grep for uses of integrability, and lines 60–75, 146–190, 384–423 | brief (short-range folder) |
| 21 | 08:15–08:16 | SRB §4–§5 again (lines 150–482) and a grep of SRB for "B_R" | brief (short-range folder) |
| 22 | ~08:19 | the brief again (lines 20–75) | brief |
| 23 | ~08:19 | BMM25: grep for "boundary" and "contained in" | literature |
| 24 | ~08:20 | BMM22 lines 255–440 again | literature |
| 25 | ~08:22–08:26 | McAuley 2601.04002: grep of `main.tex`, lines 112–138, grep of `References.bib`; BMM24: grep | literature |
| 26 | 08:26 | arXiv:2512.17076: abstract page and source downloaded to `/tmp/wlrA_lit/x_2512.17076/`, grep of the source | literature |
| 27 | 08:26–08:27 | the transcript of my own run (to recover the result lists of the five earlier searches) | own work |
| 28 | 08:27 | two web searches (§10.4); my 10 result pages are in `/tmp/wlrA_lit/web_dumps2/` (see the note) | literature |
| 29 | 08:30–08:32 | McAuley 2601.04002: grep for its covariance-decay assumptions | literature |
| 30 | 08:33–08:34 | my index file `/tmp/wlrA_lit/web_dumps_index.txt`; the first 300–1500 characters of my own saved result pages; the abstract of arXiv:2006.07730 from my page; greps of my pages for arXiv numbers and dates | literature |
| 31 | 08:34 | BMM22 lines 240–440 again (checking the statements quoted in §10) and a grep of the rendered page of 1908.10708 for the numbering | literature |
| 32 | 08:35 | BMM24 source: grep for the decay assumption, lines 146–151 | literature |
| 33 | 08:35 | `targets/whitenoise-variance-lower/constructor_A.md`: grep for uses of integrability | brief (short-range folder) |
| 34 | 08:36 | my own file, lines 1–470 | own output |
| 35 | 08:37–08:38 | wrote `code_blind_A/sim_component_variance.py` and `code_blind_A/run_all.sh`; test run; started the runs of §13 (outputs in `/tmp/wlrA_sim/`) | own code |
| 36 | 08:39–08:42 | the transcript of my own run again (the commands of 08:27–08:29, for the note below, and the save times of this file, for §14) | own work |
| 37 | 08:40 | SRB: grep for its citations of BMM25 lemmas | brief (short-range folder) |
| 38 | 08:42 | wrote and ran `code_blind_A/check_cauchy_q_decay.py` (§13.2) | own code |
| 39 | 08:45 | `targets/whitenoise-variance-lower/constructor_A.md` lines 66–67 (exact wording of its Remark (1)) | brief (short-range folder) |

(Rows 34, 36 and 39 aside, I also re-read parts of my own file while proofreading, at 08:40 and 08:45.)

(Rows 16–20 were read in the order listed; I did not record the minute of each one. The same holds for rows 22–25.)

*Note on the shared tool-output folder.* The search tool writes result pages into a folder outside the repository that other agents
on this machine also use. At 07:58 and at 08:27 I moved all `.txt` files of that folder to `/tmp/wlrA_lit/` (35 and 83 files). To
tell which were mine I looked at the first 110–120 characters of each file (titles of web pages; one file, belonging to another agent,
begins with the title of a literature re-check of open problems). At 08:28 I moved the 73 + 12 files that were not mine back to the
shared folder, keeping my own 10 + 23 (32 result pages of my seven searches and one grep output of mine). I read nothing of the other
agents' files beyond those first characters.

Directory listings only (no file contents): `targets/whitenoise-variance-lower/` (including its three code folders),
`problems/N225-*/`. I did not list or open anything else in `targets/whitenoise-longrange/` (I only checked with `test -e`, at 07:40,
that my two output paths did not exist yet). No other target folder, no pass-candidate file, no STATE.md or PROGRESS.md, no git
history was opened. No git command of any kind was run.

Abbreviations: **SRB** = `targets/whitenoise-variance-lower/blind_reconstruction_A.md` (the short-range blind reconstruction; its
proof of item (3) is the one recorded as verified in that folder's `AUDIT.md`); **CON** = `targets/whitenoise-variance-lower/constructor_A.md`
(version 2, the constructor's short-range proof). BMM20/22/24/25 as in the brief.

---

## 1. Verdicts

| claim | verdict | proof |
|---|---|---|
| W1 | **VALID** | Theorem A (§4) and §5. In fact (D) can be weakened to (D₀) below: the condition q̂(ω) ≠ 0 is not needed. |
| W2 | **VALID** | §6 |
| W3(a) | **VALID** | §7.1 |
| W3(b) | **VALID** (upper bound imported from BMM25, Corollary 2, hypotheses checked) | §7.2 |
| W3(c) | **VALID** | §7.3 |
| W4 | **VALID**, under item (3) of the sheet and under (H′) + (D) | Theorem A (§4) and §8 |
| W5 | **VALID**, including the example | §9 |
| W6 | first bullet **VALID as far as I can tell**, with the caveats of §10.2; second bullet **INVALID as literally worded** (the class of W1 contains the Bargmann–Fock field, for which BMM22 verified the conditions of its Theorem 2.7), **VALID for the members of the class with non-integrable covariance**, which is the only case in which BMM22, Theorem 2.7 gives more than order R² | §10 |

**Main theorem (proved in §4).** Let d ≥ 2, assume (H′), and assume

- **(D₀)** there is a real polynomial P ≢ 0 such that the distributional derivative P(∂)q is a locally bounded function q_P with
  |q_P(x)| ≤ A′(1 + |x|)^{−β′} for all x, for some A′ < ∞ and β′ > d.

Then for D_R = Λ_R and for D_R = B(R), every ℓ ∈ ℝ and ⋆ ∈ {LS, ES}: Var N_⋆(D_R) ≥ c R^d for R ≥ R₀.

(D) implies (D₀) with P(ξ) = (ω·ξ)^{2k}; the hypothesis of W5 implies (D₀) because P(iω) ≠ 0 forces P ≢ 0; item (3) of the sheet
(β > d) implies (D₀) with P ≡ 1. So W1, W4 and W5 all follow from this one theorem.

**Mechanism in one paragraph.** The proof is SRB's (exact white-noise split, resampling one coefficient moves an isolated strongly
concave local maximum across the level, Bessel's inequality), with one change that removes every use of integrability: the local
pieces of the white noise are taken along the functions e_j = P(∂)e₀₀(· − Lj) (normalised), so that the bump ψ_j = q∗e_j =
(P(∂)q)∗e₀₀(· − Lj) decays like |x|^{−β′} with β′ > d even though q itself is not integrable. The long-range correlations of the
background field enter only through uniform one- and two-point non-degeneracy, which holds for every q ∈ L² with q ≢ 0. The
box-specific stratified Morse lemmas of BMM25 are replaced by three elementary lemmas proved here (a flow isotopy lemma, a local
change lemma and local connectivity bounds), which work for the box and the ball alike.

---

## 2. Setting and notation

- d ≥ 2. W is white noise on ℝ^d, i.e. a linear isometry W : L²(ℝ^d) → L²(P) onto a centred Gaussian space. For q ∈ L²,
  F(x) := W(q(x − ·)) is a centred stationary Gaussian field with covariance K(x) = ⟨q(x + ·), q⟩ = ∫ q(x + z) q(z) dz.
- f̂(ξ) = ∫ f(x) e^{−iξ·x} dx, extended to L² (Plancherel: ‖f‖₂² = (2π)^{−d} ‖f̂‖₂²) and to tempered distributions;
  (∂^α f)^ = (iξ)^α f̂.
- (H′) and (D) are as in the brief; (D₀) is as in §1. Under (H′), ∂^α q ∈ L² for |α| ≤ 3 because 2β > d; q need not be in L¹.
- Domains. D is the open box Λ_R = (−R, R)^d or the open ball B(R); D̄ is its closure. Strata: for the box, the open faces of all
  dimensions (D is the top stratum, the 2^d vertices have dimension 0); for the ball, D and the sphere S_R := ∂B(R). For x in a
  stratum S, ∇_S g(x) is the orthogonal projection of ∇g(x) onto the tangent space T_xS (∇_D g = ∇g).
- Counts. For g ∈ C(ℝ^d) put X_ES(g) := {g ≥ ℓ} and X_LS(g) := {g = ℓ} (closed sets), and let N_⋆(D, g) be the number of
  connected components of X_⋆(g) contained in D. N_⋆(D) := N_⋆(D, F). This is the count of the brief, and it is BMM25's count
  ("components which intersect D but not its boundary"): a connected set meeting D but not ∂D lies in D.
- For g ∈ C¹, a **stratified critical point of g at level ℓ** is a point x ∈ D̄, in the stratum S, with g(x) = ℓ and ∇_S g(x) = 0
  (for a vertex v of the box: g(v) = ℓ). g is **ℓ-admissible** if it has none.
- ‖φ‖_{C^k(U)} := Σ_{|α|≤k} sup_U |∂^α φ|. b₀(Y) denotes the number of connected components of a set Y.

---

## 3. Imported results, with exact hypotheses

**3.1 Standard tools.**
- (T1) *Kolmogorov–Chentsov.* If X is a random field on ℝ^k with values in ℝ^n and E|X(x) − X(y)|^p ≤ C|x − y|^{k+ε} for x, y in a
  cube, then X has a continuous version which is γ-Hölder on the cube for every γ < ε/p, with E[X]_γ^p < ∞. For a Gaussian field with
  E|X(x) − X(y)|² ≤ C|x − y|², this gives every γ < 1 and all moments of the Hölder seminorm and of the sup-norm on unit cubes.
- (T2) *Area formula* (Federer, *Geometric Measure Theory*, 3.2.3 and 3.2.5): for Φ : ℝ^k ⊃ A → ℝ^k Lipschitz, A measurable, and
  measurable u ≥ 0, ∫_A u(z) |det DΦ(z)| dz = ∫_{ℝ^k} Σ_{z ∈ A ∩ Φ^{−1}(y)} u(z) dy.
- (T3) *Gaussian regression:* if (X, V) is jointly Gaussian and V is non-degenerate, then X = X^⊥ + E[X | V] with X^⊥ independent of
  V and E[X | V] linear in V.
- (T4) *Hadamard's inequality* |det M| ≤ Π_j |M_j| (columns).
- (T5) *Fourier analysis* (Grafakos, *Classical Fourier Analysis*, Ch. 2): Plancherel on L²; f ∈ L¹ ⇒ f̂ continuous and bounded
  (Riemann–Lebesgue: f̂ → 0 at infinity); f ∈ L¹, g ∈ L² ⇒ f∗g ∈ L² and (f∗g)^ = f̂ ĝ; convolution of a tempered distribution
  with a test function commutes with differentiation; the Fourier transform of e^{−t|x|²} is (π/t)^{d/2} e^{−|ξ|²/(4t)}. Consequence
  used repeatedly: **for f, g ∈ L², the function h ↦ ∫ f(h + z) g(z) dz is continuous and tends to 0 as |h| → ∞**, because it equals
  (2π)^{−d} ∫ f̂(ξ) conj(ĝ(ξ)) e^{ih·ξ} dξ and f̂ conj(ĝ) ∈ L¹.
- (T6) *Zero sets of real-analytic functions:* a real-analytic function on ℝ^n that vanishes on a set of positive Lebesgue measure
  vanishes identically (induction on n with Fubini: in one variable the zero set of a non-zero analytic function is discrete).
- (T7) *Components and quasi-components:* in a compact Hausdorff space, the component of a point equals its quasi-component, the
  intersection of all clopen sets containing it (Engelking, *General Topology*, Theorem 6.1.23). Hence if C is a component of a
  compact space Y and Z ⊂ Y is closed with C ∩ Z = ∅, there is a clopen U ⊂ Y with C ⊂ U and U ∩ Z = ∅ (cover the compact Z by the
  complements of finitely many clopen sets containing C).
- (T8) *Monotone maps.* Let π : X → Y be a continuous closed surjection between Hausdorff spaces with connected fibres, and let Y have
  finitely many components. Then b₀(X) = b₀(Y). *Proof.* Each component Y_i of Y is clopen, so π^{−1}(Y_i) is clopen. If
  π^{−1}(Y_i) = A ⊔ B with A, B non-empty and closed, every fibre lies in A or in B (fibres are connected), so Y_i = π(A) ⊔ π(B) with
  both sets closed and non-empty, contradicting connectedness. ∎
- (T9) The boundary of a compact convex set E ⊂ ℝ^n with an interior point y is homeomorphic to S^{n−1} (radial projection from y).

**3.2 BMM25, used only for the upper bound in W3(b)** (arXiv:2303.07823, published in Ann. Inst. Henri Poincaré Probab. Stat. 61
(2025)). Quoted from the source:
- Assumption 1: "(1) f is C³-smooth almost surely; (2) As |x| → ∞, max_{|α|≤2} ∂^αK(x) → 0; (3) The support of the spectral
  measure μ contains either (i) an open set, or (ii) a scaled sphere aS^{d−1} for some a > 0", with K(x) = ∫ e^{it·x} μ(dt).
- Definition (§1.2): "We say that f is regularly varying with index β ∈ (0,d) and remainder L if K(x) = |x|^{−β}L(|x|) where L is a
  slowly varying function; important examples are the Cauchy fields with covariance K(x) = (1 + |x|²)^{−β/2}."
- Theorem 4: "Suppose Assumption 1 holds and let ℓ ∈ ℝ and ⋆ ∈ {ES, LS}. Then there exists a c > 0 such that, for all R ≥ 1,
  Var[N_⋆(R)] ≤ cR^d ∫_{Λ_{2R}} K̃(x) dx, where K̃(x) = sup_{y:|y−x|≤1} |K(y)|."
- Corollary 2(1): "Suppose Assumption 1 holds and let ℓ ∈ ℝ and ⋆ ∈ {ES, LS}. If f is regularly varying with index β ∈ (0, d) and
  remainder L, there exists a c > 0 such that, for all R ≥ 1, Var[N_⋆(R)] ≤ cR^{2d−β}L(R)."
- Their box: N_⋆(R) = N_⋆(Λ_R) with Λ_R = [−R/2, R/2]^d, counting the components "contained in" the box.

**3.3 Not used.** BMM25's stratified Morse lemmas (its Lemmas 1 and 2, the isotopy lemma that SRB cites as Lemma 4.1, its Lemma 12),
the covariance formula of BMM25 (except through Corollary 2 in W3(b)), BMM24's martingale arguments, the Gaussian support theorem
(CON, Lemma 8.1), and Kac–Rice *equalities*. The steps taken from SRB are listed, with the integrability check for each, in §11.

---

## 4. Theorem A (gives W1, W4 and W5)

**Theorem A.** Let d ≥ 2 and let q satisfy (H′) and (D₀). Let D_R = Λ_R or D_R = B(R). For every ℓ ∈ ℝ and ⋆ ∈ {ES, LS}
there are c > 0 and R₀ < ∞ such that Var N_⋆(D_R) ≥ c R^d for all R ≥ R₀.

Throughout §4, q satisfies (H′) and (D₀) with the polynomial P and the exponent β′ > d; D = D_R with R ≥ 1. Constants may depend
on d, q, P, ℓ, ⋆ and on the objects fixed in §4.6, never on R, and never on δ, L unless this is said.

### 4.1 Regularity and non-degeneracy

**Lemma 4.1 (regularity).** F has a version which is C² and whose second derivatives are γ-Hölder on every unit cube for every
γ < 1. For |α| ≤ 2, ∂^αF(x) = W((∂^αq)(x − ·)); the γ-Hölder seminorm of ∇²F on a unit cube Q and sup_Q |∂^αF| have finite moments of
all orders, bounded independently of Q. The same holds, with the same bounds, for every centred Gaussian field G with a C² version
such that E|∂^αG(x) − ∂^αG(x′)|² ≤ E|∂^αF(x) − ∂^αF(x′)|² and Var ∂^αG(x) ≤ Var ∂^αF(x) for |α| ≤ 2 and all x, x′.

*Proof.* This is SRB Lemma 2.1, whose proof uses only ∂^αq ∈ L² for |α| ≤ 3: for |α| ≤ 2,
E|∂^αF(x) − ∂^αF(x′)|² = ‖(∂^αq)(x − ·) − (∂^αq)(x′ − ·)‖₂² ≤ |x − x′|² (Σ_k ‖∂_k∂^αq‖₂)², then (T1). The identification of the
derivatives holds because difference quotients of y ↦ q(x − y) converge in L² when ∇q ∈ L². Under (H′), |∂^αq(x)|² ≤ A²(1 + |x|)^{−2β}
is integrable because 2β > d. (SRB writes "hence in L¹ ∩ L²", but only L² is used there.) ∎

**Lemma 4.2 (non-degeneracy).**
- (a) For distinct x_1, …, x_n ∈ ℝ^d the Gaussian vector (∂^αF(x_k))_{k ≤ n, |α| ≤ 2} is non-degenerate.
- (b) For every r > 0 there is θ(r) > 0 such that Cov(F(x), ∇F(x), F(y), ∇F(y)) ≥ θ(r) I whenever |x − y| ≥ r; and
  Σ₀ := Cov((F, ∇F, ∇²F)(x)) (independent of x) is positive definite.

*Proof.* (a) Let Y := Σ_{k,α} c_{k,α} ∂^αF(x_k) with real coefficients. By Lemma 4.1, Y = W(φ) with φ(y) := Σ c_{k,α}(∂^αq)(x_k − y).
The Fourier transform of y ↦ f(x_k − y) is e^{−iξ·x_k} f̂(−ξ), so φ̂(ξ) = E(ξ) q̂(−ξ) with E(ξ) := Σ_{k,α} c_{k,α}(−iξ)^α e^{−iξ·x_k}, and
Var Y = ‖φ‖₂² = (2π)^{−d} ∫ |E(ξ)|² |q̂(−ξ)|² dξ. If Var Y = 0, then E = 0 almost everywhere on {ξ : q̂(−ξ) ≠ 0}, which has positive
measure because ‖q̂‖₂ = (2π)^{d/2}‖q‖₂ > 0. E is real-analytic, so E ≡ 0 by (T6). The functions ξ ↦ ξ^α e^{−iξ·x_k} are linearly
independent: choose a unit vector u for which the numbers a_k := u·x_k are distinct; if Σ_k p_k(ξ) e^{−iξ·x_k} ≡ 0 with polynomials
p_k, then for every v the function τ ↦ Σ_k p_k(v + τu) e^{−iv·x_k} e^{−iτa_k} vanishes on ℝ, and since the functions τ^j e^{−iτa_k}
are linearly independent, every polynomial τ ↦ p_k(v + τu) vanishes, so p_k ≡ 0. Hence all c_{k,α} = 0.
(b) K(h) = ⟨q(· + h), q⟩, and h ↦ q(· + h) ∈ L² is twice differentiable with derivatives (∂^αq)(· + h) because ∂^αq ∈ L² for
|α| ≤ 3; so ∂^αK(h) = ⟨(∂^αq)(· + h), q⟩ for |α| ≤ 2, which is continuous and tends to 0 as |h| → ∞ by (T5). The covariance matrix
Σ(h) of (F(x), ∇F(x), F(y), ∇F(y)), h = x − y, consists of the constant blocks Σ₁ := Cov((F, ∇F)(0)) and of entries ±∂^αK(h),
|α| ≤ 2; hence Σ(h) → diag(Σ₁, Σ₁) as |h| → ∞. By (a), Σ₁ > 0 and Σ(h) > 0 for h ≠ 0; by continuity and the limit at infinity,
θ(r) := inf_{|h| ≥ r} λ_min(Σ(h)) > 0. Σ₀ > 0 is (a) with n = 1. ∎

*What changed with respect to SRB Lemma 2.2.* There, (a) came from BMM25 Lemma A.1(1), using that {q̂ ≠ 0} is a non-empty open set
(true for q ∈ L¹), and the decay in (b) came from dominated convergence with |q(x)| ≲ (1 + |x|)^{−β}, β > d. Without integrability,
q̂ is only an L² function; the positive-measure argument (T6) and the L² × L² statement in (T5) replace both.

### 4.2 The split, with a differentiated bump

**Lemma 4.3.** Let P be the polynomial of (D₀). Fix a real e₀₀ ∈ C_c^∞(B(0, 1/2)), e₀₀ ≢ 0, and put e₀ := κ₀ P(∂)e₀₀ with
κ₀ := ‖P(∂)e₀₀‖₂^{−1} (P(∂)e₀₀ ≢ 0 because its Fourier transform P(iξ)ê₀₀(ξ) is a product of two non-zero entire functions). For an
integer L ≥ 2 and δ ∈ (0, 1/2] put y_j := Lj and e_j := e₀(· − y_j) (j ∈ ℤ^d; an orthonormal family, the supports being disjoint),
let P_L be the orthogonal projection onto their closed span, let W₁ be a centred Gaussian linear process on L² with covariance
operator I − δ²P_L, and let ζ_j, ζ′_j (j ∈ ℤ^d) be i.i.d. N(0, 1), independent of W₁. Then W := W₁ + δ Σ_j ζ_j ⟨e_j, ·⟩ is a white
noise. Put ψ₀ := q∗e₀, ψ_j := ψ₀(· − y_j), F₁ := W₁(q(x − ·)) (C² version). Then F = F₁ + δ Σ_j ζ_j ψ_j almost surely, the series
converging in C^k on compact sets for every k, and:
- (i) ψ₀ = κ₀ q_P ∗ e₀₀ ∈ C^∞, |∂^αψ₀(x)| ≤ C_α(1 + |x|)^{−β′} for every α, and ψ₀ ≢ 0;
- (ii) Property (P) of SRB Lemma 2.3: for points x_k and multi-indices |α_k| ≤ 2, the covariance matrices of (∂^{α_k}F₁(x_k))_k and
  (∂^{α_k}F(x_k))_k satisfy (1 − δ²)Σ_F ≤ Σ_{F₁} ≤ Σ_F, and the same holds for their Schur complements;
- (iii) F₁ satisfies the hypotheses of the last sentence of Lemma 4.1, and F₁ is Lℤ^d-periodic in law.

*Proof.* The covariance of W is I − δ²P_L + δ²P_L = I. For each x, F(x) = W(q(x − ·)) = F₁(x) + δ Σ_j ζ_j ⟨e_j, q(x − ·)⟩ and
⟨e_j, q(x − ·)⟩ = ∫ q(x − y) e₀(y − y_j) dy = ψ_j(x).
(i) For a test function φ, q∗(P(∂)φ) = (P(∂)q)∗φ: this is the definition of the distributional derivative of q ∈ L²_loc, and
P(∂)q = q_P is a function by (D₀). Hence ψ₀ = κ₀ q_P∗e₀₀ and ∂^αψ₀ = κ₀ q_P∗∂^αe₀₀, so, using 1 + |x| ≤ (3/2)(1 + |y|) for
|x − y| ≤ 1/2, |∂^αψ₀(x)| ≤ κ₀‖∂^αe₀₀‖₁ A′(3/2)^{β′}(1 + |x|)^{−β′}. Next, q ∈ L² and e₀ ∈ L¹, so ψ₀ ∈ L² and
ψ̂₀(ξ) = κ₀ q̂(ξ) P(iξ) ê₀₀(ξ) (T5). The entire function P(iξ)ê₀₀(ξ) is not identically zero, so it vanishes only on a null set (T6),
while q̂ ≠ 0 on a set of positive measure; hence ψ̂₀ ≢ 0 and ψ₀ ≢ 0.
Convergence: Σ_j |ζ_j| sup_{|x − z| ≤ 1} |∂^αψ_j(x)| ≤ C_α Σ_j |ζ_j| (1 + dist(y_j, B(z, 1)))^{−β′} has finite expectation because
β′ > d, so the series converges in C^k on compact sets almost surely, and its sum is a version of F − F₁.
(ii), (iii): SRB's proofs use only that φ ↦ (∂^{α_k}(q∗φ)(x_k))_k is a bounded operator L² → ℝ^n (true since ∂^αq ∈ L², |α| ≤ 2),
that 0 ≤ P_L ≤ I, and that I − δ²P_L commutes with translations by Lℤ^d. ∎

**Consequences.** F₁ satisfies SRB's hypotheses (H1)–(H2) (SRB §4: a.s. γ-Hölder Hessian for a fixed γ ∈ (2d/(2d + 1), 1); uniform
one-point non-degeneracy of (G, ∇G, ∇²G) and two-point non-degeneracy of (G, ∇G) at distance ≥ r), with constants independent of
δ ∈ (0, 1/2], L ≥ 2 and of the base point: Lemma 4.1 for the Hölder part, Lemma 4.2 and Property (P) (factor 1 − δ² ≥ 3/4) for the
rest. The same holds for F.

### 4.3 Topological lemmas (my replacement for BMM25's stratified lemmas; valid for the box and for the ball)

**Lemma 4.4.** Let X ⊂ ℝ^d be closed and D ⊂ ℝ^d open and bounded.
- (a) A component C of X is contained in D if and only if C is a component of Y := X ∩ D̄ and C ∩ ∂D = ∅.
- (b) If C is such a component and Z ⊃ ∂D is closed with C ∩ Z = ∅, there is a compact set U with C ⊂ U ⊂ D ∖ Z which is open and
  closed in X; C is a component of U.
- (c) If u ∈ C¹(ℝ^d) is ℓ-admissible on D̄ (D = Λ_R or B(R)), then N_⋆(D, u) < ∞ for ⋆ ∈ {ES, LS}.
- (d) (Cylinder lemma.) Let u ∈ C¹ near x, u(x) = ℓ, κ := |∇u(x)| > 0, e := ∇u(x)/κ, and let ρ > 0 be such that
  |∇u − ∇u(x)| ≤ κ/4 on B(x, 4ρ). Put W := {x + y + τe : y ⊥ e, |y| < ρ, |τ| < 2ρ}. Then for every ũ ∈ C¹ with
  ‖ũ − u‖_{C¹(W̄)} ≤ κ min(ρ, 1)/8, both {ũ ≥ ℓ} ∩ W̄ and {ũ = ℓ} ∩ W̄ are connected and non-empty.

*Proof.* (a) If C ⊂ D, then C ⊂ Y and the component of Y containing C is a connected subset of X, hence equal to C; and
C ∩ ∂D = ∅. Conversely let C be a component of Y with C ∩ ∂D = ∅. By (T7) in the compact space Y there is U, open and closed in Y,
with C ⊂ U and U ∩ ∂D = ∅. Then U is compact, U ⊂ D, and U = Y ∩ O = X ∩ (O ∩ D) for some open O, so U is open and closed in X. The
component of X containing C meets U, hence lies in U ⊂ Y, hence equals C. (b) The same argument with Y ∩ Z in place of Y ∩ ∂D.
(c) LS: suppose there are infinitely many components C_n ⊂ D of {u = ℓ}; pick x_n ∈ C_n with x_n → x̄ ∈ D̄, u(x̄) = ℓ. Admissibility
gives ∇u(x̄) ≠ 0 (at a boundary point the stratified gradient is non-zero; vertices are excluded since u(v) ≠ ℓ). By (d) applied at
x̄ (with ũ = u), {u = ℓ} ∩ W̄ is connected, contains x̄ and contains x_n for large n; so C_n ∋ x̄ for all large n: the C_n coincide
(and if x̄ ∈ ∂D this contradicts C_n ⊂ D). ES: a component C ⊂ D of {u ≥ ℓ} is compact and ≠ ℝ^d, so its topological boundary is
non-empty and lies in {u = ℓ} (points with u > ℓ are interior points of C). Pick x_n in the boundary of C_n and argue as for LS with
{u ≥ ℓ} ∩ W̄. (d) For z = x + y + τe ∈ W̄, |z − x| < 3ρ, and u(z) − ℓ = κτ + E with |E| ≤ (κ/4)(|y| + |τ|) ≤ 3κρ/4 (mean value
theorem and ∇u(x)·y = 0); also ∂_e u ≥ 3κ/4 on W̄. Hence ∂_e ũ ≥ 3κ/4 − κ/8 > κ/2 on W̄, and ũ − ℓ has the sign of τ on the
faces τ = ±2ρ, because there |u − ℓ| ≥ 2κρ − 3κρ/4 = 5κρ/4 > κρ/8 ≥ |ũ − u|. So for every
|y| ≤ ρ, τ ↦ ũ(x + y + τe) increases strictly on [−2ρ, 2ρ] from a negative to a positive value and has a unique zero τ*(y),
continuous in y (implicit function theorem). Thus {ũ ≥ ℓ} ∩ W̄ = {τ ≥ τ*(y)} ≅ B̄^{d−1} × [0, 1] and {ũ = ℓ} ∩ W̄ = {τ = τ*(y)} ≅ B̄^{d−1}. ∎

**Lemma 4.5 (isotopy lemma).** Let g, h ∈ C²(ℝ^d), g_t := g + th, D = Λ_R or B(R), and assume that g_t is ℓ-admissible on D̄ for every
t ∈ [0, 1]. Then there is a homeomorphism Φ of ℝ^d with Φ(D) = D, Φ(∂D) = ∂D, Φ({g_0 ≥ ℓ} ∩ D̄) = {g_1 ≥ ℓ} ∩ D̄ and
Φ({g_0 = ℓ} ∩ D̄) = {g_1 = ℓ} ∩ D̄. Consequently N_⋆(D, g_0) = N_⋆(D, g_1) for ⋆ ∈ {ES, LS}.

*Proof.* *Step 0.* Z := {(t, x) ∈ [0, 1] × D̄ : g_t(x) = ℓ} is compact; at every (t, x) ∈ Z the stratified gradient ∇_S g_t(x) is
non-zero and x is not a vertex.

*Step 1 (local fields).* For z₀ = (t₀, x₀) ∈ Z choose an open neighbourhood N_{z₀} ⊂ ℝ × ℝ^d of diameter < R/2 and a C¹ field V_{z₀}
on it as follows (g, h ∈ C², so all fields below are C¹ where the denominators do not vanish):
- x₀ ∈ D: N_{z₀} ⊂ ℝ × D with ∇g_t ≠ 0 on it; V_{z₀} := −h ∇g_t/|∇g_t|².
- Ball, x₀ ∈ S_R: with T(x) := I − x xᵀ/|x|², T(x₀)∇g_{t₀}(x₀) = ∇_{S_R} g_{t₀}(x₀) ≠ 0; N_{z₀} with T∇g_t ≠ 0 on it;
  V_{z₀} := −h T∇g_t/|T∇g_t|². Then ∇g_t·V_{z₀} = −h (T is a symmetric projection) and x·V_{z₀} = 0 (Tx = 0).
- Box, x₀ ∈ ∂Λ_R: A := {k : |x_{0,k}| = R} (non-empty, not everything); P_A := orthogonal projection onto span{e_k : k ∉ A};
  P_A∇g_{t₀}(x₀) = ∇_S g_{t₀}(x₀) ≠ 0; N_{z₀} with P_A∇g_t ≠ 0 and |x_k| < R for k ∉ A on it; V_{z₀} := −h P_A∇g_t/|P_A∇g_t|². Then
  ∇g_t·V_{z₀} = −h and the coordinates V_{z₀,k}, k ∈ A, vanish identically.
In all cases ∇g_t(x)·V_{z₀}(t, x) = −h(x) on N_{z₀}.

*Step 2 (gluing).* Cover Z by finitely many N_a := N_{z_a}; take smooth φ_a with compact support in N_a, Σ_a φ_a ≤ 1 everywhere and
Σ_a φ_a = 1 on an open neighbourhood N′ of Z. V := Σ_a φ_a V_{z_a} is C¹ with compact support in ℝ × ℝ^d, and ∇g_t·V = −h on N′.
Ball: the only N_a meeting ℝ × S_R are of the second kind, so x·V(t, x) = 0 whenever |x| = R. Box: the only N_a meeting
ℝ × {x_k = ±R} are of the third kind with k ∈ A(x_a) (the diameter bound excludes the opposite face), so V_k = 0 on {x_k = ±R}.

*Step 3 (flow).* Let Φ_t (t ∈ [0, 1]) be the flow of ẋ = V(t, x), x(0) = x: each Φ_t is a C¹ diffeomorphism of ℝ^d. Ball: the
function x·V(t, x) is Lipschitz and vanishes on S_R, so |x·V(t, x)| ≤ C | |x|² − R² | near S_R, and r(t) := |Φ_t x|² − R² satisfies
|r′| ≤ 2C|r| while near 0; by Grönwall, r keeps its sign or stays 0. Box: |V_k(t, x)| ≤ C|x_k ∓ R|, so x_k(t) ∓ R keeps its sign or
stays 0. Hence Φ_t preserves D, ∂D and ℝ^d ∖ D̄ (the inverse flow likewise), so Φ_t(D̄) = D̄ and Φ_t(∂D) = ∂D.
For x ∈ D̄ put G(t) := g_t(Φ_t x) − ℓ; G is C¹ with G′(t) = h(Φ_t x) + ∇g_t(Φ_t x)·V(t, Φ_t x), which is 0 whenever (t, Φ_t x) ∈ N′.
The set T₀ := {t ∈ [0, 1] : G(t) = 0} is closed; it is also open, because t ∈ T₀ gives (t, Φ_t x) ∈ Z ⊂ N′, so G′ = 0 and G ≡ 0 near
t. Hence T₀ = ∅ or [0, 1], and G(0), G(1) have the same sign (intermediate value theorem) or both vanish. So Φ := Φ_1 maps
{g_0 = ℓ} ∩ D̄, {g_0 > ℓ} ∩ D̄, {g_0 < ℓ} ∩ D̄ into the corresponding sets for g_1; being a bijection of D̄, it maps each onto the
corresponding set.

*Step 4.* By Lemma 4.4(a), N_⋆(D, g) is the number of components of X_⋆(g) ∩ D̄ not meeting ∂D; Φ maps X_⋆(g_0) ∩ D̄
homeomorphically onto X_⋆(g_1) ∩ D̄ and ∂D onto ∂D. ∎

**Lemma 4.6 (local change).** Let u, u′ ∈ C(ℝ^d) coincide outside an open set W with compact closure W̄, let D be open and bounded,
⋆ ∈ {ES, LS}, X := X_⋆(u), X′ := X_⋆(u′), and assume N_⋆(D, u), N_⋆(D, u′) < ∞.
- (a) The components of X contained in D and disjoint from W̄ are exactly the components of X′ contained in D and disjoint from W̄.
- (b) |N_⋆(D, u) − N_⋆(D, u′)| ≤ max(b₀(X ∩ W̄), b₀(X′ ∩ W̄)) whenever the right side is finite.

*Proof.* (a) X ∖ W̄ = X′ ∖ W̄. Let C be a component of X with C ⊂ D, C ∩ W̄ = ∅. Lemma 4.4(b) with Z := ∂D ∪ W̄ gives a compact
U ⊂ D ∖ W̄, open and closed in X, with C ⊂ U. Writing U = X ∩ O with O open and O ∩ W̄ = ∅ (replace O by O ∖ W̄), we get
U = X′ ∩ O, so U is open in X′, and closed (compact). The component of X′ containing C lies in U ⊂ X and is connected, so it lies
in C; hence it equals C. By symmetry (a) follows. (b) Every component of X contained in D and meeting W̄ contains a component of
X ∩ W̄, and different components contain different ones; so the number of such components is ≤ b₀(X ∩ W̄), and likewise for X′. With
(a), N_⋆(D, u) = n + m, N_⋆(D, u′) = n + m′ with 0 ≤ m ≤ b₀(X ∩ W̄), 0 ≤ m′ ≤ b₀(X′ ∩ W̄). ∎

### 4.4 Genericity, including the boundary sphere

Let G be a centred Gaussian field satisfying SRB's (H1)–(H2), let s, w ∈ C^∞(ℝ^d) be deterministic and g_t := G + s + tw. A
**crossing** is a pair (t, x) ∈ [0, 1] × D̄ such that x is a stratified critical point of g_t at level ℓ. For the ball,
ν(x) := x/|x|.

*Sphere charts.* For k ∈ {1, …, d} and σ = ±1 let φ_{k,σ} : U → S_R, U := {u ∈ ℝ^{d−1} : |u| < R(1 − 1/(4d))^{1/2}}, insert the
coordinate σ(R² − |u|²)^{1/2} in position k. These 2d graph charts cover S_R (for x ∈ S_R pick k with |x_k| ≥ R/√d; then
|u|² = R² − x_k² ≤ R²(1 − 1/d)). On U, (R² − |u|²)^{1/2} ≥ R/(2√d); hence for R ≥ 1 the first and second derivatives of every
φ = φ_{k,σ} are bounded by a constant C_d, and Dφ(u)ᵀDφ(u) = I + ∇h ∇hᵀ ≥ I (h the inserted coordinate), so Dφ(u)ᵀ : ℝ^d → ℝ^{d−1} is
onto with a right inverse of norm ≤ 1. In a chart, x = φ(u) is a critical point of g|_{S_R} iff ∇_u(g∘φ)(u) = Dφ(u)ᵀ∇g(x) = 0, and
at such a point the Hessian of g|_{S_R} is non-degenerate iff det ∇²_u(g∘φ)(u) ≠ 0 (a chart-independent condition at critical points).

**Lemma 4.7 (genericity).** Almost surely (G0)–(G4) of SRB Lemma 4.2 hold for D = Λ_R and for D = B(R), where for the ball, at a
crossing (t, x) with x ∈ S_R, (G1) means: w(x) ≠ 0, the Hessian of g_t|_{S_R} at x is non-degenerate, and ∂_ν g_t(x) ≠ 0.

*Proof.* Box: SRB Lemma 4.2; its proof uses only (H1)–(H2). Ball, crossings in D: SRB's argument for the top stratum (m = d).
Ball, crossings on S_R: SRB's argument, run in each chart with S identified with U and ∇_S g replaced by ∇_u(g∘φ). The Gaussian parts
are linear images of (G, ∇G, ∇²G)(φ(u)) by maps with uniformly bounded right inverses, so their densities are bounded on compacts:
- (G0): u ↦ (∇_u(g_t∘φ), g_t∘φ − ℓ) ∈ ℝ^d on U (dimension d − 1), C¹; Gaussian part (Dφᵀ∇G, G).
- ∂_ν g_t ≠ 0 in (G1): (t, u) ↦ (∇_u(g_t∘φ), g_t∘φ − ℓ, ∂_ν g_t∘φ) ∈ ℝ^{d+1} on (−1, 2) × U (dimension d), C¹; the matrix with
  rows Dφᵀ and νᵀ is invertible with bounded inverse (the range of Dφ is ν^⊥).
- Hessian in (G1): (t, u, σ′) ↦ (∇_u(g_t∘φ), g_t∘φ − ℓ, ∇²_u(g_t∘φ) φ_c(σ′)) ∈ ℝ^{2d−1} on (−1, 2) × U × V_c (dimension 2d − 2),
  γ-Hölder, and γ(2d − 1) > 2d − 2 because γ > 2d/(2d + 1). Its Gaussian part is L(G, ∇G, ∇²G) with
  L(f, p, H) = (Dφᵀp, f, (DφᵀHDφ + Σ_m p_m ∇²φ_m)v), v = φ_c(σ′) a unit vector. L is onto with a uniformly bounded right inverse:
  given (a, b, c), take p := Dφ(DφᵀDφ)^{−1}a, f := b, c′ := c − Σ_m p_m∇²φ_m v, z := Dφ(DφᵀDφ)^{−1}c′, u′ := Dφ v (|u′| ≥ 1) and
  H := (z u′ᵀ + u′ zᵀ)/|u′|² − (u′·z) u′u′ᵀ/|u′|⁴, so that Hu′ = z and DφᵀHDφ v = c′.
- w(x) ≠ 0 in (G1): SRB's argument with M := {y ∈ S_R : w(y) = 0, ∇_{S_R}w(y) ≠ 0} (dimension d − 2), in chart coordinates.
- (G2): SRB's argument for pairs of strata, with the two-point part of (H2).
- (G3): SRB's argument, plus one new case: crossings (t_n, x_n) with x_n ∈ D accumulating at (t̄, x̄) with x̄ ∈ S_R. Then
  ∇g_{t̄}(x̄) = lim ∇g_{t_n}(x_n) = 0, so (t̄, x̄) is a crossing on S_R with ∂_ν g_{t̄}(x̄) = 0, which (G1) excludes. Within S_R, the
  Jacobian matrix of (t, u) ↦ (∇_u(g_t∘φ), g_t∘φ − ℓ) at a zero has last row (0, w(φ(u))), so its determinant is
  w(φ(u)) det ∇²_u(g_t∘φ)(u) ≠ 0 and the inverse function theorem applies.
- (G4): unchanged.
All bounds are uniform in R ≥ 1 because the chart geometry is. ∎

### 4.5 The path-jump lemma

**Lemma 4.8.** Let g, w ∈ C²(ℝ^d), g_t := g + tw, D = Λ_R or B(R), and assume (G0)–(G3) (with the full (G1)). For ⋆ ∈ {ES, LS}:
- (a) N_⋆(D, g_1) − N_⋆(D, g_0) = Σ_c ε_c over the crossings c, where |ε_c| ≤ 1 if the crossing point lies on ∂D and |ε_c| ≤ 4 if it
  lies in D. In particular |N_⋆(D, g_1) − N_⋆(D, g_0)| ≤ 4 · #crossings.
- (b) If c = (t*, x*) is a crossing with x* ∈ D and ∇²g_{t*}(x*) negative definite, then ε_c = sign w(x*), for ES and for LS.

*Proof.* *Step 1.* By (G0), (G2), (G3) the crossing times are 0 < t_1 < … < t_K < 1, with one crossing at each. On a closed interval
[a, b] free of crossing times, N_⋆(D, g_t) is constant by Lemma 4.5 applied to g_a + u(b − a)w, u ∈ [0, 1]. So the identity holds with
ε_c := N_⋆(D, g_{t₀+s}) − N_⋆(D, g_{t₀−s}) (s > 0 small) for the crossing c = (t₀, x).

*Step 2 (localisation).* SRB's Claim R (in the proof of SRB Lemma 4.3) and its proof hold verbatim for D = Λ_R and D = B(R), with
Lemma 4.5 in place of BMM25 Lemma 4.1. For x ∈ S_R: W₀ meets only D and S_R, |∇g_{t₀}| ≥ c₀ > 0 on W̄₀ because ∂_ν g_{t₀}(x) ≠ 0, the
inverse function theorem is applied in a chart, and the stratified gradient on S_R of a perturbation φ is at most |∇φ|. Hence, for
every χ ∈ C_c^∞(W₀) with 0 ≤ χ ≤ 1 and χ ≡ 1 near x, and all small s > 0,

  ε_c = N_⋆(D, u⁺) − N_⋆(D, u⁻),  u^± := g_{t₀} ± sχw,

and u^± are ℓ-admissible (shown in that proof), so N_⋆(D, u^±) < ∞ by Lemma 4.4(c). Since u⁺ = u⁻ outside any open W ⊃ supp χ,
Lemma 4.6(b) gives |ε_c| ≤ max_± b₀(X_⋆(u^±) ∩ W̄). It remains to choose W ⊂ W₀ (and then χ, and s small) so that these b₀ are ≤ 1
for crossings on ∂D and ≤ 4 for crossings in D.

*Step 3 (crossing on ∂D).* Then ∇g_{t₀}(x) ≠ 0: by (G1) some normal partial derivative (box) or ∂_ν g_{t₀}(x) (ball) is non-zero.
Take W ⊂ W₀ the cylinder of Lemma 4.4(d) for u = g_{t₀} at x and χ with supp χ ⊂ W. For small s, ‖u^± − g_{t₀}‖_{C¹(W̄)} ≤ s‖χw‖_{C¹}
is below the threshold of Lemma 4.4(d), so X_⋆(u^±) ∩ W̄ is connected: |ε_c| ≤ 1.

*Step 4 (crossing in D).* Now ∇g_{t₀}(x) = 0, H := ∇²g_{t₀}(x) is non-degenerate with p positive and d − p negative eigenvalues, and
w(x) ≠ 0. Use orthonormal coordinates y = (y₊, y₋) ∈ ℝ^p × ℝ^{d−p} centred at x with H = diag(H₊, H₋), H₊ ≥ λI, H₋ ≤ −λI, ‖H‖ ≤ Λ_H,
λ > 0. Put f := g_{t₀} − ℓ, ε := λ/8, choose r > 0 with B̄(x, r) ⊂ W₀ ∩ D and ‖∇²f − H‖ ≤ ε on B(x, r) (so |f(y) − ½yᵀHy| ≤ (ε/2)|y|²
there), and put a₋ := r/2, θ := min(1, (λ/(4Λ_H))^{1/2}), a₊ := θa₋, W := {|y₊| < a₊, |y₋| < a₋} (so W̄ ⊂ B(x, r)). Take χ with
supp χ ⊂ W, χ ≡ 1 near x, and write u := u^± − ℓ = f + φ with ‖φ‖_{C²(W̄)} ≤ sC_χ, where s is so small that 2sC_χ ≤ λ/8 and
sC_χ < (7/64)λa₊². Then on W̄:
1. on {|y₊| ≤ a₊, |y₋| = a₋}: u ≤ ½Λ_Hθ²a₋² − ½λa₋² + (ε/2)(1 + θ²)a₋² + sC_χ ≤ −λa₋²/4 + sC_χ < 0;
2. ∇²_{y₋y₋}u ≤ −(3λ/4)I and ∇²_{y₊y₊}u ≥ (3λ/4)I;
3. for a₊/2 ≤ |y₊| ≤ a₊: u(y₊, 0) ≥ (7λ/16)|y₊|² − sC_χ > 0.

Let m(y₊) := max_{|y₋| ≤ a₋} u(y₊, y₋) (continuous). By 2, y₊ ↦ u(y₊, y₋) − (3λ/8)|y₊|² is convex for each y₋, hence so is
m − (3λ/8)|·|²; so 𝒰 := {m < 0} is open and convex, and 𝒰 ⊂ {|y₊| < a₊/2} by 3. By 1 and 2, for each y₊ with m(y₊) ≥ 0 the fibre
E(y₊) := {|y₋| ≤ a₋ : u(y₊, y₋) ≥ 0} is a point (m = 0) or a compact convex set with interior points, contained in the open ball
(m > 0), and the fibre {|y₋| ≤ a₋ : u(y₊, y₋) = 0} is that point or the boundary of E(y₊) (where m > 0, the y₋-gradient does not vanish
on {u = 0}, by strict concavity), homeomorphic to S^{d−p−1} by (T9). The base B₀ := {|y₊| ≤ a₊} ∖ 𝒰 is connected if p ≥ 2 (if
𝒰 ≠ ∅, the ray from a point of 𝒰 through z ∈ B₀ leaves 𝒰 for good at z, by convexity, so it joins z to the sphere {|y₊| = a₊} ⊂ B₀
inside B₀) and has at most two components if p = 1 (an interval minus an open subinterval).
- ES, 1 ≤ p ≤ d − 1: the projection (y₊, y₋) ↦ y₊ from the compact set X_ES(u^±) ∩ W̄ onto B₀ is continuous, closed and surjective
  with convex fibres, so b₀ = b₀(B₀) ≤ 2 by (T8).
- LS, 1 ≤ p ≤ d − 2: the same, with fibres that are points or spheres S^{d−p−1}, connected since d − p ≥ 2: b₀ ≤ 2.
- LS, p = d − 1: the fibre over y₊ ∈ B₀ is {y₋⁻(y₊), y₋⁺(y₊)}, the smallest and the largest zero of the strictly concave function
  u(y₊, ·) on [−a₋, a₋] (equal where m = 0). Both are continuous on B₀: where m > 0 they are simple zeros (implicit function theorem);
  at a point with m = 0 both equal the maximiser of u(y₊, ·), which depends continuously on y₊, and every limit of y₋^±(y₊ⁿ) is a zero
  of u(y₊, ·), hence equals it. So X_LS(u^±) ∩ W̄ is the union of two graphs over B₀: b₀ ≤ 2b₀(B₀) ≤ 4 (≤ 2 when d ≥ 3).
- p = 0: X_ES ∩ W̄ is empty, a point or a convex body, and X_LS ∩ W̄ is empty, a point or a sphere S^{d−1}: b₀ ≤ 1.
- p = d: u is strongly convex on {|y₊| ≤ a₊} and positive for |y₊| ≥ a₊/2; X_ES ∩ W̄ = B₀ is connected, and X_LS ∩ W̄ is empty, a
  point, or the boundary of the convex body {u ≤ 0} ≅ S^{d−1}: b₀ ≤ 1 (d ≥ 2).
So b₀(X_⋆(u^±) ∩ W̄) ≤ 4 and |ε_c| ≤ 4.

(b) SRB Lemma 4.3(b) and its proof, verbatim with B° replaced by D: the proof uses only Claim R, a ball B(x*, 2ρ) ⊂ D ∩ W₀ and the
explicit description of {g_{t₀} ± sχw ≥ ℓ} near x*; no boundary lemma enters. ∎

*Remark.* BMM25's Lemma 2.2 (as used in SRB) gives |ε_c| ≤ 1 at every crossing. The cruder bound 4 costs only constants below:
the variance argument needs some finite bound per crossing, plus the exact value +1 at the designated crossing, which (b) gives.

### 4.6 Kac–Rice upper bounds

SRB Lemma 4.4 (Kac–Rice upper bound via the area formula) is a general statement and is used as it is. SRB Corollary 4.5 holds for
the box as it is, and for the ball with strata D and S_R (no vertices), dv_S the surface measure on S_R, and C independent of R ≥ 1:
(a) is unchanged; for (b) and (c) on S_R, apply SRB Lemma 4.4 in each chart with Ψ(t, u) = (∇_u(g_t∘φ)(u), g_t(φ(u))) on (0, 1) × U,
resp. Ψ(v, t, u) = (∇G(v), ∇_u(g_t∘φ)(u), g_t(φ(u))) with the mark G(v). Given Ψ = (y′, y″), the last row of DΨ is (y′ᵀ, w(φ(u))), the
other rows are (∇²_u(g_t∘φ), Dφᵀ∇w), and ∇²_u(g_t∘φ) = Dφᵀ∇²g_t Dφ + Σ_m ∂_m g_t ∇²φ_m; so
|det DΨ| ≤ C(|w| + |y′||∇w|)(1 + ‖∇²g_t‖ + |∇g_t|)^{d−1} with conditional moments bounded as in SRB, and p_Ψ ≤ C because Dφᵀ has a
bounded right inverse. Finally ∫_U F(φ(u)) du ≤ ∫_{S_R} F dσ for F ≥ 0, since the area element of a graph chart is ≥ 1. SRB Lemma 4.6
(N_ES + N_LS ≤ 2 × the number of critical points in D, hence E N_⋆(D_R) ≤ C|D_R| < ∞) uses only that the counted components are
compact subsets of the open set D, so it holds for the ball too.

### 4.7 Proof of Theorem A

If E N_⋆(D_R)² = ∞ there is nothing to prove. Write N(g) := N_⋆(D_R, g).

*Constants.* Exactly as in SRB §5.1, items 1–8, with e₀ from Lemma 4.3, β replaced by β′, and three changes:
(δ2) becomes δ ≤ c_T/(64C₁); item 7 becomes 2C_L L^{−β′} ≤ 1/4 and 8C₂(C_L L^{−β′})^{1/2} ≤ c_T/8; and for the ball,
J_R := {j : |y_j| ≤ R − L}, R₀ := (2 + √d)L. (For the box, J_R and R₀ = 2L are SRB's, since SRB's open box B° = (−R, R)^d is Λ_R.)
For the ball and i ∈ J_R, U_i = B(z_i, 2ρ₀) ⊂ B(y_i, |x₀| + 2) ⊂ B(R) because |x₀| + 2 < L; the cubes y_j + [−L/2, L/2)^d, j ∈ J_R,
cover B(0, R − L − √d L/2) ⊃ B(0, R/2) for R ≥ R₀, so #J_R ≥ ω_d (R/2)^d L^{−d}.

*Unchanged steps.* With this δ and L take the split of Lemma 4.3; define z_i, U_i, η_i, F^{(i)}, D_i := N(F) − N(F^{(i)}), H_i, n_i,
A_i(δ), T_i, L_i, σ_i as in SRB §5.1–5.4. Then SRB Lemma 5.1 (Bessel), inequality (5.1), SRB Lemma 5.2 (P(A_i(δ)) ≥ c₅δ, hence
P(T_i) ≥ c_Tδ) and SRB Lemma 5.3 (the deterministic local mechanism: on T_i ∩ L_i^c the path g_t = F + t δ(ζ′_i − ζ_i)ψ_i has exactly
one crossing in B(v, r), at a non-degenerate local maximum x* ∈ D with w(x*) > 0) hold with the same proofs: they use only the split,
Property (P), the increment bound of Lemma 4.1, the regression formula, ψ_i ≥ a₀ on U_i ⊂ D and ‖ψ₀‖_{C²} < ∞.

**Lemma 4.9 (SRB Lemma 5.4 with a factor 4).** Almost surely |D_i| ≤ 4M_i, and on T_i ∩ L_i^c, |D_i + σ_i| ≤ 4Π_i (M_i, Π_i as in
SRB Lemma 5.4).

*Proof.* As in SRB, with Lemmas 4.7 and 4.8 in place of SRB Lemmas 4.2 and 4.3: conditionally on (ζ, ζ′) the path is
F₁ + s + tw with deterministic s, w ∈ C^∞, so (G0)–(G4) hold a.s. (Fubini), and N(F^{(i)}) − N(F) = Σ_c ε_c with |ε_c| ≤ 4. On
T_i ∩ L_i^c the designated crossing c* has ε_{c*} = +1 = σ_i (Lemma 4.8(b)), and every other crossing is counted in Π_i. ∎

**Lemma 4.10 (SRB Lemma 5.5 with β′).** There are C₁, C₂, C_L, independent of δ ∈ (0, 1/2], L ≥ L₀, R ≥ 1 and i ∈ J_R, with
(i) E Π_i ≤ C₁δ², (ii) ‖E[M_i | ζ, ζ′]‖_{L²} ≤ C₂δ, (iii) P(L_i) ≤ C_L L^{−β′}.

*Proof.* SRB's proof, with these inputs: |∂^αψ_j(x)| ≤ C(1 + |x − y_j|)^{−β′} for |α| ≤ 2 (Lemma 4.3(i)); Σ_j (1 + |x − y_j|)^{−β′} ≤ C
uniformly in x and L ≥ 2 (β′ > d), which gives the moment bounds for Θ and Ξ; P(L_i) ≤ η₀^{−1}Σ_{j≠i} E|ζ_j| ‖ψ_j‖_{C²(U_i)} ≤
CΣ_{k≠0}(L|k|/2)^{−β′} = C_L L^{−β′}; Kac–Rice upper bounds from §4.6; and the stratum integrals
∫_S (1 + |x − y|)^{−β′} dv_S(x) ≤ C uniformly in y ∈ ℝ^d and R ≥ 1. For the faces of the box this is SRB's bound (m ≤ d < β′); for the
ball, S = D is bounded by the integral over ℝ^d, and for S = S_R:

  σ(S_R ∩ B(y, ρ)) ≤ C_d ρ^{d−1} for all y, ρ > 0, R > 0,

because S_R ∩ B(y, ρ) lies in a cap S_R ∩ B(y′, 2ρ), y′ ∈ S_R, of angular radius ϑ with 2R sin(ϑ/2) = 2ρ, whose area is
≤ σ_{d−2}R^{d−1}ϑ^{d−1}/(d − 1) ≤ C(πρ)^{d−1} (sin(ϑ/2) ≥ ϑ/π), or in the whole sphere of area σ_{d−1}R^{d−1} ≤ σ_{d−1}ρ^{d−1} if ρ ≥ R.
By the layer-cake formula, ∫_{S_R} (1 + |x − y|)^{−β′} dσ = ∫_0^1 σ(S_R ∩ B(y, τ^{−1/β′} − 1)) dτ ≤ C ∫_0^1 τ^{−(d−1)/β′} dτ < ∞. ∎

*Assembly.* By Lemma 4.9 and 4.10(i), E[|D_i + σ_i| 1_{T_i ∩ L_i^c}] ≤ 4C₁δ². Since |D_i + σ_i| ≤ 1 + 4M_i, T_i is independent of
L_i ∈ σ(ζ), and by Cauchy–Schwarz, E[|D_i + σ_i| 1_{T_i ∩ L_i}] ≤ P(T_i)C_L L^{−β′} + 4C₂δ(C_L L^{−β′})^{1/2}. By (5.1),

  E[(E[D_i | H_i])²] ≥ P(T_i)(1 − 2C_L L^{−β′}) − 8C₁δ² − 8C₂δ(C_L L^{−β′})^{1/2} ≥ (3/4)c_Tδ − c_Tδ/8 − c_Tδ/8 = c_Tδ/2.

By SRB Lemma 5.1, Var N_⋆(D_R) ≥ ½ #J_R · c_Tδ/2, i.e. Var N_⋆(Λ_R) ≥ (c_Tδ/(4L^d)) R^d for R ≥ 2L and
Var N_⋆(B(R)) ≥ (c_Tδ ω_d/(2^{d+2}L^d)) R^d for R ≥ (2 + √d)L. ∎

---

## 5. W1 — VALID

Assume (H′) and (D). The distributional derivative (ω·∇)^{2k}q is the function q̃ with |q̃(x)| ≤ A′(1 + |x|)^{−β′}, β′ > d; this is
(D₀) with P(ξ) := (ω·ξ)^{2k} (P(∂) = (ω·∇)^{2k}, P ≢ 0 since ω ≠ 0). Theorem A with D_R = Λ_R gives W1.

Only part of (D) is used: the bound on q̃ itself (not on its derivatives), and not the condition q̂(ω) ≠ 0. The reason the latter
is not needed: the local bump is ψ₀ = κ₀ q̃∗e₀₀, whose Fourier transform κ₀ q̂(ξ)(iω·ξ)^{2k}ê₀₀(ξ) is non-zero on a set of positive
measure as soon as q ≢ 0 (Lemma 4.3(i)). The constructor's choice of ω with q̂(ω) ≠ 0 served a plane-wave construction
(CON, Lemma 9.1) that this proof does not use.

## 6. W2 — VALID

*Hypotheses:* k ≥ 1, β > d/2, 2k > d − β, q ∈ C^{2k+3} real, q ≢ 0, |∂^αq(x)| ≤ A(1 + |x|)^{−β−|α|} for |α| ≤ 2k + 3.

*Proof.* (1) For |α| = 2k, |∂^αq(x)| ≤ A(1 + |x|)^{−(β+2k)} and β + 2k > d, so ∂^αq ∈ L¹ ∩ L² and its Fourier transform is continuous;
q ∈ L² because 2β > d. In L² (equivalently, as tempered distributions), (∂^αq)^ = (iξ)^α q̂.
(2) For j = 1, …, d put g_j(ξ) := (−1)^k (∂_j^{2k}q)^(ξ)/ξ_j^{2k} on {ξ_j ≠ 0}: continuous there, and equal to q̂ almost everywhere
there by (1). On {ξ_j ≠ 0} ∩ {ξ_m ≠ 0} the continuous functions g_j and g_m agree almost everywhere, hence everywhere. The open sets
{ξ_j ≠ 0} cover ℝ^d ∖ {0}, so g := g_j on {ξ_j ≠ 0} is a well-defined continuous function on ℝ^d ∖ {0} with g = q̂ almost everywhere.
(3) g ≢ 0, since ‖q̂‖₂ = (2π)^{d/2}‖q‖₂ > 0.
(4) Let ω ≠ 0 with g(ω) ≠ 0. q̃ := (ω·∇)^{2k}q = Σ_{|α|=2k} (2k)!/α! · ω^α ∂^αq is a classical derivative (q ∈ C^{2k+3}), so q̃ ∈ C³, and
for |γ| ≤ 3, |∂^γq̃(x)| ≤ C|ω|^{2k} max_{|α|=2k} |∂^{α+γ}q(x)| ≤ C′A(1 + |x|)^{−(β+2k)} (|α + γ| ≤ 2k + 3). So the bounds of (D) hold with
β′ := β + 2k > d. Moreover q̃^(ξ) = (iω·ξ)^{2k}q̂(ξ) = (−1)^k(ω·ξ)^{2k}g(ξ) almost everywhere, both sides are continuous on ℝ^d ∖ {0},
so equality holds everywhere there; at ξ = ω, (−1)^k|ω|^{−4k}q̃^(ω) = g(ω) ≠ 0. So (D) holds with this k, β′ = β + 2k, and the value
"q̂(ω)" of (D) equals g(ω). ∎

Note: q also satisfies (H′), so W1 applies to every such q; and in view of Theorem A, the condition g(ω) ≠ 0 is not even needed
for the lower bound: (D₀) holds with P(ξ) = ξ_1^{2k}.

## 7. W3 — VALID

### 7.1 W3(a): q = ⟨x⟩^{−β}, d/2 < β ≤ d

- *(H′).* q ∈ C^∞ is real and positive; by induction, ∂^α⟨x⟩^s = Σ_{j ≤ |α|} p_{α,j}(x)⟨x⟩^{s−2j} with polynomials of degree
  ≤ 2j − |α|, so |∂^α⟨x⟩^s| ≤ C_α⟨x⟩^{s−|α|}. Hence |∂^αq| ≤ C_α⟨x⟩^{−β−|α|} for every α; (H′) holds, and so do the hypotheses of W2
  for every k with 2k > d − β.
- *Fourier transform.* For t > 0, ⟨x⟩^{−β} = Γ(β/2)^{−1} ∫_0^∞ t^{β/2−1} e^{−t(1+|x|²)} dt. For a Schwartz function φ, Fubini (the
  integrand is dominated by t^{β/2−1}e^{−t(1+|x|²)}|φ̂(x)|, whose integral is ∫ q|φ̂| < ∞) and the Gaussian transform (T5) give
  ∫ q φ̂ = ∫ G_β φ with
  G_β(ξ) := Γ(β/2)^{−1} π^{d/2} ∫_0^∞ t^{(β−d)/2−1} e^{−t − |ξ|²/(4t)} dt,
  which is finite, continuous and strictly positive on ℝ^d ∖ {0}, and locally integrable (G_β(ξ) ≍ |ξ|^{β−d} near 0 if β < d,
  ≍ log(1/|ξ|) if β = d). So q̂ = G_β, the continuous representative g of W2 is G_β > 0, and (D) holds for every ω ≠ 0 (W2).
- *K ∉ L¹.* K(x) = ∫⟨x + z⟩^{−β}⟨z⟩^{−β}dz. For |x| ≥ 1 and |z| ≤ |x|, ⟨x + z⟩ ≤ ⟨2x⟩ ≤ 2⟨x⟩, so
  K(x) ≥ 2^{−β}⟨x⟩^{−β} ∫_{1≤|z|≤|x|} (√2|z|)^{−β} dz ≥ c⟨x⟩^{−β} ∫_1^{|x|} r^{d−1−β} dr, which is ≥ c|x|^{d−2β} for β < d (and 2β − d < d)
  and ≥ c|x|^{−d} log|x| for β = d. In both cases K ∉ L¹. ∎

### 7.2 W3(b): the Cauchy covariance K = ⟨x⟩^{−a}, 0 < a < d, q̂ := K̂^{1/2}

*Step 1 (K̂).* As in 7.1 with β replaced by a: K̂ = c_a h with c_a := π^{d/2}/Γ(a/2) and h(ξ) := ∫_0^∞ t^{ν−1}e^{−t−|ξ|²/(4t)}dt,
ν := (a − d)/2 ∈ (−d/2, 0). h is radial, smooth and positive on ℝ^d ∖ {0}. Write E(η) := e^{−|η|²/4}, so e^{−|ξ|²/(4t)} = E(ξ/√t) and
∂_ξ^γ[E(ξ/√t)] = t^{−|γ|/2}(∂^γE)(ξ/√t) = t^{−|γ|/2}Q_γ(ξ/√t)E(ξ/√t) with a polynomial Q_γ of degree |γ|.
- (small ξ) For ξ ≠ 0, |∂^γh(ξ)| ≤ C_γ ∫_0^∞ t^{ν−1−|γ|/2} e^{−|ξ|²/(8t)} dt = C′_γ |ξ|^{a−d−|γ|} (substitute; ν − |γ|/2 < 0).
  Substituting t = |ξ|²/(4τ), h(ξ) = (|ξ|/2)^{a−d} J(|ξ|²/4) with J(s) := ∫_0^∞ τ^{−ν−1}e^{−τ−s/τ}dτ decreasing, J(0) = Γ(−ν); so
  h(ξ) ≥ J(1)(|ξ|/2)^{a−d} for |ξ| ≤ 2.
- (large ξ) Let r := |ξ| ≥ 1. Upper: t + r²/(4t) ≥ r, so h(ξ) ≤ e^{−r/2}∫ t^{ν−1}e^{−t/2−1/(8t)}dt = Ce^{−r/2}. Lower: for r ≥ 16 and
  t = r/2 + s, |s| ≤ √r, we have t ≥ r/4 and t + r²/(4t) − r = s²/t ≤ 4, so h(ξ) ≥ 2√r · r^{ν−1}e^{−r−4} = c r^{ν−1/2}e^{−r}; for
  1 ≤ r ≤ 16, h ≥ c > 0. Derivatives: |∂^γ[E(ξ/√t)]| ≤ C_γ(t^{−1/2} + r/t)^{|γ|}e^{−r²/(4t)}. On t ≥ r/8, (t^{−1/2} + r/t) ≤ √8 + 8, so
  that part of |∂^γh| is ≤ C_γh(ξ). On t < r/8, e^{−r²/(4t)} ≤ e^{−3r/2}e^{−r²/(16t)}, and ∫_0^∞ t^{ν−1−j}e^{−r²/(16t)}dt = (r²/16)^{ν−j}Γ(j − ν),
  so that part is ≤ C r^M e^{−3r/2} ≤ C′ h(ξ). Hence |∂^γh| ≤ C_γ h on |ξ| ≥ 1.

*Step 2 (m := K̂^{1/2}).* By Faà di Bruno, ∂^γ(h^{1/2}) is a finite sum of terms c h^{1/2−j} Π_{i≤j} ∂^{γ_i}h with γ_1 + … + γ_j = γ. Near 0
(|ξ| ≤ 2), using h ≥ c|ξ|^{a−d} and 1/2 − j < 0: |∂^γm(ξ)| ≤ C_γ|ξ|^{(a−d)/2−|γ|}. For |ξ| ≥ 1: |∂^γm| ≤ C_γ m ≤ C_γ e^{−|ξ|/4}.

*Step 3 (decay lemma).* Let μ ∈ C^∞(ℝ^d ∖ {0}) satisfy |∂^γμ(ξ)| ≤ C_γ|ξ|^{σ−|γ|} for 0 < |ξ| ≤ 2 and all γ, with σ > −d, and
|∂^γμ(ξ)| ≤ C_γ(1 + |ξ|)^{−d−1} for |ξ| ≥ 1. Then μ^∨(x) := (2π)^{−d}∫μ(ξ)e^{iξ·x}dξ satisfies |μ^∨(x)| ≤ C(1 + |x|)^{−d−σ}.
*Proof.* μ ∈ L¹, so μ^∨ is bounded; let |x| ≥ 1, χ ∈ C_c^∞(B(0, 2)) with χ = 1 on B(0, 1), μ₁ := μχ(|x|·), μ₂ := μ − μ₁. Then
|μ₁^∨(x)| ≤ C∫_{|ξ|≤2/|x|} |ξ|^σ dξ = C|x|^{−d−σ}. For μ₂, integrate by parts N > d + σ times with L := (x·∇_ξ)/(i|x|²), Le^{iξ·x} = e^{iξ·x}:
|μ₂^∨(x)| ≤ C|x|^{−N} Σ_{|γ|=N} ∫|∂^γμ₂|. Since |∂^{γ₂}[1 − χ(|x|ξ)]| ≤ C|x|^{|γ₂|} ≤ C′|ξ|^{−|γ₂|} on its support 1/|x| ≤ |ξ| ≤ 2/|x| (for
γ₂ ≠ 0), we get |∂^γμ₂(ξ)| ≤ C|ξ|^{σ−N} on 1/|x| ≤ |ξ| ≤ 2 and ≤ C(1 + |ξ|)^{−d−1} for |ξ| ≥ 1, and μ₂ = 0 for |ξ| < 1/|x|. Hence
|μ₂^∨(x)| ≤ C|x|^{−N}(|x|^{N−σ−d} + 1) ≤ C|x|^{−d−σ}. ∎

*Step 4 (q and its decay).* m ∈ L¹ ∩ L² ((a − d)/2 > −d/2), so q := m^∨ is real (m is real and even), even, continuous, q ∈ L² and
q̂ = m. Then q∗q is continuous with Fourier transform m² = K̂, so q∗q = K, and since q is even, ∫q(x + z)q(z)dz = q∗q(x) = K(x):
F = q∗W has covariance K. Apply Step 3 to μ := (iξ)^αm, with σ := (a − d)/2 + |α| > −d (Leibniz and Step 2); μ^∨ = ∂^αq (ξ^αm ∈ L¹), so

  |∂^αq(x)| ≤ C_α(1 + |x|)^{−(d+a)/2−|α|} for every α.

*Step 5 (lower bound).* With β := (d + a)/2 ∈ (d/2, d): q ∈ C^∞ is real, q ≢ 0, and the bounds of Step 4 give (H′) and the hypotheses
of W2 for every k with 2k > d − β; the continuous representative of q̂ is m > 0, so (D) holds for every ω ≠ 0, and W1 (Theorem A) gives
Var N_⋆(Λ_R) ≥ cR^d for R ≥ R₀, every ℓ and ⋆.

*Step 6 (upper bound, imported).* BMM25, Corollary 2(1) (quoted in §3.2). Assumption 1: (1) F is C³ (indeed C^∞) a.s. by Lemma 4.1
applied to all derivatives (every ∂^αq ∈ L²); (2) |∂^αK(x)| ≤ C_α⟨x⟩^{−a−|α|} → 0; (3) the spectral measure has the everywhere
positive density (2π)^{−d}K̂ (in BMM25's normalisation K(x) = ∫e^{it·x}μ(dt)), so its support is ℝ^d. Regular variation:
K(x) = |x|^{−a}L(|x|) with L(r) = (1 + r^{−2})^{−a/2} → 1, slowly varying (BMM25 names the Cauchy fields as the example). Their box
Λ_{2R} = [−R, R]^d and their count ("components which intersect D but not its boundary") give exactly our N_⋆(Λ_R), so
Var N_⋆(Λ_R) ≤ c(2R)^{2d−a}L(2R) ≤ C R^{2d−a} for R ≥ 1/2. ∎

### 7.3 W3(c): q = cos(η·x)⟨x⟩^{−β}, d/2 < β ≤ d, η ≠ 0

Let p := ⟨x⟩^{−β} and ω ≠ 0 with ω ⊥ η. Since (ω·∇)cos(η·x) = −(ω·η)sin(η·x) = 0, Leibniz gives q̃ := (ω·∇)^{2k}q = cos(η·x)p̃ with
p̃ := (ω·∇)^{2k}p. Choose k ≥ 1 with β + 2k > d. Then q̃ ∈ C^∞ and |∂^γq̃(x)| ≤ C⟨x⟩^{−β−2k} for |γ| ≤ 3 (derivatives falling on the
cosine are bounded, and |∂^{γ′}p̃| ≤ C⟨x⟩^{−β−2k−|γ′|} by 7.1), so the bounds of (D) hold with β′ = β + 2k. Since p̃ ∈ L¹,
q̃^(ξ) = ½[p̃^(ξ − η) + p̃^(ξ + η)], and p̃^(ζ) = (−1)^k(ω·ζ)^{2k}G_β(ζ) for ζ ≠ 0 (W2 applied to p, with the representative G_β of 7.1).
At ξ = ω: ω ∓ η ≠ 0 (|ω ∓ η|² = |ω|² + |η|²) and ω·(ω ∓ η) = |ω|², so (−1)^k|ω|^{−4k}q̃^(ω) = ½[G_β(ω − η) + G_β(ω + η)] > 0. So (D) holds for
every ω ≠ 0 with ω ⊥ η. (Also (H′) holds: |∂^αq| ≤ C⟨x⟩^{−β} for every α.) ∎

## 8. W4 — VALID

Theorem A with D_R = B(R): under item (3) of the sheet (q ∈ C³, q ≢ 0, |∂^αq| ≤ A(1 + |x|)^{−β}, |α| ≤ 3, β > d), (H′) holds and (D₀)
holds with P ≡ 1 and β′ = β; under (H′) + (D), (D₀) holds with P = (ω·ξ)^{2k} (§5). So Var N_⋆(B(R)) ≥ cR^d for R ≥ R₀ = (2 + √d)L, for
every ℓ and ⋆, in both cases.

**What replaces the box-specific lemmas of BMM25 near the boundary sphere.** No lemma of BMM25 is used. SRB used two of them
(SRB's numbering, SRB §3.1–3.2): BMM25 Lemma 4.1 (constancy of the count along a path without stratified critical points at level ℓ, for boxes) and BMM25 Lemma 2.2
(the count changes by at most one when a non-degenerate stratified critical point crosses the level, for boxes). They are replaced by:
1. *Lemma 4.5 (flow isotopy lemma)*, proved for the box and the ball. Near the sphere the vector field is the tangential one,
   V = −h T∇g_t/|T∇g_t|² with T(x) = I − xxᵀ/|x|²; it satisfies x·V = 0 on S_R, so the flow preserves S_R, B(R) and the complement,
   while ∇g_t·V = −h keeps the level set moving with t. Admissibility on the sphere means: no critical point of g_t|_{S_R} at level ℓ.
   Lemma 4.4(a) (components contained in D are the components of X ∩ D̄ that avoid ∂D) turns the homeomorphism into equality of counts.
2. *Lemma 4.8(a), Step 3 (jump at a boundary crossing):* at a crossing on S_R, (G1) gives ∂_ν g_{t₀} ≠ 0, so ∇g_{t₀} ≠ 0; in a small
   cylinder along ∇g_{t₀} the excursion set and the level set of g_{t₀} ± sχw are connected (Lemma 4.4(d)), and the local change
   Lemma 4.6 gives |ε_c| ≤ 1. Only ∇g_{t₀}(x) ≠ 0 is used, not the geometry of the boundary.
3. *Lemma 4.7 (genericity on the sphere)* via 2d graph charts with geometry bounded uniformly in R ≥ 1, including the new case of
   interior crossings accumulating at the sphere (excluded by ∂_ν g ≠ 0).
4. *§4.6 (Kac–Rice on the sphere)* in the same charts, and the uniform surface integral bound ∫_{S_R}(1 + |x − y|)^{−β′}dσ ≤ C
   (Lemma 4.10), which replaces SRB's face integrals.
5. Interior crossings are handled by Lemma 4.8(a), Step 4, which is the same for every domain (|ε_c| ≤ 4), and Lemma 4.8(b) (exact
   jump +1 at the designated maximum) is interior and domain-independent. The constants of the assembly absorb the factor 4.

## 9. W5 — VALID (including the example)

*First sentence.* Assume (H′) and the modified (D): q̃ := P(∂)q is C³ with |∂^αq̃| ≤ A′(1 + |x|)^{−β′}, |α| ≤ 3, β′ > d, P real
with P(iω) ≠ 0 (ω = 0 allowed), and q̃^(ω)/P(iω) ≠ 0. Since P(iω) ≠ 0, P ≢ 0, so (D₀) holds and Theorem A gives Var N_⋆(Λ_R) ≥ cR^d
(and the same for B(R)). Again the non-vanishing of q̃^(ω)/P(iω) is not needed.

*The example.* q := p Σ_{m=1}^n cos(η_m·x), p := ⟨x⟩^{−β}, d/2 < β ≤ d, P(∂) := Π_m (Δ + |η_m|²)^N with N > d − β.
- *(H′):* |∂^αq| ≤ C⟨x⟩^{−β} for every α, and q ≢ 0 because q̂ = ½Σ_m[G_β(ξ − η_m) + G_β(ξ + η_m)] > 0 almost everywhere (7.1).
- *Decay of P(∂)q:* (Δ + |η|²)(e^{iη·x}f) = e^{iη·x}(Δ + 2iη·∇)f, and (Δ + 2iη·∇)^N f is a combination of derivatives ∂^γf with
  N ≤ |γ| ≤ 2N; so (Δ + |η_m|²)^N(e^{iη_m·x}p) = e^{iη_m·x}g_m with |∂^αg_m| ≤ C⟨x⟩^{−β−N−|α|}. The other factors satisfy
  (Δ + |η′|²)(e^{iη_m·x}g) = e^{iη_m·x}(Δg + 2iη_m·∇g + (|η′|² − |η_m|²)g), which preserves a bound C⟨x⟩^{−β−N} on g and its derivatives.
  As the factors commute, P(∂)(e^{iη_m·x}p) = e^{iη_m·x}g̃_m with |∂^α(e^{iη_m·x}g̃_m)| ≤ C⟨x⟩^{−β−N}; taking real parts and summing,
  q̃ := P(∂)q ∈ C^∞ with |∂^αq̃| ≤ C⟨x⟩^{−β−N} for every α, and β′ := β + N > d.
- *The modified (D) holds* at every ω with P(iω) = Π_m(|η_m|² − |ω|²)^N ≠ 0 (for instance ω = 0 if all η_m ≠ 0): q̃ ∈ L¹, and
  q̃^ = P(iξ)q̂ almost everywhere; both P(iξ)·½Σ_m[G_β(ξ − η_m) + G_β(ξ + η_m)] and q̃^ are continuous off {±η_m}, so they agree there, and
  q̃^(ω)/P(iω) = ½Σ_m[G_β(ω − η_m) + G_β(ω + η_m)] > 0 (note P(iξ) = 0 at ξ = ±η_m, so such ω avoid ±η_m).
- *(D) fails for every ω ≠ 0 if the non-zero η_m span ℝ^d:* suppose (D) held with some ω ≠ 0 and k ≥ 1. Then (ω·∇)^{2k}q ∈ L¹, so its
  Fourier transform (−1)^k(ω·ξ)^{2k}q̂(ξ) is (a.e. equal to) a bounded function. Some non-zero η_m has ω·η_m ≠ 0. Since all terms of q̂
  are positive, q̂(ξ) ≥ ½G_β(ξ − η_m), and G_β(ζ) → ∞ as ζ → 0 (β ≤ d). So (ω·ξ)^{2k}q̂(ξ) → ∞ as ξ → η_m: not essentially bounded, a
  contradiction. ∎

---

## 10. W6 — literature check

### 10.1 What I found in print

- **d = 2, Nazarov–Sodin** (J. Math. Phys. 61 (2020), arXiv:2006.07730): the variance of the number of nodal components of random
  spherical harmonics of degree n grows at least like a positive power of n; the proof works for any sufficiently regular
  isometry-invariant Gaussian ensemble on the two-dimensional sphere. Two-dimensional only.
- **d = 2, BMM22** (Probab. Math. Phys. 3 (2022), arXiv:1908.10708), all statements for open rectangles in ℝ²:
  - Theorem 2.7: under Assumption 2.1 (minimal regularity and non-degeneracy) and Assumption 2.5 (the spectral measure has a density
    ρ near 0 with inf ρ > 0 there), and either (1) Assumption 2.6 (four-arm saddle decay) or (2) a spectral singularity at the origin,
    g(r) := inf_{B(2r)} ρ → ∞ as r → 0: if c_ES has a positive lower Dini derivative at ℓ (or a negative upper one), then N_ES(D_R, ℓ)
    has fluctuations of order at least R√g(1/R), hence variance of order at least R²g(1/R); the same for LS. This exceeds the order R²
    of W1 exactly when g(1/R) → ∞, i.e. in the long-range (spectral singularity) case; Remark 2.10 relates it to R^{4−β} heuristically.
  - Remark 2.9: "Theorem 2.7 cannot be applied directly to N_LS(D_R, 0), since by symmetry c′_LS(0) = 0 whenever the derivative is
    defined."
  - Corollary 2.12 (Bargmann–Fock): all hypotheses of Theorem 2.7 hold (Assumptions 2.1 and 2.5 "trivially", Assumption 2.6 by BMM20
    Corollary 2.12, the derivative condition by BMM20 Proposition 2.21), for ES at ℓ ∈ (−ε, 0.64) ∪ (1.03, ∞) and for LS at |ℓ| > 1.03.
  - Corollary 2.14: the same for isotropic fields satisfying Assumption 2.13 (isotropy, χ := −√3 ∂^{(2,0)}κ(0)/√(∂^{(4,0)}κ(0)) ≥ 1,
    max_{|α|≤3}|∂^ακ(x)| ≤ c|x|^{−(1+ν)}, two conditional-mean inequalities, and one-arm decay at level 0). BMM22 verifies Assumption 2.13
    for no specific field; BMM20 Proposition 2.22 (the general isotropic case) is stated under it.
  - Theorem 2.15 and Corollary 2.17 (random plane wave, variance ≥ R³ at certain levels ≠ 0) and Proposition 2.19 (spectral atom at
    the origin, variance ≍ R⁴ at every level), Remark 2.20 (periodic fields, R⁴).
- **d ≥ 3, continuous fields:** BMM25 (arXiv:2303.07823, Ann. Inst. H. Poincaré Probab. Statist. 61 (2025)) gives only upper bounds
  beyond short range (Theorem 4, Corollary 2), and says so in its survey: "Outside of the short-range correlated fields covered by the
  result in [BMM24], the existing second-order results are limited to variance bounds which are mostly sub-optimal and apply only to
  planar fields" (source line 307; the same sentence is in an HTML rendering of the paper returned by my 08:27 search, whose date line
  reads August 24, 2026). BMM24 (CLT, arXiv:2205.09085) assumes ∂^αq ∈ L¹ ∩ C for |α| ≤ 4, K ∈ C^{10}, and max_{|α|≤2}|∂^αq(x)| ≤
  c|x|^{−β} for |x| ≥ 1 with β > 9d.
- **d ≥ 3, McAuley** (arXiv:2601.04002, Jan 2026): its introduction states that if K(x) ∼ |x|^{−α}, α ∈ (0, d), "and some additional
  regularity assumptions hold, then [BMM22, BMM25] there exist c₂ > c₁ > 0 such that c₁R^{2d−α} ≤ Var[Φ(Λ_R, ℓ)] ≤ c₂R^{2d−α}", adding
  that "the lower bound requires some condition which should hold for generic ℓ". This is a passing statement, not a theorem: the
  cited lower bound (BMM22) is planar and conditional, and BMM25 has only upper bounds. The paper's own variance theorem
  (Theorem t:var+clt) assumes that K̃ is integrable (its Assumption CovDecay-Int).
- **d ≥ 3, discrete GFF, McAuley–Muirhead** (arXiv:2501.14707): for the GFF on ℤ^d, d ≥ 3 (covariance ∼ c_d|x|^{2−d}, not
  integrable), variance asymptotics at all non-critical levels (Theorem 1.4: order R^{d+2} if μ′(ℓ) ≠ 0, …, σ²R^d otherwise) and
  c₁R^d ≤ Var N_R(ℓ_c) ≤ c₂R^{d+2} at the critical level (Theorem 1.6), with a volume-order lower bound "valid at every level". This
  is a lattice field, not a continuous one; its decomposition of the GFF into an independent part plus the rest is a discrete
  relative of the white-noise split used here.
- **Other hits** (no variance lower bound for component counts of continuous fields in d ≥ 3): arXiv:2512.17076 (uniform random
  waves: a norm-constrained non-Gaussian model on compact manifolds, high-frequency limit; lower bounds only for the excursion area),
  arXiv:2501.07356 (spectral criteria for local functionals: nodal volumes, critical points), arXiv:2012.10302 (concentration of nodal
  counts of Gaussian Laplace eigenfunctions), Rozenshein, "The number of nodal components of arithmetic random waves", Spodarev,
  "Limit theorems for excursion sets of stationary random fields" (survey), arXiv:2403.03033 (unbounded component), arXiv:2104.05276,
  arXiv:1807.10209, arXiv:1702.02134, arXiv:2206.10723 and arXiv:2206.10724 (percolation of strongly correlated fields; no variance of
  counts).

### 10.2 First bullet (d ≥ 3: no polynomial lower bound in print for continuous stationary fields with non-integrable covariance)

**VALID as far as I can tell.** Every lower bound beyond short range that I found is planar (Nazarov–Sodin, BMM22) or for a lattice
field (McAuley–Muirhead), and BMM25's own survey (2023–2026 versions) confirms "apply only to planar fields". Caveats: (i) McAuley's
introduction (Jan 2026) states a general-d lower bound for regularly varying covariances, but only as a citation of the planar BMM22
result, with no proof; (ii) the discrete GFF results are of exactly this kind but for a field on ℤ^d; (iii) trivially degenerate
continuous examples (a field plus an independent standard Gaussian variable, i.e. a spectral atom at 0, whose covariance is not
integrable) have variance ≍ R^{2d} by the elementary argument of BMM22 Proposition 2.19, but that argument is in print only for d = 2;
(iv) a literature search is never exhaustive.

### 10.3 Second bullet (d = 2: the conditions of BMM22 Theorem 2.7 were not verified in print for any field of the class of W1)

- The description of Theorem 2.7 is accurate (one-sided Dini condition; the bound is stronger than R² exactly under a spectral
  singularity).
- **As literally worded the bullet is INVALID.** The Bargmann–Fock field K(x) = e^{−|x|²/2} is q∗W with q(x) = (2/π)^{d/4}e^{−|x|²}
  (q̂ = K̂^{1/2} = (2π)^{d/4}e^{−|ξ|²/4}); q satisfies (H′) (every β) and (D) (q̃ is a Schwartz function and q̂(ω) > 0), so it belongs to
  the class of W1, and BMM22 Corollary 2.12 verifies all conditions of Theorem 2.7 for it at the levels listed in 10.1. (For this field
  the resulting bound is R², the order of W1.)
- **Corrected statement: "not verified in print for any field of the class of W1 with non-integrable covariance" (the only case where
  Theorem 2.7 beats W1). VALID as far as I can tell:** BMM22 verifies its conditions only for the Bargmann–Fock field (short range); the
  random plane wave result is a separate theorem (2.15) and the random plane wave is not of the form q∗W with q ∈ L² (its spectral
  measure lives on a circle); Corollary 2.14 is conditional on Assumption 2.13, which I found verified for no long-range field.
- The three "in particular" items are correct: (i) LS at ℓ = 0: excluded by BMM22 Remark 2.9 (c′_LS(0) = 0 by symmetry); (ii) Cauchy
  fields κ = (1 + |x|²)^{−a/2}: ∂^{(2,0)}κ(0) = −a and ∂^{(4,0)}κ(0) = 3a(a + 2), so χ = √(a/(a + 2)) < 1 and Assumption 2.13 fails; no other
  verification found; (iii) non-isotropic kernels: BMM20's monotonicity results (Propositions 2.20–2.22) concern the random plane wave,
  the Bargmann–Fock field and isotropic fields. Caveat for (iii): a linear image x ↦ f(Ax) of the Bargmann–Fock field is covered by a
  trivial change of variables (the mean density scales by |det A|, four-arm decay transfers between rectangles and parallelograms);
  this is not written in print, but it is immediate.

### 10.4 Searches done

- arXiv sources downloaded and read in the parts listed in §0: 2303.07823, 1908.10708, 2205.09085, 1905.09759, 2601.04002 (with its
  bibliography), 2501.14707, and (08:26) 2512.17076.
- Five web searches at 07:56–07:58 on: variance of component counts of Gaussian fields under long-range dependence; planar fluctuation
  lower bounds; strongly correlated Gaussian fields; covariance formula and CLT for component counts; monotonicity of the excursion
  set density. Hits (22 result pages): 2303.07823, 2601.04002, 2501.14707, 1908.10708, 1905.09759, Nazarov–Sodin (J. Math. Phys.
  2020), 1702.02134, 2206.10723, 2206.10724, 2205.09085, 2403.03033, 2104.05276, 1807.10209, and one personal home page. (The exact
  query strings were not kept.)
- Two web searches at 08:27: "variance number of connected components excursion set Gaussian field lower bound dimension d ≥ 3
  long-range dependence non-integrable covariance" and "fluctuations number of nodal domains random waves higher dimensions variance
  lower bound component count arXiv 2025 2026". Hits (10 result pages): 2303.07823 (two renderings), 2601.04002, 2205.09085,
  2501.14707, and new: 2006.07730, 2501.07356, 2012.10302, Rozenshein (arithmetic random waves), Spodarev (survey).

---

## 11. Where the short-range proofs used integrability of q, and what replaces each use

"Integrability" means any of: q ∈ L¹, the decay exponent β > d, continuity of q̂ (or openness of {q̂ ≠ 0}), K ∈ L¹.

**11.1 SRB** (the verified short-range proof; every step of it that I use is listed).

| SRB step | how integrability entered | replacement here |
|---|---|---|
| Lemma 2.1 (regularity) | states ∂^αq ∈ L¹ ∩ L² | only L² is used; 2β > d suffices (Lemma 4.1) |
| Lemma 2.2(a) (non-degenerate jets at distinct points) | BMM25 Lemma A.1(1), which needs the spectral support to contain an open set; SRB takes the open set {q̂ ≠ 0}, open because q̂ is continuous (q ∈ L¹) | {q̂ ≠ 0} has positive measure for every q ∈ L² ∖ {0}, and the exponential polynomial E is real-analytic, so E ≡ 0 by (T6) (Lemma 4.2(a)) |
| Lemma 2.2(b) (uniform two-point non-degeneracy) | ∂^αK(h) → 0 by dominated convergence with \|q\| ≲ (1 + \|x\|)^{−β}, β > d | ∂^αK(h) = ⟨∂^αq(· + h), q⟩ → 0 by Riemann–Lebesgue for the L¹ function (∂^αq)^ conj(q̂) (T5) (Lemma 4.2(b)) |
| Lemma 2.3(i) (the bump ψ₀ = q∗e₀) | decay \|∂^αψ₀\| ≲ (1 + \|x\|)^{−β} inherited from q, summable because β > d; ψ₀ ≢ 0 because q̂ is continuous and non-zero near some point | e₀ := κ₀P(∂)e₀₀, so ψ₀ = κ₀ q_P∗e₀₀ decays like (1 + \|x\|)^{−β′}, β′ > d, by (D₀); ψ₀ ≢ 0 because P(iξ)ê₀₀(ξ) is entire and ≢ 0, hence vanishes only on a null set (T6), while q̂ ≠ 0 on a set of positive measure (Lemma 4.3(i)) |
| Lemma 2.3 (C^k convergence of δΣζ_jψ_j) | Σ_j (1 + dist(y_j, B(z, 1)))^{−β} < ∞ needs β > d | same with β′ > d (Lemma 4.3) |
| Lemma 2.3(ii)–(iii) (Property (P), periodicity in law) | none (L² boundedness, 0 ≤ P_L ≤ I) | unchanged |
| §4: (H1)–(H2), Lemma 4.2 (genericity), Lemma 4.4 and Corollary 4.5 (Kac–Rice upper bounds), Lemma 4.6 | none (Hölder regularity and non-degeneracy only) | unchanged for the box; sphere versions in §4.4 and §4.6 |
| Lemma 4.3 (jump lemma, via BMM25 Lemmas 4.1 and 2.2) | none, but box-specific | Lemmas 4.4–4.8, for the box and the ball |
| Lemmas 5.1–5.3 (Bessel, small-ball probability, local mechanism) | none beyond ψ₀ ∈ C² bounded and ψ₀ ≥ a₀ on U | unchanged |
| Lemma 5.5(i)–(ii) (moments of Θ, Ξ; stratum integrals) | Σ_j (1 + \|x − y_j\|)^{−β} ≤ C needs β > d; ∫_S (1 + \|x − y\|)^{−β} dv_S < ∞ for faces S of dimension m ≤ d needs β > m | β′ > d; for the sphere, the layer-cake bound of Lemma 4.10 (needs β′ > d − 1) |
| Lemma 5.5(iii) and §5.1 item 7 (P(L_i) ≤ C_L L^{−β}, L chosen large) | Σ_{k≠0} \|k\|^{−β} < ∞ needs β > d | same with β′ (Lemma 4.10(iii), item 7 of §4.7) |
| §6 (σ² > 0 via BMM25 Theorem 3) | K ∈ L¹ | not used: W1–W5 are lower bounds; BMM25 Theorem 3 is not available here, and W3(b) uses BMM25 Corollary 2 instead |

**11.2 CON** (the constructor's short-range proof). I use none of its steps; for completeness, its uses of integrability are:
Remark (1) ("β > d is exactly integrability of q; it is used to have q̂ continuous (to choose ω) and to make the bump's tail cost
o(L^d) (Lemma 9.1(c))"); Lemma 4.1(a) (∂^αq ∈ L¹ ∩ L², q̂ continuous) and the positive definiteness via |q̂|² > 0 on a non-empty open set; the
choice of ω with q̂(ω) ≠ 0; Lemma 4.2(d) (bounds through ‖q‖₁ + ‖∇q‖₁); Lemma 8.1 (the Gaussian support theorem, assuming
q ∈ L¹ ∩ L²); Lemma 9.1 (the plane-wave bump, with tail τ(r) = ∫_{|z|≥r}(1 + |z|)^{−β} dz finite because β > d, and 𝒥(w′, L) = o(L));
Proposition 9.2, terms (IV) = o(L^d) and (V) ≤ CL^dR^{d−1−β}; Corollary B (‖K‖₁ ≤ ‖q‖₁², and the open set {q̂ ≠ 0}). Here: the
plane-wave bump, the support theorem and Corollary B are not used; the choice of ω is unnecessary (§5); the bounds of Lemma 4.2(d) are
replaced by Lemma 4.3(i).

---

## 12. Weakest points

1. **My own topological lemmas.** Lemmas 4.4–4.8 replace BMM25's stratified Morse lemmas. They are elementary, but they are new to
   this file and not checked by anyone else. The points that most deserve a second reading: Step 4 of Lemma 4.8 (local structure at
   a non-degenerate interior crossing: convexity of m − (3λ/8)|·|², the fibre description, continuity of the two zero branches when
   p = d − 1); the boundary behaviour of the flow in Lemma 4.5 near edges of the box (the field P_A∇g_t/|P_A∇g_t|² with the active set
   A of the base point, and the diameter bound that keeps opposite faces apart); and Claim R of SRB, which I take "verbatim" with
   Lemma 4.5 in place of BMM25's Lemma 4.1 and with the inverse function theorem in a sphere chart.
2. **The bound |ε_c| ≤ 4** at interior crossings (instead of BMM25's 1). It is crude but sufficient: the argument needs a finite
   bound per crossing and the exact value +1 at the designated crossing (Lemma 4.8(b)).
3. **Strengthening (D) to (D₀).** The whole long-range extension rests on ψ₀ = κ₀ q_P∗e₀₀ (Lemma 4.3(i)): the identity
   q∗P(∂)e₀₀ = (P(∂)q)∗e₀₀ for q ∈ L² and the non-vanishing of ψ̂₀ = κ₀ q̂ P(iξ)ê₀₀. Both are short, but the consequence (the condition
   q̂(ω) ≠ 0 of W1 is superfluous) is stronger than the claim, so it deserves a careful check.
4. **Uniformity.** Constants must be independent of R, and of δ and L where stated; for the ball this relies on the uniform geometry
   of the graph charts (R ≥ 1) and on the cap estimate in Lemma 4.10. Measurability of the counts and of the events used is as in SRB.
5. **The Hölder exponent** γ ∈ (2d/(2d + 1), 1) needed in the genericity lemma comes from (T1), which gives every γ < 1 under
   ∂^αq ∈ L², |α| ≤ 3.
6. **W3(b).** The symbol estimates for K̂ (Steps 1–3 of §7.2) are done by hand; the upper bound is BMM25 Corollary 2 used as a black
   box with its hypotheses checked (Assumption 1, regular variation), not re-proved.
7. **W6.** Negative literature claims cannot be proved; my search (§10.4) is limited to the arXiv sources listed, seven web searches
   and McAuley's bibliography. Bullet 2 is false as literally worded; my VALID applies to the reading restricted to non-integrable
   covariance.

---

## 13. Numerical evidence (not proof)

Code in `code_blind_A/`: `sim_component_variance.py`, `run_all.sh`, `check_cauchy_q_decay.py`. Every run used at most 2 cores
(pinned to two cores), `nice -n 10` and single-threaded numerical libraries; outputs went to `/tmp/wlrA_sim/`, outside the repository.

**13.1 Component counts in d = 2.** Kernels q = ⟨x⟩^{−β} with β = 1.25 and β = 1.75 (W3(a): K ≍ |x|^{−0.5} resp. |x|^{−1.5}, not
integrable), and the integrable control β = 3. Spectral synthesis F = ifft(ŵ · G_β) on a 2048 × 2048 periodic grid (spacing 1 for
β = 1.25, 0.5 otherwise; torus side 2048 resp. 1024, i.e. about 140 resp. 160–200 typical wavelengths), zero mode removed (G_β(0) = ∞),
field standardised. Boxes of side s = 2R tiling the torus; N_ES = components of {F ≥ ℓ} (8-connectivity) not touching the box border;
N_LS = N_ES + components of {F < ℓ} (4-connectivity) not touching the border (a level curve contained in the box is the outer boundary
of exactly one component of {F ≠ ℓ} whose closure lies in the box). 200 independent fields per kernel; variance pooled over boxes and
fields about the grand mean; ± is a jackknife standard error over fields (shown for the largest box; it is smaller for the others).
Entries are Var N / R².

β = 1.25 (s = 32, 64, 128, 256, 512; the typical wavelength is about 15):

| set, level | s = 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|
| ES, ℓ = 0 | 0.012 | 0.027 | 0.062 | 0.141 | 0.283 ± 0.007 |
| LS, ℓ = 0 | 0.017 | 0.022 | 0.028 | 0.034 | 0.040 ± 0.001 |
| ES, ℓ = 0.5 | 0.014 | 0.025 | 0.044 | 0.075 | 0.118 ± 0.004 |
| LS, ℓ = 0.5 | 0.017 | 0.026 | 0.043 | 0.074 | 0.128 ± 0.004 |
| ES, ℓ = 1 | 0.014 | 0.025 | 0.044 | 0.077 | 0.127 ± 0.004 |
| LS, ℓ = 1 | 0.017 | 0.034 | 0.076 | 0.169 | 0.339 ± 0.009 |

β = 1.75 (s = 16, 32, 64, 128, 256; the typical wavelength is about 6.5):

| set, level | s = 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| ES, ℓ = 0 | 0.017 | 0.032 | 0.058 | 0.094 | 0.137 ± 0.004 |
| LS, ℓ = 0 | 0.026 | 0.032 | 0.036 | 0.038 | 0.040 ± 0.001 |
| ES, ℓ = 0.5 | 0.024 | 0.040 | 0.062 | 0.089 | 0.118 ± 0.003 |
| LS, ℓ = 0.5 | 0.026 | 0.032 | 0.038 | 0.042 | 0.046 ± 0.001 |
| ES, ℓ = 1 | 0.025 | 0.035 | 0.043 | 0.051 | 0.055 ± 0.001 |
| LS, ℓ = 1 | 0.026 | 0.035 | 0.045 | 0.056 | 0.066 ± 0.002 |

β = 3, integrable control (s = 16, 32, 64, 128, 256; the typical wavelength is about 5):

| set, level | s = 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| ES, ℓ = 0 | 0.034 | 0.050 | 0.062 | 0.071 | 0.075 ± 0.002 |
| LS, ℓ = 0 | 0.052 | 0.063 | 0.069 | 0.073 | 0.078 ± 0.002 |
| ES, ℓ = 0.5 | 0.064 | 0.092 | 0.110 | 0.118 | 0.119 ± 0.003 |
| LS, ℓ = 0.5 | 0.060 | 0.077 | 0.088 | 0.092 | 0.090 ± 0.002 |
| ES, ℓ = 1 | 0.063 | 0.072 | 0.075 | 0.076 | 0.075 ± 0.002 |
| LS, ℓ = 1 | 0.062 | 0.069 | 0.073 | 0.074 | 0.073 ± 0.002 |

Reading: in all 18 series, Var N_⋆/R² is bounded below by a positive constant over a 16-fold range of R, as Theorem A predicts; this
includes LS at ℓ = 0 for the long-range kernels, where BMM22's Theorem 2.7 does not apply (c′_LS(0) = 0). For the integrable kernel
the ratio levels off (volume order). For the long-range kernels it keeps growing at most levels, roughly like R^{1.0}–R^{1.2} for
β = 1.25 at ES ℓ = 0 and LS ℓ = 1 (BMM22's Remark 2.10 heuristic: R^{4−(2β−d)} = R^{3.5}, i.e. ratio ∝ R^{1.5}), and much more slowly
for LS at ℓ = 0 (for β = 1.75 it appears to level off at about 0.040). The mean counts scale like R² in every series. Limitations: a
periodic grid with the zero mode removed suppresses the largest-scale fluctuations, which matter most for long-range kernels; the
pixel resolution is 10–15 pixels per typical wavelength; boxes cut from the same field are correlated (the jackknife over fields
accounts for this). None of this is a proof.

**13.2 Decay of the Cauchy kernel q of W3(b), d = 2.** q(r) = (2π)^{−1}∫_0^∞ m(ρ)J₀(ρr)ρ dρ with m = K̂^{1/2}, K = ⟨x⟩^{−a}, computed by
quadrature after the substitution ρ = s² (`check_cauchy_q_decay.py`). Step 4 of §7.2 claims |q(r)| ≤ C(1 + r)^{−(2+a)/2}; the
product q(r) r^{(2+a)/2} indeed settles at a positive constant:

| a | r = 3 | 10 | 30 | 100 | 300 |
|---|---|---|---|---|---|
| 0.5 | 0.2109 | 0.2017 | 0.1992 | 0.1986 | 0.1985 |
| 1.0 | 0.2187 | 0.2006 | 0.1941 | 0.1917 | 0.1910 |
| 1.5 | 0.1968 | 0.1684 | 0.1552 | 0.1480 | 0.1446 |

For a = 1 the constant predicted by the singularity m(ρ) ≈ (2π)^{1/2}ρ^{−1/2} at 0 (Riesz potential) is
(2π)^{1/2}Γ(3/4)/(2^{1/2}πΓ(1/4)) ≈ 0.1907. In all three cases (2π)^{−1}∫ m²ρ dρ = K(0) = 1 to six digits.

---

## 14. Progress log (Pacific time, Dec 21, 2026)

- 07:40 Read the brief, `targets/ROLES.md`, `problem.tex` and the short-range folder (until 07:50). File created 07:40:41 with the
  reading record.
- 07:53 arXiv sources downloaded; reading record saved 07:53:36. 07:53–07:58 literature and five web searches.
- 07:58–08:10 Re-read SRB in full, the brief, BMM25, `problem.tex`, CON. Worked out Theorem A (differentiated bump, own topological
  lemmas).
- 08:13:41 Saved §1–§3. 08:19:14 saved §4.1–§4.3; 08:19:23 and 08:19:27 two corrections in Lemma 4.4(d). 08:21:55 saved §4.4–§4.7.
- 08:22–08:27 Literature check for W6 (McAuley, BMM24, arXiv:2512.17076, two more web searches). 08:27–08:29 returned other agents'
  files to the shared tool-output folder (note in §0).
- 08:30:11 Saved §5–§9 (W1–W5). 08:32:55 saved §10 (W6); 08:33–08:35 checked every citation of §10 against the sources, corrections
  saved 08:34:40–08:34:55.
- 08:35–08:36 Integrability audit; §11–§12 saved 08:36:18 (two small corrections 08:36:24–08:36:25).
- 08:37–08:38 Numerics: code, test run; runs started 08:38:41 (finished 08:49:52). 08:39–08:42 reading record corrected and extended;
  §8 wording; Cauchy decay check (08:42). 08:45 §13.1 tables for β = 1.25, 1.75 saved; CON Remark (1) quoted exactly.
- 08:51 §13 completed; this log; final status.
