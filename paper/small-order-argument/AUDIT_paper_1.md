# Paper audit 1 — `paper/small-order-argument/` (independent referee report)

- Audited: `main.tex` (sha256 prefix `cf2a33a6f0d117cb`, last commit `ed8782f`, 2026-12-06) and `main.pdf` (12 pp.).
  The committed PDF has the same text as a fresh compile of `main.tex`.
- Read for the audit: `targets/ROLES.md`, `main.tex`/`main.pdf`, `code/`, the NS04 source `data/src/P031/main.tex` and the
  arXiv abstract page, and the verification record `targets/small-order-argument/AUDIT.md`. The record's fix list F1–F8 was
  checked against the paper. No other paper audit was read.
- All scratch work was done in `/tmp/audit1` on 2 cores. Nothing else in the repository was written.

## Summary

The paper answers the suggestion of Nazarov–Sodin (NS04, right after Theorem 1.1) that κ(ρ) → 1 as ρ → 0. It does so
with a linear rate: κ*(ρ) ≥ 1 − C_Aρ, where C_A = 85.1857… < 86 (Theorem A, Corollary 1.2). The bound holds uniformly in
all measurable sets of directions Ω, and for order zero it makes the lower bound of NS04 Theorem 1.2 multiplicative
(Corollary 1.3). In the other direction, Theorem B gives 1 − κ*(ρ) ≥ c₀(ρ) > 0 for every ρ ∈ (0,1), and
1 − κ*(ρ) ≥ exp(−3.85/ρ − 3.5) for ρ ≤ 1/2, using Fryntov's function. The paper correctly credits NS04 for the fact that
κ* < 1. The true order of 1 − κ*(ρ) is left open (Problem 1.5). The ρ² heuristic of §7 is clearly labelled as unproved.

I checked every lemma line by line, recomputed all constants independently, re-ran all five scripts (byte-identical
outputs), and ran my own adversarial tests of Lemmas 3.1 and 3.2. I found **no mathematical error**. All four required
changes are wording-level: one omitted hypothesis in the abstract, two inaccurate sentences in the proof overview (§1.3),
and one numerical observation stated as a theorem (Remark 3.3(iii)). The quotation is verbatim and correctly located.
Citations and attributions are accurate. The novelty claim is suitably hedged, and my searches support it. The
compilation is clean, and the metadata and writing rule are respected.

## FINAL VERDICT: **PASS WITH MINOR REVISIONS**

(Required changes R1–R4 below are all minor and fully specified. None affects a theorem, a proof or a constant.)

---

## 1. Mathematical correctness (line by line)

**Lemma 2.1 (genus-0 representation).** Correct. Jensen's formula is applied to g = f/z^m, so to n − m (fix F4 of the
record is applied). The bound n_g(t)·log 2 ≤ ∫_t^{2t} n_g/τ ≤ log M(2t,g) − log|c| is right, and log M(r,g) ≤ log M(r,f)
for r ≥ 1. The integration by parts for Σ|a_k|^{-1} is right, with boundary terms vanishing because ρ′ < 1. Hadamard's
theorem with deg Q ≤ ρ < 1 makes Q constant. A zero-free f is constant and an f with finitely many zeros is a polynomial,
so n(t) → ∞ for transcendental f.

**Lemma 2.2 (H, φ).** Correct. The change of variables τ = tv is right. (H1): H ≤ C′t^{ρ′}/(1−ρ′), H ≥ n, and H > 0.
(H2): G is locally Lipschitz with right derivative −n(t)/t², using right-continuity of n. Then
φ′₊ = 1 − n/H ∈ [0,1], and φ is absolutely continuous, nondecreasing and 1-Lipschitz. (H3): the Stieltjes integration by
parts and the limit R → ∞ are fine. Note that H(t) = m + Σ_k min{1, t/|a_k|}; see O7.

**§2.3 and Lemma 2.3 (circles, measurability).**
- Formula (2.3): F_s′ = Re(zf′/f) = m + Σ Re z/(z−a_k) is correct, and the convergence is uniform with all derivatives.
- (a): arg f is a submersion off {ff′ = 0}. Local straightening plus Fubini shows that preimages of null sets are null;
  Borel sets plus null sets then give measurability. The polar-coordinates formula follows from Tonelli.
