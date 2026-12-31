Curated by Paata Ivanisvili

# N054, Theorem 4 ("All atoms isolated: a criterion"): report of a reader

Read: neutral/problem.tex (md5 70c31a9de0c5e2b897b6a3ad718a1dbd, 30 December 2026, 20:45 PT); constructor_A_ends.md, constructor_A_ends2.md, constructor_B_ends.md (statements, remarks, status sections), blind_statements_A1, _A2, _B; the audits and reconstructions of 4(a); of the running checks of 4(b) to (f) what was saved at 20:55 PT (they call no statement of Theorem 4 wrong, except that one definition is missing, see 7; what they say on wordings is used in 7, 10, 13, 16, 19). Proofs were not checked. All quotations were compared with the tex file by a program.

**Verdict: OK AFTER FIXES.** The statements of Theorem 4 agree with the sources in hypotheses, quantifiers, signs and normalizations. One ERROR (1, a sentence on the checks, only as long as they are open), 18 INEXACT (2 to 19), 5 OPTIONAL (20 to 24). Nothing in 4(a) is wrong. Stronger than what is proved are 2, 10, 12, 13.

## Page 1

**1. ERROR as long as the checks are open. Status line.** Quote: `\emph{Checks:} every part of Theorems~1--4 has both, but for~3(b) and a part of~2(f) the blind readers knew the intermediate claims (level~2), and one step in~2(f) and one remark after~3 have no blind reconstruction. (4(b)--(f): checks not finished.)`
The first words say the opposite of the last ones. Replace by (3 characters shorter): `\emph{Checks:} every part of Theorems~1--3 and~4(a) has both (4(b)--(f): not finished), but for~3(b) and a part of~2(f) the blind readers knew the intermediate claims (level~2), one step in~2(f) and one remark after~3 have no blind reconstruction.`

**2. INEXACT. (iii), last sentence but one.** Quote: `This is a Borel condition, and for several atoms no much simpler one is possible.`
4(f) excludes two special forms (linear inequalities; a finite part of the systems), not every simpler criterion. Replace by (shorter): `This is a Borel condition; for several atoms some simpler forms are impossible.`

**3. INEXACT. (iii), one atom.** Quote: `and there is a balanced embedding if and only if $|p+p'|\le p-p'$`
The inequality decides only for the embeddings with this atom and the other end at oo. The same surface can have a balanced embedding of another kind (the other end as atom, or both). Replace by (shorter): `and one of them is balanced if and only if $|p+p'|\le p-p'$`

**4. INEXACT. (vi).** Quote: `Not known is a criterion for surfaces with ends of both kinds, isolated and not isolated, for example with one atom at which a density accumulates.`
If only the end at oo is not isolated, 4(a) ("isolated or not") decides for one atom, and 4(e) for combs. Replace by (7 characters shorter): `Not known is a criterion if a density accumulates at one of finitely many atoms, or at~$\infty$ if there are several atoms (combs excepted).`

(1 to 4 together were compiled on a private copy: no error, page 1 ends at the same place. (ii), (iv), (v), "Known cases" and "Why there is no Borel condition in general" are right.)

## Theorem 4, statement

**5. INEXACT. Notions that are not defined (before (a)).** The surface is a measure space with two flows. "Holomorphic", g', the Dirichlet integral and int_X on X and on the double cover are used in (a), (c) and in the idea of the proof, but not defined; the factor in int_X = (1/2) int_M matters in the last condition of (c). Quote: `In this theorem all surfaces are connected.`
Replace by: `In this theorem all surfaces are connected. Functions on $X=M/\iota$ and on its double cover are absolutely continuous along almost every orbit; as in Theorem~2(f), $g$ is \emph{holomorphic} if $\partial_\psi g=i\,\partial_\varphi g$, and then $g'=\partial_\varphi g$. The Dirichlet integral of $w$ is the integral of $|\partial_\varphi w|^2+|\partial_\psi w|^2$, and $\int_X=\frac12\int_M$.`

