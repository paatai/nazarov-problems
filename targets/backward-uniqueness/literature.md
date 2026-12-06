# Literature check — target backward-uniqueness (P134-Q3; status of P134-Q2)

Role: Literature. All searches were run on 2026-12-06 and all hit counts are as of that date.
Checked: Theorem B1 and the side results of `constructor_A.md` (version of 2026-12-06 06:13), against the question in `NOTE.md` §2.
This file judges novelty only. Correctness of B1 is for the auditors.

## 0. Verdict

| Item | Verdict |
|---|---|
| **B1.** For every $\gamma,\varepsilon>0$ there are a positive, compact, injective $A$, a Lipschitz $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}(\mathcal G)\le\gamma$, and a solution $x\not\equiv0$ of $(Ax)'=-x+\mathcal G(x)$ with $\sup\|x\|\le\varepsilon$ and $x=0$ on $[t',\infty)$. Together with $x_2\equiv0$, backward uniqueness fails. | **NEW AS FAR AS WE CAN TELL** |
| The same with $\mathcal G(x)$ replaced by $M(t)x$, $\|M(t)\|\le\gamma$ (linear, time-dependent) | **KNOWN in substance:** Miller 1973/74, after the change of variables in §2.1 |
| Mechanism: finite-time cascade through infinitely many modes | KNOWN: Pliś 1963; Miller 1973/74; Mandache 1998; Filonov 2001; Del Santo–Prizzi 2005 and 2022 |
| Lemma R: a curve with a global chord bound plus Kirszbraun's theorem gives an autonomous $\mathcal G$ | Standard tool (Kirszbraun 1934; Valentine 1945). We found no earlier use of it to break backward uniqueness. |
| Props N, V, H and Missing Lemma C1 (smoothness of $\mathcal G$ for this spiral family) | Specific to this construction; nothing related in the literature. NEW AS FAR AS WE CAN TELL (low stakes). |
| **P134-Q2** (smooth $\mathcal G$) | **STILL OPEN** in the literature. One sub-case appears to follow from classical results (§4, flagged for audit). |

**Closest prior work.**
- K. Miller:
  - "Non-unique continuation for certain ODE's in Hilbert space and for uniformly parabolic and elliptic equations in self-adjoint divergence form", Lecture Notes in Math. 316 (1973) 85–101;
  - announcement in Bull. AMS 79 (1973) 350–354;
  - full PDE paper in Arch. Rational Mech. Anal. 54 (1974) 105–117.
- Next closest: D. Del Santo, M. Prizzi, J. Math. Pures Appl. 84 (2005) 471–491, and Ann. Mat. Pura Appl. 201 (2022) (arXiv:2009.05659).

## 1. The question, and the cases where it is easy

Source: F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), DOI 10.3934/krm.2022012, arXiv:2203.14862, Zbl 1491.35344, hereafter NZ.
- In §5, NZ note (with a proof sketch: step 1 of their main proof applied to the difference) that forward uniqueness holds for Lipschitz $\mathcal G$ with small constant.
- They then ask whether backward uniqueness of small $L^\infty(0,\infty)$ solutions can fail in the same class.

