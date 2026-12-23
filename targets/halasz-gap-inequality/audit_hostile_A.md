Curated by Paata Ivanisvili

# Hostile audit A: a Turán inequality across a gap in the middle (Halász 1983)

Audited texts: `constructor_A.md`, md5 4553209bc16b85808a5c841e6dcafdf5 (335 lines), and the addendum `constructor_A2.md`, md5 ead8326b2ca207152d994083cb2ded4e (95 lines). No `blind_*` file of the target was opened. Section 8 checks, on request, a deduction for problem N234 from `paper/turan-small-sets` (md5 of `main.tex` 5494e4f70837d406d4e685deed562db7).

Notation: f(x) = Σ_{j≤n} b_j e^{λ_j x} with complex b_j, λ_j; E_a = {a ≤ |x| ≤ 1}; I = [0,1].

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: \|f(0)\| ≤ C n e^{Cna} max_{E_a}\|f\|, 0 < a ≤ 1/2, all complex exponents | **VALID** |
| Corollary 1 (window a ≤ \|x\| ≤ a+1, 0 < a ≤ 1) | **VALID** |
| Theorem 2 (lattice with holes) | **VALID** |
| Corollary 3 (measurable E ⊂ [−1+η, 1−η]) | **VALID** |
| Proposition 4 (order of the exponent) | **VALID** |
| Addendum: Theorem 5 (L¹ form), Corollary 6 (\|E\| ≤ 1/(256n)), Corollary 3′ | **VALID** |
| Addendum: Proposition 7 (holes need a condition) | **VALID** for q ≥ 2 (fix F6) |
| Novelty for complex exponents, in particular real frequencies | **new as far as I can tell**, but only for na ≥ 1/8, and with credits that are missing (F1, F5) |
| Proposed sheet text | **needs fixes** F1–F5 |
| N234 for unions of at most m intervals (Section 8) | **VALID**, unconditional, by Halász's theorem of 1983 |

The proofs need no change. All required fixes concern credits and wording (Section 9).

## 2. The source

G. Halász, in: Studies in Pure Mathematics (Birkhäuser, 1983), pp. 259–260, read as page images in the publisher's preview (the other pages were not available):

> "f(t) being periodic then, this leads to estimating |f(0)| by values on both sides, e.g. by max_{a≤|x|≤a+1}|f(x)|. For small a nothing better than Theorem 1 is known whereas √a can probably be replaced by a in this case which, if true, would be sharp.¹"
> Footnote: "¹ For this case of two intervals it was only shown by the author that Turán type inequalities hold without any condition on λ_j. This will appear in [2]."

[2] is Turán's book of 1984. The first sentence speaks of f(t) = g(e^{it}), g a polynomial with n terms.

- So the source states an *expectation*, not a question. Corollary 1 confirms it, for all complex exponents; Proposition 4 confirms "would be sharp".
- **The footnote is missing in the target.** That no condition on λ_j is needed was known to Halász. The theorem is quoted in the Encyclopedia of Mathematics, article "Turán theory", item F: for z_1⋯z_n ≠ 0 some k ∈ [−m_1−n, −m_1−1] ∪ [m_2+1, m_2+n] has |g(k)| ≥ (n/(8e(m+n)))^n |g(0)|, m = max(m_1,m_2). With the usual lattice this gives |f(0)| ≤ (8e(a+1))^n max_{a≤|x|≤a+1}|f| for all complex λ_j. The addendum quotes item F, but not the footnote and not this consequence.

## 3. Line-by-line check

**Lemmas 1, 2.** T_k(cosh u) = cosh(ku) for all complex u. Coinciding values cosh(λ_jτ) (λ_i = −λ_j, or λ_i − λ_j ∈ 2πiKℤ) do no harm: R vanishes at each of the values, and the b_j are never separated.

**Lemma 3.** Trace N of the reproducing kernel on N independent functions, one good point k_0, shift. Correct for every finite Z ⊂ ℂ∖{0}.