**6. INEXACT. (a), the double cover.** Quote: `Let $\hat X$ be the double cover of $X=M/\iota$ that is branched at the two ends;`
For a surface without an open piece this has no meaning yet. Replace by: `Let $\hat X$ be the double cover of $X=M/\iota$ that is branched at the two ends, that is, the set of the pairs $(x,t)$ with $x\in X$ and $t^2=Z(x)$ for one $Z\in\mathcal Z$, with the lifted flows; it does not depend on~$Z$;`

**7. INEXACT. (b), the balance point of an end at oo.** Quote: `and the numbers $c_j$ and the balance points $a_j$ in Theorem~2(d) are continuous on it.`
In the normalized embeddings one end is at oo; Theorem 2(d) defines a_j only for x_j in C. A running audit and a running reconstruction name the same gap (without the condition at this end the statement on nu(C) = 0 would be false for two ends). Replace by: `and the numbers $c_j$ and the balance points $a_j$ in Theorem~2(d) of the isolated ends are continuous on it. (At an isolated end at~$\infty$, where $1/Z=A\,(q+cq^2+\dots)$, the balance point is $-c/A$, the centre in the bracket of Theorem~2(d).)`

**8. INEXACT. (c), "open almost everywhere".** Quote: `Let $X$ be, up to a null set, an open and connected Riemann surface, for example because $\operatorname{supp}\nu$ has area~$0$ and a connected complement.`
Not defined; "open Riemann surface" usually means "not compact"; and the source needs that the field is meromorphic there. Replace by: `Let there be an embedding~$Z$ with the measure~$\nu$ and a connected open set~$O$ on the sphere such that $Z(x)\in O$ for almost every~$x$ and $(\mathcal C\nu)^2$ agrees almost everywhere on~$O$ with a meromorphic function that is not identically~$0$; so $X$ is, up to a null set, the Riemann surface~$O$. This is so, for example, if $\operatorname{supp}\nu$ has area~$0$ and a connected complement.`
Then also: `If the Riemann surface is not connected, the same is true for similar finite systems with poles in all its components.` by `If $O$ is not connected, and the function is not identically~$0$ on any component, the same is true for similar finite systems with poles in all components of~$O$ (the surface itself is connected).`

**9. INEXACT. (c), last condition: which pole, which constant, which case.** Quotes: `let $S,K$ be the functions $S_1,K_1$ for this end,` and `(The equations for $1/h$ are $h_jD_j=A_j^2$ at the other atoms and $h(x_0)=0$, if $x_0$ is to be sent to~$\infty$.)`
The space A above is normalized at x_0, here the pole is at another end; h_j is not defined; the additive constant of h matters; the case nu(C) = 0 is not named. Replace by: `let $S,K$ be the functions $S_1,K_1$ and $\mathcal A$ the space~$\mathcal A$ for this end in place of~$x_0$ (so $h=S+k$ has no constant term there),` and `(Let $h=h_j+A_jq_j+D_jq_j^2+\dots$ at the other ends. The equations for $1/h$ are $h_jD_j=A_j^2$ at the other atoms and, if $x_0$ is to be sent to~$\infty$, $h(x_0)=0$; without the last equation the condition is the one for $\nu(\C)=0$. The number of the terms of~$k$ is not bounded in advance.)`

**10. INEXACT, stronger than what is proved. (d), last sentence.** Quote: `In this sense the assumption is the exact border line.`
Between "all ends isolated" and "all connected surfaces" the sheet itself has an open class. A running audit calls the same sentence of the source too strong. Replace by: `For surfaces with only finitely many ends that are not isolated the question is open.`

**11. INEXACT, a hypothesis fails. (e), the double.** Quote: `Its ends are the atoms and one end $x_0$ at $u=\infty$, and the embeddings of~$c$ are its embeddings with $x_0$ at~$\infty$. So (a)--(d) hold for combs.`
The double is no surface in the sense of Theorem 2: condition (P) asks for injective orbits, and its level lines are closed (constructor_A_ends2.md, after Lemma 14 and 12.2). Replace by: `It has all properties in Theorem~2 except~(P), because its level lines are closed orbits; the consequences of~(P) that are used in (a)--(c) are true for it. Its ends are the atoms and one end $x_0$ at $u=\infty$, and the embeddings of~$c$ are its embeddings with $x_0$ at~$\infty$. So (a)--(c) hold for combs, and (d) as it is stated there.`

