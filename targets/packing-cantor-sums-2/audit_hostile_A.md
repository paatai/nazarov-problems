Curated by Paata Ivanisvili

# Hostile audit A: packing-cantor-sums-2 (N191), `constructor_A.md`

**Two versions were audited.** The task names md5 `3ff10af84f16cfad5332bc40cf098f41` (version A; commit 1a29f226). At 01:14 PT, seven minutes after the start of this audit, the file on disk was replaced by md5 `2f23ef88123d9f2a98197edb0b27d184` (version B). I audited version A completely and then every line that differs in version B. Version B gives Theorem 1 a short proof, adds a new Theorem 3 (zero–one law) and renumbers the rest.
Audit: 22 December 2026, 01:07 – 01:37 PT. Read: the object, `SKETCH.md`, `MAIN_READY.txt`, the sheet N191, `paper/packing-cantor-sums/main.tex`, and the sources named in §7. No `blind_*` file of this target was opened.

## 1. Verdicts

| Claim (A / B) | Verdict | Novelty |
|---|---|---|
| Theorem 1 (density formula) | **VALID** | **Not new**: a few lines from the density theorem for packing measures (1985/1988) and Lemma 1.1. |
| Corollary 2 (typical points) | **VALID** | Not new, same reason. The sheet has only one direction, so the equivalence deserves an item. |
| — / Theorem 3 (zero–one law) | **VALID** | New as far as I can tell; elementary. |
| Theorem 3 / 4 (almost every dilation) | **VALID** | Scaling law with one constant and constant lower density: new as far as I can tell; short. Positivity for a.e. λ is known, with a smaller exceptional set. |
| Theorem 4 / 5 (comeager many b) | **VALID** (two proofs, §5) | New as far as I can tell; short. |
| Corollary 5 / 6 (very Liouville ratios) | **VALID** | New as far as I can tell; a one-line consequence. |
| N191 | stays **PARTIAL** | No explicit irrational pair is decided. |

No mathematical error was found. All fixes concern credit, wording and one compressed argument.

## 2. Required fixes

- **R1 (credit of Theorem 1, Corollary 2).** Version A calls them new and "the analogue of a theorem of Peres–Simon–Solomyak". They follow at once from the density theorem for packing measures (Taylor–Tricot 1985, Theorem 5.4; Saint Raymond–Tricot 1988) and Lemma 1.1. *Version B: done, except §7, first bullet:* "Theorem 1 and Corollary 2 are the analogue for the sums C_a+λC_b" → "Theorem 4 is the analogue, for almost every dilation". (Corollary 2.2 of Peres–Simon–Solomyak says that the packing measure is a constant multiple of the natural measure.)
- **R2 (credit in the dilation theorem; both versions).** Add: by Peres–Simon–Solomyak, Proposition 1.3, the set 𝓑 of bad dilations has Hausdorff dimension at most s; its invariance under a^{±1}, b^{±1} is Remark 5.8 of the first paper.
- **R3 (false as worded; both versions, item (10) of the proposed sheet text).** "a pair with zero packing measure, if one exists": such pairs exist, namely all rational ratios, a dense set of b. Write "a pair with irrational ratio and zero packing measure, if one exists".
- **R4 (no overclaim; both versions, item (9)).** Say that the statement gives no information on λ = 1. The density cannot be constant for every λ in general: at λ_* = (1−a)/(1−b) two first-level pieces coincide (numerics in §8, no. 2).
- **R5 (version B, end of the proof of Theorem 3).** "by symmetry" does not literally cover λa^ib^j with i, j of the same sign. Replace by: "For λ′ = λa^ib^j, i, j ∈ ℤ, one has λ′_{n,m} = λ_{n−i,m+j} for all large n, m; so (ii) gives c^*(λ′) = c^*(λ)."
- **R6 (version B).** The last line still says "Version 1, 01:00 PT", and `MAIN_READY.txt` names the old md5. Add a version line with the correct time.

