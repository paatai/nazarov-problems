# Hostile audit 1 (architecture + literature) — schwartz-interpolation (N163 / P138-Q1)

Curated by Paata Ivanisvili. Auditor role: hostile auditor 1 with the literature-novelty duty (see `targets/ROLES.md`).
Version audited: `constructor_A.md` as committed in c3b7b8b ("schwartz-interpolation: constructor A (YES claimed, unaudited)"),
read in full together with `NOTE.md`. Sources checked: KNS arXiv TeX `data/src/P138/main.tex` (git-ignored copy) and the journal
version (J. Math. Phys. Anal. Geom. 21 (2025) 84–130); Cassese–Ramos arXiv:2503.15733v1 TeX source (in `/tmp`, not in the repo);
D. Vogt's survey "Operators between Fréchet spaces" (Wuppertal manuscript N_03b) and Vogt's paper "Interpolation of nuclear
operators and a splitting theorem for exact sequences of Fréchet spaces" (Wuppertal manuscript N_12); the abstract of
Meise–Vogt, *Einführung in die Funktionalanalysis* (Vieweg 1992), §30 "Ein Splittingsatz".

Status of this file: FINAL (2026-12-07). Verdict summary: §V. Verdict block appended to `AUDIT.md`.

Numbering: the task message and `NOTE.md` §6 number the claims C1–C8 (C7 = Theorem 5.2, C8 = Main Theorem); `constructor_A.md` §8
uses C1–C10 (C7 = Lemma 5.1, C8 = Theorem 5.2, C9 = Main Theorem). This report uses the NOTE/task numbering.

## 0. Scope
Audit of §1, §2 (Lemma 2.1, Prop. 2.2, Lemma 2.3, Thm 2.4, Prop. 2.5, Cor. 2.6 and the necessity remark), §5 as it feeds §2,
§6, §7; sanity check of the statements of Lemma A (§3), Lemma B (§4), Lemma 5.1 and Theorem 5.2 against their use; literature
novelty.

## L. Literature-novelty check (done 2026-12-07)

### L1. The question and the conjecture (exact sources)
- KNS question: A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, arXiv:2306.14013, published
  J. Math. Phys. Anal. Geom. 21 (2025), no. 1, 84–130 (doi:10.15407/mag21.01.04). The sentence "we do not know whether there
  exists a similar interpolation formula convergent in the topology of the Schwartz space" is present in arXiv v1 (`main.tex`
  lines 539–540) **and unchanged in the journal version** (after Corollary 2.2). Numbering in the journal version: Claim 1.7
  (= arXiv Claim 1), Theorem 1.8 (= arXiv Theorem 2), Corollaries 2.1, 2.2 (= arXiv Corollaries 1, 2). The norm typo in the
  definition of $\mathcal H_{s,p,q}$ is also unchanged in the journal version, so the NOTE's correction is still needed; I checked
  that the corrected norm (space weight $|x|^{2ps}$, frequency weight $|\xi|^{2qs}$) is the one forced by the sampling weights
  $(1+|\lambda|)^{(2s-1)p+1}$ (Riemann sums with gaps $\asymp|\lambda|^{1-p}$) and by the last display of KNS §6.1.
- Conjecture: G. Cassese, J. P. G. Ramos, *On the regularity of Fourier interpolation formulas*, arXiv:2503.15733 (v1, 19 Mar 2025;
  only version). Conjecture `conj:KNS-frame` (Conjecture 4.5 in the arXiv HTML numbering, stated in Remark 4.4): "Every
  $\mathfrak s$-frame for $\mathcal S$ induced by a pair of sequences as in Theorem 2 of [KNS] is a strong frame." Theorem 2 of KNS
  is about **separated** supercritical pairs, so the conjecture is exactly "X complemented in $E\cong\mathfrak s\oplus\mathfrak s$
  for separated pairs" (for separated pairs $|\lambda_n|\asymp|n|^{1/p}$, $|\mu_n|\asymp|n|^{1/q}$, so the Köthe space $E$ of the
  constructor equals $\mathfrak s(\mathbb Z)\oplus\mathfrak s(\mathbb Z)$ with the same topology). They write (§4, after the
  Fréchet-frame discussion): "While Conjecture … seems to be out of reach with our current methods". Their positive results:
  Thm 1.2 (perturbed Radchenko–Viazovska nodes, even functions), Thm 1.3 (even sequences with gaps $\le c|x|^{-D}$, $D>7/2$), both
  via sc-Fredholm perturbation arguments; Cor. 4.2 (absolutely convergent formula ⟺ range complemented in $\mathfrak s\oplus\mathfrak s$).
- The "false Fréchet-frame claim" is [FFS] = S. Pilipović, D. T. Stoeva, N. Teofanov, *Frames for Fréchet spaces*, Bull. Cl. Sci.
  Math. Nat. Sci. Math. 32 (2007) 69–84, Theorem 5.3 / Corollary 5.4 (as cited by CR). **The NOTE's "2005 paper" is a slip: CR's
  bibliography gives 2007.** The false implication, as reproduced by CR, is "(2) the range $\{(g_i(f))\}$ is nuclear and has (DN)
  and (Ω) ⟹ (3) the range is complemented in $\mathfrak s$", i.e. exactly the route listed as forbidden in NOTE §5.

### L2. Searches (all on 2026-12-07)
- OpenAlex `filter=cites:W4406677856` (KNS; the only OpenAlex record of KNS, found by title search): 29 citing works, all titles
  scanned; abstracts read for the 12 Fourier-uniqueness/interpolation ones. `filter=cites:W4415286868` (CR): 3 citing works
  (Lysen arXiv:2509.17600; Zhang–Yang arXiv:2608.12094 on the Leech-lattice auxiliary-function conjecture; Jensen–Pilod–Ramos
  arXiv:2611.17073 on discrete unique continuation). None addresses Schwartz-convergent formulas for general supercritical pairs.
