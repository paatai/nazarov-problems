STATUS (2026-12-09 20:06 UTC): COMPLETE — hostile audit of constructor D (fourth pass).

# Hostile audit D — `constructor_D.md` (fourth pass, 556 lines), target rademacher-exponent (N080)

Curated by Paata Ivanisvili

Auditor: hostile auditor (role of `targets/ROLES.md`). Inputs: `constructor_D.md`, `code_D/`, paper version 3
(`paper/rademacher-exponent/main.tex`: Definition 2.3, Proposition 6.1, Theorem 1.6, Lemmas 10.1–10.3, Corollaries 9.2,
10.4–10.6, Propositions 11.3, 11.6 (†), Problems 11.4, 11.7), `AUDIT.md`, `NOTE.md`. The blind reconstruction of this pass
was **not** read. Line numbers below refer to `constructor_D.md`. Scratch code and outputs: `code_hostile_D/`.

## 0. Bottom line

* **No fatal finding.** Every [proved] item was re-derived line by line (constants included). All survive.
* **One serious-in-kind, harmless-in-effect error (S1):** in Proposition D8 the ω-section family has VC dimension **3**, not 2,
  whenever $\mu_0<1$ (the empty section occurs). The conclusion ("bounded VC dimension does not give product sets") is unaffected.
* Nine minor findings (scope of corollaries, measurability remarks, novelty wording) and two numerics caveats; each has an exact fix below.
* Independent numerics (6 new scripts, exact arithmetic where it matters) confirm D2(a), D2(c) (all threshold cases, ±∞, ties),
  Step 1 of D11, the arc count and the counting step of D12(b)/D13 (with and without random constants), all four parts of D5, the D3/D4
  arithmetic, and the D8 error. Two `code_D` scripts rerun single-threaded give byte-identical outputs.

## 1. Verdict table

| Item (lines) | Verdict | Notes |
|---|---|---|
| Lemma D1 (92–104) | **VALID WITH FIXES** | M1: converse proved only for $\kappa\ge1$ |
| Theorem D2 (a)–(d) (114–155) | **VALID** | all constants checked; M5 on Remark (i) |
| D2 Remark (iv) dominance sets | not audited as proved ([sketch]) | consistent with semi-algebraic density theorems (§5) |
| Corollary D2′ (165–170) | **VALID** | |
| Proposition D9 (172–194), conditional on (†) | **VALID (conditional)** | M10: ledger typo $A'$ for $A''$ |
| Theorem D11 + robust form (196–220) | **VALID WITH FIXES** | theorem valid; M2 (consequence needs $b_j=0$), M3 ($\Theta_0$ measurable) |
| Proposition D12 (a), (b), consequences (222–241) | **VALID** | M4: measurability in (iii) unstated (true) |
| Theorem D13 + AP + random constants (243–265) | **VALID** | M6: "spectral spread" with $b\ne0$ means $\max|k|$; optional sharpening $s=N-1$ |
| Lemma D3 (276–289) | **VALID** | |
| Theorem D4 (291–311) | **VALID** | M7: novelty wording (for $b=0$ the power-level conclusions follow from D13) |
| Proposition D5 (313–345) | **VALID** | M8: Remark (i) "not counterexamples" proved only for $f$ on $\{k_j\}$ |
| Remark D10 (350–359) | **VALID** | |
| Proposition D6 + "what it shows" (363–388) | **VALID WITH FIXES** | proposition valid; M9: final sentence rests on heuristic point (3) |
| Proposition D8 (392–413) | **VALID WITH FIXES** | **S1**: ω-sections have VC dimension 3 if $\mu_0<1$ |
| Lemma W ⇔ Problem 11.4, $b=0$ (478–484) | **VALID** | |
| §6 (F′): no fixed-window model shows $\kappa^*>2$ | **VALID** | direct corollary of D13 |
| §6 numerics, §6 heuristics, [failed] list | labels correct | N1 (seeded search), N2 (section count) |

## 2. Findings

### Fatal
None.

### Serious

