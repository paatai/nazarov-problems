# Audit of `paper/lpp-weights/main.tex` (Auditor 2, independent referee)

Paper: "Exponentially many maximal paths in directed last-passage percolation with countable or unbounded weights", Paata Ivanisvili (20 pp.). Source md5 `8e9b6cd179862f61f95ba8fb16872d4b`. All line numbers below refer to this version of `main.tex`.

## Verdict: PASS WITH MINOR REVISIONS

Theorem A and Proposition B are correct as stated. I checked every proof line by line, including every constant, and found no mathematical gap. The quoted remark, the numbering and the statements of DKNPS are accurate. All 10 references are correct. The one unverified item (Proposition B without integrability) appears only as a hedged remark. The writing rules are met, and the paper compiles cleanly. My own simulations agree with both results and independently reproduce the paper's Tables 1 and 3. All three tables match the shipped script outputs exactly.

### Required revisions (wording only; no proof changes)

1. **Line 102, "Weights of order $n$ ... force a unique maximal path".** This is true only when $I=\int_0^\infty\Prob(\omega_0^+>s)^{1/d}ds<\infty$. Proposition B also covers laws with $I=\infty$, for example $\Prob(\omega_0\ge k)=(k+1)^{-3/2}$ in $d=2$, which has $\E|\omega_0|<\infty$. For such laws the proof uses weights above $2C_2(n+1)^d$ (line 588). Weights of order $n$ are then not enough, because the weight $A$ of the competing paths grows faster than linearly. In my simulation of this law, the median of $A_n/n$ is 5.65, 7.50, 10.0, 12.9 and 16.6 at $n=50,100,200,400,800$ (Section 6.3 below). Suggested wording: "Weights larger than the total weight of the competing paths (of order $n$ when $\int_0^\infty\Prob(\omega_0^+>s)^{1/d}ds<\infty$, and at most of order $n^d$ in general) at the end of a straight path ...".
2. **Line 53 (abstract) and line 102: "a single large weight".** The proof of (ii) pins $d-1$ large weights at the corners of a staircase (lines 569–579), and line 102 itself says "at the $d-1$ corners". For $d\ge3$, "The mechanism is a single large weight" therefore contradicts the next sentence. The abstract claim is not false, since (T2) fails as soon as it fails for one cone: for $\beta\le1/2$ one could use $x=(n/2,n/2,0,\dots,0)$ with a single corner. But that is not what the paper proves. Suggested wording: in line 53, "a few large weights (one for paths of length $n$, $d-1$ for point-to-point paths) force a unique maximal path ..."; in line 102, "The mechanism is a bounded number of large weights."
3. **Line 108: "The lower exponential moment is used in our proof only to show that every maximal path has a positive density of turns (Proposition 3.1 and Corollary 3.3)".** Proposition 3.1 is also used directly in the passage from (T2) to (T1): it bounds event (a) in Proposition 7.1 (line 557). Remark 3.4 (line 315) states this correctly ("hence in Corollary 3.3 and in Section 7"). This use is also why Remark 10.2 (lines 707–710) needs the extra hypothesis (M′) for (T1). Suggested addition: "..., and, for (T1), in Section 7".

Optional suggestions (not required) are listed in Section 9.

---

## 1. Scope and procedure

- I read `targets/ROLES.md` first, then the record `targets/lpp-weights/AUDIT.md` and `NOTE.md`, the full DKNPS source `data/src/P121/exponentially-many-paths-finite5.tex`, and all 782 lines of `main.tex`.
- Before reading any proof in `main.tex`, I wrote the independent outline in Section 2. I then checked the proofs against it (Sections 3–4).
- My simulation code is in `/tmp/audit2` (`sim_lpp.py`, `validate.py`, `sim_propB.py`, `geom800.py`). Every run was single-threaded, with at most two processes at once.
- I ran no git write command, and this report is the only file I wrote in the repository. I did not open `AUDIT_paper_1.md`.

## 2. Independent outline (written before reading the proofs)

The outline below is my plan as written. I have converted DKNPS references to the arXiv v1 numbering and the cases to the paper's labels (Case I: the top of the support is not an atom; Case II: it is).

**Where DKNPS use the finiteness of $\Theta$:**
- large deviations for bounded variables (Propositions 3–4, Corollary 5);
- setting weights to the atoms $0=\min\Theta$ and $1=\max\Theta$, at cost $p^{\#\text{changed}}$ (Lemmas 9, 10 and the final transformation);
- the gap $c$ below the top (Lemma 10);
- $|\omega_y-\omega_{y^*}|\le1$ in the locality chain of Claim 2 (the threshold $R-1$ in Definition 11).

**Common part:**
- Chernoff bounds under $\E e^{t|\omega_0|}<\infty$: the lower tail for Proposition 3, the upper tail for Proposition 4. There are $e^{H(\kappa)n+O(\kappa n)}$ paths with fewer than $\kappa n$ turns. Theorem 1 reduces to Theorem 2 as in DKNPS.
- The multi-valued map principle and the locality lemma are distribution-free counting arguments on a countable space. The cost is $\prod p_{\text{target}}^{-1}$, provided each changed site is sent to one of finitely many *fixed* atoms.
- Off-path weights must be lowered with $\min(\omega_z,a)$, never "set to $a$", when $a$ is not the minimum of the support. Otherwise the inequality $\omega'\le\omega$ off $\pi\cup S^*$, which the locality proof needs, breaks.
- The quantity $\omega_{y}-\omega_{y^*}$ is unbounded. So turns whose partner has a very negative weight must be excluded, and such turns must be shown sparse along *every* path. My plan was a union bound over all paths, using that the partners along a fixed path are distinct sites. Similarly, sites of very large weight are sparse along every path.

**Case II (the top $M$ is an atom):**
- Lemma 9: unchanged, except that shield sites are lowered by $\min(\cdot,a_-)$ for an atom $a_-<M$.
- Lemma 10 without the gap: a near-saturated path has at most $\delta n/\eta$ sites with $\omega\le M-\eta$. With high probability, *every* path has at most $\eta' n$ sites with $\omega\in(M-\eta,M)$, by a union or chain bound, since $\Prob(M-\eta<\omega<M)\to0$. Raise both kinds of site to $M$. The cost and entropy are $e^{O(\delta/\eta+\eta'\log)n}$, which Lemma 9's $e^{-\delta_1 n}$ beats if the constants are chosen in the order $\eta'$, then $\eta$, then $\delta$.
- Lemma 12 and good turns: the threshold becomes $\Delta=M-L_-+1$ (here $L_-$ is the lower cut-off for partners), together with the condition $\omega_{y^*}\ge L_-$. The slab size $r$ must satisfy $r\ge\Delta/\delta_2$. The fraction of good turns, about $\kappa/4$, does not depend on $r$, so the constants are not circular.

