Curated by Paata Ivanisvili

# N054, version 2 of the complex measures, delta check, part B1

Auditor of part B1. Started Wed Dec 30, 2026, 2:01 PM PST. **STATE: complete (02:09 PM PST).**
Files in `n054_v2_audit_version/` (all md5 agree with the brief): constructor_1_v2.md 5ae0c864... = [1]; constructor_B1_v3.md 3f4e40f1... = [B1]. Not opened: the other delta reports, the blind files, other audits of N054.

**Answer to the main question: yes, they fit.** Definition 1 of [1] implies everything that [B1] uses, Definition 4 of [1] and (P) of [B1] have the same content, and the version of the flows in 3.9 is a version for which (S) and (P) hold together, as [B1] needs it. No mathematical error in [B1]. To be fixed: four texts (F1 to F4), all short.

## 1. Verdicts

| item | verdict |
|---|---|
| [B1], proof (last reading of the whole text) | **OK** |
| [B1], Section 0 and Section 6, item 1: what is used of (S) | **FIX F1** (refers to the old Definition 1; with the new one "without (S3) the theorem is false" is no longer right) |
| [1], Definition 1, conditions | **OK** for B1 |
| [1], Definition 1, sentence in brackets after (S3) ("cannot be omitted") | **FIX F2** (the example does not show this) |
| [1], Definition 4 | **OK** (one word on F, F4) |
| [1], 3.9, "The version of the flows" | **OK**: the right version for B1; small additions F4 |
| [1], 3.9, Lemma 8 as used in (S1) and in "small flux" | **FIX F3** (one missing step: the base points move with n) |
| [1], 3.14 | OK, with F4 |
| Theorem B1 = Theorem 3 of [1]: still the statement that I audited? | YES; the class of surfaces is now at least as large, see Section 2 |

## 2. Do the definitions fit?

| [B1] uses | [1] has | fit |
|---|---|---|
| flows and iota fixed at every point | Definition 1, first line; iota phi_s = phi_{-s}iota without "a.e." | same |
| (S1) (only in 1.3) | (S1) | same |
| (S2) (1.1, 1.3, Lemma 0) | (S2), with a new last sentence | [1] is stronger |
| conclusion of Lemma 0 | last sentence of (S2), for every null set of times | contained in [1] |
| (S3), first part (Lemma 0, (c)) | (S3), first part | same |
| (S3), second part, with B^phi, B^psi (Lemma 0, (c), (f)) | "small flux", with P*, H* | [1] implies [B1], proof below |
| (P): injective orbits; every n, almost every l, almost every x | Definition 4 | same |
| (E1) to (E3), connected | Definition 3, Theorem 3 | same |

*"Small flux" implies the form in [B1].* Let v be in B^psi: for a set T' in T of positive measure the piece {psi_a v : -1 <= a <= 0} meets h_t((-l,l))\P, at a = a(t). A single point lies on h_t for finitely many t only, by (S2); so a(t) is in (-1,0) for some t in T'. Then y = psi_{a(t)}v is in H\P, psi_{(-1,1)}y contains the whole piece, so y is in H*, and v is in psi_{(0,1)}H*. So B^psi is contained in psi_{(0,1)}H*. The same for B^phi and P*.

*Two ways to use [B1] with Definition 1 of [1].* (i) As it is: Lemma 0 is proved from (S2) without its last sentence, (S3) and injective orbits. (ii) Shorter: the last sentence of (S2) is Lemma 0. Then of (S) only (S1) and (S2) are used. This confirms the remark in MAIN_READY_1v2.txt.
*The class.* The old Definition 1 (11:34 PT) with (P) implies the new one (Lemma 0; "small flux" is weaker than the old flux condition). So Theorem B1 now speaks of at least as many surfaces as the text that I audited, and its proof covers them.

## 3. Exact texts of the fixes

