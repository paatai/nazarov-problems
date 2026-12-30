Curated by Paata Ivanisvili

# Paper audit 2: paper/abn-short-intervals (N131)

**Verdict: ACCEPT WITH FIXES.** Fatal: 0, major: 0, minor: 8 (N1, N2, N3, N4, N5, N6, N9, N12), cosmetic: 4 (N7, N8, N10, N11). Sheet: 2 minor (S1, S2), 2 cosmetic (S3, S4). All theorems are true and completely proved; the minor points concern the wording of the claims in the abstract and introduction, two degenerate cases (u_E for touching components, Lemma 2.1(a) for two null sets) and credits. Finished 02:10 PT, December 30, 2026.

main.tex read: md5 7e258a00d847257efed752cfeba6f0ad, main.pdf md5 b68bde8b40e38c32c0ccabcdbfc98c18, commit 5e85821a6. Started 01:48 PT, December 30, 2026.
I did not open the report of the other auditor.

## 1. Table of all statements

Every statement was derived again. "VALID" means: true as printed, with a complete proof.

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1 | VALID | proof in Section 3: eps' = eps/10, 2eps'+eps'^2+pi(1+eps')^2 <= pi+8.7 eps'; Sigma must be measurable (N7) |
| Theorem 1.2 | VALID | all constants recomputed, see Section 3 below; the proof even gives eps/2 |
| Theorem 1.3 (a), (b), (c) | VALID | |
| Theorem 1.4 | VALID | also tested numerically (4.3) |
| Theorem 1.5 (a), (b) | VALID WITH FIX | u_E does not exist if two components of E have a common end point (N4) |
| Question 1.6 | - | a question; see Section 4 |
| Corollary 1.7 | VALID | |
| Lemma 2.1 (a) | FALSE for \|E\| = \|Sigma\| = 0, else VALID | N5; not used in that case |
| Lemma 2.1 (b), (c), (d) | VALID | |
| (2.1), (2.2), (2.3) | VALID | (2.2): [TI], Corollary 1.3 has even the factor (1+T)^{1/2} |
| Lemma 2.2 | VALID | |
| Corollary 3.1 | VALID | |
| Italic remark after the proof of Theorem 1.1 | VALID | b(Sigma_0) <= \|Sigma_0\| is used twice |
| Lemma 4.1, Lemma 4.2 | VALID | |
| Remark 4.3 | VALID | the four residue cases recomputed; equality for tau = 0 |
| (5.1), (5.2), Lemma 5.1 | VALID | with N4 |
| Corollary 5.2 | VALID | C depends on Sigma only through \|Sigma\| in Theorem 1.5(b): checked in both cases |
| (6.1), Lemma 6.1, Lemma 6.2 | VALID | |
| Proposition 6.3 | VALID | order of the parameters checked: eps, h, s, rho_2, sigma, then k |

## 2. Issues and necessary changes (number, class, place, old text, new text)

No fatal and no major issue. Every "old text" occurs exactly once in main.tex (checked by a program); line numbers are those of main.tex with the md5 above. I had no TeX installation, so the new texts are not compiled.

**N1 (minor).** abstract, line 40. For one pair the bound holds trivially with C_eps = C(E,Sigma); it is a statement on classes of pairs. And how short the short intervals must be depends on eps (Theorem 1.1: rho = rho(q,eps)); the printed sentence claims the bound "for every eps" for one class.

Old:
```latex
We study for which pairs $C(E,\Sigma)\le C_\eps e^{(\pi+\eps)\abs E\abs\Sigma}$ holds for every $\eps>0$; the number $\pi$ is the exponent of two intervals. We prove such a bound for every set $E$ of finite measure if $\Sigma$ consists of one interval, or of two intervals of equal length, and of boundedly many short intervals at arbitrary positions.
```
New:
```latex
We study for which classes of pairs there is, for every $\eps>0$, a constant $C_\eps$ with $C(E,\Sigma)\le C_\eps e^{(\pi+\eps)\abs E\abs\Sigma}$ for all pairs of the class; the number $\pi$ is the exponent of two intervals. For every $\eps>0$ we prove this bound for all sets $E$ of finite measure if $\Sigma$ consists of one interval, or of two intervals of equal length, and of boundedly many intervals at arbitrary positions that are short enough, depending on $\eps$ and on their number.
```

**N2 (minor).** Section 1.1, after (1.1), line 52. The source does not ask an open question; it states a conjectured inequality with the exponent pi/2, which is false for two intervals (sheet N131, verbatim statement; [Iv]). A reader must learn this here, because the whole paper is about pi.

