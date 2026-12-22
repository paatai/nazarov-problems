STATUS (2026-12-09 13:01 PT): VERIFIED (hostile + blind), third pass: log-spiral vertices — Mellin–Floquet pencil, dichotomy (bounded doubling index unless infinite-order vanishing), S(h) < ∞ for |β| m_X < 1 (any Lipschitz constant), gauge extension, |β| ≤ 1.15 certified for ψ = 0.3 + 0.5 cos 2x, non-monotone exact modes. See AUDIT.md.
# Target boundary-doubling-lipschitz — is the boundary doubling index bounded in Lipschitz domains? (P132-Q1 / N099)

**Update, 22 December 2026: the question is answered. The index can be unbounded for every d ≥ 3, already in C¹ domains with arbitrarily small Lipschitz constant (sheet N099; `../lipschitz-cone-nodal-count/AUDIT.md`). For d ≥ 3 there is also no quantitative bound. The text below, with its words STILL OPEN, PARTIAL and [open], shows the state of 8 and 9 December 2026.**

Status: literature verdict STILL OPEN for d ≥ 3 (catalog/openness/C2_nodal.md, block "### P132-Q1"). Locked note (note-writer =
constructor A, first pass, 2026-12-08). Claim tags: [proved] (pointer to a written proof; "audit pending" until AUDIT.md says
otherwise), [conditional on X], [numerical], [failed], [heuristic], [sketch] (standard argument outlined), [computation, formal], [open], [to prove].

## 1. Source (verbatim)
A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, *The sharp upper bound for the area of the nodal sets of Dirichlet Laplace
eigenfunctions*, Geom. Funct. Anal. 31 (2021), no. 5, 1219–1244; arXiv:2104.09012 (= "LMNN"). Verified in the arXiv v1 TeX
(`data/src/P132/DnodalArxiv.tex`) and PDF text (`data/pdf/P132.txt`); page numbers = arXiv v1 PDF.

(D) §3.1 "The doubling index inside the domain", p. 5, eq. (3) (TeX l. 211–214):
> Let $h\in C(\overline{\Omega})$ be a non-zero harmonic function in a domain $\Omega\subset\R^d$. For each $x\in\overline{\Omega}$ and $r>0$, we define
> $H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2$ and $N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$, and, with some abuse of language, we call $N_h(x,r)$ the
> doubling index of $h$ in $B=B(x,r)$.

(Lip) Definition 1, §2.1, p. 3 (TeX l. 137–141): $\partial\Omega$ is $\tau$-Lipschitz in $B=B(x,r)$, $x\in\partial\Omega$, $\tau\in(0,1)$, if there are an
isometry $T$ with $T(0)=x$ and $f:B^{d-1}(0,r)\to\R$, Lipschitz with constant $\le\tau$, $f(0)=0$, such that
$\Omega\cap B=T(\{(y',y'')\in B^d(0,r): y''>f(y')\})$; notation $\partial\Omega\cap B\in Lip(\tau)$.

(L4) Lemma 4, §3.2 "The doubling index on the boundary", p. 6 (TeX l. 249–253):
> Let $\Omega$ be a domain in $\R^d$. For any $\varepsilon>0$, there exists $\tau_\varepsilon>0$ such that if $\tau<\tau_\varepsilon$, $\partial\Omega\cap B\in Lip(\tau)$, where
> $B=B(x,R),\ x\in\partial\Omega$, and $h\in C(\overline{\Omega})$ is a non-zero harmonic function in $\Omega$, $h=0$ on $\partial\Omega\cap B$, then
> $N_h(x_0,r)\le(1+\varepsilon)N_h(x_0,2r)$, for any $x_0\in\overline{\Omega}\cap\frac14B$ and $r<R/16$.

