Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 1 (a statement about the scope; no theorem and no proof is affected), minor 3, cosmetic 3. Audited: `main.tex` of paper/dilation-only-segments, commit df0d7c180, md5 78b2502391b93af9e69b40a7f7e67d79 (421 lines, 11 pages). Started 30 December 2026, 2:25 AM PST; finished 2:48 AM PST.

# Paper audit 2: dilation-only-segments (N104)

## 1. Summary

- All theorems, lemmas and remarks are correct as printed. I derived every step again, with special care for Sections 4.1 and 4.2, Lemma 2.5 and inequality (2.4), which only the writer had read.
- **The description of the result is wrong in one point (issue 1).** Section 6.1 says that an instance may be chosen after A. This is true for Theorem 1.2(b), but not for Theorem 1.4. If it is allowed, **one** application of (1.2) is enough for every n: if |K∖A| > |B_0|, some ray ω has |{t : tω ∉ A}| > 1−u, and the instance of Theorem 1.2(a) with this ω and a large R gives a contradiction. In the argument for the Brunn–Minkowski inequality the one application also depends on the sets. So "one application to other bodies, as for the Brunn–Minkowski inequality, does not exist" is not what Theorem 1.4 proves. What is proved: (i) no finite family that is fixed before A is enough; (ii) with one copy of A, fixed or chosen after A, finitely or infinitely many, some of the instances have to be degenerate.
- Finiteness does not separate n = 1 (where the answer is yes) from n ≥ 2: for n = 1, too, no finite family of full instances that is fixed before A gives (1.5) (own proof after issue 1). The known derivations for n = 1 use the limit R → ∞. So the negative answer for n ≥ 2 rests on Theorem 1.2(b), not on Theorem 1.4.
- The same sentences stand on the sheet (Section 6) and in the proposed `our_status` in `targets/dilation-self-improvement-2/INTEGRATION.md` (lines 27 and 77, point (1): "This contains the step that works for the Brunn–Minkowski inequality"). They come from the hostile audit (`audit_hostile_S.md`, line 49, Fix 5, and line 132: "also chosen after A … For this pattern the answer is no"). Whoever decides on the label should know this.
- I did not open the report of the first auditor.

## 2. Table of statements (every step derived again from the printed text)