**12. INEXACT, stronger than the source. (e), support not compact.** Quote: `The support need not be compact (then (c) has to be changed a little at the end~$x_0$).`
If J is not bounded, x_0 is not isolated, and the systems (G_N) with the pole at x_0 do not exist (constructor_B_ends.md, Section 9: not proved). Only the last condition in (c) is adapted (constructor_A_ends2.md, 12.4). Replace by: `The support need not be compact. Then $x_0$ is not isolated; (a) and~(b) hold as they are, the systems $(\mathrm G_N)$ are not defined, and in the last condition of~(c) the equation $h(x_0)=0$ is replaced by bounds for the means of $\min(1,|h|^2)$ near~$x_0$.`

**13. INEXACT, stronger than the source. (f), first two items.** Quote: `so no criterion of the form ``$\operatorname{Re}\sum\lambda_jc_j\le H(\lambda)$ for all $\lambda$'' is possible.`
In Theorem 4 c_j is a number of an embedding, not of the surface; and if H may depend on the flat surface, the sentence is false (H = 0 or -1). Replace by: `so there is no criterion of the form ``$\operatorname{Re}\sum\lambda_jc_j^*\le H(\lambda)$ for all $\lambda$'' for the constant terms $c_j^*$ of $\mathcal C\nu\,dz/m_j$ at the atoms, in fixed coordinates, with a function~$H$ that depends only on the Riemann surface and its ends.`
Quote: `no finite part of the systems $(\mathrm G_N)$ is enough. More exactly, for the disc in the example below and for fixed $N$`
Proposition F5 (b) is on the coordinates z and z-r, not on the natural coordinates in (c); for these the running audit has written a supplement to Lemma 8, which has no second reader yet. Replace by: `no finite part of the systems $(\mathrm G_N)$ is enough. More exactly, for the disc in the example below, with the coordinates $z$ and $z-r$ at the ends in place of the natural ones, and for fixed $N$`

**14. INEXACT. Example.** Quote: `So there is a solution with this surface and this branch if and only if $c^*$ lies in this disc,`
There can be other solutions with this surface (x_1 at oo, or both ends as atoms). Replace by: `So there is a solution with this surface and this branch and with $x_2$ at~$\infty$ if and only if $c^*$ lies in this disc,`

## After the statement, and other places

**15. INEXACT. "What it says", first item.** Quote: `Between these two classes are the surfaces with ends of both kinds, for example with one atom at which a density accumulates. For them neither theorem gives an answer.`
See 4. Replace by: `Between these two classes are the surfaces with ends of both kinds. If only the end at~$\infty$ is not isolated, (a) decides for one atom, (b) reduces the question to finite sets of atoms, and for combs (e) decides it. If a density accumulates at an atom, neither theorem gives an answer.`

**16. INEXACT. "What it says", third item, and two sentences in "What is open".** Quote: `\emph{For two ends} the criterion is one inequality between two numbers. \emph{For more ends} it is a sequence of finite systems, and (f) says why it is not shorter.`
For two atoms and nu(C) = 0 it is c(Z)c_2 = kappa for some Z. For surfaces that are not open almost everywhere the number of the unknowns is not bounded, and the tests contain integrals. Replace by: `\emph{For two ends, one of them at~$\infty$,} the criterion is one inequality between two numbers. \emph{For two atoms and $\nu(\C)=0$, and for more ends,} it is a sequence of finite systems if the surface is open almost everywhere, and otherwise a sequence of tests with integrals and with any number of unknowns; (f) says why it is not shorter.`
In "Several isolated atoms": `Theorem~4(c) decides by a sequence of finite systems.` by `Theorem~4(c) decides by a sequence of finite systems, or, if the surface is not open almost everywhere, of tests with integrals.` In "Combs with atoms": `for several atoms by a sequence of finite systems.` by `for several atoms by a sequence of tests as in Theorem~4(c).`

