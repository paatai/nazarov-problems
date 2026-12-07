# N004 — Hostile audit of constructor C (with literature-novelty and killer duties)

Curated by Paata Ivanisvili

Role: hostile auditor. Audited version: `constructor_C.md` as of 2026-12-07 12:27 UTC, with code in `code_C/`.
Scratch code of this audit: `code_auditC/`. Third-party sources were read in `/tmp/litC/` (not saved in the repository).
Conventions: those of `constructor_C.md` §0. Throughout $p>2$ unless stated, $r=p/2$, $r'=p/(p-2)$, $X_I=\langle v\rangle_I$,
$Y_I=\langle w\rangle_I$, $\Lambda_I=X_IY_I$, $\eta_I=X_IY_I^{p-1}$, $C=C_{B1}$.

Status of this file: IN PROGRESS (saved incrementally).

---

## 1. The conflict with the literature (duty 1)

The question is whether Theorem 4 of constructor C (for every $1<p<\infty$, the copied list (b_p), equivalently (a_p), is equivalent to the
uniform estimate (E_p) $\sup_\sigma\|T_\sigma(\cdot\,w)\|_{L^p(w)\to L^p(v)}<\infty$) contradicts a *proved* statement. Sources read:

**1.1 [NTV] (JAMS 12 (1999) 909–928; arXiv math/9711209, local TeX `data/src/P011/main.tex`).**
- Theorem 0.1 (TeX lines 289–300) is the uniform-family statement: $M_v^{1/2}T_\sigma M_w^{1/2}$ uniformly bounded in $L^2$ iff
  $\sup_\sigma|J|^{-1}\int_J|T_\sigma(\chi_Jw)|^2v\le C\langle w\rangle_J$ and the dual, for all $J$. So "the main result of our paper — Sawyer type
  theorem for Haar multipliers" in the published sentence on p. 911 refers to the *family* with $\sup_\sigma$ testing.
- The published sentence (quoted verbatim in NOTE §1; the AMS server refused an automated download, so I rely on that quotation, which
  [AST] also cite as "[NTV, page 911]") gives **no proof** and no example. The arXiv version only says "there are strong indications"
  (TeX lines 2430–2440).
- **Conclusion.** Read literally, under the $L^p$ formulation fixed in NOTE §2, the published sentence asserts the negation of
  (a_p) ⇒ (E_p), and Theorem 4 (with Theorem B) asserts (a_p) ⇔ (E_p). They contradict each other. But the sentence is an unproved
  assertion, not a proved statement. It cannot be used to refute a proof; it can only raise the bar for checking it.

**1.2 [Vu16] (E. Vuorinen, J. Fourier Anal. Appl. 22 (2016); arXiv 1412.2127; TeX read).**
- Introduction (line 95): Nazarov's unpublished manuscript "provides an example of a certain operator related to Haar multipliers for which
  the Sawyer type testing conditions with the exponent $p$ do not imply the corresponding quantitative two weight estimate".
- §4, remark after Theorem "well loc" (lines 535–543), the precise statement: there is **no universal constant** $C$ such that, for an
  **arbitrary single Haar multiplier** $T^\mu_\lambda f=\sum_I\lambda_I\langle f,h_I\rangle_\mu h_I$ (arbitrary real $\lambda_I$, finitely many
  nonzero, measures $\mu,\nu$), the two scalar testing conditions *for that operator*,
  $\|T^\mu1_Q\|_{L^p(\nu)}\le\mathcal T\mu(Q)^{1/p}$ and $\|T^\nu1_Q\|_{L^{p'}(\mu)}\le\mathcal T^*\nu(Q)^{1/p'}$, imply
  $\|T^\mu\|_{L^p(\mu)\to L^p(\nu)}\le C(\mathcal T+\mathcal T^*)$.
- [Vu17] (arXiv 1504.05759, line 114) restates it: "F. Nazarov has constructed an example (unpublished) of **a Haar multiplier** (a special
  kind of dyadic shift) and a pair of weights such that the operator satisfies the Sawyer type testing conditions ... but still does not
  satisfy the (quantitative) two weight estimate."
- **What this asserts.** A *single* operator, testing for that one operator only, and a quantitative failure. It says nothing about
  $\sup_\sigma$ testing for the sign family. The family testing (a_p) is much stronger than single-operator testing:
  by Khintchine it contains the square-function testing (B2), (B3) (constructor A, Theorem B), and by constructor B's Theorem 2 it contains
  Sawyer testing for the dyadic maximal operator (one multiplier with signs alternating along the principal intervals of $v$).
  No contradiction. In any case the example is unpublished, so it is not a proved statement we can check.