## 3. Theorem 1, Corollary 2, Theorem 3 of version B

**Density theorem, closed balls, doubling.** (D1) uses the Vitali covering theorem for Radon measures on ℝ with closed centred balls; it holds for every finite Borel measure and every set F, and no doubling is needed. The proof of (D2) is complete: {x : μ(B(x,r)) ≥ L(2r)^s} is closed for closed balls, so F_k is Borel; the balls stay in U because r_i ≤ 1/(2k); 𝒫^s is a measure on Borel sets. (D3) is the Besicovitch differentiation theorem. (D5) is right: r ↦ μ(B(x,r)) is right-continuous.

**Lemma 1.1.** Correct for all λ > 0, including k = 0. Its proof gives ν^λ(B(z,r)) ≥ c(2r)^s, c = 4^{−1−s}λ^{−d_b}, for **every** z ∈ K_λ and 0 < r ≤ min(1,2λ).

**Theorem 1.** Version A: the monotone comparison (Lemma 2.1, Lemma 2.2, Step 1) is correct but not needed. My own derivation, found before I saw version B: with D = Θ^s_*(ν^λ,·) ≥ c on K_λ, apply (D1), (D2) on {ct^i ≤ D < ct^{i+1}} and on {D = ∞} (where 𝒫^s = 0), sum, and let t → 1. Version B uses the same idea (𝒫^s ≤ c^{−1}ν^λ on K_λ, then differentiation); its proof is correct, including the part f = 0.

**Corollary 2.** Correct: radii a^n and 3a^n, constants 2^{−s}L and 2·3^sa^{−s}L. For s = 1 it is consistent with 𝒫¹(C_a+C_b) = 0.

**Lemmas 2.1, 2.2, Proposition 3.1 (B) = Step 1 (A).** All constants use a^{d_a} = b^{d_b} = ½ and are right; the compositions φ_{u,v}∘f_i = φ_{ui,v}, φ_{u,v}∘τ = φ_{u,v1} were also checked in exact arithmetic. The test-function error is ≤ F(λ_N)(a^n+λb^m) → 0, because the word contains infinitely many letters of both kinds. The weak limit and the limit in total variation agree.

**Theorem 3 of version B (zero–one law).** Checked line by line.
- (3.2) and the constants: ½a^{−s}a^{d_b} = ½a^{−d_a} = 1 and λ′^{d_b} = 2(λ′b)^{d_b}; so h_{n,m}(p) is nonincreasing in n and in m for **every** p (digits are unique since a, b < ½). Exact test with truncated measures: no failure.
- The double limit is the infimum over n ≥ n₀, m ≥ m₀ for every (n₀,m₀), hence measurable with respect to the digits beyond (n₀,m₀); the two digit sequences together are one independent sequence, and Kolmogorov's law applies.
- (ii): h_{n,m} has the law of the normalised density of ν^{λ_{n,m}}, Theorem 1 gives ∫h_{n,m}^{−1}dη = F(λ_{n,m}), and 0 ≤ h^{−1} ≤ 4^{1+s} allows bounded convergence, also when c^* = ∞.
- (iii): correct in both directions (F(λ) ≥ 2^{−n−m}F(λ_{n,m})). The theorem does **not** say that ν itself has constant lower density when 𝒫^s > 0; the statement is worded correctly.

## 4. Almost every dilation (A: Theorem 3, B: Theorem 4)

- *Measurability:* (λ,p) ↦ ν^λ(B(Π_λp,r)) is upper semicontinuous; the lower limit runs over rational r; Tonelli. Correct.
- *Ergodic step:* F(λ) ≤ F(λ/a), F(λ) ≤ F(λb); the semigroup {iℓ_a−jℓ_b : i,j ≥ 0} is dense in ℝ for an irrational ratio. The density-point argument uses only the one-sided invariance {F̃ > c}+t ⊂ {F̃ > c}; 4(1−θ) > 2(1+θ) for θ < ¼. Correct.
- *Positivity:* the correlation estimate is right; the sum Σ_{b^k ≥ r}(b^k)^{s−1} needs s < 1.
- *Conclusion:* for a.e. λ, F = F* along the whole forward orbit, both sides of (3.1) have mass F*, hence equality. Correct.
- *Bad set:* the four inequalities give the invariance; a nonempty invariant set is dense.