- (b): F_s′ ≢ 0 holds in both cases. In the case n(s) = 0, a constant harmonic branch forces f to be constant. So F_s′
  has finitely many zeros and ν_s is absolutely continuous. X(s) = ess inf ψ_s, and the reduction to rational arcs via a
  Lebesgue point is correct (the factor-2 inclusion I ⊂ [x−|I|, x+|I|] is right).
- (c): the indicator converges except where F_{s₀} ∈ ∂I + 2πℤ, which is a finite set. Dominated convergence makes
  s ↦ ν_s(I) continuous, so X is u.s.c. and Borel. Fix F2 of the record is applied.
- (2.10) is right: Area ≥ |Ω|∫X s ds = (1 − D(r))|Ω|r²/2.

**Lemma 3.1 (counting with bounded variation of 1/F′).**
- (a): ω = 1/(F′∘F^{-1}) satisfies ω ≤ 1/λ, and its variation equals V_J(1/F′) (invariance under monotone
  reparametrization). The change of variables and Tonelli give ∫_Ω W. In the q = 0 case |J| < 2π/λ. In the q ≥ 1 case,
  the pieces I_j have length ≤ 2π and do not overlap, ω ≤ ω(y′_j) + V_{I_j}(ω) on I_j, and the last piece contributes
  < 2π/λ. Correct.
- (b): N ≥ 1, ω is 2πN-periodic, the N points y′_j tile one period, the integral over a period is 2π, and the variation
  over any period equals V_{[0,2π]}(1/F′). This gives W ≥ 1 − V. Correct.
- (c): trivial.
- A randomized test (300 trials, random F′ ≥ λ, random unions of arcs Ω) never violated (a) or (b); the minimum margins
  were 4·10⁻³ and 1.6·10⁻².

**§3.2 (three groups of zeros).**
- (3.1) Re z/(z−a) = ½ + (s² − |a|²)/(2|z−a|²): verified.
- The Poisson-kernel identifications ½(1 ± P_q) are correct, and so are the bounds (1−q)/(1+q) ≤ P_q ≤ (1+q)/(1−q) and
  V(P_q) = 8q/(1−q²) (unimodality).
- The near/far bounds (3.2)–(3.3) and the L¹ bound (3.4) are correct, as are the splitting (3.6) and the bounds (3.7),
  including V₀ = 4K(N′ + KΦ)/(K²−1) and lower semicontinuity of variation for the far series (F6 applied).
- Rational structure: on the circle, conj(z/(z−a)) = s²/(s² − āz). Q has degree 2M and no zeros on the circle (since
  |a_k| ≠ s and s²/|a_k| ≠ s), and deg P ≤ 2M. So there are ≤ 2M points on each level unless E_mid is constant, and
  P′Q − PQ′ has degree ≤ 4M − 1, so E_mid′ has ≤ 4M zeros unless E_mid is constant. Correct.
- E_mid can be constant (a middle zero together with its reflection s²/ā contributes exactly 1). The proof handles this
  case correctly in Steps 1, 3 and 4.

**Lemma 3.2 (per-circle lemma; all constants).**
- Step 1: Chebyshev gives |B|/2π ≤ μ/η, and G = ∅ forces δ ≥ 1.
- Step 2: |F_s′ − N′| ≤ (β+η)N′ on G, since βN′ = (N′ + KΦ)/(K−1).
- Step 3: B ≠ ∅ excludes E_mid ≡ ±ηN′, so |Z| ≤ 4M and ∂B ⊂ Z. Proper arcs of G have disjoint pairs of endpoints in
  Z, so p ≤ 2M.
- Step 4: there are ≤ p + 4M ≤ 6M monotone subarcs (≤ 4M if G = 𝕋), each of variation ≤ 2ηN′.
- Step 5: correct, since the arcs J are disjoint.
- Step 6: each arc of G has length < 2π because |B| > 0. Lemma 3.1(a),(c) then gives
  |G|/2π − p/λ − (V₀ + 12ηMN′)/λ². The three substitutions reproduce δ exactly. The full-circle case uses Lemma 3.1(b)
  with 8ηMN′ ≤ 12ηMN′ (F1 applied).
- The statement is correct with exactly the stated δ. (Remark: η + β < 1 forces K > 2, since β ≥ 1/(K−1), so "K ≥ 2" is
  harmless; see O9.)
- My own adversarial test (independent code; 54 configurations; K ∈ {3, 4, 9}; η ∈ {0.05, 0.14, 0.3}; aligned zeros just
  inside and just outside the circle, zeros exactly at radii s/K and Ks, far-heavy configurations pushing β up to 0.625,
  reflected pairs, mixed) found no violation. The largest ratio of observed deficiency to δ was 0.047, and reflected
  pairs give exactly zero deficiency, as predicted.

