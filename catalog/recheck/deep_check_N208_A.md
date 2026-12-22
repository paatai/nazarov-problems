Curated by Paata Ivanisvili

# N208, reader A: complete reading of arXiv:2602.20462

P. Durcik, P. Ivanisvili, J. Roos, X. Xie, "Sharp isoperimetric inequalities on the Hamming cube II: The critical exponent"

Date: 22 December 2026, started 07:25, finished 07:49 Pacific time.

**Conflict of interest, stated openly.** Paata Ivanisvili, the curator of the collection, is a co-author of this paper, of its predecessor, of the quoted paper of Beltran, Ivanisvili and Madrid, and of the source of the question. The check was made by another reader. Nothing was taken on trust from the authors: every step was derived again, and the complete computer-assisted part was redone with my own programs, written from the text of the paper. The authors' code was neither run nor read. No other check of this paper was opened.

## 1. Verdict

**VALID AFTER REPAIR**, for Theorem 1.1, for the stronger inequality (2.5), for Theorems 1.2 and 1.3, for (1.4), and for the answer to N208: **σ(p) = 1 for every p ≥ 1; in particular σ(1) = 1.**

The repairs are three additions of one line each (Section 8, R1-R3): a missing sign f′(1/2) > 0 in Case LJQ; a lower bound for (3.12) that is not justified on a part of the rectangle which the theorem does not need; and a monotonicity in the predecessor that is proved on [1/4,1/2] but needed on [1/8,1/2]. All three are carried out below. No statement, constant or case changes, and no new idea is needed.

All numerical claims were verified on their whole parameter range, by two programs with different arithmetic and different methods. The paper needs only positivity; the certified lower bounds are at least 4.9·10⁻⁴.

## 2. Source read

* arXiv:2602.20462v1 of 24 February 2026, the only version (v2 does not exist on the day of this report); 14 pages. MD5 of the PDF `3c82fb3bef6b4fd1788455fa7088de8d`; of the e-print archive `a04a5769034fb6996c9755dccf3ab0cb`; of `main.tex` `3778446af8e3a81888be3c0359379628`. TeX source and PDF were both read completely. No withdrawal, no journal reference; two authors list it as "submitted" on their web pages.
* Predecessor [9]: arXiv:2407.12674v2 of 3 September 2026 (final version; Adv. Math. 503 (2026), 111264), 46 pages, PDF `4681a27fa3ef4c13475aaeaec8884d0d`, `main-v2.tex` `980bf65537371d51aeef541106c20f18`.
* Kahn-Park [17]: arXiv:1909.04274v2. Beltran-Ivanisvili-Madrid [2], below BIM: arXiv:2303.06738v1. Source of the question: Discrete Analysis 2018:1, Section 3.6 (arXiv:1706.01930v2).

## 3. Match with the question

*Objects.* The question uses A ⊂ {−1,1}ⁿ with |A| = 2ⁿ⁻¹ and w_A(x) = number of boundary edges at x, on both sides of the boundary. With h_A(x) = number of neighbours outside A for x ∈ A and h_A = 0 off A, this is w_A = h_A + h_{A^c}. The two terms have disjoint supports, so w_A^{p/2} = h_A^{p/2} + h_{A^c}^{p/2} for p > 0. In (50) of the source E is the mean over the cube and the infimum runs over n and A. In the paper |A| is the normalized measure, so the condition is |A| = 1/2. Same graph, same normalization, same quantifiers.

*Lower bound, p = 1.* Both A and A^c have measure 1/2, which Theorem 1.1 allows (|A| ≤ 1/2). It gives E√h_A ≥ ½√(log₂2) = ½ and E√h_{A^c} ≥ ½. The sum is E√w_A ≥ 1, which is (1.4).

*Lower bound, p > 1.* w_A takes values in {0,1,2,…}, and m^{p/2} ≥ m^{1/2} for every such m and p ≥ 1. Hence E w_A^{p/2} ≥ E√w_A ≥ 1.

*Upper bound.* For a half-cube w_A ≡ 1, so E w_A^{p/2} = 1 for every p and every n ≥ 1.

So σ(p) = 1 for all p ≥ 1, and the infimum is attained. With σ(p) = 0 for p < 1 (Hamming balls: for n odd and the majority set, E w^{p/2} is of order n^{(p−1)/2}) the function σ is completely determined. Nothing of the question remains open. The paper proves more than is needed: each side alone contributes at least ½, and all measures |A| ≤ ½ are covered.

## 4. The proof, item by item

### 4.0 Notation and constants

ℓ = log(1/x), log natural. α₀ = 4√2−5 = 0.65685…, α₁ = 3−2√2 = 0.17157….