(Q) Remark after Lemma 4, p. 6 (TeX l. 255–259):
> We remark that a stronger result holds when the boundary of the domain is smooth. For example for the case of a $C^{1,Dini}$ domain
> the inequality (8) can be replaced by $N_h(x_0,r_1)\le(1+\varepsilon)N(x_0,r_2)$ when $r_1<r_2<R/8$, see [KN]. Thus for $C^{1,Dini}$ domains, we
> know that the doubling index over balls centered on $\partial\Omega\cap B$ stays uniformly bounded. We do not know if this is still true for
> Lipschitz domains. For the case of the domains with small Lipschitz constant, we can conclude only that the doubling index $N_h(x_0,r)$
> does not grow faster than $r^{-a}$ with some small positive $a$ as $r\to0$, which is sufficient for our purposes.

## 2. Precise statements
Notation. $d\ge2$; $B(x,r)$ open ball; $\log$ natural. For $L\in(0,\infty)$, "$\partial\Omega\cap B\in Lip(L)$" means (Lip) with $\tau$
replaced by $L$ (LMNN restrict to $\tau<1$; for $L\ge1$, $\Omega\cap B$ may be disconnected, which is harmless, see (d) below).
Standing hypotheses (H$_L$): $\Omega\subset\R^d$ a domain; $B=B(x,R)$, $x\in\partial\Omega$, $\partial\Omega\cap B\in Lip(L)$; $h\in C(\overline\Omega)$ harmonic in $\Omega$,
$h\not\equiv0$, $h=0$ on $\partial\Omega\cap B$. Put
$$S(h):=\sup\{N_h(x_0,r):\ x_0\in\partial\Omega\cap\tfrac14B,\ 0<r<R/16\}.$$
- **(Q$_L$) [main statement attacked]** Under (H$_L$), is $S(h)<\infty$? (Qualitative: the bound may depend on $h$.)
- (Q$_\tau$), (Q$_{C^1}$): the same for $L=\tau<\tau_0(d)$ small, resp. for $\partial\Omega\cap B$ a $C^1$ graph. These are the weakest open versions
  (LMNN give only $r^{-a}$ there); a counterexample in a $C^1$ domain would answer every version negatively.
- (Q-quant): is $S(h)\le\Phi_{d,L}(M(h))$ with $M(h):=\sup\{N_h(x_0,r): x_0\in\partial\Omega\cap\frac14B,\ R/64\le r<R/16\}$ and $\Phi_{d,L}$ independent of
  $\Omega,h$? (This is the form in which the $C^{1,\rm Dini}$ and convex results hold.)