## 5. Baire category (A: Theorem 4, Corollary 5; B: Theorem 5, Corollary 6)

**Lemma 5.1.** Part 1: bound ≤ C|J| (independence, (F1), (F2)). Part 2: S ⊂ T_k(A), |S| ≤ 4r/(c₁(m+k)|A|) (re-derived from |φ′| ≥ c₁(m+K)|b^mB_b| and |b^mB_b| ≥ |A|/2), and 2^{−k}r^{−s(b)} ≤ r^{−d_a}(C₂|A|/r)^{d_+}. If T_k(A)∩J ≠ ∅ then (m+k)log(1/b) ∈ [Λ−log C₃, Λ+log 2] for some b ∈ J; so there are at most C(1+Λ|J|) such k, and m+k ≥ c(1+Λ). Case Λ|J| ≤ 1: contribution ≤ Cr^{1−σ_+}e^{(1−d_+)/|J|} → 0 for fixed J. Case Λ|J| > 1: ≤ C|J|r^{−d_a}(r/|A|)^{1−d_+}, and the average over A is ≤ C|J|. So C₇ does not depend on J; only r_J does. **VALID.**

**Are the sets really open and dense?** For fixed r, b ↦ ℙ(|A+b^mB_b| ≤ r) is upper semicontinuous (closed condition, continuous in b, reverse Fatou), and r^{−s(b)} is continuous and positive; so {G_r < C₇+1} is **open** and U_k is a union of open sets. Density in every J holds because C₇ is the same for all J. This is where Lemma 5.1 is indispensable: "full measure" alone does not give a comeager set. For b ∈ ⋂U_k the lower limit is ≤ C₇+1, and Lemma 4.1(i) of the paper applies. Rational ratios are not in ⋂U_k (there G_r → ∞); no contradiction.

**Second, independent proof of the Baire step.** By Lemma 5.1 and Fatou every open J ⊂ I contains b with liminf_iG_{2^{−i}}(b) ≤ C₇, so 𝒫^{s(b)}(C_a+C_b) ≥ c_I := 1/(4C₇) on a dense subset of I. C_a+C_b is compact with finite premeasure, so 𝒫^s = P^s_0 on it (Feng–Hua–Wen 1999). For fixed δ, b ↦ P^{s(b)}_δ(C_a+C_b) is lower semicontinuous: a finite family of disjoint closed balls stays disjoint when the centres (fixed digits) move slightly. Hence {b ∈ int I : 𝒫^{s(b)}(C_a+C_b) ≥ c_I} = ⋂_j{P^{s(b)}_{1/j} > c_I−1/j} is a G_δ, and it is dense. ∎ (It also shows that the lower bound is locally uniform in b.)

**Very Liouville ratios.** {α : limsup q^{−1}log(1/‖qα‖) = ∞} is a dense G_δ; b ↦ log a/log b is a homeomorphism; intersect with the comeager set above and with α ∉ ℚ; Proposition 6.4 of the first paper is used with its exact hypotheses. **VALID.**

## 6. Remarks of the auditor (mine; not part of the claims)

