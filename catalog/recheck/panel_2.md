Curated by Paata Ivanisvili

# Status panel, reader 2

Tuesday 22 December 2026. Started 06:57 PT, first complete version 07:10 PT, **final version 07:16 PT**.

**What I read.** For every problem: the sheet (verbatim statement, previous results, our progress, open points), its paragraph in `catalog/recheck/reverse_audit_{1,2,3}.md`, and the AUDIT.md of the targets behind it; where a result of today is not recorded yet, the verdict pages of its audit and of its reconstruction. Of the sources I opened those of N084 (arXiv:math/0402412), N121 (arXiv:2305.15646) and N193 (arXiv:0911.0092); the quotations on the sheets are correct. In the literature I opened the introductions of Bernshteyn (arXiv:1604.07349) and of Dąbrowski–Tolsa (arXiv:2402.08615), Theorem 2.1 of Rahman–Virág (arXiv:1402.0485), and the abstracts of Myroshnychenko–Ryabogin–Tatarko–Yaskin (arXiv:2611.11635) and Wang (arXiv:2609.11444). Everything else is taken from the sheets. Two things were checked again: the disproof for N127 (the version that is enough for the label, read completely, no gap found) and the exponent for two intervals in N131 (numerically). No other proof was checked again.
**Not opened:** `panel_1.md`, `panel_3.md`.
**Conflicts of interest.** I wrote blind reconstructions for two parts of N058 and for the statements behind item (19) on the sheet of N225. For N105 I read the opinion of the auditor on the status before I decided.

**How I decided.** The label belongs to the question as printed. A result on one part of a question goes into the status sentence and not into the label, unless the source itself treats this part as the question. Where SOLVED and PARTIAL seem equally defensible, I take PARTIAL.

## Table

| Problem | Kind of text | Recommended status | What is missing | Running check |
|---|---|---|---|---|
| N127 | conjecture, two implications | **DISPROVED AS PRINTED (here)**, for p > 4 | the other implication, for every pair of exponents; the disproved one for target exponents q ≤ 4 | none |
| N013 | open-ended question | **PARTIAL** (rank one, the case named in the source: settled in the literature) | rank r ≥ 2: which commutators occur, in terms of the spectral measures | PARTIAL after every outcome |
| N028 | open-ended question | **PARTIAL** | m-linear operators, m ≥ 2; the pairs of weights that are good for all operators with cancellation | PARTIAL after every outcome |
| N037 | remark, no question | **SOLVED IN THE LITERATURE in the setting of the source** (codimension one): Dąbrowski–Tolsa, Theorem 1.2 | outside this setting: necessity for 1 < m < n−1, n ≥ 54, m ≥ 14, n−m ≥ 14 | none |
| N105 | yes/no question | **PARTIAL** (dimension one: solved here, yes) | n ≥ 2: a transference plan that works without cutting the measure into segments | none (both checks finished) |
| N121 | question, plus an open-ended remark | **PARTIAL** (the question itself is answered) | sharp constant in abs(g−o) ≤ C_d diam K for d ≥ 3 | after check A3: still PARTIAL |
| N131 | conjecture | **PARTIAL** (the printed exponent π/2 is false, by classical facts) | exponent π for all pairs of sets of finite measure | none |
| N190 | (a) question of other authors, (b) expectation without proof | **PARTIAL** ((b) answered) | (a), for example a = 1/4, b = 1/3 | none |
| N193 | question with a definite answer | **SOLVED IN THE LITERATURE, asymptotically**: Bernshteyn, Theorem 1.1, with Rahman–Virág, Theorem 2.1 | exact values; first open degree d = 5 (3 or 4 colours) | none |
| N084 | (a) question, (b) "it would be interesting to extend" | **PARTIAL** ((a) solved in the literature: Wang, preprint) | (b) for smooth metrics that are not real-analytic | none |
| N058 | remark, asks for a method of proof | **PARTIAL** | direct proof for s > 13, d−s > 13, d ≥ 52 | after check A5: still PARTIAL |
| N225 | three questions | **PARTIAL** (Question 6: solved in the literature; Question 2: answered here for bounded spectral densities) | Question 5: the nodal lines of the random plane wave are bounded | none |

