Curated by Paata Ivanisvili

# N032, hostile audit A: scalar pointwise sparse domination implies pointwise convex body domination

**Objects.**
(1) `constructor_A.md`, md5 409cace8c8327d8f1b4f070016acf7ed, with `code_A/sanity.py`.
(2) `preprint_check.md`, md5 901fff95c9f05e06831cbe49537df930 (saved 20:54 PT; an earlier state, md5 1fcf96fb07232153987a91025ba66f8d, was read as well), with `code_A/check_lifting.py`.
**Sources read for this audit** (own downloads in /tmp): Nazarov–Petermichl–Treil–Volberg arXiv:1701.01907 (Sections 1–3); Laukkarinen–Lorist arXiv:2608.24802, versions 1 and 2 (all of Sections 1–4 of version 2); Lerner arXiv:1512.07247; Lerner–Ombrosi arXiv:1901.00195;
Hytönen arXiv:2301.00617 (Sections 4, 5); Muller–Rivera-Ríos arXiv:2103.13345 (Section 3); Claro–Muller–Nowak–Perini–Rivera-Ríos arXiv:2511.07839 (Theorem 1 and its proof); Lorist–Nieraeth arXiv:2003.02233 (Section 2).
**Times (Pacific):** Mon Dec 21, 2026, 20:16–21:07. The `blind_*` files of the target were not read. Own code: `code_audit_A/`.

[LL] = Laukkarinen–Lorist, v1 = 25 August 2026, v2 = 10 December 2026. [P1] = `constructor_A.md`.

---

## 0. Verdicts

| claim | mathematics |
|---|---|
| [P1] Proposition 2 (weak type (1,1) of the grand maximal truncation $M_{T,P}$) | **VALID** |
| [P1] Theorem 1 (main claim) | **VALID** |
| [P1] Theorem 3 (constant linear in $d$) | **VALID** |
| [P1] Theorem 4 (a), (b) (linear growth is necessary for fixed sparseness; also for $H$) | **VALID** |
| [P1] Theorem 5 (a), (b) (sparse form hypothesis; form conclusion) | **VALID** |
| [P1] Theorem 6 (one lattice, arbitrary measure) | **VALID** |
| [P1] Corollary 7 | **VALID** |
| `preprint_check.md`: "the proof of [LL] v2, Theorem A(ii), is complete and correct" | **VALID** (I checked the proof of [LL] myself and agree) |
| `preprint_check.md`, Section 9, Theorem R (all exponents $(r,s)$) | **VALID** |

**(1) as a document and as a source for the sheet: VALID WITH FIXES** (F1–F5, Section 1). No fix concerns the mathematics of a proof. F1 is serious: the credit is stated wrongly.
**(2) as a document: VALID WITH FIXES** (P1–P3, Section 5).

