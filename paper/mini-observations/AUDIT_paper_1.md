# Audit of `paper/mini-observations/main.tex` (paper auditor #1)

Paper: "Four remarks on questions of F. Nazarov and coauthors", author Paata Ivanisvili, 9 pages.
Audited file: `main.tex` as of 2026-12-06 (SHA-1 identical to the copy compiled below).

## VERDICT: PASS WITH MINOR REVISIONS

No statement or proof is wrong. All four quoted questions are verbatim and correctly cited, the
references are accurate, the writing rules are met, and the paper compiles cleanly. The revisions
below fix wording, not mathematics. Line numbers refer to `main.tex`.

**Required minor revisions**

1. **(a) The separated bump conjecture is called "open" without qualification** (Introduction,
   lines 72–74; §1 "Scope and novelty", lines 216–221). It is open in the refereed literature.
   Lerner [Ler22] writes "This conjecture is still open" (subsection "On the separated bump
   conjecture", §6.3 of arXiv:2008.05866). However, the unrefereed preprint
   Zhou Yuekai, *The Separated Orlicz Bump Theorem in L²*, arXiv:2610.35949 (v1 24 Oct 2026, v2
   8 Nov 2026), claims a full proof for doubling Φ with Φ(t)/(t log t) eventually increasing (its
   Theorem 2.5 and Remark 7.2, via sparse operators), and only outlines the general case. The
   project's own openness file (`catalog/openness/A1_bellman.md`, block P087-Q1) marks the
   conjecture UNCLEAR ("claimed solved"). Suggested wording: "…remains open in the refereed
   literature; a proof for a class of doubling Young functions has recently been claimed in
   [Zho]." Then add [Zho] to the bibliography. The abstract's "the separated bump conjecture is
   not affected" can stay as it is.

2. **(b) The maximal-operator contrast puts the bump on the wrong weight** (lines 215–216: "for
   the maximal operator alone a single bump does suffice [Pér95]"). Pérez's theorem needs the
   bump on **w**: sup_I ⟨v⟩_I ‖w‖_{L^Φ(I)} < ∞ with ∫^∞ dt/Φ < ∞ implies that M_{v^{1/2}} 𝓜 M_{w^{1/2}}
   is bounded. NRTV say exactly this in §5.1 of their paper, right after the quoted question: "for
   maximal function a one sided bump condition (but with the bump on the "wrong" side) is
   sufficient". With the bump on **v**, which is the configuration in the question, the maximal
   operator also fails, and already for the pair of Proposition 1.1. Take f = 1_{[0,1]}. Then
   𝓜(w^{1/2}f) = 𝓜w = 1/v, so ‖v^{1/2} 𝓜(w^{1/2}f)‖₂² = ∫ 𝓜w = ∞. As written, the sentence suggests
   that the maximal-operator version of the question has a positive answer. Suggested fix: "…and
   for the maximal operator a single bump suffices when it is placed on w, i.e.
   sup_I⟨v⟩_I‖w‖_{L^Φ(I)} < ∞ [Pér95] (see [NRTV, §5.1]); with the bump on v, as in the question,
   even M_{v^{1/2}}𝓜M_{w^{1/2}} is unbounded for the pair of Proposition 1.1, since
   ∫ v(𝓜w)² = ∫ 𝓜w = ∞." This also makes the "folklore" assessment more convincing.

3. **(c) Index sets in §4 are not stated precisely.**
   - (i) Lines 510–512 claim negative answers "for both index sets" for the Weyl and Besicovitch
     notions. However, the seminorms ‖·‖_B and ‖·‖_W are defined only for sequences on ℤ
     (lines 519–527), one-sided Weyl/Besicovitch almost periodicity is never defined, and
     Proposition 4.5 is stated only for k ∈ ℤ. The trivial example z^k does not cover this case,
     because (δ_{k0})_{k≥0} has Weyl seminorm 0. The claim is true under the natural definition
     (restriction to k ≥ 0 of a two-sided Weyl or Besicovitch almost periodic sequence, or
     one-sided means), because the proof of Proposition 4.5 gives
     (K+1)^{-1} Σ_{k=0}^{K} f'_k(0) ≥ (log₂K − 3)K/(K+1) → ∞. One added sentence fixes it.
   - (ii) Abstract, lines 59–60: "the uniformly bounded version remains open". For k ≥ 0 and
     Bohr's notion, the uniformly bounded example z^k (Proposition 4.2) already gives a negative
     answer. Write "the uniformly bounded version with k ∈ ℤ remains open", which is what §4
     "Scope and novelty" (line 652) correctly says.

4. **(d) Line 656: "for bounded f_k one has f_k(0) = ∫_T f_k dm".** The mean-value identity holds
   for every f_k ∈ A(D), and every such f_k is bounded anyway. What needs a *uniform* bound is the
   next clause, which reads (f_k(0))_k as an average over ζ of the sequences (f_k(ζ))_k. Suggested
   wording: "Second, f_k(0) = ∫_T f_k dm, so for uniformly bounded f_k the sequence (f_k(0))_k is
   the average over ζ ∈ T of the almost periodic sequences (f_k(ζ))_k; …".

**Optional editorial points**

- (e1) Line 256: "let u be a real polynomial". Write u(z) = Re P(z) with P a real polynomial.
  Then u is harmonic on ℂ with Riesz measure 0 and equals P on [0,1]. A polynomial in x alone is
  not a function on ℂ.
- (e2) BNS quotation, lines 237–238: the source has `\Big\vert`, the paper has `\big\vert`. This
  is purely typographic, but the Introduction promises verbatim quotation.
- (e3) Remark 4.6, "this is unavoidable with small arcs": the arcs J_l are pairwise disjoint, so
  m(J_l) → 0 automatically, and the words "with small arcs" can be dropped.
- (e4) Introduction, lines 72–73, "the answer is negative" (for §2): BNS posed an estimation
  problem, and what fails is their "ideal" bound. The abstract states this correctly.
- (e5) §2 "Conventions": consider adding that the counterexamples have the form U^μ + C, so they
  are admissible under both readings of the BNS hypotheses ("logarithmic potentials of
  probability measures" and "subharmonic, Riesz measure with μ(ℂ) ≤ 1"). The negative result
  then does not depend on the convention chosen.

---

## 1. Mathematical correctness (line by line)

Every proof was rechecked by hand. Each construction was also tested numerically with scripts
outside the repository (`/tmp/audit1_num/`: `o1_o2.py`, `o2b.py`, `o4_o5.py`, using mpmath and
scipy). The paper incorporates all the fixes requested in the project's earlier audits
(`targets/mini-observations/AUDIT.md`, `audit_hostile.md`).

### §1 (O1): bumping only one weight. Correct.

- **t_Φ.** For a finite Young function with Φ ≢ 0, the two chord inequalities on lines 124–125
  give 0 < t_Φ < ∞.
- **Formula for 𝓜w** (lines 146–151). The case analysis for x > 1 is right: a ≥ 1, 0 ≤ a < 1
  (where (1−a)/(x−a) ≤ 1/x is equivalent to a(x−1) ≥ 0), and a < 0. Equality holds at I = [0,x],
  and the reflection x ↦ 1−x gives x ≤ 0. The three pieces of v = max{1, x, 1−x} meet at 0 and 1
  with value 1. A brute-force supremum over intervals at x = −3, −0.5, 0, 0.3, 1, 1.7, 4 agrees
  with 1/v to 6 digits.
- **Part (i).** On I we have 𝓜w ≥ ⟨w⟩_I, so v ≤ 1/⟨w⟩_I. If λ > ‖v‖_∞/t_Φ, then v/λ < t_Φ, so
  Φ(v/λ) ≤ 1, which gives ‖v‖_{L^Φ(I)} ≤ ‖v‖_{L^∞(I)}/t_Φ. The bound holds for **every** Young
  function, so the negative answer is uniform in Φ, as claimed.
- **Part (ii).** For x > 1, H1_{[0,1]}(x) = π^{-1} log(x/(x−1)) ≥ 1/(πx), and
  ∫_2^∞ x·(πx)^{-2} dx = ∞. For the bilinear form, ∫ Af·g_N = ∫_2^N H1_{[0,1]} ≥ π^{-1}log(N/2) and
  ‖g_N‖₂ = (log(N/2))^{1/2}. This gives the stated (1/π)(log(N/2))^{1/2}‖f‖₂‖g_N‖₂, and the supports
  [0,1] and [2,N] are separated. Numerically, for N = 10^6 the integral is 4.2747 against the
  bound 4.1770.
- **Remark 1.2** (ℝ^d). If |x| ≥ 2√d, then side ≥ |x|/(2√d), so v ≥ (|x|/(2√d))^d. In the cone,
  x₁ − y₁ ≥ |x|/2 − 1 ≥ |x|/4 (using |x| ≥ 4) and |x−y| ≤ 2|x|. Hence
  R₁1_{Q₀} ≥ c_d 2^{−d−3}|x|^{−d}, and ∫_Γ |x|^{−d} = ∞. The normalisation of c_d is standard.
- **Remark 1.3** (local version). 𝓜w_δ(x) = δ/x for x ≥ δ, so v_δ = x/δ on [2δ,1], and
  H1_{[0,δ]} ≥ δ/(πx). The norm squared is at least ∫_{2δ}^1 dx/(π²x) = π^{-2}log(1/(2δ)).
  Numerically, for δ = 10^{-8}: 1.8639 ≥ 1.7962.
- **Remark 1.4.**
  - The Poisson-tail bound follows from |x−y| ≤ |I| + dist(x,I) and the constant sign of the
    kernel.
  - Duality: A* = −M_{w^{1/2}}HM_{v^{1/2}}, and substituting h = v^{1/2}g gives
    ‖A‖² = sup ∫w|Hh|²/∫|h|²𝓜w.
  - For h = 1_{[2,N]}, (N−x)/(2−x) is increasing on [0,1], so |Hh| ≥ π^{-1}log(N/2) there, and
    ∫|h|²𝓜w = log(N/2). Numerically, the minimum is attained at x = 0 exactly.
  - The statement of Pérez's 1994 theorem (M^{[p]+1}, sharp) is accurate.
- **Scope.** v ≥ |x| gives ⟨v⟩_{[−R,R]} ≥ R/2, and ‖1_{[0,1]}‖_{L^Φ([−R,R])} = 1/Φ^{-1}(2R).
  The second separated condition fails if and only if Φ(t)/t → ∞, which follows from
  ∫^∞ dt/Φ < ∞ because Φ(t)/t is nondecreasing. The argument is correct.

### §2 (O2′): κ(c) = 0 with masses m at 0 and 1−m at 2. Correct.

- **Conventions** (lines 250–262). The Riesz measure is normalised as (2π)^{-1}Δu. In the
  harmonic-summand parenthetical: g ≤ −c/2 on [0,1], so u < −c/4 < 0; on [0,ε], u < −5/4 ≤ −1;
  on [2ε,1], u > −3c/4 > −c. Hence |E| ≥ ε and |{u ≤ −c}| ≤ 2ε, as claimed. See (e1) for the
  wording.
- **Proposition 2.1.**
  - |{u ≤ −t}| = 1 − √(1−e^{−2t}). With s = e^{−2δ} and a = √(1−s), the ratio equals
    (1+a)^c/(1+√(1−(1−a²)^c)).
  - Concavity gives (1+a)^c ≤ 1+ca < 1+√c·a, and Bernoulli gives (1−a²)^c ≤ 1−ca², so the ratio
    is < 1. The limit is 2^{c−1}.
  - Numerically, the maximum ratio over a 50×80 grid in (c, δ) is 0.99993 < 1. At δ = 40 the
    ratio equals 2^{c−1} to 8 digits for c = 1/4, 1/2, 3/4.
- **Theorem 2.2.**
  - u_m′ = (2m−x)/(x(2−x)). Since 2m ≤ 1, u_m increases on (0,2m] and decreases on [2m,1], with
    u_m(2m) = 0 (direct computation).
  - u_m(1) = H(m) − log 2 ≥ −log 2. So for t > log 2 the sublevel set is [0, x_t] with
    x_t < 2m. **The level-set measures are recomputed as |{u_m ≤ −t}| = x_t.**
  - Bounds (2.2): on (0,2m], log(2−2m) ≤ log(2−x) ≤ log 2, and (1−m)log(1/(1−m)) ≤ m. This gives
    e^{−(t+A)/m} ≤ x_t ≤ e^{1−(t+A)/m} with A = H(m) − m log 2.
  - The ratio is at most e·e^{−(1−c)A/m}, and A/m ≥ log(1/m) + (1−m) − log 2 ≥ log(1/(2m)).
    This proves (2.3), and e(2m)^{1−c} → 0 gives κ(c) = 0. The triple (u_m, E, δ) is admissible:
    μ_m is a probability measure and max_{[0,1]} u_m = 0.
  - Numerically, x_t was solved by bisection at 60 digits for m ∈ {1/2, 1/4, 0.1, 10^{-2}, 10^{-3},
    10^{-4}}, c ∈ {0.1, 0.25, 0.5, 0.75, 0.95} and four values of δ > (log 2)/c each. Both
    inequalities in (2.2) hold, with the lower one sharp to about 10^{-1000} relative error when
    x_t is tiny. The largest value of ratio/(e(2m)^{1−c}) is 0.358. For c = 1/2 and δ = 4 log 2,
    the ratios are 0.718, 0.460, 0.278, 0.0860, 0.0271, 0.00858, matching the table in
    `audit_hostile.md`.
- **Corollary 2.3.** 0 ≤ A ≤ log 2, |E| ≤ e^{1−δ_c/m} → 0, and log(1/|E|) ≤ (δ_c + log 2)/m.
  Substituting 2m ≤ 2(δ_c + log 2)/log(1/|E|) into (2.3) gives the claim, confirmed numerically
  for all m above.
- **Remark 2.4** (mechanism): accurate.
- **Remark 2.5** (comparison lemma).
  - The statement of the lemma matches BNS §3 (`data/src/P026/main.tex`, lines 349–370).
  - u_{1/n} = n^{-1}log(|P|/‖P‖_{[0,1]}) with P = z(2−z)^{n−1}, checked numerically to 12 digits
    for n = 8.
  - |𝓔_Q(δ)| = 2|{u_{1/n} ≤ −δ}|, and 2e(2/n)^{1−t}2^{−t} = e(4/n)^{1−t}.
  - |𝓔_Q(δ)| ≤ 2e^{1−nδ} holds because A ≥ 0.
  - The conclusion that the loss γ in the exponent cannot be replaced by a multiplicative
    constant is consistent with the lemma.

### §3 (O4): endpoint failure for balls. Correct.

- **Step 0.** By Newton's theorem, the spherical mean of |y|^{2−n} over {|y−x| = s} is
  min{|x|^{2−n}, s^{2−n}}. Integrating in s gives the ball means, and taking the minimum with 1
  preserves superharmonicity.
- **Step 1.** 0 ≤ f_R ≤ u gives f_R ≤ M₀f_R ≤ M₀u ≤ u, and ‖f_R‖₁ ≤ σ_{n−1}R²/2.
- **Step 2** (truncated Newtonian potential on B(0,R)).
  - On B(0,1): 1 − (1−R^{2−n})^p ≤ pR^{2−n} ≤ p.
  - For |x| = Rs with s ∈ [1/R, 1), using (2−n)p = −n:
    u^p − (u−R^{2−n})^p = R^{−n}s^{−n}(1 − (1−s^{n−2})^p) ≤ pR^{−n}s^{−2}.
  - The integral over the shell is pR^{2−n}σ∫_1^R ρ^{n−3}dρ = pσ∫_{1/R}^1 s^{n−3}ds ≤ pσ/(n−2).
- **Step 3.** On R ≤ |x| < 2R, M₀f_R ≤ |x|^{2−n}, so (M₀f_R)^p ≤ |x|^{−n}, which integrates to
  σ log 2.
- **Step 4.** For |x| ≥ 2R, any ball B(x,r) meeting B(0,R) has r ≥ |x|/2. Hence
  M₀f_R ≤ (σR²/2)2^n/(ω_n|x|^n) = n2^{n−1}R²|x|^{−n}. Since n(p−1) = 2p, the tail integral is
  (n2^{n−1})^pR^{2p}σ(2R)^{−2p}/(2p) = (n2^{n−3})^pσ/(2p).
- **Step 5.** For 1 ≤ |x| ≤ R/2, f_R ≥ (1 − 2^{2−n})|x|^{2−n}, so
  ‖f_R‖_p^p ≥ (1−2^{2−n})^pσ log(R/2). The constant K_n = K′_n/((1−2^{2−n})^pσ) is right; for
  n = 3 it gives K′₃ ≈ 115.5.
- **Remark 3.2.** For p < n/(n−2), every term scales like R^{n−(n−2)p}, so the method gives
  nothing there. This is correct.
- **Numerics** (n = 3, p = 3, exact spherical-cap formula for ball averages):
  - M₀f_R − u ≤ −1.24/R at 55 radii for R = 10 and R = 100.
  - On |x| ≥ 2R, M₀f_R ≤ 0.032 · 12R²|x|^{−3}.
  - ‖M₀f_R‖₃³ − ‖f_R‖₃³ ≈ 0.069 (R = 10) and 0.080 (R = 100), with ratios³ of 1.0055 and 1.0020.
    This is consistent with the proven bound and with `blind_reconstruction.md`.

### §4 (O5): limit-periodic construction with outer functions. Correct.

- **Lemma 4.1.**
  - (a) is immediate.
  - (b): Dirichlet gives 1 ≤ q ≤ N^J with ‖qλ_j/2π‖ ≤ 1/N, and |e^{iλq} − 1| ≤ 2π/N. For the
    three sequences, |a_q − a_0| = 1 (for the one-sided sequence, via an almost periodic
    extension). Correct.
  - (c): ‖a‖_B ≤ ‖a−P‖_B + sup|P|. The note on line 556 is right, since (δ_{k0}) has Weyl
    seminorm 0. Also ‖·‖_B ≤ ‖·‖_W, because the window j = −K, L = 2K+1 is admissible.
- **Proposition 4.2** (z^k for k ≥ 0). Correct.
- **Lemma 4.3.** For smooth h, Σ|ĥ(n)| < ∞, so F ∈ A(D). Since ĥ(−n) is the conjugate of ĥ(n),
  Re F = h on T, and φ(0) = e^{ĥ(0)} = e^s. Correct.
- **Theorem 4.4.**
  - Each ζ lies in at most one J_{l₀}.
  - If 2^M ∤ k, then ν(k+2^Mj) = ν(k) < M, so S_M is 2^M-periodic.
  - If 2^M | k with k ≠ 0, then ν(k)+1 > M ≥ l₀, so ζ ∉ J_{ν(k)+1} and |f_k(ζ)| ≤ e^{−M−1}.
  - f₀ = 0 = S_M(0).
  - Hence (f_k(ζ))_k is limit-periodic and therefore Bohr almost periodic, while
    f_k(0) = 1 − δ_{k0} is not. The same example also covers k ≥ 0 for Bohr's notion, since
    (1 − δ_{k0})_{k≥0} has no almost periodic extension.
- **Proposition 4.5.**
  - φ′_l(0) = e^{l log 2} = 2^l, and f′_k(0) = 2^{ν(k)+1}.
  - Counting: #{k ≤ K : ν(k) = j} ≥ K/2^{j+1} − 1. Summing gives
    Σ ≥ (J+1)K − 2^{J+2} ≥ (J−1)K ≥ (log₂K − 3)K, using 2^{J+1} ≤ K and J ≥ log₂K − 2.
  - Numerically, for every 2 ≤ K ≤ 10^6 the left side exceeds (log₂K − 3)K by at least 10. The
    two-sided averages are 4.4, 10.1 and 20.2 at K = 10, 10³, 10⁶.
  - **Besicovitch/Weyl variant:** ‖(f′_k(0))‖_B = ∞, so by Lemma 4.1(c) the sequence is in
    none of the three classes. Correct for k ∈ ℤ; see (c)(i) for k ≥ 0.
- **Remark 4.6.** Jensen gives 0 ≤ −l(1−m(J_l)) + m(J_l)log‖φ_l‖_∞, which forces ‖φ_l‖_∞ → ∞.
  See (e3).
- **Scope.** In the harmonic example (z^k, z̄^{|k|}), f_k(0) = δ_{k0} while (ζ^k)_k is almost
  periodic. Correct.

## 2. Quotations, citations, scope and novelty

| Question | Source checked | Verbatim? | Location correct? |
|---|---|---|---|
| NRTV one-sided bump | `data/src/P077/main.tex`, lines 1331–1343 (`\ci`, `\cz` expanded) | yes, slips "in$L^2$" and "natural in our opinion)" kept | §5.1 "One sided bumps": yes |
| BNS potential-theory problem | `data/src/P026/main.tex`, lines 732–753 | yes, except `\Big`→`\big` (e2) | §6.2 "Potential theory approach": yes |
| IJN poster (abstract, Remark 1, Conclusions; "Note that M₀f…") | `data/pdf/P089.pdf` (pdftotext) | yes, A(p,n)/A(n,p) slip kept | yes |
| Nazarov problem 3 and opening sentence | `data/pdf/W001/unsolvedbody_20100616.html` | yes | problem 3: yes |
| Cruz-Uribe–Pérez "any condition must also be sufficient for the dual inequality" | Numdam PDF of ASNSP 2002 | yes | §1.2 "Statements of the main results": yes |

Scope and novelty statements are honest:

- **O1** is called folklore, a "standard example"; the open separated version is stated, subject
  to (a).
- **O2′**: the expected |E|^{c+ε} bound is stated as untouched and not proved, the
  logarithmically corrected variant is left uninvestigated, and the examples are called
  "elementary".
- **O4** is explicitly outside the asked range ("complements the question rather than answers
  it"). The literature summary (IZ, PL, Zb, Korry, Martín–Soria, IJN §1.1) was checked against
  the sources.
- **O5**: the gaps exploited (index set, no uniform bound) are named, the two-sided bounded
  version is stated as open, and the paper says it found no literature. See (c)(ii) for the
  abstract.

## 3. References

All 19 bibliography items are cited in the text and no citation is undefined.

- **Checked against Crossref:** BNS, CRV, IZ, Ler10, Ler22, NRTV, Pér94, Pér95, PL, Zb.
- **CUP:** checked against Numdam (Vol. I (2002), no. 4, pp. 821–849).
- **IJN:** IMRN 2017, no. 8, 2464–2479, matching the catalog.
- **Kor and MS:** match the bibliographies of IJN and PL.
- **NRV:** an arXiv-only preprint (1306.2653), correctly labelled.
- **Koo and Bes:** standard data.
- **Wayback snapshots:** the poster (20150811005626) and the Nazarov page (20100616231409) both
  exist and match the local copies by SHA-1.

Missing: [Zho], if (a) is adopted.

## 4. Writing rules

- The author line and the PDF Author field are both "Paata Ivanisvili" only.
- The PDF Creator and Producer fields are empty.
- A case-insensitive sweep for company and AI-product names found exactly one hit, line 662:
  "This work was done with Grok Bot and Cursor agents." That is the permitted final
  acknowledgment line.
- `web.archive.org` URLs and arXiv identifiers appear only in the bibliography.

## 5. Compilation

The paper was copied with `cp -r` to `/tmp/audit_paper1_compile/` and built with `latexmk -pdf`.

- The build exits 0 and produces 9 pages.
- The log has no LaTeX warnings, no overfull or underfull boxes, and no undefined references or
  citations.
- The `pdftotext` output is identical to that of the shipped `main.pdf`.
- No git write command was run, and no file other than this report was written in the
  repository.

---

## Re-review of revised version

Revised `main.tex` (793 lines, SHA-1 `060384fe…`) was compared with the audited version using
`diff`. All 15 changed hunks were read in context, and each corresponds to an item in
`REVISIONS.md`. `AUDIT_paper_2.md` was not read.

### FINAL VERDICT: PASS

All four required changes are correctly made, and no new error was introduced. All five optional
points (e1)–(e5) were also adopted.

### Required changes

- **(a) Separated bump conjecture.** Fixed in §1 "Scope and novelty", lines 229–237, and in the
  Introduction, lines 72–76.
  - The conjecture is now called "open in the refereed literature", with Lerner's sentence
    "This conjecture is still open." quoted. I found that sentence verbatim in Lerner's arXiv
    source (2008.05866, subsection "On the separated bump conjecture"). The published PAMS PDF is
    paywalled (HTTP 403), so I could not compare it, but this is standard practice.
  - The new sentence about [Zho] matches the preprint. Its Theorem `thm:1side-bump` covers
    doubling Φ, and Remark `rem:sparse-cz` passes from sparse operators to Calderón–Zygmund
    operators through Lerner's domination theorem. The section "Further Remarks" describes the
    argument without the doubling assumption. The paper adds "we have not checked it", which is
    the right hedge.
  - The arXiv API confirms the bibliography data for [Zho]: Yuekai Zhou, v1 24 Oct 2026, v2
    8 Nov 2026, no journal reference.
  - The Introduction now says the intended problems are "untouched by our examples" and no longer
    makes an unqualified openness claim.
- **(b) Pérez's maximal-function result.** Fixed in lines 214–227.
  - The condition sup_I⟨v⟩_I‖w‖_{L^Φ(I)} < ∞ with ∫^∞dt/Φ < ∞ matches NRTV §5.1 exactly.
  - The new display is correct. Since w^{1/2}1_{[0,1]} = w and 𝓜w = 1/v, the operator gives
    v^{1/2}𝓜w = v^{−1/2}, and ∫v^{−1} = ∫𝓜w = ∞.
  - The "common tail 1/x" remark is accurate: πH1_{[0,1]}(x) = log(x/(x−1)), which is at least
    1/x and asymptotic to 1/x.
- **(c) Index sets in §4.** Fixed in the definitions (lines 548–550), Proposition 4.5 and its
  proof (lines 644–667), the question paragraph (lines 529–534), the abstract (lines 59–60) and
  §4 "Scope and novelty".
  - One-sided Weyl and Besicovitch almost periodicity is now defined by restriction, in the same
    way as the existing one-sided Bohr definition.
  - The new claim of Proposition 4.5, that every b on ℤ with b_k = f′_k(0) for k ≥ 1 has
    ‖b‖_B = ∞, follows from (2K+1)^{-1}Σ_{|k|≤K}|b_k| ≥ (log₂K−3)K/(2K+1) → ∞. Any almost
    periodic one-sided sequence extends to a two-sided Besicovitch almost periodic sequence, so
    Lemma 4.1(c) then covers both index sets.
  - The added remark about one-sided means is also right, because those averages diverge as
    well.
  - The abstract now reads "the version with k∈ℤ and uniformly bounded f_k remains open".
  - §4 "Scope and novelty" lists the bounded cases correctly. Only k ≥ 0 with Bohr's notion is
    covered. The cases k ∈ ℤ, and k ≥ 0 with Weyl or Besicovitch, are described as open "as far
    as we know". This is consistent with the paper's own examples, since (δ_{k0}) has Weyl
    seminorm 0.
- **(d) Line 691.** The sentence now reads "f_k(0) = ∫_T f_k dm for every f_k ∈ A(D), so for
  uniformly bounded f_k …", which is exactly the requested wording.

### Other changed passages

All of these were checked and are correct:

- **§2 Conventions.**
  - Every example is U^μ + C with μ(ℂ) = 1, so it is admissible under both readings of the BNS
    hypotheses.
  - In the parenthetical example, u = Re P with real coefficients is harmonic with Riesz
    measure 0.
  - The tolerance c/4 is enough. On [0,1], g ≤ −c/2 gives P < −c/4 ≤ 0. On [0,ε], P < −5/4. On
    [2ε,1], P > −3c/4 > −c.
- **BNS quotation.** It uses `\Big\vert` again, as in the source.
- **Poster abstract.** "begins:" is accurate, because the abstract continues with "We show
  that…".
- **Nazarov's page.** The formulas are indeed written in HTML (`<b>f<sub>k</sub></b>`), and the
  quotation remains verbatim.
- **Remark 4.6.** Jensen's inequality with |φ_l(0)| ≥ 1 gives log‖φ_l‖_∞ ≥ l(1−m(J_l))/m(J_l),
  which is at least l once m(J_l) ≤ 1/2. The remark now applies to both constructions.
- **Introduction.** The framing of §§1, 2 and 4 is accurate.

### Compilation and writing rules

Only `main.tex` and the shipped PDF were copied to `/tmp/audit_paper1_rereview/`, and the copy
was built with `latexmk -pdf`.

- The build exits 0 after 3 pdflatex passes and produces 9 pages.
- The log has no warnings, no overfull or underfull boxes, and no undefined references or
  citations.
- The `pdftotext` output is identical to that of the shipped `main.pdf`.
- All 20 bibliography items, including [Zho], are cited.
- The PDF Author field is "Paata Ivanisvili", and the Creator and Producer fields are blank.
- A sweep for company and AI-product names finds only the acknowledgment line (line 697). The
  other hits were "llm" inside "Bellman", a false positive.
- I rendered page 3 and checked the new display visually.

### Optional, not required

- Lines 277–279: "We call (u,E,δ) admissible if u is as above". The nearest u defined above is now the
  parenthetical Re P, so "u = U^μ + C as above" would be clearer. This ambiguity was already in
  the audited version.
- Lines 532–533: Theorem 4.4 is stated only for k ∈ ℤ. The k ≥ 0 Bohr case is already settled by
  Proposition 4.2, so citing "(Proposition 4.2 and Theorem 4.4)" would be more precise.

No git write command was run. Only this file was modified in the repository.