**17. INEXACT. "What is not decided".** Quote: `finitely many ends that are not all isolated, because a density accumulates at an atom or at~$\infty$.` Replace by: `finitely many ends, if a density accumulates at an atom, or at~$\infty$ and there are several atoms (for one isolated atom see Theorem~4(a), for combs Theorem~4(e)).`

**18. INEXACT. "What is open", first item.** Quote: `finitely many ends that are not all isolated. The first case is one atom` Replace by: `finitely many ends that are not all isolated, except for one isolated atom and an end at~$\infty$ that is not isolated, Theorem~4(a), and for combs whose atoms are isolated, Theorem~4(e). The first case is one atom`

**19. INEXACT. Two credits, and the first lines of Theorem 3.**
(a) Quote: `For the span $p-p'$ of a plane domain compare Schiffer \cite{Sch43}.` p-p' is the span of the double cover, not of the domain; and the disc in the example is not new: the running audit of Section 5 found it as a theorem of Golusin of 1943. I compared: with F(zeta) = f(1/zeta), zeta = 1/r, the segment gives exactly the disc for zeta F''/F' that the auditor quotes (r = 0.2, 0.45, 0.8, 12 digits). Replace by: `The number $p-p'$ is, up to a constant factor, the span of the double cover; for the span of a plane domain see Schiffer \cite{Sch43}. The disc in the example is a theorem of Golusin (Mat.\ Sb.\ \textbf{12(54)} (1943), 48--55; not looked up), for the class~$\Sigma$; Hedenmalm and Abuzyarova (J.\ Anal.\ Math.\ \textbf{99} (2006), 177--198) prove it with an area estimate on the double cover.` (The two papers are named after the auditor; I have not seen them.) The rest of the paragraph agrees with the reports.
(b) The only sentence left that says too much for isolated atoms (question 5). Quote: `The answer is no for every Borel condition, for complex and for positive measures.` Replace by: `In general the answer is no for every Borel condition, for complex and for positive measures; if all ends are isolated, it is yes, Theorem~4.`

## OPTIONAL

**20.** (a), after the definition of P and Q: `If $q$ is multiplied by a constant, $|p+p'|$ and $p-p'$ are multiplied by the same positive number; so the criterion does not depend on the choice of~$q$.` (q is unique up to a complex factor only.)
**21.** "Is every item of the list realized?": `Whether there is a balanced embedding is decided by a criterion if all ends are isolated, Theorem~4;` by `Whether there is a balanced embedding is decided by a criterion if the surface is connected and all ends are isolated, Theorem~4;`
**22.** Theorem 2(d): after `also not after a M\"obius map.` add `(Whether some embedding is balanced is the question of Theorems~3 and~4.)`
**23.** (c) is hard to read in one piece. A specialist would like the simplest case first: after `\tag{G}` and the display add `For $J(t)=t$ this is $\|t-S_1\|\le\|K_1\|$.`
**24.** Letters with two meanings: J is the polynomial in (c) and the function of the comb in (e); P, Q are odd functions here and embeddings in Theorem 1(f). In (e) after `for almost all $v\in A_j$, $w\notin A_j$.` add `(Here $J$ is the function of the comb, not the polynomial in~(c); and $P$, $Q$ in~(a) are not the embeddings in Theorem~1(f).)`

## The questions