**Novelty.** The main theorem is **not new**: [LL] v2, Theorem A(ii), has it first, with the same dependence on $d$, and the proof there is correct. The key device of Section 5 of [P1] is **not new** either: it is the randomization lemma of [LL], public since 25 August 2026 and quoted in this repository since 7 December 2026.
The second half of the proof (weak type of $T$ and of the grand maximal truncation imply convex body domination) is **known and refereed**. New as far as I can tell: Proposition 2 as a statement (the converse of Lerner's criterion, item (iii) of Corollary 7), Theorem 4 (b) for the Hilbert transform, Theorem 6. Details in Section 6.

---

## 1. Required fixes for `constructor_A.md`

**F1 (credit and independence).** *Places:* the paragraph "Independence" at the top; §14, "The proofs here are independent of it" and "The new ingredient is the decoupling in Sections 5 and 10.1"; §17, "the proof above is independent of it".
*Facts.*
(i) Identity (10.2) is the randomization lemma of [LL] (Lemma 2.4, for triples Lemma 3.3, in v1; Lemma 3.4 in v2), not an analogue of it. With $G=\{k:\varepsilon_k=-1\}$ one has $m_\varepsilon g=2g_G-g_{[m]}$ and $n_\varepsilon\psi=2\psi_G$, so $\mathbb E\int T(m_\varepsilon g)\,n_\varepsilon\psi$ is literally the right side of (10.2). Identity (5.2) is its pointwise reading:
$\mathbb E[n_\varepsilon(x)\,T(m_\varepsilon g)(x)]$ for $x\in W_k$. In v1 the $\varepsilon_R$ are $0$–$1$ variables, that is, a random subset is removed. (Checked in exact arithmetic, `check_identities.py`.)
(ii) This repository has quoted that lemma since 7 December 2026: `targets/convex-body-domination/NOTE.md`, line 46 (commit 214c12d9), and its pointwise reading is written out in `targets/convex-body-domination/constructor_A.md`, line 202 (commit 916a2058), there marked "failed as a route". The sheet of N032 also says that the proof of [LL] is "by randomization".
(iii) What the time stamps do support: [P1] was frozen at 20:09:48 PT and the files of the preprint were downloaded by the constructor from 20:09:58 PT on. So the *text* was written before v2 was opened. The *idea* came with the coordinator's sketch, and the project knew it from [LL].
*Text to use instead:*
> The decoupling (a random subfamily of the bad cubes is removed from the function) is the randomization lemma of Laukkarinen and Lorist (Lemma 2.4 of version 1, 25 August 2026; Lemma 3.4 of version 2), which was known in this project since 7 December 2026. What is added is its use in pointwise form: the averaged multiplicities of the sparse families form one Carleson sequence that does not depend on the bad cube, and the weak type (1,1) of positive dyadic operators bounds the measure of the bad cubes. The credit for the theorem belongs to Laukkarinen and Lorist.

**F2 (the statement in §17 is incomplete).** The lattices $\mathcal D_j$ are not defined there. The proof needs that every cube lies in a cube of $\bigcup_j\mathcal D_j$ of at most six times its side. The source and the definition of a sparse family in it (Definition 2.2) allow arbitrary cubes. Use Theorem S of Section 4 below: arbitrary cubes in the hypothesis, one sparse family in the conclusion, with the
sparseness constant $\frac12 3^{-N}$ of Theorem 3.4 of the source, and $J$ instead of $J^3$. If the lattice form is kept, add the covering property and the remark that lattices may be added to a given finite collection (with $S_j=\emptyset$).

**F3 (sharpness).** §17 says "for a finite sum of dyadic averaging operators". Theorem 4 (a) has one operator for all $d$, which is an infinite, locally finite sum; for each single $d$ a finite sum is enough. More important: the construction (about $1/\eta'$ groups of coordinates at separated scales, pigeonhole over the scales) is that of [LL] v2, Remark 4.6, case $r<2$. Credit the sharpness for dyadic operators to
Remark 4.6. New is only (b), the Hilbert transform (and that one positive operator serves all $d$).

**F4 (missing citations for the second half of the proof).** That bounds for $T$ and for its grand maximal truncation imply convex body domination is in print, and §14 does not say so:
* G. Claro, P. A. Muller, L. Nowak, A. Perini, I. P. Rivera-Ríos, *Matrix weighted estimates on spaces of homogeneous type*, Rend. Circ. Mat. Palermo (2) 75 (2026), no. 4, 107, Theorem 1: **pointwise**, for linear $T$ under the hypotheses of Lerner–Ombrosi ($W_q$ for $T$, a distributional bound for $M^\#_{T,\alpha}$; written for real scalars);
* P. A. Muller, I. P. Rivera-Ríos, J. Math. Anal. Appl. 509 (2022), 125939, Theorem 11, and T. Hytönen, J. Math. Anal. Appl. 529 (2024), 127565, Example 5.11: the version for forms.
As $M^\#_{T,\alpha}\le2M_{T,\alpha}$ and the proof of Proposition 2 works for $\alpha$-dilates, $\alpha\ge3$, the qualitative Theorem 1 is Proposition 2 plus the first of these theorems. Sections 6–7 of [P1] may stay as a self-contained proof, but not without this credit. The dependence on $d$ is not tracked there.

**F5 ("a converse of Lerner's theorem", §14).** Lerner's Theorem 4.2 uses $\mathcal M_Tg(x)=\sup_{Q\ni x}\operatorname{ess\,sup}_Q|T(g\mathbf 1_{\mathbb R^N\setminus3Q})|$ over all cubes. Proposition 2 is about the localized dyadic $M_{T,P}$. For the claim "converse" add Proposition 2⁺ of Section 4 below (a few lines).

*Optional.* O1: Lemma P can be replaced by the shorter Lemma R2 (β) of `preprint_check.md`; then the families in Theorem 5 (b) do not depend on $g$. O2: say that Theorem 6 localizes. If the scalar bound is known only for $g$ supported in one cube $P_0$ and only a.e. on $P_0$ (the usual situation for non-doubling measures, see the remark after Theorem A in
arXiv:2506.15570), the same proof (Lemmas J–M and the part "One cube") gives the conclusion a.e. on $P_0$.

---

## 2. The five points of the task

**1. The averaging argument.**
* *Which subsets.* All $2^m$ subsets $G$ of the finite set of selected bad cubes $W_1,\dots,W_m$ (disjoint triples). They are not subsets of a sparse family. Everything is a finite sum, so no measurability question arises; $\{M_{T,P}\,g>\lambda\}$ is a countable union of dyadic cubes.
* *Families depending on the function.* Each $g_G$ has its own families. Only two facts are used: a cube $R$ with $R\cap W_k\ne\emptyset$, $k\in G$, and $\langle|g_G|\rangle_R\ne0$ satisfies $R\not\subset3W_k$, hence $\ell(R)>\ell(W_k)$ and $W_k\subset3R\subset R^*$; and the averaged multiplicities $a^i_Q$ are $5\cdot18^NJ/\eta$-Carleson, whatever $m$ is.
  Conditioning on $k\in G$ costs the factor $2$, the subtracted term $Tg_{[m]}$ costs $1$: $5=4+1$. The extension of the sum from $G\ni k$ to all $G$ is what makes $a^i_Q$ independent of $k$. Correct.
* *Linearity and signs.* Linearity enters in (5.2) only, and only through the triangle inequality. So Proposition 2 holds for sublinear $T$ as well (Section 4). The passage to convex bodies needs linear $T$.
* *Uniformity.* The constants $C,\eta$ must be the same for all $g$; the proof uses them for $2^m$ different functions. This is the meaning of "dominated" in the source (Theorem 3.4: the family depends on $f$, the constant does not). With constants depending on $g$ nothing uniform can follow: $Tg=bg$ with $b$ locally bounded and unbounded.
* *Constants and $d$.* Theorem 1 gives $d^2$, Theorem 3 gives $d$. The weak type constants for $\mathbb F^n$-valued functions (Lemma F) do not depend on $n$; the probability $\frac3{16}$ that the essential supremum over $W$ stays above $\lambda/2$ is correctly derived from $\mathbb EX\ge\frac3{16}|A_W|$, $0\le X\le|A_W|$.

**2. The hypothesis.** Source: §1 (p. 3) and §3.1 ("if a scalar operator $T$ can be dominated by a sparse one"), pointwise, compactly supported $f\in L^1$, sparse families of arbitrary cubes depending on $f$, $T$ linear. [P1]: $g\in L^\infty_c$, families in fixed lattices with the covering property, $T$ linear. No bound for truncations is assumed. The weak type of $T$ is deduced (Corollary B′).
The differences are harmless: Theorem S. In the complex case the source treats $\mathbb C^n$ as a real space, with real $\varphi$ in the convex body average. With real $\varphi$ the conclusion fails already for $T=i\cdot\mathrm{Id}$; so there $T$ has to be a real operator, and this is the case $\mathbb F=\mathbb R$ of [P1].

**3. From the truncation bound to convex bodies.** Sections 6–7 are self-contained. I re-derived them; no cited theorem is needed. The citations are correct as far as they go (Lerner 2016, Theorems 3.1, 4.2: $T$ sublinear of weak type $(q,q)$, $\mathcal M_T$ of weak type $(r,r)$, $q\le r$; Lerner–Ombrosi, Theorem 1.1: $W_q$ and $M^\#_{T,\alpha}$, $\alpha\ge3$; source, Lemma 3.2: a scalar induction step
for every $\varepsilon$, stable under coverings; Hytönen, Proposition 4.6 and Corollary 5.4: a localized scalar estimate), but the results that make exactly this step are missing (F4).

**4. Comparison with the preprint.** See F1 and Section 6. Common skeleton: Vitali selection of bad cubes with disjoint triples, random removal of the triples, only large cubes survive in the sparse bound, Carleson packing, Lewis' lemma for the linear factor. The second stopping condition in [LL], Lemma 4.2, is for $r=s=1$ the condition $\operatorname{ess\,sup}_R|T(\vec f\mathbf 1_{3Q\setminus3R})|>b\langle|\vec f|\rangle_{3Q}$,
that is, a level set of the grand maximal truncation. Real differences: [P1] works with the operator instead of the form (no localization lemma, no Grothendieck inequality for the pointwise theorem, sublinear $T$ allowed) and gets the weak type at all heights, hence a characterization. So: a shorter variant for $r=s=1$, not an independent mechanism.

**5. Counterexamples.** There can be none, since the proof is complete; I tried in order to find a hidden hypothesis. Identity and multiplications: $T(g\mathbf 1_{(3W)^c})=0$ on $W$. Non-local rank one operators with far apart supports, random matrices without any kernel bound, sibling shifts, a far transport term: all steps hold with the constant $C$ measured on the functions $g_G$ (Section 7). Translations and
reflections violate (H), in accordance with Proposition 2. Dyadic setting: with one lattice $W$ replaces $3W$; the step from $W$ to its parent costs doubling, unless the shell is estimated by the hypothesis (Lemma K). This is done correctly. Standard lattices with several quadrants and chains of bounded measure are covered.

---

## 3. Line-by-line record for `constructor_A.md`

* **§3.** (E1)–(E3), (3.1), Lemma A: correct, also for half-open cubes and $\mathbb F=\mathbb C$ (bilinear dot product; $\varphi=\overline{\theta\cdot f}/|\theta\cdot f|$).
* **§4.** (4.1): maximal cubes exist because $|\{F>s\}|<\infty$. (4.2): $2(2t\|h\|_1)^{1/2}=(8t\|h\|_1)^{1/2}$. Lemma B: $1+8=9$; the choice $u=\min(A_ah,m)\mathbf 1$ avoids a circular finiteness assumption. The remark for general measures (truncation at generation $k_0$) is correct. Corollary B′: $9J^2C/\eta$.
* **§5.** Steps 1–5 correct; $\Lambda=5\cdot18^NJ/\eta$, $C''=45\cdot9^N18^{2N}J^3C/\eta$. $\{A_{a}|g|>\cdot\}$ makes sense for sums with the value $\infty$.
* **§6.** Lemma C: $h(\theta'+\nu)=h(\theta')$ is used and true. Lemma D0: $|W\cap\mathcal E|\le\frac12|W|$ from the parent. Lemma D: the point $x_W\notin\mathcal E$ controls $T(f\mathbf 1_{3P\setminus3W})$ on all of $W$ since $W$ itself is admissible in the supremum. $|\mathcal E|\le2^{-N-2}|P|$, $\kappa=dK$. The case $n=0$ is trivial but consistent.
* **§7.** The partition $\mathcal R$ with $\operatorname{supp}f\subset3R$; disjointness of the $E_P$; at most three nested cubes $P\ni x$ for one $P^*$ and $\iota$ (ratio of sides in $[\frac1{18},\frac13]$); $|P^*|/|3P|\le6^N$. Correct. The remark on $L^1_c$ is correct.
* **§8.** (8.1): $\frac9{16}\cdot\frac13$; complex case by the triangle inequality in $L^2$. Lemma G: first-order argument correct, $B=|\omega|^{-1}\overline\omega\,\omega^{\mathsf T}A$ gives $\operatorname{tr}BA^{-1}=|\omega|$ and $|Bu_0|=|\omega\cdot u|$. Lemma D′: $\frac{32}3\cdot4\le43$.
* **§9.** The windows $\mathcal I_k$ are disjoint since $m_{k+1}-r=m_k+2$. Lemma H (1)–(3), Lemma I ($\frac14-\frac1{16}-\frac1{16}$; $48\cdot3^N+2\cdot4^N\le50\cdot4^N$), (a), and the estimate $0.441-0.098>\frac13$ in (b) are correct. $C'\ge\eta'^2d/(1700\cdot12^NJ^2)$.
* **§10.** (10.1); weak type of $T$ under (H′); (10.2); $\int_R|\psi_G|\le|R^*\cap F_0|$ and $\langle|g|\rangle_{R^*}\le t$; $C''=40\cdot9^N18^{2N}J^{5/2}C/\eta$. Lemma P: rows with $\alpha_i=0$ and columns with $\alpha'_j=0$ of $(b_{ij})$ vanish, so the rank is kept; two rank-$n$ factorizations differ by an invertible matrix; the limit argument is complete. (10.3), Lemma Q, iteration, passage to lattices ($2\cdot108^N$). Correct. Corollary 7: all implications correct.
* **§11.** Lemma J (I checked $\Sigma_{i-1}\le q\Sigma_i$ and the first $\lceil\Lambda\rceil$ terms), Lemmas K, L ($96$, $480$), M ($\frac{576}{3456}+\frac1{12}=\frac14$; $3456+24=3480$), (11.1), the selection of $\{R_j\}$ ($4$-Carleson), chains of bounded measure, several quadrants. Correct. A set may belong to several generations; the definition of the parent takes care of this.
* **§16.** I reran `sanity.py`; the values quoted in the report are reproduced.

---

## 4. Two additions with proofs (mine)

**Theorem S (the statement in the form of the source).** *Let $\mathcal X=L^\infty_c$ or $\mathcal X=L^1_c$ on $\mathbb R^N$, and let $T$ be a linear operator from $\mathcal X(\mathbb R^N;\mathbb F)$ to measurable functions. Suppose there are $C\ge0$, $\eta\in(0,1]$, $J\in\mathbb N$ such that for every $g\in\mathcal X$ there are $\eta$-sparse families $S_1,\dots,S_J$ of cubes with
$|Tg|\le C\sum_{j\le J}A_{S_j}|g|$ a.e. Then for every $d$ and $f\in\mathcal X(\mathbb R^N;\mathbb F^d)$ there is one $\frac12 3^{-N}$-sparse family $S$ of cubes with $(T\otimes I_d)f(x)\in c(N)\,J\,\frac C\eta\,d\,L_Sf(x)$ for a.e. $x$.*

*Proof.* Take the $J_0=3^N$ lattices $D_i$ of the one-third trick and $\iota(R),R^*$ as in (3.2). For $g\in\mathcal X$ with families $S_j$ let $n^i(Q)=\#\{(j,R):R\in S_j,\iota(R)=i,R^*=Q\}$, $Q\in D_i$. If $Q_0\in D_i$, then $\sum_{Q\subset Q_0}n^i(Q)|Q|\le18^N\sum_j\sum_{R\in S_j,R\subset Q_0}|R|\le18^NJ\eta^{-1}|Q_0|$, because the sets $E_R\subset R\subset Q_0$ are disjoint.
As $\langle|g|\rangle_R\le18^N\langle|g|\rangle_{R^*}$ and $R\subset R^*$, $|Tg|\le18^NC\sum_iA_{n^i}|g|$, and Lemma B gives Corollary B′ with $C_1=9\cdot9^N18^{2N}JC/\eta$. In Section 5, Steps 1–3 do not change (the cubes $R$ need not lie in a lattice), Step 4 holds with $\Lambda=5\cdot18^NJ/\eta$ by the computation above, and Step 5 gives $C''=45\cdot81^N18^{2N}JC/\eta$.
Boundedness of $g$ was never used. Lemmas F, G, D′ and E follow as before, and (7.3) reads $Tf(x)\in\kappa\sum_{P\in\mathcal F}\langle\!\langle f\rangle\!\rangle_{3P}\mathbf 1_{3P}(x)$, $\kappa=43\cdot6^N(C_1+C'')d$. The family $\{3P:P\in\mathcal F\}$ is $\frac12 3^{-N}$-sparse with the sets $E_P$. $\square$

**Proposition 2⁺ (exact converse of Lerner's criterion; sublinear $T$).** *Let $T$ be sublinear on $\mathcal X$ and dominated as in Theorem S. Then $T$ and $\mathcal M_Tg(x)=\sup_{Q\ni x}\operatorname{ess\,sup}_Q|T(g\mathbf 1_{\mathbb R^N\setminus3Q})|$ (all cubes $Q\ni x$) are of weak type $(1,1)$ with constants $c(N)JC/\eta$. By Lerner (New York J. Math. 22 (2016), Theorem 4.2 with $q=r=1$) the converse holds. So a sublinear operator has
pointwise sparse domination if and only if $T$ and $\mathcal M_T$ are of weak type $(1,1)$.*

*Proof.* By (5.1) and sublinearity $|T(g\mathbf 1_{(3W_k)^c})|\le2^{2-m}\sum_{G\ni k}|Tg_G|+|Tg_{[m]}|$, and this is all that (5.4) needs. The choice $m=1$ in (5.4) gives for every cube $W$ with $\operatorname{ess\,sup}_W|T(g\mathbf 1_{(3W)^c})|>\lambda$: $\lambda\le c\frac{JC}\eta\|g\|_1\sum_i\sum_{Q\in D_i,Q\supset W}|Q|^{-1}\le c\frac{JC}\eta\|g\|_1|W|^{-1}$ (a Carleson sequence is bounded by its constant).
So these cubes have bounded side lengths, and by Vitali's lemma there are countably many of them, $W_1,W_2,\dots$, with disjoint triples such that $\{\mathcal M_Tg>\lambda\}\subset\bigcup_k15W_k$. For every finite $m$ Section 5 gives $\sum_{k\le m}|W_k|\le c\frac{JC}\eta\|g\|_1/\lambda$. $\square$

---

## 5. Audit of `preprint_check.md`

**Own check of [LL] v2, Theorem A(ii).** I read the TeX source and followed the chain Lemma 4.1 → 3.4 → 4.2 → Proposition 4.3 → Lemma 2.2(ii) → Theorem 4.5. Points where an error could sit, all correct:
the finiteness of $\int\mathcal M_{r,s}(f,g)$ and (2.1) of Lorist–Nieraeth; the choice of $R_P$ and the Carleson constant $2\cdot6^d+1$; $R'\subset7R$; the normalization $\langle|\vec g|^s\rangle_P\le1$ and the use of maximality for $P\supsetneq R$ in Lemma 4.2; passing to the parents, so that the cubes of $\mathcal F_Q$ satisfy both estimates themselves; that $\mathcal P_k$ is a partition and $E_k$ decreases;
that $A_Q$ and $\mathcal F_Q$ do not depend on $\vec g$; $\operatorname{tr}(T^{-1}S)=1$ and the cross term $2t|\vec x\cdot\vec y|^2$ in Lemma 2.2(ii); the null sets in Theorem 4.5 (countable dense set of $v$). Remark 4.6 is correct in all three parts. So items 1–4 of Section 0 of `preprint_check.md` are right. The omissions listed in its Section 3 are the only ones that I found, and they are filled correctly.

**Section 9, Theorem R.** Checked line by line. (R.1), (R.2) (here $r<p<s'$ is needed: $\frac p{p-r}<\infty$ and $\frac{p'}s>1$). Lemma R1: exponents $t^{1-r/p}\|g\|_r^{r/p}|F|^{1/p'}=c\|g\|_r|F|^{1-1/r}$; $|R|^{1-\frac1r-\frac1s}|R^*|^{\frac1r+\frac1s}\le18^{N(\frac1r+\frac1s-1)}|R^*|$; the Paley–Zygmund step with $\rho=\frac14(a_{s'}/b_{2s'})^{2s'}$.
Lemma R2: (R.3) from two-sided variation; ($\alpha$) in both ranges of $r$; ($\beta$) $\||k|\|_{s'}=\||h|\|_{r'}=1$, Fubini is justified by Hölder. Step (R.4)–(R.6), the dual basis $\zeta_i^*\in E_f$, the factors $6^{N/r}18^{N/s}$. All correct. The families depend on $f$ only, as claimed. This is a second proof of [LL], Theorem A, with the same randomization.

**The heuristic remark in Section 10** is marked as such; the minimax formula and the bound $C\sqrt d$ in the special case are right.

**Required fixes.**
* **P1.** Delete "The ideas were found independently here (the random removal is in the coordinator's sketch)" (§6), "an independent proof of the $(1,1)$ case" and "that was found independently" (§10). Reason and replacement text: F1.
* **P2.** §9, remark after Theorem R: "bounded on $L^p\times L^{p'}$, $1<p<\infty$" must read "$r<p<s'$" (the range of 9.1). For $(r,s)\ne(1,1)$ the larger range is not implied.
* **P3.** §6, "What Part 1 adds": add the references of F4, and say that of Theorem 4 only the statement for $H$ (and one operator for all $n$) is an addition.

---

## 6. Literature and novelty

*Searches (21 December 2026, PT):* arXiv API, abstracts with "convex body domination" (11 hits, all looked at), "sparse domination" (120 newest of 125, titles), "sparse bounds" in math.CA (56), "pointwise sparse" (21), "grand maximal truncat…" ; web searches for a converse of the grand maximal truncation criterion; full-text search for converse statements in 23 papers on sparse domination (among them arXiv:1705.07397, 1907.00690, 2009.00336, 2106.16202, 2407.05911,
2603.08446, 2610.09771); Crossref for bibliographic data. OpenAlex did not answer.

| item | verdict |
|---|---|
| Theorem 1, Theorem 3, Theorem 5; Theorem R | KNOWN: [LL] v2, Theorem A (unrefereed; proof correct) |
| random removal of the bad cubes | KNOWN: [LL] v1, Lemmas 2.4, 3.3; v2, Lemma 3.4 |
| linear growth in $d$ for fixed sparseness, dyadic operators (Theorem 4 (a)) | KNOWN: [LL] v2, Remark 4.6 |
| weak type of $T$, $\mathcal M_T$ $\Rightarrow$ pointwise convex body domination | KNOWN, refereed: Claro et al. 2026, Theorem 1 (forms: Muller–Rivera-Ríos 2022, Hytönen 2024) |
| Corollary 7, equivalence of (i), (ii), (iv), (v) | KNOWN: [LL] v2, Introduction (diagram of the equivalent domination principles) |
| Proposition 2, 2⁺ and item (iii) of Corollary 7: sparse domination $\Leftrightarrow$ weak type of $T$ and $\mathcal M_T$ | NEW AS FAR AS I CAN TELL ("$\Leftarrow$" is Lerner's theorem). A weaker distributional bound for $\mathcal M_T$ is implicit in the proof of [LL] v2, Lemma 4.2 |
| Theorem 4 (b), Hilbert transform | NEW AS FAR AS I CAN TELL |
| Theorem 6, one lattice, arbitrary measure | NEW AS FAR AS I CAN TELL. ([LL], Theorem 3.1, has forms in one lattice for Lebesgue measure; arXiv:2506.15570 treats particular Haar shifts for non-doubling measures) |

---

## 7. Numerical checks (evidence only)

All in `code_audit_A/`, outputs in the `.out` files.
* `check_identities.py` (rational arithmetic): (5.1), (5.2), (10.2), the dictionary with the lemma of [LL], and the sublinear version: no violation.
* `check_prop2_chain.py`: Steps 1–5 of Section 5 on a grid with three exact lattices, for seven operators (random matrix, random signs$/|x-y|$, Hilbert, identity plus far transport, separated rank one, random shift, a sublinear maximum), with principal-cube families and with families of arbitrary intervals (Theorem S). All inequalities hold; left/right in (5.4) at most $0.014$.
* `check_pipeline.py`: the recursion of Sections 6–8 for $d\le8$; the inclusion (6.1) is tested by linear programming (gauge of $\langle\!\langle f\rangle\!\rangle_{3P}$): ratio at most $1.0000$.
* `check_martingale.py`: the recursion of Theorem 6 for martingale transforms and measures with splitting ratios down to $10^{-5}$: all steps hold; Lemma J: ratio at most $0.99$.
* `check_lemma_R2.py`: Lemma R2 for ten pairs $(r,s)$: ($\alpha$) at least $1.0000$; ($\beta$) at most $1.07\le K_G$.
* `check_lemmaB_theorem4.py`: Lemma B with adversarial sequences: at most $1.5$ (bound $9$); $|Hf_{k,i}|\ge0.43$ (claim $\frac13$).
* The constructor's scripts were rerun; the quoted values are reproduced.

---

## 8. Wording that I accept for the sheet

*Literature status:* SOLVED (A. Laukkarinen, E. Lorist, preprint, version 2 of 10 December 2026; not refereed; the proof was checked line by line in this project and in a separate audit).

```latex
\item \emph{Solution.} Laukkarinen and Lorist \cite{LL} (version~2, 10~December 2026, preprint, not refereed), Theorem~A: if a bilinear form has an
$(r,s)$-sparse bound, $1\le r,s<\infty$, $1/r+1/s>1$, then its $\C^d$-valued extension has a convex body $(r,s)$-sparse bound with constant
$\lesssim_{N,r,s}d\,\eta^{-1}C_{\mathrm{Sp}}$; if $s=1$ and the form is $\int Tf\cdot g$ with $T$ linear, then $T$ has pointwise convex body domination
with constant $\lesssim_{N,r}d^{\max\{1/r,1/2\}}\eta^{-1}C_{\mathrm{Sp}}$. In particular scalar pointwise sparse domination implies pointwise convex body
domination. Both powers of $d$ are sharp for a fixed sparseness constant (Remark~4.6 there). The key idea (version~1, 25~August 2026, Lemma~2.4) is to
remove a random subfamily of the stopping cubes; then the scalar sparse bound does not see the small cubes. The proofs of Theorem~A and Remark~4.6 were
checked line by line in this project; no error was found. The paper discloses that proof strategies were prototyped with an AI tool and that a rough
version of one proof was found with it; the authors state that they developed, verified and wrote the final proof.
```

```latex
\emph{Added in this project.} The answer and the randomization are due to Laukkarinen and Lorist \cite{LL}.
\begin{itemize}
\item[(a)] \emph{A shorter proof of the pointwise case $r=s=1$.} Let $T$ be linear, and for every $g\in L^\infty_c(\R^N;\mathbb F)$ let
$|Tg|\le C\sum_{j\le J}\mathcal A_{\mathcal S_j}|g|$ a.e.\ with $\eta$-sparse families of cubes $\mathcal S_j=\mathcal S_j(g)$. Then for all $d$ and
$f\in L^\infty_c(\R^N;\mathbb F^d)$ there is a $\frac12 3^{-N}$-sparse family $\mathcal S$ with
$(T\otimes\mathbf I_d)f(x)\in c_NJ\frac C\eta\,d\;\mathbf L_{\mathcal S}f(x)$ a.e. \emph{Proof in brief.} Let $W_1,\dots,W_m$ be cubes with disjoint
triples on which $T(g\mathbf 1_{(3W_k)^c})$ is not bounded by $\lambda$, and $g_G=g\mathbf 1_{(\bigcup_{i\in G}3W_i)^c}$. The randomization of \cite{LL},
read pointwise, is $g\mathbf 1_{(3W_k)^c}=2\,\mathrm{avg}_{G\ni k}\,g_G-g_{\{1,\dots,m\}}$. For $k\in G$ the sparse bound of $Tg_G$ sees on $W_k$ only
cubes larger than $W_k$. So $T(g\mathbf 1_{(3W_k)^c})$ is bounded on $W_k$ by a Carleson sum over cubes containing $W_k$ whose coefficients do not
depend on $k$, and the weak type $(1,1)$ of such sums gives $\sum|W_k|\lesssim\frac{JC}\eta\|g\|_1/\lambda$: the grand maximal truncation
$\mathcal M_Tg(x)=\sup_{Q\ni x}\operatorname{ess\,sup}_Q|T(g\mathbf 1_{\R^N\setminus3Q})|$ is of weak type $(1,1)$. This implies convex body domination by a known stopping time argument \cite{Le,CMNPR} (for forms \cite{MR}, \cite[Example~5.11]{Hy});
the linear dependence on $d$ follows from Lewis' lemma, as in \cite{LL}.
\item[(b)] \emph{Characterization.} A linear (or sublinear) operator has pointwise sparse domination if and only if $T$ and $\mathcal M_T$ are of weak
type $(1,1)$. ``If'' is Lerner's theorem \cite[Theorem~4.2]{Le}; ``only if'' is the argument in (a), new as far as we can tell.
\item[(c)] For the Hilbert transform and a fixed sparseness constant $\eta'\le\frac16$ the best constant in pointwise convex body domination is of order
$d$ (the lower bound for dyadic shifts is Remark~4.6 of \cite{LL}).
\item[(d)] Let $\mu$ be a measure, doubling or not, that is positive and finite on the cubes of a dyadic lattice $\mathcal D$. If a linear operator has
scalar pointwise domination by Carleson families in $\mathcal D$ (averages with respect to $\mu$), then it has pointwise convex body domination by
Carleson families in the same $\mathcal D$, with a constant linear in $d$.
\end{itemize}
\emph{What remains.} The growth of the pointwise constant $C'$ if the sparseness constant $\eta'$ of the convex body families may tend to $0$ with $d$:
for the Hilbert transform $\inf C'/\eta'$ lies between $c\sqrt d$ and $Cd$.

\bibitem{Le} A.~K. Lerner, \emph{On pointwise estimates involving sparse operators}, New York J. Math.\ \textbf{22} (2016), 341--349; arXiv:1512.07247.
\bibitem{CMNPR} G.~Claro, P.~A. Muller, L.~Nowak, A.~Perini and I.~P. Rivera-R\'ios, \emph{Matrix weighted estimates on spaces of homogeneous type},
Rend.\ Circ.\ Mat.\ Palermo (2) \textbf{75} (2026), no.~4, 107; DOI 10.1007/s12215-026-01422-w; arXiv:2511.07839.
\bibitem{MR} P.~A. Muller and I.~P. Rivera-R\'ios, \emph{Quantitative matrix weighted estimates for certain singular integral operators}, J. Math.\ Anal.\
Appl.\ \textbf{509} (2022), no.~1, 125939; DOI 10.1016/j.jmaa.2021.125939; arXiv:2103.13345.
```

Items (b)–(d) are the only ones that may be called new. The word "independent" must not be used for (a). The standard disclosure sentence of the project stays at the end of the section.

**For the coordinator.** (1) The lines "Still open: whether scalar pointwise sparse domination implies …" and "the logarithm for forms" on the sheet are outdated, and so is the statement in the project's own paper `paper/convex-body-domination/main.tex` (lines 125 and 761) that the pointwise question is open. (2) The rule of the run brief ("independent of that claim and still new if the claim is right") is met by (b)–(d) only.