**Lemma 4.** The kernels K_η represent evaluation at complex η, because ⟨p,K_η⟩ contains the conjugate of the conjugated T_k(η). ⟨1,g⟩ has modulus |H(0)| and ‖g‖² = Σ_{|k|≤D}|H(k)|². H lies in the span of k ↦ z^k with z = e^{±ū_η}, at most 2d ≤ D+1 values, also for η = ±1. (d): Cauchy–Schwarz with E|X|² = κ; (κ−¼)²/κ ≥ 1/8 for κ ≥ 1/2.

**Lemma 5.** The rearrangement step is right: {q* > y} = [0, ν(y)). Nazarov 1993, Theorem 1.4 (p. 14 of the original, seen) is quoted correctly, with Σ|c_k| on the left.

**Lemma 6, Theorem 2.** [S,T_k] = ∫T_k w is used only for k ∈ J ∪ {0}. sup Ψ ≤ (2D+1)κ. deg R ≤ (8n−2) + (K−8n+2) = K. 2(8n−1)·128 ≤ 2048n and 4|J|+1 ≤ 5^{|J|} give the stated bound.

**Theorem 1, attack points.**
- *Large real parts, arbitrary spread:* they enter only through the finite set Y; every estimate depends on |Y| ≤ n alone.
- *Multiple exponents:* repetitions only lower |Y|. By uniform limits on [−1,1] all results hold for exponential polynomials Σ P_j(x)e^{λ_jx} with Σ(deg P_j + 1) ≤ n (this deserves a sentence, O1).
- |J| = M−1 < 16na also when 16na is an integer; J = ∅ for 16na ≤ 1.

**Corollary 3.** (1−η) ≤ (1−η/2)² and ηK ≥ 16n keep the holes below K−8n. The average over v is correct; the terms k < 1/η cost 1/η. Lattice points outside J_v lie in [−1,1]∖E.

**Proposition 4.** Both computations are right; (b) gives π per term as a → 0.

## 4. The polynomial factor (mine)

(a) *Small gaps are known.* If na ≤ 1/8, then |f(0)| ≤ 1.8√n max_{E_a}|f|. For |y| ≤ a the inequality of Borwein and Erdélyi (2006; Lemma 12.5 of Erdélyi, arXiv:1602.02315v1) gives |f(y)|² ≤ (n/(1−a))∫_{−1}^{1}|f|². Take the supremum M over |y| ≤ a: M² ≤ (8n/7)(2max_{E_a}|f|² + 2aM²).

(b) *A factor is necessary.* For n ≥ 2 and 0 < a ≤ 1/2 there is a sum of n exponentials with real frequencies and |f(0)| ≥ c√(n/log(n/a)) max_{E_a}|f|. Let w_j be independent and uniform in {0,…,L}, L = ⌈√n/a⌉, and f(x) = Σ_j e^{2πiw_jx/(1+a)}. For x ∈ E_a the number x/(1+a) has distance at least 2a/3 from ℤ, so |𝔼f(x)| ≤ ¾√n. Hoeffding's inequality on a net of Cn/a points gives max_{E_a}|f| ≤ C√(n log(n/a)) with positive probability, while f(0) = n.

So for complex exponents the bound e^{c min(ns,(ns)²)}, which holds for real exponents, is false, and the factor n in Theorem 1 is at most a factor of order √(n log(n/a)) too large.

## 5. The addendum