Old:
```latex
and he asked for the best exponent. Let $\kappa^*$
```
New:
```latex
and he mentioned the conjectured inequality $C(E,\Sigma)\le C_\eps e^{(\frac\pi2+\eps)\abs E\abs\Sigma}$ for every $\eps>0$ \cite[\S2.2]{N93}. This is false already for two intervals, whose exponent is $\pi$ (see \cite{Iv}). So the question is whether two intervals are the worst case. Let $\kappa^*$
```

**N3 (minor).** Section 1.1, last sentence, line 52. For a fixed ratio rho of the lengths Theorem 1.1 gives pi+eps(rho) with eps(rho) > 0, not pi.

Old:
```latex
We enlarge the class of sets for which the exponent is $\pi$, and we reduce
```
New:
```latex
We enlarge the class of sets for which the exponent $\pi+\eps$ is known, and we reduce
```

**N4a (minor).** Section 1.2, before Theorem 1.5, line 106. If two components of E have a common end point p, e.g. E = (0,1) u (1,2), then with "interior" p is an isolated boundary point of D_E, and no positive harmonic function in D_E tends to 0 at p: near p it would be c log(1/|z-p|) + harmonic with c >= 0; for c = 0 it extends harmonically with the minimum 0 at p. So the function u_E of the text does not exist. Section 5 tacitly changes E.

Old:
```latex
For a finite union $E$ of intervals let $E^\circ$ be its interior and $D_E=\C\setminus(\R\setminus E^\circ)$.
```
New:
```latex
For a finite union $E$ of intervals let $E^\circ$ be the interior of the closure of $E$; so components with a common end point are united, and $E^\circ$ differs from $E$ only by a finite set. Let $D_E=\C\setminus(\R\setminus E^\circ)$.
```

**N4b (minor).** Section 5, first lines, line 373. Adapted to N4a.

Old:
```latex
We may assume that two components of $E$ have no common end point, since $E^\circ$ changes only by a finite set if they are united; the closures of the components are then disjoint, and $\R\setminus E^\circ$
```
New:
```latex
By the definition of $E^\circ$ the closures of its components are disjoint, and $\R\setminus E^\circ$
```

**N4c (minor).** Lemma 5.1(b), line 388. Adapted to N4a (a gap that is one point does not count).

Old:
```latex
Let $h_0>0$ be such that all gaps of $E$ are longer than $2h_0$, and let
```
New:
```latex
Let $h_0>0$ be such that all gaps of $E^\circ$ are longer than $2h_0$, and let
```

**N5a (minor).** Lemma 2.1(a), line 157. For |E| = |Sigma| = 0 we have C(E,Sigma) = 1/2 and delta = 1, so 1/C <= delta is false. (If only one set is a null set, then C = delta = 1.)

Old:
```latex
\item[(a)] $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.
```
New:
```latex
\item[(a)] If $\abs E+\abs\Sigma>0$, then $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.
```

**N5b (cosmetic).** proof of Lemma 2.1(a), line 165. The formula is used also if one of the projections is 0.

Old:
```latex
For orthogonal projections $P,Q\ne0$ one has $\norm{P+Q}=1+\norm{PQ}$.
```
New:
```latex
For orthogonal projections $P,Q$ that are not both $0$ one has $\norm{P+Q}=1+\norm{PQ}$.
```

**N5c (cosmetic).** Section 1.2, after (1.2), line 71. As N5a.

Old:
```latex
By Lemma~\ref{l:delta} below, $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$.
```
New:
```latex
By Lemma~\ref{l:delta} below, $1/C(E,\Sigma)\le\delta(E,\Sigma)\le2/C(E,\Sigma)$, unless both sets have measure zero.
```

**N6 (minor).** Section 1.5, first paragraph, line 140. False in general: E is replaced by E+[-qnh,0], and for a set with many components the measure of the added part is not O(qnh). This is the reason for the hypothesis |E^sharp| <= 2|E| and for Lemma 2.2.

Old:
```latex
it enlarges $E$ only by a set of measure $O(qnh)$, and it changes the norm of $f$ outside $E$ by a factor $e^{O(n)}$.
```
New:
```latex
it replaces $E$ by the slightly larger set $E+[-qnh,0]$, and outside this set the norm of the new function is at most $2^{qn}$ times the norm of $f$ outside $E$.
```

**N7 (cosmetic).** Theorem 1.1, line 58. Measurability is missing.

