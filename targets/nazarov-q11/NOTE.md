# nazarov-q11 — Parseval for pairs of L¹ functions with disjoint spectra (W001-Q11)

Status (2026-12-06, constructor A, audit pending): **the answer to the question as posed is NO**, both on the circle and on the line.
On the circle there are explicit counterexamples with f ḡ ≡ 1. Within the Lebesgue scale the answer is complete. Open: the refined
question of which spectral sets A force the identity.

## 1. Source
- F. L. Nazarov, "Unsolved problems" web page, University of Wisconsin–Madison, problem 11,
  `http://www.math.wisc.edu/~nazarov/unsolvedbody.html#pr11`. The page is undated. Internet Archive captures of 2006-09-02,
  2008-08-28 and 2010-06-16 are byte-identical (md5 c2c34084dbb3a45b258164b6d4c17050). Raw HTML:
  `data/pdf/W001/unsolvedbody_20100616.html`, lines 180–186. Catalogue entry `catalog/papers/W001.md` (W001-Q11). Openness block
  `catalog/openness/W001_unsolved_page.md` (W001-Q11: STILL OPEN, no literature found, searches dated 2026-12-06).
- Verbatim, with bold markup dropped:
  > 11) Product of two integrable functions with disjoint spectra
  >
  > Let f and g be two integrable functions on the unit circumference such that |f||g| is integrable and the spectra of f and g
  > are disjoint. Is it true that the integral of f times g-bar over the unit circumference with respect to the Lebesgue measure
  > must be 0?
- The page speaks only of the unit circumference. The line version below comes from the task message.

## 2. Precise statements
Notation:
- T = R/2πZ and dm = dt/2π.
- For h ∈ L¹(T): ĥ(n) = ∫ h e^{−int} dm and spec h = {n ∈ Z : ĥ(n) ≠ 0}. This is the support of the distributional Fourier transform.
- L¹_A = {h ∈ L¹(T) : spec h ⊂ A}.

**Q (circle).** If f, g ∈ L¹(T), f ḡ ∈ L¹(T) (that is, |f||g| ∈ L¹) and spec f ∩ spec g = ∅ (that is, f̂(n)ĝ(n) = 0 for all n),
must ∫_T f ḡ dm = 0?

**P(A)** for A ⊂ Z: ∫ f ḡ dm = 0 for all f ∈ L¹_A and g ∈ L¹_{Z∖A} with f ḡ ∈ L¹. Q is equivalent to "P(A) for every A"
(take A = spec f).

**R (refined).** For which A ⊂ Z does P(A) hold?

**Eventually periodic sets.** A is eventually N-periodic if n ∈ A ⟺ n+N ∈ A for all |n| ≥ K. The end patterns are
R_± = {ρ ∈ Z/N : n ∈ A for all n ≡ ρ with ±n large}. Each class ρ is then one of four types:
- plus-only (ρ ∈ R_+ ∖ R_−);
- minus-only (ρ ∈ R_− ∖ R_+);
- both;
- neither.

**Q_R (line).** f, g ∈ L¹(R), f ḡ ∈ L¹(R), spec h = supp ĥ (closed, since ĥ is continuous), supp f̂ ∩ supp ĝ = ∅. Must
∫_R f ḡ dx = 0?

**Lebesgue-scale variant Q_{p,q}.** Q restricted to f ∈ L^p, g ∈ L^q.

Ambiguities and the fixed interpretation:
- "spectrum" is as above, the only standard meaning for L¹ functions.
- "|f||g| integrable" means f ḡ ∈ L¹.
- On R we read "disjoint" literally. The counterexample even has spectra at distance ≥ 1/2, so the stronger reading
  "separated spectra" fails as well.