**1.** Hypotheses, quantifiers, signs: (a) = E1, E2, Proposition 11 (a) with the missing hypothesis (it is in the definition of "isolated"); C(nu)(x_j) = -m_jc_j/A_j, centre -(p+p'), radius p-p', c_1c_2 = kappa: right. (b) = E3 (b1), (b2). (c) = Lemma 1, F3, F2 (a), (b), (G_N), E4': right after 8 and 9. (d) = E5, E6 (Borel): right after 10. (e) = E6, Lemmas 14 to 16: right after 11, 12. (f) = F4, F5 (b), F6: right after 13. Which end is where: x_1 at 0 and x_2 at oo in (a); pole of t at x_0 in the first part of (c), pole of h at an atom in the last one (9). *Not defined on the sheet:* 5 to 9. *Where a specialist would stumble:* 6, 8, 11, and the length of (c) (23).
**2.** T(z) = (r-z)/(1-rz) exchanges 0 and r, T'(0) = -(1-r^2), T''(0)/(2T'(0)) = r. If f(0) = oo and v = f''(r)/(2f'(r)), then g = f o T has g(r) = oo and g''(0)/(2g'(0)) = r-(1-r^2)v. F5 (a): the ends v = -1/(r(1-r^2)) and v = (3-4E/K)/(r(1-r^2)) give r+1/r and r-(3-4E/K)/r: the segment on the sheet. r = 0.45, modulus r: K = 1.660886, E = 1.487968, [1.746783, 2.672222]: right. (For f = z+1/z also computed directly.)
**3.** After 15, 16, 19 true. The idea of the proof is that of the sources; the identity with 2 pi is right (recomputed for the pole). "Not treated" is complete.
**4.** After 1 to 4 and 16 to 18 true; Theorem 3 ("If all ends are isolated, there is a criterion ..."), "What is still not known after Theorem 1" and page 2, (4), are right as they are. No other contradiction found.
**5.** Only the sentence in 19 (b).

**Verdict: OK AFTER FIXES.**

## Second look

Read: neutral/problem.tex, md5 333dbacef29cc4cb0dd035d032967734 (30 December 2026, 20:57 PT), only the places where the text differs from the replacements above. Proofs not checked. Every quotation occurs exactly once in the file (program).

**Result: OK AFTER FIXES. No ERROR; 4 INEXACT (S1 to S4), 3 OPTIONAL (S5 to S7).** S1 is a mistake in my own replacement 3.

**S1. INEXACT. Page 1, (iii).** Quote: `fill a closed disc. Its centre and its radius come from two linear extremal problems on the double cover of the surface that is branched at the two ends, and one of them is balanced if and only if $|p+p'|\le p-p'$ for two numbers $p,p'$ of the surface.`
"One of them" now refers to the two ends or the two problems, not to the embeddings. Replace by (7 characters shorter; compiled on a private copy: no error, page 1 ends at the same place): `fill a closed disc. One of these embeddings is balanced if and only if $0$ lies in it, that is, $|p+p'|\le p-p'$ for two numbers $p,p'$. They come from linear extremal problems on the double cover of the surface that is branched at the two ends.`

**S2. INEXACT. "Functions on the surface".** Quote: `For a real function $w$ it is $\int_X(|\partial_\varphi w|^2+|\partial_\psi w|^2)$.`
In (a) and (c) the real functions w must be absolutely continuous along almost every orbit, too; without this a function with jumps would have a finite Dirichlet integral, and the orthogonality in (a) would be false. Replace by: `For a real function $w$ that is absolutely continuous along almost every orbit it is $\int_X(|\partial_\varphi w|^2+|\partial_\psi w|^2)$; only such functions are meant below.`

**S3. INEXACT. 4(f), first lines.** Quotes: `Let $X$ be a Riemann surface with an end $x_0$ that is sent to~$\infty$ and with further ends $x_1,\dots,x_m$,` and `An injective function $f$ on~$X$ with $f(x_0)=\infty$ is balanced at all $x_j$ if and only if`
The embeddings are all injective meromorphic functions on X only if almost all orbits run in X. For a surface that is open almost everywhere in the sense of (c) an embedding must also be continuous along the orbits that cross the complement of O (constructor_B_ends.md, 4.1): for a folded square O can be a disc, and there is only one embedding. Replace by: `Let $X$ be a Riemann surface in which almost every orbit runs (as in the example below), with an end $x_0$ that is sent to~$\infty$ and with further ends $x_1,\dots,x_m$,` and `The embeddings are then the injective meromorphic functions $f$ on~$X$. If $f(x_0)=\infty$, $f$ is balanced at all $x_j$ if and only if`