* L(x) = x√(log₂(1/x)).
* Q(x) = (2/3)x(1−x)(4√2−3+4α₁x), Q′(x) = (2/3)(4√2−3) − 4α₀x − 8α₁x², Q″(x) = −4α₀ − 16α₁x.
* I = φ∘Φ⁻¹, w = 29/32, K = 1/(2I(16/29)) = 1.26395256666…, J(x) = K·I((1−x)/w), J′(x) = (K/w)Φ⁻¹((1−x)/w), J·J″ = −γ with γ = K²/w² = 1.94520560874….
* x₁ = 1−w/2 = 35/64 is the maximum point of J; J(x₁) = 0.50424411926…, J′(1/2) = 0.18133773471….
* B = L on [0,¼], Q on [¼,½], J on [½,1].

B is continuous (L(¼) = Q(¼) = √2/4, Q(½) = J(½) = ½), B(0) = B(1) = 0, B increases on [0,x₁] and decreases on [x₁,1]. With c = (x+y)/2:

G₁(x,y) = √((y−x)²+B(y)²) + B(x) − 2B(c),  G₂(x,y) = y−x+(√2−1)B(y) + B(x) − 2B(c).

*Checked:* interpolation values and derivatives of Q, J·J″ = −γ, γ ∈ [1.945,1.946], x₁, the enclosures (2.7) for J and |J′|. All correct.

### 4.1 The induction (quoted from Kahn-Park)

*Claim.* If B: [0,1]→[0,∞), B(0) = B(1) = 0 and max(G₁,G₂) ≥ 0 for all 0 ≤ x ≤ y ≤ 1, then E√h_A ≥ B(|A|) for all n and A.

Kahn and Park write the argument for β = log₂(3/2) and B = 2x(1−x); the general form is BIM, Lemma 2.1. I read their argument too: with α = E′h_{A₀}^β and z = |(A₀∖A₁) ∩ supp h_{A₀}| ≤ min(α, y−x) (after a reduction to A₁ ⊂ A₀), the bound (α^{1/β}+z^{1/β})^β+(y−x−z) decreases in z; z = y−x gives G₁ and z = α gives G₂. It works for every β ∈ [½,1] and every B ≥ 0. Own, shorter proof:

* n = 0: A is empty or everything, h_A = 0 = B(|A|).
* n−1 → n: let A₀, A₁ ⊂ {0,1}ⁿ⁻¹ be the two sections of A, ordered so that y = |A₀| ≥ x = |A₁|. Let D = A₀∖A₁ and let E′ be the mean over {0,1}ⁿ⁻¹. Then |D| ≥ y−x, |A| = (x+y)/2 and

  2E√h_A = E′[1_{A₀}√(h_{A₀}+1_D)] + E′[1_{A₁}√(h_{A₁}+1_{A₁∖A₀})] ≥ E′[1_{A₀}√(h_{A₀}+1_D)] + E′√h_{A₁}.

  The last term is ≥ B(x) by induction. The first term has two lower bounds.
  (a) Minkowski for the vector (√h_{A₀}, 1_D): it is ≥ √((E′√h_{A₀})²+|D|²) ≥ √(B(y)²+(y−x)²).
  (b) √(m+1) ≥ 1+(√2−1)√m for every integer m ≥ 0. There is equality for m = 0, 1, and (√(m+1)−1)/√m = √m/(√(m+1)+1) increases in m. So the first term is ≥ |D|+(√2−1)E′√h_{A₀} ≥ y−x+(√2−1)B(y).

  Hence 2E√h_A ≥ 2B(|A|) + max(G₁,G₂)(x,y) ≥ 2B(|A|). ∎

*Result:* correct. Only dyadic x, y are needed.

### 4.2 B = max(L,Q) ≥ L on [0,½] (Lemmas 2.3, 2.4; [9, Lemmas 5.6, 5.8, 5.9])

L′ = (ℓ−½)/√(ℓ log2), L″ = −(ℓ+½)/(2√(log2)·x·ℓ^{3/2}) < 0, L‴ = (ℓ²−¾)/(2√(log2)·x²·ℓ^{5/2}), L⁗ = (−ℓ³+ℓ²/4+3ℓ/4−15/16)/(√(log2)·x³·ℓ^{7/2}).

So L is concave, and L‴ > 0 for x < e^{−√3/2} = 0.4206…. On (0,½] we have L⁗ < 0: the numerator is −0.6306 at ℓ = log 2 and its derivative −3ℓ²+ℓ/2+¾ is negative for ℓ ≥ log 2. Also Q″ < 0 on [0,1] and Q′(½) = 2−4√2/3 > 0, so Q′ > 0 on [0,½].

* [0,¼]: (L−Q)‴ > 0, so (L−Q)′ is strictly convex. It is +∞ at 0 and −0.12445… at ¼, so it has exactly one zero. L−Q vanishes at 0 and ¼ and first increases, then decreases: L ≥ Q.
* [¼,½]: (L−Q)″ is concave with end values 0.53755… and 1.51662…, so it is positive. L−Q is convex and vanishes at both ends: L ≤ Q.

