Curated by Paata Ivanisvili

# Hostile audit A: "from the dimension-free dilation inequality to the sharp one" (N104, second target)

**STATUS: FINAL.** (Between 05:37 and 06:13 PT the verdict on Theorem 2 was suspended because of a quotient below 1 in my own numerical test. It was an error of the test; see Section 5, item 4. The verdict is VALID.)

Audited version: `constructor_A.md`, md5 `e7ab5448481701650becb1291776c27c`, with `MAIN_READY.txt`. The proofs of Theorems 1 and 2 and of Proposition 3 were read first in the version d16db0fc… and compared with the audited one by a line-by-line comparison of the files; they are identical. Not opened: `blind_statements_A.md` (the audit rules forbid files `blind_*`), so the wording of the "items 1–7" was taken from §§6, 7, 12 of the constructor's file; the constructor's scripts were not used.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1, Lemma 2, Proposition 4 | VALID (Lemma 2 is a case of a known theorem, fix 5) |
| Theorem 1 (a), (b) | VALID |
| Theorem 2, items 1–7 | VALID (proof read line by line; item 6 for n = 1 also tested exactly, Section 5) |
| Proposition 3 | VALID |
| Corollary 5 | VALID WITH FIXES as a statement (fix 1); it is **not** a derivation of (1.3) from (1.1) (Section 2.3) |
| Proposition 6 and the insertion argument, n = 1 | VALID; but see 2.2 for what they are worth |
| "(E) is the only property that is missing" | **NOT PROVED, and not true as it stands** (Section 2.5). Correct: adding (E) to the list is sufficient |
| "The question of the sheet is answered: no without (E), yes with (E)" | **NOT ACCEPTED.** The result is **partial** (Section 2) |

No error was found in a proof. The fixes concern hypotheses, two overstatements and the interpretation.

## 1. Line-by-line check

**Lemma 1.** Recomputed: t = v/(1+v) gives ∫_0^∞v^{δ−1}(va+b)^{−1}dv = a^{−δ}b^{δ−1}π/sin πδ. Correct.

**Lemma 2.** h″ = (f/F³)(2xf−(2+xk)F) is correct. The bound F ≤ xf(1−e^{−y})/y uses log-concavity only on (0,x), also if f = 0 near 0. The three sign cases (y ≤ −2, −2 < y < 0, y > 0) are complete; ℓ′ = 1−(1+y)e^{−y} ≥ 0. A log-concave function on a bounded interval is bounded, so f(e−) is finite and the slope of h jumps upwards at e < 1. Convexity holds on (c,1], which contains [u,1] whenever F(u) > 0; this is all that Proposition 4 uses.

**Proposition 4.** For r ≤ u the event {X > r} has probability one, so α_δ = 1 there. ∫α_δf = u^δE[F(X)/X] by Tonelli's theorem. The convexity inequality is used in the right direction, and Lemma 1 with a = h(u), b = h(1) gives equality in the last step. The case F(u) = 0 is trivial. Correct. Optimality is trivial (test with f = 1).

**5.1.** The cells fill (u,1]; β_j = min β on the closed cell; |A| → u^{δ′} by dominated convergence. Correct.

**5.2.** Reduction to y = 0: ∂_pΘ = 1−δR^{δ−1}−(1−δ)R^δ ≤ 0 is correct, and the monotonicity is used in the right direction. (5.2) holds because B is the right part of every cell. *Case 1* (s ≤ 0) correct. *Case 2:* r_j−u ≤ (z−u)/q ≤ 2(z−u) for M ≥ 4, also for the cell that contains z. The two bounds cover v ≤ v_M and v ≥ v_M; since v_M → 1, the quotient (1−v^δ)/(1−v^{δ′}) is ≥ e^{ε_M} on [v_M,1) for large M. Correct, and uniform in s, z. *Case 3:* v ≤ e^{−L}; the cell I_{k+1} lies in (0,z); 1−β_{k+1} = α(r_{k+2}) ≥ α(r_1); z−r_{k+2} ≤ 2(r_k−u)/M ≤ (8/3)(z−u)/M. X > r_1 ⇔ T < 1/M is correct, so c_M decays only like M^{−δ′}, and the exponential e^{−δL/2}, L > √M, wins. Correct. M does not depend on the measure: the quantifiers are right.

