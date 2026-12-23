Curated by Paata Ivanisvili

# Hostile audit A of `targets/fiid-colouring-2/constructor_A.md` (N193)

Audited file: `constructor_A.md`, md5 `d5fbecb97a1cf4ae9f67ac4c3200f703`. Started 04:20 PT, first version 05:18 PT, final version 06:18 PT, 22 December 2026. The blind reconstruction was not opened before this verdict was saved.

## 1. Verdicts

| claim | verdict |
|---|---|
| Theorem 2 (criterion (C) gives an FIID $(q+1)$-colouring) | **VALID** |
| Proposition 3 ((C) for $(d,q)=(7,3)$ and $(10,4)$, $J=100$) | **VALID**; reproduced by my own rigorous program with a different scheme |
| Theorem 1, upper bounds: $\chi_{\mathrm{IID}}(T_7)\le4$, $\chi_{\mathrm{IID}}(T_{10})\le5$ | **VALID** (from Theorem 2 and Proposition 3) |
| Theorem 1, lower bounds, groups $\Gamma$, shift of $F_5$, approximate number | **VALID**; lower bounds known in substance |
| Remarks and literature (Sections 7, 9, 10, 11) | two minor corrections, F1 and F2 below |

No gap was found. The two corrections do not touch a statement or a proof.

**Novelty.** Upper bounds for $d=7$ and $d=10$, Theorem 2 and Proposition 3: new as far as I can tell. Lower bounds: known in substance. Status of N193: still partial ($d=5,8,9,11,12,13$ and $d\ge14$ are open).

## 2. The points of attack

### (1) Branching structure after phase 1: correct

* *Lemma 1.* Checked with all quantifiers. (a) needs only that $u$ is available and not activated in the rounds up to $n$; then $u$ is a passive available neighbour for $V(u,v)$. (b) is a simultaneous induction on both sides; no circular argument. (c) separates the two influences of $u$ in round $n$: on $I_n$ (only if $v\in R_n$) and on $A_n$ (only if $u\in I_n$).
* *Classes.* Each directed edge of $F$ has exactly one class. With $n=\min(\ell(u),\ell(v))\le J$: $\ell(v)=n$, $v\notin R_n$ is $\mathsf a_n$; $\ell(v)=n$, $v\in R_n$ is $\mathsf b_n$ or $\mathsf c_n$ according to $u$; $\ell(v)>n$ is $\mathsf d_n$, and then $v\notin R_n$.
* *Lemma 2.* All five cases checked in both directions. The delicate ones:
  * $\mathsf a_n$: $u$ may be activated. If $u\in R_n$, then $u\in F$ holds if and only if $u$ has another neighbour in $R_n$ (it cannot be $v\notin R_n$); this is the second part of $U_{\mathsf a_n}$, and it is an event of the side of $u$. If $u\notin R_n$, then $v\notin I_n$ and $v\notin A_n$, so the side of $u$ is $\mathcal P_n(v,u)$, and $u\in F$ is $u\notin I[\mathcal P_n(v,u)]$.
  * $\mathsf b_n$: the event $u\in F$ is decided in rounds after $n$ as well, but only by labels in $V(v,u)$, since $v$ has left.
  * $\mathsf c_n$: the blocked vertex needs no other activated neighbour. The process $\mathcal P_n^*$ is necessary here and is used correctly.
  * $\mathsf d_n$: $\ell(v)>n$ includes the case that $v$ would join $I$ later; this is excluded by $v\notin I[\mathcal P_n(u,v)]$, which is an event of the side of $v$.