*Result:* correct. Theorem 1.1 follows from (2.5).

### 4.3 Case J: ½ ≤ x ≤ y ≤ 1

Put x = c−u, y = c+u. By concavity 2J(c)−J(x) ≥ J(y) ≥ 0, so G₁ ≥ 0 is equivalent to F(u) ≥ 0 with

F(u) = J(y)² − J(x)² + 4u² − 4J(c)² + 4J(c)J(x).

F(0) = F′(0) = 0, and with JJ″ = −γ

F″(u) = 2(J′(y)²−J′(x)²) + 8 − 4γJ(c)/J(x).

* x ≥ x₁: J decreases, so J(c)/J(x) ≤ 1 and 8−4γ > 0. (J′²)″ = 2γ(γ+J′²)/J² > 0 and (J′²)′ = −2γJ′/J ≥ 0 on [x₁,1), so J′(y)² ≥ J′(x)². Hence F″ > 0.
* ½ ≤ x ≤ x₁: 0 ≤ J′(x) ≤ J′(½), J(c) ≤ J(x₁), J(x) ≥ J(½) = ½, so F″ ≥ 8 − 2J′(½)² − 8γJ(x₁) = 0.0873653….

F is continuous up to y = 1, so F ≥ 0 on the whole range. *Result:* correct, no computation beyond one evaluation. This is the place where γ < 2 (that is, w above the value 0.8957… of the predecessor) is used.

### 4.4 Case Q: 0 ≤ x ≤ y ≤ ½ (quoted: [9, Prop. 6.2])

The proof in [9] for β = ½ was read and is correct after repair R3. The following own proof is shorter and needs no computer.

If c ≤ ¼, then B(c) = L(c) and B ≥ L, so G₁[B] ≥ G₁[L]. If c ≥ ¼, then B(c) = Q(c) and B ≥ Q, so G₁[B] ≥ G₁[Q]. It suffices to prove (i) and (ii).

**(i) G₁[L] ≥ 0 for 0 ≤ x ≤ y ≤ ½** (BIM, Lemma 2.2 with β = ½). Let x = ty, a = log₂(1/y) ≥ 1. After division by y the claim is

√(a+(1−t)²) + t√(a+log₂(1/t)) ≥ (1+t)√(a+log₂(2/(1+t))).

Let X = (1−t)² with probability 1/(1+t) and X = log₂(1/t) with probability t/(1+t). The claim says (E√(a+X))²−a ≥ log₂(2/(1+t)). The left side is non-decreasing in a by Cauchy-Schwarz, so a = 1 suffices. Put s = 1−t, k = 1/(2log2). Then

* −log₂(1−s) ≥ 2k(s+s²/2) (Taylor);
* log₂(2/(2−s)) ≤ ks+(1−k)s². The difference g vanishes at s = 0, 1, and (2−s)g′/s = 4−5k−2(1−k)s changes sign once, from + to −.

With P = 1+2ks+ks² and R = 1+ks+(1−k)s² it remains to show √(1+s²)+(1−s)√P ≥ (2−s)√R. Squaring twice, it suffices that 4(1−s)²(1+s²)P ≥ ((2−s)²R−(1−s)²P−1−s²)². The difference equals −s²(1−s)²v(s)/(4log²2) with the quartic v printed in BIM (identity checked symbolically). The coefficients of v, from s⁴ down to s⁰, are 0.3766, 1.4224, −1.7473, −3.0517, −2.8062, so v has one positive root; v(1) = 32log²2−32log2+1 = −5.806 < 0, so v < 0 on [0,1]. ∎

**(ii) G₁[Q] ≥ 0 for y ∈ [¼,½], 0 ≤ h = y−x ≤ y.** Put T = α₀+4α₁y−2α₁h. By Taylor for the cubic Q, 2Q(y−h/2)−Q(y−h) = Q(y)+h²T, so

h²+Q(y)²−(2Q(c)−Q(x))² = h²R(h,y), R = 1−2Q(y)T−h²T².

∂²R/∂h² = −2T²+16α₁hT−8α₁²h² ≤ −2T(T−8α₁h), and T−8α₁h ≥ α₀−3α₁ = 10√2−14 > 0. So R is concave in h on [0,y] and it suffices to look at the two ends.

* h = 0: with y = ½−t, R = 1−⅓(1−4t²)(3−4α₁t)(1−4α₁t) ≥ 0, since all factors are positive and 1−4t², (3−4α₁t)/3, 1−4α₁t are ≤ 1.
* h = y: R(y,y) = (½−y)(2−0.65377…y−1.14997…y²−0.19624…y³), and the cubic is ≥ 1.36 on [0,½]. ∎

*Result:* correct.

### 4.5 Case LJQ: 0 ≤ x ≤ ¼, ½ ≤ y ≤ 1, x+y ≤ 1