**5.3.** The localization theorem of Fradelizi and Guédon was compared with its statement in a recent survey (Section 6): K compact convex, f upper semicontinuous, extreme points of conv P_f are Dirac measures at points with f ≥ 0 or log-affine measures on a segment with ∫f = 0. The function λ ↦ −λ(A°) is affine and upper semicontinuous because A° is relatively open. D′ = [0,u′] is closed and contained in A°. Correct. Point masses are treated separately; singular log-concave measures on (0,1) are point masses.

**5.4.** Marginals of log-concave measures (also of lower-dimensional ones) under affine maps are log-concave, possibly point masses; D ⊂ A makes point masses harmless. The bounded density c_K in (b) is correct. Correct.

**Theorem 2.** *Item 1:* the points of [x,z] belong to the core of A′ in the open interval; correct, also at the end points. *Items 2–5:* correct. *Item 6, n = 1:* (i) D_* is closed in K: correct, because y, z, ν are fixed while x moves. (ii) correct: ½+2^{−δ} > 1. (iii) all four configurations (mass on both sides, on one side; end point of K or not) are covered; p/s and p′/s are the right masses for the splitting point, and s > 0 because μ(D_*) > 0. (iv) χ is convex with χ(0) = 0, so it is superadditive on [0,1]; the components are countably many. Correct. For n = 1 this even shows that A^♯ = A∩D_* is a Borel set. *Measurability for n ≥ 2:* the set of the bad (x,y,z,ν) is Borel, so A∖A^♯ is analytic and A^♯ is universally measurable. (The source has the same situation for A_δ; "Borel" would be too much, and it is not claimed.) *Item 6, n ≥ 2:* compact D′ from inside, relatively open A′ from outside, localization on K_1, then item 5 for the segment and the case n = 1. Correct. *Item 7:* correct in both orientations.

**Proposition 3.** Correct (for an unbounded interval first restrict to a bounded one). The limit ℓ → ∞ gives δ(x−y).

**Proposition 6.** Correct. **Insertion:** correct; the only point to check is a segment that meets both sides of the inserted interval, and there x_0 ∈ A_δ lies in the collapsed segment.

**The example A^♭ in §7** (third condition ∫_{K∖A}|x−t|dt ≤ 1): it has the properties 3, 4, (E) and (1.1), and points are lost after an insertion, as claimed. It is not affinely invariant; this should be said.

## 2. Is the question answered?

**2.1 The source.** Compared with the text on the first author's home page: the quotation on the sheet is exact. The question on the sheet is whether (1.3) can be deduced from (1.1) "in the way the additive Brunn–Minkowski inequality follows from its multiplicative form by homogeneity". So a positive answer is a deduction that applies (1.1) to other bodies and sets. A formal criterion for "no" is not given in the source.

**2.2 n = 1: yes, but (1.3) is elementary there.** The insertion argument is a deduction of the required kind: one application of (1.1) to a set in a long interval. However, for n = 1 inequality (1.3) follows at once from the definition, without (1.1). Section 2 of the source notes that in the definition of A_δ one may take x to be an end point of Δ; this is (7.1), and the second half of the proof of Proposition 6 (sum over the gaps of the closure of A_δ) is then a complete proof of (1.3). For A^♭ = A_δ, the first half of the proof of Proposition 6 uses (1.1) and (E) only to recover the definition. The sheet must say this; otherwise the reader gets a wrong idea of what the case n = 1 shows.

