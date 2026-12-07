# Paper audit 2 — paper/skeleton-topology

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Version audited: `main.tex` md5 11120c1960adbe76502c982479e2b253 (971 lines), `main.pdf` md5 f76aa724740349c7c589cdb956309b3a (25 pp.).
Date: 2026-12-07.

Status of this file: FINAL (audit completed 2026-12-07, about 06:40 UTC). `main.tex` and `main.pdf` were unchanged during
the audit (md5 rechecked at the end). Scratch work: `/tmp/audit2_skel`, `/tmp/audit2_iva`; at most 2 cores used.

## Summary
The paper studies NSV Question 12.5 (non-trivial almost sure topological restrictions on finite parts of the skeleton) and
says plainly and repeatedly that the question **remains open** (abstract l. 54, ll. 76–78, §10 l. 864). What it proves (the
structure of K, isthmus ⇔ loop saddle, degree one ⇒ zero-free bulb, degree ≥ 4 at loops not incident to an isthmus, the soft
realisation principle, wheels, monogons and tilings, the hot-spot reduction, and the loop-count/theta result) is correct.
I re-derived the three beyond-the-list items before reading their proofs, and all three are **VALID**: item 2 (Lemma 7.2 /
Theorem 1.8(b)), item 4 (Proposition 7.6 / Theorem 1.8(c), checked line by line) and item 5 (Lemmas 8.1, 8.2 /
Proposition 1.9). Item 3 (Proposition 7.4 / Corollary 7.5), which I also checked, is VALID.
I found no mathematical error. There are six small required changes:
- R1: a justification at l. 693 needs the C¹ condition on Ψ.
- R2: a stray constant ν₂ at l. 442.
- R3: in Step 1 and the proof of Lemma 5.2(c), the Gronwall estimate is applied outside the set where it is stated.
- R4: a missing one-sentence reason at l. 500 (the claim is true).
- R5: a false-as-written phrase at l. 282.
- R6: `X_g` denotes both a set and a vector field in §5.
Build, metadata, the acknowledgment line, the writing rule, quotations, the `[Iva1]`/`[Iva2]` locators, 15 journal references
(checked against the DOI registry metadata) and the DLMF/[Hat25] locators all check out, and the three certificate programs reproduce their
stored outputs.

## FINAL VERDICT
**PASS WITH MINOR REVISIONS** (required changes R1–R6 below; none affects any statement of the paper).

## Detailed checks

### Task 1 — main-line mathematics
Items I re-derived rather than only read are marked "re-derived".
- **§2.** Lemma 2.2 (𝒫₁, ll. 248–254): the Borel–Cantelli statement is exactly the one proved in [Iva1, Proposition 4.1]
  (I checked the proof there: (N3) = [NSV07, Thm 1.4] applied to arcs of either orientation). The deduction that a gradient
  curve through Q(0,2ⁿ) stays in Q(0,2ⁿ⁺¹) for n ≥ n₀ is correct. (F1)–(F5) agree in content with [Iva1, Prop. 4.1,
  Lemmas 7.1–7.5]; (F4) uses facts from the *proof* of [Iva1, Lemma 7.5(iii)], as the paper says. The description of 𝒫₀
  at l. 242 matches [Iva1, §§4, 6, 7] (𝒫₀ = {f ∈ 𝒫 : deg < ∞}, 𝒫 = G ∩ (N2)). Lemma 2.3 is correct apart from the wording
  in R5.
- **Theorem 1.4(a)** (re-derived): Lemma 3.1 is correct (basins meeting Q(0,2ⁿ) lie in Q(0,2ⁿ⁺³), so at most 4ⁿ⁺⁴/π of
  them, and finitely many edges). In the proof of (a) (ll. 297–306) I checked each part:
  - K is a closed, locally finite plane multigraph with infinitely many edges and no isolated vertex.
  - The faces are exactly the basins: every point off K is a zero or lies in a basin by (F1), and basins are open, connected
    and disjoint from K.
  - ∂B(a) = ⋃{ē_s : n(s,a) ≥ 1}, using (F2) at points of σᵢ and at saddles, and (F3) at maxima.
  - K is connected: the clopen argument with W, W′ uses Lemma 3.1 to make a_k eventually constant.
  - Patches are admissible.
- **(b)** (re-derived; ll. 308–317): (i) ⇔ (ii) holds because the faces on the two sides of e_s are B(a₁(s)) and B(a₂(s)),
  from (F2), and at s from the quadrants. (ii) ⇒ (iii): a cycle through e_s together with (P2) would put the two sides in
  different components of C \ Z, but both lie in the connected set B(a), which is disjoint from Z. (iii) ⇒ (ii): Lemma 2.3
  applied to the finite plane multigraph ∂B(a₁(s)). Correct for every saddle, almost surely.
- **(c)** (re-derived; ll. 336–338 and Lemma 3.2): deg(m) = 1 ⇒ the single sector lies in one basin ⇒ loop saddle by (b)
  (this part is [Iva1, Remark 12.3]). The new part goes as follows. {m} is a component of K − e_s, hence the finite
  component of Lemma 3.2(iii), so m = m_in ∈ Ω and K ∩ Ω̄ = σ ∪ {s, m}. A zero b ∈ Ω would have B(b) ⊂ Ω with ∂B(b) inside
  an arc, whose complement is connected by (P1), so B(b) would be unbounded. I checked Lemma 3.2(i)–(iii) (invariance, the
  connectedness of K_in and K_out by the clopen argument, the two components of K − e_s) and Proposition 3.3 (zero in Ω ⇔
  cycle in K ∩ Ω̄; zero-free ⇒ the finite tree H has a leaf m ≠ s of degree one in K) step by step.
- **(d)** (re-derived; ll. 340–342): by (F4) deg(m) ≥ 3, so only deg(m) = 3 needs treatment. The third dart d lies outside C,
  since otherwise K ⊂ closed disk bounded by C would be finite. Its two adjacent sectors are the outside sectors adjacent
  to the darts of e_s, which lie in B(a_out) by (F4), so e_t has the same face on both sides and is an isthmus by (b).
  Correct, and the quantifier ("unless incident to an isthmus") is exactly what is proved.
- **§4.** Lemma 4.1 (interior vertices of a patch have their full degree), Lemma 4.2 (a patch has a cut edge iff K has an
  isthmus in it, both directions) and Remark 4.3: correct.
- **§5 (soft realisation).** Lemma 5.1 (the patch of g is a finite admissible configuration under (S1)–(S4)) is correct. In
  particular, the claim n_g(s,a) ≥ 1 for saddles on ∂B_g(a) (l. 398) correctly uses the Hartman–Grobman/continuity argument
  of [Iva1, Lemma 7.1(a)], and (S4) excludes descending separatrices that end at saddles. The order of constants (η, disks,
  boxes, T and ρ, r₁, arcs on ∂D_a, ν₁, ε) is consistent. Rouché and [Iva1, Lemmas 8.3, 8.4] give (Z) and (M); the
  hypotheses as paraphrased at l. 418 are those of [Iva1]. [Iva1, Thm 2.4] gives persistence of saddles and their local
  manifolds as graphs. Lemma 5.2(a), (b), Lemma 5.3 (basin control), Corollary 5.4, the rotation-system argument, the
  connectors, the tameness remark and the marked faces are all correct, with three local repairs (R2, R3, R4) and the
  notation clash R6.