Here c ∈ [¼,½], so B(x) = L(x), B(y) = J(y), B(c) = Q(c). For a cell of a partition x̲, x̄, y̲, ȳ denote its ends.

**I.** [1/16,¼]×[½,¾]. The printed bound is valid: L and Q increase on the ranges that occur (c ≤ ½), the minimum of the concave J on an interval is at an end, y−x ≥ ¼. (3.3) verified; true size > 0.0018.

**II.** The rest (x ≤ 1/16 or y ≥ ¾). G ≥ G₂ and ∂ₓ²G₂ = L″(x)+2α₀+4α₁(x+y) increases in x (L‴ > 0) and in y, so it is ≤ its value −0.60458… at (¼,1). G₂ is concave in x, and only the ends of the x-sections matter: x ∈ {0,1/16} for y ≤ ¾, x ∈ {0,1−y} for y ≥ ¾.

* x = 0: f(y) = y+(√2−1)J(y)−2Q(y/2), f(½) = f(1) = 0. J⁗ = −γ(γ+2J′²)/J³ < 0, so f″ = −γ(√2−1)/J−½Q″(y/2) is strictly concave. f″(½) = 0.04539…, f″(9/16) = 0.10035…, f″(4/5) = −0.28632…, so f″ changes sign once, at some y₀ ∈ (9/16,4/5). f′ increases up to y₀ and then decreases. **f′(½) = 0.04651… > 0 (needed, missing in the paper: R1)** and f′(15/16) = −0.09509…. So f′ is first positive, then negative, and f ≥ 0.
* x = 1/16, y ∈ [½,¾]: (3.7) verified, > 0.00147.
* x = 1−y: G₂ = 2y−2+(√2−1)J(y)+L(1−y) is concave in y, 0 at y = 1 and 0.02851… at y = ¾.

*Result:* correct with R1.

### 4.6 Case LJ: 0 ≤ x ≤ ¼, y ≥ ½, x+y ≥ 1

In c ∈ [½,⅝], u ∈ [c−¼,1−c]: G₂ = 2u+(√2−1)J(c+u)+L(c−u)−2J(c) is concave in u.

* u = c−¼: (3.8) verified, > 0.0285 (the printed bound is valid by concavity and unimodality of J).
* u = 1−c: g(c) = 2(1−c)+L(2c−1)−2J(c), g(½) = 0, g′ = −2+2L′(2c−1)−2J′(c). L′ and J′ decrease, so g′ ≥ 0.26848… on (½,9/16], ≥ 0.30031… on [9/16,19/32], ≥ 0.17096… on [19/32,⅝].

*Result:* correct.

### 4.7 Case QJQ: ¼ ≤ x ≤ ½ ≤ y, x+y ≤ 1

D = 2Q(c)−Q(x), E(x,y) = (y−x)²+J(y)²−D². E ≥ 0 implies G₁ ≥ 0. By concavity D ≥ Q(y) ≥ 0. Further ∂ₓD = Q′(c)−Q′(x) ≤ 0 and ∂_yD = Q′(c), which is ≥ 0 only for c ≤ q\* = 0.528320263509…, the zero of Q′.

* y ≤ 33/64: ½∂_yE = y−x+JJ′(y)−D·Q′(c). Here c ≤ 65/128 < q\*. JJ′ decreases on [½,¾], because (JJ′)′ = J′²−γ and the convex J′²−γ is −1.9123… and −1.2561… at the ends. So the printed bound is valid; (3.11) verified, > 0.0067. Hence E(x,y) ≥ E(x,½), and with h = ½−x

  E(x,½) = h³(2α₁−h(1−2α₁h)²) ≥ 0 for 0 ≤ h ≤ ½:

  the bracket decreases in h (derivative −(1−2α₁h)(1−6α₁h) < 0) and vanishes at h = ½, since (1−α₁)² = 4α₁. This agrees with the factorization ¼(1−2x)³p_β(x) of [9, §6.5].
* 33/64 ≤ y ≤ ¾: (3.12). The printed bound replaces D by D(x̲,ȳ), which needs (x̲+ȳ)/2 ≤ q\*. On the rectangle c goes up to ⅝, so the bound is not justified on all cells: R2. The theorem needs only x+y ≤ 1. The printed bound on the cells that meet x+y ≤ 1, each with (x̲+ȳ)/2 < q\* checked, gives E > 0.00104 there. With the correct supremum of D, (3.12) is verified on the whole rectangle, E > 0.00104; the mean value form gives > 0.00105.

*Result:* correct with R2.

### 4.8 Case QJ: ¼ ≤ x ≤ ½ ≤ y ≤ 1, x+y ≥ 1