**2.3 n ≥ 2: "yes with (E)" is not an answer.** Corollary 5 shows A^♭ ⊂ A_δ and then *quotes* (1.3). For the operation of interest, A^♭ = A_δ, its first part says A_δ ⊂ A_δ and its second part is the theorem that is to be derived. As a deduction of (1.3) from (1.1) this is circular. What is proved is a different and correct statement: *A ↦ A_δ is the largest operation with the properties 3, 4, 5, (E) that satisfies (1.1) on intervals.* So nothing is known for n ≥ 2 about a deduction that uses the core in an essential way. The constructor says this in the text (§§7, 9), but the headings "WITH (E): YES" in `MAIN_READY.txt`, "B. With (E): yes" and "one property of A_δ decides" say more.

**2.4 What Theorem 2 excludes.** This part is good and I accept it: the properties 2–5 together with (LC), for all sets, all bodies, all log-concave measures and all dimensions, do not imply (1.3) in any dimension, however the instances are combined, because A ↦ A^♯ is a model. This is much stronger than the earlier results on averages. It is a statement about a *class of arguments*. Every deduction that decides, by looking at segments, that some point belongs to the core of a new set can use more; the insertion argument for n = 1 does. So Theorem 2 is a precise obstruction, not a negative answer.

**2.5 "(E) is the only property that is missing".** The constructor's file does not contain this sentence, and it should not be used. (a) (E) can be split. Let (E1): if x ∈ A^♭ and [x,z) ⊂ A, then [x,z) ⊂ A^♭ (K = (y,z) fixed); and (E0): if x ∈ A^♭ and [x,z) ⊂ A, then x ∈ (A∪[z,z′))^♭, computed in (y,z′), for every z′ > z. For operations with property 4, (E) is equivalent to (E0) and (E1) together. [(E0) and (E1) in (y,z′) give (E). Conversely (E) contains (E0), and (E) with restriction to (y,z) gives (E1).] A^♯ has (E1) (comment (1) in §7; I checked both orientations). So what A^♯ lacks is exactly (E0): *a point of the core stays in the core when the interval is prolonged by points of the set.* This is simpler than (E) and should be named. (b) A^♯ also lacks other properties of A_δ, for example gluing: *if K_1, K_2 are overlapping intervals and x ∈ K_1∩K_2 belongs to the cores of A∩K_1 (in K_1) and A∩K_2 (in K_2), then x belongs to the core of A in K_1∪K_2.* A_δ has this property, because it is enough to test segments that have x as an end point. For A^♯ take the set A_1 of §5, x ∈ D_1 = (0,u), A = (−R,0]∪A_1, K_1 = (0,1), K_2 = (−R,u). Then x ∈ A_1^♯ by item 7, and A∩K_2 = K_2, whose ♯-core is K_2. If gluing (or the mirror image of (E0)) held, then x would belong to A^♯, computed in (−R,1), for every R; (6.1) for uniform measures on [x−R′,d], R′ → ∞, gives |(x,d)∖A_1| ≤ δ(d−x) for all d < 1, so D_1 ⊂ (A_1)_δ, and (1.3) for n = 1 gives |A_1| ≥ δu+1−δ, a contradiction. (c) Relations between different δ are left open by the constructor himself. So "only" is wrong; "sufficient" is right.

**2.6 Recommendation.** *Partial result.* Literature status: unchanged (UNCLEAR, because the question is about a method). Not "solved" and not "disproved".

## 3. Required fixes