- **§6 (explicit configurations).** I checked the following by hand or numerically:
  - Lemma 6.1 (symmetries) and Lemma 6.2 (triangle trapping).
  - The wheel (N ≥ 4): the shape of h(t) = t^{N−2}(N − t²), the critical points t₁ω, t₂ω (ωᴺ = −1) and t₃ω (ωᴺ = 1), the
    |w| formulas and bounds, U(s₁) < 0, and U(s₃) > (N/2) log N − (N+1)/2 > 0. The last is analytic for all N ≥ 4 (log 4 >
    5/4 plus monotonicity) and is also checked in ball arithmetic for N = 4, 5, 6 by `constants.py`. Degree 3 is supplied
    by the hexagonal tiling, so "every d ≥ 3" in Theorem 1.6 is covered.
  - The monogon: z e^z, s = (1 − √5)/2, m = (1 + √5)/2, |w(s)| = (3 + √5)/2.
  - Square tiling: the bracket 1/(cosh π + 1) = 0.0794158 > 0.0159670, and the monotonicity of n cₙ.
  - Hexagonal tiling: 0.1864857 > 0.0058857, Σ n dₙ ≤ 0.0043902, and κ²(1 − 8S) > 2.
  - The concavity of φ, and w(e) ≈ −1.626.
  - Lemma 6.7: α = 0 by ρ-symmetry, and β = π/A via Legendre's relation [DLMF 23.2.14], with the sign and the factor checked.
  - Triangle geometry: area π/6, angle π/3 at p, μ = −0.6734 + 1.1663i.
  - Proposition 6.8: its certificate reproduces.

  The proof of Theorem 1.6 from these is correct.
- **Certificates rerun** (single core each): `code/constants.py` output is identical to `code/constants.txt`. The stored
  file has extra shell timing lines; the numbers are identical. `code/cert_tilings.py all` and
  `code/cert_triangular_theta.py` outputs are identical to the stored `.txt` files modulo timing. The line "(V4) worst
  certified margin −3.256" is minus the supremum used in the check; the actual inequality 1/RC − MH = 5.0778 > 1.6751
  holds.
- **§9 numerics**: internally consistent and consistent with [Iva1, §11] (see Task 3). They are clearly labelled as
  evidence, not proof.

### Task 3 — openness, novelty, credit
- **Openness.** Abstract l. 54: "This question remains open." l. 76: "We have not found later work that answers it." l. 78:
  "*Question 12.5 remains open*: we neither find a non-trivial almost sure restriction nor show that there is none." §10
  (l. 864) repeats this. The title ("On the topology of …") and the abstract do not overclaim: each claim in the abstract
  corresponds to a theorem (1.4, 1.5, 1.6, 1.8, Proposition 1.9). The hot-spot result is described as a reduction plus
  partial results, and Remark 7.3(iv) says the converse is unknown.
- **Novelty phrasing.** l. 227: "As far as we can tell, the remaining results of this paper are new." l. 734: "We have not
  found (H) in the literature." Both are appropriately hedged. Conjecture 1.10 and Proposition 1.9 are honestly presented:
  "We do not know which, if either, is true" (l. 222), and the numerics are called "evidence, not proof".
- **Credit to NSV.** I compared the quotation at ll. 72–75 verbatim with the arXiv source (`data/src/P037/section12.tex`,
  §12.4). The question environment shares the equation counter and §12 has no numbered equations, so the six questions of
  §12 are 12.1–12.6 and the skeleton question is indeed 12.5; the sphere question is 12.6 (l. 871), and §12.4 is the 4th
  subsection. The NS10 quote (l. 76) is verbatim from `data/src/P067/ICM2010-final.tex`, §2.2.3 ("Comments and questions"
  of §2.2). The §12.3 quote at l. 227 is verbatim and refers to the tail of M (basins meeting at a local maximum), as the
  paper says. The partition into basins is credited to [NSV07, Thm 1.2], the absence of long curves to [NSV07, Thm 1.4],
  and the method of local realisation to [SW19, CS19, GW16].
- **Credit to the project's final papers.** [Iva1] is `paper/gef-basins` and [Iva2] is `paper/basin-tails`; titles and
  author lines match. I compiled [Iva1] in /tmp and checked every locator cited:
  - Proposition 4.1 (with its proof); Lemma 2.1(b), (c); Lemma 2.2; §2.3 (a basin is homeomorphic to a disk); Lemma 2.3;
    Theorem 2.4; (2.1), (2.2); §7 (definition of 𝒫₀).
  - Lemma 7.1(a), (b); Lemmas 7.2, 7.3, 7.4; Lemma 7.5(ii), (iii) and its proof.
  - Lemma 8.3 (zero disk), Lemma 8.4 (maximum disk), Lemma 8.5 (|h″| ≤ 2ε); Proposition 8.9 (g_B = z e^z); Lemma 10.1.
  - §11: 8000 samples; 2,506,802 saddles with no loop saddle (one-sided 95% bound 1.2·10⁻⁶); 383,906 maxima, none of
    degree 1; deg − M = #bridges at all 12,938 maxima; the two double edges, each with a degree-2 maximum between nearly
    degenerate saddles.
  - Remark 12.3, Question 12.1, Question 12.4, and Theorem B (bridges = loops of K, double edges = two saddles joining the
    same two zeros).

  [Iva2, Theorem 1] gives P(N₀ ≥ N) > 0 for every N ≥ 2, i.e. "basins with arbitrarily many neighbours" (l. 146). All
  correct. One phrasing nit at l. 830 (optional O2).

### Task 4 — references
- The bibliography has 30 items, all cited. I checked 15 journal items against the DOI registry metadata, and authors,
  title, journal, volume, issue, pages and year all match: BB99, BW99 (pp. 309–317; the registry lists only the first
  page), CS19, Fle75, GW16,
  Hat25 (J. Spectr. Theory 15 (2025), no. 3, 1367–1382), HS14, JM20 (with the erratum in Ann. of Math. 195 (2022), no. 1,
  337–362), Joh17, NSV07, OS98, PWPK10, SSH06, ST04 and SW19.
- [Hat25] locators (l. 780): Definition 1.4 is Neumann convexity, (y − x)·ν(y) ≥ 0, as stated. The proof of Proposition 1.5
  uses the comparison function u(0)J₀(√λ r) − u, nodal sectors at the critical point, the unique component whose closure
  contains the connected Dirichlet set, and the Neumann condition. So "a variant of the proof of [Hat25, Proposition 1.5],
  with V(p) − ½|z − p|² in place of a multiple of a Bessel function" is accurate credit.
- DLMF: 20.2.1 (θ₁ series), 20.2.6 (quasi-periodicity), 20.5.10 (θ₁′/θ₁ − cot), 23.2.6 (σ product), 23.2.8 (ζ = σ′/σ),
  23.2.14 (Legendre) and 23.2.17 (σ quasi-periodicity) all match the formulas used. 20.2.5 only defines the lattice points;
  the zeros of θ₁ are stated in §20.2(iv) (optional O4).
