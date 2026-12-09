# AUDIT_paper_2 — paper/barker-larman-planar

- Paper: `main.tex` / `main.pdf`, "The planar Barker–Larman problem: rigidity near odd discs and rigorous
  near-counterexamples" (14 pp.), commit 85bca35a.
- md5 checked at the start (2026-12-09 00:53 UTC): `main.tex` 223c85047ad12b5d3bc52fdf6c812cda, `main.pdf`
  f9ac0ddbc2a026a9514dbe8662a3fda4 — both match the brief and `STATUS.md`.
- Paper auditor 2, **independent of paper audit 1 (not read)**: `AUDIT_paper_1.md` and `code_audit1/` were not opened.
- **Status: COMPLETE** (2026-12-09, 00:53–01:26 UTC)
- **Verdict: PASS WITH FIXES.** There are 4 required fixes (H1–H4), all wording, credit or labelling, and 5
  optional suggestions (S1–S5).
  - No main result is false.
  - Theorems A–C, Lemma 6.2, Corollary E and the paragraph after Proposition 7.1 were re-derived and are correct.
  - Theorem D was fully reproduced: all twelve certificates, the independent δ = 0.08 check, and my own
    130–160-digit chord evaluations.

Scratch files: `code_audit2/` (small scripts and .txt outputs). All builds and reruns were done in /tmp copies
(`/tmp/a2build`, `/tmp/a2code`); nothing in the repository was written except this file and `code_audit2/`.

## A. Build, metadata, author line, acknowledgment