## The problems one by one

(Each paragraph: 1. what is asked; 2. status; 3. status sentence or missing statement; 4. strongest objection against my recommendation.)

### N127 (Nazarov 1992, "cautious version", attributed there to Kislyakov)
1. A conjecture. For every p > 2 the statements (b)_p "Λ is a Λ(p)-set" and (c)_p "log^((p−2)/2)(1+1/abs(f)) is integrable, uniformly over the normalized f with spectrum in Λ" imply each other with an arbitrarily small loss of p. It has a definite truth value.
2. **DISPROVED AS PRINTED (here).** The source prints one conjecture with two arrows, and one arrow is false. The failure does not come from the wording or from the loss ε: one Λ(4)-set satisfies (c)_p for all p and is not a Λ(q)-set for any q > 4. Both checks have passed (one set for each q > 4, which is enough: reconstruction at level 1; one set for all q: level 2). Since this is the only label of the list that claims something for this project, I read the proof of the first version myself (`lambda-p-direction-two/constructor_A.md`: small-ball bound uniform in the dimension, the finite sets, the gluing, the final estimate) and found no gap.
3. Status sentence: "The conjecture is false as printed: for every p > 4 the uniform log-integrability (c)_p does not imply that Λ is a Λ(p−ε)-set, if ε is small. The other implication, from Λ(p)-sets to log-integrability, is open for every pair of exponents, and it is open whether (c)_p implies Λ(q) for some 2 < q ≤ 4, q < p."
4. Objection: the author adds that "not a single implication" is known in either direction, so he sees two independent statements, and about the first one, which many readers will take for the heart of the matter, only the necessity of the loss ε is proved. So the label must never appear without the second half of the sentence.

### N013 (Nazarov–Volberg 2002, §7)
1. An open-ended question: "what can be said about Z if it almost intertwines two singular unitary operators?" One case is named: "up to rank-one operator".
2. **PARTIAL**, and also after the blind reconstruction of `averaged-wave-operators-2`, because that target is about averaged wave operators and not about the description of Z.
3. Missing: for r ≥ 2, conditions on the two matrix spectral measures (for instance a matrix Poisson-A₂ condition with testing conditions) that are necessary and sufficient for a bounded Z with ZU₁−U₂Z = Σ_{j≤r}(·,a_j)b_j. What may be said in the same line: rank one is settled in the literature (form of Z: Kapustin 2005, 2010; boundedness: the two-weight theorem for the Hilbert transform, by Lacey, Sawyer, Shen, Uriarte-Tuero and Hytönen, to which the source itself points); here: a criterion for finite rank by an analytic matrix function, and Kapustin's conjecture on averaged wave operators is false for every rank ≥ 3.
4. Objection: the only case that the source names is settled, and a question of the form "what can be said" can never be closed if this is not enough.

### N028 (Lerner–Nazarov, §14)
1. An open-ended question: "How much information will be lost on this way?", if Calderón–Zygmund operators are replaced by sparse operators.
2. **PARTIAL**, whatever the checks of the second and third part give.
3. Missing: (i) the comparison for m-linear operators, m ≥ 2, although the passage is about the m-linear sparse operators (only the statement on the whole class is proved for them); (ii) a description of the pairs of weights for which all operators with T1 = T*1 = 0 are bounded; (iii) for one weight and a fixed family of homogeneous kernels, the exact loss if the family characterizes H¹ and its kernels vanish together on a set of directions of positive measure (the other cases are in the second and third part, with one check so far); (iv) matrix weights. What may be said: for the class of all operators nothing is lost in monotone inequalities; for the operators with T1 = T*1 = 0 the loss is infinite for some pairs of weights; for one weight it is one logarithm against all martingale transforms and a power of the characteristic against the Hilbert transform alone.
4. Objection: the source fixes no precise question, its natural version for the whole class has a complete answer, and most of the missing items are refinements that we chose ourselves.