* y ≤ ⅝ (then x ≥ ⅜): M = 2J(c)−Q(x) > 0, g = (y−x)²+J(y)²−M², −½∂ₓg = y−x+M(J′(c)−Q′(x)). The printed bound treats the signs of J′ correctly and is valid. (3.13) verified, > 0.0099 on [¼,½]×[½,⅝]. So g(x,y) ≥ g(½,y) for x ∈ [1−y,½], and g(½,y) ≥ 0 is Case J with x = ½ (Q(½) = J(½)).
* y ≥ ⅝: (3.14). The printed bound is valid, since J decreases on [⅝,1], Q increases on [¼,½] and y−x ≥ ⅛. Verified, > 0.00049.

*Result:* correct.

### 4.9 The cases cover the triangle

y ≤ ½: Q. x ≥ ½: J. Otherwise x ≤ ½ ≤ y: x ≤ ¼ gives LJQ (x+y ≤ 1) or LJ (x+y ≥ 1); x ≥ ¼ gives QJQ or QJ. The piece of B used at c is the right one in each case. With 4.1 this proves (2.5), and with 4.2 Theorem 1.1. ∎

### 4.10 A second route through the mixed cases, without the case distinction

As a control I proved the mixed part (x ≤ ½ ≤ y) again, without the lower bounds printed in Section 3 of the paper. Together with 4.3 and 4.4 this is a second complete proof of the two-point inequality; it does not need (3.3), (3.7), (3.8), (3.12), (3.14).

* Strip 0 ≤ x ≤ 1/64, ½ ≤ y ≤ 1: ∂ₓG₂ ≥ −1+L′(1/64)−Q′(¼) = −1+2.15500…−1.02859… > 0, because B′(c) ≤ Q′(¼) for c ≥ ¼. So G₂(x,y) ≥ G₂(0,y) = f(y) ≥ 0 (4.5).
* All (x,y) with x ≥ 1/64, y−x ≥ 1/16: max(G₁,G₂) > 0 by direct enclosure of B; only its monotonicity on [0,x₁] and [x₁,1] is used. 499,518 cells, no failure. This also covers the parts of Cases J and Q away from the diagonal.
* What remains are mixed points with y−x ≤ 1/16; they lie in the square [7/16,½]×[½,9/16]. In the notation of 4.7 and 4.8 the mean value form gives there ½∂_yE > 0.03 on the cells that meet x+y ≤ 1, and −½∂ₓg > 0.03 on those that meet x+y ≥ 1 (`corner.py`). So for x+y ≤ 1 we have E(x,y) ≥ E(x,½) ≥ 0 (the polynomial in 4.7), and for x+y ≥ 1 we have g(x,y) ≥ g(½,y) ≥ 0 (Case J).

### 4.11 The other statements of the paper

* **(1.2):** Cauchy-Schwarz, (E√h_A)² ≤ E h_A·|∂A|. Correct. For the majority set the two sides have order n^{1/2} and n^{γ/2} for the exponent γ of the factor, so γ > 1 is impossible, as claimed.
* **Exponents β ≥ ½:** Hölder with p = 2β, as in [9, Lemma 5.1]. Correct.
* **Theorem 1.2:** for S = B∪W, |S| = ½: ½ ≤ E√h_S ≤ E h_S1_B+√n|W|, and E h_S1_B = |∇(A,B)|. Correct.
* **(2.6):** the bound I(x) ≥ √2·x√(log(1/x))·(1−ε) of [9, Prop. 5.11] was derived again (from Φ(t) ≤ φ(t)/|t|). ε decreases in u = log(w/x) for u ≥ 1; at x = 1/64 the constant is (√2/(2wI(16/29)))(1−ε) = 1.01732… > 1. Correct.
* **Theorem 1.3:** ‖f−Ef‖₁ = 2|A|(1−|A|) and ‖∇f‖₁ = ½(E√h_A+E√h_{A^c}). (4.1) is needed for x ≤ ½: on [0,1/64] G_P(x) ≥ x·g_{P,1}(x) with g_{P,1} decreasing and g_{P,1}(1/64) = 0.23227… > 0.2; on [1/64,¼] (4.2) verified, > 0.0129; on [¼,½] (4.3) verified, > 0.0334, and G_P(½) = 0. Correct.
* **Section 5:** 1−(T_ρf)² = 4p·s_f+O(n²p²), hence √(1−(T_ρf)²) = 2√(p·s_f)+O(np). Division by 2√(p(1−p)) and p → 0 gives (1.4). Correct.
* **Remarks 2.1, 2.2:** not part of the proof. Numerically consistent: at w = 0.8975 the two-point inequality has certified violations (for example x = 0.49999917…, y = 0.54566421…), at w = 29/32 none was found.

## 5. Quoted results