1. **Corollary 5 (and the sheet theorem `t:ext`):** (1.3) and its analogue need A^♭ ≠ ∅; for A^♭ = ∅ and |A| small (1.3) is false (the source assumes μ(A_δ) > 0). Also say that A^♭ is assumed measurable, or that inner measure is meant.
2. **§3 and the sheet text after `t:pairs`:** "restrictions of A to convex subsets of K correspond to ν living on these subsets" is right only if the core is taken to be A_δ∩K′. The core of A∩K′ computed in K′ can be larger (K = (0,3), A = K∖(1,2), K′ = (0,0.9): the core in K′ is K′, but 0.8 ∉ A_{1/2}). So (LC) on K′ says more than (3.1). Theorem 1 does not cover this use of (LC); Theorem 2 does, because A^♯ satisfies (LC) on every K′ with its own core. For liftings with P(K̃) = K the two cores agree. Add this, and refer to Theorem 2.
3. **Headings and `MAIN_READY.txt`:** replace "WITH (E): YES" by "n = 1: yes; n ≥ 2: with (E) the operation is contained in A ↦ A_δ, so (1.3) holds by the known theorem; this is not a derivation". Replace "one property decides" and "contains/gives back the definition of A_δ" by "A_δ is the largest operation with these properties".
4. **n = 1:** add that (1.3) follows directly from the definition (2.2).
5. **Lemma 2:** give credit. K. Ball's theorem (Studia Math. 88 (1988), 69–84) says that for an even log-concave g on ℝⁿ with 0 < ∫g < ∞ and k ≥ 1 the function v ↦ (∫_0^∞g(rv)r^{k−1}dr)^{−1/k} is a norm; for g that is not even it is still convex and homogeneous (B. Klartag; both statements are quoted in arXiv:1006.1546, Theorem 6 and Section 4). Take n = 2, k = 1, g(X,Y) = f(X)1_{(0,1)}(Y), v = (x,1): the function is x/∫_0^xf. The constructor's proof is direct and may stay.
6. **§1, §2:** the file is not self-contained: the items 1–7 and the exact form of (E) are only in a file that auditors are told not to open. Copy them into the text.
7. **§7, example:** add that this operation is not affinely invariant.

## 4. Wording that I accept for the sheet

*Literature status:* UNCLEAR (unchanged). *Our progress* (first line, after both checks): "verified (passed hostile audit and blind reconstruction); partial result: (1.3) does not follow from the dimension-free inequality by arguments that use only the formal properties of $A_\delta$; for $n=1$ there is a derivation; the question stays open for $n\ge2$". Theorems `t:pairs` and `t:sharp` can be taken as proposed. The heading, the text between the theorems, `t:ext` and the open paragraph should read as follows.

```latex
\textbf{From (1.1) to (1.3): an obstruction for all $n$, a derivation for $n=1$.} Fix $\delta\in(0,1)$. Write (LC) for the inequality $\nu(A)\ge\nu(A_\delta)^\delta$ for all
log-concave probability measures $\nu$ on open convex sets, in all dimensions. The following is a partial result.
% Theorem t:pairs as proposed
So (LC) for the pair $(A,A_\delta)$, for all log-concave measures on $K$ together, implies no better lower bound for $|A|$ in terms of $|A_\delta|$ and $|K|$ than (1.1).
% Theorem t:sharp as proposed
Hence (1.3) cannot be derived from (1.1) or (LC) by an argument that uses about $A\mapsto A_\delta$ only the properties listed in Theorem~\ref{t:sharp}, whatever bodies, sets and measures
it uses and however it combines the inequalities; the same holds for (1.5) with any $\kappa\in(0,1]$. This excludes a class of arguments. It is not a negative answer, because an argument may also
use the definition of the core. For example, $A\mapsto A^\sharp$ does not have the following property of $A\mapsto A_\delta$:
\begin{itemize}
\item[(E$_0$)] if $K=(y,z)$ is an interval, $x\in A_\delta$ and $[x,z)\subset A$, then $x\in(A\cup[z,z'))_\delta$, computed in $(y,z')$, for every $z'>z$.
\end{itemize}
\emph{The case $n=1$.} Cut the interval $K$ at a point $x_0\in A_\delta$ and insert an interval of length $R$ that belongs to the new set. The points of $A_\delta$ and the inserted points belong to the
new core. One application of (1.1) gives $|K\setminus A|\le(|K|+R)\bigl(1-(1-\frac{|K\setminus A_\delta|}{|K|+R})^\delta\bigr)$, and $R\to\infty$ gives (1.3). (For $n=1$ the inequality (1.3) also follows
directly from the definition of $A_\delta$.)
\begin{theorem}\label{t:ext}
Among all operations $A\mapsto A^\flat\subset A$ (in all dimensions) that are monotone and compatible with restrictions and liftings, and that on bounded intervals satisfy \textup{(1.1)}, \textup{(E$_0$)} and
``if $x\in A^\flat$ and $[x,z)\subset A$, then $[x,z)\subset A^\flat$'' (and the mirror images), the operation $A\mapsto A_\delta$ is the largest one.
\end{theorem}
The operation $A\mapsto A^\sharp$ has all these properties except \textup{(E$_0$)}. For $n\ge2$ Theorem~\ref{t:ext} gives (1.3) only through the known proof of (1.3), so it is not a derivation.

\emph{Still open:} for $n\ge2$, a derivation of (1.3) from (1.1) or (LC) that applies them to other bodies and sets and uses the definition of the core, without repeating the proof by localization;
% conjecture for kappa < 0 unchanged
```