### N037 (Nazarov–Volberg 2008, §1)
1. A remark and no question: "the multi-dimensional analogs of criterion (1.6) … are not known now". (1.6) is the curvature criterion for the Cauchy integral.
2. **SOLVED IN THE LITERATURE in the setting of the source.** The source proves the multidimensional analogue of its other criterion (1.1) for the (n−1)-dimensional Riesz transform in ℝⁿ (Theorem 6.2 there), and it speaks of the "multidimensional analogs" of (1.1) and of (1.6) in the same sentence; in this setting the analogue of (1.6) is Theorem 1.2 of Dąbrowski and Tolsa (arXiv:2402.08615; Mem. Amer. Math. Soc. 321 (2026), no. 1634; sufficiency: Girela-Sarrión 2019). They call it "a full geometric description" and present it as the higher-dimensional counterpart of the description by Menger curvature. For the Cauchy integral their condition is equivalent to (1.6) (Azzam–Tolsa), so it is the right analogue. (The first page of §6 of the printed paper was not available to us. It should be looked at before the label is changed.)
3. Status sentence: "For the (n−1)-dimensional Riesz transform, the case treated in the source, the geometric criterion is known: growth of degree n−1 and the Jones energy bound on all cubes (Dąbrowski–Tolsa). For 1 < m < n−1 the necessity is open in the literature for measures that are not AD-regular; it is proved here if n ≤ 53 or min(m, n−m) ≤ 13, and open for most of the other pairs."
4. Objection: "multi-dimensional" need not mean codimension one, and a reader who asks for all 1 < m < n, as our own sheet does, must say PARTIAL.

### N105 (Bobkov–Nazarov 2007, §1)
1. A yes/no question: can the sharp dilation inequality be reached "by virtue of suitable transference plans, even in dimension one"? The words "suitable" and "by virtue of" are not formal.
2. **PARTIAL**, with the first line "dimension one: solved here, the answer is yes". For n ≥ 2 the answer is yes only in the literal sense: Monge's map gives the sharp inequality (Theorem 1 of `dilation-needle-plan`; audit VALID, reconstruction VALID at level 1, 06:57 PT). But the proof cuts the measure into measures on segments, and the source offers exactly this method as the alternative ("Instead, here we apply the … localization lemma"). The route is known in substance (Klartag 2017, Tsuji 2021). Our own final paper says that for n ≥ 2 the question "remains open" and that the route by needles "is not a proof by a transference plan".
3. Missing: for n ≥ 2, a proof of (1.5) by a plan that does not pass through a decomposition into needles, for example by the Knothe map or the Brenier map with more information on A than its density on the initial pieces of the segments (that much is not enough: Theorem t:two of the sheet). This is Problem 11.1 of the paper. If SOLVED is preferred, the only honest wording is "solved in the literal sense; for n ≥ 2 by localization in the language of transport", and the paper has to be changed in the same step.
4. Objection: the sentence of the source is answered word for word in every dimension by one canonical plan, and what is missing is a method and not a statement.
*Note.* The sheet was changed at 07:13 PT in the same sense, after I had written this paragraph (07:10 PT).

### N121 (Nazarov–Ryabogin–Yaskin; A25 of Croft–Falconer–Guy)
1. A question: how far apart can c(Ω) and c(∂Ω) be "relative to some natural linear size of Ω"? The concluding remarks add an open-ended sentence on "other pairs of distinguished points and other notions of linear size", with the centroid and the circumcentre of planar bodies as example.
2. **PARTIAL**, also after check A3 (part A3 of `centroid-circumcentre`: audit VALID, reconstruction not finished).
3. Missing: the sharp constant in abs(g−o) ≤ C_d diam K for d ≥ 3, the higher-dimensional form of the first example of the source (d = 2: Eggleston 1969); also the boundary centroid against the incentre and the circumcentre. What may be said: the question itself is answered in all dimensions, for the width and the diameter by Myroshnychenko, Ryabogin, Tatarko and Yaskin (preprint of November 2026, unrefereed), for the circumradius as an immediate consequence of this preprint, and for the mean width here.
4. Objection: the only sentence with a question mark is answered, and the other pairs enter the source only with "one can also consider".