**§4.1 constants (recomputed independently with exact rationals and 40-digit logarithms).**
β₀ = 31/120, 1 − η − β₀ = 361/600, C₁ = 13782050/912247 = 15.10780523…, C₂ = 334800/130321 = 2.56904106…,
ℓ₀ = log(16/15) = 0.06453852…, 1/ℓ₀ = 15.4946… < C₁μ₀/ℓ₀ = 15.6059823…, so C₃ = 15.6059823…, and
**C_A = C₃(2 log 9 + 1) + 1 = 85.18567777… < 85.19**. Nelder–Mead over (K, μ₀, η) gives 85.1345 at (9.087, 0.06646, 0.1376),
matching "about 85.13".

**Lemma 4.1 (good circles).** Correct: n(s/K) = N′ (as s/K ∉ ℰ), n(Ks) = N′ + M, μ ≤ e^ℓ − 1, KΦ/N′ ≤ e^ℓ (from (H3)),
β ≤ β₀ and V₀ ≤ 4K(2+μ₀)N′/(K²−1) in the good case, monotonicity of δ in β, the chord bound e^x − 1 ≤ (μ₀/ℓ₀)x on
[0, ℓ₀], the min-splitting, and the trivial case ℓ > ℓ₀. (The bound KΦ/N′ ≤ e^ℓ is lossy; see O1.)

**Proof of Theorem A (averaging over log r).**
- Two-sided bound: correct, by disjointness of the preimages of Ω and 𝕋 ∖ Ω.
- Polynomials: Lemma 3.2 with η = ¼ and K(s) = s/(2 max|a_k|) gives δ = V₀/λ² → 0, and the monomial case is exact.
  Functions with finitely many zeros are polynomials (Lemma 2.1).
- Transcendental case:
  - h is Borel with 0 ≤ h ≤ 2cC₃ + C₃ + 1 = C_A.
  - The pointwise bound (4.4) is correct, with exceptional set ℰ ∪ Kℰ: ℓ = [φ(w+c) − φ(w−c)] + ψ(w−c) with
    ψ = −log(1 − φ′₊), and min{1, C₃ψ} ≤ (C₃+1)x is checked in both cases.
  - The substitution s = re^{−u} gives the weight 2e^{−2u}; ε₁(r) → 0; ĥ is continuous (bounded h convolved with an L¹
    kernel).
  - The telescoping identity for ∫[φ(V−u+c) − φ(V−u−c)]dV and both monotone/Lipschitz bounds are correct, so (4.6) holds.
  - The window [τV₂, V₂] with the mean → C_Aρ′/(1−τ) and the attainment of a value ≤ the mean are correct, as is the
    choice of ρ′, τ, V₂.
- No Pólya peaks are needed; the window argument suffices. **Theorem A is proved as stated.**

**Corollaries.**
- 1.2: correct (κ = 0 is always admissible, so the bound is trivial when 1 − C_Aρ ≤ 0).
- 1.3: correct.
- The claim "Corollary 1.3 with ε/2π implies (1.1)" is correct, since (1 − ε/2π)α/2π ≥ (α − ε)/2π because α ≤ 2π.
- 1.4: correct, with ε = (86 − C_A)ρ.

**Theorem B.**
- Lemma 5.1 (order exactly ρ): n_P(t) ≤ t^ρ/(1−T^{−ρ}) for all t. The integration by parts and the substitution t = rv
  give log M(r,P) ≤ Cr^ρ·π/sin(πρ). Jensen with P(0) = 1 gives log M(2T^k,P) ≥ (T^{kρ} − 1)log 2, and |M(r,f) − M(r,P)| ≤ 1.
  Correct.
- Lemma 5.2 (disc lemma): |z| < (3/2)T^k; 1 + (3/2)x ≤ 2x for x ≥ 2 (j < k) and 1 + x ≤ e^x (j > k); and
  m_k log σ′ ≤ (T^{kρ} − 1)log σ because log σ < 0. The index shifts give exactly T^{kρ}(log σ + Γ) − log σ → −∞. Correct.
- Complementary-sector argument: the disc {|w − 1| < sin(α/2)} lies in S_α, the choice of maximal k gives
  A(r, S_α, f) > c for all large r with c independent of α, A(r, S′_α, f) < 1 − c, and α → 0 gives κ ≤ 1 − c. Correct.