| quoted | used for | where published | result |
|---|---|---|---|
| Kahn-Park induction | 4.1 | Proc. AMS 148 (2020), 4213-4224; general form BIM, Lemma 2.1 | quoted correctly; own proof in 4.1 |
| [9, Lemma 3.2]: (J′)² convex | J, QJQ | Adv. Math. 503 (2026) | correct, one line |
| [9, Lemmas 5.6, 5.8, 5.9] | L, Q, L ≤ B | same | correct, derived again for β = ½ (4.2) |
| [9, Prop. 6.2] | Case Q | same | correct after R3; own proof in 4.4. Its two computer claims for β = ½ are also verified (Section 6) |
| BIM, Lemma 2.2 | inside [9, Prop. 6.2] | Trans. AMS, doi 10.1090/tran/9743 (2026) | correct, derived again for β = ½ (4.4 (i)) |
| [9, Lemma 6.7] | LJQ | Adv. Math. | correct |
| [9, §6.5]: monotonicity of 2Q(c)−Q(x); case y = ½ | QJQ | same | the monotonicity in y holds only for c ≤ q\* (R2); case y = ½ correct |
| [9, Prop. 5.11] | (2.6), only for Theorem 1.3 | same | correct |
| [9, Lemma 5.1] | remark on β ≥ ½ | same | correct |

The hypotheses are satisfied at every place of use. For N208 only Theorem 1.1 with |A| = ½ is needed, so (2.6), Section 4 of the paper and [9, Prop. 5.11] are not needed.

## 6. Computations

All runs on one core with low priority, together about three minutes, far below 2 GB of memory.

**Program 1** (C++, `iv.hpp`, `verify.cpp`). Own interval type on IEEE doubles, every result moved one ulp outward. Own log (atanh series), exp (Taylor and squaring), π (Machin), Φ(s) = ½+φ(s)·Σ s^{2k+1}/(2k+1)!!, all with explicit remainder bounds; Φ⁻¹ by a verified bracket. Apart from exact operations (scaling by powers of 2, stepping to the next double) the only library function trusted inside an enclosure is the correctly rounded square root. Test of the library: 4000 random points, ten functions, comparison with 200-bit ball arithmetic, no violation. Method: recursive halving with the lower bounds printed in the paper, after their validity was proved (Section 4); (3.12) with the corrected bound.

**Program 2** (`verify2.py`). Ball arithmetic (Arb), 80 bits, different method: value at the midpoint minus bounds of the partial derivatives times the half-widths. No monotonicity of Q is used in (3.12).

| claim | region | claimed | program 1, claimed level: cells, smallest bound | program 1, higher level: cells | program 2: cells | sampled minimum |
|---|---|---|---|---|---|---|
| (3.3) | [1/16,¼]×[½,¾] | 10⁻⁶ | 5506, 1.377·10⁻⁶ | > 0.0018: 28873 | > 0.0018: 118 | 0.001879 at (¼,½) |
| (3.7) | y ∈ [½,¾] | 10⁻⁴ | 29, 2.81·10⁻⁴ | > 0.00146: 70 | > 0.00147: 8 | 0.001477 |
| (3.8) | c ∈ [½,⅝] | 0.01 | 5, 0.01209 | > 0.028: 13 | > 0.0285: 8 | 0.028515 at c = ½ |
| (3.11) | [¼,½]×[½,33/64] | 10⁻⁵ | 454, 2.96·10⁻⁵ | > 0.0066: 2839 | > 0.0067: 11 | 0.006776 at (¼,33/64) |
| (3.12), corrected bound | [¼,½]×[33/64,¾] | 10⁻⁷ | 4540, 3.24·10⁻⁷ | > 0.00104: 17164 | > 0.00105: 373 | 0.001062 near (0.486,33/64) |
| (3.12), printed bound, only cells meeting x+y ≤ 1 | same | 10⁻⁷ | 4116, 3.24·10⁻⁷ | > 0.00104: 15937 | | |
| (3.13) | [¼,½]×[½,⅝] | 10⁻⁵ | 1375, 1.166·10⁻⁴ | > 0.0098: 5359 | > 0.0099: 26 | 0.009937 at (¼,⅝) |
| (3.14) | [¼,½]×[⅝,1] | 10⁻⁷ | 2959, 1.98·10⁻⁷ | > 0.00048: 5548 | > 0.00049: 123 | 0.000497 at (½,⅝) |
| (4.2) | [1/64,¼] | 10⁻⁴ | 24, 2.95·10⁻⁴ | > 0.0128: 96 | > 0.0129: 10 | 0.012974 |
| (4.3) | [¼,½] | 10⁻⁴ | 27, 9.67·10⁻⁴ | > 0.033: 228 | > 0.0334: 6 | 0.033478 |
| [9, 6.2.1], β = ½, h = ¼, y ∈ [¼,⅜] and [⅜,½] | | 0.01; 0.001 | 0.0928; 0.00303 | | | |
| [9, Lemma 6.4], β = ½ | [¼,½]² | 0.01 | 16, 0.0137 | > 0.1: 190 | | |

The union of the cells is the whole region in every line.

**Point evaluations** (program 1, enclosures of width below 10⁻¹¹; all claims of the paper hold):