### N131 (Nazarov 1993, §2.2)
1. A conjecture, mentioned as "the conjectured inequality" without an author: C ≤ A_δ exp((π/2+δ) μ(E)μ(Σ)) for all sets of finite measure. It has a definite truth value.
2. **PARTIAL.** The printed inequality is false already for two intervals, where the exponent is π (own numerical check: for μ(E)μ(Σ) = 7 one has log C = 19.57; the asymptotic formula gives 19.53, and the exponent π/2 would give about 11 plus a constant). But this is not our disproof: it is a consequence of the asymptotics of the largest prolate eigenvalue (Fuchs 1964, Slepian 1965), which are older than the conjecture, and it is in substance in Reznikov 2010. The value π/2 comes from the Gaussian, which is not extremal; the problem behind it, the best exponent for general sets, is open.
3. Missing: C(E,Σ) ≤ A_δ exp((π+δ) μ(E)μ(Σ)) for all sets E, Σ of finite measure. Known: the best exponent lies between π and 10.6; it is π if one of the two sets is an interval. The status line must say that the printed exponent is wrong.
4. Objection: the printed conjecture has a definite truth value, namely false, and the label "partial" does not show this.

### N190 (Nazarov–Peres–Shmerkin, §5)
1. Two parts. (a) A question of Peres and Shmerkin that the source quotes: is Leb(C_a+C_b) > 0 whenever d_a+d_b > 1 and log b/log a is irrational? (b) An expectation of the authors: Leb(C_a+λC_b) "may" be zero for some λ ≠ 0 if 1/a and 1/b are Pisot numbers, "but we do not have a proof".
2. **PARTIAL.** (b) is answered: this happens for all multiplicatively independent integers 1/a, 1/b ≥ 3 (Branch, preprint of December 2026; for the pair 1/3, 1/4 of the source also from a refereed theorem of Tsoukalas et al.), and for infinitely many other Pisot pairs (here); it does not happen for all Pisot pairs (thickness; Newhouse, Astels).
3. Missing: Leb(C_a+C_b) > 0 for all pairs in Shmerkin's exceptional set with d_a+d_b > 1, irrational log b/log a and (1/a−2)(1/b−2) > 1; first of all for a = 1/4, b = 1/3.
4. Objection: (b) is the part that comes from the authors of the source, and it is settled; (a) was asked in an earlier paper and is only quoted.

### N193 (Lyons–Nazarov, §5)
1. A question with a definite answer for every degree: "What is the minimum number of colors for a proper coloring that is an IID factor?" The source continues with bounds for large degree d.
2. **SOLVED IN THE LITERATURE, asymptotically.** The source itself treats the question for large d (between d/(2 log d) and d+1), and Bernshteyn writes that Lyons and Nazarov "asked what the correct value … should be" and that his bound "answers" this question, by giving "the right order". The word "asymptotically" has to stay in the label.
3. Status sentence: "For the d-regular tree the least number of colours is (1+o(1)) d/log d as d → ∞ (upper bound: Bernshteyn, Adv. Math. 353 (2019), Theorem 1.1; lower bound: Rahman and Virág, Ann. Probab. 45 (2017), Theorem 2.1). The exact number is known only for d = 3 (Conley, Marks, Tucker-Drob) and d = 4, 6, 7, 10 (here); the first open degree is d = 5, where it is 3 or 4."
4. Objection: the source asks for the minimum number and not for its order of growth, and this number is unknown for all but five degrees; read in this way the status is PARTIAL.