- **A1 (not to be recorded before an independent check). The bad dilations are also meager.** Let s < 1, irrational ratio. For δ > 0, λ ↦ λ^{−d_b}P^s_δ(K_λ) is lower semicontinuous, and 𝒫^s(K_λ) = P^s_0(K_λ) (Feng–Hua–Wen). So {λ : 𝒫^s(K_λ) ≥ F*λ^{d_b}} is a G_δ of full measure, hence dense, hence comeager. So 𝓑 is null, meager, of dimension ≤ s, and invariant.
- **A2 (literature fact; may be recorded).** 𝒫^s(C_a+C_b) = P^s_0(C_a+C_b): the second step in the definition of packing measure is not needed for N191. The question is whether sup Σ(2r_i)^s, over disjoint balls with centres in C_a+C_b and diameters ≤ δ, stays bounded below as δ → 0.
- **A3 (not to be recorded before an independent check).** For an irrational ratio 𝓗^s(C_a+λC_b) = 0 for **every** λ > 0 (Eroğlu, Theorem 2.13: λ = 1). Let φ(λ) = λ^{−d_b}𝓗^s(K_λ), φ_∞(λ) = λ^{−d_b}𝓗^s_∞(K_λ). Covering the 2^{n+m} pieces of K_λ gives φ(λ) ≤ limsup φ_∞(λb^m/a^n) as n, m → ∞; φ_∞ is upper semicontinuous and the orbit is dense, so φ(λ) ≤ φ_∞(λ′) ≤ φ(λ′) for all λ, λ′. So φ is constant, and φ(λ_*) ≤ ¾φ(λ_*b/a) makes it 0. *Warning:* Theorem 2.15 in arXiv version 1 of Eroğlu's paper (𝓗^s > 0 for a.e. projection if s < ½) contradicts this for such pairs; its proof treats the distance of two squares as comparable to their side. The published version was not checked. Sheet and paper use only Theorem 2.13.

## 7. Literature

- **Density theorem.** S. J. Taylor, C. Tricot, Trans. Amer. Math. Soc. 288 (1985) 679–699, Theorem 5.4; X. Saint Raymond, C. Tricot, *Packing regularity of sets in n-space*, Math. Proc. Cambridge Philos. Soc. 103 (1988) 133–145, quoted in G. A. Edgar, New York J. Math. 13 (2007), §0.2 and Theorem 5.9: 𝒫^s(E)·inf_E D ≤ μ(E) ≤ 𝒫^s(E)·sup_E D for finite Borel μ and Borel E ⊂ ℝ^d.
- **Peres–Simon–Solomyak**, Israel J. Math. 117 (2000): not accessible; checked through quotations. Proposition 1.3 (𝓗^γ(K) > 0, 0 < γ ≤ 1 ⇒ dim{e : 𝒫^γ(K_e) = 0} ≤ γ): Orponen, arXiv:1204.2121, (1.11). Corollary 2.2: Orponen, arXiv:1212.4813, §4. Second proof of positivity for a.e. parameter by counting overlaps: Rams, Pacific J. Math. 218 (2005) 173–186, Theorem 5.6.
- **Feng–Hua–Wen**, Bull. London Math. Soc. 31 (1999) 665–670 (abstract): K compact, P^s_0(K) < ∞ ⇒ 𝒫^s(K) = P^s_0(K).
- **Orponen**, arXiv:1212.4813v2: described accurately in the object. **Eroğlu**, arXiv:math/0610891v1: Hausdorff measure only. **Nazarov–Peres–Shmerkin**: the question; their Theorem 4.1 is a Baire argument in λ in the opposite direction (singular measures for a dense G_δ of λ when d_a+d_b > 1, Pisot case).
- **Category results nearby:** Simon–Solomyak, Fractals 10 (2002) 59–65 (first-category exceptions for the dimension; seen only as quoted in arXiv:1504.07138); Orponen, arXiv:1204.2121, Theorem 1.9 and Corollary 1.14 (packing **dimension** of projections). I found no category statement for positivity of a packing **measure**, no zero–one law of this kind, and nothing on the packing measure of C_a+C_b after the first paper (searches 22 December 2026, 01:10–01:32 PT).

## 8. Numerics (`code_audit_A/`; floating point, evidence only)