- Book locators (MT01 §3.2, GrTu87 §3.2, Diestel Lemma 4.2.2, Hatcher Prop. 2B.1, GT01 Lemma 3.4 = Hopf, Arn88 Ch. 5 =
  Poincaré's theorem, Har82 Ch. IX = Hartman–Grobman, Per01 §2.7, HPS77) are standard and plausible. I could not check them
  without the books.
- No company names: the bibliography contains only publishers (not technology companies or AI labs) and journals. [Iva1]
  and [Iva2] carry the author line exactly "Curated by Paata Ivanisvili". There is no `\address`, `\email` or affiliation.

### Task 5 — build, metadata, rules, code
- 3 × `pdflatex` in `/tmp/audit2_skel` gives a clean log: no LaTeX/package warnings (the only "warning" match is the
  `infwarerr` package banner), no undefined references or citations, and no over- or underfull boxes. The output has
  25 pages. `pdftotext` of the rebuilt PDF is identical to that of the committed PDF, and the binaries differ only in
  timestamps and /ID (70 bytes). **The committed PDF is current.**
- `pdfinfo` of the committed PDF: Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Title set. In the source,
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `\hypersetup{…pdfauthor={Curated by Paata Ivanisvili},
  pdfcreator={},pdfproducer={}}`.
- l. 875 is exactly the required acknowledgment sentence (compared character by character with the task text; not
  repeated here because of the writing rule) under `\subsection*{Acknowledgments}`, immediately
  before `\begin{thebibliography}`. A case-insensitive grep for company, lab and agent names over `main.tex`, the PDF text,
  `code/` and `STATUS.md` finds nothing else. `STATUS.md` l. 13 contains the generic words "companies or software agents"
  (no name, so no rule violation; optional O6).
- Code: see "Certificates rerun" above. All three programs reproduce the stored outputs.

## Derivations beyond the verified list
The derivations in 2(a) and 2(b) below were written from the statements only (Definition 7.1, the statement of Lemma 7.2,
the statements of Lemmas 8.1, 8.2 and of Proposition 1.9 with the notation of the first paragraph of §8), before the paper's
proofs of these items were read. The comparison with the paper is added afterwards, in a separate paragraph.

### 2(a) Lemma 7.2 / Theorem 1.8(b) — own derivation
Setting: f ∈ 𝒫₁, s a loop saddle at a₀ with descending separatrices δ₁, δ₂, J = δ₁ ∪ δ₂ ∪ {s, a₀}, bulb Ω, Ω zero-free.

*Corner chart at the outlet a₀ (Lemma 7.2(a)).* Write ζ = z − a₀. Since a₀ is simple, L = f′/f = 1/ζ + h with h holomorphic
near a₀, so X = −∇U = −ζ/|ζ|² − conj(h) + z. The rescaled field Z = |ζ|² X = −ζ + |ζ|²(z − conj h) is real-analytic near a₀,
Z(a₀) = 0, DZ(a₀) = −I, and on a punctured neighbourhood its orbits are the gradient curves, with the same orientation (the
factor |ζ|² is positive). The eigenvalues (−1, −1) lie in the Poincaré domain and are non-resonant (−1 = −k has no solution
with k ≥ 2), so by Poincaré's theorem (or Hartman's C¹ linearisation in the plane) there is a diffeomorphism Ψ near a₀ with
Ψ(a₀) = 0, DΨ(a₀) = I, conjugating Z to −ζ. In the chart the gradient curves near a₀ are radii, and the disk D(0,ρ) is forward
invariant. Hence, for small ρ and N = Ψ⁻¹(D(0,ρ)): each δⱼ meets N in one terminal segment, mapped to a radius in a direction
eⱼ; e₁ ≠ e₂ because δ₁ ≠ δ₂ are distinct orbits; s ∉ N; so J ∩ N = Ψ⁻¹ of two radii. The two open sectors of
D(0,ρ) \ (two radii) are connected and disjoint from Ψ(J), and by (P2) at a point of δ₁ they lie on different sides of J.
So exactly one of them is Ψ(Ω ∩ N), of opening θ ∈ (0, 2π), and since DΨ(a₀) = I, its bounding directions are the arrival
directions of δ₁, δ₂. ∂Ω \ {a₀} = δ₁ ∪ {s} ∪ δ₂ is C^∞: away from s these are orbits of a smooth non-vanishing field, and
near s they form the local unstable manifold of a hyperbolic saddle of a real-analytic field, which is C^∞. So (Ω, a₀) ∈ 𝒟.
(The "trapping disc" point is contained in this: an orbit entering Ψ⁻¹(D(0,ρ)) stays there and terminates at a₀, so each
δⱼ crosses ∂N once.)

*Boundary value problem (Lemma 7.2(b)).* U is real-analytic on C \ 𝒵_f ⊃ Ω̄ \ {a₀} (Ω contains no zero, and the only zero on
J is a₀); ΔU = 2π Σ δ_a − 2 = −2 in Ω; on δⱼ the field ∇U is tangent, so ∂ₙU = 0, and ∇U(s) = 0; and
U − log|z − a₀| = log|f(z)/(z − a₀)| − |z|²/2 is real-analytic near a₀ (this is the "harmonic extension" point: the
singular part is exactly log|z − a₀|, no other term). So V = U|_Ω ∈ C²(Ω) ∩ C¹(Ω̄ \ {a₀}) satisfies (7.1).

*Area (Lemma 7.2(c)).* Green on Ω_ε = Ω \ D̄(a₀, ε): −2|Ω_ε| = ∫_{∂Ω_ε} ∂ₙU. On J \ D(a₀,ε) the integrand is 0. For small ε,
J crosses ∂D(a₀,ε) exactly twice (in the chart, |z − a₀| is strictly monotone along each terminal radius) and Ω ∩ ∂D(a₀,ε)
is one arc of length (θ + o(1))ε (the image of the circle in the chart has strictly increasing argument because
DΨ = I + o(1)); there the outward normal of Ω_ε is −(z − a₀)/ε and ∂ₙU = −1/ε + O(1). So −2|Ω_ε| = −θ + o(1) and
|Ω| = θ/2.

*Critical point (Lemma 7.2(d)).* This is Proposition 3.3 (= Theorem 1.8(a)); a vertex of degree one is a local maximum.

*Theorem 1.8(b).* Let f ∈ 𝒫₁ have a vertex m of degree one. By Theorem 1.4(c), the edge at m is e_s for a loop saddle s at
some a₀, m ∈ Ω (the bulb), and Ω has no zero. By (a), (b), (Ω, a₀) ∈ 𝒟 and V = U|_Ω solves (7.1), and V has the critical
point m ∈ Ω. So (Ω, a₀) does not have (H). Contrapositive: if every pair in 𝒟 has (H), no f ∈ 𝒫₁ has a vertex of degree
one, and 𝒫₁ contains a Borel set of full measure (Lemma 2.2). Only (a), (b) and Theorem 1.4(c) are needed; (c), (d) are not.

