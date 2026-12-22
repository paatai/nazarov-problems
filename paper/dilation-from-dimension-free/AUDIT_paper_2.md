Curated by Paata Ivanisvili

# Paper audit 2 — `paper/dilation-from-dimension-free`

- Audited: `main.tex`, draft 1, 10 pages, md5 9796681a3834044759782e6331dcbc8d (read again at the end). The version announced for this audit, md5 d50bbea706641136df1bf9b151f9fef4, was replaced by the author at 05:53:28 PT. The only differences are the new Remark 6.2 and one sentence in Section 1.4 that refers to it. I checked both versions completely.
- Tuesday 22 December 2026, PT. Start 05:53, final version 06:50.
- `AUDIT_paper_1.md` was not opened, nor any file in `code_audit1/` (the names of the files there were seen in a listing). `main.tex` was not edited. No git command that writes was run. The reports of the target were read for context; the derivations below are my own.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 5 MINOR)

**Theorem 1.3 is correct.** I derived every step of its proof again and found no gap. The exact test (no grid in the condition, Section 2) confirms it: the smallest quotient is 1, and it is attained in the equality cases. The value 0.985 came from a test that checks only finitely many instances of (5.1); it accepts points that do not belong to A^♯ (Section 2.4).

Items 1–4 of `STATUS.md` ("not covered by the two checks") are complete and correct; so is the new Remark 6.2 (Section 3). All other statements are correct as printed. The five fixes concern one page number, the wording of one sentence of the abstract, one missing half-sentence and two references inside proofs. The paper states exactly what is proved and what is open; it does not claim to answer the question of Bobkov and Nazarov.

## 1. Statements

| Statement | Checked before | This audit |
|---|---|---|
| Lifting remark, Section 1.2 | once | correct |
| Corollary 2.2 (localization in the form used) | inside the proofs of the source | correct; Theorem 2.1 compared with the original paper (Section 6) |
| Lemma 3.1, Lemma 3.2, Proposition 3.3 (item 4 of STATUS) | in another form | complete and correct |
| Theorem 1.1, Lemma 4.1 | twice | correct |
| Theorem 1.3, parts (i), (ii) | twice; one of the verdicts was suspended until 06:13 | **correct** |
| Remark 5.1 (item 1) | no | complete and correct |
| Theorem 1.4, Lemma 6.1 | twice | correct |
| Section 6.2, two proofs of (6.2) | the first twice, the second once | correct |
| Remark 6.2 (n ≥ 2, cones; new) | no | complete and correct |
| Remark 6.3 (E ⇔ S + E_0), Remark 6.4 (gluing) (item 2) | found by the hostile auditor, no second reader | complete and correct (F5 for one reference) |
| Remark 6.5 (converse for n = 1) (item 3) | no | complete and correct |

## 2. Theorem 1.3

