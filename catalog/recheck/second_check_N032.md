Curated by Paata Ivanisvili

# Second check: N032 (does scalar sparse domination imply convex body domination?)

**Verdict: SOLVED (preprint). The answer is yes.** Laukkarinen–Lorist, arXiv:2608.24802v2, Theorem A, answers the question of the sheet, pointwise and for forms, with the optimal linear dependence on the vector dimension for fixed sparseness. I read the complete paper and found no gap.
Checked on Monday 21 December 2026, 20:20–21:28 PT. Sources in /tmp only.

## 1. Citation and provenance
A. Laukkarinen, E. Lorist, *Sparse domination implies convex body domination*, arXiv:2608.24802. Version 1: 25 August 2026 (forms, constant $n^{1+1/r+1/s}$, no pointwise theorem). **Version 2: 10 December 2026**, 25 pp. (forms with constant $n$; the pointwise theorem; sharpness). No version 3 on 21 December 2026, 21:19 PT; no journal reference; not refereed.
Both authors have refereed work on sparse and convex body domination. Automated assistance disclosed by the authors (for prototyping proofs; they state that they developed, verified and wrote the final proof). The curator is not an author.

## 2. Match with the verbatim question
Source (NPTV, §1, p. 3): "if a scalar operator can be dominated by a sparse operator, then its vector version (i.e., its tensor product with the identity $\mathbf I_d$ in $\mathbb F^d$) can be dominated by our *convex body valued* sparse operator. We were not able to prove the result in such generality".

Theorem A (v2), in the notation of the sheet ($N$ space dimension, $d$ vector dimension). Let $1\le r,s<\infty$, $r<s'$, $\Lambda$ bilinear on $L^\infty_c\times L^\infty_c$, and for all scalar $f,g\in L^\infty_c(\mathbb R^N)$ let there be an $\eta$-sparse family $\mathcal S$ of cubes with $|\Lambda(f,g)|\le C_{\rm Sp}\sum_{Q\in\mathcal S}|Q|\,\|f\|_{L^r(Q)}\|g\|_{L^s(Q)}$ (normalized norms). Then
(i) for $\mathbb C^d$-valued $f,g$ there is a $\frac1{2\cdot3^N}$-sparse family with $|\Lambda(f,g)|\lesssim_{N,r,s}d\,\eta^{-1}C_{\rm Sp}\sum|Q|\,\langle\!\langle f\rangle\!\rangle_{L^r(Q)}\cdot\langle\!\langle g\rangle\!\rangle_{L^s(Q)}$;
(ii) if $s=1$ and $\Lambda(f,g)=\int Tf\cdot g$, $T:L^\infty_c\to L^1_{loc}$, there is a $\frac1{2\cdot3^N}$-sparse family with $Tf(x)\in c_{N,r}\,d^{\max\{1/r,1/2\}}\eta^{-1}C_{\rm Sp}\sum\langle\!\langle f\rangle\!\rangle_{L^r(Q)}\mathbf 1_Q(x)$ a.e.

* *Class of operators.* All linear $T$; no kernel, no truncations, no localized hypothesis. As in the source.
* *Hypothesis.* If $|Tf|\le C\sum_{j\le J}\mathcal A_{S_j}|f|$, multiply by $|g|$, integrate and take the best $j$: the hypothesis holds with $r=s=1$, $C_{\rm Sp}=CJ$, and $Tf\in L^1_{loc}$. So scalar pointwise domination is enough, and (ii) with $r=1$ is the statement of the source, with constant $c_N\,d\,J\,C/\eta$ and the sparseness constant of Theorem 3.4 there.
* *Quantifiers.* The family depends on $f$, the constants do not. As in the source.
* *Real scalars.* Complexify a real operator (twice as many families) and take real parts: for real $f$ the real part of the complex convex body is the real one.
* *Dependence on $d$* (second question of the restatement). Linear for $r=s=1$; optimal for each fixed sparseness constant (Remark 4.6).
* *Small differences.* The source takes compactly supported $f\in L^1$, the preprint $f\in L^\infty_c$; the second proof in `targets/scalar-to-convex-body/constructor_A.md` works for both. For families in one fixed dyadic lattice the preprint states the form version only (Theorem 3.1). Neither is part of the question.

