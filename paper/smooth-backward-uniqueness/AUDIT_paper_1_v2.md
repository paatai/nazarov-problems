# Paper audit 1, version 2: smooth-backward-uniqueness (N181)

| | |
|---|---|
| Paper | `paper/smooth-backward-uniqueness/main.tex`, version 2, "Analyticity in time and backward uniqueness for a degenerate evolution equation" (commit c4d1b191), 26 pages |
| md5 checked | `main.tex` c6982b9c697db2234a233a57862efd14 (1070 lines) and `main.pdf` c382699ebc7bb7ba7da59c8a4b88d631, both equal to the values in `STATUS.md`; version 1 for comparison: `main.tex` at commit 724d6d11, md5 a6f359eb24860987ac830007664327d7 (677 lines) |
| Scripts | `code/check_v2.py` md5 4647cdf8936deddf8cfe53c85fec56d4; `code/check_v2_output.txt` md5 0de0ab2c9a3833367ccfc51d7d8dea4e |
| Upstream records read | `targets/smooth-backward-uniqueness/`: `AUDIT.md`, `NOTE.md`, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` (md5 of the last three as listed in `STATUS.md`) |
| Independence | Independent of paper audit 2 v2 (not read) |
| Scratch | `code_audit1_v2/audit1_checks.py` and its output `code_audit1_v2/audit1_checks_output.txt` |
| Status | COMPLETE |

## Verdict: PASS WITH FIXES

The new mathematics is correct. I checked §1.3 and every statement and proof of Section 7 line by line and re-derived the
constants: Q_M and (Q1)–(Q4), the absorption at k = 2, the bracket 0.4641 < 9/16 in the step k ≥ 3, the Gevrey bound of
Remark 7.5, the half-line identity theorem via t = e^s, the constant 6M_2 of Corollary 7.9, and Examples 7.11, 7.12 and 7.17.
The flagged points hold up. The exponent (l−1)/2 in Lemma 7.2(b) is right and agrees with the blind reconstruction. Lemma 7.6
is correct, and so is the construction after Bang in Example 7.11(e). Example 7.17 and Lemma 7.19 are correct, and Remark 7.20
is clearly marked as heuristic. Version 2 is consistent with version 1: Sections 2–6 are unchanged apart from Remark 6.5(d),
and the numbering map in `STATUS.md` is confirmed. The five new references and all locators are correct. This includes
Denjoy's pages 1329–1331, confirmed in a scan of the volume (the survey [Ra] has 1320–1322, a slip there), and Rudin's §19.6,
Definition 19.8 and Theorem 19.11, confirmed in the 3rd edition. The build is clean and reproduces the committed PDF, and both
scripts rerun identically.

Three wording fixes are required; no main result is affected.

- R1: the open question in §1.3 and §8 includes sequences such as M_l = (l!)^{1/2} for which Theorem A_M fails trivially.
- R2: two sentences say that "our results" do not apply to M♯. This is false for Theorem A_M, which applies after domination.
- R3: one sentence misdescribes how strong log-convexity is used.

## Required fixes

### R1. The open question includes sequences for which Theorem A_M is false

Locations: (a) §1.3, last paragraph, `main.tex` l. 173 (PDF p. 5); (b) §8, paragraph "Quasi-analytic classes", first sentence,
l. 981 (p. 25).

Problem. The sequence M_l = (l!)^{1/2} is log-convex, with M_0 = M_1 = 1, and C{M} is quasi-analytic, since
M_{l−1}/M_l = l^{−1/2} (indeed C{M} ⊂ C{l!}). Take G = 0. Then (1.7) holds with C_G = 0 for every ρ, so Theorem A_M for this M
would give ‖x^(k)(t)‖ ≤ √2 εK Q_M^{k−1/2} (k!(k+1)!)^{1/4} t^{−k}/(k(k+1)).

Remark 3.4 contradicts this. With A the multiplication by s on L²(0,1), it gives bounded solutions with ε ≤ 1, and for
integers k > t the supremum over unit initial data of ‖x^(k)(t)‖ is (k/(et))^k ≥ k! t^{−k}/(e√k). It also gives a single
solution (x_0 ≡ 1) with the same growth up to a factor t^{1/2}/(ek). The bound therefore fails for large k, whatever constant replaces Q_M. At t = 1 with the
smallest admissible Q_M = 40 it first fails at k = 4322, and with ρ = ε = K = 1 (Q_M ≈ 61808) it fails at k ≈ 3·10^10
(`code_audit1_v2`, check 4). So, as stated, the question has a trivial negative answer for Theorem A_M. The blind
reconstruction records the same example (`blind_reconstruction_B.md`, ll. 423–427).

Strong log-convexity with M_1 = 1 supplies the needed lower bound M_l ≥ l! (Lemma 7.1(b)). The question for Corollary B_M is
meaningful as stated. The proposed text keeps a question about Theorem A_M, with a scale-invariant lower bound. M♯ satisfies
this bound after normalization: M♯_l/4^l ≥ 4^{−l} l! by Example 7.17(d). So the next sentence of §1.3 ("such a sequence M♯")
stays correct.

(a) Old:

```
We do not know whether Theorem~\ref{thm:AM} and Corollary~\ref{cor:BM} hold for every log-convex $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic.
```

New:

```
We do not know whether Corollary~\ref{cor:BM} holds for every log-convex $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic, nor whether Theorem~\ref{thm:AM}, with a constant depending on $M$ in place of $Q_M$, holds for every such $M$ with $M_1=1$ and $M_l\ge c^l\,l!$ for some $c>0$ and all $l$; some lower bound of this kind is needed, since for $\cG=0$ Remark~\ref{rem:sharp} excludes, for instance, $M_l=(l!)^{1/2}$.
```

(b) Old:

```
Do Theorem~\ref{thm:AM} and Corollary~\ref{cor:BM} hold for every log-convex sequence $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic?
```

New:

```
Does Corollary~\ref{cor:BM} hold for every log-convex sequence $M$ with $M_0=1$ and $C\{M\}$ quasi-analytic? Does Theorem~\ref{thm:AM}, with a constant depending on $M$ in place of $Q_M$, hold for every such $M$ with $M_1=1$ and $M_l\ge c^l\,l!$ for some $c>0$ (by Remark~\ref{rem:sharp}, some lower bound of this kind is needed)?
```

An equally acceptable minimal alternative is to delete "Theorem~\ref{thm:AM} and" in both sentences and make the verbs singular
("holds"; "Does Corollary~\ref{cor:BM} hold").

### R2. "Our results do not apply" to M♯ is not true of Theorem A_M

Locations: (a) §1.3, last paragraph, l. 173 (p. 5); (b) Example 7.17, second sentence of the paragraph after the list
(a)–(g), l. 945 (p. 24).

Problem. Theorem A_M does not use quasi-analyticity; §1.3 itself says so (l. 165). By Example 7.17(c),
ϱ_i ≤ max{4, i²} ≤ 4i², so M♯_l ≤ 4^l (l!)². The sequence (l!)² is strongly log-convex with M_1 = 1 (its class is not
quasi-analytic). So (1.7) with M = M♯ implies (1.7) for (l!)² with ρ/4; the implication stated in Remark 7.13 does not use the
quasi-analyticity of M′. Theorem A_M then gives Gevrey-2 bounds in time.

What fails for M♯ is every consequence that needs quasi-analyticity, namely Corollaries B_M, B′_M (7.8) and C_M (7.9). By
Proposition 7.16 and Example 7.17(f), every strongly log-convex sequence that dominates M♯ has a non-quasi-analytic class. The
abstract ("we give such a sequence to which our results do not extend") is phrased in the context of the backward-uniqueness
question and is acceptable (see O2).

(a) Old:

```
so that our results do not apply to it,
```

New:

```
so that our backward uniqueness results do not apply to it,
```

(b) Old:

```
So our results do not apply under \eqref{eq:GM} with $M=M^\sharp$, even after domination.
```

New:

```
So Corollaries~\ref{cor:BM}, \ref{cor:BMprime} and~\ref{cor:CM} do not apply under \eqref{eq:GM} with $M=M^\sharp$, even after domination. Theorem~\ref{thm:AM}, which does not use quasi-analyticity, still applies after domination, for instance by $(l!)^2$, since $M^\sharp_l\le4^l(l!)^2$ by (c); but every strongly log-convex sequence that dominates $M^\sharp$ has a class that is not quasi-analytic.
```

### R3. How strong log-convexity is used

Location: §1.3, first sentence of the last paragraph, l. 173 (p. 4).

Problem. Besides Lemma 7.2, the proofs use Lemma 7.1(b): M_2 ≥ 2 in the step for the second derivative (l. 746), and λ_k ≥ 1
(l. 683). They also use Lemma 7.1(c): N_k/k! is nondecreasing and C{N} is quasi-analytic, both needed for Lemma 7.6 in the proof
of Corollary B_M (l. 808). These facts are not instances of the inequality of Lemma 7.2, so "only through an inequality for
weighted compositions" is inaccurate.

Old:

```
and we use it only through an inequality for weighted compositions (Lemma~\ref{lem:W}).
```

New:

```
and we use it only through the elementary inequalities of Lemmas~\ref{lem:weights} and~\ref{lem:W}, the second of which is an inequality for weighted compositions.
```

## Optional suggestions

- O1 (§1.5, l. 181, p. 5). "Without the factors $\lambda_{a_i}^{1/2}$, this is the inequality behind the classical
  composition theorem". Dropping only these factors leaves m_l ∏ m_{a_i} ≤ m_2^{(l−1)/2} m_j. That is weaker than the
  classical inequality m_l ∏ m_{a_i} ≤ m_j (Lemma 7.2(a)), because m_2 ≥ 1. Suggested wording: "Without the factors
  $\lambda_{a_i}^{1/2}$ and $m_2^{(l-1)/2}$, this is the inequality behind the classical composition theorem".
- O2 (abstract, l. 45, p. 1). For consistency with R2: "we give such a sequence to which our uniqueness results do not extend".
- O3 (Remark 7.7(a), l. 802, p. 20). The phrase ", combined with the Denjoy--Carleman theorem," is redundant. The proof of
  Lemma 7.6 already uses the theorem, and for N_k = k! its hypothesis Σ N_{k−1}/N_k = Σ 1/k = ∞ holds directly. It could
  be deleted.
- O4 (Lemma 7.19, l. 965, p. 24). The choice v_i := i ξ_i would suffice. Then (v_i) is nondecreasing,
  V_k ≤ k! ξ_k^k ≤ k! μ_k, and Σ V_{k−1}/V_k = Σ 1/(k ξ_k) < ∞ directly, so the counting with ⌊k/2⌋ is not needed.
- O5 (Remark 7.20, p. 25, heuristic). Lemma 7.19 produces f on ℝ with sup|f^(k)| ≤ k! μ_k, whereas the time bounds of the
  method are scale-invariant on (0, ∞). One sentence could note that y(t) := f(log t) carries this over. One has
  t^k y^(k)(t) = Σ_l s(k,l) f^(l)(log t), where s(k,l) are the Stirling numbers of the first kind. By (B) and μ_r ≥ β^r,
  μ_l ≤ κ β^{l−k} μ_k for l ≤ k. Moreover Σ_l |s(k,l)| l! ≤ C^k k! (numerically it grows like (e/(e−1))^k k!). So
  t^k ‖y^(k)(t)‖ ≤ C′ B^k k! μ_k, and y vanishes on an interval in (0, ∞). With this, the heuristic directly concerns the
  classes in which the method bounds x.

## 1. New statements and proofs (§1.3 and Section 7)

All items below were checked line by line, with constants re-derived by hand. The arithmetic was confirmed independently in
`code_audit1_v2/audit1_checks.py` (written from scratch, exact rational arithmetic where possible).

**§1.3.**

- The definition of C{M} agrees with [Ru, §19.6] (global bounds β B^n M_n on ℝ). Quasi-analyticity defined by flatness at
  some point is equivalent to Rudin's Definition 19.8 (flatness at 0), by translation invariance. The Denjoy–Carleman
  criterion is quoted correctly.
- Theorem A_M is stated consistently with its proof in §7.2. For M_l = l!, M_2 = 2 and Q_M = Q, and
  (k!(k+1)!)^{1/2}/(k(k+1)) = k!/(k√(k+1)).
- The normalization remark is correct (Lemma 7.1(a)), and Q_M depends on M only through M_2.
- Gevrey consequence. Since √2/(k(k+1)Q_M^{1/2}) < 1, (1.9) gives (7.3): t^k‖x^(k)(t)‖ ≤ εK Q_M^k N_k. For
  M_l = (l!)^s, N_k = (k!)^s (k+1)^{s/2} ≤ 2^{sk/2} (k!)^s, hence ‖x^(k)(t)‖ ≤ εK (2^{s/2}Q_M/t)^k (k!)^s.
- Corollary B_M, the examples listed after it, and the constant 6M_2 (equal to 12 for l!) are correct.
- The last paragraph has the issues R1–R3.

**Lemma 7.1.** Parts (a)–(c) were re-proved: log-convexity of M, λ_k ≥ 1, M_{k+1} = (k+1)λ_kM_k and M_2 ≥ 2; N is log-convex
with N_0 = 1, N_k/k! is nondecreasing, and N_{k−1}/N_k ≥ M_k/M_{k+1}. Part (c) was also checked on 50 random strongly
log-convex sequences.

**Lemma 7.2 (flagged).**

- Both proofs check. The exponent (l−1)/2 in (b) is right. It equals the exponent in Lemma C(3) of the blind reconstruction,
  where μ_2 = M_2/2 = m_2 and μ_{a+1} = λ_a.
- Exact check (Fractions): all compositions with j ≤ 13 and every maximal index i*, for nine weight sequences (constant,
  Gevrey 2, early and late jumps, a staircase, and four random sequences). The worst ratios are exactly 1 in (a) and in the
  square of (b), with equality at a = (1, …, 1). A non-monotone control sequence violates the inequality, so the check is
  sensitive.
- The remark after the lemma is right: the proof of [RS1, Lemma 2.2(1)] gives the constant max{m_1, 1}^j.

**§7.2, proof of Theorem A_M.**

- The pointwise bound (7.1) follows from Lemma 2.6 and M_{a+1} = (a+1)λ_aM_a. (H̃_1) holds because M_1 = 1.
- Lemma 7.3. The weights are bounded by Lemma 7.2(b) with m_2 = M_2/2. The sum over compositions uses Lemma 3.1, as in
  the proof of Lemma 3.2. Finally Σ_{l≥2} l³ θ^{l−1} ≤ 10θ for θ ≤ 1/16 (the ratio is at most 9.97 at θ = 1/16).
- An independent saturated evaluation of the sum for j ≤ 13 and five weight profiles, at the extreme value θ_M = 1/16, gives at
  most 0.18 of the claimed bound η_M b_j.
- Lemma 7.4. (Q2) is equivalent to Q_M ≥ 256 M_2ζ²K²ε²/ρ², and (Q3) to Q_M ≥ 6400 M_2ζ²K²ε²C_G²/ρ⁴. Both follow from (1.8),
  since (1+C_G/ρ)² ≥ max{1, (C_G/ρ)²}. (Q4) follows from (Q3), since 6400ζ² = 43676.8 > 43000 > 128·16/9.
- Step k = 2. With α = 16M_2C_G²ρ^{−4}b_1³ and β = 2(1+γ)²b_1², the root of (1−γ)²Y² = αY + β is at most
  εKQ_M/8 + √2 εK² ≤ εKQ_M/4 = b_2, using (Q4) and 8√2K < 19 < Q_M. Also checked on a parameter grid.
- Step k ≥ 3. The bracket e²(2η² + 32((1+γ)² + η²)/Q²) is increasing in γ and η and decreasing in Q. Its value at
  (γ, η, Q) = (1/4, 1/8, 40) is 0.464125 < 9/16.

**Remark 7.5.** Correct. This covers (a) the derivation-closed case, N_k ≤ C_1^{1/2}H^{k/2}M_k; (b) the Gevrey bound with
2^{s/2}; and (c) the three uses of γ ≤ 1/4, which are the same as in the proof of Theorem A.

**Lemma 7.6 (half-line identity theorem via t = e^s; flagged).** Correct.

- The count l! S(n,l) of surjections is at most l^n.
- g^(n)(s) = Σ_l S(n,l) e^{ls} f^(l)(e^s). With t = e^s, the scale-invariant bounds t^l‖y^(l)(t)‖ ≤ C B^l N_l absorb
  the factors e^{ls}, and N_l ≤ l! N_n/n! for l ≤ n.
- Σ_l l! S(n,l) ≤ n^{n+1} ≤ (2e)^n n!, which gives g ∈ C{N} on all of ℝ.

**Remaining items of Section 7.**

- Remark 7.7: (b) agrees with [Ra, Theorem 3.6 and Remark 3.1]; N is a weight sequence in the sense of [Ra, Definition 2.2].
- Corollaries B_M, B′_M (7.8) and C_M (7.9): correct. In 7.9, ‖DG̃‖ ≤ ℓ_0 + (2/r_1)(1/2)C_G M_2ρ^{−2}(2r_1)²
  + C_G M_2ρ^{−2}(2r_1) = ℓ_0 + 6C_G M_2ρ^{−2}r_1, which gives the constant 6M_2.
- Proposition 7.10 (P_M): correct.
- Example 7.11 (flagged):
  - (b) M_{l−1}/M_l ≥ 1/(e(l+e) log(l+e)) and (c) M_{l+1}/M_l ≤ e(l+1) log(l+1+e) hold; both were also checked for
    l ≤ 3000.
  - (d) The normalization constants M_1 = 1.3132… and M̂_2 = 2.7912… are right (1.313261… and 2.791258…).
  - (e) Bang's function: ϱ_{k+1}^{n−k} ≤ M_n/M_k for all n, k, and M_n ≤ |g^(n)(0)| ≤ 2^{n+1} M_n for even n. Checked
    numerically for n ≤ 24.
- Example 7.12 (Denjoy's sequences; flagged): correct.
  - F_i is convex: (y²u_i)′/(y²u_i) ≥ 2/y − 2/L_0 > 0, with the sum bounded by 2 for i = 1 and by 1.951 for i ≥ 2.
  - ∫_0^X Φ_p = log_{p+1}(X + c_p), since log_{p+1}(c_p) = 0.
  - The paragraph on β > 1 is correct.
  - Convexity was checked numerically for i ≤ 4, through a log1p chain, since c_4 = e^{e^{e^e}} has about 1.66·10^6 digits.
- Remark 7.13: correct, including log(l+c) ≤ max{1, log c} log(l+e).
- Proposition 7.14: correct (the factor D^{3k}).
- Remark 7.15: correct, including the normalization 1 = m_0 ≤ m_1 required by [RS2].
- Proposition 7.16: correct.
- Example 7.17 (M♯; flagged): (a)–(g) are correct.
  - (e) margins: 10.0, 39.8, 714, 1.95·10^5 in logarithm, for n = 1, …, 4.
  - (f): the partial sum up to 2^17 is 1.66, against the proof's bound 11.14.
  - (g): checked for n ≤ 3.
  - M♯_l ≤ 4^l (l!)² holds; this is the basis of R2.
- Remark 7.18: the hypotheses of [RS2, Theorem 1] hold for M♯, and (g) violates "almost increasing".
- Lemma 7.19: correct. The iteration of (B) gives μ_k ≥ (β/κ)^k m_a^q, then μ_k^{1/k} ≥ (β/κ) m_a^{1/(2a)}, and
  Σ 1/(kξ_k) converges. In the check, with β = κ = 1, the partial sum is 8.76 against the analogue 13.59 of the bound of
  7.17(f).
- Remark 7.20 (flagged): consistent and labelled heuristic. For strongly log-convex M with M_1 = 1, μ = m satisfies (A) and (B)
  with κ = 1. The wording in §1.3 ("That these properties are what such an estimate needs is a heuristic statement") and in §8
  ("the heuristic Remark 7.20") does not overclaim.

## 2. Consistency of version 2 with version 1

- Diff against 724d6d11. The hunks are exactly those listed in `STATUS.md`:
  - one theorem environment in the preamble;
  - MSC (adds 26E10) and keywords;
  - the abstract and the last paragraph of §1.1;
  - the new §1.3;
  - additions to §§1.4–1.6 and to the Organization paragraph;
  - Remark 6.5(d);
  - the new Section 7;
  - Section 8: the first paragraph and the rewritten paragraph "Quasi-analytic classes";
  - five new bibliography items.

  Sections 2–6 are otherwise unchanged.
- Numbering. The map in `STATUS.md` agrees with the `.aux` file of my build. Theorem A_M, Corollary B_M and (1.7)–(1.9) are in
  §1.3. The new Section 7 contains 7.1–7.20. The old Section 7 is now Section 8. The numbers in Sections 2–6 are unchanged.
  The bibliography has 26 numbered items, 21 unchanged from version 1 and 5 new ones placed in alphabetical order, and the
  citations use the new numbers. Every new cross-reference points to the intended statement.
- Abstract, introduction and open problems. The open status of the general C^∞ case is stated precisely in the abstract, §1.4
  and §8, together with the special cases that are settled, and nothing is overclaimed. The exceptions are the two wording
  points R1 and R2 (and R3, on the method).

## 3. Credits and novelty

- Own search. An open bibliographic citation index lists no works citing [NZ] (Kinet. Relat. Models 15 (2022)). This is
  consistent with the statement in §1.6 ("Novelty") that a citation search found no works citing [NZ].
- Searches for quasi-analytic or Denjoy–Carleman regularity in time combined with backward uniqueness for nonlinear evolution
  equations found only:
  - the classical backward-uniqueness literature (logarithmic convexity, Carleman estimates, Osgood-type time regularity as in
    [DP1] and its successors);
  - Denjoy–Carleman regularity results for other equations.

  Nothing anticipates Theorem A_M or Corollary B_M for this equation. The novelty claims are hedged ("as far as we can tell").
- Credits were verified against the sources:
  - Composition stability under log-convexity of M_l/l! is classical [RS1, Introduction].
  - The inequality behind it comes from the proof of [RS1, Lemma 2.2(1)].
  - ODE regularity: [RS2, Theorem 1], and the comments after it credit Komatsu, and in Banach spaces Yamanaka. So the remark for
    A = I is properly sourced also when the Hilbert space is infinite-dimensional.
  - The construction in Example 7.11(e) is credited to Bang via [Ra, Lemma 2.4]. The proof of that lemma says that the
    construction is due to Bang (1946), and it contains the inequality μ_{k+1}^{j−k} ≤ M_j/M_k used in the paper.
  - Denjoy's sequences are [Ra, Example 3.10(2)], the sequences Q^{n,δ} there, taken with δ = 1 and with k^k in place of k!.
    Denjoy's note itself gives the condition M_n < α_n^n with α_n = kn log n ⋯ log_p n.
  - Lemma 7.6 is called "known in substance" (Remark 7.7(b)). Lemma 7.1 is called elementary, with a comparison to
    [Ra, Lemma 2.3]. Both descriptions are fair.
  - "Deriving backward uniqueness from analyticity, or quasi-analyticity, in time is classical" is an appropriate disclaimer.

## 4. Bibliography (new items and locators)

The locators were checked in the final arXiv versions, which are the accepted versions ([Ra] v2, [RS1] v3, [RS2] v2). For
Rudin and Denjoy they were checked in the printed texts. The journal data were checked against the DOI records.

| Item | Data | Locators used in the paper | Result |
|---|---|---|---|
| [De] | C. R. Acad. Sci. Paris 173 (1921), 1329–1331 | none | Correct. In the scan of the volume (séance du 19 décembre 1921) the note starts on p. 1329 and the next note (Delassus) starts on p. 1331; the author index gives 1329; the zbMATH record JFM 48.0295.01 gives "C. R. 173, 1329–1331". The title is correct. The pages 1320–1322 in [Ra] are a slip there. |
| [Ra] | Expo. Math. 40 (2022), no. 3, 679–757 (DOI 10.1016/j.exmath.2021.12.001) | §2.2; Definition 2.2 and the term "strongly log-convex" right after it (weight sequences have M_0 = 1 ≤ M_1 and M_k^{1/k} → ∞); Lemma 2.3; Lemma 2.4 (Bang); Remark 3.1; Theorem 3.6 (Denjoy–Carleman); Example 3.10(2) (Denjoy sequences Q^{n,δ}) | Correct (theorem counter shared within each section) |
| [RS1] | Studia Math. 224 (2014), no. 2, 97–131 (DOI 10.4064/sm224-2-1) | Introduction (composition under log-convexity is classical); §2.1 conventions (log-convex; weakly log-convex = (k! M_k) log-convex); Lemma 2.2(1) with C = max{M_1, 1} | Correct |
| [RS2] | RACSAM 110 (2016), no. 1, 17–32 (DOI 10.1007/s13398-014-0216-0) | §1.1 standing assumptions (1 = M_0 ≤ M_1, k! M_k log-convex); Theorem 1 (liminf M_k^{1/k} > 0 and sup (M_{k+1}/M_k)^{1/k} < ∞; equivalence of (1)–(6)); comments after it | Correct |
| [Ru] | Real and Complex Analysis, 3rd ed., 1987 | §19.6 (definition of the classes C{M_n} by global bounds on ℝ); Definition 19.8 (quasi-analyticity via flatness at 0); Theorem 19.11 (Denjoy–Carleman: for M_0 = 1 and log-convex M, five equivalent conditions, among them Σ (1/M_n)^{1/n} < ∞ and Σ M_{n−1}/M_n < ∞ for non-quasi-analytic classes) | Correct |

The 21 items carried over from version 1 are unchanged. All 26 items are cited, and no citation key is undefined.

## 5. Author line, acknowledgment, writing rule

- The author line is exactly "Curated by Paata Ivanisvili" (l. 39). It also appears in `pdfauthor` (l. 5), in the PDF
  metadata and in the running heads (15 occurrences in the PDF text in all). The [Iv] item uses the same form, unchanged
  from version 1.
- The only mention of software agents is the acknowledgment line (l. 986, the last line before the bibliography); it is not
  repeated here.
- I grepped `main.tex`, the PDF text, `STATUS.md`, `code/check_v2.py` and its output for names of technology companies, labs
  and products and for e-mail addresses. Apart from the acknowledgment line, the only hits were a substring of an author's
  surname in [BT] and the publisher in the Rudin item, which is ordinary bibliographic data. There are no e-mail addresses.
  The writing rule is respected.

## 6. Compilation and scripts

- Build. A fresh copy of `main.tex` was built in /tmp with four pdflatex passes (`nice -n 10`, `timeout 600`), all with exit
  code 0. The log has no warnings, no over- or underfull boxes, no undefined references or citations and no rerun request; the
  six grep hits are the package names `infwarerr` and `rerunfilecheck`. The PDF has 26 pages. The metadata give the title of
  `\hypersetup`, the author "Curated by Paata Ivanisvili", and empty Creator and Producer fields.
- The fresh PDF has the same size as the committed `main.pdf` (554854 bytes). It is identical byte for byte after removing
  CreationDate, ModDate and /ID; the 66 differing bytes all lie in these fields.
- `code/check_v2.py` (`nice -n 10`, `timeout 600`): the output is byte-identical to `code/check_v2_output.txt`, with 62 checks
  "[OK]" and "All checks passed.". The version-1 script `code/check_constants.py` also reruns byte-identically.
- `code_audit1_v2/audit1_checks.py` (about 5 s, single core): "All checks passed.". It covers:
  - Lemma 7.2 in exact arithmetic;
  - the saturated sum in Lemma 7.3;
  - the constants of Lemma 7.4 and of the steps k = 2 and k ≥ 3;
  - the failure of (1.9) for M_l = (l!)^{1/2} with G = 0 (R1);
  - Examples 7.11, 7.12 and 7.17, including M♯_l ≤ 4^l (l!)² (R2);
  - Lemma 7.19, Lemma 7.1(c), Remark 7.5(b) and Corollary 7.9.

## Confirmation round (version 2, revision 1)

| | |
|---|---|
| Revision checked | Commit aa57b48e, section "Version 2, revision 1" of `REVISIONS.md` (md5 6fea4078620617897865d9109d3de332) |
| md5 checked | `main.tex` 357506b7dde78f040d73054646a4f2bc (1070 lines); `main.pdf` 13b6e42ebec0232179fd6956002371d5 (26 pages); `code/check_v2.py` 22776a66e866f3d33253235adffd0fdc; `code/check_v2_output.txt` 1ef9d31d4f21842e8bf2af4247bab82d. All equal the values in `REVISIONS.md`. The revision used this report as committed (md5 fa2e69815552c356ca6e16a87a1258bb, as recorded in `REVISIONS.md`) |
| Diff | `git diff c4d1b191 aa57b48e`, `main.tex` only: 8 changed lines (45, 173, 181, 190, 192, 802, 945, 981), no lines added or removed |
| Independence | The other audit was read only where `REVISIONS.md` quotes it |

### Verdict: PASS

R1–R3 are applied with the exact texts of this report. The merged abstract wording is consistent with R2, and the other
changes are correct and introduce no error or overclaim. The fresh build is clean and reproduces the committed PDF up to dates
and /ID. `code/check_v2.py` reruns with 63 checks passing. No remaining problem.

### 1. Required fixes R1–R3

- A script compared the revised `main.tex` with the code blocks of this report. Each of the five new texts, R1(a), R1(b),
  R2(a), R2(b) and R3, occurs exactly once, character for character, and none of the old texts remains. The main proposal of
  R1 was used, not the minimal alternative.
- In the PDF the new references print as Remark 3.4 (R1), Corollaries B_M, 7.8 and 7.9 (R2(b)), and Lemmas 7.1 and 7.2 (R3).
  There are no "??".
- The unchanged next sentence of §1.3 ("such a sequence M♯") is still correct after R1, since M♯_l/4^l ≥ 4^{−l} l!.

### 2. The merged abstract wording

The new sentence is "we give such a sequence to which our uniqueness results do not apply." It is consistent with R2.

- It concerns only the uniqueness results. These do not apply under (1.7) with M = M♯, even after domination
  (Proposition 7.16 and Example 7.17(f)).
- It says nothing about Theorem A_M, which applies after domination by (l!)², as Example 7.17 now states.
- It matches §1.3 ("our backward uniqueness results do not apply to it") and Example 7.17.

It is not misleading. "The question" in the same sentence is backward uniqueness, and the abstract states its regularity
bound only for sequences with M_0 = 1 and (M_l/l!) log-convex. The rejected alternative "our results do not apply" would
indeed have contradicted R2.

### 3. Other changes

- O1 (§1.5, l. 181), applied verbatim. It is correct: removing both factors leaves m_l ∏ m_{a_i} ≤ m_j, which is
  Lemma 7.2(a).
- O3 (Remark 7.7(a), l. 802), clause deleted. The sentence stays correct: for N_k = k!, Lemma 7.6 applies directly, since
  Σ 1/k = ∞.
- The other audit's O4 (§1.6, l. 190) adds "(on half-lines, for derivation-closed M; Remark 7.5(a))". This is correct.
  For M_{k+1} ≤ C_1H^kM_k, Remark 7.5(a) gives ‖x^(k)(t)‖ ≤ εK C_1^{1/2}(H^{1/2}Q_M/t_1)^k M_k on [t_1, ∞), which are
  the bounds defining C{M}, with constants independent of A. The parenthesis narrows the claim: without derivation-closedness,
  the time class is that of N_k = (M_kM_{k+1})^{1/2}.
- The other audit's O6 (§1.6, l. 192) adds a pointer to Remark 7.20. It makes no new claim.
- The other audit's O2 (§8, l. 981) changes the wording to "suggest that". This hedges a heuristic conclusion, in line with
  Remark 7.20 ("This explanation is heuristic").
- `REVISIONS.md` says that no statement or proof of a theorem, lemma, proposition or corollary changed. This is correct.

Optional note (not a remaining problem). The unchanged §8 sentence "Our results cover every $M$ that is dominated by a
strongly log-convex sequence with quasi-analytic class (Remark~\ref{rem:domination})" now follows two separate questions. For
the second one, about Theorem A_M with bounds in terms of M itself, domination gives bounds only in terms of the dominating
sequence. So the sentence answers only the first question. Remark 7.13 makes the intended meaning clear, and the same
sentence already followed the joint question in version 2. If the paper is revised again, "Our backward uniqueness results
cover every $M$ …" would remove the ambiguity.

### 4. Build, metadata and scripts

- Build. A fresh copy of `main.tex` was built in /tmp with four pdflatex passes (`timeout 600 nice -n 10`), all with exit
  code 0. The log has no warnings, no over- or underfull boxes, no undefined references or citations and no rerun request;
  its only hits are banner and info lines of `infwarerr` and `rerunfilecheck`.
- The PDF has 26 pages. The metadata give the unchanged title, the author "Curated by Paata Ivanisvili", and empty Creator
  and Producer fields. The fresh PDF has the same size as the committed `main.pdf` (555964 bytes), and it is identical to it
  after removing CreationDate, ModDate and /ID; the 62 differing bytes all lie in these fields.
- Lines 5 (`pdfauthor`), 39 (`\author`), 986 (the acknowledgment line) and 1018 (the [Iv] item) are unchanged from version 2.
  The acknowledgment is still the last line before the bibliography and the only mention of software agents. The grep for
  names and e-mail addresses over `main.tex` and the PDF text gives the same hits as in section 5 and no e-mail addresses.
- `code/check_v2.py` (`timeout 600 nice -n 10`) exits with code 0. Its output is byte-identical to `code/check_v2_output.txt`:
  63 checks "[OK]" and "All checks passed.".
- Compared with my rerun for version 2, the only new output line is the check for Example 7.17: ϱ_i ≤ 4i² exactly, hence
  M♯_l ≤ 4^l (l!)² for l ≤ 2^17. This agrees with check 7 of `code_audit1_v2`.