**Case I (the top is not an atom):**
- No analogue of Lemmas 9 and 10 is needed. Near-saturated blocks are exponentially unlikely without conditioning on there being few maximal paths. Choose levels $U$ (few sites above it on any path) and $L_-$ (few partners below it). Raise the path inside a box to an atom $M_+$ above $U$, set $y,y^*$ to $M_+$, and lower the rest of the box. The constants are chosen in the order $\kappa\to(U,L_-)\to\Delta\to\dots\to M_+\to\delta$.
- I flagged two risks: excursions that leave the box, and circularity between the box size and the density of good turns.

**Proposition B:**
- For (i), take $z=(n-1)e_1$. The straight path is the only path of length $n$ through $z$, and $\{\omega_z>D_n\}$ forces uniqueness, where $D_n$ is a functional independent of $\omega_z$. Bound $D_n$ by the last-passage value of $\omega^+$ plus $\sum_{\text{straight}}\omega^-$. When $I<\infty$ it is linear, by greedy-path linear growth; otherwise use Markov's inequality with $a=Cn^d$. Since $\Prob(\omega>s)\ge e^{-\epsilon s}$ (or $e^{-\epsilon s^{1/d}}$) for arbitrarily large $s$, this gives $\Prob(|\Pimax{n}|=1)\ge e^{-o(n)}$ along a subsequence.
- For (ii), pin the $d-1$ corners of a coordinate staircase to a balanced point of $C_\beta$. The cost is $\Prob(\omega>a)^{d-1}$.
- Without $\E|\omega_0|<\infty$, the result could only be stated as a remark.

### Comparison with the paper

| Item | My outline | Paper | Assessment |
|---|---|---|---|
| Large deviations | Chernoff under $\E e^{t\lvert\omega_0\rvert}<\infty$ | Lemma 2.3 (187–199); Props 3.1, 3.2 (283–304) | same |
| Countable-space principle and locality | distribution-free | Lemmas 2.4, 2.7 (205–224, 253–265), proofs included | same |
| Monotone operations | set to atom; $\min(\cdot,a)$ off path | $\Set_v,\Raise_v,\Lower_v$, Lemma 2.5 (228–237) | same; the paper's cost lemma is cleaner, and also covers sites that are already at the target value |
| Very negative partners | union bound over all paths | chain bound, Lemma 2.1(a), event $G_3$ (418) | same idea; the paper's quantitative chain bound is better |
| Case II, missing gap | control near-maximal sites on every path | $H_\eta$ via the chain bound (Lemma 6.2, 483–501) | same |
| Case II, good-turn threshold | $\Delta=M-L_-+1$ plus partner cut-off | $D_0=1+K$ plus $\omega_{y^*}\ge-K$ (512) | same |
| Case I | box surgery with $M_+$; I flagged excursions leaving the box and circularity | atoms $a<b$ near $s^*$, $D_0=a+K$, $R=2m$, sparse set $A$, averaging over windows (Lemma 5.1, 406–427); radius $R+2$ (Remark 4.4) | **simpler than mine** and resolves both flags: at most $2\lvert A\rvert$ windows are bad whatever $R$ is, and excursions are handled by the $j\ge R+2$ branch of Claim 4.3 |
| Prop B (i) and (ii) | straight-path end; $d-1$ corners; linear when $I<\infty$, $n^d$ otherwise | lines 564–597 | same; the paper proves the linear bound directly (Cor 2.2) instead of citing it |

## 3. Line-by-line check of Theorem A

All verified. Constants were recomputed by hand.

- **Lemma 2.1, chain bound (154–175).**
  - The chain count $x^{-N}(1-x)^{-dk}$ is correct.
  - (a): with $x=1-ds$, $-N\ln x\le2dk$ and $q\le(ds)^de^{-2d-1}=(s/c_d)^d$, so $\Prob(M_N\ge k)\le e^{-k}$.
  - (b): for $s_qN\le k\le N/(2d)$, part (a) applies with $s=k/N$. For $k>N/(2d)$, $(2^{3d}q)^k\le e^{-k}$. Then $\E M_N\le s_qN+1$. The case $q>q_d'$ and the final step $\min(A,B+2)\le B+2A^{1/d}$ both hold.
- **Corollary 2.2, greedy paths (177–183).** The bound $u\le1+\sum2^k\1\{u>2^k\}$ holds, and $2^{k-1}q_k^{1/d}\le\int_{2^{k-1}}^{2^k}$ gives the factor $2I$.
- **Lemma 2.3, Chernoff (187–199).**
  - Both laws satisfy $\E e^{t_0|X|}\le2\E e^{t_0|\omega_0|}$, and $\E e^{\lambda Y}\le e^{C\lambda^2}$ for $|\lambda|\le t_0/4$, giving rate $\lambda\tau/2$.
  - One-sided version: domination by $|\omega_0|$ and $(2/t_0)e^{t_0\omega_0}$ is valid (since $u\le e^u$), and the rate $\lambda\tau/2$ follows.