Backward uniqueness cannot fail in two simple cases:
- **Finite dimension.** If $\dim\mathbb H<\infty$, Picard–Lindelöf applies (NZ's own remark).
- **Linear $\mathcal G$.** Let $\mathcal G=M$ be constant with $\|M\|\le\gamma<1$, take $A>0$, and put $K=A^{-1}$, $y=A^{1/2}x$. Then $y'=-K^{1/2}(I-M)K^{1/2}y$. The generator is sectorial, so the semigroup is analytic and injective, and there is no finite-time extinction (standard; see also the catalog entry for P134-Q2).

So any counterexample must be infinite-dimensional and genuinely nonlinear, and B1 is both.

## 2. Closest prior work and comparison

### 2.1 Miller (1973/74): the linear, time-dependent analogue

**Miller's Theorem 1 (Bull. AMS 1973; full proof in Arch. Rational Mech. Anal. 1974).**
- Equation: $u_t=((1+A+a)u_x)_x+(bu_y)_x+(bu_x)_y+((1+C+c)u_y)_y$ on $\mathbb R^2\times[0,\infty)$.
- Coefficients: $2\pi$-periodic in $x$ and $y$; $C^\infty$ in $x,y$; Hölder-$\tfrac16$ in $t$. The ellipticity ratio can be taken arbitrarily close to 1.
- Solution: $u$ is $C^\infty$, vanishes for $t\ge T$, and is not identically zero on any open subset of $\mathbb R^2\times[0,T)$.
- Construction, as outlined in the announcement: infinitely many time steps $T_n$ with $\sum T_n<\infty$. In step $n$ the solution passes from about $\cos(\lambda_nx)e^{-\lambda_n^2t}$ to about $\cos(\lambda_{n+1}y)e^{-\lambda_{n+1}^2t}$. This is the same kind of mode-to-mode cascade that B1 uses.

According to its title and secondary descriptions, the 1973 Lecture Notes paper also treats ODEs $u'=-A(t)u$ in Hilbert space with self-adjoint $A(t)$. We could not access its text.

**Translation into NZ form** (our own; please audit).
- Work on mean-zero functions on $\mathbb T^2$. The mean of Miller's $u$ is conserved, and $u$ vanishes for $t\ge T$, so the mean is $0$.
- Set $K=-\Delta$ and $A=K^{-1}$. Then $A$ is bounded, self-adjoint, positive, compact and injective, but not boundedly invertible.
- Set $x=K^{1/2}u$ and $U=\nabla K^{-1/2}$. $U$ is an isometry $L^2_0\to L^2(\mathbb T^2;\mathbb R^2)$, and $\operatorname{div}V=-K^{1/2}U^*V$.

Miller's equation $u_t=\operatorname{div}\big((I+P(t,\cdot))\nabla u\big)$ then becomes
$$\tfrac{d}{dt}(Ax)=-x-M(t)x,\qquad M(t)=U^*P(t)U .$$
Here:
- $M(t)$ is self-adjoint;
- $\|M(t)\|\le\sup|P(t,\cdot)|$, which can be made arbitrarily small;
- $\|M(t)-M(s)\|\le C|t-s|^{1/6}$;
- $x$ is smooth, bounded, nonzero for $t<T$, and zero for $t\ge T$.

So the linear, time-dependent version of the NZ question already has a negative answer in Miller's work.

**What Miller does not give: autonomy.**
- Write $g(t)=M(t)x(t)$. A map $\mathcal G$ with $\mathcal G(x(t))=g(t)$ and $\mathrm{Lip}(\mathcal G)\le\gamma$ exists if and only if $\|g(t)-g(s)\|\le\gamma\|x(t)-x(s)\|$ for all $s,t$. Necessity is trivial; sufficiency is Kirszbraun's theorem.
- Miller's Hölder coefficients give no such global chord bound. We found no paper that turns Miller's example, or any other linear one, into an autonomous Lipschitz example.
- The usual trick of adding time as a state variable is not available. A component with $\tau'=1$ cannot be written as $(a\tau)'=-\tau+\mathcal G_\tau(\cdot)$ with $\mathrm{Lip}\,\mathcal G_\tau$ small.

B1's contribution is exactly this missing step, carried out in NZ's degenerate formulation: an explicit curve that satisfies the global chord bound, followed by Kirszbraun's theorem.

### 2.2 Other cascade constructions (same mechanism, different settings)

- **Pliś**, Bull. Acad. Polon. Sci. 11 (1963) 95–100. The prototype: non-unique continuation for elliptic equations with Hölder coefficients.
- **Mandache**, Math. Phys. Anal. Geom. 1 (1998) 273–292, and **Filonov**, J. Math. Sci. 106 (2001) 3078–3086. Counterexamples to unique continuation for elliptic divergence-form equations with Hölder coefficients; Filonov's solution has compact support. These are cascades in space.
- **Del Santo–Prizzi 2005** (J. Math. Pures Appl. 84, 471–491).
  - Backward uniqueness holds if the coefficients are Osgood-continuous in $t$.
  - For every non-Osgood modulus there is a Pliś-type counterexample.
- **Del Santo–Prizzi 2022** (Ann. Mat. Pura Appl. 201; arXiv:2009.05659).
  - Uniqueness holds if the Osgood constant blows up like $t^{-\beta}$ with $\beta<1$ at the final time.
  - For every $\epsilon>0$ there is a counterexample whose time-Lipschitz constant is $\le Ct^{-(1+\epsilon)}$.
  - In their words, the borderline $\epsilon=0$ "remains essentially open". They refer to Del Santo–Jäh, in the proceedings volume *Progress in Partial Differential Equations* (eds. Ruzhansky, Reissig).

All of these are linear and non-autonomous, with real symmetric principal parts. None has an autonomous nonlinear term.

We scanned the citing works by title, and by abstract where the title was ambiguous:

| Paper | Citing documents (zbMATH, operator `rf:`) | Citing works (OpenAlex) |
|---|---|---|
| Miller, Arch. Rational Mech. Anal. 1974 | 58 | 115 |
| Miller, Lecture Notes in Math. 1973 | 3 | 13 |
| Miller, Bull. AMS 1973 | not searched | 17 |
| Del Santo–Prizzi 2005 | 10 | not searched |

The citing works are mostly linear unique-continuation or backward-uniqueness results, inverse problems, spectral or numerical papers, and surveys. A few are nonlinear but elliptic, for example sublinear (non-Lipschitz) equations. None constructs backward non-uniqueness for an autonomous evolution equation with a Lipschitz nonlinearity.

### 2.3 Positive theorems: why B1 does not contradict them

**Classical backward-uniqueness theorems.**
- Lions–Malgrange (Math. Scand. 8 (1960) 277–286).
- Agmon–Nirenberg (Comm. Pure Appl. Math. 16 (1963) 121–239; 20 (1967) 207–229).
- Bardos–Tartar (Arch. Rational Mech. Anal. 50 (1973) 10–25).
- Ghidaglia (Nonlinear Anal. 10 (1986) 777–790).
- Kukavica (Proc. AMS 135 (2007) 2415–2421).

These treat $u'+\mathcal A(t)u=f$ with a symmetric principal part that is Lipschitz in $t$ and a lower-order $f$. The most general condition we found is Ghidaglia's, $\|f\|^2\le K(\mathcal Au,u)+K\|u\|^2$, as Kukavica summarizes it.

Escauriaza–Seregin–Šverák (Arch. Rational Mech. Anal. 169 (2003) 147–157), used by Seregin–Šverák for Navier–Stokes, also concerns lower-order terms: $|\partial_tu+\Delta u|\le c(|\nabla u|+|u|)$ in a half-space.

**Why none of them applies in NZ form.**
- Let $e=x_1-x_2$, $w=A^{1/2}e$ and $K=A^{-1}$. Then $w'=-K^{1/2}(I-M(t))K^{1/2}w$.
- If $\mathcal G\in C^1$, $M(t)=\int_0^1D\mathcal G(x_2+se)\,ds$. If $\mathcal G$ is only Lipschitz, $M(t)$ is any operator with $\|M(t)\|\le\gamma$ and $M(t)e(t)=\mathcal G(x_1)-\mathcal G(x_2)$.
- The perturbation $K^{1/2}MK^{1/2}$ has the same order as $K$. It is not symmetric in general. For Lipschitz $\mathcal G$ it has no regularity in time.

**Attractor-theory surveys.**
- Raugel, "Global attractors in partial differential equations" (handbook chapter, 2002).
- Miranville–Zelik (handbook chapter, 2008).
- Zelik, survey on inertial manifolds (arXiv:1303.4457).

For autonomous semilinear parabolic equations $u'+\mathcal Au=F(u)$ with $F:H\to H$ Lipschitz, Raugel and Zelik get injectivity of the solution semigroup from Bardos–Tartar, Ghidaglia or Kukavica. Miranville–Zelik only remark that $S(t)$ need not be one-to-one in general. The non-injective examples in these surveys are maps, or delay equations, where non-injectivity comes from the phase space of histories.

**Di Giorgio–Lunardi–Schnaubelt** (Proc. London Math. Soc. 91 (2005) 703–737) note, citing Miller, that parabolic evolution operators are in general not one-to-one. They call describing the kernel an important open problem.

### 2.4 Other areas searched (nothing relevant)

- **Works citing NZ: none.** We checked four indexes: OpenAlex, OpenCitations, zbMATH (`rf:`) and a rate-limited citation-graph API. There is no later joint paper by Nazarov and Zumbrun.
- **Works citing Pogan–Zumbrun and related papers.**
  - Counts: Pogan–Zumbrun, Kinet. Relat. Models 12 (2019), 10; Pogan–Zumbrun, J. Differential Equations 264 (2018), 8; Zumbrun 2018 (arXiv:1612.06489), 5; Métivier–Zumbrun, Kinet. Relat. Models 2 (2009), 15.
  - Topics: kinetic shocks, Boltzmann and Landau profiles, hydrodynamic limits. None is about backward uniqueness.
  - We grepped the arXiv sources of 2608.23056, 2605.24392, 2501.04399, 2411.00971, 2602.05981 and 2402.01581 for "nazarov|backward uniq": 0 matches.
  - Zumbrun's 12 arXiv papers after NZ are unrelated.
- **Implicit and degenerate equations $(\mathcal Mu)'+\mathcal Lu=f$.** Carroll–Showalter (monograph, 1976), Showalter's papers on degenerate parabolic problems, DiBenedetto–Showalter (SIAM J. Math. Anal. 12 (1981)) and Favini–Yagi (monograph, 1999) treat forward well-posedness, regularity and analytic semigroups. Nothing on backward non-uniqueness.
- **Kinetic boundary layers.** Bardos–Caflisch–Nicolaenko (Comm. Pure Appl. Math. 39 (1986) 323–352), Coron–Golse–Sulem (Comm. Pure Appl. Math. 41 (1988) 409–435) and Ukai–Yang–Yu (Comm. Math. Phys. 2003) study half-space problems with incoming data, which is the forward problem in NZ's sense. Backward uniqueness is not discussed.
- **Finite-time extinction.**
  - $C_0$-semigroups: extinction happens for transport-type (non-analytic) semigroups and cannot happen for analytic ones (a research-level math Q&A site, question 164182; arXiv:0907.4812 on superstable semigroups).
  - Nonlinear contraction semigroups (Brezis; Belaud–Díaz, J. Convex Anal. 17 (2010) 827–860): extinction comes from non-Lipschitz absorption such as $\operatorname{sign}u$ or $u^q$ with $q<1$.
  - In the variable $y=A^{1/2}x$, B1's flow is $y'=-K^{1/2}(I-\mathcal G)(K^{1/2}y)$, generated by a single-valued, strongly monotone operator with no singular absorption. We found no extinction example of this kind.
- **Energy cascades.**
  - Tao (J. Amer. Math. Soc. 29 (2016) 601–674): finite-time blowup through a quadratic cascade. Not related to small-Lipschitz backward uniqueness.
  - Inertial-manifold counterexamples (Romanov 1994; Eden–Kalantarov–Zelik, Russian Math. Surveys 68 (2013) 199–226): their nonlinearities couple modes but are Lipschitz $H\to H$, so backward uniqueness holds; Zelik's survey cites Ghidaglia and Kukavica for this.
- **Names in the task.** For Kozono and Fefferman we found no work on backward non-uniqueness; Kozono's papers here concern Navier–Stokes well-posedness and regularity criteria. "Plaut" presumably means Pliś (covered in §2.2).
- **Fully nonlinear equations.** Unique continuation for $F(D^2u)=0$ is known for $F\in C^{1,1}$ and open for merely Lipschitz $F$ (Armstrong–Silvestre, Math. Res. Lett. 18 (2011) 921–926). B1 is an abstract analogue (a Lipschitz nonlinearity of the same order), but its $\mathcal G$ is non-local, so it says nothing about that PDE question.

## 3. Side results in `constructor_A.md`

- **Lemma R** (Kirszbraun reduction). The tool is classical: Kirszbraun, Fund. Math. 22 (1934) 77–108; Valentine, Amer. J. Math. 67 (1945) 83–93. Its use here is routine. Searches for it in evolution problems found only irrelevant hits:
  - OpenAlex full text "backward uniqueness" AND Kirszbraun: 2;
  - arXiv Kirszbraun AND (evolution OR parabolic OR uniqueness): 1.
- **Props N, V, H and Missing Lemma C1** (B2, B3).
  - These concern how differentiable Kirszbraun-type extensions can be along this spiral family. We found nothing related; they are NEW AS FAR AS WE CAN TELL, but low stakes.
  - Their conclusion is that this mechanism can never satisfy NZ's smoothness hypotheses (no bounded $D^2\mathcal G$). This agrees with the heuristic in the catalog entry for P134-Q2: smooth $\mathcal G$ keeps $\|M'\|$ bounded near $t'$, while the cascade needs $\|M'\|\to\infty$.
  - For B3 ($C^1$ or $C^{1,\alpha}$ $\mathcal G$), the relevant extension theory in Hilbert space is $C^{1,1}$ extension of real-valued 1-jets (Wells, J. Differential Geom. 8 (1973) 135–152; Le Gruyer, Geom. Funct. Anal. 19 (2009) 1101–1118). We know no vector-valued version that would apply directly. Not searched in depth.

## 4. Status of P134-Q2 (smooth $\mathcal G$)

**Literature verdict: STILL OPEN.**
- No work cites NZ (four indexes), and the authors have no later paper on it.
- No abstract theorem we found covers it. In the smooth case NZ Theorem 1.3 gives $M\in C^1([t_0,\infty);\mathcal L(\mathbb H))$ for every $t_0>0$. But:
  - $M(t)$ is in general not self-adjoint, so the skew part of the form has the same order as the symmetric part;
  - for indefinite $A$ (the Boltzmann application, where $A$ is multiplication by $\xi_1/\langle\xi\rangle$, NZ §4) the $w$-equation is forward–backward.

**Observation (unverified; for the auditor, not a claim).** The sub-case where $A\ge0$ and $D\mathcal G(x)$ is self-adjoint for every $x$ (for example $\mathcal G=\nabla\Phi$), with $\mathcal G$ as in Q2, appears to follow from classical results:
1. Let $x_1,x_2\in L^\infty$ be two solutions that agree on $[t',\infty)$, and put $e=x_1-x_2$. By NZ Theorem 1.3 both are $C^\infty$ on $(0,\infty)$, with bounded derivatives on $[t_0,\infty)$.
2. So $M(t)=\int_0^1D\mathcal G(x_2+se)\,ds$ is self-adjoint, satisfies $\|M\|\le\frac14$, and is $C^1$ on $[t_0,t']$.
3. Then $w=A^{1/2}e$ solves $w'+B(t)w=0$. Here $B(t)$ is the operator of the symmetric form $b(t;v,v')=\langle(I-M(t))K^{1/2}v,K^{1/2}v'\rangle$ on $V=D(K^{1/2})$, which satisfies:
   - coercivity: $b\ge\frac34\|K^{1/2}v\|^2$;
   - $|\partial_tb(t;v,v)|\le\frac43\|M'(t)\|\,b(t;v,v)$.
4. The Lions–Malgrange (or Agmon–Nirenberg) log-convexity theorem gives $w\equiv0$ on $[t_0,t']$ for every $t_0>0$, hence $x_1=x_2$.

If this is right, any counterexample to Q2 needs a non-self-adjoint $D\mathcal G$ or an indefinite $A$. We did not find this combination stated anywhere. It is a two-line consequence of NZ Theorem 1.3 and Lions–Malgrange and should not be counted as a result.

**Relation to B1.** B1's $\mathcal G$ is not smooth. According to the constructor (Props N, H), this is unavoidable for the mechanism, so B1 leaves Q2 open.

## 5. Query log (2026-12-06)

### OpenAlex (API, no key)

| Query | Hits | Relevant |
|---|---|---|
| `cites:W4293193617` (NZ; the arXiv DOI resolves to the same record) | 0 | — |
| `cites:W2963161256` (Pogan–Zumbrun, Kinet. Relat. Models 2019) | 10 | none on backward uniqueness |
| `cites:W2565606583` (Pogan–Zumbrun, J. Differential Equations 2018) | 8 | none |
| `cites:W2811012075` (Zumbrun 2018) | 5 | none |
| `cites:W2121171830` (Métivier–Zumbrun 2009) | 15 | none |
| `cites:W43715332` (Miller, Lecture Notes in Math. 1973) | 13 | none autonomous or nonlinear |
| `cites:W4246962425` (Miller, Bull. AMS 1973) | 17 | none |
| `cites:W2152492042` (Miller, Arch. Rational Mech. Anal. 1974) | 115 | none |
| title/abstract "backward uniqueness" AND (counterexample OR nonuniqueness) | 3 | Miller (Bull. AMS); two papers by Carasso (irrelevant) |
| title/abstract "backward uniqueness" AND Lipschitz | 12 | positive results, or coefficients non-Lipschitz in $t$ |
| title/abstract "non-unique continuation" OR "nonunique continuation" | 12 | Miller ×3, Buonocore–Manselli 2000, Maxwell system 2012, others; all linear |
| full text "backward uniqueness" AND Kirszbraun | 2 | irrelevant (a 2008 thesis; an unbounded-attractor paper, arXiv:2209.13286) |
| full text "backward uniqueness" AND "degenerate evolution" | 5 | NZ, plus 4 irrelevant |
| full text "degenerate evolution equation" AND "backward uniqueness" | 4 | NZ, plus 3 irrelevant |
| full text "backward uniqueness" AND "kinetic shock" | 1 | NZ |
| full text "Nazarov and Zumbrun" / "Nazarov-Zumbrun" | 0 / 0 | — |

### arXiv (API and listing search)

| Query | Hits | Relevant |
|---|---|---|
| `all:"backward uniqueness"` | 65 | all titles scanned; none on the $(Ax)'$ form or on Lipschitz cascades |
| listing search "backward uniqueness" counterexample | 0 | — |
| `au:Zumbrun` | 139 | the 12 after NZ (up to 2510.09287) are unrelated |
| `au:Nazarov AND au:Zumbrun` | 1 | NZ |
| `all:"degenerate evolution equation"` / `...equations` | 15 / 15 | NZ, Pogan–Zumbrun ×3, Zumbrun, and unrelated papers (e.g. 2609.03136, control theory) |
| `all:"implicit evolution equation" OR ...equations` | 2 | irrelevant |
| `all:"backward uniqueness" AND all:Lipschitz` | 6 | positive results (Del Santo–Jäh–Paicu, Del Santo–Prizzi, Wu–Zhang ×2, Kinra–Mohan, 2606.16904) |
| `all:"backward uniqueness" AND all:degenerate` | 1 | ultraparabolic operators (2605.26993), positive |
| `all:"backward uniqueness" AND all:"Hilbert space"` | 1 | Barbu–Röckner (stochastic), positive |
| `all:Kirszbraun AND (all:evolution OR all:parabolic OR all:uniqueness)` | 1 | Kirszbraun extension on graphs, irrelevant |
| `all:"non-unique continuation" OR all:"nonunique continuation"` | 3 | irrelevant |
| `all:"finite time extinction" AND all:Lipschitz` | 3 | irrelevant |
| `all:"backward non-uniqueness" OR all:"backward nonuniqueness"` | 0 | — |
| `all:"kinetic boundary layer" AND all:uniqueness` | 0 | — |
| `all:"Sobolev type equation" AND all:backward` | 1 | regularization of backward problems, irrelevant |
| `all:"backward uniqueness" AND all:cascade` | 0 | — |
| `all:"unique continuation" AND all:"Hilbert space" AND all:"differential equation"` | 1 | irrelevant |
| `all:"logarithmic convexity" AND all:counterexample` | 0 | — |

### zbMATH Open (API)

| Query | Hits | Relevant |
|---|---|---|
| "backward uniqueness" & Lipschitz & nonlinear | 4 | positive results |
| "backward uniqueness" & counterexample | 0 | — |
| "backward uniqueness" & degenerate | 4 | positive results (e.g. Chabrowski–Johnson 1976) |
| "nonunique continuation" | 7 | linear examples |
| Nazarov & Zumbrun | 1 | NZ, document 7563270 (no review text) |
| `rf:7563270` (documents citing NZ) | 0 | operator checked: `rf:3408189` (Bardos–Tartar) returns 63 |
| `rf:3454219` (citing Miller, Arch. Rational Mech. Anal. 1974) | 58 | none autonomous or nonlinear |
| `rf:3417955` (citing Miller, Lecture Notes in Math. 1973) | 3 | none |
| `rf:2194467` (citing Del Santo–Prizzi 2005) | 10 | all linear positive results |

### Other citation indexes

- OpenCitations (index v2), citations of doi:10.3934/krm.2022012: 0.
- A rate-limited citation-graph API, citations of arXiv:2203.14862: 0. One call succeeded; later calls returned HTTP 429.

### General web search (5 links per query)

Earlier queries (exact strings not preserved; about 15 queries; none found an example of B1's type). Topics:
- NZ together with backward uniqueness or counterexample;
- Miller's non-unique continuation (abstract Hilbert-space ODE, and the Bull. AMS text);
- Del Santo–Prizzi and Osgood sharpness;
- Kukavica's log-log convexity;
- finite-time extinction of semigroups;
- injectivity of parabolic evolution operators (Di Giorgio–Lunardi–Schnaubelt);
- unique continuation for fully nonlinear equations with Lipschitz $F$;
- Tao's cascade;
- implicit and degenerate equations (Showalter, Favini–Yagi);
- uniqueness for kinetic boundary layers;
- the Ghisi–Gobbino–Haraux decay-rate paper (backward uniqueness for lower-order nonlinearities; irrelevant).

Later queries (exact strings):

| Query | Result |
|---|---|
| "Hale infinite dimensional dynamical systems semigroup one-to-one backward uniqueness autonomous parabolic equation Miller example not injective attractor" | 5 links (attractor surveys, Miller's Bull. AMS paper); nothing new |
| "finite time extinction nonlinear contraction semigroup maximal monotone operator single-valued example Hilbert space self-adjoint perturbation Brezis extinction criterion 0 in interior" | 5 links; extinction there comes from non-Lipschitz absorption |
| "Zelik inertial manifolds finite-dimensional reduction dissipative PDEs survey counterexample rotation modes backward uniqueness fails nonlinearity Eden Kalantarov Romanov" | 5 links; none |
| "Kozono backward uniqueness Navier-Stokes OR abstract evolution equation; Fefferman backward uniqueness counterexample Lipschitz nonlinearity" | 5 links; none |

## 6. Limitations

- **Coverage.** MathSciNet was not available, and a general academic search engine could not be queried automatically. Citation coverage therefore rests on OpenAlex, zbMATH Open, OpenCitations and arXiv. OpenAlex full-text coverage is partial.
- **Tool problems.** The zbMATH web interface refused automated access, so its API was used instead. The arXiv API was rate-limited, but all queries eventually completed.
- **Miller's Lecture Notes paper.** We did not read the abstract-ODE paper; its content is inferred from the title, the Bull. AMS announcement and the citing papers. The translation of Miller's parabolic example into NZ form (§2.1) is ours and should be audited.
- **Search method.** We searched by keywords and citation links. A construction like B1's, made in passing inside a paper on another topic (for example nonlinear semigroup theory), could be missed. Non-English literature was reached only through zbMATH.