- Explicit bound (recomputed): Σ ie^{−i} = 0.92067359…, (log 2 + 2)e^{−1}/(1 − e^{−1}) = 1.56734893 ≤ 1.5674,
  Γ ≥ 1.84134, 2·0.92068 + 2 = 3.84136 ≤ 3.8414, and 2·1.5674 + 2 log(1 + e^{−1.84}) = 3.42960 ≤ 3.43. Over 16 values of
  ρ ∈ [0.001, 0.5], log c₀-bound − log(target) ≥ 0.3175 (at ρ = 1/2).
- Remark 5.3(iii): min_x 2(xe^{−x}(1−e^{−x})^{−2} + x) = 3.838718 at x = 1.03739, and 3.841347 at x = 1. Numerical
  ρ log c₀ = −3.9130, −3.8763, −3.8539, −3.8463 for ρ = 0.1, 0.05, 0.02, 0.01. All match the paper.
- Remark 5.3(i)–(ii): correct. Sectors of opening > π are allowed in NS04, which applies its lower bound to C ∖ S.

## 2. Quotation, location, citations, attributions

- **Quotation**: verbatim (Theorem 1.1 and the two sentences that follow), compared against `data/src/P031/main.tex`
  and the arXiv v1 page (arXiv:math/0410341v1, the only version, 14 Oct 2004).
- **Location**: §1 "Main results", right after Theorem 1.1. Compiling the arXiv source puts Theorem 1.1 and the sentence
  on **p. 2**, as claimed. Theorem numbering (1.1, 1.2, (1.3), Corollary 1.4) matches.
- **[NS] bibliographic data**: Mat. Fiz. Anal. Geom. 11 (2004), no. 4, 492–506 is correct (zbMATH 1076.30031; journal
  page).
- **Attributions**:
  - Fryntov's function "for ρ ≤ ½ and large T" is correctly attributed to [NS, §1].
  - NS04's other example (order ρ > ½, f → 1 in an angle) is correctly described.
  - "They use complementary sectors right after their Theorem 1.2" is correct.
  - **κ* < 1 is credited as implicit in NS04** (abstract, §1.4, Remark 5.3(ii)), as required.
  - The description of the proof of NS04 Theorem 1.2 (r_δ maximizing n(r)/r^δ, R = U²r_δ, additive error from the middle
    zeros) matches NS04 §4.
- **Other references**:
  - Pólya peaks: Edrei, J. Analyse Math. 14 (1965), 79–107, verified.
  - Levin, Lectures on Entire Functions, AMS Transl. Math. Monographs 150 (1996), for Hadamard's theorem: appropriate.
  - Kuipers–Niederreiter (Wiley, 1974), Chapter 2, for Koksma-type estimates: appropriate.

## 3. Novelty

My searches found no citing or follow-up work, so the hedged claim in §1.4 ("as far as we can tell", no works citing NS04)
is supported:
- OpenAlex: `filter=cites:W1769431056` returns 0, and a title search finds only NS04.
- A second citation index lists a single "citing" record, which is a spurious faculty-publications entry.
- Web searches for the κ(ρ) → 1 question, the argument of entire functions of small or zero order, and Fryntov's example
  return only NS04 itself.
- zbMATH's web interface refused scripted access, and its API does not support the citation query, so I could not
  re-check the zbMATH statement directly. The verification record reports a validated zbMATH query.

The closest related literature I found concerns functions of zero order with *regular growth*: L^q asymptotics of
zf′/f and regular growth of arg f, for example Zabolotskii–Kostyuk, Math. Notes 100 (2016), 380–390. That work is
qualitative, assumes regular growth, and does not address κ* (see O6). Theorem A and Corollaries 1.2–1.4 appear new.
The explicit bound in Theorem B is new and elementary, as the paper says.

## 4. The ρ² heuristic

This is clearly labelled. §1.2 says "We have no proof of either of the corresponding inequalities". §7 opens with
"*Nothing in this section is proved*; the numerical statements are evidence only". The text uses "suggests" and
"would give", and the abstract only says the true order is open. One imprecision in the statement of missing lemma (ii)
is noted in O5 (optional, since the section is heuristic).

## 5. Exposition, compilation, metadata, writing rule

- **Compilation**: three pdflatex passes in `/tmp` produce no warnings, no undefined references, and no overfull or
  underfull boxes. The PDF has **12 pages**, and the committed `main.pdf` has the same text as the fresh build. The
  rendered pages (quotation block, table, Theorem B proof) look fine.