**S1 (Proposition D8, lines 65–66, 393–394, 403, ledger 538): "both section families have VC dimension 2" is false for $\mu_0<1$.**
For $\omega\notin Z$ the section $E_\omega$ is empty, so the ω-family is $\{\mathbb T\setminus\bigcup_{j\ni i}I_j\}_i\cup\{\emptyset\}$ (restricted
to cells). "Handled by duality" (line 403) misses $\emptyset$: three non-concurrent lines $l_1,l_2,l_3$ are shattered — the trace $\{l_1,l_2,l_3\}$ by
a point on none of them, $\{l_a,l_b\}$ by a point of $l_c$ off the other two ($q-1\ge1$ choices), $\{l_a\}$ by $l_b\cap l_c$, and $\emptyset$ by $\emptyset$.
Adding one set raises VC dimension by at most one, so the ω-family has VC dimension exactly 3. Brute force (`code_hostile_D/check_D8_vc.py`):
$q=2,3,5$: θ-family 2, ω-family without $\emptyset$ 2, with $\emptyset$ **3** (witness lines $0,1,3$ for $q=2$). The θ-family is fine (points
outside $Z$ lie in no θ-section, so they never belong to a shattered set; no θ-section is empty).
*Exact fix:* replace "both have VC dimension 2" by "the θ-sections have VC dimension 2 and the ω-sections VC dimension at most 3
(exactly 3 if $\mu_0<1$; exactly 2 if $\mu_0=1$ and $Z=\Omega$)", and in the proof add: "the ω-family is the dual family together with $\emptyset$,
and adding one set raises the VC dimension by at most one". Same change in §0 item 5 and the ledger ("VC dimension $\le3$").
The product bound is correct and can even be stated as $P(Y)m(H)\le\mu_0\frac q{(q+1)^2}\le\frac{\mu(E)}q$ (since $q^2+q+1\le(q+1)^2$);
brute-force maxima of $|X'||Y''|$: 4 ($q=2$, bound 10.89), 12 ($q=3$, bound 31.69).

### Minor

**M1 (Lemma D1, line 95, proof 98–100).** The converse $(\mathrm{SB}_\kappa)\Rightarrow(\mathrm{DI}_\kappa)$ as proved needs
$\log\frac2\nu+2c^{-\kappa}\log^\kappa\frac4\nu\le C\log^\kappa\frac2\nu$, true for $\kappa\ge1$ only. The equivalence still holds for every $\kappa>0$, because both
sides fail for $\kappa<2$ ($(\mathrm{SB}_\kappa)\Rightarrow(\mathrm{SB}_{\max(\kappa,1)})\Rightarrow(\mathrm{DI}_{\max(\kappa,1)})$, contradicting the lower bound $\kappa^*\ge2$).
*Fix:* state "for $\kappa\ge1$" or add that sentence.

**M2 (Theorem D11, robust form, lines 216–219).** "In the notation of Proposition 11.3 … a counterexample $E_j$ has the property … [proved]": Proposition 11.3 is
stated for admissible triples $(E_j,f_j,b_j)$ with random constants (paper line 1294), while D11 is proved only for $b=0$ (and the next sentence says
$b\ne0$ is open). *Fix:* insert "with $b_j=0$ (i.e. a counterexample to $(\mathrm{DI}_\kappa)$ itself)". The D13 Remark (262–263) and §7 (490–491) speak of
counterexamples to $(\mathrm{DI}_\kappa)$, which the paper defines with $b=0$ (paper line 79), so they are correct as written.

**M3 (Theorem D11, robust form, line 216).** "$\theta\in\Theta_0$ with $\int_{\Theta_0}P(E^\theta)\,d\theta\ge\nu/2$" needs $\Theta_0$ measurable (or a measurable subset with
the same property). *Fix:* add "measurable".