**F1 ([B1], references to (S)).** Definition 1 has changed: its (S2) now contains the conclusion of Lemma 0. With it the theorem holds without (S3); so three sentences have to be adapted. The proof does not change.
- First paragraph: instead of "parts_A/p00.md": "constructor_1_v2.md, Definitions 1, 3 and 4".
- Section 0, from "Condition (S)" to "Without (S3) the theorem is false.":
> Condition (S) = (S1), (S2), (S3) is that of Definition 1 in constructor_1_v2.md ("most neighbours of an orbit segment run parallel to it"). It is used only through 1.1 and 1.3 below: (S1) and (S2) in 1.3, (S2) in 1.1. The last sentence of (S2) there ("no exceptional crossings") is the conclusion of Lemma 0 below; if it is assumed, (S3) is not needed in this text. Lemma 0 shows that it follows from the rest of (S2), from (S3) and from injective orbits. If neither this sentence nor (S3) is assumed, the theorem is false (audit of version 1, 4.1).
- Next sentence: "The second part of (S3) is used **in Lemma 0** in this form ...", and at its end: "[It follows from "small flux" in Definition 1: a point lies on h_t for finitely many t only; so for v in B^psi there are t in T and a in (-1,0) with y = psi_a v in h_t((-l,l))\P. Then y is in H*, and v is in psi_{(0,1)}H*. The same for B^phi and P*.]"
- Section 6, item 1, second sentence: "(1.1) follows from (S2), if its last sentence is included. This sentence follows from the rest of (S2), (S3) and the injectivity in (P) (Lemma 0), but not from (S1), (P) and the rest of (S2); without it and without (S3) the theorem is false (audit of version 1, 4.1: ...)." The same in MAIN_READY_B1_v3.txt ("All three parts of (S) are used", "Without (S3) the theorem is false").

**F2 ([1], Definition 1, brackets after (S3)).** "The last sentence of (S2) cannot be omitted" is not shown by the example, because the example violates (S3), small flux; and for surfaces with (P) it is not true (Lemma 0 of [B1]). New text:
> (If almost all orbits are injective, the last sentence of (S2) follows from the other properties: constructor_B1_v3.md, Lemma 0. The proof uses "small flux". Without "small flux" it does not follow, and Theorem 3 would be false: the example 4.1 in n054_B1_audit_hostile.md has all the other properties in (S1), (S2), (S3), satisfies (P), is connected and has no embedding.)