## 3. Known results before this attack
These come from the openness block and the catalogue (labelled there "standard cases (mine)"). No literature was found on Q.
- **K1.** Yes if f ∈ L^p and g ∈ L^{p'}, 1 ≤ p ≤ ∞ (Fejér means). Hence yes whenever f ∈ L^p, g ∈ L^q with 1/p + 1/q ≤ 1.
- **K2.** Yes if a cut separates the spectra (spec f ⊂ [a, ∞), spec g ⊂ (−∞, a)). Then e^{−iat} f ḡ ∈ N⁺ ∩ L¹ = H¹ (Smirnov;
  Duren, *Theory of H^p spaces*, Thm 2.11) and vanishes at 0.
- **K3.** Yes for arithmetic separations, e.g. even/odd, or more generally A periodic.
- Suggested counterexample shape: f = 1/ḡ.
- Related work, which does not treat Q:
  - hereditary completeness of non-harmonic exponential systems: Baranov–Belov–Borichev, Adv. Math. 235 (2013) 525–554
    (L²(−π,π)); A. V. Semenov, arXiv:2503.18131 (L²(w) with w ≍ (π−|t|)^α);
  - Dovbysh–Nikol'skii, J. Soviet Math. 16 (1981) 1175–1179.
  - These are relevant through C5 below.

## 4. Case split and status
- (a) Q on T: **false** (C1, C2).
- (b) Q_{p,q}: true ⟺ 1/p + 1/q ≤ 1 (C3).
- (c) Q_R: **false** (C4).
- (d) Reformulation: Q ⟺ the system {e^{int}} is hereditarily complete in every L²(w) with w, 1/w ∈ L¹ (C5).
- (e) R for eventually periodic A:
  - nested patterns (R_+ ⊆ R_− or R_− ⊆ R_+) give P(A) (C7);
  - several non-nested configurations give ¬P(A) (C9), and N = 2 is fully classified (C10);
  - **open**:
    - complementary patterns, smallest case A_III = {n ≥ 0 : 3|n} ∪ {n < 0 : 3∤n} (C11);
    - mixed cosets, smallest case N = 4, R_+ = {0}, R_− = {1}, class 2 neither, class 3 both (C12).
- (f) R for A not eventually periodic (lacunary, density-type conditions): open, untouched.
- Tractable next steps: (e)-open via the polyphase calculus of constructor_A §6–§8; the literature check for C5.

## 5. Forbidden and false routes
- **No general proof of Q is possible** (C1). Summation methods, Riesz-projection splitting, and Smirnov after finitely many cuts
  all fail in general. In C1 the Abel means satisfy ∫ f_r ḡ_r dm = 0 for every r < 1, and f_r ḡ_r → f ḡ a.e.; but ∫ f ḡ dm = 1,
  because a mass escapes to t = ±π/2.
- "Finitely many cuts" (A a finite union of intervals) is covered by C7 with N = 1. It cannot reach C1, whose spectra interlace.
- **Two-class constructions with M ≥ 3 cannot work** (C8). Counterexamples with M ≥ 3 must give g components in further classes,
  as C2 does.
- No Lebesgue-scale improvement of K1 is possible (C3).
- Failed ansätze [failed]:
  - N = 2 with f ḡ ≡ 1 by the symmetric pure-power ansatz forces exponent 1/2 and gives f ḡ = 1 + sgn cos t (that is C1);
  - general N with a = (1+ζ)^{−1/N}: for N ≥ 4 the denominator D has interior zeros;
  - exponent index k = N−s+1: the component Ḡ_0 does not vanish at 0;
  - for A_III, pure-power analogues of C2 in which f uses two of the three classes with equal exponents: the component of g in
    the third class has the phase type |1+ζ|^β e^{3iβθ/2}, which is two-sided unless β ∈ Z (constructor_A §9.1).

## 6. Claims ledger
"[proved — §k]" means: full written proof in `constructor_A.md` §k by constructor A, with **hostile audit and blind
reconstruction pending** (ROLES.md).
- **C1** [proved — §1] Counterexample on T.
  - Data: Φ(t) = (1+e^{2it})^{−1/2}, f = Φ + e^{−it}Φ̄, g = e^{it}Φ + e^{−2it}Φ̄.
  - Spectra: spec f = A_★ := {0,2,4,…} ∪ {−1,−3,…} and spec g = Z ∖ A_★, with f̂(2k) = f̂(−2k−1) = ĝ(2k+1) = ĝ(−2k−2) =
    binom(−1/2,k).
  - f, g ∈ L^p for all p < 2.
  - f ḡ = 1 + sgn(cos t), so ∫ f ḡ dm = 1.
  - On |t| < π/2: f = √2 (cos t)^{−1/2} e^{−it/2}. On π/2 < t < 3π/2: f = 0.
- **C2** [proved — §2] Family with f ḡ ≡ 1.
  - Data: N ≥ 3, 1 ≤ s ≤ N−2, gcd(s,N) = 1, α = (N−s−1)/N, λ^N = (−1)^{N+1}, ζ = e^{iNt}, a = (1+ζ)^{−α},
    f = a + λ̄ e^{i(s−N)t} ā, g = 1/f̄.
  - Spectra: spec f = NZ_{≥0} ∪ (s+NZ_{<0}) and spec g ∩ spec f = ∅.
  - Integrability: f ∈ L^p ⟺ p < 1/α, and g ∈ L^q ⟺ q < 1/(1−α).
  - Example N = 3, s = 1: f = a + e^{−2it}ā and g = e^{it}a² + e^{−3it}ā² − e^{−it}|a|².
- **C3** [proved — §2.4] For p, q ∈ [1,∞], Q_{p,q} holds ⟺ 1/p + 1/q ≤ 1. The failures in C2 have f ḡ ≡ 1.
- **C4** [proved — §3] Line.
  - Construction: F = fφ and G = gφ, with (f, g) from C1 or C2 extended 2π-periodically and φ(x) = (sin(x/8)/(x/8))².
  - Spectra: supp F̂ ⊂ spec f + [−1/4, 1/4] and supp Ĝ ⊂ spec g + [−1/4, 1/4], at distance ≥ 1/2.
  - F Ḡ ∈ L¹ and ∫_R F Ḡ dx > 0.
- **C5** [proved — §4] For A ⊂ Z, P(A) ⟺ span{e^{int}}_{n∈A} is dense in L²_A(w) for every w ≥ 0 with w, 1/w ∈ L¹.
  - Hence Q ⟺ {e^{int}} is hereditarily complete (a strong M-basis) in every such L²(w).
  - Explicit failure: w = |cos t|^{(1/2) sgn cos t} with the partition (A_★, Z∖A_★).
  - Novelty: **to check (literature role).** If a non-hereditarily-complete weight for {e^{int}} is in the literature, the
    negative answer to Q was implicitly known.
- **C6** [proved — §5] Invariances.
  - P(A) ⟺ P(Z∖A) ⟺ P(A+m) ⟺ P(−A) ⟺ P(A Δ E) for E finite.
  - ¬P(A) ⇒ ¬P(A') whenever A' ∩ kZ = kA (k ≥ 1).
- **C7** [proved — §6] If A is eventually N-periodic with R_+ ⊆ R_− or R_− ⊆ R_+, then P(A). This includes:
  - finite unions of intervals (N = 1);
  - periodic A;
  - one cut;
  - 2Z_{≥0} ∪ Z_{<0}.
- **C8** [proved — §7] Two-class lemma. Suppose:
  - spec f ⊂ (r+NZ_{≥0}) ∪ (s+NZ_{<0}) and spec g ⊂ (r+NZ_{<0}) ∪ (s+NZ_{≥0});
  - f ḡ ∈ L¹;
  - M = N/gcd(N, s−r) ≥ 3.

  Then ∫ f ḡ dm = 0.
- **C9** [proved — §8] Let r be plus-only and s minus-only, and d = gcd(s−r, N). If every other class of the coset r + dZ (mod N)
  is "neither", or every one is "both", then ¬P(A). In particular ¬P(A) whenever 2(s−r) ≡ 0 (mod N).
- **C10** [proved — §8]
  - N = 2: P(A) ⟺ R_+, R_− are nested.
  - N = 3: non-nested ⇒ ¬P(A), except when R_+ ⊔ R_− = Z/3 (open, C11).
- **C11** [to prove / disprove] P(A_III). C9 applies at no period. Neither direction has evidence yet.
  - Positive direction, missing lemma: |UV|^{1/2} ∈ L¹ for the two Hardy parts of the period-3 diagonal T_0. For example
    "R ∈ L^{1/2}", where T_1T_2 = U·V̄ + R (constructor_A §9.1).
  - Negative direction: the exact N = 3 inversion formula (Lemma 9.1) reduces f ḡ ≡ 1 to three Hardy-type conditions.
    Two-class pure-power ansätze fail.
- **C12** [to prove / disprove] Mixed cosets (the N = 4 example in §4(e) of this note); non-periodic A. See constructor_A
  §9.2–9.3.
- **C13** [numerical] Numerical evidence, in `code_A/`, at 25–30 digits:
  - `check_N2.py` (C1): coefficients and the identity f ḡ = 1 + sgn cos t;
  - `check_N3.py` (C2, N = 3): |f ḡ − 1| ≤ 1.3e−28;
  - `check_general.py` (C2): closed forms of the polyphase components G_0, G_s, |G_ρ| agree to ≤ 8e−22, for (N,s) =
    (3,1), (4,1), (5,1), (5,2), (5,3), (6,1), (7,3), (7,5);
  - `check_general_coeffs.py` (C2, same pairs): max |ĝ(n)| on spec f is ≤ 2.5e−20 (against a scale of 1–2.7), consistent with
    the quadrature error estimates; f̂ equals the binomial formula to ≤ 3e−30.

## Ledger updates (coordinator)
- 2026-12-06 01:52 PT — constructor A [claimed, audit pending]: NEGATIVE answer. Circle: Φ = (1+e^{2it})^{−1/2}, f = Φ + e^{−it}\bar Φ,
  g = e^{it}Φ + e^{−2it}\bar Φ, complementary spectra, f, g ∈ L^p (p < 2), f\bar g = 1 + sgn cos t, ∫ f\bar g = 1. Family with f\bar g ≡ 1
  iff 1/p + 1/q ≤ 1; line counterexample (spectra at distance ≥ 1/2); equivalence with hereditary completeness of {e^{int}} in every
  L²(w), w, 1/w ∈ L¹ (novelty unchecked); positive results for eventually periodic A with nested end patterns; open: e.g.
  A_III = {n ≥ 0: 3|n} ∪ {n < 0: 3∤n}. Hostile audit (+literature: hereditary completeness, Baranov–Belov–Borichev) and blind
  reconstruction launched.
- 2026-12-06 02:32 PT — CORRECTION (hostile audit): the family statement is: pairs with f\bar g ≡ 1 (f ∈ L^p, g ∈ L^q) exist iff
  1/p + 1/q > 1, and ∫ f\bar g = 0 is forced iff 1/p + 1/q ≤ 1. Branch: principal branch of (1+z)^{−1/2}. Claims (1)–(3) **verified**.