**S4. INEXACT. "What is open", "Several isolated atoms": it still refers to the old 4(f).** Quote: `in the case that $0$ is an inner point of both discs in Theorem~4(f). For two atoms and~$\infty$ we also do not know whether the set of the vectors $(c_1,c_2)$ is always convex; for three it is not.` Replace by: `in the case that $0$ is an inner point of both discs that Theorem~4(a) gives for the two atoms. For two atoms and~$\infty$ we also do not know whether the set~$V$ in Theorem~4(f) is always convex; for three it is in general not.`

**S5. OPTIONAL. 4(c).** `with poles in all components of~$O$ (the surface itself is connected).` by `with poles at finitely many points, which in the end reach every component of~$O$ (the surface itself is connected).` (O can have infinitely many components; each system is finite.)
**S6. OPTIONAL. 4(e).** `The support need not be compact. Then $x_0$ is not isolated;` by `The support need not be compact. If it is not, $x_0$ is not isolated;`
**S7. OPTIONAL. Example.** `is an injective function $f$ on the disc with $f(r)=\infty$;` by `is an injective meromorphic function $f$ on the disc with $f(r)=\infty$;`

**The places one by one.**
* *4(a), q times a constant:* right. For lam q let a+ib = lam^{-1/2}; the new functions are aP+ibQ and aQ+ibP. So p+p' becomes (p+p')/lam and p-p' becomes (p-p')/|lam|.
* *4(b), last sentence: yes, it is equivalent to Theorem E3 (b2).* Let W = L o Z, Z in the normalized class, L a Moebius map, a = L^{-1}(oo). If x_j is an isolated end with Z(x_j) in C, the second coefficient of L o Z at x_j is 0 if and only if a = z_j-A_j/c_j = a_j(Z) (a = oo if c_j = 0); at x_0 with 1/Z = A_0(q_0+c_0q_0^2+...) if and only if a = -c_0/A_0. So "no end of I lies at oo and c_j = 0 on I" for W says: a_j(Z) = a for all j in I. Conversely, if the points a_j(Z), j in I, agree, their common value a is no end point of I, because a_j(Z) is never Z(x_j); so L with L(a) = oo gives such a W. The new sentence contains the condition at the end x_0 without a separate definition; it is better than my replacement 7.
* *4(c), O:* agrees with 0.4 and Theorem F2 (a), (b) of constructor_B_ends.md. The addition "so X is, up to a null set, the Riemann surface O" is right (Z is injective and the field is not 0 almost everywhere on O).
* *4(c), last condition:* agrees with Theorem E4': pole at an atom x_1, bound ||K||, (B1) with h(x_0) = 0, (B2) without it; for nu(C) = 0 x_0 is one of the "other atoms". At x_1 h = 1/q_1+0+O(q_1), so 1/h = q_1+0 q_1^2+...: right.
* *4(d):* both sentences are true. If 3(a) or (b) could be proved with isolated ends only, a complete analytic set would be the preimage of a Borel set. For the question in (d), any balanced embedding, one end that is not isolated is already open, also with two ends; no conflict with 4(a), where x_2 is at oo.
* *4(e):* right (see S6). *4(f):* right after S3. c_j^* has the right sign: q_j = z_j+c_j^*z_j^2+..., so the second coefficient in q_j is f''/2-c_j^*f'. H depends on the right things. Proposition F5 (b) has the pole at 0 and the atom at r, the example has them exchanged; by z -> (r-z)/(1-rz) all data change by rational functions of r and V by v -> r-(1-r^2)v, so the sentence is true for the example, too.
* *"What it says", first and third item; first lines of Theorem 3; page 1 (vi); "What is not decided"; "What is open", first item and "Combs with atoms":* right, no contradiction.
* *Credits:* right, as far as I can compare: the segment in the example gives exactly Golusin's disc in the form quoted by the auditor (12 digits, see 19).