Old:
```latex
Let $\Sigma\subset\Sigma_0\cup R_1\cup\dots\cup R_q$. Then,
```
New:
```latex
Let $\Sigma$ be a measurable subset of $\Sigma_0\cup R_1\cup\dots\cup R_q$. Then,
```

**N8 (cosmetic).** Section 1.3, line 130. The constants in Section 6 come from a compactness argument by contradiction; nothing is known about their growth.

Old:
```latex
the constants in Section~\ref{s:tools} (Tur\'an's lemma) and in Section~\ref{s:shape} (compactness) grow with $N$.
```
New:
```latex
the constants in Section~\ref{s:tools} (Tur\'an's lemma) grow with $N$, and those in Section~\ref{s:shape} come from a compactness argument, which gives no information on their size.
```

**N9 (minor).** Section 1.2, after Question 1.6, line 123. (1.4) has an unspecified constant and an error e^{eps t}, so a finite test cannot violate it. Say what was computed (output of the program).

Old:
```latex
We tested \eqref{pw} numerically for random pairs of sets with at most three components and with $t\abs E\abs\Sigma\le8$. There was no sign of a violation; this is evidence,
```
New:
```latex
For random pairs of sets with at most three components and $t\abs E\abs\Sigma\in\{4,6,8\}$ we computed the largest value of $\frac1{2\pi}\log\bigl(\abs{f(x)}^2/\int_{\R\setminus E}\abs f^2\bigr)-t\abs\Sigma u_E(x)$ over $f\in\PW_{t\Sigma}$ and sample points $x\in E$. It was always less than $0.9$. This is evidence,
```

**N10a (cosmetic).** Section 5, after (5.2), line 383. u_J is unbounded in C; the maximum over J is meant.

Old:
```latex
so $\max u_J=l/2$.
```
New:
```latex
so $\max_Ju_J=l/2$.
```

**N10b (cosmetic).** proof of Lemma 5.1(a), line 392. As before.

Old:
```latex
the right side is at most $\max u_J=l/2$.
```
New:
```latex
the right side is at most $\max_Ju_J=l/2$, because $B$ maps $E^\circ$ into $J$.
```

**N11 (cosmetic).** Lemma 6.1, line 441. Sigma must be measurable, and Sigma+[0,eps|Sigma|] may have infinite measure, where delta is not defined by (1.2). The convention stands only inside the proof.

Old:
```latex
Let $E$ be a union of at most $M$ intervals and let $0<\abs\Sigma<\infty$. Then there is
```
New:
```latex
Let $E$ be a union of at most $M$ intervals and let $\Sigma$ be a measurable set with $0<\abs\Sigma<\infty$. (For a set $\Sigma$ of infinite measure let $\delta(E,\Sigma)$ be the infimum in \eqref{delta}.) Then there is
```

**N12 (minor (credit)).** Section 1.4, "Boole's maps", line 137. Rochberg 1973 and Courtney-Muhly-Schmidt 2012 are quoted correctly (I read both). Rochberg has the decomposition f = sum v_i (f_i o F) with an orthonormal basis F^k v_i of H^2 (Theorem 1 and its proof, formula (6)); the isometries are only implicit there. The adjoint of such a composition operator (the transfer operator), the main tool here, was studied for finite Blaschke products by McDonald (according to [CMS, Introduction]), and for the half-plane the isometry is known without the detour over the disc.

Old:
```latex
For finite Blaschke products this isometry is a member of a finite family of isometries with orthogonal ranges (Rochberg \cite{Roc}, Courtney, Muhly and Schmidt \cite[Theorem~3.3]{CMS}); see Remark~\ref{r:family}.
```
New:
```latex
For finite Blaschke products this isometry is a member of a finite family of isometries with orthogonal ranges (implicitly in Rochberg \cite[Theorem~1 and its proof]{Roc}; Courtney, Muhly and Schmidt \cite[Theorem~3.3]{CMS}); see Remark~\ref{r:family}. The adjoint of the composition with a finite Blaschke product, the analogue of the operator $\mathcal L$ in Section~\ref{s:boole}, was studied by McDonald \cite{McD}. For composition operators on the Hardy space of a half-plane see \cite{BeTi} and the references there.
```

For N12 add to the bibliography:
```latex
\bibitem{BeTi} H.~Bercovici, D.~Timotin, \emph{A note on composition operators in a half-plane}, Arch.\ Math.\ (Basel) \textbf{99} (2012), no.~6, 567--576, doi:10.1007/s00013-012-0450-7, arXiv:1205.1489.
\bibitem{McD} J.~N.~McDonald, \emph{Adjoints of a class of composition operators}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{131} (2003), no.~2, 601--606, doi:10.1090/S0002-9939-02-06590-5.
```

