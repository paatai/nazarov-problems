Curated by Paata Ivanisvili

# N197 — deep check A: the hierarchical formula for the independence ratio of random regular graphs

Date: Tuesday, December 22, 2026 (Pacific time). First deep reading of D. Goel's preprint, Theorem 1.2(iii). The verdict was on file at 00:34 PT, before any other project file on N197 was opened; Section 11 (comparison), the remarks of the auditors and a sharper proof of Corollary 12(c) by reader B were added afterwards.

| Statement | Verdict |
|---|---|
| [Goe26, Theorem 1.2(iii)] for graphs ($p=2$): for every $d\ge3$ the independence ratio $\alpha^*_d$ is the infimum over all $r$ of the $r$-step replica-symmetry-breaking bounds | **VALID.** Complete proof read line by line, with the parts of the unrefereed source [TM] on which it rests. Every step re-derived. No gap, no repair needed. |
| The parts of [TM] used by [Goe26] (tree calculus, identities on prescribed trees, decorrelation, comparison) | **VALID** for the free half-edges ("slots") of a random regular graph; written out in Part II |
| Theorem 1.2(iii) for hypergraphs ($p\ge3$), the other parts of Theorems 1.1–1.4, Appendix A | read, not checked in detail; not needed for N197 |

**Match with the sheet.** Item (ii) of "What remains open" is settled: the $r$-step bounds of Lelarge–Oulamara are tight in the limit $r\to\infty$ for every $d\ge3$. The question itself is answered in the sense that the limit is given by the formula predicted in statistical physics; no certified numerical value follows for small $d$. Item (iii) stays open.

**Proposal for the status word:** SOLVED (preprint), see Section 7. (Reader B has meanwhile reached the same verdict independently.)

Part II contains a complete proof of the result for graphs, in one piece. It can be checked without the two manuscripts. It was audited line by line by two fresh readers (helper runs of this check) who saw nothing else (Sections 0, 1, 5–7 and Sections 0–4, 7–9), and by reader B: no error and no gap; their remarks on precision are worked in.

## Part I. Report

### 1. Sources

- **[Goe26]** D. Goel, *Mézard–Parisi's (2001) spin-glass formula holds and gives exact Max-Cut on random regular graphs*. Version 1: Hexagon 2612.02323v1, 15 December 2026, 27 pp. (PDF md5 `c5446df55371774a765b1afd2c9691f5`). Version 2: DOI 10.5281/zenodo.25361155 (all versions: 10.5281/zenodo.25230913), 17 December 2026, 28 pp. (PDF md5 `609d2272d0596c74d7a4a5ac993bb34e`, TeX md5 `969fcb2b4ff90cad9a5f8890ed4f0ddc`). Compared line by line: version 2 adds a chronology, a footnote on a partial formalization and a disclosure sentence. The mathematics is the same. Numbers below refer to both.
- **[TM]** *The Mézard–Parisi formula for diluted spin glasses*, manuscript without named human authors, 23 September 2026, 36 pp. (PDF md5 `c66e2ebed5068e4014f3e777e3c1d76c`). It treats Poisson degrees.
- **[LO]** M. Lelarge, M. Oulamara, J. Stat. Phys. 173 (2018), arXiv:1708.02457, Theorem 3. **[Har]** V. Harangi, J. Stat. Phys. 190 (2023), arXiv:2204.01353, Theorem 2.2 and Corollary 2.3. **[PT]** D. Panchenko, M. Talagrand, PTRF 130 (2004), arXiv:math/0405357, Proposition 2. **[Jan]** S. Janson, CPC 18 (2009), arXiv:math/0609802. **[Sal]** J. Salez, CPC 25 (2016), arXiv:1404.6647, Proposition 1. **[Pan3]** D. Panchenko, *The Mézard–Parisi ansatz via the Franz–De Sanctis identities*, arXiv:2612.20232, 12 December 2026 (preprint). All were opened and the hypotheses compared.

### 2. What the proof depends on

- *Not used:* the results of Coja-Oghlan–Perkins and Panchenko's two preprints named on the sheet (arXiv:2610.39545, 2611.20345). They are cited for context. No step of the proof of Theorem 1.2(iii) needs them.
- *Used essentially:* [TM], Lemmas 3.1–3.6, 6.1–6.4, Theorem 6.5, Lemmas 7.2–7.3, Proposition 7.4, Theorem 7.1, Lemmas 8.1–8.2. [Goe26, Proposition 4.2] says that these arguments "carry over" or "apply verbatim" to the slots of a random regular graph.
- *Used and refereed:* [PT, Proposition 2] (upper bound; Part II avoids it) and [Jan, Corollary 1.5] (the configuration model is simple with probability tending to $e^{-(d^2-1)/4}$).
- *Computations, formalization:* none is used. The formalization announced with version 2 covers elementary steps only; the text says that the main theorems are not formalized end to end.
- *Not used at all:* limits of Gibbs measures as exchangeable arrays, ultrametricity, existence or uniqueness of an optimal hierarchy, a zero-temperature functional. The hierarchy is put in by hand through an auxiliary perturbation, and the trial law is explicit for finite $N$. So the usual weak points about ultrametric structure do not occur. Their place is taken by the decorrelation theorem [TM, Theorem 7.1].

### 3. Idea of the proof

(1) Upper bound: interpolation by a random walk. For $p=2$ each step has the sign of $-\sum_k\frac{c^k}k\mathbb E(X-y)^2$. (2) Lower bound: keep $m\approx\varepsilon N$ half-edges free, the same number on a whole dyadic block of sizes. This costs $O(\varepsilon)$ per vertex, and the comparison of $N$ with $N+2$ becomes "join $2d$ random free half-edges to two new vertices" against "join them in $d$ pairs". (3) Put about $N^{3/4}$ weak random factors with hierarchical marks on the free half-edges. They do not change the free energy per vertex, but their scores concentrate, and this gives identities for replicas with any prescribed branching. (4) Delaying each branching of a target tree by one level makes the signed identities usable; by induction all overlaps of replicas concentrate, on average over the branching depths. (5) Then the $2d$ random half-edges can be replaced by independent hierarchical messages; the increment becomes a value of the trial functional. (6) $\alpha(G)\le\frac1\beta\log Z\le\alpha(G)+N\frac{\log2}\beta$ gives the independence ratio.

### 4. What was checked