- **Theorem 5:** correct. The coefficient bound max|R̂_k| ≤ 46√n C_2^{|J|} does not depend on v, so no measurable choice of R^{(v)} is needed; Σ_{Ky≤k≤2Ky}K/k ≤ K + 1/y.
- **Corollary 6:** correct. A shorter proof gives more (mine): for |E| ≤ 1/(32n) and K = 4n some v ∈ [1/2,1] has no ±kv/K, 1 ≤ k ≤ K, in E, since 𝔼|J_v| ≤ 4K|E| ≤ 1/2. Lemma 3 for H(k) = f(kv/K), m = K+1, gives |H(0)|² ≤ ¼|H(0)|² + 2n sup². So |f(0)| ≤ √(8n/3) sup_{[−1,1]∖E}|f|.
- **Corollary 3′:** correct; the two exceptional probabilities are at most 1/2 and 1/4.
- **Proposition 7:** correct for q ≥ 2. For q = 1 no lattice point is left. For the last sentence take K ≥ 8q.
- **Nazarov 1993, Proposition 4.4** (p. 60 of the original, seen): quoted correctly. The source leaves the proof to the reader.

## 6. Novelty

**For complex exponents and na ≥ 1/8: new as far as I can tell.** Known:
1. *Real exponents:* P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), Theorem 2.1: exp(c_1ns) ≤ sup|f(0)| ≤ exp(c_2ns) for f = a_0 + Σ_{j≤n}a_je^{λ_jt} with real a_j, λ_j and |{x ∈ [−1,1] : |f| ≤ 1}| ≥ 2−s, s ≤ 1/2. The form with min{ns,(ns)²} is not in that paper; it is in Erdélyi's later articles (arXiv:1602.02315v1, Theorem 14.5). The reduction to the even part and the functions cosh(λt) are used there too.
2. *No condition on the exponents, constant A^n:* Halász (Section 2); Nazarov 1993, Proposition 4.4.
3. *na ≤ 1/8:* Section 4(a).
4. *Integer frequencies, window = full period:* Nazarov's complete Turán lemma (2000).