- Fresh build of a copy of `main.tex` in `/tmp/a2build`: four passes of
  `timeout 900 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, every exit status 0.
- Final `main.log`: no `Warning`, no undefined references or citations, no overfull or underfull boxes, no
  "Rerun" request (the only hits for these words are package banners and `rerunfilecheck` reporting that `main.out`
  has not changed).
- The fresh PDF is 480234 bytes, like the committed one. It differs from `main.pdf` in 66 bytes, all inside
  `/CreationDate`, `/ModDate` and `/ID`. After masking those three entries the two files are byte-identical.
- `pdfinfo`: 14 pages, Letter, Title = the paper's title, Author "Curated by Paata Ivanisvili", Creator and
  Producer empty, Subject and Keywords empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no affiliation, address or e-mail
  (`main.tex` l. 50). The same string is the PDF Author field.
- Acknowledgment: one unnumbered `\subsection*{Acknowledgment}` with one sentence, just before the bibliography
  (l. 542–543). It is the only place in `main.tex` that names software agents or their makers. The other software
  named is open-source numerical software (Python, NumPy, Arb/FLINT/python-flint, mpmath; §6.3–6.5 and the
  bibliography), which is allowed. See also F.

**A: PASS.**

## B. Literature, quotation, credit

### B.1 The problem, quoted verbatim
- Source text `data/pdf/P137.txt` (md5 0efd9c163344140c9ad9479d14f9649b), l. 1153–1158, §7 "Some open
  questions" (l. 1130), page 22 (running head at l. 1136). The paper's quote (§1.1, l. 64–68) agrees word for
  word with the source, from "Problem 5. ([BL])." to "… even in a small neighborhood of the unit ball." (pdftotext
  renders ≠ as "6="). The survey's reference [BL] is Barker–Larman, Discrete Math. 241 (2001) 79–96 (l. 1164–1166),
  which is the paper's [BL01].
- The location "[ANRY23, Section 7, Problem 5; p. 22 of the authors' preprint]" is correct. The survey says that it
  attributes each problem to "the earliest known to us source", so naming [BL] as the source is right.
- `problems/N116-…/problem.tex` (md5 96cc703204e490e726e65a52767034d1) has the same quotation.

### B.2 Barker–Larman 2001, read in full
`STATUS.md` (item 6) and §1.5 of the paper say that the full text of [BL01] was not consulted. It is accessible
(Elsevier open archive; Semantic Scholar lists it as open access). I obtained and read a full-text extraction of the
article (all sections, Theorems 1–5, Lemmas 1–3, references). What it says, and how the paper's attributions
compare:

| [BL01] | content | paper | check |
|---|---|---|---|
| Conjecture 2 (p. 81) | K₁, K₂, L convex, L ⊂ int K₁ ∩ int K₂; equal (n−1)-volumes on all hyperplanes supporting L ⇒ K₁ = K₂; then "we treat only the special case in which L is a Euclidean ball" | §1.1 "posed the question in every dimension, for sections by hyperplanes tangent to a ball" | correct |
| chord map, coordinates | x(θ, r) = (cos θ, sin θ) + r (sin θ, −cos θ) and T(θ, r) = (θ + 2 tan⁻¹(l(θ) − r), l(θ) − r) | Lemma 2.2(e), same coordinates as the paper's x(θ, s) | correct ("Barker–Larman's chord map") |
| Theorem 1 | constant chords on the supporting lines of B ⇒ K is "a unique multiple of B" | §1.2 item 1 "a disc concentric with it" | correct |
| Lemma 1 | all polygons inscribed in K with edges supporting B have the same number N(K) of vertices | §1.2 item 2 | correct |
| Lemma 2 | K ≠ M, B ⊂ int K ∩ int M, equal chords on all supporting lines of B ⇒ N(K) = N(M), even. The proof: "The method used was proposed by C.A. Rogers"; T preserves a measure (Jacobian 1 in conjugate coordinates); the lens D between the two boundaries over [0, θ₀] must overlap one of its images, else the region between the boundaries would have infinite measure; so the end points of the lens are fixed by T^k, D is T^k-invariant, and since x ∈ M∖K ⇒ T(x) ∈ K∖M, k is even | §1.2 item 2, §1.5, Lemma 2.2(e), Theorem A | correct: chord map, area preservation and parity are theirs, and the Rogers credit is accurate. Their proof gives N(K) = N(M) "since T leaves both ∂K and ∂M invariant"; equality of the full rotation numbers and the count of N components are indeed implicit only. "Theorem A reproves and slightly extends their Lemma 2" is fair |
| Theorem 2 | equal chords on the supporting lines of every (1 − ε′)B, 0 ≤ ε′ ≤ ε ⇒ K₁ = K₂ | §1.2 item 3 | correct |
| Theorem 3 | ∂K₁ ∩ B and ∂K₂ ∩ B single points, equal chords ⇒ K₁ = K₂ | §1.2 item 2 | correct |
| Theorem 4 | j-planes supporting B, 1 ≤ j ≤ d − 2 ⇒ K = M | §1.2 item 3 "codimension larger than 1" | correct |
| Theorem 5 | d odd, a countably infinite set of radii ⇒ K = M; "It would certainly be interesting to find counterexamples when d is even" | §1.2 items 3 and 5 ("who had proved it in odd dimensions") | correct |

So every statement the paper attributes to [BL01] agrees with the full text. The phrase "we could not consult its full
text, and the statements we attribute to [BL01] follow the summaries cited above" (§1.5) is now out of date; see
fix H1. The zbMATH review Zbl 0999.52002 (fetched through the zbMATH API) agrees with the full text on the planar
results.

### B.3 Other literature cited
- [FRSY26] arXiv:2610.10229v1 (Fish, Ryabogin, Sun, Yaskin, 7 Oct 2026), downloaded: §1 says "The following problem,
  posed by Barker and Larman [7], remains open even in the plane." — the quotation and the date ("October 2026") are
  right. Theorem 6.2 (a = min over u of min{ρ_K(u), ρ_L(u)}; T ⊂ (−a, a) infinite with an accumulation point in
  (−a, a); n ≥ 2) matches the "Many distances" item; a equals the radius of the largest centred ball in K ∩ L, as the
  paper says. §6: "Barker and Larman proved that, when n is odd, … They also asked whether the corresponding result
  holds in even dimensions" — matches.
- [HR26] arXiv:2605.00299v1 (Haddad, Ryabogin): "Despite its simple formulation this problem remains open in general."
  — quoted correctly. Its §1 gives the Santaló attribution (n = 2, C₂ a centred ball; also spherical convex bodies in
  S²) and the three Barker–Larman variants exactly as §1.2 states them. Theorem 1 (symmetric bodies of revolution in
  R⁴, constant area A, arithmetic condition on (1/π) arctan((3A/(4π))^{1/3})) matches the "Higher dimensions" item.
- [Had26] arXiv:2609.10257v2 (Haddad): "a 1-parameter family of symmetric convex bodies of revolution", sections of
  area within c|λ − λ₀|^{N+1} of λ, "The convergence of the inner power series when N → ∞ (which is left open)". The
  paper's description (approximate counterexamples to the ball version, symmetric bodies of revolution, convergence
  left open, a formal solution) is correct.
- [YZ17] §1 (arXiv:1509.08174): "a body K in R² all of whose sections by lines supporting a disk have the same length,
  must itself be a disk; see [1]" — matches "as recalled in [YZ17, §1]". [Yas11], [Mat26] titles and venues checked
  through Crossref.
- The "unrefereed 2026 preprint" claiming an exact counterexample in R³ to the ball version exists: S. Chen, "A
  counterexample to the Barker–Larman problem in dimension three", version 1 of 15 Nov 2026, identifier 2611.00442v1 on
  a preprint server other than arXiv (arXiv's 2611.00442 is an unrelated paper). Its abstract claims an
  origin-symmetric non-spherical body of revolution in R³ with the section data of a centred ball. The paper describes
  it correctly but does not cite it (suggestion S2).
- DOIs: all nine DOIs of the bibliography resolve through the doi.org handle API (responseCode 1); a made-up DOI
  returns 100 (not found) as a control. Crossref metadata (title, authors, journal, volume, pages) agree with every
  entry: ANRY23 (pp. 445–468, 2023), BL01 (241, 79–96, 2001), Ham82 (7, 65–222), Joh17 (66, 1281–1292), KH95, Mat26
  (Canad. Math. Bull., 2026), MKC09, Yas11 (349, 647–655; online 2010), YZ17 (220, 763–790). The three arXiv entries
  match the arXiv API (titles, authors).

### B.4 Own search
Web and arXiv searches (Barker–Larman, tangent chords, planar, 2026) found nothing newer on the planar question. Items
not in the paper: Yaskin–Yaskina, Adv. Appl. Math. 71 (2015), 174–189 (dimension 3, one body a ball, under an
equal-volume assumption; cited by [HR26] and by the R³ preprint), and, cited only by the R³ preprint, two unpublished
"Manuscript" preprints of 12 Oct 2026, one claiming exact counterexamples to the ball version in every dimension
≥ 4, the other claiming that Haddad's formal four-dimensional series has zero radius of convergence. None of these
concerns the planar problem, so the paper's "open" status is unaffected; see suggestions S2–S3. Barker's 1997 UCL
thesis contains the same planar material as [BL01].

### B.5 Credit
The credit paragraph (§1.5) is accurate: the chord map, its area preservation and the parity are Barker–Larman's
(with Rogers credited by them for the area argument); Lemma 2.2(a)–(d) is standard; Theorem C(iii) is the classical
linearization; the last sentence of Theorem A is known in substance. The novelty claims (Theorem C(ii) for general
bodies, Theorem B(b)–(c), the certified planar near-counterexamples and Corollary E) are plausible: [BL01] has only
the parity, and nothing in [FRSY26], [HR26], [Had26], [YZ17] or my search does any of these.

**B: PASS with one required fix (H1, the "could not consult" sentence) and suggestions S2–S3.**

## C. Independent re-derivation of the theory

I re-derived every step from the statements, with pen and paper, before comparing with the paper's write-up. I did
not use the upstream proofs except to confirm what had been checked.

### C.1 §2: Lemma 2.1, (R1)–(R3), Lemma 2.2
- Lemma 2.1: u(θ) + tan a·v(θ) = sec a·u(θ − a) (direct expansion), so |x(θ, s)|² = 1 + s² and the polar angle is
  θ − arctan s; a point with |x| > 1 lies on L_θ iff θ ≡ φ ± arccos(1/|x|). Correct. The identity
  x(θ, −s) = x(θ + 2 arctan s, s), used in (c) and (e), follows from it.
- (R1)–(R3) are the standard facts of [KH95, Ch. 11] (rotation number; periodic points iff rational, all of least
  period N; unique invariant measure for irrational rotation number), cited by content.
- (a) A chord through the interior point u(θ); points strictly inside are interior, endpoints on ∂K; upper and lower
  semicontinuity of r_K as written. Correct.
- (b) Each y ∈ ∂K has |y| > 1, hence a unique representation x(θ, s) with s > 0, and then s = r_K(θ); a continuous
  bijection from S¹ onto ∂K is a homeomorphism. Correct.
- (c) Q_K(θ) lies on L_{θ'}, θ' = θ + 2 arctan r̃_K(θ), with parameter r̃_K(θ) > 0, so r_K(θ') = r̃_K(θ). A
  continuous lift of a circle homeomorphism with σ̂(θ + 2π) = σ̂(θ) + 2π is injective on R (if σ̂(a) = σ̂(b) then
  b = a + 2πk and k = 0), hence increasing; σ̂⁻¹ = id − 2 arctan r_K; c ≤ σ̂ − id ≤ π − c gives rot ∈ (0, ½) as
  a real number. Correct.
- (d) P_K′ = (r_K′ − 1)v + r_K u ≠ 0 (u′ = −v, v′ = u). The converse by the implicit function theorem: the tangent
  line at a C¹ boundary point is the unique supporting line, and L_{θ₀} contains the interior point u(θ₀), so
  ⟨γ′, u(θ₀)⟩ ≠ 0; the local solution stays on the branch P_K by connectedness since P_K ≠ Q_K. Correct.
- (e) T_ℓ is a fibrewise reflection followed by a fibrewise translation, both measure-preserving by Fubini; ι is a
  homeomorphism onto R² ∖ B; ι(T_ℓ(θ, r)) = x(θ, −(ℓ − r)); on the graph of r_K it is (σ_K θ, r_K(σ_K θ)). Correct.
  The coordinates and the map are literally those of [BL01, eq. (2)].

### C.2 Theorem A (rotation number and parity)
- Sign lemma: on L_θ and on L_{θ′} the same point y = Q₁(θ) = P₁(θ′) is tested against K₂, and Lemma 2.2(a) gives
  "y ∈ int K₂ ⟺ r̃₁(θ) < r̃₂(θ) ⟺ r₁(θ′) < r₂(θ′)" and the same with ≤; so the three-valued signs agree.
  Correct, for any two bodies of 𝒦 (equal chords are not used).
- Lemma 3.2: correct (Lemma 2.2(a) applied to K₂, then (b)).
- Step 1 (b): r̃ᵢ = ℓ − rᵢ gives r̃₁ − r̃₂ = −d. Correct.
- Step 2: d ≢ 0, and a sign change between θ and σ₁θ gives a zero, so Z ≠ ∅; σᵢ(Z) = Z; σ̂₁ = σ̂₂ on the lift of
  Z and both preserve it, so the orbits from a point of Z coincide and the rotation numbers (as real numbers, both
  lifts being id + 2 arctan r̃ᵢ) are equal. Correct.
- Step 3: ι(D) = (int K₁∖K₂) ∪ (int K₂∖K₁); T(D) ⊂ D and T⁻¹(D) ⊂ D as written (ℓ − s > 0 because r̃ᵢ > 0). The
  sets D_I are open, connected (homeomorphic to I × (0, 1)), disjoint and cover D, so they are its components; the
  boundary point (θ, r₁(θ)) of D_I is mapped to (σ₁θ, r₁(σ₁θ)), so T(D_I) = D_{σ₁(I)}. Finite total measure and
  |D_I| = ∫_I |d| > 0 force σ₁^m(I) = I. Correct.
- Step 4: an orientation-preserving homeomorphism mapping an arc onto itself fixes its endpoints (it cannot swap
  them); by (R2) the endpoints have least period N, N | m, and σ₁^N(I) = I, so m = N; alternation along
  I, σ₁(I), …, σ₁^N(I) = I gives N even; rot ∈ (0, ½) excludes N = 1, 2. The N arcs σ₁^j(I) are distinct, the N
  gaps between them each contain a point of Z, and a connected subset of Z cannot meet two gaps. Correct; this also
  covers the case where I is the circle minus one point.
- Comparison with [BL01, Lemma 2] (read in full, B.2): the area preservation, the return of a lens, the fixed end
  points and the parity are theirs; equal rotation numbers, alternation for every θ and both maps, and the
  component count are the paper's additions. "Reproves and slightly extends" is accurate.

**Theorem A: correct.**

### C.3 Theorem B (boundary intersections near odd discs)
- (a) ‖r̃_K − tan β‖ ≤ η because r̃_K = r_K∘σ_K; |σ̂(θ) − θ − 2β| ≤ 2η since arctan is 1-Lipschitz; telescoping
  gives |σ̂^k(θ) − θ − 2kβ| ≤ 2kη, so |rot − β/π| ≤ η/π. Correct.
- (b) rot(σ_{K₁}) = p′/N with N even forces p′ odd, so p′q − pN is odd, in particular non-zero, and
  |p′/N − p/q| ≥ 1/(qN); with (a), N ≥ π/(qη); then Theorem A(c). Correct. (The case p′q − pN = 0 is exactly what
  is excluded by q odd; for q even the bound fails, consistent with Remark 4.1 and Theorem C(iii).)
- (c) ∂K₁ ∩ ∂K₂ is homeomorphic to the zero set of ρ₁ − ρ₂, a non-zero trigonometric polynomial of degree ≤ d with
  at most 2d zeros, so at most 2d components, while (b) gives at least π/(qη) > 2d. Correct.
- Remark 4.1: correct.

**Theorem B: correct.**

### C.4 Theorem C (first-variation kernel)
- (i) φ_t = id − 2 arctan R(t, ·) = σ̂_t⁻¹ is C¹ in (t, s) with ∂_sφ₀ > 0; the implicit function theorem gives a C¹
  solution s(t) of φ_t(s) = θ, and injectivity of φ_t identifies it with σ̂_t(θ) (no continuity in t needed).
  ∂_tσ̂_t(θ) = 2h(σθ)σ′(θ)/(1 + r(σθ)²); with 2r′/(1 + r²) = 1 − φ₀′ and φ₀′(σθ)σ′(θ) = 1 the chain rule gives
  h + (h∘σ)σ′. I redid the computation: correct.
- (ii) σ_*μ = −μ for μ = h dθ by the substitution φ = σθ; hence σ_*|μ| = |μ|, σ²_*μ = μ, μ(S¹) = 0.
  Irrational case: push-forward by a bijection preserves the Jordan decomposition, so μ^± are σ²-invariant, hence
  multiples of the unique invariant probability; μ(S¹) = 0 gives μ = 0. Rational case: on each component J of
  S¹ ∖ Fix(σ^N) the fundamental domains [x_k, x_{k+1}) have equal |μ|-measure, so |μ|(J) = 0; then
  ∫f dμ = ∫f∘σ^N dμ = (−1)^N ∫f dμ. For N even, h ≠ 0 forces the open set {h ≠ 0} into Fix(σ^N). The converse
  construction: I checked the identity h(σθ)σ′(θ) = −h(θ) on each σ^j(J), j ≤ N − 2 (chain rule), at j = N − 1
  (uses (σ^N)′ = 1 on J₀ and N even), and off the invariant union. Correct.
- (iii) Multiplier 1 + e^{2imβ}; zero iff 2mp/q is an odd integer; q odd: never (q | m forces 2mp/q even); q = 2q′:
  p odd and m an odd multiple of q′. Correct.

**Theorem C: correct.**

### C.5 Lemma 6.2 (new write-up; convexity from the polar curvature)
- w = 1/ρ gives w + w″ = (ρ² + 2ρ′² − ρρ″)/ρ³ = κ̃/ρ³ > 0 (I recomputed w″ = −ρ″/ρ² + 2ρ′²/ρ³).
- g = w − λ solves g + g″ = w + w″ with g(φ₀) = g′(φ₀) = 0, so g(φ) = ∫_{φ₀}^{φ} sin(φ − ψ)(w + w″)(ψ) dψ, and the
  integrand has the sign of φ − φ₀ on 0 < |φ − φ₀| ≤ π (sin(φ − ψ) > 0 on the open interval of integration); by
  2π-periodicity g > 0 off φ₀ + 2πZ. Correct.
- ⟨t u(φ), n₀⟩ = t λ(φ) (⟨u(φ), u^⊥(φ₀)⟩ = sin(φ − φ₀)). K ⊂ H₀ (tλ ≤ tw ≤ 1 for 0 ≤ t ≤ ρ) and t u(φ₀) ∉ H₀ for
  t > ρ(φ₀), so K = ∩ H₀ is convex, compact, with 0 inside, radial function ρ and boundary γ(R); |γ′|² = ρ² + ρ′².
  The supporting line {⟨x, n₀⟩ = 1} passes through γ(φ₀) and meets K only there (ρλ < 1 off φ₀; points with
  λ ≤ 0 are harmless), so ∂K contains no segment. Correct and complete. This proof is different from the
  turning-number argument accepted upstream; both are standard.

### C.6 Lemmas 6.1, 6.3–6.6 and the certificate logic (Steps 1–7)
- Lemma 6.1: R_α u(θ) = u(θ + α), R_α v(θ) = v(θ + α) (v(θ) = u(θ − π/2)); central symmetry gives π-periodicity.
  Correct.
- Lemma 6.3: the ray in direction φ = θ − arctan s meets L_θ at x(θ, s), of modulus sec(θ − φ); solutions of
  ρ cos(φ − θ) = 1 in (θ − π/2, θ + π/2) are exactly the two chord endpoints, sorted by the sign of s. Correct.
- Lemma 6.4 (interval Newton): the sign flip g ↦ −g leaves 𝒩 unchanged; |g(p, θ)| < m₁ε gives a sign change on
  Φ; the mean value theorem places the zero in 𝒩. Correct. The code (`root_enclosure`) builds Φ = p ± 2^{−(P−38)},
  evaluates g at the exact midpoint with θ as a ball and g′ on Φ × Θ, and requires 𝒩 ⊂ int Φ.
- Lemma 6.5: the conditions exclude both branch cuts on U (a neighbourhood of U by periodicity and compactness);
  f∓ map U into U and are λ-Lipschitz on the convex strip; Banach fixed points, uniform limits of holomorphic
  iterates; for real θ the geometric endpoints are fixed points, so they coincide; ℓ = E(a) + E(b). The extension
  is 2π- (here π-) periodic by uniqueness of the fixed points. Correct.
- Lemma 6.6: contour shift gives |f̂_k| ≤ M_f e^{−s′|k|}; aliasing I_n f = Σ f̂_k e^{ik̃τ}, error ≤ 2Σ_{|k|>N}|f̂_k|.
  Lebesgue sum: assigning each node to the side on which it is within π, the nearest node on each side contributes
  ≤ 1 and the k-th further one (distance ≥ 2πk/n, k ≤ N) ≤ 1/(2k), since |sin(ξ/2)| ≥ |ξ|/π. So
  Σ|L_j| ≤ 2 + H_N. Correct.
- Steps 1–7: Step 2 reduces to [0, π/2] by evenness and π-periodicity of ρ and κ̃ (κ̃ is even because ρ′ is odd);
  Step 3 is exact rational arithmetic; Step 5 checks the branches (θ − a, b − θ ∈ (0, π/2)) as Lemma 6.3 requires;
  Step 6 covers [0, π] × [−t, t] with enlarged boxes; Step 7 applies Lemma 6.6 to f(τ) = D(τ/2) with s′ = 2s. The
  strip half-widths actually used are the binary64 values of s and t, consistently in the check and in the tail;
  this is immaterial. Cosmetic: in Step 4, "By Lemma 6.1, ρ_{R_{π/2}K}(φ) = ρ(φ − π/2)" — Lemma 6.1 is about r and
  ℓ; the radial identity is immediate from the definition (suggestion S5).

### C.7 Corollary E (new; not seen by the upstream verifiers)
- K₁ = K_{δ,256} and K₂ = R_{π/2}K₁, δ ∈ {0.08, 0.12, 0.2, 0.25}, are centrally symmetric, strictly convex, with
  real-analytic boundary (Theorem D; rotation preserves all three) and 1.2B ⊂ 1.20012B ⊂ K ⊂ 1.70212B ⊂ 2B (Table 1;
  the bodies with δ = 0.3, 0.35 have r_in < 1.2 and are correctly left out). Then
  g ≤ ‖ρ₁ − ρ₂‖ ≤ ω(‖ℓ₁ − ℓ₂‖) ≤ ω(ε_{δ,256}). The four displayed inequalities use g = 0.15999, 0.23999, 0.40020,
  0.49943 (Table 1, rounded down to 0.1599, 0.2399, 0.4002, 0.4994). Correct.
- Arithmetic: 0.1599·(2.44·10⁻⁹⁰)^{−1/4} = 4.05·10²¹ > 4·10²¹ (and δ = 0.08 gives the largest of the four Hölder-¼
  bounds: 5.9·10²⁰, 3.5·10¹⁷ and less for the others); 0.1599/2.44·10⁻⁹⁰ = 6.55·10⁸⁸ ≥ 6.5·10⁸⁸;
  0.4994·ln(1/1.82·10⁻⁵⁹) = 67.55 > 67.5, and δ = 0.25 is indeed the best of the four for C/log(1/ε) (33.0, 47.3,
  66.1, 67.5). Correct.
- The class of Corollary E is larger than the constructor's (strict convexity instead of a curvature margin), which
  makes the hypothesis stronger and the corollary formally weaker, as `STATUS.md` item 3 says; it follows from
  Theorem D as stated, and §1.5 says "Corollary E follows directly from Theorem D". **No relabelling needed.**

### C.8 Proposition 7.1 (†) and the paragraph after it (unaudited upstream)
- Proposition 7.1(a): s∘σ = −s (Theorem A(b)), hence s∘σ⁻¹ = −s, and ∫ s(θ)h(σθ)σ′(θ) dθ = −∫ s h. (b):
  s(θ + π/2) = −s(θ) from r_{K₂} = r_{K₁}(· − π/2) and π-periodicity. Correct.
- The paragraph after it, re-derived: Λ(f) = ∫ s f dθ is bounded on C^k and H^k (s ∈ L^∞), and Λ ≠ 0 on the target
  space Y = {f : f(θ + π/2) = −f(θ)}: a mollification s_ε of s stays in Y (convolution commutes with translation)
  and Λ(s_ε) → ∫ s² > 0. So ker Λ ∩ Y is a closed hyperplane of Y containing the range of DF(K). If A: Y → X is
  bounded and injective with ‖I − A DF(K)‖ < 1, then A DF(K) is invertible, A is onto, hence an isomorphism (open
  mapping theorem), and DF(K) = A⁻¹(A DF(K)) is onto Y — a contradiction. So a Newton–Kantorovich scheme that
  needs ‖I − A DF‖ < 1 on a ball containing the solution is impossible. **Correct and elementary.** It needs the
  exact solution to have C¹ boundary (stated) and K ≠ R_{π/2}K (stated). Its labelling is addressed in H2: it rests
  on the (†) Proposition 7.1 but is not marked.
- Remark 7.2 (†): the wave-packet lower bound for h ↦ h∘σ₁ − h∘σ₂ and the use of A being an isomorphism are
  sound as stated, and the remark is restricted to the fixed-space scheme with a Lipschitz bound.

### C.9 Items marked (†) and other audit-only material
- Marked (†) (`\auditonly`): Remark 6.8, Proposition 7.1, Remark 7.2, Remark 7.3 — matching `STATUS.md` item 1.
  Other audit-only material is labelled in words: Problem L*₂'s thirteen δ = 0.2 truncation levels ("checked only by
  the adversarial audit and not part of Theorem D"), the heuristic scale in Remark 7.4 ("checked by the adversarial
  audit only"), §8 item 5 ("adversarial audit only"), and Remark 7.4 itself ("not used anywhere"). Nothing in
  Theorems A–D or Corollary E uses any of them. Not marked: the paragraph after Proposition 7.1 (H2).
- Remark 6.8 (†), which I also checked: Blaschke selection; the radial-versus-Hausdorff Lipschitz bound about
  p = u(θ) (B(p, r₀ − 1) ⊂ K ⊂ B(p, R₀ + 1)) gives the constant 2(R₀ + 1)/(r₀ − 1) per chord function and
  4(R₀ + 1)/(r₀ − 1) for ε. The three numerical minima follow from Table 1 (δ = 0.08: r_in 1.33797 ≥ 1.2,
  g ≥ 0.1599; δ = 0.2: g = 0.40020 ≥ 0.4002; δ = 0.35: r_in 1.13634 ≥ 1.1, r_out 1.84434 ≤ 2, g 0.68846 ≥ 0.6884).
  Correct.

### C.10 Remark 7.4 (numbers only; the heuristic itself is labelled audit-only)
- e^{−3π/(4δ²)} = 10^{−159.9} at δ = 0.08 ("about 10⁻¹⁶⁰").
- At δ = 0.2, 0.25, 0.3 and 0.35 the scale is 10^{−25.6}, 10^{−16.4}, 10^{−11.4} and 10^{−8.4}. The certified ε_{δ,256}
  lie 46.2, 42.4, 44.2 and 38.7 orders below it ("38–46 orders").
- The drop factors and slopes are in D.5. Correct.

**C: PASS. Theorems A, B, C, Lemma 6.2, Corollary E and the paragraph after Proposition 7.1 are correct; one
labelling fix (H2).**

## D. The computer-assisted Theorem D

### D.1 Rerun of the twelve certificates
- Fresh copy of `code/` in /tmp; `bash run_certificates.sh` (two lanes, `timeout 900 nice -n 10`, as shipped). All
  twelve runs exit with status 0, in 7.1–115.4 s each (δ = 0.2, M = 128 fastest; δ = 0.35, M = 256 slowest) and
  3 min 15 s in total, on a machine shared with other jobs. §6.5 says 6.6–108 s and about three minutes:
  consistent.
- Every logged line agrees with the shipped `code/logs/` except the timing fields: inputs, library versions
  (Python 3.12.3, python-flint 0.9.0, FLINT 3.6.0), the bounds of Steps 2–7, and the final ε.

### D.2 Tables 1–3 against the logs
- `code_audit2/check_tables.py` parses Tables 1–3 from `main.tex` and compares every entry with the rerun logs,
  with directed rounding: lower bounds (r_in, κ, g, min|ρ|_U, min Re(1 − ρ⁻²)) must not exceed the logged enclosure;
  upper bounds (r_out, λ, sup|Im α|, sup|E|, M_D, max_j|D(θ_j)|, the tail, ε) must be at least the ball's upper end.
  It also checks the headers (N, s, t, P), M_D = 4 sup|E|, s + sup|Im α| ≤ t, and that (2 + H_N)·max_j|D(θ_j)| + tail
  recombines to at most the stated ε in every row. Output `code_audit2/check_tables.txt`: **0 failed checks**
  (smallest margin 1 − λ: 0.0028 at δ = 0.2; smallest min|ρ|_U: 1.1250; smallest min Re: 0.2098).
- The data files: c₂ is exactly the binary64 value of δ (`δ always means c₂ = fl(δ)`), all frequencies even,
  0 ≤ k ≤ M; the other coefficients have 92 (M = 128) or 148 (M = 256) significant digits.

### D.3 Code against the paper (Steps 1–7)
I read `code/rigorous_defect.py` line by line against §6.3.
- Every check raises an exception (no `assert`).
- Interval Newton has the radius 2^{−(P−38)} and the strict interior test of Lemma 6.4.
- Step 5 checks the branch conditions.
- Step 6 uses 300 × ⌈2t/(π/300)⌉ boxes, each enlarged by 0.1 %, covering [0, π] × [−t, t].
- M_D = 4 sup|E|. The tail is 4M_D e^{−2s(N+1)}/(1 − e^{−2s}), and ε = (2 + H_N)·max + tail, all in ball arithmetic.
- Step 3's Σ|c_k| is exact rational arithmetic.

I found no discrepancy. The only trusted component is the ball-arithmetic library.

### D.4 The independent check (§6.4)
- `bash run_independent.sh iv` in a fresh copy (two cores, nice 10): 17 min on the shared machine (§6.5: about 14
  min). All ten logs (two global, four Arb, four mpmath-iv) agree with the shipped logs except the timing fields.
- Results, matching §6.4 to every printed digit:
  - M = 256: sup|D| ≤ 2.7214516·10⁻⁹¹ ± 1.3·10⁻⁹⁹ (Arb) and ≤ 2.721449962·10⁻⁹¹ (mpmath); |D| ≥ 2.7174334·10⁻⁹¹ at
    j = 1577, θ = 3155/4096 = 0.770263671875.
  - M = 128: ≤ 3.7629180·10⁻⁵⁸ ± 4.0·10⁻⁶⁶ and ≤ 3.762917996·10⁻⁵⁸; |D| ≥ 3.7620759·10⁻⁵⁸ at
    θ = 3181/4096 = 0.776611328125.
  - Largest remainder 3.933·10⁻¹⁰⁵ < 4·10⁻¹⁰⁵.
  - Global bounds: min ρ ≥ 1.33797753917, max ρ ≤ 1.49796830216, κ̃ ≥ 1.3999355, sup|α′| ≤ 0.14093630,
    ρ(0) − ρ(π/2) = 0.15999015725786396653 ± 2.4·10⁻²¹. These match the rounded values printed in §6.4.
- Coverage: 805·2⁻⁹ = 1.5723 ≥ π/2 and 1609·2⁻¹¹ = 0.78564 ≥ π/4. The reduction to [0, π/4] uses that D is even and
  π/2-antiperiodic. That holds because r̃_K(θ) = r_K(−θ) for an even ρ, and r_{R_{π/2}K} = r_K(· − π/2) (Lemma 6.1)
  with π-periodicity. Correct.
- The phase-2 blind reconstruction's brief named the M = 128 file by mistake; that report certified both bodies and
  labels each bound by body, and the ten-log comparison confirms the labels.

### D.5 Own high-precision spot check (`code_audit2/spot_check.py`, outputs `code_audit2/spot_d*_M*.txt`)
- Method, deliberately different from both certificates:
  - The unknown is the tangent length s itself: r_K(θ) is the root s > 0 of ρ(θ − arctan s)² = 1 + s², and r̃_K(θ)
    is the root of ρ(θ + arctan s)² = 1 + s² (Lemma 2.1).
  - ℓ_{R_{π/2}K} is computed from the rotated radial function ρ(φ − π/2) directly, with no symmetry identity.
  - ρ and ρ′ are summed term by term from the decimal coefficients; Newton's method runs from a float start.
  - mpmath at 160 digits (M = 256) and 130 digits (M = 128). Final residuals are ≤ 2.5·10⁻¹⁶⁰ and ≤ 2.5·10⁻¹³⁰.
  - Points per body: 24 uniform random θ on [0, 2π) (seeded), a 64-point grid on [0, π/4], and for δ = 0.08 the two
    largest nodes of the independent check.
- Point check against the independent certificate (δ = 0.08). My values agree with the independent enclosures to
  ten digits:

  | body | θ | my D(θ) | independent check |
  |---|---|---|---|
  | M = 256 | 0.770263671875 | −2.71743337212·10⁻⁹¹ | ≥ 2.717433372·10⁻⁹¹ |
  | M = 256 | 0.391357421875 | −2.2789654333·10⁻⁹¹ | ≥ 2.278965433·10⁻⁹¹ |
  | M = 128 | 0.776611328125 | 3.76207591752·10⁻⁵⁸ | ≥ 3.762075918·10⁻⁵⁸ |
  | M = 128 | 0.380126953125 | −3.42045968443·10⁻⁵⁸ | ≥ 3.420459684·10⁻⁵⁸ |

- All twelve bodies: the largest |D| I found, against the certificate's node maximum (log, (iv-a)) and ε of
  Table 1:

  | δ | M = 256: mine / log nodes / ε | M = 128: mine / log nodes / ε |
  |---|---|---|
  | 0.08 | 2.7174·10⁻⁹¹ / 2.7160·10⁻⁹¹ / 2.44·10⁻⁹⁰ | 3.7621·10⁻⁵⁸ / 3.7582·10⁻⁵⁸ / 3.29·10⁻⁵⁷ |
  | 0.12 | 3.1177·10⁻⁸⁷ / 3.1009·10⁻⁸⁷ / 2.79·10⁻⁸⁶ | 3.6568·10⁻⁵⁶ / 3.7671·10⁻⁵⁶ / 3.30·10⁻⁵⁵ |
  | 0.20 | 1.9655·10⁻⁷³ / 1.9659·10⁻⁷³ / 1.80·10⁻⁷² | 1.0776·10⁻⁴³ / 1.1056·10⁻⁴³ / 9.42·10⁻⁴³ |
  | 0.25 | 1.9280·10⁻⁶⁰ / 1.9885·10⁻⁶⁰ / 1.82·10⁻⁵⁹ | 2.4303·10⁻³⁴ / 2.4715·10⁻³⁴ / 2.15·10⁻³³ |
  | 0.30 | 2.8057·10⁻⁵⁷ / 2.8395·10⁻⁵⁷ / 2.87·10⁻⁵⁶ | 1.8166·10⁻³⁵ / 1.8280·10⁻³⁵ / 1.77·10⁻³⁴ |
  | 0.35 | 9.0848·10⁻⁴⁹ / 9.2061·10⁻⁴⁹ / 9.79·10⁻⁴⁸ | 1.0915·10⁻²⁸ / 1.0946·10⁻²⁸ / 1.11·10⁻²⁷ |

  Every sampled |D| is below ε, by a factor of about 9–10. Every sampled maximum is within 4 % of the certificate's
  node maximum, so the true suprema are close to the node maxima, as Remark 6.7 says. The gap to ε is the factor
  2 + H_N ≈ 8.5–10.6 (N = 380, …, 3000).
- Sanity samples (2000 points, 30 digits; not rigorous), all consistent with Table 1:
  - ρ(0) − ρ(π/2) = 0.1599902, 0.2399952, 0.4002050, 0.4994312, 0.5884319, 0.6884655;
  - min ρ = 1.337978, 1.302643, 1.237252, 1.200128, 1.169261, 1.136344;
  - max ρ = 1.497968, …, 1.824810, below r_out, which is the cruder Σ|c_k|;
  - min κ̃ = 1.40172, 1.15606, 0.74096, 0.52416, 0.51277, 0.30596.
- Remark 7.4's coefficient slopes: least squares of log|c_k| over 128 ≤ k ≤ 256 gives −0.4813 (δ = 0.2) and −0.3471
  (δ = 0.35), i.e. "about −0.48 and −0.35". The defect drops e^{−0.5346·128} (δ = 0.2) and e^{−0.3608·128}
  (δ = 0.35) between M = 128 and M = 256 follow from Table 1: ln(9.42·10⁻⁴³/1.80·10⁻⁷²)/128 = 0.5346 and
  ln(1.11·10⁻²⁷/9.79·10⁻⁴⁸)/128 = 0.3608. Correct.

### D.6 The δ = 0.08 scope
The paper states accurately that the independent check covers only the two δ = 0.08 bodies: §1.4 (after Table 1),
§1.5 ("for the two bodies with δ = 0.08, by an independent re-certification"), the title of §6.4, and §6.5. §1.5
also says correctly that the adversarial audit reran the six M = 256 certificates and only read the logs of the six
M = 128 ones (hostile phase 2, §1 and §3.4). **Accurate; no fix needed.**

**D: PASS. Theorem D is reproduced in full (twelve certificates, the independent check, my own point
evaluations); no fix needed.**

## E. Consistency and claims

**Openness is stated consistently.**
- The question is called open in the abstract ("The question itself remains open"), §1.1, after Theorem B ("which
  remains open"), §7 ("we do not know whether an exact solution exists near them") and §8 item 1.
- L*₁ and L*₂ carry the labels "[tame right inverse; open]" and "[uniform truncation; open]", and §8 item 2 calls
  them "two routes".

**Near-counterexamples are never called counterexamples.**
- The title, the heading of Theorem D and the title of §6 say "near-counterexamples"; "ε-counterexample" does not
  occur.
- Theorem D states every quantity.
- Remark 6.8 says that "No finite list of bodies with ε > 0 can show that the minimum vanishes", and the discussion
  after L*₂ says that finitely many truncation levels prove nothing.

**Numbers agree throughout.** The figures 2.44·10⁻⁹⁰, 9.79·10⁻⁴⁸, 0.1599, 0.688, 1.3379, 1.498, 2.73·10⁻⁹¹ and
2.717·10⁻⁹¹ agree among the abstract, §1.4, Tables 1–3, Remark 6.7, §6.4, Corollary E, Remark 6.8 and §7. The
statements of Theorems A–C in the abstract and §1.4 match their proofs, with one exception (H3).

**Problems found.**
1. §7, first paragraph: "states two open problems, each of which would give a counterexample". This is an
   overclaim for L*₁: the discussion after L*₁ says that L*₁ gives a counterexample only together with an a
   posteriori Nash–Moser theorem with explicit constants and a certified Sobolev bound for the defect. → **H4.**
2. Abstract: "the difference of the two tangent-length functions changes sign along every orbit". This is false
   for orbits in the common zero set Z, which is non-empty and invariant; Theorem A(b) is stated correctly with a
   three-valued sign. → **H3.**
3. Remark 7.4 calls the decay "substantial, but not conclusive, evidence" for exact solutions and then says it is
   "equally compatible with an obstruction below the levels reached". These are in tension: an observation equally
   compatible with both hypotheses is no evidence for either. The hedging is adequate, so this is optional
   (**S4**).

**E: PASS with fixes H3, H4.**

## F. Name scan

- **Scope.** `main.tex`, the text of `main.pdf` (pdftotext), every file in `code/` and `STATUS.md`. Searched for
  about forty company, lab and product names, generic terms for software agents, and e-mail addresses
  (case-insensitive regular expressions).
- **Result.** One line of `main.tex` matches, l. 543, the required acknowledgment line (just before the
  bibliography), and the same line in the PDF text. Nothing in `code/` or `STATUS.md` matches, and there is no
  e-mail address anywhere.
- **Author line and metadata.** The author line is "Curated by Paata Ivanisvili" (l. 50 and the PDF Author field;
  the even-page running heads repeat it). PDF Creator and Producer are empty.
- **Software named.** The software named in the paper, the code and `STATUS.md` is the open-source numerical
  libraries of the certification and Python, which is permitted.
- **This report and the scratch files** contain no company names and no e-mail addresses (checked at the end).

**F: PASS.**

## G. `STATUS.md`, item by item

- **Target, source and quotation:** correct. `P137.txt` md5 matches; Problem 5 is at l. 1153–1158 and the running
  head "22" at l. 1136 (B.1).
- **Answer scope "PARTIAL (modest)":** consistent with the paper.
  - The `AUDIT.md` md5 matches.
  - The three quoted openness statements are in the paper verbatim.
- **Paper:** 14 pp. and both md5s are correct; `main.pdf` is 480234 bytes. The author macro, pdfinfo, the hyperref
  options (`hidelinks, hypertexnames=false`, `\pdfsuppressptexinfo=-1`) and the clean four-pass build are confirmed
  (A). The acknowledgment and software statement is confirmed (F). `code/README.md` gives only "x86-64".
  Numbering, the (†) macro and the structure all match.
- **Bibliography:** confirmed in B.3 (nine DOIs, three arXiv entries, FRSY26 Theorem 6.2, Had26).
- **Results table:** each row matches what I re-derived (C) and reran (D).
  - The **Corollary E** row cites the verifiers of the constructor's Corollary 2. That corollary has a smaller class
    (a curvature margin instead of strict convexity).
  - An estimate assumed on the paper's larger class restricts to the smaller one. Hence Corollary 2 implies
    Corollary E, and the upstream check (hostile phase 2, §3.4, arithmetic 4.05·10²¹, 6.56·10⁸⁸ and 67.5) carries
    over.
  - I also checked Corollary E directly (C.7). The row is fair.
- **"Not from the source files":**
  - The paragraph after Proposition 7.1 is correct (C.8).
  - The slopes −0.48 and −0.35 are reproduced (D.5).
  - Lemmas 6.2–6.6 are correct (C.5, C.6).
- **Fixes applied:** spot-checked in the text and all present.
  - F1 is in Lemma 2.2(d) and F2 is (R1)–(R3) by content.
  - F3 is the hypothesis of Theorem C(i), F4 is in §1.5 and F5 is in Remark 7.3.
  - T-a is `check()`/`raise`, T-b is line (v) of every log, and T-c means no "ε-counterexample".
  - The Proposition 11 scope fix is in Remark 6.8.
  - Proposition 7.1 is stated as "not onto".
  - Remark 7.2 carries its restrictions, and L-a to L-d are present.
- **Certification rerun:**
  - `code/` is 576 KB, and `md5sum -c MD5SUMS` passes for all 49 entries.
  - The twelve data files are byte-identical to the constructor's `code_A/` files.
  - Five of the independent scripts are byte-identical to the reconstructor's; `blcert.py` differs only in its
    loader, which accepts both formats and refuses mixed files.
  - The diff of `rigorous_defect.py` against the original changes only the documentation, `raise` for `assert`,
    the exact Σ|c_k| line (v), the version line and the output-path argument. The computations are unchanged; the
    zero-coefficient test now uses exact decimals.
  - Versions, run times and agreement of the logs are confirmed (D.1, D.4). The output md5s contain timing fields,
    as noted there.
- **Tables:** directed rounding and recombination are confirmed (D.2).
- **Flagged items:**
  1. Correct. The four (†) items are marked. The paragraph after Proposition 7.1 is now checked (C.8) but is still
     unlabelled → H2.
  2. Correct. Lemma 6.2's new proof is complete (C.5). Hostile phase 2, §3.3 item 3, is the turning-number argument.
  3. Correct (C.7, and the implication above).
  4. Correct, and stated accurately in the paper (D.6).
  5. Correct. Blind phase 2's verdict section records the mix-up; the labels are confirmed (D.4).
  6. **Outdated.** I read the full text of [BL01] (B.2). The attributions in §1.2 are correct. However, Lemma 2 of
     [BL01] states explicitly that N(K₁) = N(K₂) and that this number is even. So the rationality of the rotation
     numbers and the equality of their denominators are explicit there, not "may be implicit" → H1.
  7. Correct. Hostile phase 2, §3.4 (l. 190), checks "14, 46, 42, 44, 38 orders". Remark 7.4 labels the heuristic
     scale as audit-only, and its numbers check out (C.10).
  8. Correct. `constructor_A.md` §6 has Prop 5(c) with checks through δ¹¹ (l. 11, 198, 357). All three items are
     labelled audit-only or numerical in the paper.
- **Checksums:** all upstream report md5s, `NOTE.md`, `ROLES.md`, `problem.tex`, `P137.txt` and the original
  `rigorous_defect.py` match.

**G: accurate, except item 6, which is resolved by this audit (H1).**

## H. Fixes

### Required fixes (4)
Each old string occurs exactly once in `main.tex` (checked with a fixed-string search).

**H1. §1.5, l. 170: credit to [BL01], now checked against its full text.**

Lemma 2 of [BL01] reads "N(K) and N(M) are equal and even" (with N(K) = −1 if no Poncelet polygon exists). So the
rationality of the rotation numbers and the equality of their denominators are explicit there. The hedge "may be
implicit … could not consult" is no longer accurate.

- Old:
  `The chord map of Lemma~\ref{lem:chart}(e), its area preservation and the parity of $N$ in Theorem~\ref{thm:A}(a) are due to Barker and Larman \cite{BL01}, who credit the area argument to C.~A.~Rogers; Theorem~\ref{thm:A} reproves and slightly extends their Lemma~2, and the rest of Lemma~\ref{lem:chart} is standard. The equality of the rotation numbers and the count of $N$ components may be implicit in their proof; we could not consult its full text, and the statements we attribute to \cite{BL01} follow the summaries cited above.`
- New:
  `The chord map of Lemma~\ref{lem:chart}(e) and its area preservation are due to Barker and Larman \cite{BL01}, who credit the area argument to C.~A.~Rogers. Their Lemma~2 states that in a counterexample $N(K_1)=N(K_2)$ and that this number is even; this is the rationality of the rotation numbers, the equality of their denominators and the parity of $N$ in Theorem~\ref{thm:A}(a). Theorem~\ref{thm:A} reproves and slightly extends their Lemma~2, and the rest of Lemma~\ref{lem:chart} is standard. The equality of the rotation numbers themselves and the count of $N$ components are implicit in their proof, which shows that a lens between the two boundaries returns to itself under the chord map and that its points alternate between $K_1\setminus K_2$ and $K_2\setminus K_1$.`

**H2. §1.5, l. 172, and §7, l. 498: label the paragraph after Proposition 7.1.**

The paragraph is correct (C.8). But it is deduced from the (†) Proposition 7.1, it was not checked by any upstream
pass, and it is unmarked. Under the paper's own convention it would read as doubly verified.

- Old (l. 172):
  `Statements and remarks marked~\auditonly{} were checked by the adversarial audit only. They are included for orientation, and nothing else in the paper depends on them.`
- New:
  `Statements and remarks marked~\auditonly{} were checked by the adversarial audit only, except the paragraph after Proposition~\ref{prop:coker}, a short deduction from that proposition that was checked only in the final audits of this paper. They are included for orientation, and nothing else in the paper depends on them.`
- Old (l. 498): `The function $s$ is bounded and not identically zero.`
- New: `\auditonly{} The function $s$ is bounded and not identically zero.`

**H3. Abstract, l. 55: two phrases.**

The first is literally false for orbits in the common zero set Z, which is non-empty and σ-invariant; Theorem A(b)
uses a three-valued sign. The second keeps the abstract's credit consistent with H1.

- First phrase.
  - Old: `the difference of the two tangent-length functions changes sign along every orbit,`
  - New: `the sign of the difference of the two tangent-length functions alternates along every orbit of either Poncelet map,`
- Second phrase.
  - Old: `the parity of $N$ is due to Barker and Larman.`
  - New: `that the rotation numbers are rational with a common even denominator is due to Barker and Larman.`

**H4. §7, first paragraph, l. 470: overclaim about L*₁.**

The discussion after Problem L*₁ says that L*₁ alone does not give a counterexample.

- Old: `and states two open problems, each of which would give a counterexample.`
- New: `and states two open problems that describe routes to a counterexample: a solution of Problem~\ref{prob:L2} would give one, and a solution of Problem~\ref{prob:L1} would give one together with an a posteriori Nash--Moser theorem with explicit constants and a certified Sobolev bound for the defect.`

### Optional suggestions
- **S1 (§1.2, first two bullets).** Now that [BL01] has been read, its own numbering could replace "as summarized
  in …":
  - the disc case is their Theorem 1;
  - the single-touching-point result is their Theorem 3 (the statement of their section "A ball on the boundary",
    between Theorems 2 and 4; its label is lost in the text extraction I used);
  - N(K) comes from Lemmas 1–2;
  - the annulus variant is Theorem 2;
  - odd dimensions and codimension larger than one are Theorems 4–5.
- **S2 (§1.2, last bullet).** The "unrefereed 2026 preprint" claiming an exact counterexample in R³ could be cited
  with its identifier (2611.00442v1, on a preprint server other than arXiv), so that readers can find it.
- **S3 (§1.2 and Remark 7.3).**
  - Consider citing Yaskin–Yaskina (2015) among the special classes (B.4).
  - Next to "a formal solution to all orders" (Remark 7.3) and the comparison with [Had26], add a caution that
    formal solvability to all orders does not imply convergence; Haddad leaves convergence open.
- **S4 (Remark 7.4, l. 528).**
  - Old: `It is equally compatible with an obstruction below the levels reached.`
  - New: `It is also compatible with an obstruction below the levels reached.`
  - This matches "substantial, but not conclusive".
- **S5 (§6.3, Step 4, l. 391).** "By Lemma~\ref{lem:rot}, $\rho_{R_{\pi/2}K}(\varphi)=\rho(\varphi-\frac\pi2)$":
  Lemma 6.1 is about r and ℓ, and the radial identity is immediate from the definition of R_{π/2}K. Replace
  "By Lemma~\ref{lem:rot}," with "By definition of $R_{\pi/2}$,".

## Verdict

**PASS WITH FIXES**: 4 required fixes (H1–H4), all wording, credit or labelling; 5 optional suggestions (S1–S5).

- No main result is false.
- Theorems A, B and C, Lemma 6.2, the new Corollary E and the paragraph after Proposition 7.1 were re-derived
  independently and are correct.
- Theorem D was reproduced in full: twelve certificates rerun identically and Tables 1–3 consistent with the logs.
  The independent δ = 0.08 check was rerun identically, and my own 130–160-digit chord computation is below every ε
  and matches the independent node values to ten digits.

## Confirmation round (revision 1)

- **Revision 1:** commit de9887a4. md5 checked: `main.tex` cdf6d9ce3069251b363ef6e4fdf99d07 and `main.pdf`
  805227a83ba791cc14f51b66c2f0260e both match; 14 pp.
- **Independence:** still independent of paper audit 1; I did not open `AUDIT_paper_1.md` or `code_audit1/`. I read
  `REVISIONS.md`, as instructed. The round-1 text of this file was committed unchanged (md5
  50cd69a84c3721c98454598911d3e5ab, as cited in `REVISIONS.md`).
- **Method:** text diff only, `git diff --word-diff 85bca35a de9887a4 -- paper/barker-larman-planar/main.tex`.
  - Exactly the twenty lines listed in `REVISIONS.md` changed (20 insertions, 20 deletions; 565 lines in both
    revisions), and every hunk is one of R1–R7 or O1–O16.
  - No theorem statement changed. Inside lettered environments only the heading of Corollary E and the opening
    words of Problem L*₂ changed.
- **Status: COMPLETE** (2026-12-09, 01:51–01:58 UTC).

### (a) The required fixes H1–H4
- **H1 (§1.5, l. 170): applied verbatim, plus one added sentence** (deviation 1): "The statements we attribute to
  \cite{BL01} were checked against its full text." **Acceptable.**
  - The sentence is true. I re-checked every statement the paper attributes to [BL01] against the full-text
    extraction I used in round 1:
    - the chord map and area preservation, with the Rogers credit ("The method used was proposed by C.A. Rogers");
    - Lemma 2's statement and the lens and alternation argument of its proof;
    - the disc case, Theorem 3, Lemmas 1–2, and Theorems 2, 4 and 5 (see the [BL01] numbers below);
    - §1.1's description of the question.
  - Theorem and lemma numbers are an adequate locator without page numbers.
- **H2 (§1.5, l. 172, and l. 498): applied.** The (†) mark opens the paragraph after Proposition 7.1, and §1.5 names
  the exception. Deviation 2 ("none of Theorems A–D and Corollary E depends on them") is **acceptable, and more
  accurate** than my "nothing else in the paper depends on them":
  - the paragraph after Proposition 7.1 depends on Proposition 7.1;
  - the discussion after L*₂ depends on Remark 6.8;
  - the new last sentence of Remark 7.2 cites the paragraph after Proposition 7.1;
  - none of Theorems A–D or Corollary E uses any (†) item.
- **H3 (abstract, l. 55): both phrases applied verbatim.**
- **H4 (§7, l. 470): applied verbatim.** `\ref{prob:L1}` and `\ref{prob:L2}` resolve to L*₁ and L*₂ (`.aux`).

### (a) The other changes
- **[BL01] numbers** (l. 75–77, 170), checked against its full text (the extraction used in round 1):
  - Theorem 1 ("K is a unique multiple of B", i.e. a concentric disc): correct.
  - Theorem 3, the single-touching-point result, as stated in l. 76: correct.
  - Lemma 1 (all such polygons have the same number of vertices): correct.
  - Lemma 2 ("Then N(K) and N(M) are equal and even", for K ≠ M with equal chords, i.e. "in a counterexample
    N(K₁) = N(K₂) and … this number is even"): correct.
  - Theorem 2 (lines supporting (1 − ε′)B, 0 ≤ ε′ ≤ ε): correct.
  - Theorem 4 (j-planes, 1 ≤ j ≤ d − 2, i.e. codimension larger than 1): correct.
  - Theorem 5 (d odd, a countably infinite set of distances; "the following analogue of Theorem 2"): correct.
  - **One caveat.** The labels "Theorem 1, 2, 4, 5" and "Lemma 1, 2" are visible in the extraction; the label of
    Theorem 3 is lost. That statement is the only unlabelled theorem, the "final two-dimensional result" of the
    section "A ball on the boundary", between Theorems 2 and 4. So the number 3 is certain up to the extraction; I
    could not open a paginated copy, and a web search found no source that numbers it.
  - "Rogers" is now credited once, in §1.5 (removed from l. 76). Correct.
- **Corollary E, heading "[weak stability; computer-assisted]":** accurate, since it follows from the
  computer-assisted Theorem D (and matches Theorem D's heading). The statement is unchanged.
  - The new "for small ε" (l. 167) and "for ε ≤ e^{−1}" (l. 458) are correct: the proof uses ω only at
    ε_{δ,256} ≤ 1.82·10⁻⁵⁹.
  - Optional: write "for ε ≤ e^{−1}" also in l. 167. Read literally, "for small ε" would force nothing if "small"
    excluded 1.82·10⁻⁵⁹.
- **Step 7 (l. 397), periodicity on the strip:** correct.
  - D(θ + π) − D(θ) is holomorphic on the connected open strip (Lemma 6.5) and vanishes on R, so it vanishes
    there by the identity theorem, and on the closed strip by continuity.
  - Hence f(τ) = D(τ/2) is 2π-periodic on the closed strip, as Lemma 6.6 requires.
- **(†) after Proposition 7.1 (l. 498) and the inserted sentence (O4):** correct and matches my C.8. Λf = ∫ s f is
  bounded. Mollification preserves f(θ + π/2) = −f(θ), because s has that property by Proposition 7.1(b). Also,
  ∫ s s_ε → ∫ s² > 0, since s = ±1 on the non-empty open set where r_K ≠ r_{R_{π/2}K}.
- **Remark 7.2, last sentence (R1):** correct. A scheme with ‖I − A·DF‖ < 1 on a ball containing a solution, with
  A injective, needs it at the solution, which the paragraph after Proposition 7.1 forbids. The G-form and a
  posteriori Nash–Moser arguments are untouched by both arguments.
  - This removes a tension in revision 0 that I had missed.
  - `STATUS.md` describes the new sentence consistently.
- **Step 5 (l. 393):** matches `root_enclosure` in the unchanged `code/rigorous_defect.py`: a binary64 start, Newton
  steps at P bits (midpoints), then radius 2^{−(P−38)}.
- **Step 4 (l. 391; my S5):** correct.
- **§6.4 notation α (l. 446):** consistent with Lemma 6.5 (`lem:strip` resolves to 6.5) and with "sup|α′|" in l. 444.
- **Problem L*₂ (l. 522):** the dropped phrase did not enter the statement; Remark 6.8's implication is unchanged.
- **Remark 7.4 (l. 528):** "for M = 256" is correct (my C.10 used ε_{δ,256}), and "also compatible" is my S4.
- **§1.2 "left open in [Had26]" (l. 80) and Remark 7.3's caution (l. 505):** accurate.
- **Name scan of the revised `main.tex`:** only l. 543, the acknowledgment line. The author line and acknowledgment
  are unchanged.

### (b) Build and code
- Scratch copy of `main.tex` at de9887a4 in /tmp: four `timeout 900 nice -n 10 pdflatex` passes, each exit status 0.
- Final log: no warnings, no undefined references or citations, no over- or underfull boxes ("main.out has not
  changed"). "Output written on main.pdf (14 pages, 481903 bytes)", the same size as the committed PDF. No binary
  comparison was made, as instructed.
- pdfinfo: 14 pages, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- All cross-references used by the changes resolve in the `.aux` (Lemma 6.5, Proposition 7.1, L*₁, L*₂,
  Corollary E); 15 bibliography entries.
- `code/`: `git diff 85bca35a de9887a4 -- paper/barker-larman-planar/code` is empty, and `md5sum -c MD5SUMS`
  passes for all 49 entries.

### Verdict (revision 1)
**PASS.**
- H1–H4 are applied; both declared deviations are acceptable.
- No new error was found.
- No required fix remains. Optional: "for ε ≤ e^{−1}" in l. 167.