*On "the Melnikov sign".* The forward implication needs no perturbation argument at all: the counterexample to (H) is the bulb
itself. A Melnikov-type sign computation would be needed only for the converse (from a pair in 𝒟 violating (H) to a loop
saddle with a zero-free bulb with positive probability), which the paper does not claim (Remark 7.3(iv)).

Own verdict before comparison: the statements of Lemma 7.2 and Theorem 1.8(b) are true, with the proof above.

*Comparison with the paper (read afterwards, ll. 706–726).* The paper's proof is the same as mine: Y = |z − a₀|²X, Poincaré's
theorem [Arn88, Ch. 5] for the non-resonant node with linear part −I, D Ψ(a₀) = I, (P2) to select the sector; (b) and (c) as
above; Theorem 1.8(b) by exactly the contrapositive above. No Melnikov argument is used or needed. One small gap in the text:
the remark after Definition 7.1 (l. 693) derives "D ∩ ∂D(a₀,ε) is an arc of length (θ+o(1))ε, D ∩ D(a₀,ε) is connected" from
Ψ(z) = z − a₀ + o(|z − a₀|) alone; that C⁰ statement does not exclude the image of a small circle crossing a bounding ray
several times. It is the C¹ information DΨ(z) = I + o(1) (available, Ψ is C¹ with DΨ(a₀) = I; for the bulb even real-analytic)
that makes the argument of Ψ strictly monotone along small circles. Lemma 7.2(c) and Proposition 7.6 (Step "D ∩ D(a₀,r)
connected") rely on this remark, so the one-clause fix is required (see Required changes, R1). The conclusions are unaffected.

**Verdict item 2 (Lemma 7.2, Theorem 1.8(b)): VALID** (with the wording fix R1).

### 2(b) Lemmas 8.1, 8.2 / Proposition 1.9 — own derivation
Setting: f ∈ 𝒫₁, m a vertex, darts at m cyclically ordered on ∂V_η, r_b the number of sectors of the basin b at m,
deg(m) − M(m) = Σ_{r_b ≥ 1} (r_b − 1), gaps of b as defined in §8, G(e) for a loop e at m as defined in §8.

*Local picture of a loop.* Let e = e_s be a loop at m with darts d₁, d₂, C = ē. Inside V_η, K ∩ V_η is m together with the
darts, and an ascending curve that enters V_η stays there, so e ∩ V_η = d₁ ∪ d₂ and C ∩ V_η = d₁ ∪ {m} ∪ d₂, a cross-cut of
the Jordan domain V_η. So V_η \ C has two components; each lies inside or outside C, and by (P2) at a point of d₁ they lie
on different sides. Hence the darts other than d₁, d₂ split into a block x₁, …, x_p (inside C) and a block y₁, …, y_q
(outside C), with cyclic order d₁, x₁, …, x_p, d₂, y₁, …, y_q, and G(e) = {d₁, x₁, …, x_p, d₂}.

*Lemma 8.1(a).* If every dart at m lay in E, then m also has a neighbourhood W (namely V_η) with W ∩ K ⊂ E, so K ∩ E would be
open in K; it is closed (E compact) and contains m, so K ∩ E = K by connectedness (Theorem 1.4(a)). Then K ⊂ E is compact,
and by local finiteness K would have finitely many edges, contradicting Theorem 1.4(a). ✔

*Consequence: q ≥ 1.* Take E = closed disk bounded by C. Points of E \ C are interior points of E; points of C \ {m} = e are
interior points of an edge, where K coincides locally with e ⊂ E. If q = 0 every dart would lie in E. So q ≥ 1.

*Lemma 8.1(b).* Let b = B(a_out(e)). By (F4) the sectors outside C adjacent to d₁ and d₂, i.e. (y_q, d₁) and (d₂, y₁), lie in b.
The sectors (d₁, x₁), …, (x_p, d₂) (or (d₁, d₂) if p = 0) lie in the inner component of V_η \ C; b is connected, disjoint from
C ⊂ K and contains a_out outside C, so b lies outside C and contains none of them. So G(e) is a maximal block of consecutive
darts not separated by a sector of b, i.e. a gap of b. ✔ (With q ≥ 1 the two bounding b-sectors are distinct.)

*Lemma 8.1(c).* G(e) is a proper block (q ≥ 1) with at least two darts, so its two end darts are well defined, and they are
the darts of e. If G(e) = G(e′), the end darts coincide, so e and e′ share a dart, so e = e′. ✔

*Lemma 8.2.* Let ℒ_b be the set of loops e at m with B(a_out(e)) = b. By 8.1(b), (c), e ↦ G(e) is an injection of ℒ_b into
the r_b gaps of b. If it were onto, every dart would lie in some G(e), e ∈ ℒ_b, hence in E = ∪_{e∈ℒ_b} (closed disk of C(e)).
E is compact, contains m, and every point of (K ∩ E) \ {m} has a neighbourhood W with W ∩ K ⊂ E (interior points of some disk;
or interior points of some loop e, where K = e locally). This contradicts 8.1(a). So |ℒ_b| ≤ r_b − 1 (trivial if ℒ_b = ∅).
Each loop e lies in ℒ_b for exactly one b, and that b has r_b ≥ 1 by (F4); summing, ℓ(m) ≤ Σ_{r_b ≥ 1}(r_b − 1) = deg(m) − M(m). ✔

*Proposition 1.9, first claim.* Let deg(v) = 3 and let B₁ ≠ B₂ be basins with v ∈ ∂Bᵢ and ∂Bᵢ the union of exactly two closed
edges. ∂Bᵢ is connected (Theorem 1.4(a)) and has the bounded face Bᵢ, so by (P4) it contains a cycle. Connected plane
multigraphs with two edges and a cycle: (A) a bigon, two edges joining distinct vertices u, w; (B) a loop at u and an edge
uw; (C) two loops at u. In (C) Bᵢ must be the region between nested loops, and v = u carries two loops: deg(v) ≥ 4, excluded.
In (B), ∂Bᵢ contains the pendant edge only if it lies inside the loop and Bᵢ = (inside of the loop) \ (edge); if v = w, then
every edge at w lies inside the loop and is disjoint from the basin Bᵢ, so deg(w) = 1, excluded; if v = u, the third dart at
v lies inside the loop, contradicting the consequence q ≥ 1 above (equivalently the proof of Theorem 1.4(d)), excluded.
So both ∂Bᵢ are bigons with vertices v and mᵢ ≠ v, and each consists of two of the three edges at v. Two 2-subsets of a
3-set meet, so m₁ = m₂ =: m; they are different subsets, since a Jordan curve has one bounded face and B₁ ≠ B₂. So all three
edges α, β, γ at v join v to m. ✔

*Proposition 1.9, second claim.* Θ₀ = ᾱ ∪ β̄ ∪ γ̄ is a theta graph; by Euler it has 3 faces, two bounded. B₁, B₂ are connected,
disjoint from Θ₀ with boundary in Θ₀, so they are its bounded faces; label so that ∂B₁ = ᾱ ∪ β̄, ∂B₂ = β̄ ∪ γ̄, and let O be
the unbounded face. At v the third sector, adjacent to α and γ, lies in O, in a basin b₀ ≠ B₁, B₂. The basin on a fixed side
of an edge is constant along the edge (it is B(a₁(s)) or B(a₂(s))), so at m the sectors on the O-side of α and of γ lie in b₀.
B₁, B₂ contain no darts, so at m the cyclic order is α, β, γ, x₁, …, x_k with sectors (α,β) ⊂ B₁, (β,γ) ⊂ B₂, and the x's
on the O-side. k ≥ 1: otherwise every point of Θ₀ has a neighbourhood W in which W ∩ K ⊂ Θ₀, so Θ₀ = K (connected), but K has
infinitely many edges. Hence (γ, x₁) and (x_k, α) are two distinct sectors of b₀, and G* = {α, β, γ} is a gap of b₀.
G* contains no dart of a loop, so G* ∉ {G(e) : e ∈ ℒ_{b₀}}. If every other gap of b₀ were some G(e), e ∈ ℒ_{b₀}, then every
dart would lie in E′ = E ∪ (closed disk bounded by ᾱ ∪ γ̄), with E as in Lemma 8.2; E′ satisfies the hypothesis of 8.1(a)
(near v, K is the union of the three darts of α, β, γ; near interior points of the edges K is the edge; the open disk bounded
by ᾱ ∪ γ̄ is B₁ ∪ B₂ ∪ β, open). Contradiction with 8.1(a). So |ℒ_{b₀}| ≤ r_{b₀} − 2, and summing as in Lemma 8.2,
ℓ(m) ≤ deg(m) − M(m) − 1. ✔

*Consequence for Θ.* In an occurrence of Θ the vertex v is interior, so deg(v) = 3 (Lemma 4.1), and the two bigon faces are
basins bounded by exactly two edges of K (a marked face of a patch is bounded by the same edges in the patch as in K). So
deg(m) − M(m) > ℓ(m) at the vertex m joined to v, which an affirmative answer to [Iva1, Question 12.4] excludes. Θ is admissible
((T1) clear; the marked face between the outer triangle and the theta is simply connected, because the closed theta disk meets
the triangle only at m) and has no cut edge. ✔

Own verdict before comparison: Lemmas 8.1, 8.2 and Proposition 1.9 are true, with the proofs above.

*Comparison with the paper (read afterwards, ll. 814–846).* Same skeleton, with three cosmetic differences, all correct:
(a) the paper proves 8.1(a) by a last-exit argument along a path in K from a point outside E to m (K is connected and
locally finite, hence path-connected; t* = sup{t : γ(t) ∉ E}; γ(t*) = m by the hypothesis on E; then γ(tₙ) lies on a dart not
in E) — equivalent to my clopen argument; (b) 8.1(c) by nesting (e′ ⊂ int C(e) gives int C(e′) ⊂ int C(e), and the darts of e
would lie inside C(e)) instead of my "end darts of a proper block" argument; (c) in Proposition 1.9 the loop at v is excluded
by an Euler count (∂B(a_out) = C ∪ ē′ would have only the faces int C and the unbounded face, so the basin would be unbounded)
instead of my case analysis of two-edge graphs, and the bigon structure then follows directly because e₁, e₂, e₃ are not loops.
The extra gap at m is found exactly as in my derivation (G₀ = {d₁′, d₂′, d₃′}, E = D₀ ∪ closed loop disks, Lemma 8.1(a)), and
the step "some dart of m lies in Ψ" (so S₁ ≠ S₃) is the same as my "k ≥ 1". I checked every step of the written proofs:
(F3) gives V_η ∩ C(e) = d ∪ d′ ∪ {m}; the face of K on a fixed side of an edge is constant along the edge (§2.4); the gap
count r_{Φ₃} ≥ |ℒ| + 2 uses that G₀, the G(e) (pairwise distinct by 8.1(c)) and the gap of the dart outside E are distinct.
The admissibility of Θ (l. 845) is asserted without proof; it is immediate (see my derivation) — optional suggestion O1.
Remark after Lemma 8.2 (l. 830): equality deg − M = ℓ ⇔ |ℒ_b| = r_b − 1 for every b with r_b ≥ 1 — correct.

**Verdict item 5 (Lemmas 8.1, 8.2, Proposition 1.9): VALID.**
### Item 4: Proposition 7.6 / Theorem 1.8(c) — hostile line-by-line check (ll. 776–796)
Statement: (D, a₀) ∈ 𝒟, V solves (7.1), p ∈ D critical ⇒ ⟨y − p, n(y)⟩ < 0 for some y ∈ ∂D \ {a₀}.

- φ = V − V(p) + ½|z − p|²: Δφ = −2 + 2 = 0 ✔; φ ∈ C¹(D̄ \ {a₀}) ✔; φ(p) = 0, ∇φ(p) = ∇V(p) = 0 ✔; φ = log|z − a₀| + O(1) → −∞
  at a₀ ✔; ∂ₙφ = ∂ₙV + ⟨y − p, n⟩ = ⟨y − p, n⟩ ✔; so φ is a non-constant harmonic function on the Jordan domain D.
- Near p: φ = Re F, F(p) = 0, F′(p) = 0 (since ∇φ(p) = 0), F ≢ const, so F = c(z − p)^k(1 + O(z − p)), k ≥ 2; in the conformal
  coordinate ζ with F = ζ^k, {φ ≠ 0} is 2k ≥ 4 alternating sectors ✔ (there are k ≥ 2 negative sectors, used in Step 1).
- N₀ ⊃ D ∩ D(a₀, r) (connected for small r — this is the remark after Definition 7.1, see R1; φ < 0 there since φ → −∞) ✔;
  any other negative component misses D(a₀, r), so its closure misses a₀ ✔.
- Step 1: radial segments ρ₁ ⊂ S₁, ρ₂ ⊂ S₂ from p, an injective polygonal arc γ ⊂ N₀ from x₁ to x₂ (N₀ is open and connected;
  p ∉ N₀ since φ(p) = 0). Taking the last visit t₁ of γ to ρ₁ and the first visit t₂ > t₁ to ρ₂ gives a Jordan curve
  Z = [p, γ(t₁)] ∪ γ[t₁, t₂] ∪ [γ(t₂), p] ⊂ D with φ < 0 on Z \ {p} ✔. Choosing the small disk at p of radius less than
  dist(p, γ) (implicit in the text, harmless), the two parts of the disk minus the two segments are connected, disjoint from Z,
  each contains a positive sector (signs alternate, S₁ ≠ S₂) and by (P2) at a smooth point of ρ₁ they lie in different
  components of C \ Z ✔. The positive component B containing the inner positive sector is disjoint from Z, hence inside Z,
  and int Z ⊂ D because C \ D is connected, unbounded and disjoint from Z ✔. B̄ ⊂ D compact, φ = 0 on ∂B, φ > 0 in B: the
  maximum over B̄ is attained in B, contradicting the strong maximum principle ✔.
- Step 2: a negative component N ≠ N₀ containing a negative sector at p; N̄ ⊂ D̄ \ {a₀} compact, p ∈ ∂N ✔. The minimum point y
  of φ on N̄ (φ(y) < 0) is not in N (strong minimum principle, φ(p) = 0 on ∂N), not in D \ N (φ = 0 on ∂N ∩ D), so
  y ∈ ∂D \ {a₀} ✔. D ∩ D(y, r) is connected (∂D smooth at y), negative, meets N, so lies in N; φ > φ(y) in N ✔. Interior ball
  condition at y from the C^∞ boundary ✔; ∂ₙφ(y) exists since φ ∈ C¹ up to ∂D near y ✔. Hopf [GT01, Lemma 3.4] (L = Δ,
  c = 0, u = −φ, u(y) > u in N, interior sphere) gives ∂ₙ(−φ)(y) > 0, i.e. ⟨y − p, n(y)⟩ < 0 ✔ (the outer normal of N at y is
  n(y) because N = D near y).
- Star-shaped ⇒ ⟨y − p, n(y)⟩ ≥ 0: if negative, y − p points strictly into D at the C¹ boundary point y, so y + t(y − p) ∈ D for
  small t > 0, and the segment [p, y + t(y − p)] ⊂ D would contain y ∉ D ✔. Convex ⇒ star-shaped about every point ✔.
- Theorem 1.8(c) (l. 795): Lemma 7.2(a), (b) put (Ω, a₀) in 𝒟 with V = U ✔; Lemma 7.2(d) gives a critical point, so Ω is not
  convex ✔; "the distance to a₀ is not nonincreasing along both separatrices" is Corollary 7.5(a) with c = a₀, i.e. it comes
  from Proposition 7.4, not from 7.6 ✔. I also checked Proposition 7.4 and Corollary 7.5 (item 3 of STATUS, not assigned to me):
  ΔΠ_q = −4 Re q′ ✔; Π_q ≥ 0 on δ₁ ∪ δ₂, Π_q(s) = 0, Π_q bounded below at a₀ (→ +∞ in the second case of (3), by compactness
  of Ā and the direction statement of the remark after Definition 7.1) ✔; the ε log(|z − a₀|/R) device and the minimum
  principle give Π_q ≥ 0 ✔; Π_q(p) = 0 and the strong minimum principle force Re q′ ≡ 0, q = iκz + d ✔; real-analyticity on the
  connected set C \ 𝒵_f, discreteness of 𝒵_f and a₀ ∈ 𝒵_f force rotations about a₀, contradicting nondegeneracy at p ≠ a₀ ✔.
  The final sentence (θ ≥ π allows only c = a₀ and no d) ✔. Item 3: VALID.
- Attribution: the Neumann-convexity remark and the "variant of the proof of [Hat25, Proposition 1.5]" credit (l. 780) are
  appropriate. I confirmed both locators in the arXiv version of [Hat25] (arXiv:2409.03908); see Task 4.
- Special case check: the disk of Remark 7.3(ii) is convex, so has (H); indeed ∇V₀ = 0 ⇔ (t − 2)(t² − 1) = 0 for z = t a₀,
  giving only −a₀ ∈ ∂D and 2a₀ ∉ D̄ — consistent.

I found no error. **Verdict item 4 (Proposition 7.6, Theorem 1.8(c)): VALID.**

## Required changes
All six are local. None changes a statement of the paper. Line numbers refer to `main.tex` md5 11120c19….

**R1 (l. 693, the remark after Definition 7.1): incomplete justification.** The remark claims that D ∩ ∂D(a₀,ε) is an arc of
length (θ+o(1))ε and that D ∩ D(a₀,ε) is connected. It derives this from Ψ(z) = z − a₀ + o(|z − a₀|) alone. That C⁰
statement does not prevent the image of a small circle from crossing a bounding ray of Σ(A) several times. The claim is true
because Ψ is C¹ with DΨ(a₀) = I. Lemma 7.2(c) (area θ/2) and the proof of Proposition 7.6 (N₀ ⊃ D ∩ D(a₀,r) connected) use
this remark.
- Replace "this follows from $\Psi(z)=z-a_0+o(|z-a_0|)$." with: "this follows from $\Psi(z)=z-a_0+o(|z-a_0|)$ and
  $D\Psi(z)=I+o(1)$ as $z\to a_0$: for small $\eps$ the argument of $\Psi(a_0+\eps e^{it})$ has $t$-derivative $1+o(1)$,
  so it is strictly increasing, and $\Psi(\partial D(a_0,\eps))$ meets each of the two rays bounding $\Sigma(A)$ exactly
  once."

**R2 (l. 442): stray constant.** ν₂ appears nowhere else in the paper.
- Replace "Finally, the constants $\nu_1$ and $\nu_2$ in the proof of Theorem~\ref{thm:soft} below are chosen, and then
  $\eps$." with "Finally, the constant $\nu_1$ in the proof of Theorem~\ref{thm:soft} below is chosen, and then $\eps$."

**R3 (l. 415, Step 1, and l. 461, proof of Lemma 5.2(c)): the Gronwall estimate is used outside N′.** (5.1) is stated, and
the C¹ convergence X_f → X_g is available, only on N′ = N_η \ ⋃ int D_a (the closed 2η-neighbourhood of X_g minus the zero
disks), or more generally on compact sets E ⊂ D(0,R₀+1) without zeros of g (l. 408). In case (c), the forward g-orbit of
p_{s,j} must reach y_{s,j}, with dist(y_{s,j}, X_g) > 3η. That point lies outside N_η, and since η < 1/2 it need not even
lie in D(0,R₀+1).
- Step 1: replace "Choose $\eta\in(0,\frac12)$" with "Choose $\eta\in(0,\frac14)$". Replace "contains a point
  $y_{s,j}$ with $\dist(y_{s,j},X_g)>3\eta$" with "contains a point at distance more than $4\eta$ from $X_g$; let
  $y_{s,j}$ be the first point of $\delta_j(s)$, starting from $s$, at distance $4\eta$ from $X_g$, and let $A_{s,j}$ be
  the compact arc of $\delta_j(s)$ from $s$ to $y_{s,j}$. It lies in the closed $4\eta$-neighbourhood of $X_g$, hence in
  $D(0,R_0+1)$, and contains no zero of $g$." Later uses of dist(y_{s,j}, X_g) > 3η remain true.
- Proof of Lemma 5.2(c): replace "By \eqref{eq:gronwall}," with "By \eqref{eq:gronwall}, applied in case~(b) on $N'$
  and in case~(c) on a compact neighbourhood $N''\subset D(0,R_0+1)\setminus\cZ_g$ of $A_{s,j}$ (on which $X_f\to X_g$ in
  $C^1$),". The conclusion "passes within η of y_{s,j}" then gives a point at distance > 3η > 2η, as needed.
- (Alternatively, keep η < 1/2 and enlarge R₀ so that X_g together with all the arcs A_{s,j} lies in D(0,R₀).)

**R4 (l. 500): missing reason, though the claim is true.** "The vertex $p_\infty$ has degree one, so it lies on the
boundary of exactly one face of $\Gamma_g^+$, namely the face that contains $\infty$". The arcs λ₁, …, λ_k are not
confined to D(0,R), so the reader needs a reason why p_∞ is not enclosed.
- After "namely the face that contains $\infty$" insert: "(each of $\lambda_0,\dots,\lambda_k$, extended into the disks
  $D_m$, is a cut edge of $\Gamma_g^+$, since it joins two different components when it is added; so every cycle of
  $\Gamma_g^+$ is a cycle of $\Gamma_g\subset D(0,R_0)$, and $p_\infty$ lies inside no cycle; a vertex of a connected
  finite plane graph that lies inside no cycle lies on the boundary of the face containing $\infty$; the cycles of
  $\Gamma_f^+$ lie in $D(0,R_0+1)$)".