| Statement | Verdict | What was checked |
|---|---|---|
| Section 1.2: A_0 ∈ 𝒜, (1.5) equals (1.3) for the pair (C,K), sharp | VALID | (1−θ)s+θ < u for θ < 1−δ; \|C\| = s^n\|K\| |
| Definition 1.1, (1.6); Definition 1.3, (1.8) | consistent | K'∖A' = M' ⊔ (K' ∩ P^{-1}(K∖A)); D' cannot meet the preimage of K∖A; core data survive in (2.2), (2.3) |
| Lemma 2.1(a), (b) | VALID | reverse Fatou; equality in (1−δ, δ) forces y, z on one ray; x̂ = p_{1−δ}; neighbourhood of x̂ is missing |
| Lemma 2.2, Remark 2.3 | VALID | chord (y_1, y_2 ∈ I) and cut (J leaves I); d ≥ 1−(1−Δ)^{δ'} ≥ δ'Δ; d ≥ (1−b^{δ'})Δ |
| Lemma 2.4 | VALID | sign change on oriented hyperplanes through F_i; martingale limits; dim Z_∞ ≤ 1; fibres for dim E = 1 |
| Lemma 2.5 | VALID | line not in V: S_1 ∩ V = ∅ for small θ; line in V: Jacobian z^{m−1}, z_2² > z_1z_3, m ≥ 2 |
| Theorem 1.2(a), case n = 1 (Section 3) | VALID | limit δ(1−s) = 1−u; e^{t−1}: ν(B_0) = 1−e^{−(1−u)} = β |
| Proposition 4.1, first case | VALID | b_k = 0, 1; (4.3) with C_p = 1+1/ε; Step 2 with J = L∩H ⊂ int T, Cauchy–Schwarz, θ' ↓ θ |
| Proposition 4.1, second case | VALID | (4.5) with (3/ε_k)^n balls; \|P_kc\| ≥ r_0/δ'_k − 1; (i), (ii), (iii); (4.7) also for t = ∞; Step 4 with constant 3 |
| Theorem 1.2(b), Remark 4.2 | VALID | compactness of 𝓡, no atoms; (b): only the quotient by δ_0 changes |
| Lemma 5.1, (5.2), Theorem 1.4 | VALID | exceptional set: ≤ m atoms and the images of the P_j that are not onto; the plane P_j(J_σ) contains 0 |
| Remark 5.2(a), (b) | VALID | O_1 = K' ∩ P^{-1}(Ω); D relatively closed |
| Products (6.1) | VALID | one coordinate alone; ΠC'_i ⊃ C' |
| Example for (4) (6.2) | VALID | f concave; shares e^{−κℓ}, e^{−κℓ/δ'}; {0 < f ≤ ℓ} ⊂ K because u+ℓ ≤ 1 |

## 3. Sources and credits

| Reference | Opened | Result |
|---|---|---|
| [BN] | Zapiski version, author's page (25 pp.); p. 55 looked at as an image | The quotation is verbatim, "opposit" included; it stands at the top of p. 55. (1.1), (1.2), (1.3) have the same numbers there. Theorem 1.1 (κ-concave μ, Borel A, μ(A_δ) > 0) contains (1.3) and, for κ = 0, (1.2) for Borel sets |
| [NSV] | arXiv:math/0108212, Section 1 | The lemma is stated for compact convex F and **closed** E ⊂ F, and "verbatim" for finite log-concave measures, again with closed E. The paper needs Borel sets: issue 2 |
| [Fra] | arXiv:0807.0080v1 | Theorem 1: all Borel sets, all s ≤ 1; μ(F_t) < 1 corresponds to \|A_δ\| > 0; "simultaneously and independently" is said there. Correct |
| [DF] | the repository, paper/dilation-from-dimension-free | Section 6.2 is the derivation for n = 1 (cut at a point, long interval inserted; the map back is not affine). Description correct but not complete: issue 3 |
| [DL] | the repository, paper/dilation-lifting | "averages over liftings", "one gap, cores known in advance, extensions of the measure": agrees with its Theorem B, the class Mix′ (one gap, cores common to all sets of the gap) and its right extensions of the measure. Correct |
| [Bor], [KLS], [Kla], [LS] | bibliographic record only | data correct; used for standard facts |

## 4. Necessary changes in the paper

Every old text occurs exactly once. A copy with all changes compiles: 11 pages, no warning, no overfull box above 5 pt.

### Issue 1 (major; scope): finite families are fixed before A
What is wrong: see the summary. Check of the claim: with E = ball of radius ε around a point of the axis, n = 2, δ = 0.4, s = 0.3, the set A_1 = A_0∖E is excluded by one instance of Theorem 1.2(a) with R = 1, 4, 32, 512 for ε = 0.03, 0.01, 0.001, 0.0001. For n = 1 the set K∖[u−qη, 1−η], 1 < q < e^{1−u}, η small, satisfies the inequality of the sharp instance e^{t−1}, although |K∖A| > |B_0|. In 1c the set E must lie in A_0.

**1a. Abstract, line 38.** Old:
```latex
Then finitely many applications do not give the sharp inequality for the pair $(C,K)$, even if several affine copies of $A$ are used at the same time. The same holds for infinitely many applications with one copy of $A$, if none of them is close to a measure on a segment; here the values of $\delta$ that are used have to stay away from $0$, if a part of the outside of $K$ is left out. On the other hand, applications to segments are sufficient.
```
New:
```latex
Then a finite family of applications that is fixed before $A$ does not give the sharp inequality for the pair $(C,K)$, even if several affine copies of $A$ are used at the same time. Applications with one copy of $A$ do not give it either, no matter how many of them are used and whether they are chosen before or after $A$, if none of them is close to a measure on a segment; here the values of $\delta$ that are used have to stay away from $0$, if a part of the outside of $K$ is left out. On the other hand, applications to segments are sufficient.
```

**1b. Section 1.1, end, line 64.** Old:
```latex
that finitely many of them are never enough, and that infinitely many applications with one copy of $A$ are enough only if some of them are degenerate, for example close to measures on segments.
```
New:
```latex
that a finite family of them that is fixed before $A$ is never enough, and that applications with one copy of $A$, finitely or infinitely many, fixed or chosen after $A$, are enough only if some of them are degenerate, for example close to measures on segments.
```

**1c. Section 1.4, last paragraph, line 126.** Old:
```latex
For $n=1$ the situation is different. There is one instance with $\nu(B_0)=\beta$ and $\nu(E)>0$ for every set $E\subset K$ of positive measure (Section~\ref{sec:segments}). Its inequality excludes all sets $A_1=A_0\setminus E$ with $|E|>0$. So Theorem~\ref{t:copies} is false for $n=1$, and Theorem~\ref{t:main}(b) would be empty, because everything lies on a line.
```
New:
```latex
In Theorem~\ref{t:copies} the family is fixed before $A$. This is necessary. If $|K\setminus A|>|B_0|$, then $|\{t\in(0,1):t\omega\notin A\}|>1-u$ for some unit vector $\omega\in K$, because $t^{n-1}$ is nondecreasing, and one instance of Theorem~\ref{t:main}(a), with this $\omega$ and a large $R$, excludes $A$. So one instance is enough, if it may be chosen after $A$; by Theorem~\ref{t:main}(b) it has to be degenerate for some of the sets $A$.

For $n=1$ there is one instance with $\nu(B_0)=\beta$ and $\nu(E)>0$ for every set $E\subset K$ of positive measure (Section~\ref{sec:segments}). Its inequality excludes all sets $A_1=A_0\setminus E$ with $E\subset A_0$, $|E|>0$. So Theorem~\ref{t:copies}, which is a statement about sets of this kind, is false for $n=1$, and Theorem~\ref{t:main}(b) would be empty, because everything lies on a line. This instance alone does not give \eqref{eq:goal} for $n=1$: it does not exclude $A=K\setminus[u-q\eta,1-\eta]$ if $1<q<e^{1-u}$ and $\eta>0$ is small. The derivations for $n=1$ use a limit, $R\to\infty$.
```

**1d. Section 1.5, beginning, line 129.** Old:
```latex
For $n\ge2$ the way from \eqref{eq:lc} to \eqref{eq:sharp} by one application to other bodies, as for the Brunn--Minkowski inequality, does not exist in the class of Definitions~\ref{d:inst} and~\ref{d:copies}, and finitely many applications do not suffice either. With infinitely many instances one can derive \eqref{eq:goal}, but then for every $T$ and $w$ some of them are $w$-degenerate on $T$; if all of them are full, this means that they look on $T$ like measures on segments.
```
New:
```latex
For $n\ge2$ no finite family of applications in the class of Definitions~\ref{d:inst} and~\ref{d:copies} that is fixed for the pair $(C,K)$ gives \eqref{eq:goal}. In the argument for the Brunn--Minkowski inequality there is one application, but it depends on the two sets. With infinitely many instances, or with one instance that is chosen after $A$, one can derive \eqref{eq:goal}. But if there is one copy of $A$ in each instance, then for every $T$ and $w$ some of them are $w$-degenerate on $T$; if all of them are full, this means that they look on $T$ like measures on segments. In this sense other bodies than segments do not help.
```

**1g. Section 1.5, second paragraph, line 131.** Old:
```latex
infinite families of instances with several copies, infinite families with $\delta'\to0$ that are not full,
```
New:
```latex
infinite families of instances with several copies or such instances that are chosen after $A$, infinite families with $\delta'\to0$ that are not full,
```

**1e. Section 6.1, line 375.** Old:
```latex
An instance may be chosen after $A$, for example with parameters that depend on $|A|$ as in the argument for the Brunn--Minkowski inequality, as long as $C'$ lies in the core for all $A\in\cA$.
```
New:
```latex
In Theorem~\ref{t:main}(b) an instance may be chosen after $A$, for example with parameters that depend on $|A|$ as in the argument for the Brunn--Minkowski inequality, as long as $C'$ lies in the core for all $A\in\cA$. Theorem~\ref{t:copies} is about families that are fixed before $A$ (see the remark after it).
```

**1f. Section 6.2, (1), line 381.** Old:
```latex
\item[(1)] Infinite families of instances with several copies of $A$ that are not products.
```
New:
```latex
\item[(1)] Infinite families of instances with several copies of $A$ that are not products, and instances of this kind that are chosen after $A$.
```

**Remark for n = 1 (own proof; not needed for the changes).** Let an instance be full and tight, ν(B_0) = β, with 0 < b < 1 and ν(Ω) > 0. Then the density h of ν satisfies h(1−) > h(u−). So for a finite family there is q > 1 such that A = K∖[u−qη, 1−η] satisfies all inequalities (1.6) for small η, although |K∖A| = |B_0|+(q−1)η. (Instances that are not tight, or do not see Ω, cause no problem.) *Proof.* By Lemma 2.4 almost all needles are tight; so let N = 1, P = id, I = (α, e) with distribution function F, and consider a needle with λ(Ω) > 0. (i) *Core on both sides of (s,1]*, with masses b_−, b_+ > 0 (a side of mass 0 can be dropped). Let c_− be the supremum of the left part. Choose z with F(z) = b_−/b and apply (1.2) on both sides of z; the sum of the bounds is 1−b^{δ′}. If z ≤ u or z ≥ 1, one side contains no point of B_0; if u < z < 1, the left side satisfies the core condition with (z−u)/(z−c_−) < δ′. So the inequality is strict, and the needle is not tight. (ii) *Core only on the right:* the component of I∖(C″∪Q) that meets Ω leaves I on the left; by the proof of Lemma 2.2 (d ≥ δ′Δ) its mass is 0, a contradiction. (iii) *Core only on the left*, a := sup C″ ≤ s. In the same way e ≤ 1; and e < 1 is impossible, because then G = [e−δ(e−s), e) ∈ 𝒢 has more mass than B_0. So e = 1, F(u) = b^{δ′}, b ≤ F(a) < 1 and 1−u ≤ δ′(1−a). As log F is concave and F(1) = 1, we get log F(u) ≥ δ′ log F(a) ≥ δ′ log b = log F(u). There is equality, so log F is affine on [a,1]. So F(t) = e^{κ(t−1)} there with κ > 0, and the density increases by the factor e^{κ(1−u)} from u to 1. Needles that do not meet Ω only increase h(1−).

### Issue 2 (minor; hypothesis and credit): (1.2) for Borel sets
[NSV] proves (1.1) and (1.2) for closed sets A (and compact K in (1.1)). The paper uses (1.2) for Borel sets, for example in (2.3) and Lemma 2.2. This is Theorem 1.1 of [BN] for κ = 0, and Theorem 1 of [Fra] for s = 0.

**2. Section 1.1, after (1.2), line 58.** Old:
```latex
These inequalities do not depend on the dimension. In a fixed dimension the sharp inequality is
```
New:
```latex
In \cite{NSV} the set $A$ is closed; for Borel sets \eqref{eq:lc} is the case $\kappa=0$ of \cite[Theorem~1.1]{BN} and the case $s=0$ of \cite[Theorem~1]{Fra}. These inequalities do not depend on the dimension. In a fixed dimension the sharp inequality is
```

### Issue 3 (minor; description of an earlier paper of the project)
[DF] has two results: an obstruction (Theorem 1.3 there: some formal properties are not enough) and a sufficient property (Theorem 1.4 there: with the extension property they are enough). The text mentions only the first and says "the formal properties are not enough".

**3. Section 1.6, line 136.** Old:
```latex
and it is shown that the formal properties of the operation $A\mapsto A_\delta$ are not enough for a derivation; there the definition of $A_\delta$ may not be used. Here it may be used.
```
New:
```latex
and only formal properties of the operation $A\mapsto A_\delta$ may be used, not its definition: it is shown that monotonicity and the behaviour under affine maps are not enough for a derivation, and that one further property, the extension property, is enough, because it leads back to the definition of the core. Here the definition may be used.
```

### Issue 4 (minor; two sentences do not fit together)
Section 1.5 says that Theorem 1.2(a), an application of (1.2) to segments, "is the known proof"; Section 6.2(5) says that the known proofs use the definition of the core *outside* of (1.2). Both are right only with a word of explanation. For general pairs the known proof also needs the bisection and a rearrangement on the needles, so "for this pair" is needed.

**4a. Section 1.5, line 129.** Old:
```latex
This is the known proof of \eqref{eq:sharp} by localization \cite{BN,Fra}.
```
New:
```latex
For this pair, this is the known proof of \eqref{eq:sharp} by localization \cite{BN,Fra}, with \eqref{eq:lc} on segments in the place of the definition of the core.
```

**4b. Section 6.2, (5), line 385.** Old:
```latex
The known proofs of \eqref{eq:sharp} are of this kind.
```
New:
```latex
The known proofs of \eqref{eq:sharp} are of this kind: they use the definition on the needles.
```

### Issue 5 (cosmetic): Section 5.3
The intervals S_1 ∩ L and S_3 ∩ L are closed and contain the end points of the open interval J, so Lemma 2.2 cannot be applied to them literally.

**5. Section 5.3, line 364.** Old:
```latex
Lemma~\ref{l:one} with $d=0$ gives $\sigma'(S_2)\le\sqrt{\sigma'(S_1)\sigma'(S_3)}$ for $S_i=S_i(\tau,\kappa,\theta)$.
```
New:
```latex
Lemma~\ref{l:one} with $d=0$ and the open intervals $J_i:=\{x\in L:|x\cdot\omega_0-z_i|<\kappa\}$ gives $\sigma'(S_2)\le\sqrt{\sigma'(S_1)\sigma'(S_3)}$ for $S_i=S_i(\tau,\kappa,\theta)$, because single points have measure $0$.
```

### Issue 6 (cosmetic): example for (4)
K′ has to be open, so W has to be open.

**6. Section 6.2, example, line 388.** Old:
```latex
let $W$ be a small ball around $0$ in the hyperplane $v^\perp$,
```
New:
```latex
let $W$ be a small open ball around $0$ in the hyperplane $v^\perp$,
```

### Issue 7 (cosmetic): `code/test_three_intervals.py`, line 2
Old: `# random test of inequality (2.5): lambda(J2)` New: `# random test of inequality (2.4): lambda(J2)`

## 5. Statement on theorem numbers and formal points
The numbers of theorems and formulas stay the same with all changes. First page and pdfauthor correct; the sentence in the acknowledgments is there, and such names occur nowhere else; no e-mail address; no undefined reference.

## 6. Sheet N104 (problem.tex at df0d7c180, md5 4845e1f2aec00ea9be477237ceedc805)
Theorems A and B, the definitions, the outline of the proofs and the example agree with the paper and are correct. Necessary (same reason as issue 1): S1, S2, S3, S5. S4 is cosmetic: only a lower bound is proved. A copy with all changes compiles, 11 pages.

**S1. Head, "Our progress", line 49.** Old:
```latex
Finitely many such applications are never enough, even
if several affine copies of $A$ are used in one application (Theorem~B). This contains the step that works for the Brunn--Minkowski inequality: one application to other bodies. Infinitely many applications with one copy of $A$ are enough only if, on a given ball, some of them look like measures
near a segment, or if values of $\delta$ close to $0$ are used and a part of the outside of $K$ is left out (Theorem~A(b)). Applications to segments are enough (Theorem~A(a)); this is in essence the known proof by localization.
```
New:
```latex
A finite family of such applications that is fixed before $A$ is never enough, even
if several affine copies of $A$ are used in one application (Theorem~B). Applications with one copy of $A$, also infinitely many, and also if they are chosen after $A$ as in the step that works for the Brunn--Minkowski inequality, are enough only if, on a given ball, some of them look like measures
near a segment, or if values of $\delta$ close to $0$ are used and a part of the outside of $K$ is left out (Theorem~A(b)). Applications to segments are enough (Theorem~A(a)), and then one segment that is chosen after $A$ suffices; this is in essence the known proof by localization.
```

**S2. Section 3, "What is covered and what is not", line 185.** Old:
```latex
instances that are chosen after $A$, and products of instances.
```
New:
```latex
instances with one copy of $A$ that are chosen after $A$ (Theorem~A(b)), and products of instances. Theorem~B is about families that are fixed before $A$: if $|K\setminus A|>|B_0|$, then one instance of Theorem~A(a), with $\omega$ and $R$ that depend on $A$, already gives a contradiction.
```

**S3. the same list, line 190.** Old:
```latex
\item \emph{infinite families with several copies of $A$} (other than products), and infinite families with $\delta'\to0$ that are not full;
```
New:
```latex
\item \emph{infinite families with several copies of $A$} (other than products) and instances of this kind that are chosen after $A$, and infinite families with $\delta'\to0$ that are not full;
```

**S4. Outline, (ii), line 180.** Old:
```latex
Now the points of $C'$ have a distance of order $1/\delta'$ from $T$.
```
New:
```latex
Now the points of $C'$ have a distance of at least the order $1/\delta'$ from $T$.
```

**S5. "What remains open", first item, line 337.** Old:
```latex
or with infinite families that use several copies of $A$. For them the question is open.
```
New:
```latex
or with several copies of $A$, in infinite families or in applications that are chosen after $A$. For them the question is open.
```

After both audits: the words "draft, paper audit pending" in the list of papers at the end.

## 7. Optional improvements
1. Section 1.3, "one application, to one new body": add "which depends on the given sets".
2. Section 1.5, "one pair (C,K) for each n and δ": the theorems hold for every choice of s and θ_0.
3. (4.7) is too wide; its number stands alone on the line above. Two lines would be better.
4. Section 1.6: a reference for Payne–Weinberger and Gromov–Milman, for example "see [BN, p. 56]".
5. Page 11 contains one reference only.

## 8. Attacks by program (evidence only)
Lemma 2.2 with Remark 2.3: 11.1 million triples of intervals, log-concave step densities, Q chosen greedily (almost maximal), δ′ from 0.05 to 0.95: no violation (largest value of the left side minus the right side 1e-16). Lemma 2.1(b), n = 2, three choices of (δ, s, θ_0), ρ = 0.1 and 0.04: the largest share of the test set on segments from C is at most δ for ε ≤ 0.001. Example for (4): 20,000 segments, largest share 0.295 for δ′ = 0.3; K′ ∩ B_0 = {0 < f ≤ ℓ} on 400,000 points. Issue 1: `one_instance.py`. Programs: folder `n104_AUDIT_paper_segments_2_code/`.