- A second citation index (public API) for arXiv:2306.14013: 29 citing works, same set plus 2504.02741, 2505.04286, 2608.10121,
  2611.18418 (abstracts read; unrelated to the question).
- arXiv API (sorted by date, results since 2025-01-01 listed and scanned): `abs:"Fourier interpolation"` (41 total);
  `abs:"uniqueness pair" OR abs:"uniqueness pairs"` (109); `abs:supercritical AND abs:Fourier AND abs:uniqueness` (8);
  `abs:"interpolation formula" AND abs:Schwartz` (6; only CR since 2025); `abs:Kulikov AND abs:Nazarov AND abs:Sodin` (7);
  `abs:"Fourier uniqueness"` (15); `abs:"crystalline measures"` (16); `abs:complemented AND abs:frame AND abs:Schwartz` (0);
  Fréchet-frame searches (3; Pilipović–Stoeva 2017/2019, not about this question).
- Full-text greps (arXiv sources, in `/tmp`) of the closest works for "Cassese", "complemented", "Schwartz topology",
  "independent of $s$", "strong frame": Lysen arXiv:2509.17600 (critical/asymmetric pairs; cites CR only for perturbed RV pairs),
  Lysen arXiv:2605.03679 (discrete Hardy uncertainty principle: decay transfer for supercritical pairs), Lysen arXiv:2605.23079
  (discrete Pauli pairs), Berghaus–Bondarenko–Radchenko–Seip–Sun arXiv:2512.18677 (RV basis functions; not a Riesz basis in the
  KNS space), Bondarenko–Seip arXiv:2608.13468 (Fourier-invariant functions with dense zero sets; negative answer to a RV question),
  Jensen–Pilod–Ramos arXiv:2611.17073. No hit on the conjecture.
