# Blind reconstruction, problem N146 (second pass) — level 1

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions H1–H3 were given; no lemma
statements). Not read: `constructor_B_N146.md`, `audit_hostile_N146.md`, `code_B_N146/`, nor any other file of this
target folder. Read: `targets/ROLES.md`; `paper/mini-observations/main.tex`, section "Sublevel sets of logarithmic
potentials", subsections "The question", "Conventions", "Scope and novelty" only; `catalog/openness/E1_uncertainty.md`,
block P026-Q1; Borichev–Nazarov–Sodin, Math. Scand. 95 (2004), arXiv:math/0301217 (source kept in /tmp only).
Scratch code: `code_blind_N146/`. Numerics are evidence only and are not used in any proof.

## Verdicts

| Statement | Verdict | Tag |
|---|---|---|
| H1 (`|{u ≤ −cδ}| ≥ |E|^{c+ε}` for δ ≥ δ_0, `|E|` ≤ s_0(c,ε,δ_0)) | **VALID** | [proved], §1 (Corollary 1.4) |
| H2 (dependence on δ_0 necessary) | **VALID** | [proved], §2 |
| H3 (no `κ|E|^c (log(e/|E|))^{c−1}` lower bound at δ = 1) | **VALID** | [proved], §3 |

The route for H1 is not the one BNS suggest: no atomisation and no polynomial inequality is used. It gives a
stronger statement, Theorem S (§1):

> For c ∈ (0,1), δ_0 > 0, every admissible u, every δ ≥ δ_0 and 0 < |E| ≤ e^{−2}:
> |{x ∈ [0,1] : u(x) ≤ −cδ}| ≥ κ_2 |E|^c (log(1/|E|))^{−2(1−c)},  κ_2 = 4^{−c} e^{−2/δ_0} / 32.