**M4 (Proposition D12, consequence (iii), lines 238–241).** "The ω-sections that are unions of at most $s$ arcs carry less than half of $\mu(E_j)$" uses
measurability of $\Omega'_s=\{\omega:E_\omega$ is a.e. a union of $\le s$ arcs$\}$. True: $\omega\mapsto\mathbf 1_{E_\omega}\in L^1(\mathbb T)$ is measurable and the set of
indicators of unions of $\le s$ closed arcs is compact in $L^1$. *Fix:* add this sentence.

**M5 (Theorem D2, Remark (i), lines 157–159).** "(b) with $K=2^s$ contains Corollary 10.5(a)" and "Corollary 10.5(b) is the case …": D2(b) gives
$\exp(C_{11}(s\log2+\log\frac{12}\mu)\log\frac{4A}\mu)$, whereas Corollary 10.5(a) gives $\exp(C_{13}(s+1)\log\frac2\mu)$, polynomial in $1/\mu$ for fixed $s$; and
Corollary 10.5(b) is bilinear in $p,g$. *Fix:* "contains Corollaries 10.5(a),(b) at the level of the power (up to an additive $O(L^2)$ in the exponent)".

**M6 (Theorem D13, Remark line 262, §0 line 48).** With random constants, the D13 version needs spectrum in $[-N,N]$; a short window far from $0$
is not covered. *Fix:* "spectral spread" = length of the smallest window containing $\mathrm{spec}(f)\cup\{0\}$ when $b\ne0$ (for $b=0$: any window).
*Optional sharpening:* a real trigonometric polynomial of degree $\le N-1$ has $\le2N-2$ zeros with multiplicity, and each component of
$\{Q_\omega<0\}$ uses two of them, so the sections have $\le\max\{1,N-1\}$ arcs; $s=N$ suffices and $20AN$ becomes $10AN$ (numerically the
maximum observed never exceeds $\max\{1,D\}$, `check_D13_arcs_out.txt`).

**M7 (Theorem D4 novelty, lines 52–55, 505–506).** "The first bound for twists depending on arbitrarily many signs over an arbitrary measurable $G$":
for $b=0$, Theorem D13 in the same file already gives, for **every** set (twisted products included), $\exp(C_{11}\log\frac{12}{pg}\log\frac{20AN}{pg})$, i.e. the
same power-2 / $(\mathrm{DI}_3)$ conclusions. What D4 adds is the bilinear form $(\ell_p+\log(N+1))\ell_g$ and random constants for windows not
containing $0$. *Fix:* say so in §0 item 2 and §8.

**M8 (Proposition D5, Remark (i), line 339).** "These sets are not counterexamples [proved]" is proved only for $f$ supported on $\{k_j\}$
(Proposition 6.1). For general $f$ and nowhere dense $G$ it is not proved (for arcs, Remark D10 covers it). *Fix:* "no counterexample among
functions supported on the aligned frequencies $\{k_j\}$".

**M9 (Proposition D6, "what it shows", lines 385–388).** "So $E_\mu$ is an explicit family on which no verified argument gives better than Theorem 1.4"
depends on point (3) (Corollary 10.6), which is marked [heuristic, not written]. *Fix:* "on which no verified argument based on exact product
subsets (Theorem 1.6, Corollaries 10.4, 10.5, D2, D12) applies; whether Corollary 10.6 applies is not settled (point (3))".

**M10 (ledger, line 526).** D9 row says $\pi(E)>A'L^3$; the statement uses $A''$. *Fix:* $A''$.

### Checked and found correct (main attack points)