The proof of `t:ext` is that of Proposition 3 and Corollary 5 with the splitting (E) ⇔ (E0)+(E1) of Section 2.5; this splitting, the gluing remark and the remark on n = 1 are the auditor's additions and need a second reader before they are recorded as verified.

## 5. Numerical tests

Own programs in `code_audit_A/`: `lp_and_sharp.py`, `exact_sharp.py`, `exact_sharp_hp.py` (the scripts of the constructor and of the writer of the paper were neither used nor opened). Nothing here is part of a proof.

1. *Linear program* (minimize ∫α, 0 ≤ α ≤ 1, α = 1 on (0,u); 160 cells, 47 slopes, 26 right and 2 left end points of truncated exponentials). By localization it is enough to test truncated exponentials. The optimum agrees with u^δ in 6 digits for (δ,u) = (0.3,0.2), (0.5,0.05), (0.5,0.5), (0.7,0.2), (0.7,0.8).
2. *Proposition 4.* The density has a closed form, which I found while checking it: substituting t = v/(1+v), y = uv in the definition gives α_δ(r) = I_τ(δ,1−δ), τ = u(1−r)/(r(1−u)) for r ≥ u, with the regularized incomplete beta function I. It agrees with the definition up to 2·10^{−12}. (4.1) was tested for 600 random log-concave f (minima of affine functions as logarithms, random supports) on grids with 2000, 8000 and 32000 points: smallest quotient 1.00000.
3. *The sets of 5.1.* |A| = 0.5111, 0.2860, 0.8484 for the first three rows of the constructor's table: the same values. Over all slopes and right end points (grid and local optimization, z−u down to 10^{−10}) the relative margin (1−v^δ−ν(B))/(1−v^δ) for v = ν(D) ≥ ½ is ≥ 0.12, and log(ν(A)/v^δ) for v < ½ is ≥ 0.043, in four cases; no violation. (For u = 0.5, δ = 0.7, δ′ = 0.6, M = 40 the set has |A| = 0.662 > 0.650: here δ′ is too far from δ to beat (1.3). This is not a contradiction; the theorem lets δ′ → δ.)
4. *Theorem 2, item 6, n = 1.* **Two earlier versions of my own test gave quotients μ(A)/μ(A^♯)^δ down to 0.981 and 0.985, i.e. an apparent violation. Both were errors of the test, and the point is settled:** (a) the first version computed A^♯ and μ on a grid with 200 points; (b) the second one used exact integrals, but its test measures never started exactly at a left end point of an interval of B, where the supremum in (6.1) is attained. In both cases only finitely many instances of (6.1) were tested, so A^♯ came out too large and the quotient too small. Example for (b): B = (0.16559,0.36711)∪(0.93224,0.95774), δ = 0.52660. The point x = 0.5225 was counted as a point of A^♯; the true supremum in (6.1) is 1.0219 > 1, attained for y = 0.16559. The correct component begins at 0.548275.

   *Exact test* (`code_audit_A/exact_sharp.py`; written without looking at the writer's test). Let B be a finite union of intervals [b_i,e_i) in K = (0,1), and Φ(P,a,b) = P+a−P^δ(P+a+b)^{1−δ}. With R = P/(P+a+b): ∂_PΦ = 1−δR^{δ−1}−(1−δ)R^δ ≤ 0, ∂_aΦ > 0, ∂_bΦ < 0. For a log-affine ν (enough by localization) (6.1) is Φ ≥ 0 with P = ν([x,z]), a = ν(A∩[y,x)), b = ν(B∩[y,x)). By the signs it is enough to take z = 1 and y = b_i < x; the slope is the only parameter left. If [x,x′) ⊂ A, the condition for y < x implies the one for x′; so in every gap of B the set D_* is one interval, and its end points are found by bisection. In the same way μ(A) ≥ μ(D_*)^δ has to be tested only for log-affine μ whose support begins at a left end point and stops at a right end point of an interval of B or of D_*. So there is no grid in the set, in the condition or in the measures; only one-dimensional minimizations over the slope. The number printed is Φ relative to P(a+b)/P; it must be ≥ 0, and 0 is attained (equality in (6.1) at the end points of D_*).
   Results: on the four sets for which the earlier tests failed the smallest margin is 0 up to rounding. In 178 random sets with 1–5 intervals (200 were drawn; A^♯ was empty for the others) equality is attained in every one, and the smallest margin in double precision is −4.8·10^{−11}, at slopes ≈ 2·10⁵, where an error of 10^{−16} in an end point has this effect. The two sets with the most negative values were recomputed with 60 digits (`code_audit_A/exact_sharp_hp.py`): their smallest margins are +4.9·10^{−25} and +3.0·10^{−25}. The components of A_δ (38 in 12 random sets) are all contained in those of D_*, as item 1 says. The corrected grid test also gives 1.00000000 as its smallest quotient (15 sets, 900 densities).
5. *Failure of (E0) for ♯* (Section 2.5): for u = 0.2, δ = 0.5 and x = 0.15, 0.19 ∈ D the supremum of the left side of (6.1) is 1.0000 on (0,1), and 1.018, 1.029 after (0,1) is prolonged to (−10,1) by points of the set. So x is lost.

## 6. Literature

Source: Zap. Nauchn. Sem. POMI 351 (2007), 54–78, read in the copy on the first author's home page (§§1, 2). The localization theorem: compared with Theorem 3.5 in arXiv:2512.10848 (survey), which quotes Fradelizi–Guédon 2004. Own search, 22 December 2026, 05:15–05:21 PT, titles and abstracts: works citing the source (20 in one database), works citing Fradelizi 2009 (34) and Fradelizi–Guédon 2004 (63 according to the database), title searches for "dilation-type inequalities" (17 hits) and "dilation inequality" with "log-concave" (9 hits), arXiv. No title concerns a derivation of (1.3) from (1.1). I did not open the full texts of the citing papers. No result came from the public copy of the repository.

*Novelty:* Theorems 1 and 2: new as far as I can tell. Lemma 2: known (fix 5). Lemma 1: classical. Propositions 3 and 6, Corollary 5, insertion: elementary.

## 7. Record

Times are Pacific time, 22 December 2026. 05:05: first look; the files did not have the announced md5, the coordinator was told; 05:10: the version e7ab5448… was named by the coordinator. The names of files in two working folders of other people under `/tmp` were listed; nothing in them was opened. No blind reconstruction and no `blind_*` file was opened before this report was final. 05:37: a test of the operation ♯ with 60 random sets gave 0.985; a corrected version gave 0.981 on another set (05:49); the cause was found at 05:52 and removed; exact test 05:55–06:13. The writer's note on the same point (`STATUS.md` of the paper, a few lines) was read at 05:54, when the cause was already known.