| quantity | value | claim |
|---|---|---|
| γ | 1.94520560874… | in [1.945,1.946] |
| bound for F″ in Case J.II | 0.08736534017… | in [0.08,0.09] |
| J′(½)²−γ, J′(¾)²−γ | −1.91232…, −1.25614… | < −1 |
| f″(½), f″(9/16), f″(4/5) | 0.045393…, 0.100355…, −0.286329… | > 0.03, > 0.05, < −0.2 |
| f′(½) | 0.046517… | not in the paper, needed > 0 |
| f′(9/16), f′(15/16) | 0.051323…, −0.095091… | > 0.05, < −0.08 |
| L″(¼)−½Q″(⅝) | −0.604581… | < −0.6 |
| G_LJQ(¼,¾) | 0.028515… | > 0.01 |
| bounds of g′ | 0.268485…, 0.300315…, 0.170963… | ≥ 0.26, 0.3, 0.17 |
| Q′(33/64) | 0.051546… | > 0 |
| constant in (2.6) at 1/64 | 1.017325… | > 1 |
| g_{P,1}(1/64) | 0.232271… | > 0.2 |

**Program 3** (`direct.cpp`): the direct enclosure of 4.10, 499,518 cells, depth ≤ 9 below squares of side 1/64. The corner square of 4.10 needs 12 and 8 cells (`corner.py`, arithmetic of program 2).

**Symbolic checks** (`algebra.py`): all identities of 4.2-4.7, the quartic of BIM, the factorization in [9, §6.5], the polynomial p_{y,½}(h) of [9, Lemma 6.4], the derivatives of L and J. All exact.

**Comparison with the published cells.** After my own verification was complete, I tested the authors' list of cells (data file `partitions.py` in the arXiv source, not their program) with my bounds. The cells tile the regions. The minima agree with those listed there, for example 5506 cells and 1.3777·10⁻⁶ for (3.3). For (3.12), 161 of the 4498 cells have (x̲+ȳ)/2 > q\*, and with the correct bound 14 of them fail. None of the 161 meets x+y ≤ 1, so the published list is sufficient for the theorem, but it does not prove (3.12) on the whole rectangle.

MD5: `iv.hpp` 0e4936b54cc662a291a0adab85306d3a, `verify.cpp` a60eb45fd6ba4de4ed8c0519ef59c021, `verify2.py` bcde709831eb8f3043be5933183352de, `direct.cpp` 78c011cba5d7a385478d11d0d0291aeb, `repair312.cpp` 7c8a49c7cba6a7a81cd1ff43d15f554b, `corner.py` b4a38fca7f9e6a164352ee178e6feeab, `envelope.cpp` 3ac34acc90a01cd75feb19babc551a1b, `algebra.py` b51d8ef865aff7215fc5d119d233c936 (all in `/tmp/sc/r208A/`, with outputs).

## 7. Attempts to refute

* **All sets for n ≤ 5** (n = 5: 402 classes of subsets of the 4-cube times all 65536 second sections). The minimum of E√w_A at |A| = ½ is exactly 1, the minimum of E√h_A is exactly ½, and E√h_A ≥ B(|A|) for every size, with equality only at |A| = 2⁻ʲ.
* **The recursion without any Bellman function**: b₀(0) = b₀(1) = 0 and bₙ(k) = ½·min over k₀ ≥ k₁, k₀+k₁ = k of the lower bound in 4.1, all operations rounded down, for n ≤ 16. It gives E√h_A ≥ ½−10⁻¹⁴ for |A| = ½ and all n ≤ 16, independently of B and of the case analysis. Also bₙ(k) ≥ B(k/2ⁿ)−10⁻¹⁴ for all k, and bₙ = 2⁻ʲ√j at the subcube sizes 2⁻ʲ.
* **Two-point inequality**: 60,000 points concentrated near the diagonal, (0,½), (0,1), (½,½), the junctions ¼, ½ and x₁, with 260-bit balls: every sign was certified positive. All 33,550,336 pairs 0 < x < y on the grid 2⁻¹³: G > 0 certified. Control: the same test finds certified violations for w = 0.8975, 0.896 and 0.890, so it can detect failures.
* **Critical corner (½,½)**: there Q·Q″ = −2, the second-order term vanishes on the left side. The inequality survives because B′(½−) = 0.1143 < B′(½+) = 0.1813: the convex kink gives a positive term of first order in min(½−x, y−½).
* **Tiny scales**: the inequality in 4.4 (i) for a up to 1000 and t down to 10⁻³⁰: no violation beyond rounding (40 digits).
* **Search in dimensions 6-11** (annealing from random sets, balls and majority-type sets, |A| = ½): no value of E√w_A below 1.
* **Majority sets**: 1.0607 for n = 3, 1.0825 for n = 5, 1.1176 for n = 25.

## 8. Misprints and repairs