Everything that the sheet asks is answered. Not decided (a question of this project): the order of the best $C/\eta$ in the pointwise bound for the Hilbert transform if $\eta$ may depend on $d$, between $\sqrt d$ and $d$.

## 3. The proof
| statement | verdict | what was checked |
|---|---|---|
| Lemma 2.2 (i) | VALID | $\langle\!\langle x\rangle\!\rangle$ is the unit ball of $U$; for an Auerbach basis $\|x_j'\|=\|u_j^*\|=1$ and $\|y_j'\|\le\langle\!\langle x\rangle\!\rangle\cdot\langle\!\langle y\rangle\!\rangle$ because $u_j\in\langle\!\langle x\rangle\!\rangle$ |
| Lemma 2.2 (ii), first part | VALID | $\alpha$ is a norm; Lewis: maximize $\lvert\det\rvert$ on $\{\alpha\le1\}$, then $\operatorname{Re}\operatorname{tr}(T^{-1}S)\le m\,\alpha(S)$; $\sum_j\langle y_j',y_j^*\rangle=\operatorname{tr}(T^{-1}S)$; duality of square functions. $A$ depends on $x$ only |
| Lemma 2.2 (ii), $Y=\mathbb C$ | VALID | $\sum_jx_j'y_j'=x\cdot y$ gives the cross term $2t\lvert x\cdot y\rvert^2$; Bernoulli with $a\le1$, $q=\min\{2,r\}$; $q$-convexity; $m+t\le m\,\alpha(T+tS)$; $t\to0$ gives $\|x\cdot y\|\ge m^{-1/q}$. Numerically confirmed for $L^r$ |
| Lemma 3.3 | VALID | $2n$ maximal functions, each exceptional set at most $\lvert Q\rvert/(4n)$ |
| **Lemma 3.4** (randomization) | VALID | expand; $\mathbb E\varepsilon_R=0$, $\mathbb E\varepsilon_R\varepsilon_{R'}=\delta_{RR'}$; $m_\varepsilon=1+\varepsilon_R$ on $\alpha R$, $n_\varepsilon=1-\varepsilon_R$ on $R$. Exact check by computer |
| Theorems 3.5, 3.1 (dyadic forms) | VALID | cubes inside a stopping cube drop out; $4(4n)^{1/r+1/s}\cdot n=(4n)^{1+1/r+1/s}$; limit over finite subfamilies uniform in $\varepsilon$; the tail $\sum_\kappa2^{\kappa N(1-1/r-1/s)}$ converges. Not needed for Theorem A |
| Lemma 4.1 (one lattice) | VALID | $\int\mathcal M_{r,s}(f,g)<\infty$ since $\frac1r+\frac1s>1$; constants $6^N$, $4^N$, $2\cdot3^N$; tail; Carleson constant $2\cdot6^N+1$ |
| **Lemma 4.2** (stopping cubes from $f$ alone) | VALID | $R'\subset7R$; Lemma 3.4 with triples; for $P\supsetneq R$ maximality gives $\langle\lvert f\rvert^r\rangle_{3P}\le a^r\langle\lvert f\rvert^r\rangle_{3Q}$, and $\langle\lvert g\rvert^s\rangle_P\le1$; Grothendieck for $\Lambda_0$ on $L^\infty\times L^\infty$; $\le2^{-N-2}+2^{-N-2}$; passing to the parents makes the final cubes satisfy both estimates |
| Proposition 4.3 | VALID | $\mathcal P_k$ is a finite partition and no member is strictly inside a stopping cube; $E_k$ decreases to $Q\setminus\bigcup\mathcal F_Q$; dominated convergence; $\lvert f\rvert\le a\|f\|_{L^r(3Q)}$ there |
| Theorem 4.4, Theorem A (i) | VALID | Proposition 4.3 for $A_Qf$, $A_Q^{-\top}g$ and Lemma 2.2 (ii); remainder $\lesssim\sum\lvert R\rvert\to0$ |
| **Theorem 4.5, Theorem A (ii)** | VALID | $\int(a_Q\cdot v)\varphi$ with $g_j=\varphi A_Q^{-\top}v\cdot e_j$; $L^1$ duality; support function $v\mapsto\|f\cdot v\|_{L^r(3Q)}$. $\{3Q\}$ is $\frac1{2\cdot3^N}$-sparse |
| Remark 4.6 (sharpness) | VALID, for fixed $\eta$ | $Tf_j=g_j$, pairing $n/4$; one of $f_j,g_j$ vanishes on $I$ for $8^{-j}>4\lvert I\rvert$; Khintchine for the others; packing $\sum\lvert I\rvert\min\{1,\lvert I\rvert^{-t}\}\lesssim\eta^{-1}$; for $r<2$ pigeonhole over $K>24/\eta$ blocks of scales, $C_n\gtrsim\eta^{1+1/r}n^{1/r}$. Small cases recomputed exactly on a grid |
| Corollary B, Proposition 4.8 (commutators) | VALID | $\Lambda_b^m(f,g)=\Lambda(\vec b_mf,\vec a_mg)$; random sets, $\mathbb E\varepsilon_P(1-\varepsilon_R)=\frac14$ for $P\ne R$. Not needed here |