* **D1.** Bathtub identity on the non-atomic $Q$; forward direction is Corollary 1.2(b)'s argument with $c=(2/C)^{1/\kappa}$; $t_0$ gives $\mu\{|f|<t_0\}\le\nu/2$ exactly.
* **D2.** (a),(b): $p=P(X_i)$ a.e. on $G_i$; $\int_\Theta p\ge\mu/2$; non-null $G_i\cap\Theta$ forces $P(X_i)\ge\mu/2$; constants $12/\mu$, $4AK/\mu$, $12K/\mu$, $4A/\mu$.
  (c): $\{F\le H\}$: right-continuity makes $S=[c_0,\infty]$ with $c_0\in S$ (also $c_0=-\infty$). $\{F<H\}$: left-continuity; $c_0\in S$ in alternative 1
  because the non-null set $\Theta\cap\{H=c_0\}$ has $\Psi(c_0)\ge\mu/2$; alternative 2 via continuity from below of $\{H\ge c\}\uparrow\{H>c_0\}$ and
  $c_1>\inf S\Rightarrow c_1\in S$; the cases $c_0=\pm\infty$ are as stated; sides $\mu/2$, $\mu/8$. Exact-arithmetic implementation of the
  literal procedure on 7312 random threshold sets with atoms, ties and $\pm\infty$ (`check_D2c_threshold.py`): containment and sizes hold in all
  cases (3839 "$\le$", 3473 "$<$", second alternative; minimum $P(X)/\mu=0.5$, $m(\Theta')/\mu=0.627$). For purely atomic $F$ the first
  "$<$" alternative cannot occur ($S$ is open at $c_0$), so it was tested separately with laws of $F$ mixing atoms and a uniform part
  (`check_D2c_strict_eq.py`, exact): 46 first-alternative and 2352 second-alternative instances, all checks pass. (d): averaging over pieces,
  then (c) in $\Omega\times G_i$; $24/\mu$, $32AK/\mu$.
* **D2′.** $C_jL^\kappa\le C'L(L+\log K)$ with $C_jL_j^{\kappa-2}\ge2C'$ for large $j$ gives $\log K\ge(C_j/2C')L_j^{\kappa-1}$.
* **D9.** Terminating the (11.2) recursion at $E$ when $\pi(E)\le A''L(y)^3$ adds one term $e^{C_{11}A''L(x)^3}$ to the maximum ($L(y)\le L(x)$);
  $\log$ of it $\le F(x)=\Lambda_*+C_6'L(x)^3$ once $C_6'\ge C_{11}A''$; $\pi(E)\ge\log6\log4$; Theorem 1.6 allows $\|b\|_\infty\le\|f\|/20$, so (2.1)
  applies to the admissible (strict) triples of Proposition 11.6; the doubling conclusion is rightly not claimed. Valid modulo (†).
* **D11.** Step 1: $1_{E^\theta}A_\theta$ is $\sigma(J_\theta)$-measurable, $B_\theta$ independent with mean 0, so the cross term vanishes and
  $\int_{E^\theta}|B_\theta|^2=P(E^\theta)\sum_{k\notin J_\theta}|a_k|^2\ge P(E^\theta)\|r\|^2$ because $|J_\theta|\le s$ and $S$ carries the $s$ largest coefficients; no
  regularity of $\theta\mapsto J_\theta$ is needed (Tonelli on $\int_E|f|^2$). Step 2 and the case split: $\tau\le\frac12$, $\min(\tau/2,\nu\tau/4)=\nu\tau/4$,
  $\frac18(\frac{19}{20})^2=0.1128>\frac1{10}$, $A\ge1$. Exact enumeration with arbitrary varying $J_r$ (`check_D11_step1.py`): cellwise and total ratios
  $\int_E|f|^2/(\nu\|r\|^2)\ge1.03$ in all trials (also for the bottom eigenvector). For $s=1$ one finds $T_E=\nu I$ exactly, as Step 1 predicts.
* **D12.** (a): $K=\lceil2/h\rceil\le3/h$, outer-measure subadditivity. (b): arcs merged into $\le s$ disjoint arcs, $\ge\ell K-2$ grid cells per arc,
  $\sum_jP(X_j)\ge K\nu-2s\ge K\nu/2$, $K\le5s/\nu$; (ii) components of finite unions of closed arcs of length $\ge\ell$ number $\le1/\ell$; the bound
  matches Corollary 9.2's form $\log\frac2\mu\log\frac2{\mu\ell}$ (paper line 1083).
* **D13.** Degree $N-1$ (window) / $2N$ (random constant), finite tie sets off $Z$, $Z$ measurable (finitely many signs), $\lambda$ chosen so that $\mu(E^*)=\nu$,
  $E^*$ minimizes $\int_E|f|^2$ among $\mu(E)=\nu$; AP version: $(\xi_{k_0+jd})_j\overset d=(\xi_j)_j$ and $\theta\mapsto d\theta$ preserves $m$.
  Independent root-based arc counts and grid counting on $E^*$ (`check_D13_arcs.py`, 48 trials: windows of $N\le8$ integers, and spectra
  in $[-N,N]$, $N\le3$, with random $b$, $|b|<\|f\|/20$; $\nu\in\{0.01,\dots,0.3\}$): arcs $\le\max\{1,D\}$ always ($D$ = degree of $Q_\omega$);
  $\max_jP(X_j)/(\nu/2)\ge2.44$.
* **D3.** Orthonormality of $(u_{jk}e(k\theta))_k$; Bernstein $|\partial_\theta Q|\le2\pi(N-1)dN$; with $R\ge16\pi N^2$ the net loss is $<d/16$; union bound $2Re^{-c_0d}$;
  $e^{c_0d}<\frac{22R}{3p}$, $R\le52N^2$, $\frac{22\cdot52}3=381.3\le6e^{4.2}=400.1$ (the case $2Re^{-c_0d}>p$ is consistent). Measurability of $K=Q(\phi(\omega),\omega)$ (Carathéodory).
* **D4.** $|b'|\le1$, $\widetilde S\le p(N+1)I$; $\dim\widetilde V\le d^\phi_W+1$ by min-max on the codimension-1 slice; $\int_0^1|f(\omega,\theta)-b(\omega)|^2d\theta\ge(1-\kappa)^2$
  since $\|f(\omega,\cdot)\|_{L^2(\mathbb T)}=1$ for every $\omega$; sandwich and $0.40125\ge0.4$; Lemma 10.1 applies to the curve with index set
  $W\sqcup\{*\}$, $\lambda_*=0$ (exactly as in the paper's proof of Theorem 1.6, paper line 1188); constants $1.7\cdot\log12=4.22\ge4.2$,
  $1.21\log12=3.007\ge3$, $\log5\le0.65\log12$, $1.65\le1.2\log4$, total $(7.4c_0^{-1}+2.41)\le8c_0^{-1}+3$ (`check_D5_exact.py`, last block).
* **D5.** Exact rational phases, all $2^d$ patterns (`check_D5_exact.py`): $0\le r_j\le\frac1{2(M-1)}$; max Rayleigh quotient on $U$ $\le0.12\cdot\frac{\pi^2d}{(M-1)^2}$;
  $\|P_U\eta\|^2\le0.25\cdot$bound for **every** ω; $\#\{\lambda<\frac12\}=d-1$ in all 30 cases $M\in\{4,\dots,24\}$, $d\in\{2,\dots,9\}$ (also where the sufficient condition
  fails); (c) whenever $d\pi\le M-1$; (d) single twist, $d\le7$: $r_jM_{j+1}\le0.504$, $d-1$ small eigenvalues, $\lambda_{\max}\approx d$; $4\pi^2/3072<\frac12$, $2\pi/32<1$.
  "$\log N$ necessary up to $\log\log N$" is correctly confined to the dimension bound of Lemma D3.
* **D10.** Continuity of $t\mapsto m(I_j\setminus(G+t))$; $K=\lceil2/g_1\rceil$, $\frac1K\ge\frac{g_1}3$, constants $\frac{18}{pg_1}$, $\frac{6A}{g_1}$.
* **D6.** $P(Y\setminus X)=0$; density points of $H$ lie in the closed set $G+\phi(\omega)$; $\phi(Y')\subset Z=\bigcap_{h\in H^*}(h-G)$ closed with
  $\phi_*(P|_X)(Z)\ge P(Y')>0\Rightarrow m(Z)>0$; Steinhaus on $\mathbf 1_{H^*}*\mathbf 1_{-Z}$ gives an interval in $H^*-Z\subset G$. The uniform example is correct.
* **D8 (rest).** $P(Y\setminus Z)=0$; $NN^{\mathsf T}=qI+J$, $N$ maps $\mathbf 1^\perp$ to itself with norm $\sqrt q$; $|X'||Y''|\le qn^2/(q+1)^2$; $\mu(E)=\mu_0q^2/n$.
* **W ⇔ 11.4.** One direction pointwise in ω; the other via an exact minimizer per sign pattern (finitely many signs, continuity in $t$) and
  truncation with the stated Lipschitz bounds; measurability of $\inf_t$ via rational $t$.

## 3. Numerics and labels

* **Reruns** (`code_hostile_D/rerun_code_D.txt`): `code_D/check_D12.py` and `code_D/twist_search.py`, single-threaded under `nice -n 10`, reproduce the
  stored outputs byte for byte.
* **New checks** (`code_hostile_D/`, each runs in seconds): `check_D8_vc.py`, `check_D2c_threshold.py`, `check_D2c_strict_eq.py`,
  `check_D11_step1.py`, `check_D13_arcs.py`, `check_D5_exact.py`, with outputs `*_out.txt`. All agree with the proved statements, except D8's
  VC claim (S1).
* **Labels.** No numerical or heuristic statement is presented as proved. §6 (F′) is a genuine corollary of D13. The "one free zero" law,
  the atom experiments, (E), (F), (F″) are tagged [numerical]; branch counting is [heuristic]; the five constructions are [failed].
* **N1 (§6 (B),(D), lines 420–424, §0 item 6).** "$\log$ ratio $=7.82$ … for **every** $N$" comes from (D), whose starts include the predicted
  optimum itself ($a_0=a_1=1/\sqrt2$, `twist_search2.py` line 40). The random-start search (B) finds only $6.08$ ($N=8$) and $7.05$ ($N=10$)
  (`twist_search_out.txt` lines 43–44). So the data show that the one-free-zero configuration is a local optimum that the search did not beat,
  not that it was found independently. *Fix:* state that (D) is seeded with the predicted configuration and quote the (B) values.
* **N2 (§6 (F), line 440).** "Its sections take 3 (at $\mu=2^{-4}$: 5) values": at $\mu=2^{-5}$ the winner also has 5 values in each variable
  (`general_search2_out.txt`, row $e=5$: Kth = Kom = 5). Cosmetic. The coefficient pattern $k=3,3,4,4,5,5,6$ is confirmed.

## 4. Repairs (all one-line)

1. S1: VC dimension of ω-sections $\le3$ ($=3$ if $\mu_0<1$); add the "one extra set" sentence; update §0 and the ledger.
2. M1: "for $\kappa\ge1$" (or the remark that both sides fail for $\kappa<2$).
3. M2: "with $b_j=0$". M3: "measurable $\Theta_0$". M4: measurability sentence for $\Omega'_s$.
4. M5: "at the level of the power". M6: define spectral spread when $b\ne0$; optionally $s=N$.
5. M7: credit D13 for the $b=0$ power-level conclusions; D4's contribution is the bilinear form and random constants.
6. M8: restrict Remark (i) to $f$ on $\{k_j\}$. M9: qualify the conclusion of D6's "what it shows". M10: $A''$ in the ledger.
7. N1, N2: as stated.

## 5. Novelty

Searched: the source paper (Nazarov–Nishry–Sodin, St. Petersburg Math. J. 25 (2014), arXiv:1301.0529); Nazarov's Turán lemma and its $L^p$,
$p\le2$, Remez-type form (Nazarov 1993); small-ball and minimum-modulus results for random trigonometric polynomials (Konyagin–Schlag 1999;
Yakir–Zeitouni; Cook–Nguyen, Discrete Analysis 2021; Borwein–Erdélyi sublevel bounds for trigonometric polynomials with many zeros); the bathtub
principle (Lieb–Loss, *Analysis*, Thm 1.14); semi-algebraic density theorems (Fox–Gromov–Lafforgue–Naor–Pach 2012; Fox–Pach–Suk, density and
regularity for semi-algebraic hypergraphs); Turán-type results for partial orders (Fox–Pach–Tóth); incidence-free sets in projective planes
(Haemers; De Winter–Schillewaert–Verstraëte, Electron. J. Combin. 19(4) (2012) P24; Stinson); Erdős–Hajnal for bounded VC dimension
(Fox–Pach–Suk, SoCG 2017 / DCG 2019).

| Item | Novelty | Adds to the verified results? |
|---|---|---|
| D1 | **KNOWN** (bathtub principle; the forward implication is Corollary 1.2(b)) | settles the NOTE §2 remark; no new inequality |
| D2(a),(b),(d), D2′ | **NEW AS FAR AS WE CAN TELL** (pigeonhole on top of Theorem 1.6) | yes: power 2 / $(\mathrm{DI}_3)$ for sets with few distinct sections in one variable; sharpens Prop. 11.3(b) |
| D2(c) | **KNOWN IN SUBSTANCE** as combinatorics (one-dimensional quantile argument; its rank-$r$ form, Remark (iv), is the bipartite dominance case of semi-algebraic density theorems with $\varepsilon^{C}$ sides) — the application is new | yes: first class with the power 2 whose sections depend on infinitely many signs and need not be unions of long arcs |
| D9 | **NEW** (routine modification of the (†) Proposition 11.6) | yes, conditionally: Problem 11.7 is needed on fewer sets |
| D11 | **NEW AS FAR AS WE CAN TELL** (conditional expectation plus Proposition 6.1) | yes, for $b=0$: extends Corollary 10.5(a) to signs varying with θ |
| D12 | **NEW AS FAR AS WE CAN TELL**, elementary | yes: (b) recovers Corollary 9.2 (up to constants) without the spreading scheme |
| D13 | **NEW AS FAR AS WE CAN TELL**: no small-ball or Turán-type bound polynomial in $N$ for arbitrary-coefficient Rademacher trigonometric polynomials and arbitrary $E\subset\Omega\times\mathbb T$ was found; known minimum-modulus/anticoncentration results concern flat i.i.d. coefficients and fixed θ, and the deterministic Turán–Nazarov bound is exponential in $N$ | yes — the strongest new item (power 2 for windows of length $\mu^{-O(1)}$, every set) |
| D3 / D4 | **NEW AS FAR AS WE CAN TELL** (paper's proof of Theorem 1.6 plus a Bernstein net) | partly: bilinear form and random constants on twisted products; the $b=0$ power-level conclusions already follow from D13 (M7) |
| D5 | **NEW AS FAR AS WE CAN TELL**, elementary | yes, as an obstruction: confirms the paper's remark after Problem 11.4 that $\|\widetilde S\|\le2$ and the uniform lower tail fail for twisted signs |
| D10 | elementary pigeonhole; **NEW** in this context | yes: Problem 11.4 with the power 2 for $G$ containing an arc of length $(pg)^{O(1)}$ |
| D6 | **KNOWN IN SUBSTANCE** as measure theory (Steinhaus-type argument); new as an observation here | conceptual (identifies where the product method cannot work) |
| D8 | **KNOWN IN SUBSTANCE**: point–line incidences of $PG(2,q)$ have bounded VC dimension and no large bicliques (failure of the strong Erdős–Hajnal property for bounded VC dimension is noted by Fox–Pach–Suk); the biclique bound is classical (Haemers; sharp value $q(q-\sqrt q+1)^2$) | conceptual only (the VC route fails) |
| Lemma W ⇔ 11.4 | reformulation, **NEW** as a formulation, trivial proof | conceptual |
| §6 numerics | new data; seeded where noted (N1) | evidence only |

Overall: a set of correct, mostly elementary extensions of the verified Theorem 1.6, Proposition 6.1 and Lemmas 10.1–10.2. The genuinely useful
new results are D13 (every set, band-limited $f$), D11, D2(a)/(b)/(c) and D12(b). $(\mathrm{DI}_3)$ for all sets is not claimed and not reached.