Ambiguities and the interpretation fixed here:
(a) "Lipschitz domains": any constant $L<\infty$ (the paper's Definition 1 requires $\tau<1$, and Lemma 4 needs $\tau<\tau_\varepsilon$).
(b) Centres $x_0\in\partial\Omega\cap\frac14B$ (the remark speaks of "balls centered on $\partial\Omega\cap B$"); Lemma 4 is stated for $x_0\in\overline\Omega\cap\frac14B$.
(c) "Uniformly bounded" = bounded over $x_0$ and $r$ for fixed $h$; the uniform-in-$h$ form is (Q-quant).
(d) $N_h(x_0,r)\in[0,\infty)$ is well defined for every $x_0\in\overline\Omega$, $r>0$: $H_h(x_0,r)>0$ because $h\not\equiv0$ on the connected $\Omega$
    cannot vanish on the open set $B(x_0,r)\cap\Omega\neq\varnothing$, and $H_h(x_0,2r)<\infty$ since $h$ is bounded on the compact $\overline\Omega\cap\overline B(x_0,2r)$.
    The map $(x_0,r)\mapsto N_h(x_0,r)$ is continuous, so only $r\to0$ matters in $S(h)$ (constructor_A Lemma 1.1).
(e) Typo in the proof of Lemma 4 (TeX l. 291): the displayed "$N_h(x_0,r)=\int\ldots/\int\ldots$" lacks the log; irrelevant.

## 3. Known results (exact forms)
- Interior (LMNN eq. (4), TeX l. 216–219): $B(x,2R)\subset\Omega\Rightarrow N_h(x,r)\le N_h(x,R)$ for $r<R$ (spherical harmonics; Landis, Agmon, Almgren).
- Flat or real-analytic boundary: odd reflection reduces to the interior case; bounded.
- $C^{1,\rm Dini}$: $N_h(x_0,r_1)\le(1+\varepsilon)N_h(x_0,r_2)$, $r_1<r_2<R/8$ (LMNN remark (Q), from Kukavica–Nyström, Proc. AMS 126 (1998) 441–446;
  earlier Adolfsson–Escauriaza, CPAM 50 (1997), $C^{1,\alpha}$). Bounded.
- Convex domains: Adolfsson–Escauriaza–Kenig, Rev. Mat. Iberoam. 11 (1995): monotone boundary frequency; bounded.
- $Lip(\tau)$, $\tau<\tau_\varepsilon$ (in particular $C^1$): Lemma 4 (L4); iterating, $N_h(x_0,2^{-k}r_0)\le(1+\varepsilon)^kN_h(x_0,r_0)$, i.e. growth at most
  $C(r_0/r)^a$ with $a=\log_2(1+\varepsilon)\le2\varepsilon$; §3.4 (p. 8, TeX l. 339–343): $N^*_h(Q_1)\le(2s(Q)/s(Q_1))^{2\varepsilon}N_h^*(Q)$. Mechanism: the
  Kukavica–Nyström estimate (6) for star-shaped $\Omega\cap B(x_1,R)$ (Lemma 3: star-shaped w.r.t. $x_1=x_0+\tau re_d$ if $\tau<1/4$), after smoothing.
- Quasiconvex Lipschitz domains: almost monotonicity of the doubling index (Zhu–Zhuge, Adv. Math. (2026), arXiv:2303.02046; per the
  openness block, not re-verified here): "There is no obvious evidence showing that this property can be extended to more general domains."
- $d=2$: yes for every Lipschitz (even chord-arc) domain, per the openness block's own remark (conformal map, reflection, quasisymmetry);
  not found stated in the literature; cf. the conformal method of Vita, Bull. LMS 58 (2026), arXiv:2405.04388 (Lin's problem, planar).
- General Lipschitz domains with large constant, $d\ge3$: nothing (not even an $r^{-a}$ bound). Kenig–Zhao, arXiv:2212.01541 (non-Dini $C^1$
  examples with large singular sets) do not concern the doubling index. Related open problem: Lin's boundary uniqueness (P132-Q2).

## 4. Case split / sub-questions
1. $d=2$, any $L$: conformal map to a disc, Schwarz reflection, Koebe distortion, quasisymmetry. Tractable → constructor_A Theorem A.
2. Exact cones $\{t\omega: t>0,\omega\in\Sigma\}$, any $d$, at the vertex: separation of variables ⇒ $r\mapsto N_h(0,r)$ nondecreasing → Theorem B.
3. Domains that are exact cones near every boundary point with finitely many cone types (polyhedral Lipschitz graphs), any $d$, any $L$:
   vertex monotonicity on every stratum + compactness + induction on strata → Theorem C.
4. Cones over $C^{1,\rm Dini}$ spherical domains (any $L$, any $d$): the vertex monotonicity of item 2, plus Dini-flatness at lateral points via a
   scale-local, explicit-constant form of LMNN Lemma 4 ($N_h(p,\rho)\le(1+84\tau)N_h(p,2\rho)$, $\tau<1/64$) → constructor_A Theorems D, E.
   Log-spiral cones in $d=3$ reduce exactly to the vertex (constructor_A Proposition E.2).
5. Polynomial growth $N_h(x_0,r)\le C(R/r)^{a(d,L)}$ for arbitrary $L$, $d\ge3$: needs a boundary three-ball inequality with constants depending
   only on $(d,L)$ [open]. The smallest missing lemma for boundedness is conical almost-monotonicity with an error linear in the deviation from a
   cone (constructor_A §7, ML1) [open].
6. Counterexample search, $d=3$: $C^1$ non-Dini "slowly twisting cones"; log-spiral and log-periodic (self-similar) Lipschitz cones; multiscale
   non-conical boundaries. By constructor_A Theorems A–E and §3, a counterexample must have $d\ge3$, be non-convex, and not be uniformly Dini-flat
   at its bad points. Those points must not be polyhedral, exactly conical, or conical with Dini-flat sides. Bounded doubling forces finite
   vanishing order, so infinite-order vanishing of $h$ at one boundary point would already be a counterexample.
7. (Q-quant) in each tractable class.

## 5. Forbidden / false routes
- Iterating $N(r)\le C\,N(2r)+C'$ with $C>1$ gives only polynomial growth; boundedness needs deviations from monotonicity that are summable
  over dyadic scales (Dini-type) or exact structure.
- Rellich/Almgren monotonicity needs star-shapedness of $\Omega\cap B(x_1,\rho)$ w.r.t. a point $x_1$ near $x_0$ at every scale; for large $L$ no such
  point exists in general (LMNN Lemma 3 needs $\tau<1/4$).
- Positive solutions / boundary Harnack control only one-signed $h$; the difficulty is sign-changing $h$.
- Conformal maps exist only for $d=2$; quasiconformal flattening in $d\ge3$ produces bounded measurable coefficients, for which unique
  continuation fails in the interior (Pliś, Miller): forbidden.
- Compactness/blow-up arguments need a class closed under rescaling with exact (or summably approximate) conical structure.
- Boundedness of $N_h(x_0,\cdot)$ at each single point is not enough: $S(h)$ is a supremum over $x_0$ as well.
- [failed] Log-convexity at the vertex of a log-spiral cone via the conformal Killing field $x\cdot\nabla+\beta\partial_\varphi$, which is tangent to $\partial T$. In the rotating
  cylinder frame, the zero-energy identity leaves a sign-indefinite gyroscopic term $4\beta\|u\|^2\langle Wu,Ju\rangle$ (constructor_A §7, H3).

## 6. Claims ledger
**Coordinator's verdict (2026-12-08 12:12 PT; `AUDIT.md`):** C1–C5 below are VERIFIED (hostile audit + blind reconstruction), with the fixes listed
in `AUDIT.md`; Proposition E.2 is hostile-only (Lemma G proved in `audit_hostile.md`). Credit: Theorem C known in substance (Cai–Zhuge,
arXiv:2403.00279, Lemma 4.1); Theorem B classical; Lemma D.1 = LMNN Lemma 4; uniformly Dini-flat ⇔ C^{1,Dini} (known); new as far as we can tell:
Theorem E, Proposition E.2, the explicit bounds of D.4, Theorem A as written (folklore-level). **N099 PARTIAL (modest).**

| # | Claim | Tag | Where |
|---|---|---|---|
| C1 | Theorem A: $d=2$, any $L$: $S(h)<\infty$ | [proved, audit pending] | constructor_A §2 |
| C2 | Theorem B: vertex monotonicity of $N_h(0,\cdot)$ in exact cones over any open $\Sigma\subset S^{d-1}$ with $\lambda_1(\Sigma)>0$ | [proved, audit pending] | constructor_A §3 |
| C3 | Theorem C: polyhedral Lipschitz graph domains, any $d$, any $L$: $S(h)<\infty$ | [proved, audit pending] | constructor_A §4 |
| C4 | Polynomial growth for arbitrary $L$, $d\ge3$ | [open] | constructor_A §7 |
| C5 | Counterexample in $d=3$ | [open] | constructor_A §7 |
| C6 | Theorem D: $N_h(p,\rho)\le(1+84\tau)N_h(p,2\rho)$ for $\partial\Omega\cap B(p,17\rho)\in Lip(\tau)$, $\tau<1/64$; uniformly Dini-flat $\Rightarrow S(h)<\infty$; explicit bounds for $C^1$ moduli | [proved, audit pending] | constructor_A §5 |
| C7 | Theorem E: Lipschitz graph cones with Dini-flat lateral boundary (e.g. circular cones and their complements), any $d$, $L$: $S(h)<\infty$ | [proved, audit pending] | constructor_A §6 |
| C8 | Log-spiral cones ($d=3$): $S(h)<\infty$ iff the vertex doubling is bounded | [proved, audit pending, modulo a standard flattening lemma] | constructor_A Prop. E.2 |
| C9 | ML1: conical almost-monotonicity, $N_h(x_0,\rho)\le(1+C\beta)N_h(x_0,2\rho)$ for $(1+\beta)$-bi-Lipschitz perturbations of cones | [open] | constructor_A §7 |