### N084 (Nazarov–Polterovich–Sodin, §7.4)
1. Two parts. (a) A question: "What is the optimal bound for Vol({u>0}) in terms of its doubling exponent" for harmonic functions in the ball, n ≥ 3? (b) A wish: "It would be interesting to extend Theorem 1.4 and to explore the local asymmetry … for eigenfunctions on higher-dimensional manifolds." Theorem 1.4 is about surfaces with a smooth metric, so (b) is meant for smooth metrics.
2. **PARTIAL.** (a) is solved in the literature: Z. Wang (preprint of 2026, Theorem 1.6 and Proposition 6.6), order (log β)^(1−n); unrefereed, but read completely by two readers here, and proved here a second time. (b) is solved here for real-analytic metrics, with the order (log λ)^(1−n).
3. Missing: (b) for smooth metrics that are not real-analytic, n ≥ 3: a lower bound of the order (log λ)^(1−n), or at least λ^(−o(1)), for the fraction of a ball on which the eigenfunction is positive. Known: λ^(−(n−1)/2) (Mangoubi 2008).
4. Objection: (a) is the only sentence with a question mark, it gives the title of our entry, and it is what the later literature calls the question of this paper; with this reading the entry is solved in the literature.

### N058 (Jaye–Nazarov–Tolsa, §1.4)
1. A remark that asks for a method: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)" It is meant for all 0 < s < d.
2. **PARTIAL**, and also after check A5: the proof in A5 covers all non-integer s, but it passes through the Wolff energy, which is condition (iv). (Conflict of interest, see above.)
3. Missing: a proof of (iii)⇒(ii), or of (ii)⇒(i), that does not use the energies of (iv), for s > 13, d−s > 13, d ≥ 52 (some of these pairs are settled). What may be said: "answered for every s if d ≤ 51, and in every dimension if s ≤ 13 or s ≥ d−13".
4. Objection: the remark says "we do not know how to do that", and this is no longer true in any dimension up to 51; the rest is the range of one method.

### N225 (Sodin's lecture notes on joint work with Nazarov)
1. Three questions with definite answers. Question 2: the asymptotics of Var N(R;F), with the expected order vol B(R) "under some assumptions, similar to those of Theorem 1". Question 5: show that the nodal set of the random plane wave has no infinite component. Question 6: large components of {F > ε}.
2. **PARTIAL.** Question 6 is solved in the literature (Muirhead, Rivera, Vanneuville, Ann. Probab. 51 (2023), Corollary 1.10, where this is said). Question 2 is answered here in part: for all fields with a bounded spectral density of compact support (and a little more) Var N(R;F) ~ σ² vol B(R) with σ² > 0, and a central limit theorem holds, in balls and in cubes; under the assumptions of Theorem 1 of the source alone the volume order is false, also for isotropic fields (Theorems C, D, E of the sheet, version of 07:13 PT; audits and reconstructions finished between 05:27 and 07:02 PT). (Conflict of interest, see above.)
3. Missing: Question 5, that is, almost surely every component of the zero set of the random plane wave is bounded; nothing on it is proved here. Inside Question 2 the asymptotics for the random plane wave, the field of §4 of the lecture notes, are missing too: the variance is only known to lie between cR and CR^(5/2).
4. Objection: these are three separate questions, and the expectation in Question 2 is decided for the natural class of fields; if the entry were split, Question 6 would be closed and Question 2 nearly so.

## Close calls

- **N105** is the only entry where I hesitated between SOLVED HERE and PARTIAL. For SOLVED: the printed sentence is answered with yes in every dimension. For PARTIAL: for n ≥ 2 the answer uses the method which the source names as the alternative, and our final paper says so. Under the rule "overclaiming is worse" this gives PARTIAL. The first line should say clearly that dimension one is solved.
- **N037**: the label depends on the setting. If the entry is meant as on our sheet, for all 1 < m < n, the label is PARTIAL and the status sentence stays the same.
- **N193**: the label is right only together with the word "asymptotically".
- **N127** is the only entry of the list for which I recommend a label that claims a settled conjecture for this project. It is correct only with the sentence about the other implication next to it.
- **N084 and N121**: the part with the question mark is settled, but the source adds a second problem, and this one is open. PARTIAL is right; the status line should begin with the settled part.
- **N013, N028, N058, N131, N190, N225**: no serious case for SOLVED.

None of my labels depends on a check that is still running.