1. *Almost every dilation.* a = 0.1, b = 0.13, eight dilations λ ∈ [0.05, 7.77], 3000 random points each, 10^{−27} ≤ r ≤ 10^{−4}: the minimum over r of λ^{d_b}ν^λ(B(z,r))/(2r)^s has overall minimum between 0.1740 and 0.1771 and median between 0.1905 and 0.1933 for every λ (medians 0.20–0.23 if only r ≥ 10^{−10} is used): concentration at one value independent of λ. Same picture for (0.15, 0.2). λ = 1 looks like the others; this decides nothing.
2. *Exact coincidence, λ_\* = 30/29:* 10% quantile 0.181, median 0.364: about half of the points have a doubled lower density; one level down (λ_*b/a) the median is 0.194. This fits the zero–one law for deep pieces. *Rational control* (1/9, 1/3): the medians grow from 0.47 to 1.65 as r decreases to 10^{−9}.
3. *Lemma 5.1 near the resonance b = a = 0.1* (m = 7, 400 random b per interval): the mean of 2^{−m}G_r over J = [0.1, 0.1+h] first grows, then decreases as r → 0 (h = 10^{−3}: 1.33 at r = 10^{−14}, 1.11 at 10^{−26}; h = 10^{−6}: 4.61 at 10^{−16}, 4.14 at 10^{−26}); away from the resonance it stays between 0.7 and 1.1. This is the predicted dependence of r_J on J.
4. Exact arithmetic: identities of Lemma 2.2 and (3.2), monotonicity of truncated masses: no failure. The constant of Lemma 1.1 and the count of k in Lemma 5.1: no failure.

## 9. What to record

**Status:** N191 stays PARTIAL; counts unchanged. Add to the line "Our progress": *"zero packing measure is equivalent to infinite lower s-density of μ_a∗μ_b at almost every point; for every a the packing measure is also positive for comeager many b, and among them are very Liouville ratios"*.

**Accepted wording** (new items after (7)). The bracketed part of (9) is Theorem 3 of version B: record it only if the blind reconstruction covers it.

```latex
\item[(8)] \emph{The density criterion is exact.} Let $d_a+d_b\le1$ and $\lambda>0$, let $\nu^\lambda$ be the distribution of
$x+\lambda y$ for independent $x\sim\mu_a$, $y\sim\mu_b$ (so $\nu^1=\nu$), and let
$\Theta(\nu^\lambda,z)=\liminf_{r\to0}(2r)^{-s}\nu^\lambda(B(z,r))$. Then for every Borel set $B$
\[
\mathcal P^s\bigl((C_a+\lambda C_b)\cap B\bigr)=\int_B\frac{d\nu^\lambda(z)}{\Theta(\nu^\lambda,z)}\qquad(1/\infty=0).
\]
In particular $\mathcal P^s(C_a+C_b)=0$ if and only if $\Theta(\nu,z)=\infty$ for $\nu$-almost every $z$; equivalently, if and only
if for $\mu_a\times\mu_b$-almost every $p$ the number of construction rectangles of $C_a\times C_b$ with sides $a^n$ and
$b^k\in(ba^n,a^n]$ whose projections under $(x,y)\mapsto x+y$ come within $a^n$ of the projection of $p$ tends to infinity as
$n\to\infty$. This follows at once from the density theorem for packing measures \cite{TT,SRT}, because
$\nu^\lambda(B(z,r))\ge c\,r^s$ for all $z\in C_a+\lambda C_b$ and all small $r$, as in (3).
\item[(9)] \emph{Dilations.} Put $F(\lambda)=\lambda^{-d_b}\mathcal P^s(C_a+\lambda C_b)$.
[For every pair with $s\le1$ and every $\lambda>0$ the numbers $F(\lambda b^m/a^n)$ are nondecreasing in $n$ and in $m$ and
converge to a limit $F_\infty(\lambda)<\infty$ as $n,m\to\infty$; $\mathcal P^s(C_a+\lambda C_b)>0$ if and only if
$F_\infty(\lambda)>0$. Moreover, for $\mu_a\times\mu_b$-almost every $p$ the normalized lower densities
$\lambda_{n,m}^{d_b}\,\Theta(\nu^{\lambda_{n,m}},\cdot)$, $\lambda_{n,m}=\lambda b^m/a^n$, taken at the position of $p$ in the rescaled
construction rectangle of generation $(n,m)$ that contains $p$, decrease to the constant $1/F_\infty(\lambda)$.]
If $s<1$ and $\log a/\log b\notin\mathbb Q$, there is a constant $F^*\in(0,\infty)$, depending only on $a$ and $b$, such that for
Lebesgue-almost every $\lambda>0$ the restriction of $\mathcal P^s$ to $C_a+\lambda C_b$ is $F^*\lambda^{d_b}\nu^\lambda$; in
particular $\mathcal P^s(C_a+\lambda C_b)=F^*\lambda^{d_b}$. (Positivity for all $\lambda$ outside a set of Hausdorff dimension at
most $s$ is known \cite[Prop.~1.3]{PSS}.) This gives no information on $\lambda=1$.
\item[(10)] \emph{Generic $b$ and very Liouville ratios.} For $a\in(0,\frac12)$ let $b^*(a)$ be defined by $d_a+d_{b^*(a)}=1$. The set
of $b\in(0,b^*(a))$ with $\mathcal P^{d_a+d_b}(C_a+C_b)>0$ is comeager in $(0,b^*(a))$ (by (1) it also has full measure). The
$b$ whose ratio is very Liouville as in (6) are comeager as well; so for comeager many $b$ the ratio is very Liouville, the
correlation ratio is unbounded, $\sup_nE(a^n)=\infty$, and nevertheless $\mathcal P^{d_a+d_b}(C_a+C_b)>0$. Hence a very
Liouville ratio alone does not force zero packing measure, and a pair with irrational ratio and zero packing measure, if one
exists, is exceptional both in measure and in category. No explicit $b$ is obtained.
```