**1.3 [AST] (M. Alexis, E. Sawyer, I. Uriarte-Tuero, J. Anal. Math. 156 (2025); arXiv 2301.10046v-latest, which also lists
J. L. Luna-Garcia; TeX read in full).**
- Theorem (abstract and §2): for each $p\ne2$ there are measures $(\sigma,\omega)$, $\omega$ the middle-third Cantor measure and $\sigma$ a
  sum of point masses $s^k_j\delta_{z^k_j}$ placed at the zeros $z^k_j$ of $H\omega$ in the removed gaps, with $s^k_j=2^{-k}(2/3)^{kp'}$, such
  that the two-tailed $\mathcal A_p$ condition and both $L^p$ testing conditions for **the Hilbert transform** hold, but
  $H_\sigma:L^p(\sigma)\not\to L^p(\omega)$. The unboundedness is derived from the failure of the Hytönen–Vuorinen quadratic
  $\mathcal A_p^{\ell^2}$ condition (§2.1), for $p>2$; $p<2$ by duality.
- Remark 2: "for *general Haar multipliers*, the two weight $T1$ theorem fails for all $p\neq2$, and a Bellman proof can be found in an
  unpublished note of F. Nazarov". This only relays [NTV, p. 911] and [Naz]; no proof is given. "General Haar multipliers" reads as
  individual multipliers with general coefficients, as in [Vu16].
- **What this asserts.** A single operator (the Hilbert transform). No statement about Haar multiplier families is proved.

**1.4 Can the AST mechanism be transplanted to the uniform family? (killer attempt) — No, and the obstruction is a proved step.**
- Dictionary: input measure $\sigma\leftrightarrow w$, output measure $\omega\leftrightarrow v$, so AST's failing condition is the
  analogue of $[w,v]_{p,p}=\infty$ (failure of M1), at $p>2$.
- In the AST pair the dyadic analogue of (B3) fails, and so does maximal testing. At a point mass $z^k_j$ in the gap of $I^k_j$, the
  martingale jump of $\omega$ at scale $3^{-k}$ is $\gtrsim\omega(I^k_j)/|I^k_j|=(3/2)^k$, and so is $M\omega(z^k_j)$. Hence
  $$\int_{I^0}(S\omega)^{p'}d\sigma\ \gtrsim\ \int_{I^0}(M\omega)^{p'}d\sigma\ \approx\ \sum_k2^k\,s^k\,(3/2)^{kp'}=\sum_k2^k2^{-k}(2/3)^{kp'}(3/2)^{kp'}=\sum_k1=\infty,$$
  while $\omega(I^0)=1$. Placing $\sigma$ at the zeros of $H\omega$ kills $H(1_I\omega)$ there, but no placement can make the square function
  of $\omega$ (or $M\omega$) vanish. For the family, the dual testing (A2_p) contains (B3_p) (Khintchine) and maximal testing (constructor B,
  Theorem 2), so the transplanted pair violates the copied list. This is exactly the mechanism that M1 (B's Theorem 3, VERIFIED-level:
  hostile VALID + blind VALID) rules out: $[w,v]_{p,p}^{2r'}\le r^{r'}C^{r'/(p-1)}C_{MS}$.
- The same remark applies to every "zeros of one operator" construction: it defeats one operator, not the sign family.

**1.5 [LT] (Lai–Treil, arXiv 1507.05570; TeX read, Theorems `t:SqPara-p<2`, `t:SqPara-p>2`, §3).**
- Their $p>2$ counterexample (§3: $\mu$ = Lebesgue on $[0,1)$, $\nu$ = Cantor measure, triadic) separates direct testing (SqTest-01) from
  the adjoint condition (TestAdjPi) for a paraproduct whose symbol $b_I$ is free. In our problem $\mu=w$, $\nu=v$ and
  $b_I=\frac12|\Delta_Iw|\chi_I$; with $\mu$ Lebesgue, $w\equiv1$ and the symbol vanishes. (TestAdjPi) with this symbol is exactly (LT_p):
  $\frac{\nu(I)}{\mu(I)}\mathbb E^\nu_I|b_I|^2=\frac14q_I^2\Lambda_I\chi_I$. Their example does not transfer (as NOTE §5 already says).
- Their Theorem `t:SqPara-p<2` (for $1<p\le2$ one testing condition suffices; also Cascante–Ortega–Verbitsky) is exactly constructor A's (T7),
  used for $\mathfrak P_*\approx C_{B3}^{1/p'}$. Checked: $b_I=\frac12|\Delta_Iv|\chi_I$, $\mu=v$, $\nu=w$, exponent $p'\le2$; the testing
  condition is $2^{-p'}$(B3_p).

**1.6 Other inputs of Theorem C re-read in the sources.** [Vu17] Lemma `square&Stein` ($\mathscr S\simeq[\sigma,w]_{p,q}$) is a two-line
consequence of one-weight Stein (TeX lines 380–394); the symmetry lemma (350–369) likewise. Both hold for all $1<p,q<\infty$.

**1.7 Verdict on the literature conflict (provisional; final in §8).** Theorem 4 contradicts **no proved statement** that I could find.
It contradicts, read literally, the unproved sentence of [NTV, p. 911] and its relay in [AST, Remark 2]. Every published negative result
concerns a single operator ([Vu16]/[Vu17] relaying Nazarov; [AST]) or a paraproduct with a free symbol ([LT]); the quadratic-$\mathcal A$
separating example of [Vu17] §6 fails (B3) (constructor A, C8). The most likely reconciliation is (i) of `constructor_C.md` §5.3: the
1999 sentence and Nazarov's note concern individual multipliers, for which the $L^p$ Sawyer theorem indeed fails.