- D. Radchenko, *Fourier uniqueness pairs and interpolation formulas*, 9ECM proceedings (EMS Press, published 2026-10-14,
  doi:10.4171/9ecm/40, open access; read in `/tmp`): §4.1 discusses KNS and asks only the **critical** question ("is it a tight
  uniqueness pair, and is there a well-behaved interpolation formula?"); nothing on the supercritical Schwartz question.
- General web search (3 queries: KNS/CR conjecture 2026; "strong frame" Schwartz Fourier interpolation 2026; (DN)/splitting + Fourier
  interpolation): only KNS, CR, Lysen and a machine-generated review page of CR; nothing newer.

### L3. Verdict on novelty
**NEW AS FAR AS WE CAN TELL.** As of 2026-12-07 the KNS question (Q) for general supercritical pairs and the CR conjecture
"KNS-frame" are open in the literature: no paper proves or refutes them; the known positive cases are CR Thms 1.2–1.3 (dense or
perturbed even sequences), and RV-type arithmetic formulas in the critical case. I also found no prior use of the
(DN)/(Ω)-splitting + K-closedness mechanism for Fourier interpolation; CR explicitly discuss (DN)/(Ω) only to show that properties
of the range alone cannot decide complementedness, which the constructor does not use (see §A3 below). Caveat: novelty of the
*mechanism* is distinct from correctness; see the audit sections.

## A. Architecture audit: §1, §2, §5 (as it feeds §2), §6, §7

"l. N" refers to `constructor_A.md` at c3b7b8b, "KNS l. N" to `data/src/P138/main.tex`.

### A1. §1: standing reductions and facts used
- **Weights.** All of §2 uses only (F1), (F2) and the weights $w_s$ of KNS Theorem 2 (KNS l. 474–486, quoted correctly). The exponent
  $e(s)=(2s-1)p+1$ (resp. $(2s-1)q+1$) is affine in $s$, which makes the identity $w_k=\sqrt{w_{k_0}w_m}$ for $m=2k-k_0$ (used in
  Prop. 2.5) exact: $\tfrac12(e(k_0)+e(m))=p(k_0+m)-p+1=e(k)$.
- **The "moreover" clause of (F1).** In the source it is the sentence after Theorem 2 (KNS l. 487–489: "if the expression in the
  brackets is finite for a function $f\in\mathcal H$, then $f$ belongs to the space $\mathcal H_{s,p,q}$"), proved at KNS l. 1754–1758
  (finitely many added points; the a priori inequality of KNS §6.1 holds for every $f\in\mathcal H$ with both sides possibly infinite).
  The constructor uses it only in Lemma 2.1(c), for $f\in H_s\subset\mathcal H$. Correct.
- **R1 = KNS Claim 1** (KNS l. 440–468). Re-checked: the greedy rule "keep $\lambda_m$ iff $\lambda_n^{p-1}(\lambda_m-\lambda_n)\ge\delta$"
  ($\lambda_n$ = last kept point) gives $p$-separation, and for large $l$ every new gap satisfies $\gamma_l^{p-1}(\gamma_{l+1}-\gamma_l)<a+2\delta$
  (split the gap at $\lambda_{m-1}$ and use $\lambda_n<\lambda_{m-1}$); with $a+2\delta<\frac12$ the sub-pair is supercritical. A formula for
  the sub-pair, padded with $a_\lambda=0$, $b_\mu=0$, is a formula for the pair with the same convergence. Correct.
- **R2.** Re-checked: with $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$, $\hat{\hat f}=f(-\cdot)$, so $g=\hat f$ has $g(\mu)=\hat f(\mu)$,
  $\hat g(-\lambda)=f(\lambda)$, i.e. $T'\hat f=JTf$. $\mathcal F:\mathcal H_{s,p,q}\to\mathcal H_{s,q,p}$ and $J$ are isometries **at every level
  simultaneously**, so both K-functionals are preserved. Supercriticality and separation are invariant under $(\Lambda,p)\leftrightarrow(M,q)$
  and $\Lambda\mapsto-\Lambda$, and $s_0=1/\min(p,q)$ is symmetric. Correct.
- **(S1), (S2), (S4).** Correct. In (S2), $s\ge2\max(a,b)/\min(p,q)$ suffices because $\|x^cf\|_2\lesssim\|f\|_{H_s}$ for $c\le ps$ and
  $\|D^df\|_2\lesssim\|f\|_{H_s}$ for $d\le qs$. The Hölder proof of (Ω) for $\mathfrak s$ is correct.
- **(S3).** The counting bound and $\sum_\gamma w_s/w_{s+1}<\infty$ are correct. The nuclearity justification is imprecise:
  - For a Köthe space with $\ell^2$ norms $\|x\|_s^2=\sum w_s|x_\gamma|^2$, the Grothendieck–Pietsch criterion reads
    $\forall s\,\exists t:\sum_\gamma(w_s/w_t)^{1/2}<\infty$.
  - With $t=s+1$ this sum is $\sum(1+|\lambda|)^{-p}+\sum(1+|\mu|)^{-q}=\infty$, because a supercritical pair has $\asymp r^p$ points
    of $\Lambda$ in $[r,2r]$. One needs $t=s+2$.
  - Alternatively, $\sum w_s/w_{s+1}<\infty$ says that $\ell_{s+1}\hookrightarrow\ell_s$ is Hilbert–Schmidt, and a composition of two
    Hilbert–Schmidt maps is nuclear.
  The conclusion that $E$ is nuclear is right. **Fix F5.**

### A2. Lemma 2.1 and Proposition 2.2 (C1)
- **Lemma 2.1.** (a) continuity and continuity of the inverse from (F1) at every $s\ge s_0$ plus (S2); $X$ is complete, hence closed.
  (b) bounded below at level $s$ ⟹ closed range; density (S1) ⟹ $X_s=\overline X^{\ell_s}$. (c) the "moreover" clause, and
  $\bigcap_sH_s=\mathcal S$. Correct.
- **Prop. 2.2**, line by line:
  - $R=T^{-1}P:E\to\mathcal S$ is continuous and $RT=\mathrm{id}$.
  - (i) $\|a_\gamma\|_{H_s}\le C\,w_{s'}(\gamma)^{1/2}$.
  - (ii) $\sum_\gamma|x_\gamma|\|a_\gamma\|_{H_s}\le C\|x\|_{\ell_{s'+1}}(\sum_\gamma w_{s'}/w_{s'+1})^{1/2}$, where
    $w_{s'}/w_{s'+1}=(1+|\lambda|)^{-2p}$, resp. $(1+|\mu|)^{-2q}$, is summable by (S3). Finite sections of $x$ converge to $x$ in $E$
    along any exhaustion, so $Rx=\sum x_\gamma a_\gamma$ absolutely in every $H_s$, i.e. in $\mathcal S$.
  - (iii) $\bar R:\ell_{s'}\to H_s$ exists by density of finitely supported sequences. For $f_n\to f$ in $H_{s'}$: $f_n=RTf_n\to\bar RTf$
    in $H_s$, so $\bar RTf=f$. Unconditional convergence in $H_s$ follows from convergence of the finite sections of $Tf$ in $\ell_{s'}$.
  Correct.
- **Comparison with [CR] Cor. 4.2** (`cor : complstr`, read in the source). Exact statement: there exist $h_k,g_k\in\mathcal S$ such that
  the formula holds in $\mathcal S$ and $\sum(x_kh_k+y_kg_k)$ converges absolutely in $\mathcal S$ for every $(x,y)\in\mathfrak s\oplus\mathfrak s$,
  **iff** $\{(f(x_n),\hat f(y_n))\}$ is complemented in $\mathfrak s\oplus\mathfrak s$.
  - Prop. 2.2 is a self-contained proof of the "⟸" direction, plus (i) and (iii).
  - Main Theorem (ii) is exactly the left side of Cor. 4.2, since $E=\mathfrak s\oplus\mathfrak s$ for separated pairs.
  - Nothing from [CR] is needed.
- Editorial (E1): in Main Theorem (i) the symbol $s'$ plays no role in the displayed bound. Write $N=\frac12((2s'-1)\max(p,q)+1)$.

**C1: VALID.**

### A3. Lemma 2.3 (C2); confrontation with the [CR] example and the false [FFS] claim
- **Lemma 2.3**, checked:
  - $\operatorname{dist}_{\ell_s}(x,X)=\operatorname{dist}_{\ell_s}(x,X_s)$ by density.
  - $q_s(Qx)=\|\Pi_sx\|_{\ell_s}$, with $\Pi_s$ the orthogonal projection of $\ell_s$ onto $X_s^\perp$, so $q_s$ is Hilbertian; $q_s\le q_{s'}$
    for $s\le s'$; quotient seminorms of a fundamental system define the quotient topology.
  - $q_s(Qx)=0$ ⟹ $x\in X_s\cap E=X$ (Lemma 2.1(c)).
  - $E/X$ is nuclear (quotient of the nuclear $E$; see F5) and Fréchet–Hilbert. $X\cong\mathcal S\cong\mathfrak s$ has (Ω).
  Correct.
- **The [CR] example, step by step.**
  - Data: $\mathcal D([0,2\pi])$, $Tf=(\hat f(n))_{n\in\mathbb Z}$, $E=\mathfrak s(\mathbb Z)$, and levels $H^s_0([0,2\pi])\leftrightarrow\ell^2(\langle n\rangle^{2s})$.
  - What holds: frame bounds at every level (Parseval for the periodic extension), so the analogues of (F1) without its "moreover"
    clause, of Lemma 2.1(a)(b), and of the hypotheses of Thm 2.4 on the kernel ((Ω), nuclear) all hold. What fails is the following.
  1. **The "moreover" clause, hence Lemma 2.1(c) and Lemma 2.3.**
     - $X_s\cap E$ is the set of Fourier coefficients of $C^\infty$ periodic functions vanishing at $0\equiv2\pi$ to order $\approx s-\frac12$.
       This is strictly larger than $X$.
     - So the $q_s$ are not norms, $E/X\cong\mathbb C^{\mathbb N}$ (jets at $0$; Borel), and (DN) fails for trivial reasons.
     - In the constructor's proof this is Lemma 2.3, whose input is exactly the "moreover" clause of KNS Theorem 2 (equivalently KNS
       Cor. 1). That clause holds in the KNS setting.
  2. **K-closedness itself, through the analogue of Lemma B.** Take $(k_0,m)=(1,2)$ and $u=\sin x$ on $[0,2\pi]$.
     - $u\in H^1_0$ and its periodic extension is smooth, so $K(\tau,Tu;\ell_1,\ell_2)\le\tau\|Tu\|_{\ell_2}=O(\tau)$.
     - But $u\notin H^2_0$ ($u'(0)=1$), and $K(\tau,u;H^1_0,H^2_0)\asymp\tau^{1/2}$. Proof of the lower bound: if $u=u_0+u_1$ with
       $\|u_1''\|_2\le A$, then $|u_1'(x)|\le x^{1/2}A$, so $|u_0'|\ge\frac14$ on $[0,c\min(1,A^{-2})]$. Hence
       $\|u_0\|_{H^1}+\tau\|u_1\|_{H^2}\gtrsim\min(1,A^{-1})+\tau A\gtrsim\tau^{1/2}$.
     - So the K-closedness constant at scale $\tau$ is $\gtrsim\tau^{-1/2}$; numerically it is $\approx0.7\,\tau^{-1/2}$ (§N).
     - The analogue of Lemma A is Parseval (trivial), and the min-weight norm $N_\tau(u)$ equals the sequence K-functional. What is
       false is $K(\tau,u;H^1_0,H^2_0)\lesssim N_\tau(u)$, because of the boundary layer.
     - On $\mathbb R$ there is no boundary, and Lemma B's phase-space cutoff (checked in full, A6) gives exactly this inequality.
  So §7 Remark 1 is correct, and can be sharpened: both inputs the proof takes from analysis (the closedness "moreover" clause and the
  cutoff Lemma B) are precisely the ones that fail in the [CR] example.
- **The false [FFS] route.**
  - [FFS] Thm 5.3 / Cor. 5.4 (as reproduced in [CR]) infers complementedness from intrinsic properties of the range (nuclear, (DN),
    (Ω)). [CR] refute it with the example above, whose range is $\cong\mathfrak s$.
  - The constructor never uses (DN) of $X$. It uses (Ω) of the kernel $X$ (intrinsic and harmless), and (DN) of the **quotient** $E/X$.
    The latter depends on how $X$ sits in $E$, and it is obtained from a relative estimate (K-closedness of the pair $T:H_s\to\ell_s$).
  - (DN) of $E/X$ is also necessary (A4), and it is exactly what fails in the [CR] example. So the argument is not a disguised form of
    the [FFS] implication.

**C2: VALID WITH FIXES** (F5 only, in the cited fact (S3); statement and proof structure unaffected).

### A4. Theorem 2.4 (C3): exact statement and hypotheses
**Exact statements, checked against the sources.**
- Vogt's survey "Operators between Fréchet spaces" (Wuppertal manuscript N_03b), Theorem 6.1, verbatim: "If $0\to F\to G\to E\to0$ is
  an exact sequence of Fréchet spaces, one of which is nuclear, if $E$ has property (DN) and $F$ has property (Ω), then the sequence
  splits." Theorem 6.2 of the same survey is the hilbertizable version, without nuclearity.
- Meise–Vogt, *Einführung in die Funktionalanalysis* (Vieweg 1992), 30.1 "Splittingsatz": "Seien $E,F,G$ Fréchet-Hilberträume und
  $0\to F\to G\to E\to0$ eine kurze exakte Sequenz … Hat $E$ (DN) und $F$ (Ω), so zerfällt die Sequenz." So the textbook version needs
  all three spaces Fréchet–Hilbert, and no nuclearity.
- Vogt, "Interpolation of nuclear operators and a splitting theorem for exact sequences of Fréchet spaces" (Wuppertal manuscript N_12):
  the Fréchet–Hilbert theorem, with (DN) formulated on the quotient by quotient seminorms, which is the form used in Prop. 2.5.
- **Definitions.**
  - (DN): $\exists k_0\,\forall k\,\exists m,C$: $\|\cdot\|_k^2\le C\|\cdot\|_{k_0}\|\cdot\|_m$.
  - (Ω): $\forall p\,\exists q\,\forall k\,\exists\vartheta\in(0,1),C$: $\|\cdot\|_q^*\le C\|\cdot\|_p^{*\,1-\vartheta}\|\cdot\|_k^{*\,\vartheta}$ on the dual.
  - The survey names the exponents $t=1-\vartheta$ and $1-t$; the other common form $\|y\|_q^{*\,1+d}\le C\|y\|_k^*\|y\|_p^{*\,d}$ is the
    same condition with $\vartheta=1/(1+d)$.
  - Both properties are independent of the fundamental system of seminorms, and both are linear-topological invariants. The
    constructor's definitions (l. 106–109) agree.

**Hypotheses in the application** ($F=X$, $G=E$, $H=E/X$):
1. Exactness: $X$ is closed (Lemma 2.1(a)) and $Q$ is the quotient map. Topological exactness is automatic for Fréchet spaces (open
   mapping theorem).
2. Nuclear and Fréchet–Hilbert: $E$ is a nuclear $\ell^2$-Köthe space, so $E$, $X$ and $E/X$ are all nuclear and Fréchet–Hilbert.
   Both formulations apply.
3. (Ω) for the **kernel** $X$ in the subspace topology, via the topological isomorphism $T:\mathcal S\to X$ and $\mathcal S\cong\mathfrak s$.
4. (DN) for the **quotient** $E/X$ with respect to $(q_s)$, which is legitimate by independence of the fundamental system.
5. Direction: (DN) on the quotient, (Ω) on the kernel, which is how the theorem is used. With the roles reversed the statement is false:
   Borel's sequence $0\to\mathfrak s\to\mathfrak s\to\mathbb C^{\mathbb N}\to0$ has a kernel with (DN) and a quotient with (Ω), and it
   does not split.
6. Conclusion: a continuous linear left inverse of the inclusion, i.e. a continuous projection of $E$ onto $X$, as used in Prop. 2.2.

**Necessity of (DN).**
- If $X$ is complemented, $E/X$ is isomorphic to a closed subspace of $E$.
- $E$ has (DN): Hölder gives $\|y\|_{\ell_k}^2\le\|y\|_{\ell_{k_0}}\|y\|_{\ell_{2k-k_0}}$ for any $k_0$. (DN) passes to closed subspaces.
- Hence "$E/X$ has (DN)" ⟺ "$X$ is complemented" ⟺ Main Theorem (ii) (by [CR] Cor. 4.2 and Prop. 2.2).
- The reduction is lossless and correctly stated (Remark after Cor. 2.6, §7.4).

**Attribution.** The constructor attributes the theorem to "Vogt 1977, Vogt–Wagner 1980". I did not check which original paper first
proves the "one of the three nuclear" generality. The survey (Thm 6.1/6.2) and Meise–Vogt 30.1 / Vogt N_12 are safe citations. This
does not affect validity.

**C3: VALID WITH FIXES.** Fix F3 is a citation fix only: replace "paraphrase, wording not checked" (l. 118) by the checked wording above,
and record that Meise–Vogt 30.1 assumes all three spaces Fréchet–Hilbert, which holds here. All hypotheses are verified.

### A5. Two-level K-closedness and Proposition 2.5 (C4)
- **Definition** (l. 128–130): $\exists C=C(k_0,m)\ \forall u\in H_{k_0}\ \forall\tau>0$.
  - These are the quantifiers Prop. 2.5 needs: one constant for all $\tau$ at fixed $(k_0,m)$; dependence on $m$ is allowed.
  - The reverse inequality is trivial, with $\max(C_{k_0},C_m)^{1/2}$.
  - The sum-type K-functional is used throughout; the quadratic one differs from it by at most a factor $\sqrt2$.
- **Prop. 2.5**, line by line:
  - $k>k_0$, $m=2k-k_0$, $\alpha=q_{k_0}(Qx)$, $\beta=q_m(Qx)$.
  - Because the $q_s$ are **norms** (Lemma 2.3), $\alpha>0\iff Qx\ne0\iff\beta>0$, so $\tau=\alpha/\beta\in(0,\infty)$ is defined. This
    is where the "moreover" clause is used. Without it, the case $\alpha=0<\beta$ would make (DN) impossible, as in [CR].
  - Nearest points exist: $X_{k_0}$ and $X_m$ are closed subspaces of the Hilbert spaces $\ell_{k_0}$ and $\ell_m$ (Lemma 2.1(b)), and
    the distances to $X$ and to $X_s$ coincide.
  - $u=f_0-f_1\in H_{k_0}$ and $Tu=y^0+y^1$, with $y^0=-(x-Tf_0)\in\ell_{k_0}$ and $y^1=x-Tf_1\in\ell_m$ (recall $x\in E\subset\ell_m$).
    Hence $K(\tau,Tu;\ell_{k_0},\ell_m)\le\alpha+\tau\beta=2\alpha$.
  - A decomposition $u=g_0+g_1$ with $\|g_0\|_{H_{k_0}}+\tau\|g_1\|_{H_m}\le4C\alpha$ exists, since $4C\alpha>2C\alpha$.
  - $h=f_0-g_0=f_1+g_1\in H_m$, with $\|x-Th\|_{\ell_{k_0}}\le(1+4CC_{k_0}^{1/2})\alpha$ and
    $\|x-Th\|_{\ell_m}\le\beta+C_m^{1/2}\cdot4C\alpha/\tau=(1+4CC_m^{1/2})\beta$.
  - $w_k=\sqrt{w_{k_0}w_m}$ exactly (A1), so Cauchy–Schwarz gives $\|y\|_{\ell_k}^2\le\|y\|_{\ell_{k_0}}\|y\|_{\ell_m}$.
  - $Th\in X_m\subset X_k$, so $q_k(Qx)\le\|x-Th\|_{\ell_k}$.
  - Result: $q_k^2\le(1+4CC_{k_0}^{1/2})(1+4CC_m^{1/2})\,q_{k_0}q_m$, which is (DN) with dominating norm $q_{k_0}$ (trivial for $k\le k_0$).
- **Hidden uniformity: none.**
  - The constants depend on $k$, through $m$ and $C(k_0,m)$, which the quantifier order of (DN) allows.
  - The one genuinely uniform requirement is uniformity in $\tau\in(0,\infty)$ at fixed $(k_0,m)$, because $\tau=\alpha/\beta$ is
    arbitrary as $x$ varies.
  - That is exactly what Theorem 5.2 asserts. It rests on the uniformity of Lemma A over $\mathfrak C_\theta$, combined with Lemma 5.1.
    **This is the analytic crux of the whole proof**, and the place to concentrate the detailed audit.

**C4: VALID.**

### A6. Sanity check: Lemma A, Lemma B, Lemma 5.1, Theorem 5.2 (statements vs. use)
- **Lemma 5.1 (C7). Proof checked in full.**
  - $\psi$ is $C^1$ at $s=1$ (value $1$, slope $\theta_1$ on both sides).
  - $\psi$ is convex, using $\theta_1\ge1$ on $[0,1]$ and $\theta_0\ge1$ on $[1,\infty)$. Convexity is where $k_0\ge s_0$, i.e.
    $\theta_0=qk_0\ge1$, enters besides (F1).
  - The ratio $\psi(s)s^{-\theta_1}$ is non-increasing ⟺ $(\theta_1/\theta_0-1)(s^{\theta_0}-1)\ge0$ on $[1,\infty)$.
  - $\phi\le\psi\le(\theta_1/\theta_0)\phi$.
  - After rescaling, $\min(t^{\theta_0},\tau^2t^{\theta_1})\le\Phi_\tau\le\frac{\theta_1}{\theta_0}\min(t^{\theta_0},\tau^2t^{\theta_1})$, with
    $\Phi_\tau\in\mathfrak C_{\theta_1}$ for every $\tau$.
  Used in Theorem 5.2 in exactly this form.
- **Lemma A (C5), statement vs. use.**
  - Used with $\theta=\theta_1=qm$ and $\Phi=\Phi_\tau$.
  - Hypotheses: $u\in H_{k_0}\subset\mathcal H$, $A_\Phi(u)<\infty$, $B_\Phi(u)<\infty$; verified in Thm 5.2, "Finiteness".
  - Output: $K,F_\Lambda,F_M,C_A$ are independent of $\Phi$, hence of $\tau$. Separation is not assumed (and holds anyway).
  - Partial check of the proof; the detailed audit is auditor 2's task.
    - Every Step-0 choice ($\varkappa_1,\sigma,\varepsilon,\delta,c,D_\delta$, (K1)–(K3), $F_\Lambda,F_M$) depends only on
      $(\Lambda,M,p,\theta)$ and the fixed bump.
    - The properties of $\Phi$ used are (P1)–(P6), convexity and $C^1$. Steps 1–3 were read at the level of constant dependence,
      including $\kappa\le\sigma^{-1}$ in Step 3.
    - No $\Phi$-dependence found otherwise. No gap found at this level.
- **Lemma B (C6). Proof checked in full** (Thm 5.2 and the [CR] comparison rest on it):
  - Crossovers: $\tau^2W_1\le W_0\iff|x|\le R$, $\tau^2V_1\le V_0\iff|\xi|\le R'$, and $V_0(R')=W_0(R)$.
  - The moderate-weight convolution bound (Peetre) is uniform in $R,R'\ge1$ and in $c>0$.
  - Steps (a)–(c) are correct.
  - (d1) uses $V_0\le16^{qk_0}W_0(R)$ on $|\xi|\le4R'$ and $\tilde W_\tau=W_0$ on $|x|\ge R$.
  - (d2) uses the decay of $\hat\chi$, $\|\hat v\|_1\le(4R')^{1/2}\|u\|_2$ and $\|u\|_2^2\le\tau^{-2}\int\tilde W_\tau|u|^2$. For
    $2N\ge2+2p(m-k_0)+2qk_0$ every power of $R,R'\ge1$ is non-positive.
  - The regime $\tau\ge\tau_*$ is handled by $N_\tau\ge\tau_*\|u\|_{(0)}$.
  All correct. The weights $\tilde W_\tau,\tilde V_\tau$ are exactly those produced on the left side of Thm 5.2.
- **Theorem 5.2: assembly checked line by line.**
  - $a\theta_j=pk_j$, since $(p-1)q=p$.
  - Left side: $\max(K,|y|)^2\ge\frac12\langle y\rangle^2$.
  - Right side:
    - Exponents: $2pk_j-p+1\ge p-1>0$ and $2qk_j-q+1\ge3-q>0$. Points with $|\lambda|<K$ cost a factor $K^{2pm}$.
    - The added points carry weight $\lesssim\min(1,\tau^2)$, with point evaluations (F2) at level $k_0$.
    - Sequence K-functional: $\sum\min(w_{k_0},\tau^2w_m)|y_\gamma|^2\le2K(\tau,y)^2$ and $\min(1,\tau)\|y\|_{\ell_{k_0}}\le K(\tau,y)$.
    - Absorption uses (F1) at level $k_0$.
  - All correct. The output, $(k_0,m)$-K-closedness for **all** $s_0\le k_0<m$ with a constant depending only on $(k_0,m)$, is exactly
    what Cor. 2.6 and §6 use (with $k_0=s_0$).
- **"Does it prove too much?" probes.**
  1. Critical density: Lemma A needs $\sigma>1$, so nothing is claimed for Radchenko–Viazovska-type pairs.
  2. $k_0<s_0$: this needs $\theta_0\ge1$ and (F1)/(F2) at level $k_0$; nothing is claimed.
  3. [CR] example: the analogue of Lemma B is false (A3), so the argument does not transfer.
  4. The added points are absorbed through the non-quantitative $c_{k_0}$. This is harmless: K-closedness needs some constant, not an
     explicit one.

**C5–C7 as used: VALID.**
- The statements match their use exactly.
- The proofs of Lemma 5.1 and Lemma B and the assembly of Thm 5.2 are checked in full.
- Lemma A is checked for constant dependence only; the detailed verdict is deferred to auditor 2.

### A7. §6 (assembly) and §7 (remarks)
- **§6** chains the steps as follows, and each step's hypotheses were verified above:
  1. R1 reduces to separated pairs.
  2. Thm 5.2 with $k_0=s_0$ (proved for $p\ge2\ge q$ and transferred by R2) gives $(s_0,m)$-K-closedness for all $m$.
  3. Prop. 2.5 gives (DN) of $E/X$.
  4. Lemma 2.3 and Thm 2.4 give that $X$ is complemented.
  5. Prop. 2.2 gives the formula and (i)–(iii).
  Correct.
- **§7.1** is correct; A3 gives a sharper version.
- **§7.2** is imprecise. It says that supercriticality enters "only through $\kappa<1$ in Lemma A and through (F1) at the single level
  $k_0$". In fact (F1), which contains supercriticality, is used at **every** level:
  - lower bounds at all $s$ give $X\cong\mathcal S$ (Lemma 2.1(a); needed for (Ω) of $X$);
  - $X_{k_0}$ and $X_m$ are closed (nearest points in Prop. 2.5);
  - the "moreover" clause makes the $q_s$ norms;
  - the upper bounds $C_{k_0},C_m$ enter Prop. 2.5 (separation).
  Accurate statement: the *uniformity in $\tau$* uses supercriticality only through $\sigma>1$ in Lemma A, and the non-quantitative
  constant $c_{k_0}$ enters only at the level $k_0$. **Fix F4.**
- **§7.3 and §7.4** are correct: the proof is non-constructive with an uncontrolled loss of levels, and the reduction is sharp.
- **§7.6** says "no numerics"; §N below adds evidence.

## N. Numerical evidence (evidence only, not proof; scratch code in `/tmp`, not committed)
**Quantity computed.**
$$C_N(\tau)=\sup_{u\in V_N}\frac{K_2(\tau,u;\text{function couple})}{K_2(\tau,Tu;\ell_{k_0},\ell_m)},\qquad
K_2(\tau,a)^2=\inf_{a=a_0+a_1}\|a_0\|_0^2+\tau^2\|a_1\|_1^2 .$$
- $K_2$ is equivalent to $K$ within a factor $\sqrt2$.
- Sequence side: exact for diagonal weights, $K_2(\tau,y)^2=\sum_\gamma\frac{\tau^2w_{k_0}w_m}{w_{k_0}+\tau^2w_m}|y_\gamma|^2$.
- Function side: the parallel sum $A_0-A_0(A_0+\tau^2A_1)^{-1}A_0$ of the Gram matrices, computed in a larger space $V_{N'}$ and
  restricted to $V_N$. This over-estimates $K_2$, hence $C_N$, so the test is conservative.
- $C_N(\tau)^2$ is the largest generalized eigenvalue of the pair (dense symmetric solver).

**(a) Control: the [CR] example**, with $(k_0,m)=(1,2)$.
- Fourier side, $|n|\le N'=4N$, weights $\langle n\rangle^{2s}$.
- $T(H^1_0)=\{\sum y_n=0\}$ and $T(H^2_0)=\{\sum y_n=\sum ny_n=0\}$; this is exact, by Parseval and the boundary conditions at $0\equiv2\pi$.
- Test space: $T(H^1_0)$ restricted to $|n|\le N$.

**(b) KNS model.**
- $p=q=2$ ($s_0=\frac12$), $\Lambda=M=\{\operatorname{sign}(j)\,c\sqrt{|j|}\}$. This pair is supercritical iff $c<1$, since
  $\limsup|\lambda_j|(\lambda_{j+1}-\lambda_j)=c^2/2$; $c=1$ is the critical density.
- $(k_0,m)=(0.5,1.5)$, and also $(0.5,1.0)$.
- $V_N$ = span of the first $N$ Hermite functions ($\hat h_k=(-i)^kh_k$). The $H_s$ Gram matrices are exact, via powers of the Jacobi
  matrix ($|x|^{4s}$ with $4s\in\{2,4,6\}$).
- $N'=3N$; samples with $|\lambda|\le\sqrt{(2N'+1)/2\pi}+4$.
- $\Lambda=M$ is symmetric and the weights are even, so every form splits into even and odd blocks and is real-symmetric. Real test
  vectors therefore suffice.

**Results**, at $\tau=$ 1e−4, 3.2e−4, 1e−3, 3.2e−3, 1e−2, 3.2e−2, 0.1, 0.32, 1, 3.2, 10:

| case | N | $C_N(\tau)$ |
|---|---|---|
| [CR] control | 64 | 544, 172, 55.0, 18.8, 8.02, 4.16, 2.35, 1.46, 1.09, 1.01, 1.00 |
| [CR] control | 512 | 195, 65.0, 26.3, 13.1, 7.15, 4.02, 2.33, 1.46, 1.09, 1.01, 1.00 |
| KNS model c=0.7 | 40 | 0.577 (five values, τ ≤ 1e−2), 0.578, 0.593, 0.691, 0.885, 0.993, 1.012 |
| KNS model c=0.7 | 120 | 0.577 (τ ≤ 1e−2), 0.579, 0.597, 0.705, 0.913, 1.037, 1.059 |
| KNS model c=0.7 | 200 | 0.577 (τ ≤ 1e−2), 0.579, 0.598, 0.710, 0.923, 1.050, 1.073 |
| KNS model c=0.9 | 40 | 0.873 (τ ≤ 1e−2), 0.873, 0.881, 0.997, 1.975, 2.682, 2.811 |
| KNS model c=0.9 | 120 | 0.873 (τ ≤ 1e−2), 0.874, 0.885, 1.118, 2.208, 2.996, 3.140 |
| KNS model c=0.9 | 200 | 0.873 (τ ≤ 1e−2), 0.874, 0.886, 1.166, 2.298, 3.116, 3.266 |

An earlier run on a 49-point grid $\tau\in[10^{-7},10]$ gave $\sup_\tau C_N$ = 0.985 / 1.012 / 1.037 / 1.059 for $N$ = 20 / 40 / 80 / 120
($c=0.7$; identical for $(k_0,m)=(0.5,1.5)$ and $(0.5,1.0)$), and 2.72 / 2.81 / 3.11 / 3.14 for $c=0.9$. The supremum was always
attained at the top of the grid, i.e. in the trivial regime $\tau\ge1$.

**Reading.**
- **Control.** In the resolved range $1/N\lesssim\tau\le1$, $C_N(\tau)\approx0.7\,\tau^{-1/2}$ independently of $N$ (1.09, 2.33, 7.15 at
  $\tau=1,0.1,0.01$ for both $N$). This is the boundary-layer law of A3: unbounded, so K-closedness fails, as predicted. For
  $\tau\lesssim1/N$ truncation dominates, and those values *decrease* as $N$ grows.
- **KNS model.** $C_N(\tau)$ increases monotonically in $\tau$ between two plateaus:
  - $\tau\to0$: the level-$m$ ratio on $V_N$, stable in $N$;
  - $\tau\to\infty$: the level-$k_0$ lower-frame ratio on $V_N$, which grows slowly with $N$ because $V_N$ grows, and is bounded by
    $c_{k_0}^{-1/2}$ (KNS Thm 2).
  There is no intermediate bump. The resolved window is limited: the phase-space radius of $V_N$ is $\approx\sqrt{N/\pi}$, so the
  crossover radius $R\approx\tau^{-1/2}$ is resolved only for $\tau\gtrsim0.02$–$0.08$. In that window the control already grows by a
  factor $\approx4$; the model shows no growth.
- **Caveats.** Finite sections and truncated sample sets; only about one and a half decades of $\tau$ are informative for the model.
  This is evidence consistent with Theorem 5.2, and with the stated failure mechanism in the control, not a proof.

## V. Verdicts (claims numbered as in NOTE.md §6 / the task)

| Claim | Verdict |
|---|---|
| C1 = Prop. 2.2 (complemented ⟹ Schwartz formula, (i)–(iii)) | **VALID** |
| C2 = Lemma 2.3 ($E/X$ nuclear Fréchet–Hilbert, $q_s$ norms, $X\in(\Omega)$) | **VALID WITH FIXES** (F5) |
| C3 = Thm 2.4 (splitting theorem and its application) | **VALID WITH FIXES** (F3) |
| C4 = Prop. 2.5 (K-closedness ⟹ (DN) of $E/X$) | **VALID** |
| C5–C7 as used (Lemma A, Lemma B, Lemma 5.1 feeding Thm 5.2) | **VALID as used** (see A6) |
| R1 (KNS Claim 1), R2 (symmetry) | VALID |
| C8 = Main Theorem | **VALID WITH FIXES** (F1–F5), subject to the detailed audit of Lemma A |
| Novelty | **NEW AS FAR AS WE CAN TELL** (§L) |

For C5–C7: the statements match their use; Lemma B, Lemma 5.1 and the assembly of Thm 5.2 were checked in full; Lemma A was checked for
constant dependence only.

**Required fixes** (all minor; none changes a statement or a proof step):
- **F1.** Ledger numbering. NOTE §6 and the task use C7 = Thm 5.2 and C8 = Main Theorem; `constructor_A.md` §8 uses C7 = Lemma 5.1,
  C8 = Thm 5.2, C9 = Main Theorem, C10 = tame version. Align the two ledgers.
- **F2.** NOTE §3 (l. 55–56): "a 2005 paper on Fréchet frames" should read S. Pilipović, D. T. Stoeva, N. Teofanov, *Frames for Fréchet
  spaces*, Bull. Cl. Sci. Math. Nat. Sci. Math. 32 (2007), 69–84, Thm 5.3 / Cor. 5.4 (as cited in [CR] §4).
- **F3.** Thm 2.4 (l. 118): replace "paraphrase, wording not checked" by the checked wording (A4). Meise–Vogt 30.1 assumes $E,F,G$
  Fréchet–Hilbert; survey Thm 6.1 assumes one of the three nuclear; add Vogt N_12. Note that the survey's (Ω) exponent $t$ is
  $1-\vartheta$.
- **F4.** §7 Remark 2: replace by the accurate statement in A7. (F1) is used at every level; only the uniformity in $\tau$ is confined to
  $\sigma>1$ in Lemma A plus the single level $k_0$.
- **F5.** (S3): replace "$\sum w_s/w_{s+1}<\infty$, hence nuclear (Grothendieck–Pietsch)" by "$\sum_\gamma(w_s/w_{s+2})^{1/2}<\infty$
  (Grothendieck–Pietsch for $\ell^2$-Köthe spaces); equivalently, the inclusions $\ell_{s+1}\hookrightarrow\ell_s$ are Hilbert–Schmidt".

**Optional editorial:**
- **E1.** Main Theorem (i): state $N$ in terms of $s'$.
- **E2.** §7.1: add the sharper diagnosis of A3. In the [CR] example exactly the two analytic inputs fail: the "moreover" closedness
  clause, so the $q_s$ are not norms, and the cutoff Lemma B, giving the $\tau^{1/2}$ boundary layer.

**Overall verdict on the Main Theorem: VALID WITH FIXES. No fatal gap found.**
- The functional-analytic architecture (C1–C4, R1, R2) is correct, and the reduction to (DN) of $E/X$ is sharp.
- The splitting theorem is applied with all hypotheses verified and in the right direction.
- The proof does not use the false [FFS] route, and it fails exactly where it should in the [CR] example.
- The verdict is conditional only on Lemma A (uniform weighted lower frame bound over $\mathfrak C_\theta$) passing the detailed audit.
  That is the analytic crux; my constant-dependence check of it found nothing.
- Per `targets/ROLES.md`, the claim also needs a blind reconstruction before it can be tagged [proved].

*Postscript, added after this report was finalized.* `AUDIT.md`, which was created meanwhile, now contains hostile auditor 2's block.
Auditor 2 rates Lemma A, Lemma B, Lemma 5.1 and Theorem 5.2 VALID, working independently and without reading this file; I have not read
`audit_hostile_2.md`. So the condition attached to C8 above is met as far as the two hostile audits go. Fix F2 (the "2005" slip) is
still present in `NOTE.md` at commit 8c3e50c.