The H3 example (δ = 1) has |{u ≤ −c}| = (2/e)^{2(1−c)}(1+o(1)) |E|^c (log(e/|E|))^{−2(1−c)}. So at δ = 1, the
smallest possible length of {u ≤ −c} for small |E| is of exact order |E|^c (log(1/|E|))^{−2(1−c)}, up to constants
depending on c. (The same computation works at any fixed δ; it is not written out here.) The extra loss compared
with the log-corrected bound of H3 is exactly a factor of order (log(1/|E|))^{−(1−c)}. Novelty of Theorem S is not
assessed here (that is the literature role's job).

Meaning of the verdicts: VALID = the statement was reconstructed with a complete proof from the hypotheses alone.
Agreement with the written constructor proof was not checked (blind); see §5 for checkpoints.

---

## 0. Notation and standard facts

Admissible: u = U^μ + C, U^μ(z) = ∫ log|z − ζ| dμ(ζ), μ ≥ 0 compactly supported, μ(ℂ) ≤ 1, C ∈ ℝ, u ≤ 0 at
every point of [0,1]. Write F_t := {x ∈ [0,1] : u(x) ≤ −t}, E = F_δ, F = F_{cδ}. If μ = 0 then u ≡ C and
|E| ∈ {0,1}, so μ ≠ 0 below; u is then subharmonic on ℂ and upper semicontinuous (usc), so each F_t is a Borel set.
g(z) := g_{[0,1]}(z, ∞) is the Green function of ℂ̂ \ [0,1] with pole at ∞; g ≥ 0, g = 0 on [0,1], and
g(z) = log|z| + log 4 + o(1) as z → ∞.

Standard facts used (Ransford, *Potential theory in the complex plane*, 1995; Saff–Totik, *Logarithmic potentials
with external fields*, 1997):

- (P1) Maximum principle. If G ⊂ ℂ is bounded and open, s is subharmonic on G and limsup_{z→ζ} s(z) ≤ 0 for every
  ζ ∈ ∂G, then s ≤ 0 on G [Ransford Thm 2.3.1, applied on each component]. Extended form: if G ⊂ ℂ is a domain whose
  boundary in ℂ̂ is non-polar, s is subharmonic and bounded above on G, and limsup ≤ 0 at every boundary point
  except those of a Borel polar set, then s ≤ 0 on G [Ransford Thm 3.6.9].
- (P2) Frostman. If K ⊂ ℂ is compact with cap K > 0 and ν is its equilibrium measure, then U^ν(z) ≥ log cap K
  for **every** z ∈ ℂ [Ransford Thm 3.3.4(a); there p_ν = U^ν and I(ν) = log cap K]. U^ν is harmonic on ℂ \ K.
- (P3) Capacity is increasing in K. A segment of length ℓ has capacity ℓ/4, and every compact K ⊂ ℝ has
  cap K ≥ |K|/4 [Ransford Thm 5.3.5 and Table 5.1; Pólya–Szegő].
- (P4) Arcsine potential (classical, via the Joukowski map). For α < β let ν_{[α,β]} be the probability measure with
  density 1/(π√((x−α)(β−x))) on [α,β]. It is the equilibrium measure of [α,β], and for real x
  U^{ν_{[α,β]}}(x) = log((β−α)/4) + arccosh(max{1, |2x−α−β|/(β−α)}).
  (For [−1,1] this is U(z) = log|z + √(z²−1)| − log 2; the general case follows by an affine change of variables.)

**Lemma 0.1 (Green function bound)** [proved]. g(z) ≤ 2√(dist(z,[0,1])) for all z ∈ ℂ.

*Proof.* Put w = 2z − 1, so that g(z) = g_{[−1,1]}(w) = ξ, where w = cosh(ξ + iη) with ξ ≥ 0. A direct computation
gives |w−1|² = (cosh ξ cos η − 1)² + sinh²ξ sin²η = (cosh ξ − cos η)², and likewise |w+1| = cosh ξ + cos η. Hence
|w−1| + |w+1| = 2cosh ξ. For any q ∈ [−1,1], |w−1| + |w+1| ≤ |q−1| + |q+1| + 2|w−q| = 2 + 2|w−q|. So
cosh ξ ≤ 1 + dist(w,[−1,1]) = 1 + 2 dist(z,[0,1]). Since cosh ξ ≥ 1 + ξ²/2, this gives ξ ≤ 2√(dist(z,[0,1])). ∎

(Numerically the ratio g/(2√dist) approaches 1 near the endpoints, so the constant is sharp; see §4.)

**Lemma 0.2 (Bernstein–Walsh for potentials)** [proved]. Every admissible u satisfies u ≤ μ(ℂ) g ≤ g on ℂ.

*Proof.* On D := ℂ \ [0,1] put s := u − μ(ℂ)g, which is subharmonic. It is bounded above on D: u is bounded above on
compact sets, and as z → ∞ we have u(z) − μ(ℂ)log|z| = C + ∫ log|1 − ζ/z| dμ(ζ) → C and
μ(ℂ)(g(z) − log|z|) → μ(ℂ) log 4. For ζ ∈ [0,1], since g ≥ 0 and u is usc,
limsup_{z→ζ} s(z) ≤ limsup_{z→ζ} u(z) ≤ u(ζ) ≤ 0. The boundary of D in ℂ̂ is [0,1] ∪ {∞}, which is non-polar, and
{∞} is polar. By the extended form of (P1), s ≤ 0 on D. On [0,1] we have u ≤ 0 = g. ∎

---

## 1. H1 — VALID (via the stronger Theorem S)

**Lemma 1.1 (two-constants estimate)** [proved]. Let u be admissible and δ > 0. Let K ⊂ [0,1] be compact with
k := |K| > 0 and u ≤ −δ on K. Let I ⊂ [0,1] be an interval of length ℓ with K ⊂ I, let R ≥ 2ℓ, and put M := 2√R.
Then for every y ∈ I
  u(y) ≤ M − (M + δ) θ,  θ := log((R−ℓ)/ℓ) / log(4(R−ℓ)/k) ∈ [0,1].

*Proof.* We have θ ∈ [0,1] because R − ℓ ≥ ℓ and k ≤ ℓ ≤ 4ℓ. For y ∈ K the claim holds because u(y) ≤ −δ and
M − (M+δ)θ ≥ −δ. Now let y ∈ I \ K and D := D(y,R). Let ν be the equilibrium measure of K and γ := cap K. By (P3),
k/4 ≤ γ ≤ ℓ/4 < R − ℓ. Define
  h(z) := (log(R−ℓ) − U^ν(z)) / (log(R−ℓ) − log γ),  Φ := M − (M+δ) h.
1. h is harmonic on ℂ \ K, so Φ is harmonic on G := D \ K.
2. By (P2), h ≤ 1 on ℂ, so Φ ≥ −δ on ℂ.
3. If |z − y| = R and t ∈ K, then |z − t| ≥ R − ℓ. Hence U^ν(z) ≥ log(R−ℓ), so h(z) ≤ 0 and Φ(z) ≥ M.
4. If |z − y| ≤ R then dist(z,[0,1]) ≤ R (because y ∈ [0,1]), so u(z) ≤ 2√R = M by Lemmas 0.1 and 0.2.

The function s := u − Φ is subharmonic on the bounded open set G, and ∂G ⊂ ∂D ∪ K. At ζ ∈ ∂D, Φ is continuous near ζ
(∂D ∩ K = ∅), so limsup s ≤ u(ζ) − Φ(ζ) ≤ M − M = 0 by (3), (4) and the usc of u. At ζ ∈ K,
limsup s ≤ u(ζ) − inf Φ ≤ −δ + δ = 0 by (2). By (P1), s ≤ 0 on G, so u(y) ≤ Φ(y). Finally |y − t| ≤ ℓ for t ∈ K,
so U^ν(y) ≤ log ℓ, and therefore
  h(y) ≥ log((R−ℓ)/ℓ) / log((R−ℓ)/γ) ≥ log((R−ℓ)/ℓ) / log(4(R−ℓ)/k) = θ,
using γ ≥ k/4 and the fact that both logarithms in the middle are nonnegative. Since M + δ > 0, we get
u(y) ≤ M − (M+δ)θ. ∎

No irregular-point or polar-set exception is needed: the usc of u and the global bound h ≤ 1 give limsup ≤ 0 at
every boundary point.

**Lemma 1.2 (spreading lemma, sharp form)** [proved]. Let c ∈ (0,1), δ_0 > 0, and κ_1 := 4^{−c} e^{−2/δ_0}/2.
Let u be admissible, δ ≥ δ_0, and K ⊂ [0,1] compact with u ≤ −δ on K and 0 < k := |K| ≤ e^{−2}. Put
Λ := log(1/k) ≥ 2. If I ⊂ [0,1] is an interval with K ⊂ I and
  |I| ≤ κ_1 k^c Λ^{−2(1−c)},
then u ≤ −cδ on all of I.

*Proof.* Let ℓ := |I| and R := Λ^{−2} ≤ 1/4, so M = 2√R = 2/Λ. Since kΛ² = k log²(1/k) ≤ 4e^{−2} < 1 and
κ_1 ≤ 1/2, we get ℓ ≤ κ_1 Λ^{−2}(kΛ²)^c ≤ R/2. So Lemma 1.1 applies, and it suffices to show
θ ≥ (M + cδ)/(M + δ). Since (M + cδ)/(M + δ) = c + (1−c)M/(M+δ) ≤ c + M/δ_0 = c + 2/(Λδ_0), it suffices to show

  (∗) log((R−ℓ)/ℓ) ≥ (c + 2/(Λδ_0)) · log(4(R−ℓ)/k).

For the right-hand side, log(4(R−ℓ)/k) ≤ log(4R) + Λ with log(4R) ≤ 0, so the right-hand side is at most
(c + 2/(Λδ_0))(log(4R) + Λ) ≤ c log(4R) + cΛ + 2/δ_0. For the left-hand side, R − ℓ ≥ R/2 gives a lower bound of
log(R/2) + log(1/ℓ). So (∗) follows from
  log(1/ℓ) ≥ cΛ + 2/δ_0 + c log 4 + log 2 + (1−c) log(1/R) = cΛ + 2(1−c) log Λ + log(1/κ_1),
which is exactly the hypothesis on ℓ = |I|. ∎

(A random check of this parameter algebra over 2·10^5 choices of (c, δ_0, k, δ) found no violation; see §4.)

**Theorem S (covering)** [proved]. Let c ∈ (0,1) and δ_0 > 0, and let φ(t) := t^c (log(1/t))^{−2(1−c)} for
0 < t < 1. For every admissible u, every δ ≥ δ_0 and 0 < |E| ≤ e^{−2},
  |F| = |{x ∈ [0,1] : u(x) ≤ −cδ}| ≥ (κ_1/16) φ(|E|) = κ_2 |E|^c (log(1/|E|))^{−2(1−c)},
where κ_2 = 4^{−c}e^{−2/δ_0}/32.

*Proof.* We use four properties of φ.
- φ is continuous and strictly increasing on (0,1), since (log φ)' = c/t + 2(1−c)/(t log(1/t)) > 0.
- φ(t)/t is nonincreasing on (0, e^{−2}], since (log(φ(t)/t))' = ((1−c)/t)(2/log(1/t) − 1) ≤ 0 there.
- Hence for t_i > 0 with T := Σ t_i ≤ e^{−2} (countable sums allowed),
  φ(T) = Σ t_i φ(T)/T ≤ Σ t_i φ(t_i)/t_i = Σ φ(t_i).
- φ(t/2)/t → ∞ as t → 0, because c < 1.

Let 𝒟_j := {[i 8^{−j}, (i+1) 8^{−j}] : 0 ≤ i < 8^j}. Call an 8-adic interval I *good* if |E ∩ I| > 0 and
|I| ≤ (κ_1/2) φ(|E ∩ I|). [0,1] is not good, because κ_1 < 1 and φ < 1. Let 𝒥 be the set of good intervals none of
whose strict 8-adic ancestors is good. Its members have generation ≥ 1 (so length ≤ 1/8 < e^{−2}) and pairwise
disjoint interiors.

(a) 𝒥 covers almost all of E. Let x ∈ E be a Lebesgue density point of E that is not of the form i 8^{−j}, and let
I_j(x) ∈ 𝒟_j be the interval containing x. Then |I_j(x) \ E| ≤ |[x − 8^{−j}, x + 8^{−j}] \ E| = o(8^{−j}). So for
large j we have |E ∩ I_j(x)| ≥ |I_j(x)|/2, and therefore
(κ_1/2) φ(|E ∩ I_j(x)|) ≥ (κ_1/2) φ(|I_j(x)|/2) ≥ |I_j(x)|. Some I_j(x) is good, and the one with the smallest j
belongs to 𝒥. Almost every point of E is of this kind.

(b) Every I ∈ 𝒥 is contained in F. By inner regularity of Lebesgue measure and the continuity of φ, pick a compact
K ⊂ E ∩ I with φ(|K|) ≥ φ(|E ∩ I|)/2. Then |I| ≤ κ_1 φ(|K|), |K| ≤ |I| ≤ 1/8 < e^{−2}, and u ≤ −δ on K. By
Lemma 1.2, u ≤ −cδ on I.

(c) Each I ∈ 𝒥 is not too short. Its parent I* (of generation ≥ 0) is not good and satisfies
|E ∩ I*| ≥ |E ∩ I| > 0. So 8|I| = |I*| > (κ_1/2) φ(|E ∩ I*|) ≥ (κ_1/2) φ(|E ∩ I|).

By (a), Σ_{I∈𝒥} |E ∩ I| = |E| ≤ e^{−2}. Using (b), (c) and subadditivity,
  |F| ≥ Σ_{I∈𝒥} |I| ≥ (κ_1/16) Σ_{I∈𝒥} φ(|E ∩ I|) ≥ (κ_1/16) φ(|E|). ∎

**Corollary 1.4 (= H1)** [proved]. Let c ∈ (0,1), ε ∈ (0, 1−c), δ_0 > 0, and
  s_0 := min{ e^{−2}, (e² ε² κ_2 / 16)^{2/ε} },  κ_2 = 4^{−c} e^{−2/δ_0}/32.
Then |{u ≤ −cδ}| ≥ |E|^{c+ε} for every admissible u and every δ ≥ δ_0 with 0 < |E| ≤ s_0.

*Proof.* Let y := log(1/|E|) ≥ 2. By Theorem S it suffices to show y^{2(1−c)} e^{−εy} ≤ κ_2. Now
y^{2(1−c)} e^{−εy} ≤ y² e^{−εy} ≤ (4/(eε))² e^{−εy/2}, because max_y y² e^{−εy/2} = (4/(eε))². The right-hand side
is ≤ κ_2 if and only if y ≥ (2/ε) log(16/(e²ε²κ_2)), that is, |E| ≤ (e²ε²κ_2/16)^{2/ε}. ∎

**Remarks.**
- 1.5 (Where δ_0 enters.) Only through M/δ ≤ 2/(Λδ_0): the bound u ≤ 2√R on the disc must be small compared with δ.
  By H2 some dependence on δ_0 is unavoidable. Taking R = ρ²/Λ² with ρ = min{1, (1−c)δ_0} improves the factor
  e^{−2/δ_0} to a power of δ_0 (provided |E| ≤ k_0(ρ)); this is not needed.
- 1.6 (Degree-independence; the BNS route.) The proof above uses no polynomial inequality, so there is no polynomial
  constant whose degree-independence would need checking. For the record, in the BNS spreading lemma the threshold
  κ(δ_0, ε, c_0) is degree-independent. The Remez factor (4η)^k (for the Taylor polynomial of degree k) and the
  V. Markov bound for P^{(k+1)} enter only through k ≈ λn with λ independent of n, via conditions (2.7)–(2.9). The
  factor 2 in (2.6) is removed by applying the bound to P^M and letting M → ∞, and δ ≤ 1 is arranged by viewing
  P ∈ 𝒫_n as an element of 𝒫_{n'}. So their comparison-lemma threshold is degree-independent as well. The genuinely
  delicate step of that route, namely atomising μ while keeping control of sublevel sets near the singularities of
  U^μ, is avoided here. Applied to u = (1/n) log|P| (after the affine change [−1,1] → [0,1]), Lemma 1.2 is a spreading
  lemma for polynomials with |I| ≲ |E|^c (log(1/|E|))^{−2(1−c)} for every measurable E, in place of
  |I| ≤ |E|^{1/(2−c)+ε}. It is a classical two-constants and capacity argument; I make no novelty claim.
- 1.7 (Consistency with the examples.) In the H3 family (δ = 1), |F|/(|E|^c (log(e/|E|))^{−2(1−c)}) stays between
  0.69 and 1.91 (§4), while κ_2 = 4^{−c}e^{−2}/32 ≈ 0.003. In the H2 family δ → 0, so Theorem S does not apply
  uniformly.

---

## 2. H2 — VALID

**Construction.** Let c ∈ (0,1) and a ∈ (0, ½]. Choose an integer N ≥ 1 with ((1−a)/(1−2a))^N ≥ 1/c (any N works
if a = ½). Put
  u(x) := (1/N) log|1 − (1−x)^N|,  λ := −log(1 − (1−a)^N) > 0,  δ := λ/N.

**Admissibility.** The polynomial 1 − (1−z)^N has the N simple zeros z_j = 1 − ω^j (ω = e^{2πi/N}, 0 ≤ j < N), and
its leading coefficient has modulus 1. So |1 − (1−z)^N| = ∏_j |z − z_j|, and u = U^μ with
μ = (1/N) Σ_j δ_{z_j}, a probability measure, and C = 0. For x ∈ [0,1] we have (1−x)^N ∈ [0,1], so
0 ≤ 1 − (1−x)^N ≤ 1 and u ≤ 0 on [0,1].

**Sublevel sets.** For x ∈ [0,1] and t > 0, u(x) ≤ −t/N iff 1 − (1−x)^N ≤ e^{−t} iff (1−x)^N ≥ 1 − e^{−t}. Since
1 − e^{−λ} = (1−a)^N, we get E = {u ≤ −δ} = [0, a], so |E| = a. Next, F = {u ≤ −cδ} = [0, x_c] with
(1 − x_c)^N = 1 − e^{−cλ}. Put y := (1−a)^N ∈ (0,1), so e^{−λ} = 1 − y and e^{−cλ} = (1−y)^c ≤ 1 − cy (Bernoulli,
0 < c < 1). Hence (1 − x_c)^N ≥ c(1−a)^N ≥ (1−2a)^N by the choice of N, so x_c ≤ 2a. Also F ⊇ E. Therefore
  a = |E| ≤ |{u ≤ −cδ}| ≤ 2a.  [proved]

**Consequence.** Given ε ∈ (0, 1−c) and s_0 > 0, take a ∈ (0, min{s_0, ½}] with a < 2^{−1/(1−c−ε)}. Then
0 < |E| = a ≤ s_0 and |{u ≤ −cδ}| ≤ 2a < a^{c+ε} = |E|^{c+ε}. So no s_0 depending only on (c, ε) works for all
δ > 0. [proved] (Necessarily δ = λ/N is small here, by Corollary 1.4. For example, c = ½ and a = 10^{−4} give
N = 6931 and δ ≈ 1.0·10^{−4}; §4.)

---

## 3. H3 — VALID: explicit counterexamples at δ = 1, and the exact size of the loss

**Construction.** Let m ∈ (0, ½], a := m², W_0 := (1+m)/(1−m). Note √a = m = (W_0 − 1)/(W_0 + 1). Let
- ν_1 := ν_{[a,1]} and ν_2 := ν_{[1,1/a]} (arcsine measures, (P4));
- ν_2' := the image of ν_2 under s ↦ 1/s, a probability measure on [a,1] with density
  √a / (π x √((x−a)(1−x)));
- μ := m δ_0 + ν_1 − m ν_2'.

On [a,1] the density of ν_1 − mν_2' is (1 − m√a/x)/(π√((x−a)(1−x))) = √(x − m²) / (π x √(1−x)) ≥ 0, because
x ≥ a = m². So μ ≥ 0, μ(ℂ) = m + 1 − m = 1, and supp μ ⊂ {0} ∪ [a,1]. [proved]

**Lemma 3.1 (explicit potential)** [proved]. There is C ∈ ℝ such that u := U^μ + C satisfies u = 0 on [a,1],
u(0) = −∞, and for 0 < x < a
  u(x) = arccosh((1 + a − 2x)/(1 − a)) − m · arccosh((2a/x − 1 − a)/(1 − a)).

*Proof.* For z ≠ 0, log|z − 1/s| = log|z| + log|s − 1/z| − log s. Integrating against ν_2 gives
U^{ν_2'}(z) = log|z| + U^{ν_2}(1/z) − c_2 with c_2 := ∫ log s dν_2(s) ∈ [0, log(1/a)]. Hence, for 0 < x ≤ 1,
  U^μ(x) = m log x + U^{ν_1}(x) − m (log x + U^{ν_2}(1/x) − c_2) = U^{ν_1}(x) − m U^{ν_2}(1/x) + m c_2.
If x ∈ [a,1] then 1/x ∈ [1,1/a], so by (P4) U^μ(x) = log((1−a)/4) − m log((1/a − 1)/4) + m c_2 =: −C, a constant.
For 0 < x < a, (P4) gives U^{ν_1}(x) = log((1−a)/4) + arccosh((1+a−2x)/(1−a)) and
U^{ν_2}(1/x) = log((1/a−1)/4) + arccosh((2/x − 1 − 1/a)/(1/a − 1)), and
(2/x − 1 − 1/a)/(1/a − 1) = (2a/x − 1 − a)/(1−a). Finally U^μ(0) = −∞ because of the atom at 0. ∎

So u is admissible (u ≤ 0 on [0,1] is shown in Lemma 3.2), with μ a probability measure. In potential-theoretic
terms u = g_Ω(·,∞) − m g_Ω(·,0) for Ω = ℂ̂ \ [m²,1]: the weighted extremal function of incomplete-polynomial type.
This interpretation is not used.

**Lemma 3.2 (parametrisation, sign, monotonicity)** [proved]. For 0 < x < a put τ := (1+a−2x)/(1−a) > 1 and
V := τ + √(τ² − 1), so V decreases strictly from W_0 (x → 0) to 1 (x → a). Put Y := (W_0 V − 1)/(W_0 − V) ≥ 1. Then:
1. x = (W_0 − V)(W_0 V − 1) / (V (W_0 + 1)²);
2. (2a/x − 1 − a)/(1 − a) = (Y + 1/Y)/2, hence u(x) = log V − m log Y;
3. u(x) = −f(V), where f(V) := m log Y − log V satisfies f(1) = 0 and
   f'(V) = W_0 (V − 1)² / (V (W_0V − 1)(W_0 − V)) > 0 on (1, W_0).

So u < 0 on (0, a), u is strictly increasing and continuous on (0, a], u(x) → −∞ as x → 0⁺, and u(a⁻) = 0 = u on
[a, 1]. In particular u ≤ 0 on [0,1], and for every t > 0
  {x ∈ [0,1] : u(x) ≤ −t} = [0, x_t], where x_t ∈ (0, a) is the unique solution of u(x_t) = −t.

*Proof.* From a = ((W_0−1)/(W_0+1))² we get 1 − a = 4W_0/(W_0+1)² and 1 + a = 2(W_0²+1)/(W_0+1)². With
τ = (V + 1/V)/2:
x = (1 + a − (1−a)τ)/2 = [(W_0²+1) − W_0(V + 1/V)]/(W_0+1)² = (W_0 − V)(W_0V − 1)/(V(W_0+1)²), using
P := (W_0 − V)(W_0V − 1) = V(W_0² + 1) − W_0(V² + 1). This is (1).

For (2): 2a/x = 2(W_0 − 1)²V/P, so
(2a/x − 1 − a)/(1 − a) = [(W_0² − 1)²V − (W_0² + 1)P]/(2W_0P). The numerator equals
(W_0²−1)²V − (W_0²+1)²V + W_0(W_0²+1)(V²+1) = W_0[(W_0²+1)(V²+1) − 4W_0V] = W_0[(W_0V−1)² + (W_0−V)²].
So the quotient is [(W_0V−1)² + (W_0−V)²]/(2P) = (Y + 1/Y)/2. Since Y ≥ 1 (equivalently (W_0+1)(V−1) ≥ 0),
arccosh((Y + 1/Y)/2) = log Y, and arccosh τ = log V.

For (3): f'(V) = m(W_0²−1)/((W_0V−1)(W_0−V)) − 1/V. Over the common denominator V(W_0V−1)(W_0−V), the numerator is
m(W_0²−1)V − P = W_0(V²+1) − V[(W_0²+1) − m(W_0²−1)] = W_0(V² + 1) − 2W_0V = W_0(V−1)²,
because (W_0²+1) − m(W_0²−1) = [2(1+m²) − 4m²]/(1−m)² = 2W_0. Moreover V ↦ Y is increasing and Y → ∞ as V → W_0.
The remaining assertions follow from Lemma 3.1, because V is strictly decreasing in x. ∎

**Lemma 3.3 (the background term)** [proved]. For 0 < x < a,
  u(x) = m log x + B(V(x)),  B(V) := (1+m) log V − 2m log(((1+m)V − (1−m))/2).
B is increasing on [1, W_0], with 0 ≤ B'(V) ≤ (1−m)/V ≤ 1, B(1) = m log(1/a) = 2m log(1/m), and
  B(W_0) = β := (1+m) log W_0 − 2m log(2m/(1−m)) = 2m log(1/m) + (2 − log 4)m + O(m²).
Moreover β − B(V(x)) ≤ 12x/m for 0 < x < a.

*Proof.* By Lemma 3.2(1), m log x = m log(W_0−V) + m log(W_0V−1) − m log V − 2m log(W_0+1). Subtracting this from
u = log V − m log(W_0V−1) + m log(W_0−V) gives u − m log x = (1+m) log V − 2m log((W_0V−1)/(W_0+1)), and
(W_0V−1)/(W_0+1) = ((1+m)V − (1−m))/2. Next,
B'(V) = (1+m)/V − 2m(1+m)/((1+m)V − (1−m)) = (1−m²)(V−1)/(V((1+m)V − (1−m))). Since
(1+m)V − (1−m) ≥ (1+m)(V−1), this lies in [0, (1−m)/V]. The values at V = 1 and V = W_0 follow from
(1+m)W_0 − (1−m) = 4m/(1−m). Finally, by Lemma 3.2(1), using V ≤ W_0 and W_0V − 1 ≥ W_0 − 1,
W_0 − V = xV(W_0+1)²/(W_0V − 1) ≤ x W_0(W_0+1)²/(W_0 − 1) = 2(1+m)x/(m(1−m)²) ≤ 12x/m for m ≤ ½,
and β − B(V) ≤ max B' · (W_0 − V) ≤ W_0 − V. ∎

**Proposition 3.4 (sublevel lengths)** [proved]. Let c ∈ (0,1), m ∈ (0, ½], and t ∈ [c, 1]. Then
  e^{−(t+β)/m} ≤ x_t ≤ e^{12 e^{−c/m}} e^{−(t+β)/m},  and also x_t ≤ m² e^{−t/m}.

*Proof.* From −t = u(x_t) = m log x_t + B(V(x_t)) we get:
- B ≤ β gives the lower bound;
- B ≥ B(1) = 2m log(1/m) gives x_t ≤ m² e^{−t/m} ≤ m² e^{−c/m};
- then Lemma 3.3 gives β − B(V(x_t)) ≤ 12 m e^{−c/m}, which yields the upper bound. ∎

**Theorem 3.5 (H3)** [proved]. Fix c ∈ (0,1), take δ = 1, and the family u = u_m above, so that |E| = x_1 and
|F| = |{u ≤ −c}| = x_c. Then:
1. |E| ≤ m² e^{−1/m} → 0 as m → 0.
2. For m ≤ ½,
   ρ_m := |F| / (|E|^c (log(e/|E|))^{c−1}) ≤ e^{12e^{−c/m}} (57 m)^{1−c} → 0  (m → 0).
3. More precisely, with L := log(e/|E|),
   |F| = (2/e)^{2(1−c)} (1 + o(1)) |E|^c L^{−2(1−c)}  as m → 0.

Hence for every κ > 0 and every s_1 > 0 there is an admissible u with δ = 1, |E| < s_1 and
|{u ≤ −c}| < κ |E|^c (log(e/|E|))^{c−1}. No κ as in H3 exists.

*Proof of 2.* By Proposition 3.4, |F| ≤ e^{12e^{−c/m}} e^{−(c+β)/m}, |E|^c ≥ e^{−c(1+β)/m}, and
log(e/|E|) ≤ 1 + (1+β)/m. So ρ_m ≤ e^{12e^{−c/m}} [e^{−β/m}(1 + (1+β)/m)]^{1−c}. Next,
e^{−β/m} = W_0^{−(1+m)/m} (2m/(1−m))² ≤ 16m². For m ≤ ½ we have β ≤ 1.5 log 3 + 1/e < 2.02, so
1 + (1+β)/m ≤ 3.52/m. Together, ρ_m ≤ e^{12e^{−c/m}}(56.4 m)^{1−c}.

*Proof of 3.* By Proposition 3.4, |F|/|E|^c = e^{−(1−c)β/m} e^{O(e^{−c/m})} and L = 1 + (1+β)/m + O(e^{−c/m}).
Since β = 2m log(1/m) + O(m), we have mL → 1. Also W_0^{−(1+m)/m} = exp(−((1+m)/m)(2m + O(m³))) → e^{−2}, so
e^{−β/m} = 4m²e^{−2}(1 + O(m)). Hence |F|/(|E|^c L^{−2(1−c)}) = (4m²e^{−2}L²)^{1−c}(1+o(1)) → (2/e)^{2(1−c)}. ∎

**How much smaller can |{u ≤ −cδ}| be?** Along this family (δ = 1), |{u ≤ −c}| ≈ (2/e)^{2(1−c)}|E|^c L^{−2(1−c)}.
That is smaller than |E|^c L^{c−1} by the factor (2/e)^{2(1−c)} L^{−(1−c)} → 0, which is about (4m/e²)^{1−c}
(numerically (4m/e²)^{1−c} matches ρ_m to within 9% for m ≤ 0.01; §4). By Theorem S with δ_0 = 1, no admissible
(u, δ = 1) with |E| ≤ e^{−2} does better than κ_2|E|^c (log(1/|E|))^{−2(1−c)}. So the extra loss L^{−(1−c)} is
optimal in order. At δ = 1 the correct "log-corrected" lower bound is |E|^c (log(1/|E|))^{−2(1−c)} up to constants
depending on c. [proved: upper bound by Theorem 3.5, lower bound by Theorem S]

**Remarks.**
- 3.6 (What the background must do; heuristic, [not used]). Suppose E sits next to an atom of mass m at 0, and near
  0 we have u ≈ m log x + b, where b is the "background" raised by the other mass. Then
  |E| ≈ e^{−(δ+b)/m}, |F| ≈ e^{−(cδ+b)/m}, and |F|/|E|^c ≈ e^{−(1−c)b/m}. At δ = 1 we have L ≈ 1/m, so refuting
  the log-corrected bound needs b/m − log(1/m) → ∞.
  - An atom plus a constant (b ≤ 0) gives |F| ≥ |E|^c.
  - The catalog's two-atom configuration (masses m at 0 and 1−m at 1, u = m log x + (1−m) log(1−x) + H(m), with H
    the binary entropy) has b = H(m) = m log(1/m) + m + O(m²). That is exactly borderline. Moreover, at δ = 1 its
    set E also contains a component of length ≈ e^{−1} next to the big atom at 1, so it is not in the small-|E|
    regime at all; the catalog uses it with m fixed and δ → ∞.
  - The example above avoids both defects. Spreading the remaining mass over [m², 1] makes u ≡ 0 there (no extra
    component of E) and roughly doubles the background, to b = β ≈ 2m log(1/m).
- 3.7 (Extremality within one class) [proved; not needed]. If ũ is admissible with μ̃({0}) ≥ m, write
  ũ = m log|z| + ṽ, with ṽ subharmonic of Riesz mass ≤ 1 − m. Then ṽ(0) ≤ β. *Proof:*
  s := ũ − u = ṽ − (u − m log|z|) is subharmonic on ℂ \ [m²,1] (u − m log|z| = U^{ν_1 − mν_2'} + C is harmonic
  there), bounded above near ∞, and limsup s ≤ ũ(x) − 0 ≤ 0 at x ∈ [m², 1] (u is continuous on ℂ \ {0} and
  vanishes on [m²,1]). By the extended maximum principle s ≤ 0, and s(0) = ṽ(0) − β. So among potentials with an
  atom of mass m at the endpoint, this example raises the background at the atom as much as possible.

---

## 4. Numerical evidence (not used in the proofs)

All runs used one thread at `nice -n 10`, in double precision unless stated.
- `code_blind_N146/h3_extremal.py`
  - For m ∈ {0.3, 0.1, 0.05}, the mass of ν_1 − mν_2' equals 1 − m to 12 digits.
  - U^μ + C, computed by quadrature from the explicit density, agrees with the closed form
    g_Ω(·,∞) − m g_Ω(·,0) to ≤ 4·10^{−13}. Test points: inside (0,a), inside (a,1), outside [0,1], and off the
    axis.
  - max_{[0,1]} u = 0 on a grid.
  - Sublevel lengths solved in log scale for m down to 0.005, c ∈ {¼, ½, ¾}. ρ_m decreases like (4m/e²)^{1−c}
    (for example c = ½: ρ = 0.297, 0.113, 0.0536 at m = 0.1, 0.02, 0.005). |F|/(|E|^c L^{−2(1−c)}) drifts slowly
    towards (2/e)^{2(1−c)} (for c = ½: 1.20, 0.87, 0.78 at m = 0.1, 0.02, 0.005; the limit is 0.736).
- `code_blind_N146/spreading_check.py`
  - max of g/(2√dist) over 2·10^4 random points is 0.99996, so the constant 2 in Lemma 0.1 is sharp.
  - 30 564 random tests of Lemma 1.1 (random discrete admissible u, δ ∈ {0.05, 0.3, 1}, random I, R ∈ {2ℓ, 10ℓ,
    100ℓ}): max of sup_I u − [M − (M+δ)θ] is −0.047 < 0.
- `code_blind_N146/lemma_algebra_check.py`: 2·10^5 random (c, δ_0, k, δ) for the parameter choice in Lemma 1.2. There
  were no violations of ℓ ≤ R/2 or of M − (M+δ)θ ≤ −cδ.
- `code_blind_N146/h2_check.py` (50 digits): for c ∈ {0.05, 0.5, 0.95} and a ∈ {½, 0.2, 10^{−2}, 10^{−4}},
  |E|/a = 1 exactly and |F|/a ∈ [1.03, 1.99].

---

## 5. Notes for the comparison with the written proof (left to the coordinator; blind here)

A written proof of H1 should contain, in some form, the following, which are the places where gaps typically hide:
1. An upper bound for u off [0,1] near [0,1] (here Bernstein–Walsh together with g ≤ 2√dist). Without it the
   two-constants argument has no outer constant. The bound must use u ≤ 0 on all of [0,1] and μ(ℂ) ≤ 1.
2. A lower bound for the harmonic measure, or Green-type function, of an arbitrary measurable E ∩ I that depends
   only on |E ∩ I|. Here this is cap ≥ |·|/4 on ℝ plus Frostman's inequality U^ν ≥ log cap valid on all of ℂ, which
   removes any exceptional-set issue.
3. Passage to compact subsets: E is only a G_δ set, since u is usc. The stopping rule must leave room for inner
   regularity (here the factor κ_1/2 versus κ_1).
4. The covering and stopping-time step must not lose the exponent. Here this is done through subadditivity of φ on
   (0, e^{−2}]. A plain power t^{c+ε} works equally well for H1 itself.
5. The δ_0-dependence enters only via (outer bound)/δ.

If a written proof follows BNS (atomisation plus the polynomial comparison lemma), the points to audit are: the
uniformity of the approximation (1/n) log|P_n| → U^μ near the support of μ on [0,1], the level shifts δ → δ ± o(1),
and the normalisation ‖P_n‖_{[0,1]} versus u ≤ 0.

For H3, the catalog's two-atom configuration, or an atom plus a constant, does not give small |E| with a ratio
tending to 0 at δ = 1 (Remark 3.6). Heuristically, the background at the atom must exceed m log(1/m) by an
unbounded multiple of m, without creating other components of E.