- **Metadata**:
  - Title: correct.
  - Author: "Curated by Paata Ivanisvili", set via `pdfauthor`.
  - Creator and Producer: empty. There are no PTEX banner strings, since `\pdfsuppressptexinfo` is set.
- **Author line**: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no `\address`, e-mail or `\thanks`.
- **Writing rule**: a scan of `main.tex`, the PDF text, `code/` and `STATUS.md` finds no company or AI-lab names except
  the single prescribed acknowledgment line at the end. The only other hit was a false positive in "Mathematical".
- **Numerics (§6)**: all five scripts (`check_constants.py`, `thmB_check.py`, `percircle.py`, `aligned.py`, `cage.py`)
  were re-run, and each output is byte-identical to the committed `.txt`. Every number quoted in §§5.3, 6, 7 and
  Table 1 matches the outputs, for example:
  - the ranges 0.0018–0.0042 and 0.0023–0.0026;
  - "27 to 29 times";
  - "60 to 240 times smaller";
  - −262.7 and −65.8;
  - 4·10⁻⁸ and 4·10⁻¹²;
  - 400 and 800 radians;
  - 2.3NR to 2.45NR.

  The scripts compute what §6 describes: an exact continuous branch, the bin deficiency (which is ≤ 1 − X(s) up to
  discretization), and δ of Lemma 3.2.

---

## Required changes

**R1 (abstract, third sentence; hypothesis missing).** Replace "For every entire function $f$ of order $\rho<1$ and every
$\eps>0$" with "**For every non-constant entire function $f$ of order $\rho<1$ and every $\eps>0$**". As written, the
statement is false for constant f, which has order 0 under the usual convention. Theorem A itself and NS04 both assume f
is non-constant.

**R2 (§1.3 "About the proofs", inaccurate sentence).** In "…and their contribution is the restriction to the circle of a
rational function of degree $2M$, so that off this set $F_s'$ has $O(M)$ monotone pieces of controlled size", replace
"so that off this set $F_s'$ has $O(M)$ monotone pieces of controlled size" with "**so that off this set their
contribution has $O(M)$ monotone pieces of controlled size**". Only E_mid is shown to have O(M) monotone pieces
(Lemma 3.2, Step 4). F_s′ itself also contains the near and far terms. These have small total variation but may have
many more than O(M) monotone pieces: the near terms alone are a sum of up to N′ shifted Poisson kernels, with N′ ≫ M.

**R3 (§1.3, inaccurate sentence).** Replace "The ratio $M/N'$ is at most $n(Ks)/n(s/K)-1$, whose average over $\log s$
is $O(\rho\log K)$ for a function of order $\rho$; since $n$ may have large jumps, we work with a smoothed counting
function and truncate (Lemma~\ref{lem:good})." with:

"**The ratio $M/N'$ is at most $n(Ks)/n(s/K)-1$. For a function of order $\rho$ the logarithm of $n(Ks)/n(s/K)$ has mean
at most about $2\rho\log K$ over suitable long ranges of $\log s$, but the ratio itself need not have a small mean,
since $n$ may have large jumps; so we work with a smoothed counting function and truncate (Lemma~\ref{lem:good}).**"

As written, the sentence asserts something false. Suppose n jumps by a large factor A at log-radii spaced log A/ρ apart,
which is consistent with order ρ. Then the mean of the ratio is about 2ρ(A−1)log K/log A, not O(ρ log K). The sentence
also contradicts the clause that follows it.

**R4 (Remark 3.3(iii), numerical observation stated as a fact).** Replace "On a single circle the linear order in $\mu$
cannot be improved: in the numerical examples of Section~\ref{sec:numerics} with $M$ suitably aligned zeros just inside
the circle, the deficiency $1-X(s)$ is about $\mu/2$ (Table~\ref{tab:circle})." with:

"**Numerically, the linear order in $\mu$ is attained on a single circle: in the examples of Section~\ref{sec:numerics}
with $M$ suitably aligned zeros just inside the circle, the deficiency $1-X(s)$ is about $\mu/2$
(Table~\ref{tab:circle}).**"

Alternatively, keep "cannot be improved" and add the elementary proof from O10.

## Optional suggestions