*Proofs in brief (accepted).* (9): subadditivity and scaling give F(λ) ≤ F(λ/a) and F(λ) ≤ F(λb); [monotonicity of the normalised lower densities and Kolmogorov's zero–one law give the constant limit;] the semigroup generated by 1/a and b is dense for an irrational ratio, so F is almost everywhere constant, and where F is constant along the forward orbit of λ the subadditivity inequalities are equalities at all levels, which forces 𝒫^s on C_a+λC_b to be a multiple of ν^λ. (10): the averages of r^{−s(b)}𝒞_{ν_b}(r) over every interval J of parameters are bounded by a constant that does not depend on J, once r ≤ r_J; for fixed r this quantity is upper semicontinuous in b; Baire's theorem gives a dense G_δ of b with finite lower limit, and (4) applies.

*New bibliography entries needed:* TT (Taylor–Tricot 1985) and SRT (Saint Raymond–Tricot 1988), data in §7.

*Credit line (accepted).* "(8) is a standard consequence of the density theorem for packing measures. (9) and (10) are new as far as we can tell, and short: the last part of (9) is the analogue, for almost every dilation, of \cite[Cor.~2.2]{PSS} for self-similar sets, and (10) combines the transversality bound behind (1) with Baire's theorem."

**Sentences that become outdated.** Sheet, "Still open": "while (6) and \cite{Orp} leave room for a negative answer for suitably Liouville ratios" → "by (10) a very Liouville ratio alone does not force a negative answer; whether some irrational pair has zero packing measure is open". Sheet, "Precise restatement": "it would suffice to show" → "it is equivalent, by (8), to show". Paper `paper/packing-cantor-sums/main.tex`, line 542: "we do not know the answer for any of them" (for a future version: comeager many of them have positive packing measure, none explicit). The paper is otherwise unaffected.

**Not to be recorded:** novelty of (8); any suggestion that (9), (10) or the numerics support positivity for a given pair; the heuristics of §6 of the object; the explicit constant 4^{1+s}λ^{d_b} (true, not needed); A1 and A3 before an independent check.