| Step in [Goe26] | How it was checked | Result |
|---|---|---|
| §2, Lemmas 2.2, 2.3, Theorem 2.4 (upper bound) | re-derived; own proof without cascades (Part II, §2); hypotheses of [LO, Theorem 3] compared ($a=1$, $b=-(1-e^{-A})/4$, $f=1+\sigma$, $p=2$) | correct |
| Lemma 3.1 (law of the enlarged graph; coupling) | re-derived (Part II, Lemma 3); laws compared by exact enumeration for $(N,d,m')=(3,2,2),(4,2,2),(2,3,0)$ | correct |
| Lemma 3.2 (increment, error $O(\frac{m'}N+\frac\Lambda{m'})$) | re-derived (Lemma 3) | correct |
| Lemma 3.3 (dyadic blocks, residue classes) | re-derived (Lemma 4); its step bound also without Lemma 5.1 | correct |
| Lemma 4.1 (variance $O(N)$ by a permutation martingale; concentration of scores) | re-derived (Lemma 5) | correct |
| Prop. 4.2, Step 1 = [TM, §§3.1–3.3, 6] | re-derived for slots (§1, Prop. 6); expansions tested numerically | correct |
| Prop. 4.2, Step 2 = [TM, §7] | re-derived for slots (Lemmas 7, 8, Props. 9, 10); coefficient sums tested in exact arithmetic | correct |
| Prop. 4.2, Steps 3–4 = [TM, §8] | re-derived (Cor. 11, §7) | correct |
| Theorem 4.3 (lower bound) | re-derived (§7) | correct |
| Lemma 6.1, Prop. 6.2(a) (simple graphs) | re-derived; [Jan] opened | correct |
| Lemma 7.1, proof of Theorem 1.2(iii), comparison with [LO] and with $A=\infty$ | re-derived (§§8, 9) | correct |

*Points of detail that I tried to break.*
- Two slots may belong to the same vertex: nothing in the argument uses different vertices; the overlaps, the perturbation and the insertions all use the same set of slots.
- With spins in $\{0,1\}$ instead of $\{-1,1\}$ no step uses $\sigma^2=1$: an old overlap and a target overlap are multiplied as two separate averages over slots.
- The perturbation must not see the change from $N$ to $N+2$: it sits on the same $m'$ slots with the same intensity for both sizes; conditioning on the event that the new half-edges avoid these slots costs $O(\varepsilon)$.
- The identities are divided by $J\sim\delta^{2b}$, $\delta=1/L$. The error of the identities is $o(1)$ for $n\to\infty$ at fixed $L$, and the error of the projections is multiplied by $\sum|c_\omega|/|J|\le C$ with $C$ independent of $L$.
- Residue classes of $N$ modulo $2$, loops and multiple edges, exponents $m_r<1$, trial messages equal to $0$ or $1$: no problem.
- Limiting and known cases: for $d=1,2$ the bounds have infimum exactly $\frac12$, the true value. For $d\ge d_0$ the theorem agrees with Ding–Sly–Sun, and for $d=3$ with $0.4361\le\alpha^*_3\le0.45078521$. For ferromagnetic interactions the lower bound (which needs no positivity) is true and trivial, as it should be.

### 5. The weakest points, and why they hold

1. **The main step is only cited, from an unrefereed manuscript without named human authors, for a different (Poisson) model.** I verified the source line by line and wrote the step out for the slots (Part II, §§1, 5, 6). Poisson degrees are used in [TM] only for the variance bound and for the cavity increment; [Goe26] replaces both. The Poisson number of *perturbation factors*, which the identities need, is kept.
2. **Large cancellations in the signed identities.** After division by $J$ the absolute sum stays bounded because every shifted branching depth forces a new leaf at a vertex with one child, with factor $-\delta$ (Lemma 1). The class sums $-c_hJ$, $e\delta J$, $-\delta J$ were confirmed in exact arithmetic for all shapes with 2 and 3 leaves at $L=8,12$ (at $L=16$ except one shape), and with 4 leaves by an auditor; $\sum|c_\omega|/|J|$ was about $8$, $18$ and $32$, without growth in $L$.
3. **Interchange of limits.** The order is $N\to\infty$, $L\to\infty$, $\eta\to0$, $\varepsilon\to0$, and at the end $\beta\to\infty$. No limits are interchanged. What survives $N\to\infty$ is bounded uniformly in $L$: the covariances of smaller shapes and the martingale bound $C/L$.
4. **Fixed degree instead of Poisson degrees.** The perturbation needs a reservoir of free half-edges that is much larger than the number $N^{3/4}$ of factors, and that does not change when $N$ becomes $N+2$. A regular graph has no free half-edges. The proof deletes edges so that $m'\approx\varepsilon N$ half-edges are free, with the same $m'$ and the same intensity $\Lambda$ on a whole dyadic block of sizes (Lemma 4). Then the increments telescope, and the cost is $O(\varepsilon)$ per vertex.
5. **Concentration.** The scores need fluctuations of $\log Z$ smaller than $\Lambda\approx N^{3/4}$. The variance is $O(N)$ also for the dependent pairing: revealing it step by step changes $\log Z$ by $O(1+\text{number of factors on two slots})$, and the sum of the squares is $O(N+N^{3/4}\log N)$.

### 6. A second, independent route for the main step

The decorrelation step can be replaced by [Pan3] (a preprint of an established author; automated assistance disclosed). There Theorem 1.1 says: a separately exchangeable spin array satisfies the Franz–De Sanctis identities if and only if its law is a weak limit of finite-depth Mézard–Parisi trials. Theorem A.1 says: a Poisson perturbation of intensity $s$, with $s\to\infty$, $s=o(N)$ and fluctuations of $\log Z$ of order $o(s)$, enforces these identities. This gives the lower bound for random regular graphs without [TM]:
- In Part II, §3, use the factors $e^{b(\tau_J)+u\delta\varphi(\tau_J)}$ of [Pan3, Appendix A] on random tuples $J$ of slots, without marks and levels ($L=1$). Lemmas 3 and 4 and the variance bound $O(N)$ hold with the same proofs (a factor now uses finitely many slots; take rates with $\sum_jc_jp_jM_j^2<\infty$). With $s=\Lambda=k_0^{3/4}$ the hypothesis of Theorem A.1 holds, and the parameters can be chosen together with small increments as in (5.1).
- So every limit law of the array $(\tau_i^\ell)$ (slots $i$, replicas $\ell$) is a limit of trials. The functionals $\mathbb E\log\langle A_s\rangle$, $\mathbb E\log\langle A_b\rangle$ are uniformly convergent series of moments of finite blocks of the array, hence continuous. For a trial with exponents $\mathbf m$ and law $\zeta$, [PT, Proposition 2] gives $\frac12(\mathbb E\log\langle A_s\rangle-\mathbb E\log\langle A_b\rangle)=\Phi(\zeta,\mathbf m)\ge I(\beta)$. Hence $f_*+C\varepsilon\ge I(\beta)$ ($f_*$ as in Lemma 4).

I read [Pan3] completely once and noticed no gap, but did not re-derive every step. The verdict does not depend on it. It is a strong consistency check: two different methods give the same structure for the slots.

### 7. Match with the question; status

*Theorem 1.2(iii), verbatim:* "(Maximum independent set ratio $\alpha^*(d)$.) For every fixed $d\ge3$ and every integer $p\ge2$ (even or odd), let $\alpha(G)$ denote the maximum cardinality of an independent set in $G$ (a vertex subset containing no full hyperedge), and let $\Phi_r^{(d,p,\mathrm{IS})}(\beta)$ be the depth-$r$ infimum (1.11) for the penalized independent-set interaction $e^{\theta_\beta(s)}=1-(1-e^{-2\beta})\prod_{\ell=1}^p\frac{1+s_\ell}2$ with external field $h_\beta(s)=\beta\frac{1+s}2$. Then
$$\alpha^*(d,p):=\lim_{\substack{N\to\infty\\p\mid dN}}\frac1N\,\alpha\big(\mathbb G_{\rm simple}(N,d;p)\big)=\inf_{\beta>0,\,r\ge0}\frac{\Phi_r^{(d,p,\mathrm{IS})}(\beta)}\beta.\qquad(1.16)$$
In particular, setting $p=2$ determines the exact independence ratio $\alpha^*(d)$ of $\mathbb G_{\rm simple}(N,d)$ for every fixed $d\ge3$ and establishes tightness of the Lelarge–Oulamara full-RSB variational upper bound." (The limits are in $L^1$ and in probability.)

*Question, verbatim:* "An open question is to determine the limiting independence ratio for random regular graphs as the number of vertices tends to infinity. The existence of this limit, but not its value, has recently been established by Bayati, Gamarnik, and Tetali (2010)."

- Same graphs (uniform simple $d$-regular graphs), same limit, all $d\ge3$. The slice $\lambda=e^\beta$, $A=2\beta$ is a special case of [LO, Theorem 3]; since all bounds of [LO] are $\ge\alpha^*_d$, the infimum over all $\lambda,A,r$ is $\alpha^*_d$. Corollary 12 (Part II) shows the same for the hard-core form [Har, Theorem 2.2] and for the zero-temperature form [Har, Corollary 2.3], which contains formula (1) of the sheet as its first case and which is used for the numerical bounds. So **item (ii) is settled** in every form of the bounds.
- **Item (i)** (the value for $3\le d<d_0$): the value is now given by the formula that statistical physics predicted, an infimum of explicit finite-dimensional expressions. Each choice of parameters gives a rigorous upper bound, and these bounds converge to $\alpha^*_d$. Together with the lower bounds of [Sal] this even gives an algorithm for $\alpha^*_d$ with certified accuracy (remark after Corollary 12), but no practical one: for $d=3$ still only $0.4361\le\alpha^*_3\le0.45078521$ is certified.
- **Item (iii)** ($\alpha^*_d=\alpha^{(1)}_d$ for $20\le d<d_0$, explicit $d_0$) stays open. By the theorem it is now a purely analytic question: is the infimum in Corollary 12(c) attained at $r=0$ with constant $q$?

*Status word.* I recommend **SOLVED (preprint)**; the condition of the status policy (two independent complete readings without a gap) is met by checks A and B. "Determine the limit" is answered in the same sense as by Parisi's formula for the Sherrington–Kirkpatrick model. The reason why the formula of Coja-Oghlan–Perkins was not counted (no number was derived from it) does not apply: the numerical bounds in the literature are values of the new formula at finite $r$, and they converge to $\alpha^*_d$. If the project wants "value" to mean certified digits, the status should stay PARTIALLY SOLVED with item (ii) moved to the solved part.

### 8. Provenance and reception (22 December 2026)

- [Goe26]: single author; automated assistance disclosed ("done overwhelmingly" by automated systems, "steered by the author", who takes full responsibility). The record on the preprint server says that some parts of the text, but not all, have been checked and understood by a human. Unrefereed.
- [TM]: no named human authors, unrefereed. A formalization of its main theorem (Poisson case) has been announced; it was not used here.
- Versions: version 2 of 17 December is the latest one according to the DOI registry and the author's public repository. No erratum, withdrawal, objection or published human check was found (preprint server, DOI registry, public repository, arXiv listings, web search). For the Poisson models there is an independent proof by D. Panchenko (arXiv:2610.39545).

### 9. Proposed text for the sheet

Status line: "SOLVED (preprint): for every $d\ge3$, $\alpha^*_d$ is given by the hierarchical formula of Mézard and Parisi (Goel \cite{Goe26}; proof checked independently twice by this project). No closed form or precise certified value is known for $3\le d<d_0$."

> \subsection*{Every $d\ge3$: the hierarchical formula (preprint)}
> D.~Goel \cite[Theorem~1.2(iii)]{Goe26} proves for every $d\ge3$ that the $r$-step bounds of \cite[Theorem~3]{LO} are sharp as $r\to\infty$: $\alpha^*_d$ is their infimum over all $r$. This is the formula predicted in statistical physics (``full RSB''). In the form of \cite[Corollary~2.3]{Har} one replaces the constant $\theta$ in (1) by independent random messages $\theta_1,\dots,\theta_d$ with an iterated law (finitely many levels), and the logarithms by logarithms of iterated power means. The preprint is unrefereed (automated assistance disclosed by the author). Its main step uses the method of an unrefereed manuscript without named human authors \cite{MPd}; it also follows from a structure theorem of D.~Panchenko \cite{PanS}. The complete proof was checked independently twice by this project (\texttt{deep\_check\_N197\_A.md}, with a proof in one piece, and \texttt{deep\_check\_N197\_B.md}). The bounds converge to $\alpha^*_d$ from above; the formula gives no lower bound.

"What remains open": (i) precise certified values of $\alpha^*_d$ for small $d$ (for $d=3$ only $0.4361\le\alpha^*_3\le0.45078521$ is known); whether finitely many steps suffice for $3\le d\le19$. (ii) is deleted. (iii) stays.

Bibliography: \[Goe26\] add "version 2 of 17 December 2026, DOI 10.5281/zenodo.25361155". New: \[MPd\] *The Mézard–Parisi formula for diluted spin glasses*, manuscript without named human authors, 23 September 2026, 36 pp.; not refereed. \[PanS\] D. Panchenko, *The Mézard–Parisi ansatz via the Franz–De Sanctis identities*, arXiv:2612.20232 (2026); preprint, automated assistance disclosed by the author.

(Reader B proposes a text with the displayed formula in Harangi's notation. The content is the same; either can be used.)

### 10. Numerical tests (own programs; consistency checks only, no argument depends on them)

- Expansions (1.6), (1.7) for random kernels, $L=2,3$, orders up to 4 and 3: agreement to $10^{-16}$.
- Coefficient sums (1.9), class sums of Proposition 9 and the bound of Lemma 1: exact rational arithmetic, see Section 5, point 2.
- Lemma 3 (i), (ii): equality of the laws by complete enumeration; (2.1) on small graphs.
- Normalization: one-step bound for $d=3$: $0.450860$; Harangi's 2-step example: $0.450789952$ (his value $0.450789952$); the same trial in the functional of Theorem 1.2(iii): $0.45341$, $0.45164$, $0.45104$, $0.45084$ for $\beta=20,60,200,1000$. Corollary 12(c) on 6000 random trials ($d\le4$, two levels): the difference of the two functionals lies in $[0,0.6927]\subset[0,\log2]$. Minimization of the 2-step bound: $0.50000000$ for $d=1,2$; $0.45080998$ for $d=3$ with 2 atoms (as in [Har]).

### 11. Comparison with the other project files (opened after the verdict)

- **`second_check_N197.md`** (21 December; the formula of Coja-Oghlan–Perkins, verdict PARTIALLY SOLVED). No contradiction. It distinguishes three readings of "determine": (1) an exact variational identity, (2) a number or a formula from which the number can be computed, (3) the hierarchical form. It asks for (2) or more. The new theorem gives (3), and (2) in this sense: every finite $r$ gives a computable bound, the bounds converge, and with [Sal] $\alpha^*_d$ is a computable number. This also answers its open point 4 (an algorithm with error bounds) in principle, not in practice. Its open points 1 (precise values) and 3 (one step for $20\le d<d_0$) remain.
- **`sweep2_G.md`** (block N197) lists the statement as an open direction and suggests the route by [Pan3] on the free half-edges. This is the route of Section 6 above. With $\varepsilon N$ free half-edges instead of a slowly growing number it works, and it confirms the theorem.
- **`deep_check_N197_B.md`** (second deep reading, independent, finished 00:38 PT). Same verdict (VALID, no repair), same match, same weak points, same status word. Differences: (a) B compares Harangi's Corollary 2.3 with the soft model with penalty $A=\log\lambda_0$. This is shorter than my first argument and gives more: for every fixed $\lambda_0>1$ the infimum over all steps is at most $\alpha^*_d+\log2/\log\lambda_0$. I checked it and adopted it in Corollary 12(c). (b) B treats general spins and arity in the main step, I treat the hard-core model on graphs. (c) I opened [Jan], B did not. (d) B compared the functional with exact partition functions of small configuration models ($N\le16$); agreement. No difference affects the status.


## Part II. The proof in one piece (independence ratio, graphs)

[Goe26] proves its central Proposition 4.2 by reference to [TM] ("carry over", "apply verbatim"). To test this I wrote out the whole argument for the hard-core model. The strategy is that of [TM] and [Goe26]. Differences: spins are in $\{0,1\}$ and only products of occupied indicators are needed; the upper bound needs no Ruelle cascades; the probing parameters are rational constants. Standard facts used without proof are listed at the end.

### 0. Statement

$d\ge2$ is an integer, $\beta>0$, $\lambda=e^\beta$, $c=1-e^{-2\beta}\in(0,1)$, $B=2\beta$. For a multigraph $G$ on $[N]$ (loops and multiple edges allowed)
$$Z(G)=\sum_{\sigma\in\{0,1\}^N}\lambda^{|\sigma|}\prod_{uv\in E(G)}(1-c\,\sigma_u\sigma_v).$$
Edge factors lie in $[e^{-B},1]$. There are $dN$ half-edges $[N]\times[d]$. For $dN$ even and even $m\le dN$ let $\pi$ be a uniform bijection from $\{1,\dots,dN\}$ onto the half-edges. $G(N,m)$ has the edges $\{\pi(2j-1),\pi(2j)\}$, $j\le(dN-m)/2$; the half-edges $\pi(dN-m+i)$, $1\le i\le m$, stay free and are called *slots*; $\tau_i\in\{0,1\}$ is the spin of the vertex of slot $i$ (different slots may have the same vertex). $G(N,0)$ is the configuration model, $F_N=\mathbb E\log Z(G(N,0))$. $\alpha(G)$ is the maximal size of an independent set (a vertex with a loop belongs to none), and $G_{N,d}$ is the uniform simple $d$-regular graph on $[N]$.

*Trial laws.* $\mathcal M_1=\mathcal P([0,1])$, $\mathcal M_{j+1}=\mathcal P(\mathcal M_j)$. For $r\ge1$, $0<m_1<\dots<m_r<1$, $\zeta\in\mathcal M_{r+1}$ draw independently for each label $1,2,\dots$: $\eta_0\sim\zeta$, $\eta_\ell\sim\eta_{\ell-1}$ $(1\le\ell\le r-1)$, $x\sim\eta_{r-1}$. $\mathcal F_\ell$ is generated by the $\eta_0,\dots,\eta_\ell$ of all labels; $T_rV=V$, $T_{\ell-1}V=(\mathbb E[(T_\ell V)^{m_\ell}|\mathcal F_{\ell-1}])^{1/m_\ell}$. For $r=0$ the $x$ are i.i.d. with law $\zeta\in\mathcal M_1$ and $T_0V=V$. Put
$$\Phi(\zeta,\mathbf m)=\mathbb E\log T_0\Big(1+\lambda\prod_{l=1}^d(1-cx^l)\Big)-\frac d2\,\mathbb E\log T_0(1-cx^1x^2),\qquad I(\beta)=\inf_{r\ge0,\ \zeta,\ \mathbf m}\Phi(\zeta,\mathbf m).$$
This is $\inf_r\Phi^{(d,2,\mathrm{IS})}_r(\beta)$ of [Goe26].

**Theorem A.** $F_N/N\to I(\beta)$ as $N\to\infty$, $dN$ even. (The proof uses only $\lambda\ge1$ and $0<c<1$. So the statement holds for all such $\lambda$, $c$, with $B=\log\frac1{1-c}$ and constants depending on $d,\lambda,c$; this is used in Section 9.)
**Theorem B.** For $d\ge3$: $\alpha(G_{N,d})/N\to\alpha^*_d$ in $L^1$, and $\alpha^*_d\le I(\beta)/\beta\le\alpha^*_d+\frac{\log2}\beta$ for all $\beta>0$. Hence $\alpha^*_d=\inf_{\beta>0}I(\beta)/\beta$.

### 1. Calculus on finite trees

**1.1 Sampling.** Let $L\ge1$ and $0=m_0<m_1<\dots<m_{L-1}<m_L=1$. A path is $(z_0,\dots,z_L)$: the root variable $z_0$ has a fixed law, $z_\ell$ has the conditional law $K_\ell(\cdot|z_0,\dots,z_{\ell-1})$; $\mathcal F_\ell=\sigma(z_0,\dots,z_\ell)$. Let $T$ be a finite rooted tree with labelled leaves, all at depth $L$. The root gets $z_0$; given the values on the path to a vertex of depth $\ell-1$, its children get independent values with law $K_\ell$. $E_T$ is the expectation given the root, $\mathbb E$ includes the root. $D^a$ is the value of a path function $D$ at the leaf $a$. If leaves are deleted, the rest has the law of the smaller tree. Two leaves *split at depth $\ell$* if their last common vertex has depth $\ell$. An internal vertex $v$ has depth $|v|$ and $n_v\ge1$ children.

**1.2 Power means.** For a path function $A$ with $0<\inf A\le\sup A<\infty$ let $Y_L=A$, $Y_{\ell-1}=(\mathbb E[Y_\ell^{m_\ell}|\mathcal F_{\ell-1}])^{1/m_\ell}$. $Y_0(A)$ is monotone in $A$ and homogeneous for $\mathcal F_0$-measurable factors, so
$$|\log Y_0(A)-\log Y_0(A')|\le\|\log A-\log A'\|_\infty.\tag{1.1}$$

**1.3 Insertion.** Let $P_1,\dots,P_{L-1}$ be kernels (priors) and $w(z_0,\dots,z_{L-1},\sigma)>0$ a weight, $\sigma$ in a finite set. Put $X_{L-1}=\log\sum_\sigma w$, $X_{\ell-1}=\frac1{m_\ell}\log\int e^{m_\ell X_\ell}dP_\ell$. The *tilted kernels* are $K_\ell=e^{m_\ell(X_\ell-X_{\ell-1})}P_\ell$ for $\ell<L$ and $K_L\propto w$ on the set of $\sigma$ ($z_L=\sigma$). If $w$ is replaced by $wA$, then by backward induction $X_\ell$ becomes $X_\ell+\log Y_\ell$, so
$$X_0\ \text{becomes}\ X_0+\log Y_0(A),\qquad K_\ell\ \text{becomes}\ (Y_\ell/Y_{\ell-1})^{m_\ell}K_\ell,\tag{1.2}$$
with $Y$ computed from the old $K_\ell$. Multiplying over the edges of $T$: given the root, the new sampling law on $T$ has the density
$$W_T(A)=\prod_{a}A^a\prod_vY_v^{\gamma_v},\qquad\gamma_v=m_{|v|}-n_vm_{|v|+1},\tag{1.3}$$
($a$ over the leaves, $v$ over the internal vertices, $Y_v=Y_{|v|}$ at $v$). $A$ may contain new independent variables attached to the root or to depths $\ell<L$: they are added to the priors, $X$ does not depend on them, so they keep their prior law under $K$.

**1.4 Counting.** Each non-root vertex $u$ occurs with $m_{|u|}$ in the term of its parent. Hence for a tree with $n$ leaves, and for the part below a vertex $u$ of depth $\ell\ge1$ with $q$ leaves below it ($u$ included; also if $u$ is a leaf),
$$\sum_v(-\gamma_v)=n,\quad-\gamma_v>0;\qquad q+\sum_{v\text{ below }u}\gamma_v=m_\ell.\tag{1.4}$$

**1.5 Derivatives.** Let $A=1+\sum_jt_jD_j$ with bounded path functions and $\rho=\sum|t_j|\|D_j\|_\infty<1$. The values of $A$ lie in $|z-1|\le\rho$, hence in the sector $|\arg z|\le\arcsin\rho<\pi/2$. Sectors are convex cones; so for complex $t$ the recursion with principal powers stays in this sector, with $|Y_\ell|\le1+\rho$ and $|Y_\ell|$ bounded below by a constant depending on $\rho,L,\mathbf m$. So all quantities are analytic in $t$ on $\{\rho<1\}$ and bounded on $\{\rho\le\rho_0<1\}$ uniformly in the kernels. For real $t$, $\partial_{t_j}\log Y_v$ is the average of $D_j/A$ over a new path from $v$ with the new kernels. With (1.3): if $C$ is a set of leaves of $T$ and $G$ is a bounded function on $T$ independent of $t$, then
$$\partial_{t_j}E_T\Big[W_T(A)G\prod_{b\in C}\tfrac1{A^b}\Big]=\sum_{a\notin C}E_T\Big[W_T(A)GD_j^a\!\!\prod_{b\in C\cup\{a\}}\!\!\tfrac1{A^b}\Big]+\sum_v\gamma_vE_{T+v}\Big[W_{T+v}(A)GD_j^{\rm new}\!\!\prod_{b\in C\cup\{\rm new\}}\!\!\tfrac1{A^b}\Big],\tag{1.5}$$
where $T+v$ is $T$ with a new leaf, attached at $v$ through a new child.

**1.6 Logarithmic expansion.** Let $Q_k$ be the law of a random tree with leaves $1,\dots,k$: start with one path; if the tree has $n$ leaves, attach leaf $n+1$ at $v$ with probability $-\gamma_v/n$. For $\|D\|_\infty\le1$, $|t|<1$
$$\log Y_0(1+tD)=\sum_{k\ge1}\frac{(-1)^{k-1}t^k}k\,\mathbb E_{Q_k}E_T\prod_{a\le k}D^a.\tag{1.6}$$
*Proof.* The first derivative is $E[W\,D/A]$ on one path. Apply (1.5) $k-1$ times with all leaves in $C$: only new leaves appear, the factors are $\gamma_v=-n\cdot(\text{probability})$, so the $k$-th derivative at $0$ is $(-1)^{k-1}(k-1)!\,\mathbb E_{Q_k}E_T\prod D^a$. $\square$

**1.7 Anchored expansion.** Let $a_*$ be a leaf of $T$ (*anchor*), $H$ a bounded function on $T$, $A=1+\sum_{j\le k}t_jD_j$. By (1.5), starting with $C=\{a_*\}$,
$$\partial_{t_1}\cdots\partial_{t_k}E_T\big[W_T(A)H/A^{a_*}\big]\Big|_{t=0}=\sum_\omega c_\omega E_{T_\omega}\Big[H\prod_{j\le k}D_j^{a_j(\omega)}\Big].\tag{1.7}$$
The sum runs over all *histories* $\omega$: the colours $1,\dots,k$ are placed one after the other; colour $j$ goes either to a leaf of $T$ that is not $a_*$ and not yet used (factor 1), or to a new leaf attached at an internal vertex $v$ of the current tree (factor $\gamma_v$ of the current tree). The current tree contains all leaves of $T$ and all new leaves. $c_\omega$ is the product of the factors, $a_j(\omega)$ the leaf with colour $j$, $T_\omega$ the final tree.

**1.8 Sums of factors.** *Reference leaves* are the anchor and the leaves coloured so far. Suppose that the splitting depths of the next colour with all reference leaves are prescribed (consistently), and let $\ell$ be the largest one. Then the path of the new colour must pass a certain vertex $v$ of depth $\ell$ on a reference path and leave it through a child without reference leaves below it, and this is sufficient. If $j$ children of $v$ have reference leaves below them, the sum of the factors of all admissible choices is
$$m_\ell-jm_{\ell+1}.\tag{1.8}$$
*Proof.* Let $v$ have $n$ children. A new leaf at $v$ has the factor $m_\ell-nm_{\ell+1}$. Below each of the $n-j$ other children all leaves are unused leaves of $T$ (new leaves are coloured at once); the choices below such a child are these leaves (factor 1) and new leaves at the internal vertices, in total $m_{\ell+1}$ by (1.4). $\square$

So if the shape $S^*$ of the tree spanned by anchor and colours is prescribed, then for every old tree $T$ the sum of $c_\omega$ over the histories that realize $S^*$ is
$$\kappa(S^*)=\prod_v\prod_{j=1}^{n_v-1}(m_{|v|}-jm_{|v|+1})\qquad(v\text{ over the branching vertices of }S^*),\tag{1.9}$$
and after an admissible placement of the first colours the sum over the others is the product of the remaining factors.

**From now on, except in Section 2, $m_\ell=\ell/L$ and $\delta=1/L$.** Then $\gamma_v=-\delta$ if $n_v=1$, and the factor $j=1$ in (1.9) is $-\delta$.

**Lemma 1.** Let $T$ have $q$ leaves, let $S^*$ be a shape for the anchor and $k$ colours, and let $b$ branching vertices of $S^*$ have depths at which $T$ has no branching vertex. Then $\sum|c_\omega|\le C(q,k)\delta^b$, the sum over the histories that realize $S^*$. If these depths are $\ge\eta L$ and $J$ is the product of the factors in (1.9) of these $b$ vertices, then $\sum|c_\omega|\le C(q,k,\eta)|J|$.

*Proof.* If the current tree has $n\le q+k$ leaves, then by (1.4) the absolute factors of one step have sum $\le2n$. At a given depth there are at most $n$ vertices, so the choices "new leaf at a vertex with one child at this depth" have sum $\le n\delta$. In a history realizing $S^*$ each of the $b$ vertices is not branching in $T$; the step that makes it branching attaches a new leaf at a vertex with one child. Different vertices belong to different steps. Fix the assignment of the $b$ vertices to steps (at most $k!$ possibilities), forget all other conditions and multiply the bounds. For the second claim: the factor $j=1$ is $-\delta$, for $j\ge2$ it is at least $(j-1)m_{|v|}\ge\eta$ in absolute value. $\square$

A shape is *$\eta$-regular* if its branching depths lie in $(\eta L,(1-\eta)L)$ and differ pairwise by more than $\eta L$. (One leaf: always.)

**Lemma 2.** $Q_k(\text{not }\eta\text{-regular})\le C_k(\eta+\delta)$; every given labelled tree with $b$ branching vertices has $Q_k$-probability at most $\delta^b$; the tree spanned by some leaves of an $\eta$-regular tree is $\eta$-regular.

*Proof.* A new branching vertex arises only from a vertex with one child, with probability $\delta/n$ per vertex, so with probability $\le\delta$ at a given depth. At each step at most $C_k(\eta L+1)$ depths are forbidden. A labelled tree determines the choices that lead to it. $\square$

### 2. Upper bound

Fix $r\ge0$, $\zeta$, $\mathbf m$ and use Section 1 with $L=r+1$ and these $m_\ell$. For $E,S\ge0$, $2E+S\le dN$, choose at random (uniformly) $E$ disjoint pairs and $S$ further single half-edges $w_1,\dots,w_S$; $U$ is the set of the $R=dN-2E-S$ unused ones. Let $F(E,S)$ be the expected root logarithm $\mathbb EX_0$ for the weight $\lambda^{|\sigma|}\prod_{\rm pairs}(1-c\sigma\sigma')\prod_{j\le S}(1-cx^j\sigma_{w_j})$ with new labels $x^1,\dots,x^S$, whose variables $\eta_\ell$ are attached to depth $\ell<r$ and $x$ to depth $r=L-1$ (for $r=0$ the $x$ belong to the root).

(a) $F(\frac{dN}2,0)=F_N$; $F(0,dN)=N\,\mathbb E\log T_0(1+\lambda\prod_{l\le d}(1-cx^l))$, because the weight factorizes over the vertices and power means factorize over independent groups of labels. By (1.1) $|F(E,S)-F(E',S')|\le B(|E-E'|+|S-S'|)$.

(b) Put $E_*=\mathbb E\log T_0(1-cx^1x^2)\le0$. If $R\ge2$, then
$$\tfrac12\big(F(E+1,S)-F(E,S)\big)-\big(F(E,S+1)-F(E,S)\big)\le-\tfrac12E_*+\tfrac B{2R}.\tag{2.1}$$
*Proof.* By (1.2) the two differences are $\mathbb E\log Y_0(1-c\sigma_w\sigma_{w'})$ and $\mathbb E\log Y_0(1-cx\sigma_w)$, $(w,w')$ a uniform pair of different elements of $U$; also $E_*=\mathbb E\log Y_0(1-cx^1x^2)$ for new labels. Independent uniform $w,w'\in U$ change the first one by at most $B/R$. Then apply (1.6) with $t=c$ and $D=-\sigma_w\sigma_{w'}$, $-x\sigma_w$, $-x^1x^2$; the law $Q_k$ is the same in the three cases, and new labels keep their prior law and are independent of the old variables. With $X_T=R^{-1}\sum_{w\in U}\prod_a\sigma^a_w$ and the number $y_T=\mathbb E\prod_ax^a$ (one label sampled on $T$),
$$\tfrac12\mathbb E\log Y_0(1-c\sigma_w\sigma_{w'})-\mathbb E\log Y_0(1-cx\sigma_w)+\tfrac12E_*=-\sum_k\frac{c^k}k\,\mathbb E_{Q_k}\mathbb E\,\tfrac12(X_T-y_T)^2\le0.\ \square$$

(c) Start at $(E,S)=(0,dN-L_0)$, $L_0=\lceil(dN)^{2/3}\rceil$. In each step $S$ decreases by 1 and, with probability $\frac12$, $E$ increases by 1. Then $R$ is a simple symmetric random walk started at $L_0$. Stop when $S=0$ (after $dN-L_0$ steps) or when $R<L_0/2$; the second case has probability $\le2\exp(-L_0^2/(8dN))$. By (2.1), applied at $(E,S-1)$, each step changes $F$ in the mean by at most $-\frac12E_*+B/L_0\ge0$, and there are at most $dN$ steps. If $S=0$ at the end, then $|F(E,0)-F_N|\le BR/2$ and $\mathbb ER\le L_0+\sqrt{dN}$; in the second case $|F(E,S)-F_N|\le2BdN$, which is multiplied by an exponentially small probability. With (a): $F_N\le F(0,dN)-\frac{dN}2E_*+O(N^{2/3})$. Hence $\limsup F_N/N\le\Phi(\zeta,\mathbf m)$, and $\limsup F_N/N\le I(\beta)$.

### 3. The reservoir

Let $L\ge2$. A *type* $\nu$ consists of a number of marks with depths in $\{1,\dots,L-1\}$, two functions $g,g_0$ of the marks with values in $\mathbb Q\cap[-1,1]$, a choice $F(\tau)=1$ or $F(\tau)=\tau$, and rational numbers $t\in(0,\frac14]$, $u_0\in(0,\frac1{16}]$. There are countably many types; fix $c_\nu>0$, $\sum c_\nu=1$. Let $\mathbf u=(u_\nu)$, $u_\nu\in I_\nu=[u_0,2u_0]$, and let $\mathbf P$ be the product of the uniform laws on the $I_\nu$. A factor of type $\nu$ at slot $i$ is
$$\psi=1+t\,g(\xi)\tau_i+u_\nu g_0(\xi)F(\tau_i)\in[\tfrac12,\tfrac32],\tag{3.1}$$
$\xi$ independent random signs, each attached to its depth. For $\Lambda>0$ and $m\ge1$ put on $G(N,m)$ independently for each $\nu$ a Poisson$(c_\nu\Lambda)$ number $M_\nu$ of factors of type $\nu$, each at an independent uniform slot in $\{1,\dots,m\}$. The weight is $w(\sigma)=\lambda^{|\sigma|}\prod_{\rm edges}(1-c\sigma\sigma')\prod_{\rm factors}\psi$; the root variable consists of $\pi$ and of the numbers, types and slots of the factors. Let $P(N,m)=P(N,m;L,\Lambda,\mathbf u)=\mathbb EX_0$. By (1.1)
$$|P(N,m)-F_N|\le\tfrac12Bm+\Lambda\log2.\tag{3.2}$$

**Lemma 3.** Let $m'\ge2$ be even, $m=m'+2d\le dN$, $\Lambda\le m'$. Let
$$A_s=\prod_{a=1}^2\Big(1+\lambda\prod_{l=1}^d(1-c\tau_{\kappa(a,l)})\Big),\qquad A_b=\prod_{l=1}^d(1-c\,\tau_{\kappa'(l,1)}\tau_{\kappa'(l,2)})$$
with i.i.d. uniform $\kappa,\kappa'\in\{1,\dots,m\}$, independent of everything else. With $Y_0$ computed from the tilted kernels of $G(N,m)$
$$P(N+2,m')-P(N,m')=\mathbb E\log Y_0(A_s)-\mathbb E\log Y_0(A_b)+\varrho,\qquad|\varrho|\le C(d,\beta)\Big(\frac{m'}N+\frac\Lambda{m'}+\frac1{m'}\Big).$$

*Proof.* Let $P'$ and $Y_0'$ refer to $G(N,m)$ with factors only on the slots $1,\dots,m'$ (same $\Lambda$). (i) Joining the slots $m'+1,\dots,m$ in $d$ pairs gives, in law, $G(N,m')$ (all half-edges are in uniform position). By (1.2) $P(N,m')-P'=\mathbb E\log Y_0'(A_b')$, where $A_b'$ is $A_b$ for these slots.
(ii) Add two vertices and join their $2d$ half-edges to the slots $m'+1,\dots,m$. The result has the law of $G(N+2,m')$ given the event $\mathcal E$ that no new half-edge is free and no two new half-edges are joined: given the positions of the new half-edges, all others are in uniform position. So $P(N+2,m'|\mathcal E)-P'=\mathbb E\log Y_0'(A_s')$.
(iii) $\mathbb P(\mathcal E^c)\le\frac{2m'}{N+2}+\binom{2d}2\frac1{d(N+2)-1}\le C\frac{m'}N$. Couple the positions $Q$ of the new half-edges in $G(N+2,m')$ with $Q_0\sim(Q|\mathcal E)$ so that $\mathbb P(Q\ne Q_0)=\mathbb P(\mathcal E^c)$, and the other half-edges so that they agree outside the at most $4d$ positions in $Q\cup Q_0$. If $Q\ne Q_0$, at most $4d$ edges change, and at most $2d$ slots (those in $Q$; $Q_0$ contains none). The numbers of factors on these slots are independent of $(Q,Q_0)$ and have mean $\Lambda/m'$. So $|P(N+2,m')-P(N+2,m'|\mathcal E)|\le\mathbb P(\mathcal E^c)(4dB+4d\log2\cdot\Lambda/m')$.
(iv) Passing from factors on $\{1,\dots,m'\}$ to factors on $\{1,\dots,m\}$ changes in the mean at most $2\Lambda\cdot2d/m$ factors, and each one changes $\log Y_0'$ by at most $2\log2$.
(v) The law of $G(N,m)$ with factors on all slots is invariant under permutations of the slots. So the slots $m'+1,\dots,m$ can be replaced by a uniform sample without replacement, and then by independent uniform slots at the cost $C/m$. $\square$

**Lemma 4.** Let $f_*$ be the $\liminf$ of $F_N/N$ along one residue class of $N$ modulo 2 (with $dN$ even), $0<\varepsilon<\frac1{10}$. There are infinitely many $k_0$ such that for every $L$, with $m'=2\lfloor\varepsilon k_0\rfloor$ and $\Lambda=k_0^{3/4}$, some $N\in[2k_0,4k_0]$ in this class satisfies
$$\int\tfrac12\big(P(N+2,m')-P(N,m')\big)\,\mathbf P(d\mathbf u)\le f_*+(1+B)\varepsilon+k_0^{-1/4}.$$

*Proof.* Let $N_k=r_0+2k$, $b_k=F_{N_k}$. Steps (i)–(iii) without factors and with $m'=0$ (then $\mathbb P(\mathcal E^c)\le C/N$) give $|b_{k+1}-b_k|\le C$. If $b_k/N_k$ is close to $f_*$ and $k_0=\lfloor k/2\rfloor$, then $b_{2k_0}\le4k_0f_*+o(k_0)$, while $b_{k_0}\ge2k_0f_*-o(k_0)$. So $b_{2k_0}-b_{k_0}\le2k_0(f_*+\varepsilon)$ for infinitely many $k_0\ge1/\varepsilon$; these $k_0$ do not depend on $L$. For fixed $m',\Lambda$ the sum of $\frac12(P(N_k+2,m')-P(N_k,m'))$ over $k_0\le k<2k_0$ telescopes, and by (3.2) it is at most $\frac12(b_{2k_0}-b_{k_0})+\frac12Bm'+\Lambda\log2\le k_0(f_*+\varepsilon+B\varepsilon)+k_0^{3/4}$. Average over $\mathbf u$ and over $k$. $\square$

The point of Lemma 4 is that $m'\approx\varepsilon N$ free half-edges are present on the whole block, although they cost only $O(\varepsilon)$ per vertex.

### 4. Concentration of the scores

On $G(N,m)$ let $D_\nu=\sum g_0F(\tau)/\psi$, the sum over the factors of type $\nu$. $\langle\cdot\rangle$ is the expectation along one path with the tilted kernels, given the root. Put $e_\nu(\mathbf u)=(c_\nu\Lambda)^{-1}\,\mathbb E\langle|D_\nu-\mathbb E\langle D_\nu\rangle|\rangle$.

**Lemma 5.** Fix $L,\varepsilon,\nu$. If $N\to\infty$, $m\ge\varepsilon N/4$ and $\frac14N^{3/4}\le\Lambda\le N^{3/4}$, then $\int e_\nu\,d\mathbf P\to0$.

*Proof.* Fix $u_{\nu'}$, $\nu'\ne\nu$; write $u=u_\nu\in I=I_\nu$, $D=D_\nu$, $M=M_\nu$. All bounds are uniform in the other parameters. For $u\in[\frac{u_0}2,3u_0]$ still $\psi\in[\frac12,\frac32]$, so $|D|\le2M$, $-4M\le\partial_uD\le0$, and $D=\partial_u\log w$. Differentiating the recursion twice gives $X_0'=\langle D\rangle$ and, with $D_\ell=\langle D|\mathcal F_\ell\rangle$,
$$X_0''=\langle\partial_uD\rangle+\sum_{\ell=1}^Lm_\ell\langle(D_\ell-D_{\ell-1})^2\rangle\ge\delta\langle(D-\langle D\rangle)^2\rangle-4M.$$
*Along the path:* integrating over $I$, $\int_I\langle(D-\langle D\rangle)^2\rangle du\le8LM$. So the contribution of $|D-\langle D\rangle|$ to $\int e_\nu$ is $O((L/\Lambda)^{1/2})$, with a constant depending on $\nu$.
*Over the root:* $G(u)=X_0(u)+2Mu^2$ is convex. *Claim:* $\mathrm{Var}\,G(u)\le C(N+\Lambda\log N)(1+\Lambda/m)$. Let $\mathcal W$ be the list of the numbers, types and slots of all factors, and let $n(p)$ be the number of factors on the slot at position $p\in\{1,\dots,dN\}$ of $\pi$ ($0$ if $p\le dN-m$). Given $\mathcal W$, reveal $\pi(1),\pi(2),\dots$ successively and let $\Delta_p$ be the martingale differences of $G$. If $p'$ is uniform in $\{p,\dots,dN\}$, independent of $\pi$, then $\pi\circ(p\,p')$ has, given $\pi(1),\dots,\pi(p-1)$, the same law as $\pi$ and is independent of $\pi(p)$. The transposition changes at most two edges and the vertices of the slots at $p$ and $p'$. Hence $|\Delta_p|\le2B+2\log2\,(n(p)+\bar n(p))$, $\bar n(p)$ the mean of $n(\cdot)$ over $\{p,\dots,dN\}$, and
$$\mathrm{Var}(G|\mathcal W)\le12B^2dN+C\sum_p\big(n(p)^2+\bar n(p)^2\big)\le C\Big(N+\log N\sum_pn(p)^2\Big),$$
since $\bar n(p)^2\le\frac1{dN-p+1}\sum_{p'\ge p}n(p')^2$. The numbers of factors at the $m$ slots are independent Poisson$(\Lambda/m)$ variables, so $\mathbb E\sum_pn(p)^2=\Lambda+\Lambda^2/m$. $\mathbb E[G|\mathcal W]$ is a function of independent Poisson numbers (factors of type $\nu'$ at slot $i$) with total mean $\Lambda$, and one more factor changes it by at most $\log2+2u^2\le1$; so its variance is at most $\Lambda$ (Efron–Stein inequality). This proves the claim, so $\mathrm{Var}\,G(u)\le C_\varepsilon N$.
Let $\bar G=\mathbb EG$, $Z=G-\bar G$, $\rho=N^{-1/8}\le u_0/2$. By convexity
$$|G'(u)-\bar G'(u)|\le\rho^{-1}\big(|Z(u-\rho)|+2|Z(u)|+|Z(u+\rho)|\big)+\bar G'(u+\rho)-\bar G'(u-\rho),$$
and $\int_I(\bar G'(u+\rho)-\bar G'(u-\rho))du\le4\rho\sup|\bar G'|\le C\rho c_\nu\Lambda$. So $\frac1{c_\nu\Lambda}\int_I\mathbb E|G'-\bar G'|du\le C(\sqrt N/(\rho\Lambda)+\rho)=O(N^{-1/8})$. Finally $\langle D\rangle=G'-4Mu$ and $\mathbb E|M-\mathbb EM|\le(c_\nu\Lambda)^{1/2}$. $\square$

### 5. The sequence and the identities

Fix a residue class with its $f_*$, and $\varepsilon$, $L$. There are $N_n\to\infty$, $m_n'$, $m_n=m_n'+2d$, $\Lambda_n$ and parameter vectors $\mathbf u_n$ such that
$$\tfrac12\big(P(N_n+2,m_n')-P(N_n,m_n')\big)\le f_*+(2+B)\varepsilon,\qquad e_\nu\to0\text{ in }G(N_n,m_n)\text{ for every type }\nu.\tag{5.1}$$
Indeed, take the $N$ of Lemma 4. By Lemma 3 the increments are bounded by a constant. By Lemma 5 and Markov's inequality, for every $n$ the set of $\mathbf u$ with $e_\nu(\mathbf u)\le\frac1n$ for the first $n$ types has $\mathbf P$-measure $\ge1-\frac1n$ if $N$ is large. On this set the mean increment is at most $f_*+(1+B)\varepsilon+o(1)$. By construction $\frac\varepsilon4N_n\le m_n'\le\varepsilon N_n$ and $\frac14N_n^{3/4}\le\Lambda_n\le N_n^{3/4}$. The sequence depends on $L$ and $\varepsilon$.

From now on everything refers to $G(N_n,m_n)$ with its tilted kernels, $m=m_n$. For a set $S$ of leaves of a sampled tree let $R_S=\frac1m\sum_{i\le m}\prod_{a\in S}\tau_i^a$.

**Proposition 6.** Let $T$ be a tree, $a_*$ a leaf, $f$ a polynomial in the $R_S$, $S\subset$ leaves of $T$; let $F\in\{1,\tau\}$, $k\ge0$, and let $S^*$ be a shape for the anchor and $k$ colours. Then for $n\to\infty$
$$\sum_{\omega}c_\omega\mathbb E[fR_\omega]-\mathbb E[f]\sum_{\omega'}c_{\omega'}\mathbb E[R_{\omega'}]\to0,\qquad R_\omega=\frac1m\sum_{i\le m}F(\tau_i^{a_*})\prod_{j\le k}\tau_i^{a_j(\omega)}.\tag{5.2}$$
Here $\omega$ runs over the histories on $T$ that realize $S^*$, and $\omega'$ over those that start with the single path $a_*$.

*Proof.* Fix marks, $g$, $g_0$, $F$. For $|t|+|u|\le\frac12$ let $A=1+tg(\xi)\tau_\kappa+ug_0(\xi)F(\tau_\kappa)$ with a new uniform slot $\kappa$ and new marks, $\mathcal J_T(t,u)=\mathbb E[W_T(A)f\,(g_0F)^{a_*}/A^{a_*}]$ and $\mathcal H_n(t,u)=\mathcal J_T(t,u)-\mathbb E[f]\,\mathcal J_{\{a_*\}}(t,u)$ (in the second term the test is $1$).
(i) Let $\nu$ be the type with these data and with $t,u_0$. Mecke's formula for the Poisson number of factors of type $\nu$ says that $\mathbb E[fD_\nu^{a_*}]$ is $c_\nu\Lambda$ times the expectation in which one more factor $A$ (with $u=u_\nu$) is added; by (1.3) $\mathbb E[fD_\nu^{a_*}]=c_\nu\Lambda\,\mathcal J_T(t,u_\nu)$, with the unchanged law of $G(N_n,m_n)$ and all its factors. Hence $|\mathcal H_n(t,u_\nu)|=\frac1{c_\nu\Lambda}|\mathbb E[f(D_\nu^{a_*}-\mathbb E\langle D_\nu\rangle)]|\le\|f\|_\infty e_\nu\to0$.
(ii) By 1.5, $|\mathcal H_n(t,u)-\mathcal H_n(t,0)|\le C|u|$ with $C$ independent of $n$. So $\limsup_n|\mathcal H_n(t,0)|\le2Cu_0$. The function $\mathcal H_n(\cdot,0)$ does not depend on $u_0$, and $u_0$ is arbitrary. So $\mathcal H_n(t,0)\to0$ for all rational $t\in(0,\frac14]$. These functions are analytic and uniformly bounded in $|t|<\frac12$, so all their Taylor coefficients at $0$ tend to $0$ (Montel, identity theorem).
(iii) By (1.7), $k!\,[t^k]\mathcal J_T(t,0)=\sum_\omega c_\omega\,\mathbb E[fR_\omega]\,\mathbb E_\xi[g_0^{a_*}\prod_jg^{a_j(\omega)}]$, the sum over all histories. This is the diagonal of a symmetric $k$-linear form in $g$. By polarization (with the functions $\frac1k\sum\pm g_j$, which belong to types) the statement of (ii) holds with different functions: with $\prod_jg_j^{a_j(\omega)}$ instead of $\prod_jg^{a_j(\omega)}$, for all $g_0,\dots,g_k$ depending on finitely many common marks.
(iv) For two different leaves with colours $j,j'$ ($0$ = anchor) and a depth $1\le\ell\le L-1$ take a separate mark $\xi$ at depth $\ell$ and give the factor $\xi$ to $g_j$ and $g_{j'}$. In the mean over $\xi$ this gives $\mathbf 1\{$the two leaves have the same vertex at depth $\ell\}$. Differences of these indicators for $\ell$ and $\ell+1$ (the indicator is $1$ for $\ell=0$ and $0$ for $\ell=L$) are the indicators "split at depth $\ell$". Products and sums select the histories that realize $S^*$. For $k=0$ take $g=0$, $g_0=1$. $\square$

### 6. Decorrelation

For $x,y\in\mathbb R^m$ let $x\cdot y=\frac1m\sum x_iy_i$, $\|x\|^2=x\cdot x$. A *shape* $S$ is a finite tree with labelled leaves; $e(S)$ is the depth of its first branching vertex. For a sampled copy of $S$ let $A_S=(\prod_{a\in S}\tau^a_i)_{i\le m}\in\{0,1\}^m$, so $R_S=\mathbf 1\cdot A_S$. For $\ell\le e(S)$ ($\ell\le L-1$ if $S$ has one leaf) let $\mu_{\ell,S}=\mathbb E[A_S|\mathcal F_\ell]\in[0,1]^m$, a function of the initial path down to depth $\ell$, and
$$v(S,\ell)=\frac1{m^2}\,\mathbb E\sum_{i,i'}\mathrm{Cov}(A_{S,i},A_{S,i'}|\mathcal F_\ell)^2\in[0,1].$$
If $S$ branches first at depth $e$ into the shapes $S_1,\dots,S_q$, then $\mu_{e,S}=\prod_l\mu_{e,S_l}$ (entrywise). Put $p(S)=\sum_lv(S_l,e)^{1/4}$.

**Lemma 7.** (a) If $b\in[-1,1]^m$ is conditionally independent of $A_S$ given $\mathcal F_\ell$, then $\|(A_S-\mu_{\ell,S})\cdot b\|_{L^2}\le v(S,\ell)^{1/4}$. (b) If $b\in[-1,1]^m$ is conditionally independent of the sampled copy of $S$ given $\mathcal F_e$, $e=e(S)$, then $\|(A_S-\mu_{e,S})\cdot b\|_{L^2}\le p(S)$. (c) If the bounded vectors $X,Y,Z$ are conditionally i.i.d. given a $\sigma$-field, with conditional covariance matrix $\Gamma$, then $\mathbb E(X\cdot Y-X\cdot Z)^2\ge\frac2{m^2}\mathbb E\sum\Gamma_{ii'}^2$.

*Proof.* (a) The conditional second moment is $m^{-2}\sum\Gamma_{ii'}b_ib_{i'}\le(m^{-2}\sum\Gamma_{ii'}^2)^{1/2}$. (b) Replace $A_{S_l}$ by $\mu_{e,S_l}$ one after the other and use (a); the other factors are conditionally independent of $A_{S_l}$. (c) The conditional expectation is $\frac2{m^2}\mathrm{tr}((\Gamma+\mu\mu^T)\Gamma)$, $\mu$ the conditional mean. $\square$

*Averages over depths.* For a function $z\ge0$ of the branching depths of a topology (possibly with one more depth $\ell<e(S)$, for which the same conditions of regularity are required) let $\mathcal A_\eta z=L^{-q}\sum z$, the sum over the $\eta$-regular values, where $q$ is the number of all averaged depths ($\ell$ included). The total mass is $\le1$, so $\mathcal A_\eta z^\gamma\le(\mathcal A_\eta z)^\gamma$ for $0<\gamma\le1$. If $z$ depends only on some of the depths, summing over the others costs a power of $L$ that the normalization cancels. A shift of some depths by $1$ maps $\eta$-regular values injectively to $\frac\eta2$-regular ones if $L\ge L_0(\eta)$.

**Lemma 8.** Let $L\ge L_0(\eta)$ and let $S'$ be the shape $S$ with some of its branching depths increased by $1$. Then $\mathcal A_\eta\,\mathbb E\|\mu_{\ell,S'}-\mu_{\ell,S}\|^2\le C/L$ for every $\ell\le e(S)$ (fixed, averaged, or a function of the depths), and $\mathcal A_\eta\,\mathbb E\|\mu_{\ell+1,S}-\mu_{\ell,S}\|^2\le1/L$ if $\ell$ is one of the averaged depths. $C$ depends only on the number of leaves.

*Proof.* For fixed branching depths $\ell\mapsto\mu_{\ell,S}$ is a martingale with values in $[0,1]^m$, so $\sum_\ell\mathbb E\|\mu_{\ell+1,S}-\mu_{\ell,S}\|^2\le1$. This is the second claim. Let one vertex of depth $q$, with child shapes $W_1,\dots,W_j$, be moved to depth $q+1$. The conditional mean at depth $q$ changes from $\prod_l\mu_{q,W_l}$ to $\mathbb E[\prod_l\mu_{q+1,W_l}|\mathcal F_q]$; by Jensen's inequality the mean square of the difference is at most $j\sum_l\mathbb E\|\mu_{q+1,W_l}-\mu_{q,W_l}\|^2$, and the sum over $q$ is at most $j^2$. Passing to smaller depths means taking conditional expectations and multiplying by entries in $[0,1]$, which does not increase the norm. Several vertices are moved one after the other; the intermediate shapes are $\frac\eta2$-regular and have the same topology. $\square$

**Proposition 9.** Let $V_k(\eta,L)$ be the maximum over the topologies $S$ with at most $k$ leaves of $\limsup_n\mathcal A_\eta v(S,\ell)$ (average over the branching depths of $S$ and over $\ell<e(S)$; for one leaf over $\ell$). Then $V_k(\eta,L)\to0$ as $L\to\infty$, for all $k$ and $\eta>0$.

*Proof.* *One leaf.* Let $T$ have two leaves $1,2$ splitting at depth $\ell$; anchor $1$, $F=\tau$, one colour that splits from the anchor at depth $\ell$; $f=R_{12}=:X$. The colour can be placed on leaf $2$ (factor $1$, $R_\omega=X$), on a new leaf at depth $\ell$ (factor $m_\ell-2m_{\ell+1}=-(\ell+2)\delta=:-c_\ell$), or on a new leaf attached at depth $h$, $\ell<h<L$, to the path of leaf $2$ (factor $-\delta=:-c_h$); in the last two cases let $X_h$ be the value of $R_\omega$, $\ell\le h<L$. All $X_h$ have the law of $X$, $\sum c_h=1+\delta$, and for the single path the sum of the factors is $-\delta$. So (5.2) reads $\mathbb EX^2-\sum c_h\mathbb E[XX_h]+\delta(\mathbb EX)^2=o(1)$, that is
$$\tfrac12\sum_hc_h\,\mathbb E(X-X_h)^2=\delta\,\mathrm{Var}X+o(1).$$
For $h=\ell$ the three spin vectors are conditionally i.i.d. given $\mathcal F_\ell$, and $c_\ell\ge\eta$. By Lemma 7(c) $v(S,\ell)\le\delta/\eta+o(1)$.

*Induction step.* Let $S$ have $k\ge2$ leaves, $e=e(S)$, $s<e$, all depths ($s$ included) $\eta$-regular, $L$ large. Let $S^+$ be $S$ with all branching depths increased by $1$. The old tree $T$ consists of two copies I, II of $S$ (with the same depths) whose stems split at depth $s$; $f=A_I\cdot A_{II}$ is an overlap of $T$. The anchor is a leaf of I, $F=\tau$. The prescribed shape $S^*$ consists of two copies I$'$, II$'$ of $S^+$ whose stems split at depth $s$; the anchor has in I$'$ the same label as in I. First the other leaves of I$'$ are coloured, then those of II$'$. By (1.9) the sum of all factors is $-\delta J$ with $J=\kappa(S^+)^2$, on $T$ as well as for the single path. The $2b$ branching vertices of I$'$ and II$'$ have depths that do not occur as branching depths in $T$ (regularity). So by Lemma 1
$$\sum_\omega|c_\omega|\le C|J|.\tag{6.1}$$
*Projection.* In every history the tree spanned by anchor and colours has the sampling law of $S^*$, and $R_\omega=A_{I'}\cdot A_{II'}$. Let $\alpha$ be the function $\prod_l\mu_{e,S_l}=\mu_{e,S}$ of a path down to depth $e$, and let $\alpha',\beta'$ be its values at the vertices of depth $e$ on the stems of I$'$ and II$'$. Then
$$\|R_\omega-\alpha'\cdot\beta'\|_{L^2}\le2p(S^+)+\chi(S),\quad \chi(S)=2\sum_l\Big[\big(\mathbb E\|\mu_{e+1,S_l^+}-\mu_{e+1,S_l}\|^2\big)^{1/2}+\big(\mathbb E\|\mu_{e+1,S_l}-\mu_{e,S_l}\|^2\big)^{1/2}\Big].\tag{6.2}$$
(Lemma 7(b) for $S^+$, which branches first at $e+1$, on both sides; then change the vectors. This uses only the law of one copy, so the bound is the same for all $\omega$.) By Lemma 8 $\mathcal A_\eta \chi(S)^2\le C/L$. Since I$'$ contains the anchor, its stem is the stem of I down to depth $e$; so $\alpha'$ is the value $\alpha_I$ on I.
*Classes.* The colours of I$'$ do not change stem II nor the number $2$ of children at the vertex of depth $s$. The first colour of II$'$ has to split from all reference leaves at depth $s$. It can be a new leaf at this vertex (factor $-(s+2)\delta=:-c_s$); or a new leaf attached at depth $h$, $s<h<e$, to stem II (factor $-\delta=:-c_h$); or its path follows stem II down to depth $e$. All factors together have the sum $-\delta$ by (1.8), and $\sum_{h=s}^{e-1}c_h=(e+1)\delta$; so the choices of the third kind have the sum $e\delta$. The later colours of II$'$ follow the first one down to depth $e+1$. The sums over the colours of I$'$ and over the later colours of II$'$ are $\kappa(S^+)$ each. In the class $h<e$, $\beta'$ is the value $\beta_h$ of the function $\alpha$ on a new branch that leaves stem II at depth $h$; in the third class it is the value $\beta$ on stem II. The joint law of the values on $T$ and on this branch depends only on the class. So (5.2), (6.1), (6.2) give after division by $J$ (with $e\delta=\sum c_h-\delta$)
$$\sum_{h=s}^{e-1}c_h\,\mathbb E\big[f(\alpha_I\cdot\beta-\alpha_I\cdot\beta_h)\big]=\delta\big(\mathbb E[f(\alpha_I\cdot\beta)]-\mathbb E[f]\,\mathbb E[R_{\omega'}]\big)+\varrho,\qquad|\varrho|\le C\big(p(S^+)+\chi(S)\big)+o(1),\tag{6.3}$$
$C=C(k,\eta)$.
($\mathbb E[R_{\omega'}]$ is the same for all $\omega'$; $o(1)$ for $n\to\infty$ at fixed $L$ and fixed depths.)
*Conclusion.* By Lemma 7(b) $\|f-\alpha_I\cdot\beta\|_{L^2}\le2p(S)$. Replacing $f$ by $\alpha_I\cdot\beta$ on the left of (6.3) costs at most $2p(S)$. The pairs $(\alpha_I,\beta_h)$ and $(\alpha_I,\beta)$ have the same law, so $\mathbb E[(\alpha_I\cdot\beta)(\alpha_I\cdot\beta-\alpha_I\cdot\beta_h)]=\frac12\mathbb E(\alpha_I\cdot\beta-\alpha_I\cdot\beta_h)^2\ge0$. Keep only $h=s$, where $c_s\ge\eta$:
$$\mathbb E(\alpha_I\cdot\beta-\alpha_I\cdot\beta_s)^2\le C\big(\delta+p(S)+p(S^+)+\chi(S)\big)+o(1).$$
$\alpha_I,\beta,\beta_s$ belong to three stems that are conditionally independent given $\mathcal F_s$. Take three copies $A_1,A_2,A_3$ of $A_S$ on such stems. By Lemma 7(b) $A_1\cdot A_2-A_1\cdot A_3$ differs from $\alpha_I\cdot\beta-\alpha_I\cdot\beta_s$ in $L^2$ by at most $4p(S)$, so by Lemma 7(c), since $p(S)\le k$,
$$v(S,s)\le C\big(\delta+p(S)+p(S^+)+\chi(S)\big)+o(1).$$
Now average over all depths. $p(S)$ and $p(S^+)$ contain only shapes with fewer than $k$ leaves, at depths that are $\frac\eta2$-regular. So $V_k(\eta,L)\le C_{k,\eta}(L^{-1/2}+V_{k-1}(\frac\eta2,L)^{1/4})$ for $L\ge L_0(k,\eta)$, and the claim follows by induction. $\square$

**Proposition 10.** For every topology $S$ and $\eta>0$: $\lim_{L\to\infty}\limsup_{n\to\infty}\mathcal A_\eta\mathrm{Var}(R_S)=0$ (average over the branching depths of $S$; for one leaf $\mathrm{Var}R_S\to0$ for every $L$).

*Proof.* One leaf: (5.2) with $k=0$, $F=\tau$, $f=R_S$. Let $S$ have at least two leaves, $e=e(S)$. Take $T=S$, any leaf as anchor, $F=1$, $f=R_S$, and prescribe for the colours a copy $\tilde S$ of $S$ all of whose leaves split from the anchor at depth $e-1$. $T$ has only one child at this depth; so the first colour is a new leaf there, the others lie in the new branch, and for $T$ and for the single path the sum of the factors is $-\delta\kappa(S)\ne0$. The copies are conditionally i.i.d. given $\mathcal F_{e-1}$. With $\bar R=\mathbb E[R_S|\mathcal F_{e-1}]$ (5.2) says $\delta\kappa(S)(\mathbb E\bar R^2-(\mathbb ER_S)^2)\to0$, so $\mathrm{Var}\bar R\to0$ at fixed $L$. Further, $\mathbb E(R_S-\bar R)^2\le\mathbb E(R_S-\mathbf 1\cdot\prod_l\mu_{e-1,S_l})^2\le2p(S)^2+C\sum_l\mathbb E\|\mu_{e,S_l}-\mu_{e-1,S_l}\|^2$ by Lemma 7(b). The averages of the two terms tend to $0$ by Proposition 9 and Lemma 8. $\square$

**Corollary 11.** For every $k$: $\ \lim_{L\to\infty}\limsup_{n\to\infty}\mathbb E_{Q_k}\sum_{S\subset[k]}\mathbb E|R_S-\mathbb ER_S|=0$.

*Proof.* By Lemma 2 the non-regular trees contribute $\le C_k(\eta+\delta)$. A regular tree with $b$ branching vertices has probability $\le\delta^b$; if the tree spanned by $S$ has $b'$ of them, each choice of their depths belongs to at most $L^{b-b'}$ choices for the whole tree. So the regular trees contribute at most $C_k\sum_S\mathcal A_\eta(\mathrm{Var}R_S)^{1/2}\le C_k\sum_S(\mathcal A_\eta\mathrm{Var}R_S)^{1/2}$, the sum over the topologies on subsets of $[k]$. Let $n\to\infty$, $L\to\infty$, then $\eta\to0$. $\square$

### 7. Comparison with independent messages; end of the proof of Theorem A

*Trial law.* Let $r=L-1$, $m^{(L)}=(\frac1L,\dots,\frac{L-1}L)$. Add an independent uniform slot $\kappa$ to the root of $G(N_n,m_n)$ and let $\mathcal G_\ell$ be generated by this root and the path down to depth $\ell$. Let $x=\langle\tau_\kappa\rangle_{L-1}\in[0,1]$ be the mean of $\tau_\kappa$ under $K_L$ (given $\mathcal G_{L-1}$), $\eta_{r-1}=\mathrm{Law}(x|\mathcal G_{r-1})$, $\eta_{\ell}=\mathrm{Law}(\eta_{\ell+1}|\mathcal G_\ell)$ for $\ell<r-1$, $\zeta_n=\mathrm{Law}(\eta_0)\in\mathcal M_{r+1}$. (All variables are discrete.) For a tree $T$ with leaves $1,\dots,k$ let $\hat\pi_T(\epsilon)$, $\epsilon\in\{0,1\}^k$, be the proportion of slots $i$ with $(\tau_i^1,\dots,\tau_i^k)=\epsilon$. If one label of the trial law $\zeta_n$ is sampled on $T$ and at each leaf an independent spin with mean $x$ is drawn, then the spins have the law $\mathbb E\hat\pi_T$. *Proof:* the conditional probability of given leaf spins below a vertex of depth $\ell$ is a function $\Theta(\eta_\ell)$ which is computed by the same recursion $\Theta(\eta_\ell)=\prod_{\rm children}\int\Theta'(\eta)\,\eta_\ell(d\eta)$ in both models.

*Comparison.* Let $A$ be $A_s$ or $A_b$ of Lemma 3. $A$ has values in a compact interval in $(0,\infty)$ that depends only on $d,\beta$; so $A=z(1+D)$ with a constant $z$ and $|D|\le\theta<1$, $\theta=\theta(d,\beta)$. By (1.6), up to $\sum_{k>K}\theta^k/k$, $\mathbb E\log Y_0(A)$ is $\log z$ plus a combination of the numbers $\mathbb E_{Q_k}\mathbb E\prod_{a\le k}D^a$, $k\le K$. Here $\prod D^a$ is a function, bounded by $1$, of the patterns $(\tau^1_\kappa,\dots,\tau^k_\kappa)$ at $2d$ independent uniform slots. Given the sampled tree these patterns are i.i.d. with law $\hat\pi_T$. If they are replaced by i.i.d. patterns with law $\mathbb E\hat\pi_T$, the expectation changes by at most $2d\,\mathbb E\sum_\epsilon|\hat\pi_T(\epsilon)-\mathbb E\hat\pi_T(\epsilon)|\le2d\,2^k\sum_{S\subset[k]}\mathbb E|R_S-\mathbb ER_S|$ (inclusion–exclusion). By Corollary 11 this tends to $0$ after averaging over $Q_k$. So
$$\lim_{L\to\infty}\limsup_{n\to\infty}\big|\mathbb E\log Y_0(A)-\mathbb E\log\tilde Y_0(A)\big|=0,$$
where $\tilde Y_0$ is computed in the trial model: $2d$ independent labels of $\zeta_n$ instead of the slots, exponents $m^{(L)}$. The last step of the trial recursion averages over independent spins with means $x$. Each of the $2d$ spins occurs exactly once in $A_s$ and in $A_b$; so this step turns $A_s$ into $\prod_{a=1,2}(1+\lambda\prod_l(1-cx^{a,l}))$ and $A_b$ into $\prod_l(1-cx^{l,1}x^{l,2})$. The power means factorize over independent groups of labels. So
$$\tfrac12\big(\mathbb E\log\tilde Y_0(A_s)-\mathbb E\log\tilde Y_0(A_b)\big)=\Phi(\zeta_n,m^{(L)})\ge I(\beta).$$

*Conclusion.* By Lemma 3 and (5.1), with $m_n'\le\varepsilon N_n$ and $\Lambda_n/m_n'\to0$: $I(\beta)\le f_*+(2+B)\varepsilon+C\varepsilon+o(1)$ for $n\to\infty$, then $L\to\infty$ ($C$ does not depend on $L$). Then $\varepsilon\to0$ gives $f_*\ge I(\beta)$ for each residue class. With Section 2 this is Theorem A. $\square$

### 8. Proof of Theorem B

(i) As in Lemma 5 (without factors) $\mathrm{Var}\log Z(G(N,0))\le CN$. (ii) For fixed $d$ the probability that the configuration model is simple tends to $e^{-(d^2-1)/4}>0$, and given this event it is the uniform simple $d$-regular graph $G_{N,d}$. So $\frac1N\log Z(G_{N,d})\to I(\beta)$ in $L^1$. (iii) $\lambda^{|\sigma|}\prod(1-c\sigma\sigma')=e^{\beta(|\sigma|-2e(\sigma))}$, $e(\sigma)$ the number of edges with both ends occupied. If we delete one end of each such edge, an independent set with at least $|\sigma|-e(\sigma)$ elements remains. So $\max_\sigma(|\sigma|-2e(\sigma))=\alpha(G)$, and $\beta\alpha(G)\le\log Z(G)\le\beta\alpha(G)+N\log2$. (iv) Hence $\limsup\mathbb E|\frac{\alpha(G_{N,d})}N-\frac{I(\beta)}\beta|\le\frac{\log2}\beta$ for every $\beta>0$. So the sequence converges in $L^1$ to a number $\alpha^*_d$, and Theorem B follows. $\square$

### 9. The other forms of the $r$-step bounds

**Corollary 12.** For $d\ge3$, $\alpha^*_d$ is equal to each of the following infima (over all $r\ge0$, $0<m_1<\dots<m_r<1$, all $\zeta\in\mathcal M_{r+1}$ and the parameters shown).
(a) Lelarge–Oulamara, Theorem 3 (penalty $A>0$, fugacity $\lambda>1$): $\inf\frac1{\log\lambda}\big[\mathbb E\log T_0(1+\lambda\prod_{l\le d}(1-(1-e^{-A})x^l))-\frac d2\mathbb E\log T_0(1-(1-e^{-A})x^1x^2)\big]$.
(b) The hard-core form ($A=\infty$, $\sup x<1$), i.e. [Har, Theorem 2.2].
(c) The zero-temperature form, i.e. [Har, Corollary 2.3]:
$$\alpha^*_d=\inf_{r\ge0}\ \inf_{\lambda_0>1,\,\mathbf m,\,\zeta}\frac1{\log\lambda_0}\Big[\mathbb E\log T_0\Big(1+(\lambda_0-1)\prod_{l=1}^d(1-q^l)\Big)-\frac d2\,\mathbb E\log T_0\Big(1-\big(1-\tfrac1{\lambda_0}\big)q^1q^2\Big)\Big],$$
$q^l\in[0,1]$ sampled from $\zeta$ like the $x^l$. For $r=0$ and $\zeta=\delta_q$ the bracket is formula (1) of the sheet. Deterministic $\eta_0$ and finitely supported laws suffice.

*Proof.* Section 8 (iii) holds for multigraphs, so also $\mathbb E\alpha(G(N,0))/N\to\alpha^*_d$. All expressions are upper bounds for $\alpha^*_d$: (a) as in Section 2, since $Z\ge\lambda^{\alpha(G)}$ for every $A$; (b) by $A\to\infty$ (bounded convergence). (c) follows from (b) with $\lambda\to\infty$, $\mu=\log\lambda_0/\log\lambda$, exponents $\mu m_1<\dots<\mu m_r<\mu$ and a last level $x\in\{0,1-\frac1\lambda\}$ with probabilities $1-q,q$: if $j$ of the $x^l$ are not $0$, then $1+\lambda\prod(1-x^l)=1+\lambda^{1-j}$, so the mean of its $\mu$-th power over the last level tends, uniformly in the $q^l$, to $W_s=1+(\lambda_0-1)\prod(1-q^l)$; the mean of $(1-x^1x^2)^\mu$ tends to $W_e=1-(1-\frac1{\lambda_0})q^1q^2$; the outer levels turn the $\frac1\mu$-th powers of these means into $(T_0W_s)^{1/\mu}$, $(T_0W_e)^{1/\mu}$ with the exponents $\mathbf m$; and $\mu\log\lambda=\log\lambda_0$. Conversely: (a) By Theorem B the choice $\lambda=e^\beta$, $A=2\beta$, $\beta\to\infty$ gives the value $\alpha^*_d$. (b) In (a) put $c=1-e^{-A}$ and replace $x$ by $\sqrt c\,x$: the edge factor $1-cx^1x^2$ becomes the hard-core edge factor of the new law, and the site factor does not increase, since $1-\sqrt cx\le1-cx$. (c) Let $\lambda_0>1$ and apply Theorem A with $\lambda=\lambda_0$ and $c=1-\frac1{\lambda_0}$ (penalty $A=\log\lambda_0$). Since $|\sigma|-e(\sigma)\le\alpha(G)$, the arguments of Section 8 show that the infimum of the corresponding $\Phi$ is at most $\alpha^*_d\log\lambda_0+\log2$. The edge factor $1-cq^1q^2$ is that of (c). Put $M=\lambda_0-1$, $y_l=1-q^l$. Then $\lambda_0(1-cq^l)=1+My_l\ge(1+M)y_l$, so $\lambda_0\prod_l(1-cq^l)\ge(1+M)\prod_ly_l\ge M\prod_ly_l$, and the site factor in (c) is at most $1+\lambda_0\prod_l(1-cq^l)$. So for every fixed $\lambda_0>1$ the infimum in (c) over $r,\mathbf m,\zeta$ lies between $\alpha^*_d$ and $\alpha^*_d+\log2/\log\lambda_0$. (This argument for (c) is due to reader B; my first version changed the trial laws and needed $\lambda_0\ge1.62$.) A random $\eta_0$ is the limit $m\to0$ of one more level with a deterministic start; the functionals are weakly continuous on $[0,1]$, and laws with finite support are dense. $\square$

*Remark (computability).* In (c) one can take rational parameters and finitely supported laws with rational weights and values. So there is a computable sequence of upper bounds with limit $\alpha^*_d$. By [Sal, Proposition 1], iterated for $n,2n,4n,\dots$, the exact means $\mathbb E\alpha(G(n,0))/n$ minus an explicit error of order $\sqrt{d\log(1+dn)/n}$ are lower bounds with limit $\alpha^*_d$. So $\alpha^*_d$ is a computable number: there is an algorithm that gives it with any prescribed certified accuracy (without a useful bound for the running time).

### Standard facts used

Mecke's formula for Poisson numbers of i.i.d. points; Efron–Stein inequality; Montel's theorem; reflection or Azuma bound for the simple random walk; probability $e^{-(d^2-1)/4}$ of simplicity of the configuration model (Bender–Canfield, Bollobás; Janson 2009).