- Alternatively, at l. 498, choose λ₁, …, λ_k ⊂ D(0,R), and choose λ₀ ⊂ D(0,R) except for a final radial segment
  [Rω, p_∞] with p_∞ = R′ω, R′ > R. Then the ray {tω : t ≥ R′} meets Γ_g^+ and Γ_f^+ only at p_∞.

**R5 (l. 282, proof of Lemma 2.3): statement false as written.** "A face whose boundary meets $e$ meets the two components of
$D(p,\rho)\setminus e$" fails whenever the two sides of e lie in different faces.
- Replace "meets the two components of" with "meets one of the two components of" (each of these components lies in a
  single face for small ρ).

**R6 (§1 l. 124 and §5): one symbol for two objects.** `X_g` denotes the compact set ⋃_{a∈F} closure(B_g(a)) (Theorem 1.5)
and also the vector field −∇U_g (§2 l. 239 writes X for the field). Both uses occur in the same paragraph at l. 385
("$X_g(z)=-k/\overline{(z-b)}+O(1)$ … and $X_g$ contains no zero of $g$ other than the points of $F$").
- Rename the set, e.g. to $W_g$, at its occurrences: ll. 124, 128, 382, 385 (second occurrence), 391, 408 (first
  occurrence, "$X_g\subset D(0,R_0)$"), 415 (all three), 456, 465, 471, 473.