**F3 ([1], 3.9, after the proof of Lemma 8).** Lemma 8 speaks of the orbits of phi^n and psi^n through two *fixed* points. But k^n_s and h^n_t pass through phi^n_s x_0 and psi^n_t x_0, which move with n; "(S1) for M" and "(S3) for M, small flux" use Lemma 8 for them. The step is true; text to insert:
> *Moving base points.* Let Om be a space of finite measure, let f_n, f : Om -> M x M be measurable, f_n -> f in measure, and let the laws of the f_n have uniformly integrable densities with respect to mu x mu. Then for a subsequence N_n(f_n) = N(f) a.e. for all large n, and the parameters of the crossings converge. [N_n = N for all large n outside of a set of small measure (Egorov); N is continuous on the complement of a set of small measure (Lusin); f_n and f avoid these sets up to a small measure. The same for the numbers N^B_n, N^B of the crossings with parameters in the squares B of a countable family.] We use this for f_n = (psi^n_t x_0,phi^n_s x_0) in (S1) and f_n = (x',phi^n_s x_0) in (S3). In the first case the density at (x,y) is at most the number of the crossings of the orbit of y under phi^n and the orbit of x under psi^n, which converges in L^1 on sets of finite measure by Lemma 8; in the second case it is at most 2l. (Densities with respect to |F_n|^2dA; on the sets A_{j,n} these measures converge to |F|^2dA in L^1, as in Lemma 7.)

*Test* on the torus with the directions th+1/n (4000 random pairs, l = 2.3): the share of pairs with N_n != N is 0.71, 0.19, 0.023, 0.003 for n = 10, 10^2, 10^3, 10^4 with moving base points, and 0.66, 0.19, 0.021, 0.002 with fixed ones.

**F4 (small additions in [1]; none changes an argument).**
- Definition 4: "(for a drawing on the sphere: V-E+F = 1+number of components, F the number of the regions)".
- 3.9, "The version of the flows": the sets A_i(x), too, are chosen measurably in x (then O_1 is measurable, and null by Fubini). As cross-section one can take one typical point on each line v of 3.8. On the copies iota(b') = (iota b)', iota(b'') = (iota b)''.
- Same place, after "This changes the flows only on a null set": "(S2), first sentence, and the first part of (S3) stay true: remove from T and Sig the null sets of the t with psi_t x_0 in O_1 and of the s with phi_s x_0 in O_1."
- 3.9, "(S2) for M": the null set of t depends on I. Take countably many intervals I of length del, and del/2 in (S2).
- 3.14, "The graph": for the orbits through one point x_i the curves in S_n are the orbit of phi^n through x'_i and the orbit of psi^n through psi_t phi_a x'_i (not "through the x_i"), cut at the parameters that correspond to |s|, |t| <= l.
- Section 6: "constructor_B1_v2.md" -> "constructor_B1_v3.md".
- For the part B2: constructor_B2_v2.md still quotes constructor_1.md (md5 e88b7638...) for Definition 1, Lemma 1, 1.3, (1.6); it should be constructor_1_v2.md.
- For the paper: the example 4.1 is now quoted in a definition; its proof should stand in the paper, not only in an audit file.

## 4. The version of the flows in 3.9: what I checked

1. *It exists.* By (S2) without its last sentence a.e. point x has countably many sets A_i(x) of times, together of full measure, on which (s,t) -> psi_t phi_s x is injective and preserves the measure. With one typical point on each line these sets give a null set O_1, and for a.e. x the times with phi_s x not in O_1 are covered by countably many good sets. A larger null set does not disturb this; so one iota-invariant O_1 serves both roles.
2. *Two copies of O_1.* phi runs through O_1' and rests on O_1'', psi the other way round. Both are flows at every point, they agree with the old ones a.e. for every time, and iota reverses them. No orbit of phi and orbit of psi of typical points meet in O_1' or O_1''.
3. *Last sentence of (S2), both roles.* For a null set A of times the points with phi_s x not in O_1' come from null subsets of the good sets, so they give a null set; the others are in O_1', because psi rests there. Correct.
4. *(3.5) counts all crossings.* The times with phi_s x in O_1' give points only in O_1'. So for a.e. y exactly the crossings at good times are counted. This is (1.1), (1.2) of [B1].
5. *All conditions for this one version.* (S2), first sentence, and (S3), first part: with the two null sets removed from T, Sig (F4). (S1), "small flux": proved after the change, with F3. (P): 3.14 uses (3.5) through Lemma 8, so the same version. No circle: "small flux" uses the last sentence of (S2), which is proved before it, and Lemma 0 of [B1] is not used.
6. *Does the choice matter?* No: two versions that satisfy (S) and agree a.e. for every time have the same graphs G^l(x) for a.e. x (Part 1 of my report, Issue 3); so (P) and Theorem B1 do not depend on it.

## 5. The issues of my report (Parts 1 and 2)

| issue | place | result |
|---|---|---|
| Part 1, 1: exceptional crossings | [B1] Lemma 0; [1] (S2), 3.9 | repaired |
| 1, 2: false sentences on (S3) | [B1] Sections 0, 6 | repaired for the old definition; F1 for the new one |
| 1, 3: version of the flows | both texts | repaired |
| 1, 4 and Part 2, K1 (T1, T2, T3): quantifiers in (P) | [B1] (P), 1.3; [1] Definition 4 | repaired, my texts |
| 1, 5 (a) to (f) | [B1] | repaired |
| 2, C1 to C5 | [B1] | repaired, word for word |
| 2, T4: (P) for the surface of a solution | [1] 3.14 | repaired (F4 for one wording) |
| 2, T5: length n in 4.1 | [1] 4.1, first lines | repaired |
| 2, T6: numbers l in B2 | constructor_B2_v2.md | repaired |
| 2, 2.4: no closed orbits | [1] 3.13 | constructor A has his own proof; I did not check it (part R3). My proof in 2.4 is independent of it |

*[B1], (S3) in Lemma 0, (c) and (f):* checked again. Fubini in t, the choice of t, and B_t in (f) are correct; the exchange of T, Sig for Borel sets is harmless also for B^phi, B^psi.
*Last reading of [B1], Sections 1 to 5:* no new problem.

## 6. Not checked

In [1]: everything except Definitions 1, 3, 4, the Remarks after (S), Theorem 3 (statement), 3.8 to 3.10, 3.14 and the first lines of 4.1; in 3.9 I did not check "The indices n", "Near y_i" and "In S_n" again (parts R2, R3). 3.13 was only read. In [B1], Section 6, item 5 (combs) is a remark without proof.