- **O1 (a better constant for free).** In Lemma 4.1, use (H3) as an identity: H(Ks) = N′ + M + KΦ, so
  e^{ℓ(s)} = 1 + μ + KΦ/N′. The good case ℓ ≤ ℓ₀ then gives KΦ/N′ ≤ μ₀ instead of 1 + μ₀. Hence one can take
  β₀ = (1+μ₀)/(K−1) and C₂ = 4K(1+μ₀)/((K²−1)(1−η−β₀)²), and everything else is unchanged. My computation gives
  min C_A ≈ **67.40** at (K, μ₀, η) ≈ (4.68, 0.0635, 0.131), that is, κ*(ρ) ≥ 1 − 68ρ. If the constant is kept, change
  "so the choice above is essentially optimal for this argument" (§4.1) to "so the choice above is essentially optimal
  for these formulas".
- **O2 (§1.1).** The paper says "the following sentence", but two sentences are quoted: use "the following two
  sentences".
- **O3 (§1.2, before Theorem B).** Change "In the other direction, $\kappa^*(\rho)$ is never equal to $1$." to "In the
  other direction, $\kappa^*(\rho)<1$ for every $\rho\in(0,1)$." This matches what Theorem B proves. The case ρ ≥ 1
  rests only on NS04's example (Remark 5.3(ii)).
- **O4 (§1.4, last sentence of the second paragraph).** Claiming novelty for the observation that Fryntov's construction
  works for every ρ ∈ (0,1) is unnecessary. NS04 restricted it to ρ ≤ ½ only because they had another example for
  ρ > ½. Suggested wording: "Only the explicit bound \eqref{eq:B} is new; it is elementary. We also note that Fryntov's
  construction works for every $\rho\in(0,1)$."
- **O5 (§7, missing lemma (ii)).** Read literally ("for functions of order ρ", intervals of bounded length), the lemma
  cannot hold for every interval. The order controls growth only on average, so at sparse scales a function of order ρ
  can add a burst of ≍ N zeros forming a cage of relative size ≍ 1, and then 1 − X(s) is of order 1 on a whole window of
  log s. Suggested wording: "(ii) An averaged per-circle lemma: a bound $O(\gamma^2+1/N')$ for the average of $1-X(s)$
  over an interval of $\log s$ of bounded length, where $\gamma$ is the growth rate of $\log n$ on a fixed neighbourhood
  of that interval; together with an averaging over $\log r$ as in Section~4 that controls the mean of $\gamma^2$ at the
  chosen radii, it would give $1-\kappa^*(\rho)=O(\rho^2)$."
- **O6 (context).** §1.4 could cite, as related but different work, the results on L^q asymptotics of zf′/f and regular
  growth of arg f for zero-order functions of regular growth, for example N. V. Zabolotskii and O. V. Kostyuk, "Regular
  growth of various characteristics of entire functions of order zero", Math. Notes 100 (2016), 380–390.
- **O7.** Note the identity H(t) = m + Σ_k min{1, t/|a_k|}. It makes (H1)–(H3) and the role of H transparent.
- **O8.** Give the precise lecture and theorem number for Hadamard's theorem in [Le].
- **O9.** In Lemma 3.2 and §4.1, "K ≥ 2" can be "K > 2", since η + β < 1 forces β < 1 and β ≥ 1/(K−1). This is harmless
  as written.
- **O10 (optional proof for R4).** With m zeros at 0 and M zeros at (1−d)e^{iθ_j} at the aligned angles, as d → 0 the
  branch F₁ converges, off the θ_j, to (m + M/2)θ + π#{j: θ_j < θ} + const. By dominated convergence ν₁(I) converges for
  the half-circle I that every jump skips. This gives 1 − X(1) ≥ (μ/2)/(1 + μ/2) − o(1).

## Independent computations (scratch only, in `/tmp/audit1`; not saved in the repository)

- `constants_check.py`: exact rational C₁, C₂; 40-digit ℓ₀, C₃, C_A; the optimizations over (K, μ₀, η), for the paper's
  formulas and for O1; Γ by closed form and by series; the Theorem B margins; Remark 5.3(iii).
- `stress_lemma32.py`: an independent implementation (factor-wise unwrapping) of 1 − X(s) against δ for 54 adversarial
  configurations. There were 0 violations.
- `stress_lemma31.py`: 300 randomized trials of Lemma 3.1(a),(b). There were 0 violations.
- Re-runs of all paper scripts, with outputs identical to the committed files. Compilation of `main.tex` (three passes)
  and of the NS04 source (page location of the quotation).