- Keep $X_g$ and $X_f$ for the fields: ll. 385 (first), 408 (others), 410, 423, 426, 430, 433, 439, 445, 447.

## Optional suggestions
- **O1 (l. 845).** "It is admissible" (Θ) is asserted without proof. Add: "(T1) is clear, and the marked face between the
  triangle and the theta is simply connected because the closed disk bounded by the theta meets the triangle only at $m$."
- **O2 (l. 830).** "which is the case $\ell(m)\ge1$" is imprecise: [Iva1, Lemma 7.5(iii)] gives deg(m) − M(m) ≥ 1 when
  ℓ(m) ≥ 1, which is Lemma 8.2 only when ℓ(m) = 1. Suggest: "which gives $\deg(m)-M(m)\ge1$ whenever $\ell(m)\ge1$."
- **O3 (proof of Proposition 7.6, Step 1).** Say explicitly that the disk around p used to compare the two parts of
  D(p,·) \ (ρ₁ ∪ ρ₂) has radius less than dist(p, γ). This is implicit, and the argument is correct.
- **O4 (l. 588).** The zeros of θ₁ are stated in [DLMF, §20.2(iv)]; 20.2.5 only defines the lattice points. Cite
  "\cite[\S20.2(iv)]{DLMF}" there, or "20.2.5 and §20.2(iv)".