## 3. Own derivations of the main steps

**3.1 Theorem 1.2 (Section 3 of the paper).** |E| = 1, T = |Sigma'| > T_0. *Order of the constants:* c_0, C_0 (absolute); eta(q,eps,theta); K; rho; T_0; then T, n, h_0, h.
(3.1): q eta/theta = eps/(24 C_0 q) <= 1/(24q), so q rho <= 1/(24 pi) and |Sigma| <= 2T. Step 2: h_0 T = theta T/(qn) <= theta/(q eta), so on R_j |m_h| <= 2^{(q-1)n}(2 pi h_0 rho T/2)^n <= e^{-Kn/eta} <= e^{-KT}. Step 3: C_0|Z| <= 2C_0q^2n/theta <= (4C_0q^2/theta) eta T = eps T/6, and 4qn <= 8q eta T = eps theta T/(3C_0q) <= eps T/3; sum <= eps T/2. If mu is small, delta^{1/2} >= ||f_Z||_{L^2(R minus E)}-mu >= (0.968-0.25)(c_0e^{-C_0|Z|})^{1/2}. Step 4: the integral of the negative part of log|2 sin pi s| over a period is at most 2 int_0^{1/6} log(1/6s) ds = 1/3; at most |V|+1 <= 3|V| periods; mean >= -1 for each j, so >= -2qn for log|m_h|^2. Jensen: ||G||^2 >= mu^2e^{-2qn}. Step 5: 2KT = 2C_0T+2T >= 2C_0T+Lambda+log(128/c_0^2). In (3.9) the last term is (c_0^2/64)e^{-Lambda-2C_0T}, half of the lower bound (c_0^2/32)e^{-Lambda-2C_0T} of the left side. Result: delta >= (c_0/128) e^{-Lambda-qn log 4} delta(E^sharp,Sigma'), and Lambda+qn log 4 <= C_0|Z|+3.39qn <= eps T/2. No constant contains a position. E^sharp is measurable, being a union of intervals of positive length.

**3.2 Theorem 1.1.** The factor from Lemma 2.2 has b <= B_0. |R_j| <= rho b <= rho|Sigma_0|. |E_*^sharp| <= (1+Q theta)|E_*| = (1+eps')|E_*| <= 2|E_*|. Exponent: pi+eps'(2+2pi)+eps'^2(1+pi) <= pi+8.7eps'. The choice Q first, then theta = eps'/Q, then rho is possible because Q does not depend on rho (the R_j have length at most b).

**3.3 Lemma 2.2.** Remainder: int_I|g-p|^2 <= c^{2n}/(2n(2n-1)((n-1)!)^2) int_I|g^{(n)}|^2, at most half of the printed bound. 2 pi e/L = exp(-(C_0m+eps)/(2 lambda)), n >= lambda b gives (2.5); 2mnL_0 <= eps b+2mL_0. The number of the cells in E_* is at most (4/3)/c, and c depends only on m, eps.

**3.4 Section 4.** r_i > 0 (m-i negative factors in both products), sum r_i = l, B = l+l/(R-1). (4.3): PVP = VP for P onto H_tau, so PL = PLP. In Remark 4.3 the residue of e_k e_j/(B-y) at p_k is -1 for k = j >= 1, the residue at infinity is -1 for k = j = 0, and both vanish otherwise; e_k(u o B) stays in H_tau because 1/(B-conj zeta) vanishes at p_k. For tau = 0 the stronger inequality is an equality (the V_k also preserve the orthogonal complement).

**3.5 Section 5.** Check of (5.1): for E = (-1,1), z = 0: (1/pi) int g_E(0,s) ds = (2/pi) int_0^{pi/2} -log tan(t/2) cos t dt = 1 = u_E(0). Theorem 1.5(b), Case 1: h depends on E, |Sigma|, eps only (Lemma 5.1(b)), C = 2/(pi h). Case 2: Theorem 1.4 is used for the pair (-t Sigma, J), |J| = t|Sigma|; the constant is that of Case 1.

**3.6 Section 6.** Lemma 6.1: M+1 radii, at most M values of the number of clusters, D_{i+1} >= D_i because (4/pi)(1+MD)^2 >= D. |s| <= pi/(8 Lambda), k s^2/5 <= (pi^2/80) eps T < eps T/8; pi alpha K = exp(2 alpha C_0/eps), k >= eps T/(2 alpha), so |phi| <= e^{-C_0T} for |x| >= K. 1-u/6-e^{-u/5} is concave in u and >= 0 at u = 0 and u = 1. Lemma 6.2: gaps > 4h, so I' lies outside E^{(h)}; (e pi h/nu)^{nu T}T^{1/2} <= e^{-AT}. Proposition 6.3: factors s (first removal), 2s (second), 4s+4s (two localizations): 11s <= eps/2; (6.3) costs eps/2. The measures 1+2Ms, 1+6Ns are at most 2. rho_2 depends on s, M, N only, sigma is chosen after rho_2, k last. The limits E_*, Sigma_* have positive gaps, because components whose limits touch are united; Lemma 6.2 needs this.

## 4. The program

`code/pw_test.py` has the md5 in STATUS.md and reproduces `pw_test_output.txt` exactly (9 s). I read it line by line: A(xi,eta), v_x and the formula K(x) = <v_x,(1-A)^{-1}v_x> are right; u_E is computed from u_E' = -P/sqrt|...| with the M conditions int_{E_j} = 0, with the right signs. Double precision is sufficient for |E||Sigma| <= 8. The line `F = np.fft.rfft(...)` is not used. The text of the paper should say what was computed (N9).

*Own numerical attacks (no refutation found).* (i) Lemma 4.1: 400 random unions of at most 5 intervals, no violation. (ii) (4.3) and the stronger sum in Remark 4.3: random unions, random functions, tau in {0, 0.2, 0.7, 1.5, 3}: no violation, total energies equal to 6 digits, equality at tau = 0. (My first run seemed to violate both; the cause was a quadrature that did not resolve the high frequencies and the cut-off of the frequency range.) (iii) Question 1.6 with 96 digits: 7 fixed pairs of shapes with |E||Sigma| = 4, 8, 12, 16, 20, and 140 random pairs with |E||Sigma| = 7 and 14. The quantity in N9 stays below 0.9. For the four random pairs with the largest increase it is 0.60, 0.82, 0.85, 0.84, 0.85; 0.50, 0.70, 0.77, 0.84, 0.88; 0.45, 0.66, 0.67, 0.70, 0.71; 0.57, 0.77, 0.79, 0.82, 0.80 at |E||Sigma| = 7, 14, 21, 28, 35; for one interval each 0.54, 0.67, 0.71, 0.72, 0.72. So for fixed shapes the quantity seems to be bounded. This is evidence for Question 1.6, not a proof.

## 5. Quotations and credits

| Source | Opened | Result |
|---|---|---|
| Rochberg 1973 [Roc] | yes (journal PDF) | Theorem 1: every f in the disc algebra is sum C_i (f_i o F), F a finite Blaschke product. In its proof: F^k v_i is an orthonormal basis of H^2, (6) f = sum v_i (f_i^* o F). So u -> v_i (u o F) are isometries with orthogonal ranges; implicit there. The credit is right; give the place (N12). |
| Courtney, Muhly, Schmidt 2012 [CMS] | yes (arXiv version) | Theorem 3.3: for an inner function b and an orthonormal basis v_i of H^2 minus bH^2 there is a unique family of isometries S_i e_n = v_i b^n with orthogonal ranges and sum S_iS_i^* = 1, reduced by H^2. This is the statement that is used. If b(0) = 0, then v = 1 is allowed, as Section 1.4 says. After the Cayley transform B does not fix the origin; the V_k of Remark 4.3 correspond to the basis v_k = e_k(x)(x+i)/(B(x)+i), so "a known construction" is right. |
| McDonald 2003 | no | quoted in [CMS, Introduction] for the transfer operator of a finite Blaschke product; missing in the paper (N12). |
| Kovrijkine [Kov, Theorem 2] | yes (arXiv) | constant (C/gamma)^{-ab(C/gamma)^n-n+(p-1)/p}; with gamma = 1/2, a = 2\|E\| this gives C_n^{1+b\|E\|}, independent of the positions. Right. |
| Abreu, Speckbacher [AS, Theorem 1.1] | yes (arXiv v1) | right; it confirms [DS1, Conjecture 1]. It is an unrefereed preprint; the paper does not depend on it. |
| [TI, Theorem 1.1, Corollary 1.3], [Iv] | yes | (2.2) follows from C <= A e^{pi T}(1+T)^{-1/2}. "The same extremal property" is Theorem 1.1 there. 8 log 2: Section 6 of [Iv]. Right. |
| Nazarov [N93, Theorems 1.5, 2.2, Section 2.2] | no (server refuses) | compared with the verbatim quotation on the sheet and with two papers that cite Theorem 1.5 for the same inequality ([Kov]; arXiv:2207.01369, Lemma 2.1). The sentence "he asked for the best exponent" does not agree with the quotation (N2). |
| Ransford [Ran, Theorem 3.6.9] | no | four papers cite this number for the extended maximum principle with exceptional polar sets. Right. |
| Boole, Letac, Ryff, Nordgren, Fuchs, Amrein-Berthier, Donoho-Stark | no | titles, volumes, pages, years and DOIs agree with the DOI registry; Ryff's Theorem 3 (isometry if and only if inner with b(0) = 0) is quoted in [CMS]. |

I found no earlier statement of Theorems 1.1, 1.2, 1.3 or 1.4 (short search).

*The question of the source.* It asks for the exponent for two arbitrary sets. The paper does not answer it and says so (Sections 1.1, 1.3). With N1 to N3 the introduction claims only what is proved.

## 6. Comparison with the sheet N131

I compared all statements of the paper with the sheet: the last three items, their proofs, remark (d), "What remains open". The hypotheses, the quantifiers and the constants agree; the proof of the claim on short intervals on the sheet has the same steps and the same final constant 1/128 as Section 3. Four sentences should be changed (each old text occurs once in problem.tex):

**S1 (minor).** header, "Our progress", line 28. The exponent proved is pi+eta, with a ratio of the lengths that depends on eta.

Old:
```latex
The exponent $\pi$ also holds, for \emph{every} set $E$ of finite measure, if $\Sigma$ is the union of one interval, or of two intervals of equal length, and of boundedly many much shorter intervals at arbitrary positions (30~December 2026).
```
New:
```latex
For every $\eta>0$ the exponent $\pi+\eta$ also holds, for \emph{every} set $E$ of finite measure, if $\Sigma$ is the union of one interval, or of two intervals of equal length, and of boundedly many intervals at arbitrary positions that are short enough, depending on $\eta$ and on their number (30~December 2026).
```

**S2 (minor).** "What remains open", second sentence, line 160. As S1: "the answer is yes" claims the exponent pi for this class.

Old:
```latex
if one of the two sets is an interval, or a union of two intervals of equal length, in both cases also together with boundedly many much shorter intervals at arbitrary positions, or a union of boundedly many intervals that are far apart compared with their lengths.
```
New:
```latex
if one of the two sets is an interval, or a union of two intervals of equal length, or a union of boundedly many intervals that are far apart compared with their lengths. For every $\eta>0$ the exponent $\pi+\eta$ also holds if boundedly many intervals at arbitrary positions, short enough depending on $\eta$, are added to one interval or to two intervals of equal length.
```

**S3 (cosmetic).** remark (d), line 156. As N4a: for components with a common end point u_E does not exist.

Old:
```latex
(here $E$ is open)
```
New:
```latex
(here $E$ is open, and no two of its components have a common end point)
```

**S4 (cosmetic).** item on short intervals, title, line 88. The statement below the title is correct; the title says more.

Old:
```latex
\emph{Short intervals at arbitrary positions do not change the exponent.}
```
New:
```latex
\emph{Short intervals at arbitrary positions change the exponent as little as we like.}
```

## 7. Optional improvements

1. After Theorem 1.2: "The proof shows that one can take rho = exp(-C'q^2/(eps theta))" (the rho in (3.1) has another factor, which is harmless).
2. Notation: "X+[a,b] is measurable for every set X if a < b, because it is a union of intervals of positive length."
3. Section 1.4: write "two intervals are the worst case, that is, C(E,Sigma) <= C(J,I) for intervals with |J| = |E|, |I| = |Sigma|", and call [AS] a preprint in the text.
4. Section 1.5: "n is a small multiple of T" needs the normalization |E| = 1.
5. Remark 4.3: add that for the half-lines with tau = 0 the stronger inequality is an equality.
6. After Question 1.6: one could mention that for fixed shapes and |E||Sigma| up to 35 the quantity in N9 seems to stay bounded (Section 4 above); then the program should be added to the folder.
7. pw_test.py: delete the unused line with rfft.

*Formal points.* First page and pdfauthor "Curated by Paata Ivanisvili"; the sentence in the acknowledgments is as required; no e-mail address, no other names of companies or products; no undefined reference in the PDF (13 pages); no overfull line visible.