**R1.** Section 3.3, Case II, after (3.6): "Since f′ is increasing on (½,y₀) and decreasing on (y₀,1), and f′(9/16) > 0.05, f′(15/16) < −0.08, it follows that f′ has exactly one zero". This does not follow: f′ could be negative near ½, and then f < 0 there. *Add:* "f′(½) = 1+(√2−1)J′(½)−Q′(¼) > 0.04". (The same omission is in [9, §6.3.2, proof of (1)].)

**R2.** Section 3.5, lower bound h_{QJQ,2} for (3.12). It uses that 2Q((x+y)/2)−Q(x) increases in y. This is true only while (x+y)/2 ≤ q\* = 0.52832…; on [¼,½]×[33/64,¾] the midpoint goes up to ⅝. *Correct text:* either claim (3.12) only for x+y ≤ 1, which is all that is needed, and use cells that meet this region and satisfy (x̲+ȳ)/2 < q\*; or replace Q((x̲+ȳ)/2) by the maximum of Q on [(x̲+y̲)/2,(x̲+ȳ)/2]. Both versions are verified in Section 6. (3.12) is true as stated. (In a random search over 200,000 cells of the rectangle I found none beyond q\* where the printed formula exceeds the sampled minimum of the function; it may be a true lower bound there, but the reason given does not prove it.) (Item (2) in [9, §6.5] has the same inaccuracy.)

**R3.** [9, §6.2.2], end of the case h = y (used through [9, Prop. 6.2]). The step f_{β,0}(y) ≤ f_{β,0}(y/2) for y ∈ [¼,½] needs f′_{β,0} ≤ 0 on [⅛,½]; the text proves it on [¼,½]. *Correct text (β = ½):* the signs of R, R′, R″ hold on [0,½], so f‴_{β,0} ≥ 0 on [⅛,½]; evaluate f″_{β,0}(⅛) = 1.640… > 0 instead of f″_{β,0}(¼). Then f′_{β,0} ≤ f′_{β,0}(½) = −0.660… < 0 on [⅛,½]. The proof in 4.4 (ii) avoids this step.

Misprints without influence:

* (3.11) claims > 10⁻⁵, but the published list of cells certifies only 8.47·10⁻⁶. Only positivity is used; the true bound is 0.0067.
* Remark 2.2 quotes "[9, Thm. 1.6]"; in v2 and in the journal version this is Theorem 1.7.

## 9. Later events and searches

Searched on 22 December 2026: arXiv (abstract pages, API), Crossref, zbMATH, OpenAlex, Semantic Scholar, web search.

* No newer version, no withdrawal, no erratum, no published version, no criticism found.
* The predecessor appeared in Adv. Math. 503 (2026), 111264; its v2 (Remarks 1.2 and 2.6) refers to the present paper for β = ½.
* About ten later papers quote the result; none of those I read questions it. Among them: arXiv:2607.21589, 2609.24687, 2609.26444, 2609.28534, 2610.10618, 2611.09620, 2612.11578, 2612.22557, 2612.30196.
* Three later preprints state stronger noise inequalities that would give E√w_A ≥ 1 for |A| = ½ again, in the limit ρ → 1 with n fixed: "Hellinger contraction with arbitrary Boolean output bias" (24 September 2026, not found on arXiv), Theorem 1.1; arXiv:2612.11578, symmetric ½-stability; arXiv:2612.13118, symmetric half-order stability. In their texts I found the present paper quoted only as background. I checked only the passage to the limit (for the last two: E[√(Tg)+√(1−Tg)] = 1+√p·E√w_A+O(p) ≥ √p+√(1−p), p = (1−ρ)/2), not the proofs.
* The public list of optimization constants `teorth/optimizationproblems` (constant 11b) records the exponent ½ as settled by this paper.
* Two formalizations in Lean 4 are announced in public repositories: `roos-j/lean-isoperim` (both papers; its front page says that the code was produced with automated assistance and that deviations from the papers are listed in report files) and `XinyuanXie-hub/hamming-cube-inequalities` (Theorems 1.1-1.3). I read only the front pages and did not open the report files, so that this reading stays independent. A comparison with R1-R3 may be useful.

The paper itself does not mention automated assistance other than interval arithmetic.

## 10. What was not checked

* The authors' program (deliberately not run or read) and the two formalizations (not built).
* The proofs of the later, stronger statements in Section 9.
* The numerical value w\* ∈ [0.897,0.898] in Remark 2.1, beyond the certified failure at w = 0.8975, and the comparison statements of Remark 2.2, beyond a floating-point test. Neither is used.
* Historical statements and constants quoted in the introduction for comparison (Talagrand, Bobkov-Götze, real-valued Poincaré constants).
* The parts of [9] and BIM for exponents other than β = ½. They are not used.
* The computations trust IEEE double arithmetic, the compilers and, for program 2 only, the ball arithmetic library. Programs 1 and 3 share one interval type; program 2 and the corner check share another.