*Cited theorems opened:* Lorist–Nieraeth, Math. Z. 301 (2022), (2.1); Sánchez Pérez–Tradacete, arXiv:1708.03363, Corollary 3.10 (constant $K_G<2$; for Lebesgue spaces it is Grothendieck's inequality after dividing by the square functions); Lerner–Nazarov, arXiv:1508.05639, Lemma 6.3; Culiuc–Di Plinio–Ou, arXiv:1610.01958, Theorem 1 (hypotheses A1–A3 hold for $T/4$, complexity $2$).
*Not opened:* Lewis 1979, Tomczak-Jaegermann 1980 (the lemma is proved in the row above), Rockafellar (separation theorem).

*Routine steps left to the reader (none is a gap):* the null set in Theorem 4.5 depends on $v$ (take a countable dense set); the iteration; the cubes that cover the complement of a cube $Q_0\supset\operatorname{supp}f$ (siblings $Q'$ of the ancestors, $Q_0\subset3Q'$).

*Attempts to refute.* Identity, multiplications, rank one operators with separated supports, random matrices, shifts: no conflict. In the case $r=s=1$ the pointwise statement was proved a second time in this project (own proof with hostile audit and blind reconstruction, `targets/scalar-to-convex-body/AUDIT.md`), so a false Theorem A (ii) for $r=1$ is excluded.

## 4. Reception
No withdrawal, objection, review or erratum found. Two citing preprints: X. Cen, arXiv:2610.40820 (uses version 1); F. Gonçalves, E. Lorist, arXiv:2609.20531 (introduction). Version 2 was 11 days old at the time of this check.

## 5. The checks, and how independent they are
| reader | file | scope | verdict |
|---|---|---|---|
| first check | `catalog/recheck/sweep2_A.md`, block N032 | all proofs; Remark 4.6 only skimmed | correct, SOLVED proposed |
| reader B | `targets/scalar-to-convex-body/preprint_check.md` | Sections 1–4, all of Theorem A and Remark 4.6 | complete and correct |
| reader C (this file) | also `audit_hostile_A.md`, Section 5, in the same folder | the whole paper | complete and correct |

**Reading order of reader C.** Rule 1 of `INSTRUCTIONS_second_check.md` asks for a written verdict before the first check is read. This was not the case. I read the whole TeX source first and worked through the chain for Theorem A (ii) (Lemmas 2.2 (ii), 3.4, 4.1, 4.2, Proposition 4.3, Theorem 4.5) before I opened any other check. I then read the block in `sweep2_A.md` and `preprint_check.md`, and only after that wrote my verdict.
Theorem A (i), Remark 4.6, Section 3 and the commutators were checked after that reading. So for the statement that settles N032 the derivation is my own, but the check is not independent in the strict sense of the rule. The first check and reader B did not know my check; whether reader B knew the first check is not recorded.

**Differences.** None in the verdicts. The sentence "both powers of $n$ are sharp" of the first check needs the addition "for a fixed sparseness constant". The first check did not verify Remark 4.6; readers B and C did.

## 6. Text for the sheet
Entered in `problems/N032-*/problem.tex`, Section 2, items "Solution (preprint)", "The key idea" and "Why this counts as solved".