Searched for later answers: the works citing Halász 1983 in the OpenCitations index (Kós 2008, Andrievskii–Blatt 2010, Totik 2015, Erdélyi 2017, Borichev–Kononova–Sodin 2020; by title, except Erdélyi 2017, read in full), those citing Borwein–Erdélyi 2000 and Nazarov 2000 (by title); Erdélyi's list of publications up to no. 153 (2026); L. Lorch, D. Russell, *On some contributions of Halász to the Turán power-sum theory*, I (LNM 1354, 1988, first two pages) and II (Constructive Theory of Functions, Varna 1987, Sofia 1988, 297–304, read in full; one-sided only); Friedland–Yomdin 2013 (measure replaced by a metric span; nothing on small exceptional sets); Friedland, arXiv:2606.24823; Zhang, arXiv:2607.10501; Cai–Chen–Shao, arXiv:2608.06385, and Gonek 1981 (searched by keyword or read in excerpts); 14 arXiv queries and web searches. Nothing on the two-sided inequality with an exponent that tends to 0 with a. Not available: Turán's book of 1984 (so the exact form of Halász's theorem there should be checked), pages 261–269 of Halász 1983, the text of Kós 2008, zbMATH and OpenAlex. The index used has fewer citing works than the 13 that the target found in OpenAlex.

## 7. What it gives for N234 and N129

**N234 (exceptional sets of small measure).** The clean consequence of Corollary 3, better than the text proposed in Section 10 of the target:

> **Corollary K.** Let K ⊂ I be an interval such that both components of I∖K have length at least 2|K|, and let E ⊂ K be measurable. Then sup_I|P| ≤ Cn e^{Cn|E|/|K|} sup_{I∖E}|P| for every n-term exponential sum P.

*Proof.* Let t ∈ K. The window [t−2|K|, t+2|K|] lies in I, and E lies in its middle half. Apply Corollary 3 with η = 1/2 to x ↦ P(t+2|K|x). ∎

- So the answer to N234 is **yes, with the linear rate B(x) = Cx, for all measurable E ⊂ [2/5, 3/5]**, without any condition on the structure of E or on the frequencies. For E in an interval K this was known only with the rate √|K| (Halász), which does not see |E|. The same holds, with max_i |E∩K_i|/|K_i|, for E ⊂ ∪K_i if for every i the intervals of length 2|K_i| next to K_i lie in I∖E.
- N234 itself stays **open**. The method gives nothing if E has density much larger than 1/n in every annulus around the maximum point of |P|, or if this point is close to an end of I. The status PARTIALLY SOLVED does not change.
- Nazarov's remark (i) of 1995 (E close to the whole interval): answered for sets whose complement has a free collar as in Corollary K.

**N129 (the constant A_∞).** Nothing: there the small set is one interval, and the growth rate for ratios |I|/|J| > 2 is asked.

**A missing reference on both sheets.** Lorch and Russell, part II, Corollary 2.1 (k_0 = 2, n_0 = 1), improve Halász's exponent 6: for real frequencies and 0 < a ≤ 1, |f(0)| ≤ 3.8 (n/√a)^{1/2} e^{3.29n√a} max_{a≤x≤a+1}|f(x)|, hence ≤ Cn e^{3.29n√a} max. I checked the proof (it uses an extremal polynomial of Lachance, Saff and Varga, 1979, which I did not look up). This is also better than Zhang's exponent 4√2 n√a (2026). Polynomials give 2n√a.

## 8. N234 for unions of at most m intervals

Claim (`catalog/recheck/sheet_update_geometry.md`, item 4): two propositions of `paper/turan-small-sets`, stated there under the hypothesis (Z), follow from Halász's Theorem 1. **Correct.**

*Input.* Theorem 1 of 1983 (statement seen): |f(0)| ≤ 30n²e^{6n√a} max_{a≤x≤a+1}|f| for Re λ_j ≥ 0, 0 < a ≤ 1. By translation, dilation and reflection,
(H) |P(t)| ≤ 30n² e^{6n√(d/|J|)} sup_J|P| for real frequencies, every interval J and every t at distance d ≤ |J| from J.
I could not see Halász's proof, but the proof of Theorems 1 and 2 of Lorch–Russell II, which I checked, gives an inequality of the same form. The polynomial needed there (p(0) = 1, p(1) = 0, no zeros in |z| < 1, degree k, sup_{|z|=1}|p| ≤ e^{C/k}) can also be obtained from 1 minus the normalized Fejér kernel by the Fejér–Riesz theorem. So, up to the values of the constants, nothing rests on an unread proof.

*Statement.* Let E ⊂ I be a union of at most m intervals, |E| ≤ x, η = 3(4x)^{1/m} ≤ 1/4. Then sup_I|P| ≤ 30n² e^{6√η n} sup_{I∖E}|P|. So for fixed m the answer to N234 is yes on this class, with B(x) = 6√3 (4x)^{1/(2m)} and ε_n = log(30n²).

*Proof checked.* Let |P(t_*)| = sup_I|P|, t_* ∈ E, |[t_*,1]| ≥ 1/2, and let G_1,…,G_k (k ≤ m) be the components of [t_*,1]∖E, d_i = dist(t_*,G_i). If d_i ≤ η|G_i| for some i, use (H). Otherwise |G_i| < d_i/η, d_1 ≤ x and d_{i+1} ≤ (1+1/η)d_i + x, so d_i ≤ x(3/η)^{i−1} and 1/2 ≤ d_k(1+1/η) + x ≤ x(3/η)^m + x = 1/4 + x < 1/2. The case k = 0 would give x ≥ 1/2. A contradiction. ∎

*For the correction of the paper:* with (H) in place of (Z), Proposition 10.2 needs δ ≤ 1/2 in (i) and δ ≤ 1/3 in (ii), and reads 30n²e^{6n√(δ/(1−δ))} and 30n²e^{6n√(2δ/(1−δ))}; Proposition 10.3 as above. Proposition 10.1 (frequencies on a lattice) rests on Nazarov's theorem of 2000 and is not touched.

**Two improvements (mine; elementary, but not checked by anybody else).**
1. *Better rate.* If E is a union of at most m intervals and |E| ≤ x ≤ 1/(m+2), then
 sup_I|P| ≤ (30n²)^m exp(6n√(m(m+1)x/(1−x))) sup_{I∖E}|P|.
 *Proof.* Let J_0 be the closure of the longest component of I∖E, |J_0| ≥ (1−x)/(m+1) ≥ x. Add to it, one after the other, the next component of E (length ℓ_i ≤ x) and the component of I∖E behind it. By (H) each step multiplies the bound by at most 30n²exp(6n√(ℓ_i/|J_0|)). There are at most m steps, and Σ√ℓ_i ≤ √(mx). ∎ For m = 1 this is the bound for one interval on the sheet. The rate m√x replaces x^{1/(2m)}.
2. *Locality.* If every t ∈ E has an interval J ⊂ I with |J∩E| = 0 and dist(t,J) ≤ ρ|J|, ρ ≤ 1, then sup_I|P| ≤ 30n²e^{6n√ρ} sup_{I∖E}|P|: apply (H) at every t. This covers any number of equally spaced intervals of total length x, with ρ = x/(1−x). So the sentence on the sheet N234 "Sets E spread over I, such as unions of many short intervals with short gaps, are not covered" was not correct; it is replaced (22 December 2026), and item (vi) of Section 10 is on the sheet.

## 9. Fixes

**Required** (in `constructor_A.md` as errata, and in the sheet text):
- **F1.** Quote the footnote. Credit Halász (two intervals, no condition on the exponents, constant (8e(a+1))^n; Turán's book 1984, Encyclopedia of Mathematics, item F) and Nazarov 1993, Proposition 4.4. New is the exponent na, not the absence of conditions (Section 7 of the target presents this as an observation).
- **F2.** "asked for", "question of 1983" → "expected" ("can probably be replaced").
- **F3.** Borwein–Erdélyi 2000 has exp(c ns), for real coefficients and with a constant term in the sum; cite Erdélyi's article for the form with min{ns,(ns)²}.
- **F4.** Sheet text: "a linear rate B(x) ≍ x … whenever the maximum of |P| is the centre of a window whose outer part avoids E" is not precise, because the constant depends on the radius of the window and on the width of its free part. Use Corollary K.
- **F5.** Say that for na ≤ 1/8 the inequality, with √n in place of n, follows from Borwein–Erdélyi 2006.
- **F6.** Proposition 7: q ≥ 2; K ≥ 8q in the last sentence.

**Optional:** O1 exponential polynomials of order n by limits; O2 the lower bound for the polynomial factor (Section 4(b)); O3 the shorter proof of Corollary 6; O4 state Corollary 3′ instead of Corollary 3.

## 10. Accepted wording

*N234, "Our progress" (only after a positive blind reconstruction):*

```latex
\item[(vii)] \emph{A gap in the middle, and sets with a free collar.} There is an absolute constant $C$ such that
$|f(0)|\le Cn\,e^{Cna}\max_{a\le|x|\le1}|f(x)|$ for $0<a\le\frac12$ and every $f(x)=\sum_{j=1}^nb_je^{\lambda_jx}$ with complex $b_j$ and
$\lambda_j$. The order $na$ of the exponent is sharp (Chebyshev polynomials). This confirms what Hal\'asz expected in 1983
(Section~\ref{sec:prev}). The same proof gives: if $K\subset I$ is an interval, both components of $I\setminus K$ have length at least
$2|K|$, and $E\subset K$ is measurable, then
\[
\sup_I|P|\le Cn\,e^{Cn|E|/|K|}\sup_{I\setminus E}|P| .
\]
So the problem has a positive answer, with a linear rate $B(x)=Cx$, for all measurable sets $E\subset[\frac25,\frac35]$.
\emph{Known before:} that two-sided inequalities of this type hold without any condition on the exponents, with a constant $A^n$ in place of
$Cn\,e^{Cna}$ (Hal\'asz, see \cite[p.~260, footnote]{Hal83}; \cite[Proposition~4.4]{Naz93}); the case of real exponents, even for all measurable
exceptional sets (Borwein and Erd\'elyi \cite{BE00}, by a method that needs real exponents); the range $na\le\frac18$
(from \cite{BE06}). The rest is new as far as we can tell. \emph{Open:} sets $E$ that reach the ends of $I$ or have positive density at all
distances from a maximum point.
```

*N234, "Our progress" (Section 8 of this report; independent of the blind reconstruction):*

```latex
\item[(vi)] \emph{Few intervals.} Let $E$ be a union of at most $m$ intervals, $|E|\le x$, and let $\eta=3(4x)^{1/m}\le\frac14$. Then
$\sup_I|P|\le30\,n^2e^{6\sqrt\eta\,n}\sup_{I\setminus E}|P|$. So for every fixed $m$ the problem has a positive answer for these sets, with
$B(x)=6\sqrt3\,(4x)^{1/(2m)}$ and $\epsilon_n=\log(30n^2)$. This is an elementary deduction from the theorem of Hal\'asz \cite[Theorem~1]{Hal83}
quoted in Section~\ref{sec:prev}: if $|P(t_*)|=\sup_I|P|$ and $t_*\in E$, some component $G$ of $I\setminus E$ has
$\operatorname{dist}(t_*,G)\le\eta|G|$, since otherwise the components of $I\setminus E$ on the longer side of $t_*$ would be too short to cover
this side.
```

*N129:* no claim; only the reference to Lorch and Russell (exponent 3.29n√(r−1) for ratios r ≤ 2) among the previous results.

New references for the sheets: \cite{BE00} P. Borwein, T. Erdélyi, Math. Ann. 316 (2000), 39–60; \cite{BE06} the same, Proc. Amer. Math. Soc. 134 (2006), 3243–3246; \cite{LR88} L. Lorch, D. Russell, *On some contributions of Halász to the Turán power-sum theory, II*, in: Constructive Theory of Functions (Varna, 1987), Sofia, 1988, 297–304 (https://www.math.bas.bg/mathmod/Proceedings_CTF/CTF-1987/files_CTF-1987/CTF-1987-297-304.pdf).

Do not write "N234 solved" or "sharp constant", and do not write "for all measurable sets" without the condition on their position.

## 11. Numerics (one niced process)

- *Construction* (60 digits; 28 configurations with real frequencies, real exponents, real parts up to 60, nearly equal exponents, pairs ±λ, aliases mod 2πiK, progressions; random holes): ‖Φ‖² between 0.688 and 1, μ(A) ≥ 0.75, all identities to 10^{−44} or better, Σ|R̂_k| far below the bound.
- *The figures of Section 7 of the target* (costs 614, 1965, 4227) are reproduced by its script.
- *Extremal ratio* by linear programming, n ≤ 15, a ≤ 1/4, six families of frequencies and a local search for n = 4, 6: the logarithm of the ratio is at most 2.7·na. Among the six families the progressions with step 2π/(1+a) are largest for na ≥ 1/2 (their limit is π).
- *Polynomial factor:* for the random sums of Section 4(b) with n = 1024 the ratio is 8.6 to 9.4 for na between 0.03 and 0.5; √(n/log(n/a)) is 7.7 to 8.4.
- *Section 8:* 361 623 points in random and nested unions of up to 7 intervals: the alternative always holds, with d ≤ 0.29η|G|; in improvement 1 the sum of the exponents reaches 0.9996 of the bound and never exceeds it.

## Appendix: script for the construction

```python
import mpmath as mp, random
mp.mp.dps = 60; random.seed(3)
rnd = lambda s: mp.mpf(random.uniform(-s, s))

def construction(lam, K, J):                   # Lemmas 4-6 and Theorem 2 for the exponents lam, lattice 1/K, holes J
    n = len(lam); D = 4 * n - 1; us = []
    for l in lam:                              # distinct points cosh(l/K)
        if all(abs(mp.cosh(l / K) - mp.cosh(v)) > 1e-20 * (1 + abs(mp.cosh(v))) for v in us): us.append(l / K)
    d, w = len(us), [1] + [2] * D
    T = [[mp.cosh(k * u) for k in range(D + 1)] for u in us]
    T = [[x / max(map(abs, row)) for x in row] for row in T]          # rows scaled, large real parts are allowed
    G = mp.matrix([[sum(w[k] * T[i][k] * mp.conj(T[j][k]) for k in range(D + 1)) for j in range(d)] for i in range(d)])
    al = mp.lu_solve(G, mp.matrix([t[0] for t in T]))
    phi = [(k == 0) - w[k] * sum(al[j] * mp.conj(T[j][k]) for j in range(d)) for k in range(D + 1)]   # projection of 1
    N = 4 * (2 * D + K) + 8; th = [2 * mp.pi * (i + mp.mpf(1) / 2) / N for i in range(N)]             # exact quadrature
    P = [sum(c * mp.cos(k * t) for k, c in enumerate(phi)) for t in th]; psi = [abs(z) ** 2 for z in P]
    J0 = [0] + sorted(J); C = [[mp.cos(k * t) for t in th] for k in J0]
    M = mp.matrix([[sum(a * b * p for a, b, p in zip(x, y, psi)) / N for y in C] for x in C])
    s = mp.lu_solve(M, mp.matrix([1] + [0] * len(J)))
    R = [p * sum(s[i] * C[i][m] for i in range(len(J0))) for m, p in enumerate(psi)]
    Rh = [(2 - (k == 0)) * sum(x * mp.cos(k * t) for x, t in zip(R, th)) / N for k in range(K + 3)]
    err = max([abs(Rh[0] - 1), abs(Rh[K + 1]), abs(Rh[K + 2])] + [abs(Rh[k]) for k in J]
              + [abs(sum(Rh[k] * mp.cosh(k * u) for k in range(K + 1))) / max(abs(mp.cosh(K * u)), 1) for u in us])
    return sum(psi) / N, max(map(abs, P)) / mp.sqrt(2 * D + 1), mp.mpf(sum(mp.re(z) >= .25 for z in P)) / N, err, sum(map(abs, Rh[1:K + 1]))

for name, lam in {'complex, large real part': [mp.mpc(rnd(60), rnd(200)) for _ in range(4)], 'real frequencies': [mp.mpc(0, rnd(400)) for _ in range(4)],
                  'nearly equal': [mp.mpc(3 + rnd(1e-3), 50 + rnd(1e-3)) for _ in range(4)], 'aliases mod 2 pi i K': [mp.mpc(0, 2), mp.mpc(0, 3), mp.mpc(0, 2 + 2 * mp.pi * 48), mp.mpc(1, 1)],
                  'progression 2 pi/1.1': [mp.mpc(0, 2 * mp.pi / mp.mpf('1.1') * (j - 2)) for j in range(4)]}.items():
    kappa, sup, mu, err, cost = construction(lam, 48, [1, 2, 3, 7, 18])
    print(f'{name:25s} |Phi|^2 = {float(kappa):.3f}  sup/sqrt(2D+1) = {float(sup):.3f}  mu(A) = {float(mu):.3f}  errors {mp.nstr(err, 2)}  sum|R_k| = {mp.nstr(cost, 5)}')
```

Output: ‖Φ‖² = 0.999, 0.765, 0.821, 0.885, 0.873; μ(A) = 1.000, 0.800, 0.844, 0.894, 0.881; errors at most 1.3·10^{−50}; Σ|R̂_k| = 0.11, 4.54, 2.89, 3.06, 3.46.