- **Lemmas 2.4 and 2.5 (205–237) and line 239.** The rearrangement of nonnegative countable sums is valid. Cost: if $\omega'_z\ne v_z$ then $A_z\subset\{\omega'_z\}$, and otherwise $\nu(A_z)\le1=p_{\omega'_z}/p_{v_z}$.
- **Definition 2.6 and Lemma 2.7, locality (245–265).** I checked the $2^{\lceil m/2\rceil}$ fact, the reconstruction of $\tilde\pi$ via (L2), and the counts $4^{\delta n}$ and $2^{3\delta n}$ (using $|\bif(\pi^1,\omega')|\le3\delta n$). Nothing about $\Theta$ is used.
- **Lemma 2.8 (269–279).** Both parts hold; (b) uses $\sigma\subset[\pi_{k-j},z^*]$.
- **Proposition 3.1 (283–293).**
  - $\ell\ge\beta'n$, and the alternating prefix gives $\ell$ independent maxima.
  - $\E Y-\mu n\ge\E\omega_0+\tfrac34\beta'\Delta n\ge\tfrac14\beta'\Delta(n+1)$, and the lower-tail Chernoff bound applies.
- **Proposition 3.2 (295–304).** There are at most $d(d-1)^j\binom{n-1}{j}$ paths with $j$ turns. The sum over $j<\kappa n$ is at most $d(d-1)^{\kappa n}e^{nH(\kappa)}$, using $\binom{n-1}{j}\le\binom nj$. The constant choices give $de^{-c'n/2}\le e^{-\kappa n}$.
- **Corollary 3.3 (306–312)** follows as stated.
- **Definition 4.1, transformation (3), (F1)–(F3) (324–349).**
  - The balls of radius $R+2$ are disjoint because $L=2R+5$.
  - $B(y)\subset V$, and $\pi\cap B(y)=\{\pi_{k-R-2},\dots,\pi_{k+R+2}\}$ with indices in $[1,n-1]$ by (g1).
  - (F2) at $y$ uses $\omega_y\le b$.
- **Lemma 4.2 (351–373).**
  - Counting: $\binom{\lceil\delta_3n/L\rceil}{k_n}\ge(\delta_3/(L\delta))^{k_n}$.
  - Cost: $\varepsilon=p_*^{(2R+5)^dk_n}$, since the $\ell^1$-ball lies inside a cube of side $2R+5$.
  - Locality bound $2^{5\delta n}\le32\cdot32^{k_n}$. Conclusion: $32e^{-2k_n}\le e^{-\delta n}$ for $n\ge\ln(32e^2)/\delta$.
- **Claim 4.3 (375–396).**
  - Case $E\cap S^*=\emptyset$ holds.
  - $j\le R+1$ (386): every $u\in E_0$ is within distance $j+1\le R+2$ (Lemma 2.8(b)), so $u$ lies in $B(y_0)\setminus(\pi\cup\{y_0^*\})$ and is not a partner of another ball. Also $\omega'\ge b$ on $P_0$, so $(j-1)a<(j-1)b$.
  - $j\ge R+2$ (387): maximality in $\omega$ together with (g2) gives $W'_{E_0}\le W_{P_0}+D_0$, while the window and (g3) give $W'_{P_0}>W_{P_0}+D_0$.
  - Two consecutive partners (391): $2D_0$ against two disjoint windows.
  - Conclusion and (L1): partners of turns inside a ball stay inside it (Lemma 2.8(a)), lie at a different level from $y^*$, and have $\omega'\le a<b\le\omega'_z$.
- **Remark 4.4 (398–400).** Correct. DKNPS (source line 729) assert that, when $\|z_0-y_0\|\le R$, the detour has $\omega'$-weight 0. But its first site can lie at distance $R+1$ (the paper's $d=2$ example is right). This is harmless for $[0,1]$ weights with $R\ge3$, but it breaks locality for weights unbounded above, as the 57 violations of the radius-$R$ variant in Table 2 show.
- **Lemma 5.1 (406–427).**
  - $s^*>-K$; $a_0$ exists because $\Prob(\omega_0>s)\to0$ as $s\uparrow s^*$; $D_0=a+K\ge0$; $m(b-a)>D_0$.
  - $G_2$ uses $s=\varepsilon\le1/(2d)$. $G_3$ uses $s=\varepsilon/2$, with partners on same-parity levels forming a strict chain.
  - Discards (4)–(5) (424): each index is in at most $R$ windows, so there are at most $R|A|/m=2|A|$ bad windows, *independently of $R$*.
  - The remaining turns satisfy (g1)–(g3), and $\kappa n-6\varepsilon n-2R-4\ge\kappa n/2$.
- **Theorem 5.2 (429–438).** $\delta=\tfrac12\min(\delta_4,\varepsilon/4)$, and each of the four terms is at most $e^{-2\delta n}$.
- **Lemma 6.1 (450–469).**
  - Partners are never shield sites (levels differ by the separation). $\pi$ stays all-1 in $\omega'$.
  - (L1) and (L2): the neighbours of $u=y^*$ on $\pi'$ have weight 1, so they lie on $\pi$.
  - Cost $p_*^{(2d-1)k_n}$, and $32[64\delta/(\kappa p_*^{2d-1})]^{k_n}=32e^{-2k_n}$.
- **Lemma 6.2 (471–501).**
  - Part (i): path count $e^{n(H(\beta_*)+\beta_*\ln(d-1))}$ times $e^{nH(\delta/\eta_0)}\rho_0^{n(1-\delta/\eta_0)}$ gives $e^{-\lambda n/4}$.
  - Part (ii): $|S_\pi|\le\delta n/\eta+s_1n+1\le s_0n$. $T$ maps into $\cE'$, and $\Pimax{x}(\omega')$ is exactly the set of maximal paths containing $S_\pi$.
  - $|\cT|\le2^{\delta n}e^{(n+1)H(s_0)}$; line 496 gives $2e^{-\delta_1n/2}$.
  - The final constant $\delta_2$ works, and $n_0$ does not depend on $x$.
- **Lemma 6.3 (505–530).**
  - $A(y,y')$ depends only on levels $\|y\|,\dots,\|y'\|-1$. This is the point of using $\Wt$ (U6). $\Prob(A)\le e^{-\delta_2r}$ because $r-D_0\ge(1-\delta_2)r$.
  - $\Prob(\cE_{\rm slab})\le e^{-m}$.
  - At most $\kappa m/4+\kappa m/16$ slabs are saturated.
  - Windows of length $2r$ contain the neighbouring slabs, and all terms $1-\omega\ge0$.
  - Discards: $\kappa n/4-7r-4\ge\delta_3n$. Final bound $e^{-\lfloor n/r\rfloor}+e^{-\kappa n}+e^{-\varepsilon n/2}\le e^{-\delta_3n}$.
- **Theorem 6.4 (532–542)** holds.
- **Proposition 7.1 (546–558).**
  - Each turn is adjacent to a non-$e_i$ step, so there are fewer than $2\beta\|x\|$ turns.
  - $x_n\in C_{1/3}$.
  - The trichotomy (a)/(b)/(c) holds, with $\Pimax{x}\subset\Pimax{n}$ and $2^{\delta n}\le2^{\delta'(n-1)}$.
  - $\Prob(\text{b})\le n^{d-1}e^{-\kappa(n-1)}$ via Proposition 3.2; final $\delta=\min(c,\kappa,\delta')/4$.
- **Proof of Theorem A (560–562)** holds.

## 4. Line-by-line check of Proposition B and the remarks

- **Preliminaries (566).** If $\Prob(\omega_0>s)\le e^{-cs}$ for all large $s$, then $\E e^{t\omega_0^+}<\infty$ for $t<c$. If $\Prob(\omega_0>s)\le e^{-cs^{1/d}}$, then $I<\infty$. Both consequences hold.
- **(ii) (568–593).**
  - The balanced point is in $C_\beta$ for $n$ large because $\beta<1-1/d$.
  - $L$ is the only path through all the corners. $A$ depends only on $\omega$ off $C$, and $A\ge0$.
  - $W_L-W_\pi>0$, because $C\setminus\pi\neq\emptyset$ and every $\omega_c>A\ge0$.
  - Inequality (4) (line 578) follows by independence.
  - Case $I<\infty$: $\E A\le C_1(n+1)$; $n_k$ satisfies $2C_1(n_k+1)\le s_k$; the bound is $e^{-o(n_k)}$.
  - Case $I=\infty$: $\E A\le(n+1)^d\E|\omega_0|$, using $|\Lambda_n|\le(n+1)^d$; $n_k+1=\lfloor(s_k/2C_2)^{1/d}\rfloor$; the bound is $e^{-o(n_k)}$.
  - "Applying this with $\delta/2$" correctly negates (T2).
- **(i) (595–597).** A path of length $n$ contains $c$ if and only if it is $L$. The same two cases apply with exponent 1.
- **Remark 8.1(1) (600).** Correct: (T2) together with the lower bound gives $\Prob(\omega_0>s)=O(e^{-\delta s/(2C_1(d-1))})$. **(3) (604)** is correct ("continuous" means atomless).
- **Remark 10.2 (701–713).** Correct.
  - Lemma 4.2 uses no moments.
  - Lemmas 5.1, 6.1–6.3 and Theorems 5.2, 6.4 use the moment hypothesis only through Corollary 3.3. The listed tail properties hold for every law.
  - (M′) together with (T2) gives (T1).
  - This is consistent with Proposition B: under heavy upper tails the staircase with $d-1$ turns is the unique maximal path with probability $e^{-o(n)}$, so (M) fails.
- **Corollary 1.1 (104–106)** follows directly from Theorem A and Proposition B. Question 10.3 (715–717) correctly invokes Remark 8.1(1): all polynomial moments give $I<\infty$.

## 5. Sources, quotation and bibliography

- **Quotation (71–75).** Verbatim from DKNPS source line 290, both the quoted sentence and the "next sentence". In my compiled copy of the arXiv source it is on p. 2, in Section 1. arXiv lists only v1 of 1801.05777.
- **Numbering in the footnote (71).** It matches the compiled DKNPS: Theorems 1–2, Propositions 3–4, Corollary 5, Lemma 6, Definition 7, Lemma 8, Lemmas 9–10, Definition 11, Lemma 12, Claim 1 (in the proof of Lemma 9) and Claim 2 (in the proof of Theorem 2).
- **(T1)/(T2) (62–63) versus DKNPS Theorems 1–2.** Identical, including the cone $C_\beta$ and the fact that $\delta$ depends on the law. The paper adds non-degeneracy and explains why point masses are trivial (77).
- **(U1)–(U7) (114–120).** These accurately describe DKNPS:
  - (U5) quotes the threshold $R-1$ (DKNPS source line 492) and the inequalities $W+1<W'$ (line 735) and $W+2<W'$ (line 743) correctly;
  - (U6) matches DKNPS line 639, whose bound needs $\omega_{x_j}\ge0$;
  - (U2) matches the transformations of Lemmas 9, 10 and Theorem 2.
- **Bibliography (727–780).** All 10 entries were checked against DOI metadata or the publisher's page:

| Key | Data in paper | Check |
|---|---|---|
| CPV | J. Stat. Phys. 131 (2008), no. 2, 357–379 | correct (doi 10.1007/s10955-008-9506-2) |
| CGGK | Ann. Appl. Probab. 3 (1993), no. 4, 1151–1169 | correct (10.1214/aoap/1177005277) |
| DKNPS | Ann. Probab. 48 (2020), no. 5, 2176–2188; arXiv:1801.05777 | correct (10.1214/19-aop1419) |
| GK | Ann. Appl. Probab. 4 (1994), no. 1, 76–107 | correct (10.1214/aoap/1177005201) |
| GGM | Ann. Probab. 45 (2017), no. 6A, 4071–4100 | correct (10.1214/16-aop1158) |
| KS | Braz. J. Probab. Stat. 24 (2010), no. 2, 300–320 | correct (10.1214/09-bjps032) |
| Lac | Electron. J. Probab. 17 (2012), no. 41, 1–17 | correct (10.1214/EJP.v17-1761; "no. 41" confirmed on the article) |
| Mar02 | Stochastic Process. Appl. 98 (2002), no. 1, 43–66 | correct (10.1016/s0304-4149(01)00142-9) |
| Mar06 | Markov Process. Related Fields 12 (2006), no. 2, 273–299 | correct (journal page math-mprf.org, article id1080) |
| Nak | J. Stat. Phys. 174 (2019), no. 2, 259–275 | correct (10.1007/s10955-018-2179-6) |

The content claims in the related-work paragraph (126) are also accurate. Nakajima's abstract states exponential growth of the number of optimal paths when the law has an atom, proved by configuration flipping. I found no written extension of DKNPS to countable or unbounded weights, which is consistent with the hedged novelty claim.

## 6. Simulations (evidence only; my code, in `/tmp/audit2`)

**Method.** Exact integer weights, so ties are exact. I used an antidiagonal dynamic program, vectorised over samples, where the count at $z$ is the sum of the counts of the maximising predecessors. It covers point-to-point (p2p) paths to $x=(n/2,n/2)$ and point-to-anywhere (p2a) paths with $n$ sites.

**Validation.** The program agrees with brute-force enumeration on 3300 random environments, with 0 mismatches.

**Laws.**

| Name | Law |
|---|---|
| geom | $\Prob(\omega=k)=2^{-k-1}$ |
| pois1, pois5 | Poisson(1), Poisson(5) |
| bern | fair $\{0,1\}$ |
| sqrtexp | $\lfloor E^2\rfloor$ with $E$ exponential, i.e. $\Prob(\omega\ge k)=e^{-\sqrt k}$ |
| zeta$\alpha$ | $\lfloor U^{-1/\alpha}\rfloor-1$, i.e. $\Prob(\omega\ge k)=(k+1)^{-\alpha}$ |

zeta3 is the paper's poly3. zeta1.5 has finite mean but $I=\infty$ in $d=2$.

### 6.1 Light tails (Theorem A regime), $d=2$, $B=4000$ per entry

| law | quantity | n=50 | 100 | 200 | 300 | 400 |
|---|---|---|---|---|---|---|
| geom p2p | mean $\log_2C/n$ | 0.1041 | 0.0999 | 0.0955 | 0.0945 | 0.0937 |
| | 1% quantile | 0.0200 | 0.0300 | 0.0450 | 0.0526 | 0.0576 |
| | $\Prob(\log_2C\le0.02n)$ | 0.0447 | 0.0035 | 0.0003 | 0 | 0 |
| geom p2a | mean / 1% quantile at n=400 | | | | | 0.0920 / 0.0566 |
| pois1 p2p | mean | 0.1189 | 0.1146 | 0.1105 | 0.1087 | 0.1086 |
| | 1% quantile | 0.0200 | 0.0400 | 0.0578 | 0.0639 | 0.0716 |
| | $\Prob(\log_2C\le0.02n)$ | 0.0283 | 0.0015 | 0 | 0 | 0 |
| pois5 p2p | mean | 0.0523 | 0.0509 | 0.0493 | 0.0480 | 0.0479 |
| | 1% quantile | 0 | 0.0100 | 0.0150 | 0.0211 | 0.0240 |
| | $\Prob(\log_2C\le0.02n)$ | 0.2570 | 0.1113 | 0.0325 | 0.0092 | 0.0027 |
| pois5 p2a | $\Prob(\log_2C\le0.02n)$ | 0.2640 | 0.1230 | 0.0423 | 0.0115 | 0.0025 |
| bern p2p | mean | 0.2493 | 0.2401 | 0.2374 | 0.2340 | 0.2331 |
| | 1% quantile | 0.0834 | 0.1217 | 0.1550 | 0.1666 | 0.1740 |

$C$ grows exponentially, at rate $\log_2C\approx cn$ with $c\approx0.094$ (geom), 0.109 (pois1), 0.048 (pois5) and 0.233 (bern). The 1% quantiles increase with $n$. The lower tail decays exponentially: for pois5, the hardest case, $\Prob(\log_2C\le0.02n)\approx e^{-0.012n}$ between $n=100$ and $400$, for both p2p and p2a. This is consistent with Theorem A (T1) and (T2). With an independent seed, my geom and bern rows reproduce the paper's Table 1 within Monte Carlo error. The paper has geom 0.1041/0.0992/0.0959/0.0937 and bern 0.2498/0.2408/0.2370/0.2328 at $n=50,100,200,400$.

### 6.2 Uniqueness events, $\Prob(C=1)$, p2p, $B=40000$

| law | n=10 | 20 | 40 | 80 |
|---|---|---|---|---|
| geom | 0.314 | 0.131 | 0.0242 | 0.00112 |
| pois1 | 0.273 | 0.0983 | 0.0138 | 0.000275 |
| sqrtexp | 0.319 | 0.152 | 0.0357 | 0.00248 |
| zeta1.5 | 0.288 | 0.135 | 0.0372 | 0.00647 |
| zeta3 | 0.0921 | 0.0242 | 0.00258 | 0 (p2a: 0.000225) |

At these sizes uniqueness comes from the generic small-$n$ mechanism and decays for every law, but more slowly for heavier tails (factor 5.7 from $n=40$ to $80$ for zeta1.5, against 21.6 for geom). The large-weight events of Proposition B are too rare to see directly, as the paper says (line 656). Hence 6.3.

### 6.3 The mechanism of Proposition B

**Deterministic step.** I set every corner weight to $A+1$, for four laws (two-sided geometric difference; $\lfloor U^{-2/3}\rfloor-G$; geom; zeta1.5), at $x=(10,10),(20,20),(5,5,5),(8,8,8)$, with 100 trials each. The staircase was the unique maximal path, of weight $W_L$, in **1600/1600** trials.

**Lower bound.** $LB_n=\E[\bar F(A_n)]\le\Prob(C=1)$, computed with the exact $\bar F$ and $B=1000$. For p2p, $x=(n/2,n/2)$ with corner $(n/2,0)$; for p2a, the endpoint is $(n-1)e_1$. Log-space evaluation for geom at $n=800$.

| law | quantity | n=50 | 100 | 200 | 400 | 800 |
|---|---|---|---|---|---|---|
| geom | $-\ln LB_n/n$ (p2p) | 1.232 | 1.412 | 1.466 | 1.547 | 1.588 |
| sqrtexp | $-\ln LB_n/n$ (p2p) | 0.304 | 0.228 | 0.168 | 0.122 | 0.0876 |
| zeta3 | $-\ln LB_n/n$ (p2p) | 0.216 | 0.133 | 0.078 | 0.045 | 0.025 |
| zeta1.5 | $-\ln LB_n/n$ (p2p) | 0.168 | 0.099 | 0.057 | 0.032 | 0.018 |
| zeta1.5 | median $A_n/n$ | 5.65 | 7.50 | 10.03 | 12.91 | 16.59 |
| sqrtexp | $-\ln LB_n/n$ (p2a) | 0.324 | 0.239 | 0.173 | 0.125 | 0.0888 |
| zeta1.5 | $-\ln LB_n/n$ (p2a) | 0.176 | 0.103 | 0.059 | 0.033 | 0.018 |

For the laws without an exponential moment, $-\ln LB_n/n$ decreases towards 0, i.e. $\Prob(C=1)\ge e^{-o(n)}$, as Proposition B predicts. For geom it increases, which is consistent with Theorem A. The geom, sqrtexp and poly3 rows agree with the paper's Table 3 within Monte Carlo error; the sqrtexp and poly3 rows match to about $\pm0.002$.

The zeta1.5 row ($I=\infty$) shows a competitor $A_n$ that grows faster than linearly, which is the basis of required revision 1.

### 6.4 Shipped outputs against the paper's tables

- **Table 1:** all 96 entries equal `code/counts_output.txt`.
- **Table 2:** every entry equals `code/surgery_output.txt`: instance counts, $\sum|S|$, the violation counts (0, 9, 4636, 57) and the violation kinds.
- **Table 3:** equals `code/propB_output.txt` after rounding.
- **Counts in the text:** "980 trials" (676) and "2100 random boxes" (611) match the outputs.
- **Truncation claim (611):** I recomputed the expected number of truncation events as $\approx9\times10^{-4}<10^{-3}$, so the claim holds.

## 7. Unverified items appear only as remarks

- The integrability-free version of Proposition B appears only in Remark 8.1(2) (line 602): "It seems ... appears to work. We do not claim this here."
- The abstract (53), the statement of Proposition B (94) and Corollary 1.1 (105) all assume $\E|\omega_0|<\infty$.
- The heavy-lower-tail case is posed as Question 10.1 (697–699).
- The last sentence of Remark 10.2 (712, "seems to give ...; we do not know how to close this gap") is hedged.
- Questions 10.3 and 10.4 are posed as questions.
- This matches the verified record (`targets/lpp-weights/AUDIT.md`: Theorem A valid with fixes; Proposition B valid with $\E|\omega_0|<\infty$; the integrability-free version not verified).

## 8. Writing rules and compilation

- **Author.** The sole author is Paata Ivanisvili, in both `\author` (46) and the PDF metadata (8; `pdfinfo` shows `Author: Paata Ivanisvili`). There are no affiliations or e-mail addresses.
- **Agent acknowledgment.** It appears exactly once, at line 725, in the Acknowledgments section, which is the last line of text before the references. A case-insensitive search of `main.tex` and `code/` for company or product names finds nothing else.
- **Compilation.** I compiled a copy in `/tmp/audit2/compile`. It gives 20 pages, with no LaTeX warnings and no undefined references or citations. Its text (`pdftotext`) is identical to the shipped `main.pdf`.

## 9. Optional suggestions (not required)

- **Corollary 1.1 (104–106):** add "Proof: combine Theorem A and Proposition B."
- **Line 656:** "For every law ... This is consistent with Theorem A" includes sqrtexp and poly3, which are outside Theorem A. The next sentence makes this clear, but "for every law of Theorem A" would be more precise.
- **Line 102:** the example law $\Prob(\omega_0\ge k)=e^{-\sqrt k}$ has $I<\infty$. Pointing this out would make the "order $n$" heuristic correct as it stands for that example (see required revision 1).

---

## Re-review of the revision

Revised `main.tex`: md5 `c480fb802a4800d0100c69cc351f6b09`, 791 lines. Shipped `main.pdf`: md5 `5e9dd9872235a6c22e9b7775f91e1f6d`, 21 pp. Line numbers in this section refer to the revised `main.tex`. I compared it with the audited version (md5 `8e9b6cd179862f61f95ba8fb16872d4b`) using `diff`. There are exactly ten changed passages: lines 53, 67, 102, 108–112, 121, 130, 507, 660, 710 and 783–787. All of them are listed in `REVISIONS.md`, and I read each in full. Nothing else in `main.tex` changed. The only new file is `code/RUNS.txt`; the scripts and outputs are unchanged. I did not read the first audit and know its requests only from `REVISIONS.md`.

### Final verdict: PASS

All three required revisions are made correctly. The other changes are accurate, and none introduces an error. They are the restriction of "(M) implies (T2)", the corrected account of how Lemma 6.2 replaces the gap, and the optional fixes. The revised paper compiles cleanly. Nothing further is required.

### My three required revisions

1. **Order of the large weights (line 102).** The paragraph now says that the total weight of the competing paths "is of order $n$ when $\int_0^\infty\Prob(\omega_0^+>s)^{1/d}\,ds<\infty$, and its mean is at most of order $n^d$ in general; in each case, without an exponential upper moment, such weights are not exponentially unlikely along a sequence of scales". This matches the proof of Proposition B, where $c_k\to0$ in both cases:
   - When $I<\infty$, $\E A\le C_1(n+1)$ (line 587), and the proof uses $\Prob(\omega_0>s_k)\ge e^{-c_ks_k}$.
   - When $I=\infty$, $\E A\le C_2(n+1)^d$ (line 592), and the proof uses $\Prob(\omega_0>s_k)\ge e^{-c_ks_k^{1/d}}$.

   "At most of order $n^d$" is the right formulation; "of order $n^d$" would overstate. For $\Prob(\omega_0\ge k)=(k+1)^{-3/2}$ in $d=2$, the median of $A_n/n$ in my simulation (Section 6.3) grows only from 5.65 to 16.6 between $n=50$ and $n=800$. The example $\Prob(\omega_0\ge k)=e^{-\sqrt k}$ now notes that the integral is finite ($\sum_k e^{-\sqrt k/d}<\infty$), so "weights of order $n$ suffice" is correct for it. The abstract (line 53) never gave an order for the weights, so it needs no change on this point. **Resolved.**
2. **The $d-1$ staircase corners (lines 53 and 102).** The abstract now says "a few large weights (one for paths of length $n$, and $d-1$ for paths from the origin to a point) force a unique maximal path". Line 102 begins "The mechanism is a bounded number of large weights: one at the end of a straight path for (i), and one at each of the $d-1$ corners of a staircase path for (ii)". Both match the proof, which pins the $d-1$ corners of a staircase for (ii) (lines 573–583; the factor $\Prob(\omega_0>a)^{d-1}$ is at line 583). The phrase "a single large weight" no longer occurs. **Resolved.**
3. **Where the lower exponential moment enters (line 112).** The sentence now reads "used in our proof only through Proposition 3.1, that is, in Corollary 3.3 (every maximal path has a positive density of turns) and, for (T1), in Section 7". This agrees with Remark 3.4. It also agrees with the proof of Proposition 7.1, where Proposition 3.1 supplies $\mu$ (line 555) and so controls event (a), $W^{(n)}_{\max}<\mu(n-1)$ (line 557). **Resolved.**

### Other changed passages

- **"(M) implies (T2)", now restricted (line 710, Remark 10.2; line 112).** The claim is now made only for purely atomic, non-degenerate laws with $\E e^{t_0\omega_0^+}<\infty$. I found the unrestricted statement correct in the first round (Section 4). The restricted one is weaker, so it remains correct, and the unchanged "Indeed, …" justification still covers it. It is consistent with Question 10.1 and with the end of the remark (line 716: "(M) under $\E e^{t_0\omega_0^+}<\infty$ and $\E\omega_0^-<\infty$"). Line 112 states the same restricted version.
- **The gap of DKNPS (line 121, item (U4); line 507, after Lemma 6.2).** Both passages now say that the gap $c$ is used in both parts of the proof of DKNPS Lemma 10, which is correct. In the source (`data/src/P121/exponentially-many-paths-finite5.tex`), the bound of at most $\delta n/c+1$ sites with weight below 1 (line 576) is used twice:
  - For $x\notin C_\beta$, it bounds the probability of a near-maximal path (equation (lj), line 579).
  - For $x\in C_\beta$, it bounds the number of modified sites ($\varepsilon=p^{\delta n/c+1}$ and the bound on $|\mathcal T(\omega')|$, lines 591–601).

  The replacements described also match the proof of Lemma 6.2. Part (i) uses $\eta_0$ and $\rho_0=\Prob(\omega_0>1-\eta_0)<1$ (lines 483 and 485). Part (ii) uses the event $H_\eta$, with $\Prob(H_\eta^c)\le e^{-s_1n}$ by Lemma 2.1(a) (lines 487, 494 and 502).
- **Proof of Corollary 1.1 (lines 108–110).** Correct. Since one of $\omega_0^\pm$ vanishes, $e^{s|\omega_0|}\le e^{s\omega_0^+}+e^{s\omega_0^-}$. With $s$ the smaller of the two exponents, $\E e^{s|\omega_0|}<\infty$, so Theorem A applies. The corollary's hypothesis $\E|\omega_0|<\infty$ is exactly what Proposition B needs for the "only if" part.
- **Related work (lines 67 and 130).**
  - [CPV] (arXiv:0707.0818) counts "$\rho$-open" paths, meaning that "the proportion of 1s in it is at least $\rho$" (p. 2 of the preprint).
  - [KS] (arXiv:0706.3626) counts directed paths with at least $\alpha n$ special sites in a Bernoulli environment.
  - So "paths with a prescribed density of open sites" fits both, and "open paths" is now attributed only to [GGM] and [Lac].
  - The new description of [Lac] matches its abstract: for $d\ge5$ and spread-out models, $Z_N/p^N=Z_N/\E Z_N$ decays exponentially for $p\in(p_c,p_c^{(2)})$, which is an intermediate phase.
- **[Zha] (line 130; bibliography, lines 784–787).** The arXiv record for arXiv:1905.12819 shows a single version (v1, 30 May 2019), a sole author (Yu Zhang), the cited title, and no journal reference. Its theorem concerns first-passage percolation on $\Z^2$ with $F(0)=p_c=\frac12$: with high probability the number of optimal paths lies between $\exp(n^{c_1})$ and $\exp(n^{c_2})$, where $1<c_1\le c_2<2$. So "studied the number of optimal paths on $\Z^2$ in the critical case, where a passage time vanishes with probability $p_c=\frac12$" is accurate. The entry is correct and in alphabetical order, and it does not affect the novelty statement.
- **Numerics (line 660).** The "six laws covered by Theorem A" are bern, geom, twosided, nonatomsup, acc0.2 and acc0.5. sqrtexp and poly3 are correctly described as not covered. This settles my optional suggestion.
- **`code/RUNS.txt` (new).** It agrees with the scripts' argument parsing and with the stored outputs:
  - 7 laws × 300 = 2100 validation boxes, with seed 7;
  - per-job seeding in `count_paths.py` and `surgery_check.py`;
  - seed 20261206 in `propB_mechanism.py`;
  - 6 laws × 5000 or 2000 instances in `surgery_output.txt`.

  I reran two commands on one core in `/tmp/audit2/rerun`. `python3 count_paths.py validate` reproduces `validate_output.txt` byte for byte, and `python3 count_paths.py bern,poly3 50 4000 2026` reproduces the two corresponding lines of `counts_output.txt`. I did not rerun the surgery checks, which use a 6-process pool.
- **Not applied: the footnote at line 71.** Leaving it unchanged is fine. It attributes the quotation and the numbering to arXiv:1801.05777v1, which I confirmed in the first round (Section 5).

### Compilation and writing rules

- I compiled a copy in `/tmp/audit2/compile_rev` with three `pdflatex` passes. It gives 21 pages, with no LaTeX warnings and no undefined references or citations. Its `pdftotext` output is identical to that of the shipped `main.pdf`.
- The sole author is still Paata Ivanisvili, in `\author` (line 46) and in the PDF metadata (line 8), and `pdfinfo` agrees.
- The disclosure line permitted by `BRIEF.md` (line 26) is unchanged. It is now at line 729 and is still the last line of text before the references.
- A case-insensitive search of `main.tex` and `code/` (including `RUNS.txt`) for company or product names and e-mail domains finds nothing else.

### Optional (no action needed)

- Line 67: "studied in [GGM, Lac] and [CPV, KS]" would read more clearly with "respectively".

---

## Re-review, round 2

Current `main.tex`: md5 `d9144b76b47a3dd3c80de217464749e8`, 791 lines. Shipped `main.pdf`: md5 `bcaba6123c1bbc08719dabbcc2c886e8`, 21 pp. Line numbers refer to this version.

### Final verdict: PASS

- **Only one sentence changed.** I compared this version with the one passed in the previous section (md5 `c480fb802a4800d0100c69cc351f6b09`). `diff` finds one changed line, 102, and within it only the third sentence. The rest of the paragraph, including the example $\Prob(\omega_0\ge k)=e^{-\sqrt k}$, is unchanged. The commit that made the change touched no file in `code/`, and `RUNS.txt` still has md5 `4441ece00cbb182eca83efa13d98b482`.
- **The new sentence is correct.** It reads: "That total weight is of order $n$ when $\int_0^\infty\Prob(\omega_0^+>s)^{1/d}\,ds<\infty$, and otherwise its mean is at most of order $n^d$; such weights are not exponentially unlikely along a sequence of scales, in the first case because there is no exponential upper moment, and in the second because the integral is infinite."
  - Both orders match the proof of Proposition B: $\E A\le C_1(n+1)$ when $I<\infty$ (line 587), and $\E A\le C_2(n+1)^d$ when $I=\infty$ (line 592).
  - The two reasons are exactly the two consequences stated at line 570. Without an exponential upper moment, the bound $\Prob(\omega_0>s)\le e^{-cs}$ fails for arbitrarily large $s$, for every $c>0$. If $I=\infty$, the bound $\Prob(\omega_0>s)\le e^{-cs^{1/d}}$ fails for arbitrarily large $s$, for every $c>0$.
  - The proof uses the first consequence for $I<\infty$, with weights above $2C_1(n+1)$ (line 587). It uses the second for $I=\infty$, with weights above $2C_2(n+1)^d$ (line 592).
  - The previous wording cited only the missing exponential moment, which by itself gives only the first case. The new wording names the reason for each case, so it is more precise. My item 1 remains resolved.
- **Compilation.** I compiled a copy in `/tmp/audit2/compile_r2` with three `pdflatex` passes. It gives 21 pages, with no LaTeX warnings and no undefined references or citations. Its `pdftotext` output is identical to that of the shipped `main.pdf`. Compared word by word with the PDF I passed, the only differences are the words of the changed sentence; everything else is reflow.
- **Writing rules.** The author is unchanged. A search of `main.tex` for company or product names finds only the permitted disclosure line (line 729).