### 2.1 The proof, step by step
- *Definition, trivial cases.* Point masses, x = y, and x = z (ν not a point mass) give a left side ≤ 1. For y = z the measure is a point mass.
- *(M)* clear. *(P)*: if P is constant on [y,z], then [y,z] ⊂ P^(-1)(A) and the first term is 0; otherwise P is injective on [y,z], and B∩[y,x), [x,z], ν are transported to the corresponding objects for P(x). *(S)*: for x' ∈ [x,z_0) the exchanged condition has first term 0; the direct one is trivial for y ≥ x and is weaker than the one for x if y < x.
- *Measurability.* S is Borel, A∖A^♯ is A∩(analytic set). One half-sentence is missing for y = z (F3).
- *A_δ ⊂ A^♯.* For x' ∈ [c,d], c < x: |[c,d]∖A'| = |[c,x]∖A| ≤ δ|x−c| ≤ δ|d−c|. So [x,z) lies in the core of A', and (1.2) is (5.1). Correct.
- *n = 1, D_\* closed in K:* y, z, ν are fixed, x moves; both terms are continuous because ν has a density. Correct.
- *n = 1, |D_\*∩B| = 0:* at a density point the left side tends to 1/2 + 2^(−δ) > 1. Correct.
- *n = 1, the gaps (the key step).* Let J = (a,b), p = μ((a_0,a]), p' = μ([b,b_0)), σ = p+p' = 1−μ(J).
  p = 0: (5.1) at b on (a,b_0) is μ(B∩J) + p'^δ ≤ 1, and p' = 1−μ(J).
  p, p' > 0: σ(1−p') − p = p'(1−σ) > 0, so the point t with μ((a_0,t)) = p/σ lies in (a,b). The measure on [t,b_0) has the mass p'/σ, and the part [b,b_0) has the proportion σ of it; (5.1) at b gives μ(B∩[t,b)) ≤ (p'/σ)(1−σ^δ). In the same way μ(B∩(a,t]) ≤ (p/σ)(1−σ^δ). The sum is 1−σ^δ = χ(μ(J)). Correct, also if a or b is an end point of K.
- *n = 1, the sum.* χ is convex with χ(0) = 0, so it is superadditive (also for countably many terms), and Σμ(J) = 1−μ(D_\*). So μ(B) ≤ χ(1−μ(D_\*)) = 1−μ(D_\*)^δ. Correct.
- *n ≥ 2.* Compact D ⊂ A^♯∩K_0 from inside (A^♯ is universally measurable), relatively open G ⊃ A∩K_0 from outside, Corollary 2.2, then (P) and the case n = 1 on the open segment. Correct.
- *Part (ii).* D_1 = (0,u) contains no point of B_1, so the direct condition is trivial; the exchanged one follows from ν([y,x]) ≤ ν(D_1) and ν(B_1) ≤ 1−ν(D_1)^δ, which holds for the sets of Section 4 (F4). Preimages by (P). Correct.

### 2.2 Exact form of (5.1) for finitely many intervals
Let K = (0,1), B = [c_1,d_1]∪…∪[c_m,d_m], and let x lie in the component (p,q) of A. I consider the direct condition; the exchanged one is the mirror image.
1. *Log-affine ν are enough.* Suppose that (5.1) fails for ν on [y,z]. Then w = ν([x,z]) ∈ (0,1). Apply Theorem 2.1 on [y,z] to f = 1_[x,z] − w and Φ(λ) = λ(B∩[y,x]). A point mass at a point of [x,z] has Φ = 0, because x ∉ B. So the maximum is attained at a log-affine λ on a segment [y',z'] with λ([x,z]) = w and λ(B∩[y',x)) ≥ ν(B∩[y,x)), and (5.1) fails for λ.
2. *z = 1 is the worst case.* Fix the slope s and y. With t = ν([x,z]) and the density ρ of B on [y,x) with respect to e^(sr)dr the left side of (5.1) is G(t) = ρ(1−t)+t^δ. G is concave and G(1) = 1. If G(t_1) > 1 for some t_1 < t_0 < 1, then G(t_0) > 1. Since t increases with z, the condition for z → 1 contains all others.
3. *y = c_i is the worst case.* Let z = 1, P = ∫_x^1 e^(sr)dr, M = ∫_y^1 e^(sr)dr, b = ∫_(B∩[y,x)) e^(sr)dr. The condition is b ≤ Θ(M) = M − P^δM^(1−δ), and Θ' = 1−(1−δ)(P/M)^δ ∈ [δ,1). If y moves to the left through A, then b stays and Θ grows; through B, b grows by the same amount as M, and Θ by less. So b−Θ is maximal at y = x, where it is 0, or at a left end point c_i < x (for c_1 = 0: in the limit y → 0).
4. *The threshold.* For y = c_i the numbers M and g = M−b do not depend on x ∈ (p,q), and the condition is P ≤ (gM^(δ−1))^(1/δ), that is x ≥ x_i(s) with ∫_(x_i(s))^1 e^(sr)dr = (gM^(δ−1))^(1/δ). For s → −∞, x_i(s) → min(1, c_i+(d_i−c_i)/δ).

So A^♯∩(p,q) is one interval, and its end points are suprema of explicit functions of the one real variable s. It is enough to test (1.2) for log-affine μ (localization, as in Section 5.4) with full support, for all sets: for μ on a smaller interval K' use (P) and the set A∩K'.

### 2.3 Results (`code_audit2/exact_sharp.py`, `equality_and_grid.py`; outputs in the `.txt` files)
```
V0. thresholds x_i(s) against the definition in high precision, |s| from 1e-3 to 1e3: 2346 tests, largest error 1.7e-10
V1. computed thresholds, high precision: (5.1) fails just below and the extremal instance holds just above: 328 tests, 0 wrong
V2. random log-concave measures at points of the computed cores: largest left side of (5.1) minus 1 = 3.6e-10
A. 400 random sets, 308 with nonempty core: smallest quotient mu(A)/mu(A#)^delta over all log-affine mu: 1.0000000000; delta=0.600, s=37077.281, B=[(0.157, 0.157), (0.1882, 0.1896), (0.4682, 1.0)], core=[(0.0, 0.1142)]
C. minimizing search, 4 runs: smallest quotient 1.0000000000; delta=0.600, s=65064.7883, B=[(0.0533, 0.0535), (0.853, 0.8533), (0.8678, 0.8696)], core=[(0.0, 0.0532), (0.0536, 0.8528), (0.8535, 0.8667), (0.8707, 1.0)]
E. B=[(0.0, 0.1), (0.2, 0.24)], delta=0.4: A#=[(0.3176, 1.0)], threshold x=0.31762694 from component 0 at s=-1.58532; mu_s(A)/mu_s(A#)^delta = 1.000000000000; minimum over |s|<=40: 1.000000000000 at s=-1.58532
E. B=[(0.0, 0.3), (0.4, 0.42)], delta=0.6: A#=[(0.513, 1.0)], threshold x=0.51300533 from component 0 at s=-6.73889; mu_s(A)/mu_s(A#)^delta = 1.000000000000; minimum over |s|<=40: 1.000000000000 at s=-6.73889
E. B=[(0.0, 0.05), (0.1, 0.13), (0.2, 0.22)], delta=0.3: A#=[(0.2975, 1.0)], threshold x=0.29746685 from component 0 at s=-0.88183; mu_s(A)/mu_s(A#)^delta = 1.000000000000; minimum over |s|<=40: 1.000000000000 at s=-0.88183
F. the first set of E, (5.1) only for 1 value(s) of s in [-6,6]: accepted set (0.314123,1), quotient 0.996485 at s=-1.92
F. the first set of E, (5.1) only for 3 value(s) of s in [-6,6]: accepted set (0.314123,1), quotient 0.996485 at s=-1.92
F. the first set of E, (5.1) only for 5 value(s) of s in [-6,6]: accepted set (0.315144,1), quotient 0.997540 at s=-1.83
F. the first set of E, (5.1) only for 25 value(s) of s in [-6,6]: accepted set (0.317617,1), quotient 0.999990 at s=-1.59
F. the first set of E, (5.1) only for 401 value(s) of s in [-6,6]: accepted set (0.317627,1), quotient 1.000000 at s=-1.59
F. the first set of E, (5.1) for all slopes, but only for y>=0.05: accepted set (0.300000,1), quotient 0.979423 at s=-3.09
F. the first set of E, (5.1) for all slopes, but only for y>=0.02: accepted set (0.300000,1), quotient 0.979423 at s=-3.09
F. the first set of E, (5.1) for all slopes, but only for y>=0.01: accepted set (0.305323,1), quotient 0.986382 at s=-2.67
F. the first set of E, (5.1) for all slopes, but only for y>=0.001: accepted set (0.316381,1), quotient 0.998785 at s=-1.71
F. the first set of E, (5.1) for all slopes, but only for y>=0.0001: accepted set (0.317502,1), quotient 0.999880 at s=-1.60
G. u=0.25, delta=0.5, delta'=0.42, M=60: |A|=0.5601 < delta u+1-delta=0.6250 (u^delta=0.5000); (0,0.249098) belongs to A^# (r_J-u=9.0e-04)
G. u=0.3, delta=0.6, delta'=0.52, M=60: |A|=0.5358 < delta u+1-delta=0.5800 (u^delta=0.4856); (0,0.299439) belongs to A^# (r_J-u=8.4e-04)
D. 150 random sets (111 with nonempty core), |s|<=40: smallest quotient 1.0000000000; delta=0.656, s=-37.000, B=[(0.9463, 0.9468)], core=[(0.0, 0.946), (0.947, 1.0)]
```
The smallest quotient in A is an equality case (B contains the end point 1 of K). In C and D it is the trivial limit in which μ concentrates at an end point of K that belongs to A^♯. Lines G show the obstruction itself: |A| < δu+1−δ, although A^♯ contains (0,u) up to the length of the truncation. V0 and V1 compare the thresholds with the definition in high precision, in both directions; V2 tests points of the computed sets A^♯, most of them close to an end point, against random log-concave measures that are not log-affine (the excess of 10^(−10) is rounding and quadrature). *Correction of my own work:* a first version of the program computed the thresholds wrongly; its sets A^♯ were too small, so that the inequality could not fail, and the one-sided test V2 did not detect it. A comparison with a grid showed the error; the results above are from the corrected program.

### 2.4 The value 0.985
In the examples E equality holds in (1.2) for ♯ at a finite slope, to 12 digits. So (1.2) is sharp for ♯, and a test that checks (5.1) only for some instances accepts too many points and gives quotients below 1 even for very simple sets. The lines F show this for B = [0,0.1]∪[0.2,0.24], δ = 0.4: if (5.1) is tested for all slopes but only for y ≥ 0.01, the quotient is 0.986; if it is tested for all y but only for three slopes, it is 0.9965; with more instances it increases to 1. This agrees with the explanation in the final version of the hostile audit of the target (06:13), which I read after my derivation was finished: there the left end points of the intervals of B, where the supremum is attained, were missing. **The point is settled.**

## 3. Items 1–4 of `STATUS.md`
1. **Remark 5.1: complete and correct.** For y < x < z in K the open segment I is an affine image of an interval, so (P) and (M) put x into the ♭-core of A' in I, (S) puts [x,z) into it, and (1.2) for n = 1 is (5.1). The exchanged condition follows by the reflection. Since ♯ itself has (S) and (1.2), "largest" is justified.
2. **Remark 6.3: complete and correct.** (E) ⇒ (S) by restriction to (y,z), (E) ⇒ (E_0) trivially; (E_0) in (y,z') and then (S) in (y,z') give (E). ♯ satisfies (1.1) (uniform measure in (1.2)) and (S), but not (1.3), so by Theorem 1.4 it does not have (E). **Remark 6.4: complete and correct.** Gluing for A_δ: a segment with the end point x lies in K_1 or in K_2. For ♯: (5.1) for the uniform measure on [−R',d], exchanged, is |(x,d)∖A_1| ≤ (d+R')(1−(1−(d−x)/(d+R'))^δ) → δ(d−x); to the left of x there is nothing outside A_1; so (0,u) ⊂ (A_1)_δ, and (6.2) gives 1−|A_1| ≤ δ(1−u), against |A_1| < δu+1−δ. One reference should be changed (F5).
3. **Remark 6.5: complete and correct.** ξ belongs to the ♭-core on I_ε, so the assumption applies and gives |I_ε∖P^(-1)(A)| ≤ δ|I_ε|; ε → 0. **Remark 6.2 (new): complete and correct.** With c = δu+1−δ we have 1−c = δ(1−u). For a segment from height h_0 ≤ u to height h_1 > c the part outside A has the proportion (h_1−c)/(h_1−h_0), which increases in h_0 and in h_1 and is therefore less than (1−c)/(1−u) = δ. |K∖A|/|K| = 1−c^n, |K∖A_δ|/|K| ≤ 1−u^n, and c^n < δu^n+1−δ for n ≥ 2. Equality in (1.3): "≥" in (1.3) gives |A_δ| ≤ u^n|K|. The last statement: if |K^R∖A^R| = |K∖A| and |K^R∖A^R_δ| ≤ |K∖A_δ|, then (1.1) and |K^R| → ∞ give |K∖A| ≤ δ|K∖A_δ|.
4. **Section 3: complete and correct.** *Lemma 3.1:* t = v/(1+v), v = (a/b)w. *Lemma 3.2:* h'' = (f/F³)(2xf−(2+kx)F); the bracket is affine in F, positive for F = 0, and for F = F_0 it has the sign of the second derivative of a positive multiple of kρ/(e^(kρ)−1), which is convex; at e < 1 the slope jumps upwards, since h' ≤ 1/F. *Proposition 3.3:* ρh(1/ρ) = 1/F(1/ρ), and 1/Y = T/u+(1−T) is a convex combination of 1/u and 1. It describes the same law as before: Y > r if and only if T < u(1−r)/(r(1−u)).

## 4. The other proofs
- **Lemma 4.1.** Reduction to y = 0: ∂_pΘ ≤ 0 by the inequality of the means with the exponent δ(δ−1)+(1−δ)δ = 0. Case 1 uses that B lies at the right end of each cell. Case 2: r_j−u ≤ (4/3)(z−u), sℓ_j ≤ 2/√M; the ranges v ≤ v_M and v ≥ v_M cover everything. Case 3: v ≤ e^(−L); I_(k+1) ⊂ (0,z); α(r_1) = P(T < u/(r_1M)) ≥ cM^(−δ'); for M ≥ 8/δ also e^(−4L/M) ≥ e^(−δL/2). In all cases M depends only on u, δ, δ', not on the measure. Correct.
- **Sections 4.2, 4.3.** D ⊂ G excludes point masses in the localization; the density of the projected volume is bounded because K is bounded. Correct.
- **Theorem 1.4.** Step 1: (1.1) in (y,z') gives |(y,x)∖A| ≤ R(1−(1−|x−y|/R)^δ) → δ|x−y|. Step 2: a slightly longer segment lies in K, because K is open. The last sentence uses only that the right sides are monotone. Correct.
- **Section 6.2.** No point of the closure of A_δ is a density point of B, and every gap has an end point in the closure. In the insertion argument the only point to check is a segment that contains only inserted points of the core: then the collapsed segment contains x_0. Correct.

## 5. Fixes (`code_audit2/fixes.diff`)
**F1** (Section 1.1, citation after the quotation). The quoted sentence stands completely on p. 55 of the Zapiski version (p. 54 ends with the display (1.3)).
- Old: `\cite[pp.~54--55]{BN}; ``opposit'' is the original spelling`
- New: `\cite[p.~55]{BN}; ``opposit'' is the original spelling`

**F2** (Abstract, third sentence). The abstract attributes to Bobkov and Nazarov the comparison "as the Brunn--Minkowski inequality is derived from its multiplicative form". Their sentence says only that the direction is not clear and that the difference is very similar to that between the two forms of the Brunn--Minkowski inequality (quoted exactly in Section 1.1). The derivation by a change of scale is the reading of the paper. The abstract should report the sentence as it is. (Abstract after the change: below 1920 characters.)
- Old: `They wrote that it is not clear whether the second one can be derived from the first one, as the Brunn--Minkowski inequality is derived from its multiplicative form.`
- New: `They wrote that it is not clear whether the second one can be derived from the first one, and that the difference between them seems to be very similar to that between the Brunn--Minkowski inequality and its log-concave variant.`

**F3** (Section 5.1, measurability). The set $S$ contains quadruples with $y=z$, although only the instances with $y\ne z$ were discussed. The equivalence "$x\notin A^\sharp$ if and only if ..." needs the remark that they do no harm for $x\in A$: then $y+t(z-y)=x\notin B$ for all $t$, and the inequality with $>1$ fails.
- Old: `For $x\in A$ we have $x\notin A^\sharp$ if and only if $x=y+\tau(z-y)$ for some $(y,z,\tau,\rho)\in S$.`
- New: `If $y=z\in A$, then $(y,z,\tau,\rho)\notin S$, because the first term is $0$. So for $x\in A$ we have $x\notin A^\sharp$ if and only if $x=y+\tau(z-y)$ for some $(y,z,\tau,\rho)\in S$.`
(the same place, next sentence (style only: "So" twice))
- Old: `So $A\setminus A^\sharp$ is the intersection of $A$ with a continuous image of a Borel set`
- New: `Hence $A\setminus A^\sharp$ is the intersection of $A$ with a continuous image of a Borel set`
(the same place, last sentence ("Hence" twice))
- Old: `that is, with an analytic set. Hence $A^\sharp$ is universally measurable`
- New: `that is, with an analytic set. Therefore $A^\sharp$ is universally measurable`

**F4** (Section 5.5). Theorem 1.1 only says that some pair of sets has the property. What is used is the inequality for the sets of Section 4 (with $M$ as in Section 4.2), and it was proved there.
- Old: `and $\nu(B_1)\le1-\nu(D_1)^\delta$ by Theorem~\ref{thm:pairs}.`
- New: `and $\nu(B_1)\le1-\nu(D_1)^\delta$ by \eqref{eq:pair}, which was proved for these sets in Section~\ref{ss:alllc}.`

**F5** (Remark 6.4). "A set as in Section 4.1" may have any $M\ge4$; for small $M$ the statement $x\in A_1^\sharp$ is not proved. The sets of Section 5.5 are meant, that is, with $M$ so large that Lemma 4.1 holds.
- Old: `To see this, let $A_1$ be a set as in Section~\ref{ss:sets} with $|A_1|<\delta u+1-\delta$; it exists because $u^\delta<\delta u+1-\delta$.`
- New: `To see this, let $A_1$ be a set as in Section~\ref{ss:small} with $|A_1|<\delta u+1-\delta$; it exists because $u^\delta<\delta u+1-\delta$.`

## 6. Literature
- Bobkov and Nazarov 2007, original version: definition of A_δ, (1.1)–(1.3), Theorem 1.1 (κ ≤ 1, μ(A_δ) > 0), the quotation with the spelling "opposit" (p. 55), universal measurability (p. 57): as cited.
- Fradelizi 2009: Theorem 1, proved independently ("simultaneously and independently"); Section 4 restates the localization theorem. As cited.
- **Fradelizi and Guédon 2004, original paper, opened** (the writer had seen only a restatement): Theorem 2 for s = 0 is Theorem 2.1 of the paper, with the same hypotheses.
- Ball 1988, Theorem 5: exactly the statement in the text. Klartag 2006, Theorem 2.2: functions that are not even, with g(0) > 0; here g(0) = 0, which is one reason for the word "essentially", and the paper gives a direct proof.
- Kechris, Theorems 17.25 and 21.10; Nazarov, Sodin and Volberg 2002 (the title agrees with the page of the journal up to the spelling of "zeros"); bibliographic data of the other entries: correct.
- The description of [DL] (averages over liftings, Jensen's inequality) agrees with its Theorem B; [BM] and [DT] support the sentence on localization and needles.
- *Novelty:* a search for derivations of (1.3) from (1.1) and for operations like ♯ gave nothing. "New as far as we know" is fair.

## 7. House rules, build
Author line, `pdfauthor`, Acknowledgments with the prescribed sentence (once): correct. No internal jargon, no unused macro, no uncited reference. With `fixes.diff` applied (`patch -p1` in the folder of the paper): three runs of pdflatex, no warnings, no overfull or underfull boxes, 10 pages; abstract 1860 characters.

`STATUS.md` gives "pp. 54-55" and describes the verdict on Theorem 1.3 as suspended; both should be updated when the paper becomes final.

md5 of `code_audit2/fixes.diff`: e18f63d5749a9740c8f1f50c0cab86bd