- **O5 (`code/constants.txt`).** The stored output contains shell timing lines that the program does not print. This is
  harmless; regenerate the file without them for exact reproducibility.
- **O6 (`STATUS.md` l. 13).** "The only mention of companies or software agents …" names nothing, so it does not violate the
  writing rule. A neutral phrasing such as "The only acknowledgment line is the required last line before the
  bibliography" avoids the topic altogether.

## Re-review (round 1)
Version checked: `main.tex` md5 d61296e397c14a767cc92e4972ea05ec (971 lines), `main.pdf` md5 16e0ddf2c1b32644e2eeed12c7da96ab
(25 pp.), compared with the audited `main.tex` md5 11120c19…. I read `REVISIONS.md`, `AUDIT_paper_1.md` (now allowed) and
`STATUS.md`. Date: 2026-12-07, about 07:20 UTC. Scratch work: `/tmp/audit2_rr`; at most 2 cores; no git write command.

Exactly 28 lines of `main.tex` changed, all inside existing lines: ll. 124, 128, 282, 351, 353, 377, 382, 385, 391, 408, 415,
442, 456, 461, 465, 471, 473, 498, 500, 570, 588, 631, 642, 656, 694, 787, 830, 843. Each change is listed in `REVISIONS.md`.
`code/` is unchanged since the audited version.

### 1. My required changes R1–R6
- **R1 (l. 694): applied correctly.** The remark now uses Ψ(z) = z − a₀ + o(|z − a₀|) and DΨ(z) = I + o(1). The added clause is
  also correct. The argument of Ψ(a₀ + εe^{it}) is strictly increasing with total increase 2π, so the Jordan curve
  Ψ(∂D(a₀,ε)) is a polar graph r(φ)e^{iφ}, r continuous and positive, and its interior is star-shaped with respect to 0. Ψ maps
  D ∩ D(a₀,ε) onto the part of that interior in Σ(A), a union of radial segments over the interval A, which is connected. It
  maps D ∩ ∂D(a₀,ε) onto an arc of t-length θ(1 + o(1)).
- **R2 (l. 442): applied.** Only ν₁ remains; ν₂ occurs nowhere.
- **R3 (ll. 415, 461), reconciled with audit 1's R5: applied correctly.** I checked the argument step by step.
  - Step 1 now takes η ∈ (0, 1/4). If δ_j(s) does not end at a zero in F, it has a point at distance more than 4η from 𝓑_g,
    so the first point y_{s,j} at distance exactly 4η is well defined. The arc from s to y_{s,j} lies in the closed
    4η-neighbourhood of 𝓑_g ⊂ D(0,R₀), hence in D(0,R₀+1) because 4η < 1. It is a finite-time piece of a gradient curve, so
    it contains no zero of g.
  - In the proof of Lemma 5.2(b),(c), p_{s,j} comes before y_{s,j} on δ_j(s), because the arc from s to p_{s,j} lies in
    Q_s ⊂ D(s,η). The arc A from p_{s,j} to y_{s,j} (in case (b), to z₁ ∈ int D_a ∖ {a}) is compact, zero-free and contained
    in D(0,R₀+1). So it has a compact neighbourhood N″ ⊂ D(0,R₀+1) ∖ 𝒵_g on which X_f → X_g in C¹ (l. 408) and X_g is
    Lipschitz.
  - The Gronwall estimate (5.1) at l. 408 is stated for an arbitrary set, so it applies on N″. Let T be the time along A. For
    κ and |p − p_{s,j}| small (the latter through ν in (S)), the f-orbit stays within dist(A, ∂N″) of A up to time T. So it
    stays in N″ and ends within any prescribed distance of the endpoint of A.
  - In case (b) the f-orbit then enters D_a and terminates at a(f) by (Z). In case (c) it passes within η of y_{s,j}, so at
    distance more than 3η > 2η from 𝓑_g. That is the unchanged statement of Lemma 5.2(c), and its only use (l. 481, leaving
    U_η) needs only distance more than η.
  - The new symbols y_{s,j}, A and N″ occur only at ll. 415 and 461 and clash with nothing in §5.