* *Inside a one-sided process.* The statements are used again for the edges $(v,w)$ inside $\mathcal P^\kappa(u,v)$. The convention on $u$ belongs to the side of $v$. This matters only for $\mathcal P_n^*(u,v)$, where "$v$ has a neighbour in $R_n$" can be true because of $u$. It is still an event of the side of $v$. Correct.
* *Lemma 3.* (3.6) is proved by induction for all directed edges at the same time; the binomial identity $\binom{d-i}{i'-i}\binom{d-1}{i'-1}^{-1}=\binom{i'-1}{i-1}\binom{d-1}{i-1}^{-1}$ is right. Step 2: the factors $z_n$, $\delta_ny_{\mathsf a_n}$, $\sigma_nh_n$ ($v$ activated) and $\gamma_n$, $e_n$, $\sigma_nh_n$ ($v$ not activated) are right. There is no circularity for $\varphi_n$: at $y=1$ all $h_n=1$, so $H_\kappa(1)$ does not depend on $\varphi$, and Step 3 then identifies $\varphi_n'=\varphi_n$. I also checked $H_{\mathsf a_n}(1)=P_{n-1}\delta_n$, $H_{\mathsf b_n}(1)=P_{n-1}\beta_n$, $H_{\mathsf c_n}(1)=P_{n-1}\alpha_n$, $H_{\mathsf d_n}(1)=P_n\varphi_n$, $H_{\mathsf L}(1)=P_J$ (by hand, and with enclosures in both cases).
* *Degenerate cases.* A vertex without available neighbours is activated with probability one, since $c_n\ge1$, and joins $I$; (3.3) gives the contribution $0$. If $c_n\le2$, then $\beta_n=0$ and the class $\mathsf b_n$ is empty. This happens in 11 rounds for $d=7$ and in 8 rounds for $d=10$; it explains the numbers of classes $401-11=390$ and $401-8=393$. If some $c_n=d+1$, then $\sigma_n=0$; this is excluded by hypothesis.

### (2) Phase 2 on the infinite tree: correct

* The final rule does not use an order on an infinite set. It is defined by the finite-depth messages $Z_n$, and these are functions of finitely many labels. The word "at once" for forced colours is made precise by $\tau=\min(U,t_E)$: a forced vertex gets exactly the time of the signal that forces it.
* (R1): the times in $E$ are pairwise different, so $N_E$ grows by at most one colour at a time and $|N_E(t_E)|=q-1$ exactly. (R2) is the causality statement; correct also for $U<t_E$ and for $t_E=\infty$.
* Infinite chains of forced colourings are excluded by the eventual constancy of $Z_n(u,v)$, which is what (C) gives. Subcriticality of the linearisation at the *largest* solution is the right condition: $x_n(t)$ decreases to the largest solution from $x_0=1$.
* *Properness.* For adjacent $u,v\in F$ the two final messages have different times $a<b$. By (R2) the vertex $v$ has the colour $\alpha$ of $Z(u,v)$. The time $\tau_u$ is at least $a$, so $\alpha$ is among the colours that $u$ sees at its time, and (R1) gives $\phi_u\ne\alpha$. This argument is complete and holds for every labelling in $\Omega_1$, so there are no exceptional conflicts. $\Omega_1$ is invariant and has probability one.
* The case $J=0$ gives $x=(1-t)^{3d-2}g(x)$, the scalar equation of the sheet after a change of time.
* *No contradiction with the known limits of the greedy method.* Theorem C of `targets/fiid-three-colouring/audit_extension_B.md` says that the greedy method with forced colours cannot give $4$ colours for $d=7$ or $5$ colours for $d=10$, for any rates that depend on the type of a vertex. I checked whether the new rule falls under this theorem. It does not: there every chosen vertex gets a uniformly random available colour, while phase 1 uses one fixed colour, and that report excludes "colours that are not used symmetrically" explicitly. So both statements are compatible, and the asymmetric use of one colour is what makes the new values possible.

### (3) From expectations to almost sure finiteness, and $t\to1$: correct

* *Lemma 5.* $x$ is nonincreasing and upper semicontinuous, hence left-continuous. Right-continuity uses the *strict* inequality in (C): $G(z,t_0)>z$ for $z=x(t_0)-\varepsilon v$, so $G(z,t)\ge z$ for $t$ slightly larger, so $x(t)\ge z$. Without (C) the largest solution can jump here; this is exactly where the argument would fail. Dini gives uniform convergence on $[0,T]$. The vectors $v^{(i)}$ may depend on the interval, but they come from a finite cover, so $R<\infty$. The bound for $x_n'$ follows from an affine recursion with factor $\eta<1$ at each fixed $t$.
* *Lemma 6.* This is the central estimate, and I checked it term by term. Given the classes, the pairs $(A_i,B_i)$ and $(U_v,\varsigma_v)$ are independent. The clock $U_v$ depends on $D(v)$, hence on the number $m$ of branches in $F$, and the text conditions on the classes first. Then $\mathbb P(F_i\mid\cdot)=(1-r)\vartheta(r)^m\frac2q\mathbb P(|N^{(w_i)}|=q-2)$, and the average over the classes is $M_{\kappa\lambda}$ by (4.3), without a correlation term. The factor $\frac2q$ uses that the set $N^{(w_i)}$ has a permutation-invariant law and is independent of the colour of $A_i$. In the remaining part of Case 1 no event is lost: outside $Q_i$ the set $N$ is constant on $[s,t_1]$, and $U_v<s$ or $|N(s)|\ge q-1$ gives $A=B$. The density bound $3d$ is right ($3m+1\le3d-2$).
* *Lemma 7.* The constant $K_1$ depends on $T$ and $L$ only, the step $h$ is fixed, and $\rho_n(0)=0$. So $T$ is reached after finitely many steps, with exponential decay at each step.
* *Uniformity as $t\to1$ is not needed.* $\rho_n(T)$ is summable for each $T=T_j=1-1/j$; this gives countably many almost sure statements. Every message $Z_n(u,v)$, $n\ge1$, has a time at most $U_v<1$, so for each edge one suitable $j$ is enough.

### (4) The certificate: reproduced

*My programs* (`code_audit_A/`), written from the text before I read the constructor's code:

* `phase1_arb.py`: enclosures of all numbers of phase 1 in ball arithmetic with 2000 bits. The final radius of $P_{100}$ is below $10^{-525}$, so the instability of the recursion does not matter. The results are rounded outwards to double numbers.
* `verify.cpp`: directed rounding (processor modes "up" and "down") on sums and products of nonnegative numbers. The scheme does not use Lemma 8:
  * upper bounds of the largest solution: start from $1$ at $t=0$, and at each new time iterate $x\mapsto\min(x,G^{\mathrm{up}}(x,t))$ from the last upper bound. Every iterate is $\ge x(t)$. So the iteration comes from the right side, and it cannot end at a smaller solution without notice;
  * lower bounds: a vector $z$ with $G^{\mathrm{low}}(z,t)\ge z$ satisfies $z\le x(t)$;
  * for the interval $[t_k,t_{k+1}]$ let $T_kv$ be an upper bound of $M(x,s)v$ for **all** $x$ in the box $[z_{k+1},\overline x_k]$ and **all** $s\in[t_k,t_{k+1}]$; the program verifies $(T_kv)_\kappa<v_\kappa$ for all classes.
  
  The intervals cover $[0,1]$, the last one ends at $t=1$ with lower bound $0$, and the grid points are dyadic. So the strict inequality is proved for all $t\in[0,1)$, not only on a grid.
* `test_enclosures.py`: $G$ and $Mv$ from a separate floating point program lie in the enclosures at random points (0 violations, widths about $3\cdot10^{-13}$).

| | $(7,3)$ | $(10,4)$ |
|---|---|---|
| classes of positive probability | 390 | 393 |
| $P_{100}$; density of $I$ | $0.0413922$; $0.2986178$ | $0.0298091$; $0.2495950$ |
| intervals | 123 | 360 |
| largest $(T_kv)_\kappa/v_\kappa$ | $0.989619$ | $0.989919$ |
| largest component of $v$ | 96.3 | 99.2 |
| result | (C) verified on $[0,1)$ | (C) verified on $[0,1)$ |
| spectral radius of $M(x(t),t)$, floating point | about $0.944$ near $t=0.014$ | about $0.976$ near $t=0.014$ |

Outputs: `verify_7.out`, `verify_10.out`. The program gives a different answer when it should: for $(d,q)=(8,3)$ and $(11,4)$ with thresholds of the same type (`thresholds_rule.py`) it stops at $t\approx0.0050$ and $t\approx0.0079$, where the ratio tends to $1$ and the intervals shrink to a point (`controls.out`). This agrees with the constructor's remark that the rule fails for $(d,k)=(8,4)$ and $(11,5)$.

*Lemma 8 and the constructor's code* (read after my program had finished): Lemma 8 is correct. The induction carries both $x(t_k)\le\overline x_k$ and $G(\overline x_k,t_k)\le\overline x_k$; the second is needed to start the monotone iteration. `phase1.py`, `certificate.cpp`: outward rounding after each operation, correct treatment of exact zeros; `verify2.py` takes only the grid from the first program.

*Simulation* (`mc.cpp`, `formulas_check.py`, `seeds_control.py`). Two-phase rule on random $d$-regular multigraphs, $J=100$, activation controlled as in Section 9 of the text; means over independent graphs, with standard errors in the last digits:

| | $d=7$, $q=3$: tree | 100 graphs, $N=10^6$ | 16 graphs, $N=4\cdot10^6$ | $d=10$, $q=4$: tree | 12 graphs, $N=10^6$ |
|---|---|---|---|---|---|
| density of $I$ | 0.29862 | 0.29864(1) | 0.29863(2) | 0.24960 | 0.24956(3) |
| uncoloured in $F$, $t=0.01$ | 0.56610 | 0.56635(14) | 0.56622(15) | 0.57763 | 0.57754(20) |
| $t=0.02$ | 0.19470 | 0.19515(17) | 0.19491(26) | 0.13401 | 0.13403(29) |
| $t=0.03$ | 0.13672 | 0.13682(9) | 0.13691(12) | 0.08726 | 0.08722(18) |
| $t=0.1$ | 0.05376 | 0.05381(3) | 0.05381(3) | 0.02106 | 0.02103(4) |
| $t=0.3$ | 0.01842 | 0.01843(1) | 0.01844(2) | 0.00184 | 0.00184(1) |

* *Is there a systematic error? No sign of one.* For $d=7$ and $t=0.02$ one batch deviates by $+2.7$ standard errors (the 100 graphs above) and another one by $-2.2$ (12 graphs). The sign changes from batch to batch (240 graphs with $N=10^5$ give $-0.8$), and this case is close to critical, so random fluctuations are amplified. A sharper test uses the same phase 1 with four colours in phase 2, which is far from critical and tests the same classes: 30 graphs with $N=10^6$, all seven quantities (density and six times) within $1.6$ standard errors, absolute differences at most $1.3\cdot10^{-4}$. The simulation is only a plausibility check; the proof does not use it.
* *Conflicts.* For $d=7$ the mean number of conflicts is $2.3$, $2.4$, $2.8$ for $N=10^5,10^6,4\cdot10^6$, so it does not grow with $N$, as it must be if conflicts come only from the short cycles of the graph; for $d=10$ it is $4.3$ ($N=10^6$). For supercritical parameters ($(d,q)=(5,3)$ and $(7,3)$ with 4 and 5 rounds) it is proportional to $N$ (39390 of $4\cdot10^6$; 473671 of $3\cdot10^6$).
* *Classes.* With few rounds and fixed thresholds the class frequencies and the generating functions (3.5) at a random point agree with the simulation: 12 graphs in each of three cases, $t$-statistics between $-2.0$ and $2.6$ (`formulas_check_seeds.txt`).

### (5) Lower bounds: correct

`paper/fiid-three-colouring`, Theorem 1.5: if $T_d$ has $\Gamma$-FIID $k$-colourings or only approximate ones, then $k(1-1/k)^{d/2}\ge1$. I read the proof: first moment for graphs generated by random permutations and random fixed-point-free involutions, so it covers every $\Gamma$ that acts simply transitively, and it covers approximate colourings. The numbers: $3(2/3)^{7/2}=0.7257<1$ and $4(3/4)^5=\frac{243}{256}<1$; the left side increases with $k$. So at least $4$ and at least $5$ colours are needed, also approximately.

*Transfer to $F_5$.* The Schreier graph of $F_5\curvearrowright[0,1]^{F_5}$ is almost everywhere a forest of trees $T_{10}$; measurable colourings correspond to $F_5$-equivariant maps. For a nontrivial base $(K,\kappa)$: $[0,1]^{F_5}$ factors onto $K^{F_5}$ trivially, and $K^{F_5}$ factors onto $[0,1]^{F_5}$ by Bowen's theorem. Both actions are essentially free, so proper and approximately proper colourings can be pulled back in both directions. Hence both numbers are $5$ for all nontrivial base spaces. Correct.

### (6) Literature

* *Finite random regular graphs.* Shi and Wormald (2007): $4$ or $5$ for $d=7,8,9$, and $5$ or $6$ for $d=10$. Achlioptas and Moore (2004): $4,5,6$ for $d=7$ and $5,6$ for $d=10$. Kemkes, Pérez-Giménez and Wormald (2010), Theorem 1: $5$ for $d=10$, and $4$ or $5$ for $d=7$ (checked in arXiv:0812.2937). Díaz, Kaporis, Kemkes, Kirousis, Pérez and Wormald (2009) concerns $d=5$. Ayre, Coja-Oghlan and Greenhill, Table 1: as quoted by the constructor. None of these gives an FIID colouring.
* *Two preprints that the text does not mention:* Chen, Wang and Zhang (arXiv:2610.40510v2, 3 November 2026), Theorem 4.3: a random $d$-regular graph is $q$-colourable with high probability if $d<d_{\mathrm{RSB}}(q)$. The threshold is defined by a variational problem; its value for $q=4$ is not computed there, only the expansion for large $q$. Galanis, Štefankovič and Zhang (arXiv:2612.35408v1, 21 December 2026), Theorem 1.6: sampling of uniform proper $q$-colourings of random $d$-regular graphs if the colouring broadcast on $T_d$ is strictly non-reconstructible. Their explicit condition $(d-1)/(q-1)^2<\log q/(q-1)$ (Corollary 1.7) fails for $(q,d)=(4,7)$ ($0.667>0.462$) and for $(5,10)$ ($0.563>0.402$). Both papers treat finite graphs and give no equivariant colouring of $T_d$. So they do not contain Theorem 1.
* *FIID colourings.* Conley, Marks and Tucker-Drob: $\chi\le d$. Bernshteyn: $(1+o(1))d/\ln d$. Gamarnik and Sudan, Rahman and Virág: upper bounds for FIID independent sets as $d\to\infty$; nothing for $d=7$ or $10$. Thornton (arXiv:2402.02575): $d=4$, $6$. Hsu, Sium and Thornton (arXiv:2609.33890): other graphs. For the last name in the list of the task I found nothing relevant.
* *Independent sets.* Duckworth and Zito (2009), Theorem 1 and Table 1: density $0.31068$ for $d=7$ (checked; also Table 8.1 in Hoppen and Wormald). The densities $0.2986$ and $0.2496$ of phase 1 are below the known greedy densities, so there is no contradiction.
* *Result of the search* (arXiv listings and web, 22 December 2026): no source for $\chi_{\mathrm{IID}}(T_7)=4$ or $\chi_{\mathrm{IID}}(T_{10})=5$.

## 3. Required corrections (minor)

* **F1** (Section 7, after the table). The largest spectral radius of $M(x(t),t)$ for $(10,4)$ is about $0.976$, not $0.973$ (floating point; not used in the proof). Two of my programs agree: $0.9764$ near $t=0.014$ by power iteration at the 360 grid points of `verify.cpp`, and $0.97636$ at $t=0.0139$ from the eigenvalues of the full matrix (`formulas_check_radius.txt`). For $(7,3)$ the value $0.945$ is right ($0.94441$ at $t=0.0140$).
* **F2** (Section 11, "Random regular graphs", last sentence; same remark in Section 10, "Finite graphs"). Replace "So for random $7$-regular graphs the value is open in the literature that we know" by: "So for random $7$-regular graphs we know no explicit statement that decides between $4$ and $5$. By Theorem 4.3 of Chen, Wang and Zhang (arXiv:2610.40510) the value is $4$ if $7<d_{\mathrm{RSB}}(4)$ for a threshold that is defined there by a variational problem; its value for four colours is not computed there. A sampler for uniform proper colourings in the regime of strict non-reconstruction is given by Galanis, Štefankovič and Zhang (arXiv:2612.35408, Theorem 1.6); their explicit condition does not cover four colours and $d=7$. Both papers concern finite graphs and do not give FIID colourings of $T_d$."

If these preprints are cited on the sheet: both disclose automated assistance.

## 4. Accepted wording for the sheet

> **(4)** *Exact values for $d=7$ and $d=10$ (computer-assisted).* $\chi_{\mathrm{IID}}(T_7)=\chi^\Gamma_{\mathrm{IID}}(T_7)=4$ and $\chi_{\mathrm{IID}}(T_{10})=\chi^\Gamma_{\mathrm{IID}}(T_{10})=5$. In particular the Schreier graph of the Bernoulli shift of the free group $F_5$, with respect to the free generators, has measurable chromatic number $5$.

Item (3) of the sheet must be adapted: two values are left only for $d=5$ ($3$ or $4$), $d=8,9$ ($4$ or $5$) and $d=11,12,13$ ($5$ or $6$). The proposed "Proof in brief" is correct and acceptable; add that the condition was verified by independent programs with directed rounding. The proposed "Still open" is correct. Credits as in Section 13 of the text: Wormald, Duckworth and Zito, Hoppen and Wormald for phase 1; Achlioptas and Molloy for forced colours; Molloy and Reed for the lower bound. Do not write that random $7$-regular graphs are $4$-colourable: an FIID colouring gives only colourings with $o(n)$ monochromatic edges. The status stays *partial*.

## 5. Files

`code_audit_A/`: `phase1_arb.py`, `thresholds_7.txt`, `thresholds_10.txt`, `verify.cpp`, `verify_7.out`, `verify_10.out`, `controls.out`, `test_enclosures.py`, `test_enclosures.txt`, `mc.cpp`, `formulas_check.py`, `formulas_check.txt`, `formulas_check_main.txt`, `formulas_check_seeds.txt`, `formulas_check_radius.txt`, `seeds_control.py`, `seeds_control.txt`, `thresholds_rule.py`.