- **R4 (ll. 498, 500): applied with audit 1's construction instead of my cut-edge argument; correct.**
  - λ₀ starts at a point of a circle ∂D_m on the boundary of the unbounded component W of the complement of
    Γ′ ∪ λ₁ ∪ … ∪ λ_k. It runs in W to the first point R₁ω of {|z| = R₁}, a circle inside W because
    Γ′ ∪ λ₁ ∪ … ∪ λ_k ⊂ D(0,R₁), and then radially to p_∞. Every point before R₁ω has modulus below R₁, and the modulus
    increases along the radial part. So |z| < |p_∞| for every other point of Γ′ ∪ λ₀ ∪ … ∪ λ_k.
  - The ray {tp_∞ : t > 1} misses Γ_g ⊂ 𝓑_g ⊂ D(0,R₀), Γ_f ⊂ closure(U_η) ⊂ D(0,R₀+η) (Lemma 5.3), the added arcs in the
    disks D_m, and all λ_l. Together with ∞ it is a connected set in one face of Γ_g⁺, and also of Γ_f⁺, and p_∞ lies in its
    closure. So the unique face at the degree-one vertex p_∞ is the face containing ∞, in both graphs.
- **R5 (l. 282): applied correctly.** The text now says the face meets one of the two components of D(p,ρ) ∖ e for some p ∈ e
  and small ρ, so it is one of the faces on the two sides of e.
- **R6 (l. 124 and §5): applied correctly.** The set is now 𝓑_g at every occurrence I listed: ll. 124, 128, 382, 385, 391,
  408, 415 (three), 456, 465, 471 and 473. The new text adds five more occurrences: two at l. 415, two at l. 461 and one at
  l. 500. Every remaining X_g and X_f denotes a vector field (ll. 385, 408, 423–447, 461), and \mathcal B has no other use.

### 2. Audit 1's required changes as applied
- **R1 (l. 353, the edges at m_in): correct.** A separatrix that ascends from m ∈ Ω stays in Ω, because Ω is invariant. Its
  saddle t is either s, in which case the separatrix is σ_in, or a saddle in Ω whose edge lies in Ω. So the darts at m in K
  and in H correspond, and deg(m) = deg_H(m) = 1.
- **R2 (l. 377, Remark 4.3): correct.** Γ₀ is now required to have no isolated vertices, and a finite subgraph of K is
  defined as a finite union of closed edges with the vertices on it. The added hypothesis weakens the remark.
- **R7 (l. 631, concavity): correct.** From φ(β) = tanh β − 4Σ d_n sinh(2nβ) − 2β/κ² (l. 629),
  φ″(β) = −2 tanh β/cosh²β − 16Σ n² d_n sinh(2nβ), which is negative for β > 0 because d_n > 0. Since d_n ~ pⁿ with
  p = e^{−π√3}, the series and its termwise derivatives converge locally uniformly exactly for |β| < π√3/2 ≈ 2.72. That range
  contains [0, b₀], b₀ = π/(2√3) ≈ 0.907, and it is also the range of validity of (6.1).
- **R8 (ll. 642, 656, Lemma 6.7): correct.**
  - The lemma now requires p₁, …, p_k to be pairwise incongruent modulo Λ, which makes the zeros simple. The proof is
    unchanged, and periodicity does not need the new hypothesis.
  - The only application is at l. 656: g_△ with p = c(1+τ)/6, k = 2 and A = 2π. There the hypothesis is checked: 2p =
    c(1+τ)/3 ∉ Λ, because 1 and τ are linearly independent over ℝ and 1/3 ∉ ℤ.
  - `code/cert_tilings.py` cites Lemma 6.7 only for the quasi-period formula, which is unchanged.
- Audit 1's R3, R4, R5 and R6 coincide with my R6, R2, R3 and R4 (part 1 above).

### 3. Optional changes
- Applied; all are correct, and none adds a mathematical claim:
  - audit 1 O2 (l. 570): A* = {z̄ : z ∈ A}, used consistently.
  - audit 1 O5 (l. 351): "as in the proof of Theorem 1.4(c)" is the right reference.
  - my O1 (l. 843; I had cited it as l. 845): the new justification is correct. The two faces bounded by two edges are Jordan
    domains. The third marked face has a connected complement in the sphere: the closed exterior of the triangle together with
    the closed disk bounded by the two outer edges from m to v, two connected sets meeting at m. So the face is simply
    connected, which is (T2). Every edge lies on a cycle, so there is no cut edge.
  - my O2 (l. 830), O3 (l. 787), O4 (l. 588) and O6 (`STATUS.md` l. 13) are applied as I suggested.
- Declined with reasons in `REVISIONS.md`: audit 1 O1, O3, O4 and O6, and my O5. All were optional, and the reasons are
  acceptable.
- No new mathematical claim was added. The only changed statements are Lemma 6.7 and Remark 4.3, each gaining a hypothesis,
  which weakens them. The new sentences at ll. 353, 694 and 843 justify existing claims, and I checked each of them.
- `STATUS.md` is accurate: the md5 line, the table rows, and the counts of seven optional suggestions applied and five
  declined.

### 4. Build, metadata and writing rule
- Three pdflatex passes of the revised `main.tex` in `/tmp/audit2_rr/build` exit with code 0. The log has no warnings, no
  undefined references or citations, and no over- or underfull boxes. The output has 25 pages and 507363 bytes.
- The committed `main.pdf` is current. It has the same size and identical pdftotext output, and the binaries differ only in
  CreationDate, ModDate and /ID.
- pdfinfo shows Author "Curated by Paata Ivanisvili", empty Creator and Producer, and the correct title. The folder contains
  no auxiliary files.
- Writing rule: I scanned `main.tex`, the PDF text, `STATUS.md` and `REVISIONS.md` case-insensitively for names of companies,
  labs, products and agents and for email domains. The only hit is the required acknowledgment line, which is unchanged
  (l. 875) and is still the last line before the bibliography. `STATUS.md` (since its first version) and `REVISIONS.md` name
  the DOI registration agency. It is a not-for-profit registry, not a technology company or AI lab, so I do not count this as
  a violation.

### Optional remarks (not required)
- l. 408: the Gronwall estimate is stated for "a set N′", the letter later fixed for N_η ∖ ⋃ int D_a (l. 415). Writing "a set
  N" there would make "applied on N″" at l. 461 read more naturally.
- l. 588: DLMF §20.2(iv) gives the zero set of θ₁. Simplicity follows from (6.1), through the term cot u, together with
  20.2.6, or from the product 20.5.1. This is not an error; the old locator did not give simplicity either.
- `STATUS.md` l. 128 says that only Lemma 6.7 gains a hypothesis; Remark 4.3 gains one too, as `REVISIONS.md` ll. 20–22 says.
  Writing "the DOI metadata" instead of the agency's name in `STATUS.md` and `REVISIONS.md` would remove any doubt about the
  writing rule.

### Verdict (round 1)
**PASS.** All required changes of both audits (my R1–R6, audit 1's R1–R8) are applied correctly. The optional changes are
correct, no new mathematical claim was added, and the build, metadata and writing rule check out. No required change remains.
