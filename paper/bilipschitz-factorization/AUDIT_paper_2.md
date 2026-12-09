# Paper audit 2: bilipschitz-factorization (N082)

- Paper: `paper/bilipschitz-factorization/main.tex` / `main.pdf`, "The quasiconformal factorization of
  Nazarov–Polterovich–Sodin is not uniformly bi-Lipschitz", 14 pp., commit c57f9973 (the paper directory is unchanged
  between c57f9973 and the current HEAD).
- md5 checked at the start and again at the end: `main.tex` 57bb93b9808f4afaab1162b701f81289 (match), `main.pdf`
  74c974fa5ed82e2c4b7bc7e498464573 (match).
- Independent of paper audit 1 (not read; no coordination).
- Status: COMPLETE
- **Verdict: PASS WITH FIXES, with 2 required fixes.**
  - R1: the left-hand Mori inequality in (S6), $\frac1{16}|z_1-z_2|^K\le|h(z_1)-h(z_2)|$, is false for $K>5$. No proof
    uses it.
  - R2: the condition $\|q\|<\varepsilon_0$ written into (1.1) formally excludes most of the range in which Theorem A,
    the remark after it and the existence part of Proposition F are stated.

  Both fixes are local edits of a sentence each. I re-derived every main result (Theorems A–D, Propositions E and F)
  and Proposition 8.1 independently, and all are correct. The scope statements (the question as posed is not answered;
  (BL), (C¹) and, for the NPS map, (Lip) remain open) are accurate.

Files written by this audit: this report and `code_audit2/` (`bib_check.py`, `spot_checks.py`, `fft_check.py`,
`fft_convergence.py` and their `*_output.txt`; 48 KB). Builds and reruns were done in `/tmp`. All computations ran at
`nice -n 10` with at most two threads. No git writes were made.

---

## A. Build, metadata, author line, acknowledgment, code

1. **Fresh build.** I copied `main.tex` alone to `/tmp/audit2_bl` and ran four `pdflatex -interaction=nonstopmode`
   passes (pdfTeX 3.141592653-2.6-1.40.25, TeX Live 2023/Debian).
   - The final log has no LaTeX or package warnings. The only case-insensitive match for "warning" is the package name
     `infwarerr`.
   - There are no undefined references or citations and no overfull or underfull boxes.
   - The log ends "Output written on main.pdf (14 pages, 444211 bytes)".
2. **PDF identity.** The fresh PDF (md5 d3e04b60fc90eee9186a4de8026d779f) is identical to the committed `main.pdf` after
   normalizing /CreationDate, /ModDate and /ID.
3. **Metadata.** `pdfinfo` reports:
   - Title "The quasiconformal factorization of Nazarov-Polterovich-Sodin is not uniformly bi-Lipschitz";
   - Author "Curated by Paata Ivanisvili";
   - Creator and Producer empty;
   - 14 pages.

   The short title "The NPS factorization is not uniformly bi-Lipschitz" and MSC 2020 (Primary 30C62; Secondary 35J15,
   58J50, 42B20) are as stated in STATUS.md.
4. **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 44), with no affiliation, address or
   e-mail.
5. **Acknowledgment.** The unnumbered "Acknowledgments" subsection immediately before the bibliography (l. 534–535)
   consists of the single required line. It is the only mention of software agents in the paper and in the PDF text
   (Section E). I do not repeat it here.
6. **Code.** I copied the four scripts in `code/` to `/tmp/bl_audit2_code` and reran them. Each output agrees line by
   line with the stored `*_output.txt` except for the runtime line. The runtimes were:

   | Script | This audit | STATUS.md |
   |---|---|---|
   | `residue_formula.py` | 5.6 s | 5.5 s |
   | `pv_quadrature.py` | 41.5 s | 41.5 s |
   | `exact_models.py` | 1.5 s | 1.5 s |
   | `beltrami_fft.py` | 104.0 s | 70.4 s |

   These are wall-clock times on a shared machine. `code/` was not modified.

## B. Literature

**B1. Quotations.** I checked all nine quotations verbatim against the sources.
- [NPS, §7.1], p. 30 of arXiv:math/0402412v2, TeX l. 1582–1598 below the subsection header at l. 1579, and PDF p. 30.
  - The quote is verbatim up to typesetting.
  - The TeX references `lemma2`, `thmsymmet`, `thmschro`, `thmsharp` print as Lemma 3.4 and Theorems 1.4, 3.2, 1.5, as
    quoted.
  - The section title "Quasi-conformal or $C^1$-smooth?" is correct.
- [NPS] introduction, p. 5, TeX l. 301–305: "The double logarithm term is the price we pay … which in general is only
  Hölder." Verbatim.
- [LM], arXiv:1908.01639v1:
  - TeX l. 465: "The extra factor of $\log\log\lambda$ is the price payed for using quasiconformal mappings". The
    spelling "payed" is in the source.
  - TeX l. 442: "it depends on the auxiliary function". LM's $f$ is the paper's $\varphi$, as the paper says.
- [LMNN], arXiv:2007.07034v1, TeX l. 571, and the published version:
  - the subsection title "Quasiconformal change of variables";
  - the coefficient $\frac{1-\varphi^2}{1+\varphi^2}\frac{f_x+if_y}{f_x-if_y}$ for $\operatorname{div}(\varphi^2\nabla f)=0$.
- [MY, §1], arXiv:2607.04051v1, TeX l. 93: "As $\mu$ cannot be smooth at such points, the extremal Teichmüller mapping
  cannot be a diffeomorphism". Verbatim.
- [MOV, §1], arXiv:0802.1185v2, TeX l. 100–102: "it is widely accepted … hopeless". Verbatim. The paraphrase of the MOV
  theorem ($\mu$ Hölder on finitely many disjoint domains with $C^{1+\varepsilon}$ boundaries and zero elsewhere implies
  that the map is bi-Lipschitz) matches the theorem stated in MOV §1.
- [Sh], arXiv:1802.09137v2: the account of the Teichmüller–Wittich–Belinskiĭ and Gutlyanskiĭ–Martio conformality
  theorems (integral smallness of the coefficient near the point) is accurately summarized in §1.5.

**B2. Numbered results cited from [NPS]** (arXiv v2, as the bibliography entry says). Each of the following exists with
the stated content:
- Theorem 1.4 (TeX l. 183–193) and Theorem 1.5 (l. 207–217);
- Theorem 2.2;
- Theorem 3.2 (l. 674–688): $c/(\log\beta^*\sqrt{\log\log\beta^*})$, with $\beta,\beta^*$ defined as in §8 of the
  paper;
- Lemma 3.3 ($1-c_1\|q\|\le\varphi\le1$);
- Lemma 3.4 and its proof (the stream function and the coefficient $m(u_x+iu_y)/(u_x-iu_y)$);
- (3.7) (l. 781–785);
- Lemma 3.9 (Astala's theorem);
- Theorem 4.1;
- §5 with Lemma 5.3 (l. 1211–1265, $\rho_0^2q_+\le\varepsilon_0$).

NPS (3.7) does state $\frac1{16}|z_1-z_2|^K\le|h(z_1)-h(z_2)|\le16|z_1-z_2|^{1/K}$. In NPS, $K\le1+c_2\|q\|$ is close to
1, and there the left inequality is true (see R1). The paper's (S6) states it for every $K$, where it is false.

**B3. Standard facts.**
- (S1), the measurable Riemann mapping theorem, is correct as stated. This covers the normalized solution $f^\mu$, the
  principal solution for compactly supported $\mu$, the dilatation $\frac{1+k}{1-k}$, and the disc version (extend by
  0, take a Riemann map, uniqueness by (S2) and the Schwarz lemma). [AIM, Theorem 5.3.2] is the measurable Riemann
  mapping theorem; LMNN cites it under this number.
- (S2), Stoilow factorization with its converse, is correct. [AIM, Theorem 5.5.1] is confirmed by LMNN's "p. 179,
  Theorem 5.5.1".
- (S3) is correct (Ahlfors, Ch. V):
  - $B$ is an $L^2$-isometry (multiplier $\bar\xi/\xi$) and is bounded on $L^p$, with $\|B\|_p\to1$ as $p\to2$ by
    Riesz–Thorin;
  - $\partial_{\bar z}\mathcal Cf=f$, $\partial_z\mathcal Cf=Bf$, and $|\mathcal Cf|\le C_{p,R}\|f\|_p$;
  - $\sigma=(I-\mu B)^{-1}\mu$ and $\Phi^\mu=z+\mathcal C\sigma$.
- (S4) is correct. I checked the $L^p$ convergence $\sigma_j\to\sigma$ from the identity
  $(I-\mu_jB)(\sigma_j-\sigma)=(\mu_j-\mu)(1+B\sigma)$ together with dominated convergence. I also checked the argument
  for locally uniform convergence of the inverses.
- Ahlfors–Bers holomorphic dependence. The paper proves what it needs in Lemma 2.2(a): holomorphy into $L^2$ on all of
  $|b|<1$. This is the right form; holomorphy into one fixed $L^p$, $p>2$, would only hold for $|b|<1/\|B\|_p$.
- (S5) is correct:
  - Koebe in distance form, $\frac14(1-|\zeta|^2)|f'|\le\operatorname{dist}\le(1-|\zeta|^2)|f'|$ [Pom, Cor. 1.4];
  - Bieberbach, $|a_2|\le2$;
  - Gehring–Osgood [GO, Theorem 3] with exponent $\alpha=K^{1/(1-n)}=1/K$ for $n=2$, checked through statements of the
    theorem in later literature (GO itself not accessed in full).
- (S6):
  - the area formula and $J_h\le|Dh|^2$ are correct;
  - Mori's upper bound $16|z_1-z_2|^{1/K}$ is correct;
  - the lower bound with $\frac1{16}$ is false for $K>5$ (R1).

  The literature confirms that 16 is the best constant uniform in $K$ in Mori's theorem. It also confirms that the
  optimal constant satisfies $M(K)\ge16^{1-1/K}$ (Lehto–Virtanen, 2nd ed., p. 68, as quoted in later work). Applying
  the upper bound to $h^{-1}$ gives the correct lower bound $16^{-K}|z_1-z_2|^K$.
- Runge's theorem [Ru, Ch. 13], Weyl's lemma, the Poincaré lemma for $L^2_{\rm loc}$ curl-free fields, the Lax–Milgram
  lemma and Arzelà–Ascoli are standard and correctly applied.

**B4. Models known in substance.**
- In Proposition E(a), in the natural parameter $\zeta=z^n/n$ of $z^{2(n-1)}dz^2$ the map is $\zeta\mapsto\zeta+b\bar\zeta$.
  I checked this: $h^n/n=z^n/n+b\bar z^n/n$. This is the Teichmüller local model [Str].
- E(b) is a one-variable example, and the radial stretch is classical.

The paper says these are known in substance and claims only that it did not find the uniform constants stated. That is
appropriate.

**B5. Bibliography.** There are 18 entries. `code_audit2/bib_check.py` (output `bib_check_output.txt`) checks the 15
DOIs against their Crossref records and the 6 arXiv identifiers (with versions) against the arXiv API. Titles, authors,
journals, volumes, issues, pages and years all agree with the printed entries:

| Entry | Identifiers checked | Remark |
|---|---|---|
| Ah | doi:10.1090/ulect/038 | |
| AB | doi:10.2307/1970141 | |
| AIM | doi:10.1515/9781400830114 | Crossref year 2008 is the electronic edition; print 2009 as printed |
| AM | doi:10.1137/S0036141093249080 | |
| Ast | doi:10.1007/BF02392568 | |
| GM | doi:10.1007/BF02788786 | the issue number (1) is not printed, which is fine |
| GO | doi:10.1007/BF02798768 | |
| LM | doi:10.4310/CDM.2018.v2018.n1.a4; arXiv:1908.01639v1 | |
| LMNN | doi:10.1007/s00222-025-01340-1; arXiv:2007.07034v1 | |
| LV | doi:10.1007/978-3-642-65513-5 | |
| MOV | doi:10.1016/j.matpur.2009.01.010; arXiv:0802.1185v2 | |
| MY | arXiv:2607.04051v1 | 2026 preprint, no DOI |
| NPS | doi:10.1353/ajm.2005.0030; arXiv:math/0402412v2 | |
| Pom | doi:10.1007/978-3-662-02770-7 | |
| Ru | — | no DOI |
| Sh | doi:10.5186/aasfm.2018.4359; arXiv:1802.09137v2 | |
| Str | doi:10.1007/978-3-662-02414-0 | |
| Ve | — | no DOI |

**B6. Own literature search.** I ran eight web searches and read the arXiv sources listed above. The queries covered:
- follow-ups of [NPS, §7.1] (a bi-Lipschitz or $C^1$ choice of $h$ in $F=\varphi\cdot(U\circ h)$);
- Lipschitz quasiconformal changes of variables for divergence-form equations;
- Beurling transforms of $\overline G/G$ and $\overline{P'}/P'$, with residues and harmonic numbers;
- uniform bi-Lipschitz constants for Teichmüller local models;
- the Mori constant.

I found nothing that addresses [NPS, §7.1] or contains Theorems B or C. Later works citing NPS, such as LMNN, use the
factorization as it is. Two items I judged unrelated:
- a 2026 preprint (doi:10.5281/zenodo.23445095) in which harmonic numbers arise as Beurling-transform norms of
  different, radial-type polynomials $z^2\sum_j(1-|z|^2)^j$;
- arXiv:2609.11444, which concerns harmonic functions in dimension $n\ge3$.

Two items are relevant to R1: arXiv:2611.21805 (a preprint on the sharp Mori constant $16^{1-1/K}$) and
doi:10.1090/S0002-9947-2011-05281-5 (Mori's theorem in $n$-space). Both state that 16 is optimal uniformly in $K$. The
novelty statements in §1.5 ("new as far as we can tell") are appropriate.

## C. Independent re-derivation

I re-derived every proof from the statements by hand. Section D gives numerical confirmation. Items flagged in STATUS.md
as checked by only one pre-paper audit are marked *hostile only* or *blind only*.

**C1. Lemma 3.1.**
- (a): $\Delta F+qF=\varphi\Delta u+2\nabla\varphi\cdot\nabla u+u(\Delta\varphi+q\varphi)$, so
  $\operatorname{div}(\varphi^2\nabla u)=\varphi(\varphi\Delta u+2\nabla\varphi\cdot\nabla u)=0$. With $\Delta u=4g_{\bar z}$
  and $\nabla\psi\cdot\nabla u=2(\psi_zu_{\bar z}+\psi_{\bar z}u_z)$ this gives
  $g_{\bar z}=-\psi_{\bar z}g-\psi_z\bar g$.
- (b):
  - $A$ satisfies $g_{\bar z}=Ag$ everywhere, including where $g=0$, and $|A|\le2|\psi_z|$.
  - $s=\mathcal C(A\mathbf 1_{D'})$ is continuous with $|s|\le2r'\sup|A|$, because
    $\iint_{D'}|w-z|^{-1}dA\le2\pi r'$.
  - $G=e^{-s}g$ is holomorphic by Weyl's lemma.
  - The open-and-closed argument for $V$ is correct.

Correct.

**C2. Theorem D** (STATUS flagged item 1: constraint (b) and part (ii) were hostile only).
- (i) With $c=-i\tilde v_{\bar z}/\overline{u_z}$ and $\tilde v$ real, $\tilde v_z=-i\bar cu_z$, which gives (3.2).
  - The Beltrami equation gives $|1-c|=|\mu_h||1+c|$ and excludes $c=-1$.
  - It also gives $\mu_h=\kappa\,\overline{u_z}/u_z$ with $|\kappa|=|\mu_h|\le k$.
  - For (b): $c\,\overline{u_z}=-i\tilde v_{\bar z}\in L^2_{\rm loc}$, and $\partial_z(c\,\overline{u_z})=-\frac i4\Delta\tilde v$
    is $i$ times a real distribution.
- (ii) For $V=2ic\,\overline{u_z}$, $\partial_zV=\frac12(\operatorname{div}V+i\operatorname{curl}V)$, so
  $\operatorname{curl}V=4\operatorname{Re}\partial_z(c\,\overline{u_z})=0$.
  - The Poincaré lemma in $\mathbb D$ gives $\tilde v$ with $\tilde v_{\bar z}=ic\,\overline{u_z}$.
  - $\tilde w=u+i\tilde v$ then solves $\tilde w_{\bar z}=\mu\tilde w_z$ with $|\mu|=|1-c|/|1+c|\le k$; here $c\ne-1$ by
    (a), since $k<1$.
  - (S1) and (S2) give $h$ and $W$ with $U\circ h=u$; uniqueness up to rotations follows from (S1).
- (iii) Solving $\kappa(1+\bar c)=1-c$ together with its conjugate gives
  $c(1-|\kappa|^2)=1-2\kappa+|\kappa|^2$. This holds for non-real $\kappa$ too, so the printed formula is right.
  - For $c=\varphi^2$: $\kappa=m$, (a) holds with $k_\varphi$, and (b) holds because
    $\operatorname{Re}\partial_z(\varphi^2u_{\bar z})=\frac14\operatorname{div}(\varphi^2\nabla u)=0$.
  - $\tilde v_x=-\varphi^2u_y$ and $\tilde v_y=\varphi^2u_x$, which is the NPS stream function.
- Remark 3.3:
  - (a) is correct: $c=1+i\alpha$ is constant, $\kappa=-i\alpha/(2-i\alpha)$, and $h=z+\kappa\bar z$.
  - (b) is correct. $c\,\overline{u_z}=\varphi^2u_{\bar z}+\overline{AG}$ satisfies (b). With $|c-\varphi^2|\le\varepsilon$,
    (a) holds with $k=(k_\varphi+\varepsilon)/(1-\varepsilon)$, because
    $(k-k_\varphi)(1+\varphi^2)\ge\varepsilon(1+k)$ reduces to $1+\varphi^2\ge1$. The statement is only useful when
    $k<1$, that is $\varepsilon<(1-k_\varphi)/2$; see O3.
  - (c) is correct.

Correct.

**C3. Proposition F** (*hostile only*).
- Non-smoothness. A $C^1$ map with invertible differential has continuous $\mu_h$. The coefficient
  $\mu_F=m\,e^{-2i\operatorname{Im}s}(\overline{G_1}/G_1)e^{-2ij\arg(z-z_0)}$ is continuous off $z_0$ and equals $\mu_h$
  a.e., hence everywhere off $z_0$. Since $m(z_0)\ne0$ and the last factor has no limit at $z_0$, this is a
  contradiction.
- Existence:
  - For $\|q\|<j_{0,1}^2$ the form $\int|\nabla f|^2-\int qf^2$ is coercive on $W^{1,2}_0(\mathbb D)$, so the Dirichlet
    problem is uniquely solvable and the solution space is infinite-dimensional.
  - $\varphi\equiv1$ on $\frac12\mathbb D$ would force $q\equiv0$ there.
  - The three linear conditions $F(z_0)=0$, $\nabla F(z_0)=0$ leave some $F\not\equiv0$. Then $u=F/\varphi$ is not
    constant, since $u(z_0)=0$, and $\nabla u(z_0)=0$.
  - For $q\equiv\lambda$, $F=\operatorname{Re}\mathcal E_2$ works.

Correct. On scope, see R2: the range $\|q\|<j_{0,1}^2$ lies outside (1.1) as written.

**C4. Proposition E, Lemma 4.1, Remark 4.2.**
- (a):
  - $\Theta'=1-2\operatorname{Re}\frac{w}{1+w}=\frac{1-|w|^2}{|1+w|^2}>0$ and $|h_z|=|1+w|^{-(n-1)/n}$.
  - $|Dh|\le(1+|b|)(1-|b|)^{-(n-1)/n}\le L_b$ and $\ell(Dh)\ge(1-|b|)(1+|b|)^{-(n-1)/n}\ge L_b^{-1}$.
  - Uniqueness follows from (S2) and Liouville.
- (b): $h_z=1/(1+b'E)$, $h_{\bar z}=bE/(1+b'E)$, and $\mu_h=bE=b\,\overline G/G$ for $G=e^{\Lambda z}$. $h$ is a proper
  local diffeomorphism, hence a homeomorphism.
- (c) and Lemma 4.1:
  - $D(0,1-\varepsilon)\subset H(\mathbb D)\subset D(0,1+\varepsilon)$;
  - on $E$, $\operatorname{dist}(x,\partial\Omega)\ge\frac{1-3\varepsilon}2$, so Koebe gives $|A'|\le\frac2{1-3\varepsilon}$;
  - the Schwarz lemma gives $|A(x)|\le|x|/(1-\varepsilon)<\rho$ on $E$;
  - Koebe gives $|(A^{-1})'|\le4(1+\varepsilon)/(1-\rho^2)$ on $D(0,\rho)$;
  - in (a), $\varepsilon=|b|$. In (b), $|D(H-{\rm id})|\le\frac{2|b|}{1-|b|}=\varepsilon$, and $\varepsilon<\frac13$
    exactly when $|b|<\frac17$.

  The constants are as printed.
- Remark 4.2: $(g_\alpha)_z=(1+\frac\alpha2)|z|^\alpha$, $(g_\alpha)_{\bar z}=\frac\alpha2|z|^\alpha z/\bar z$, and
  $\mu=\frac{\alpha}{2+\alpha}z/\bar z$.

Correct.

**C5. Theorem C, (1.6), Remark 5.2.** Re-derived from Green's formula with
$\Phi=(\overline P-\overline{P(z_0)})/(G(w-z_0)^2)$ and $\partial_{\bar w}\Phi=\nu/(w-z_0)^2$.
- Outer circle. On $|w-c|=R$, $\Phi$ equals a rational function whose poles ($Z(G)$, $z_0$, $c$) all lie in $D$ and
  which is $O(|w|^{-2})$ at $\infty$, so the integral is 0.
- Circle around $z_0$, a zero of order $N_0\ge0$. The leading term
  $\frac{\bar g_0}{(N_0+1)g_0}\bar\zeta^{N_0+1}/\zeta^{N_0+2}$ integrates to 0 and the error is $O(1)$, so the
  contribution is $O(\delta)$.
- Circles around $a\in Z(G)\setminus\{z_0\}$: the residue term plus $O(\delta^2)$.
- Conclusion. The integrand is bounded near $a\ne z_0$, so the limit is $B_D\nu(z_0)$. The constant is
  $-\frac1\pi\cdot(-\frac1{2i})\cdot2\pi i=1$.

The proof covers $z_0\in Z(G)$ of any order, and Section D checks this case numerically.
- Ring with a gap:
  - $G_N'(a)=N/(a(a-1))$, so $\operatorname{Res}=\frac{a}{N(a-1)}=\frac1N+\frac1{N^2}\sum_{m=1}^{N-1}ma^m$, using
    $(a-1)\sum_{m=1}^{N-1}ma^m=N$;
  - the orthogonality relations give the bracket $-1+l/N$ for $l<N$ and $0$ for $l=N$, hence $1-H_N$;
  - at $0$, $\operatorname{Res}=(1-a^{-1})/N$, which gives $\frac1N-\frac1{N-1}$.
- Remark 5.2:
  - $P(a)-P(0)=(-1)^Ma^{N+M+1}\frac{N!M!}{(N+M+1)!}$;
  - $\operatorname{Res}_a w^{-N-2}(w-a)^{-M}=(-1)^{M-1}\frac{(N+M)!}{(N+1)!(M-1)!}a^{-N-M-1}$;
  - the product is $-(\bar a/a)^{N+M+1}\frac{M}{(N+1)(N+M+1)}$.

Correct.

**C6. Lemmas 2.1–2.3** (STATUS flagged item 2 is Lemma 2.2).
- Lemma 2.1:
  - Bieberbach for $(g(w+d\zeta)-g(w))/(d\,g'(w))$ gives $|g''/g'|\le4/d$;
  - integration gives at most $4k_\Omega$;
  - $k_{D(0,4)}(0,1)\le\log\frac43$;
  - Gehring–Osgood then gives $C_K$ as printed.
- Lemma 2.2(a) is correct. Convergence in $L^2$ for $|b|<1$ also follows directly from $\|B\|_2=1$; see O4.
- Lemma 2.2(b):
  - Difference quotients: $(I-\mu_1B)(\tau_t\sigma_1-\sigma_1)=(\tau_t\mu_1-\mu_1)(1+B\tau_t\sigma_1)$, so
    $\sigma_1\in W^{j,p}$ by iteration.
  - For $X=e^\omega$ with $\omega=\mathcal C\tau$ and $\tau=(I-\mu_1B)^{-1}\partial_z\mu_1$:
    $\partial_{\bar z}X=X\tau=X(\partial_z\mu_1+\mu_1B\tau)=\partial_z(\mu_1X)$, the same equation as $\partial_z\Psi_b$.
    Uniqueness holds because $Y=B(\mu_1Y)$ in $L^p$ with $r\|B\|_p<1$.
  - $|\omega|\le C_r$, and $\Psi_b^{-1}$ is $\Lambda_r$-Lipschitz.
  - $g_b=\Phi_b\circ\Psi_b^{-1}$ is principal, with dilatation at most $(\frac{1+r}{1-r})^2$ and coefficient supported in
    $D(0,R_1+C(r))$, so $|g_b-{\rm id}|\le C_r'$.
  - The discs of radius $\rho/(4\Lambda_r)$ lie in $V$, and Cauchy's estimates finish the proof.
- Lemma 2.2(c): the averages $A_\varepsilon$ are holomorphic, since they are continuous linear functionals of an
  $L^2$-valued holomorphic map. $|A_\varepsilon-\partial_z\Phi_b(z_*)|\le C_r\varepsilon$, and the derivative at 0 is
  $B\nu(z_*)$ by continuity of $B\nu$ near $z_*$.
- Lemma 2.3: Stoilow in $D'$, convergence of inverses (S4), Weierstrass, and the converse of (S2).

Correct.

**C7. Theorem B** (*hostile only*).
- $\nu_N$ is real-analytic on $D(0,\rho)$ and $D(1,\rho)$ with $\rho=\sin(\pi/N)$.
- $f(b)=\log(\partial_z\Phi_b(1)/\partial_z\Phi_b(0))$ is holomorphic in $|b|<1$ by Lemma 2.2(c), with
  $f'(0)=(1-H_N)-(\frac1N-\frac1{N-1})=1-H_N+\frac1{N(N-1)}$, so $|f'(0)|\ge H_N-2$.
- Suppose $h_\gamma$ solves the equation in $D(0,4)$ and is $L$-bi-Lipschitz on $D(0,2)$.
  - Then $h_\gamma=g\circ\Phi_b$, and $h_\gamma$ is $C^1$ near 0 and 1 with $|\mu_{h_\gamma}|=\beta$ there.
  - From $(1+\beta)|\partial_zh_\gamma|\le L$ and $(1-\beta)|\partial_zh_\gamma|\ge1/L$ we get
    $|\log|\partial_zh_\gamma||\le\log L$.
- Lemma 2.1 with $H=\Phi_b|_{D(0,4)}$, which is $K$-quasiconformal, gives $|\operatorname{Re}f|\le2\log L+C_K$ on
  $|b|=\beta$, hence on $|b|\le\beta$.
- $\tan(\pi w/(4M'))$ maps the strip onto $\mathbb D$. The Schwarz lemma gives
  $\frac{\pi\beta}{4M'}|f'(0)|\le1$, which contradicts (1.4).

Correct, with the printed constants.

**C8. Theorem A, first proof; Lemmas 7.2 and 7.3; Remark 7.4.**
- Lemma 7.2: the coefficients satisfy $4(k+1)(j+k+1)e_{k+1}=-\lambda e_k$. The bounds follow from $j!/(j+k)!\le1$ and
  $e^x-1\le xe^x$, and the Bessel form from the series for $J_j$.
- Lemma 7.3:
  - (a): $|R_\delta|+|\nabla R_\delta|\le C\delta^2$ on $|\zeta|\le R_0$, and the phases converge off $Z(P')$.
  - (b): $\mu_{H_i}\to m(z^*)\overline{P'}/P'$ a.e. Arzelà–Ascoli with a diagonal argument gives an $L$-bi-Lipschitz
    limit, which maps onto $\mathbb C$. Lemma 2.3 applies in each disc $D(0,T)$.
- First proof:
  - $\beta=|m(z^*)|\in(0,1)$ because $\varphi(z^*)\ne1$;
  - $\operatorname{sgn}(m(z^*))e^{-2i\alpha}=e^{i\gamma}$ gives $m(z^*)\overline{P'}/P'=\beta e^{i\gamma}\nu_N$;
  - the restriction of the limit to $D(0,4)$ contradicts Theorem B.
- Remark 7.4: $N\approx L^{8/(\pi\beta)}e^{4C_K/(\pi\beta)}$ up to a bounded factor.
- The examples after Theorem A are correct. $I_0(\sqrt{-\lambda}|z|)$ and $J_0(\sqrt\lambda|z|)$ with $\lambda<j_{0,1}^2$
  are positive and bounded above and below. Points $z^*$ with $\varphi(z^*)\ne1$ exist, because $\varphi\equiv1$ on an
  open set forces $\lambda=0$.

Correct.

**C9. Theorem A, second proof; Lemma 7.5; Remark 7.6** (*blind only*).
- Lemma 7.5:
  - $K_n$ is compact with connected complement, so Runge applies, and $\nu_n\to(1-w)/(1-\bar w)$ a.e.;
  - with $\alpha=\frac{2b}{1-b}>-1$, $\frac{\alpha}{2+\alpha}=b$;
  - $f=1+g_\alpha(\cdot-1)$ has $f(0)=0$, $f(1)=1$ and $\mu_f=b\nu_\infty$, so $f=f^{b\nu_\infty}$, which is not
    bi-Lipschitz;
  - by (S4), bi-Lipschitz bounds would pass to this limit.
- Second proof: $A=H\circ(f^{b\overline Q/Q})^{-1}$ is affine with $A(0)=0$ and $|a_1|=|H(1)|\in[L^{-1},L]$, so
  $f^{b\overline Q/Q}$ would be $L^2$-bi-Lipschitz, a contradiction.
- Remark 7.6: $|\varphi_1-1|\le2C\|q\|/(1-C\|q\|)\le4C\|q\|$. The remark claims only "no contradiction".

Correct.

**C10. Proposition 8.1** (*hostile only*) **and the claim after it.**
- The proof uses only Mori's upper bound, applied to $h^{-1}$ and to $h$. With $r_2=32^{-K_0}$ and
  $r_3=(r_2/32)^{K_0}$ it gives the three inclusions.
- The area factor $L^2$ comes from (S6).
- $U_2(0)=u(0)=0$, and [NPS, Theorem 2.2] applies.
- The max comparisons involve $c_*$ and $C_*$.
- After $\ell$ halvings, $\beta(\mathbb D,U_2)\le\ell\beta(F)+a$. Hence $\beta^*\le(\ell+a+3)\beta^*(F)$, and the
  logarithmic bound follows from $\log3>1$.
- So $c=c_0r_2^2L^{-2}/(1+\log(\ell+a+3))$, which depends only on $K_0$, $L$, $c_*$, $C_*$.

The claim after Proposition 8.1 is also correct. [NPS, §5] uses Theorem 3.2 only inside Lemma 5.3, for the rescaled $F$
on good discs ($\rho_0^2q_+\le\varepsilon_0$, $F(0)=0$), followed by [NPS, Theorem 4.1] ($\log\beta^*\le C\log\lambda$).
If $\rho_0$ is also chosen with $\rho_0^2q_+\le\varepsilon_1$, Proposition 8.1 gives $a/\log\lambda$ in Lemma 5.3 and
then in Theorem 1.4.

Remark 8.2 is a sketch and claims nothing. Its Borel–Carathéodory step is right: $|F'(0)|\le2M_1/\beta$ when
$\operatorname{Re}F\le M_1$ on $|b|=\beta$ and $F(0)=0$.

**C11. Other statements.**
- (BL) implies (Lip) after decreasing $\varepsilon_1$.
- The consequence drawn after Theorem A (no uniform bi-Lipschitz bound for the NPS maps on $\frac12\mathbb D$, so the
  bound in the quotation fails for them) is correct.
- Definition 1.3 identifies the NPS-type maps as $A\circ h_F$ via (S2), which is correct. For $\varphi$ as in
  [NPS, Lemma 3.3], $h_F$ is the map of [NPS, Lemma 3.4].

## D. Own spot checks

All scripts in `code_audit2/` are my own implementations; none is derived from `code/`. Outputs are in the
corresponding `*_output.txt` files.

1. **Ring values (1.6)** (`spot_checks.py` (1)). Closed-form residues $1/(G_N'(a)(a-z_0)^2)$ at 40 digits, for
   $N\in\{2,3,7,11,25,50,100,200,400\}$:
   - $|B(1)-(1-H_N)|\le2.0\cdot10^{-38}$;
   - $|B(0)-(\frac1N-\frac1{N-1})|\le3.7\cdot10^{-40}$.
2. **Theorem C by direct principal-value quadrature** (`spot_checks.py` (2)). I used nested adaptive quadrature in polar
   coordinates about $z_0$ over a disc not centred at $z_0$, against exact residues from computer algebra.
   - $G_4$ and $G_7$ at $z_0\in\{0,1\}$ over $D(0.25-0.15i,2.3)$: $|{\rm diff}|\le8.7\cdot10^{-16}$.
   - Control, $G_5$ over $D(1,0.9)$, which contains only two zeros: $-0.970766$, matching §9(b)'s $-0.9708$.
   - $z_0$ a double zero of $G$: $3.6\cdot10^{-12}$.
   - A double zero away from $z_0$: $2.5\cdot10^{-16}$.
   - $z_0$ next to a simple zero: $1.3\cdot10^{-15}$.
3. **Remark 5.2 in exact arithmetic** (`spot_checks.py` (3)). For four triples $(N,M,a)$, the difference between the
   formula and the closed form is exactly 0.
4. **(S6) counterexample** (`spot_checks.py` (4)). Take $h(z)=z|z|^{K-1}$, with $|\mu_h|=\frac{K-1}{K+1}$ ($=5/7$ at
   $K=6$, confirmed), and $z_{1,2}=\pm\frac12$.
   - The $\frac1{16}$ lower bound holds for $K\le5$, with equality at $K=5$.
   - It fails at $K=6$ ($2^{-5}<\frac1{16}$) and at $K=8$.
   - The $16^{-K}$ form holds in all cases.
5. **Lemma 7.2 bounds** (`spot_checks.py` (5)). Over a grid of $(j,\lambda,T)$, the worst ratio to the stated bound is
   0.9876, which is at most 1.
6. **Theorem D(iii) and Remark 3.3(b)** (`spot_checks.py` (6)).
   - The residual of $\kappa(1+\bar c)=1-c$ is at most $4\cdot10^{-14}$.
   - Condition (a) and $|\kappa|\le k$ agree in every case, with 0 disagreements.
   - In Remark 3.3(b), $\max(|1-c|-k|1+c|)=-1.2\cdot10^{-3}\le0$.
7. **Proposition E(a) beyond the paper's range** (`spot_checks.py` (7)). With $n=200$ and $|b|=0.95$:
   - the $\Theta'$ formula holds to a relative error of $3.6\cdot10^{-6}$ at $10^5$ random angles;
   - $\min\Theta'=1/L_b=0.0256$;
   - the ratios over $2\cdot10^5$ random pairs lie in $[0.0257,38.42]\subset[L_b^{-1},L_b]=[0.0256,39]$.
8. **Independent spectral solver for §9(d)** (`fft_check.py`, `fft_convergence.py`). The solver uses Neumann iteration
   with multiplier $\bar\xi/\xi$ on $[-8,8)^2$ and tolerance $10^{-12}$.
   - **First order.** The quotient $(D(0.02)-D(-0.02))/0.04$ against
     $\operatorname{Re}f'(0)=1-H_N+\frac1{N(N-1)}$:
     - $N=8$: $-1.70064$ against $-1.70000$ ($1024^2$);
     - $N=16$: $-2.37721$ against $-2.37656$ ($1024^2$);
     - $N=32$: $-3.05901$ against $-3.05749$ ($2048^2$).

     The quotient in the imaginary direction is at most $7\cdot10^{-8}$, consistent with $\operatorname{Im}f'(0)=0$.
   - **Table entries.**

     | Case | Grid | This audit | Table |
     |---|---|---|---|
     | $N=8$, $b=\pm0.3,\pm0.6$ | $1024^2$ | $-0.4773$, $0.5434$, $-0.8492$, $1.1335$ | $-0.477$, $0.544$, $-0.851$, $1.134$ |
     | $N=32$, $b=\pm0.3$ | $2048^2$ | $-0.8796$, $0.9593$ | $-0.880$, $0.959$ |
     | $N=16$, $b=\pm0.6$ | $2048^2$ | $-1.28606$, $1.57920$ | $-1.286$, $1.579$ |
     | $N=16$, $b=\pm0.6$ | $4096^2$ | $-1.28612$, $1.57949$ | — |

     On $1024^2$ the $N=16$, $b=0.6$ entry is $-1.2993$, so that grid is too coarse for this entry. The table's
     $2048^2$ grid is converged to about $3\cdot10^{-4}$.
   - **Cutoff profile.** Replacing the cosine cutoff with a different smooth profile changes $D(b)$ by at most
     $2\cdot10^{-4}$. With the sharp cutoff $\mathbf 1_{D(0,4)}$ of Theorem B the change is at most $4\cdot10^{-3}$,
     and the first-order quotient for $N=16$ is $-2.37655$. This is consistent with the $D$-independence in Theorem C.
9. **Bibliography** (`bib_check.py`): see B5.

## E. Name scan

I searched the following files for names of technology companies, AI labs and AI products, for generic terms (software
agents, AI, language models), and for e-mail addresses (regular expression):
- `main.tex`;
- the text of the committed `main.pdf` (via `pdftotext`) and its metadata;
- `STATUS.md`;
- all eight files in `code/`;
- all files in `code_audit2/`;
- this report.

Results:
- The only hit in `main.tex` and the PDF text is the required acknowledgment line (l. 535).
- Other matches are false positives. Some are substrings of ordinary words in bibliography entries. Two are generic
  words: "agents" in STATUS.md l. 56, which describes the acknowledgment and names nothing, and the generic HTTP header
  name in my `bib_check.py`.
- There are no e-mail addresses anywhere.
- The PDF Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The final version of this report was rescanned and contains no such names.

## F. STATUS.md item by item

- **Target and sources** (l. 3–24): all correct.
  - The NPS passage is §7.1, p. 30 of arXiv v2: TeX l. 1579 is the header, l. 1580 the label, and the text runs from
    l. 1582 to l. 1598. The table row's "l. 1582–1598" and the header's "l. 1579–1598" are both accurate.
  - The PDF-text lines start at l. 1342 in my copy (l. 1341–1355 in STATUS). This is immaterial.
  - The introduction quote (p. 5, TeX l. 301–304, continuing to l. 305) and all other quotation locations (LM l. 465 and
    442, MOV l. 100–102, MY l. 93, LMNN l. 571–596) are correct.
  - The printed NPS numbers are correct. The description of (3.7) as "Mori's inequality with the constants 1/16 and 16"
    accurately describes NPS. Once R1 is applied, STATUS should record that the paper's (S6) states the lower bound as
    $16^{-K}$ (O6).
- **Answer and scope** (l. 25–42): accurate. N082 is PARTIAL (modest).
  - (Q2-int) corresponds to (BL), which remains open, as does (C¹).
  - The one-sided (Q2-Lip) corresponds to (Lip), which is open for the NPS map (Problem 2). The missing lemma is the
    lower bound $\lambda_\delta\ge c_0$ on the local scale factor of the blow-ups (Remark 8.2), which is "not proved".
  - All quoted scope sentences are present verbatim: the abstract; §1.1 "We do not answer the question."; §1.4 "This
    does not answer the question.", "We do not know whether (BL) holds; it remains open, and so does (C¹).", "We also
    do not know whether the NPS map satisfies the one-sided bound (Lip)", "Theorem A does not show that the double
    logarithm … is necessary."; §8 "We stress that neither (BL) nor (Lip) is known."; Remark 8.2 "We have not proved
    this lower bound."
- **Paper facts** (l. 43–62): correct.
  - Revision 0, 14 pp.; title and short title; MSC; md5 (both match).
  - The author line; the PDF metadata; `hidelinks,hypertexnames=false` (l. 4).
  - The build: four passes, clean, the second build differs only in dates and /ID.
  - The acknowledgment as the only mention.
  - The numbering conventions.
- **Structure** (l. 63–77): matches the compiled paper.
- **Numbering map from the target files** (l. 78–102): not re-checked against the target files, which I did not use, to
  keep this audit independent. It is consistent with the paper's content.
- **Audit fixes and where they are applied** (l. 104–139): every "where applied" claim is borne out by the text.
  - The paragraph after Theorem D and the hypothesis that $u$ is not constant.
  - Proposition F: the existence statement and its scope.
  - Lemma 4.1: the convex discs $E$ and $D(0,\rho)$.
  - Proposition E(c): $\varepsilon=2|b|/(1-|b|)<1/3$.
  - No distortion exponent is stated; Remark 4.2 is labelled heuristic.
  - Lemma 2.2(a): $L^2$ holomorphy. Lemma 2.2(b) and (c) are written out.
  - Lemma 2.3 is used in Lemma 7.3(b).
  - $C_K$ and (S5) as $[GO$, Theorem 3$]$ for $n=2$.
  - $M=2\log L+C_K$.
  - $k_\varphi=\sup_{\mathbb D}|m|$.
  - Remark 7.6 with $\varphi_1$.
  - "not a $C^1$ diffeomorphism" in the abstract and §1.4.
  - [AM] is cited only for its subject (§1.5).
- **Contents and status table** (l. 141–173): the statuses are consistent with my findings. I independently confirmed
  every row, including those marked hostile only or blind only (Section C).
- **Flagged items:**
  1. Theorem B, Proposition F, Proposition 8.1 and the claim after it, Theorem D(b) and (ii), and the second proof of
     Theorem A (§7.3): all re-derived and correct (C2, C3, C7, C9, C10).
  2. Lemma 2.2: re-derived in detail and correct (C6). My solver's first-order quotients in the real and imaginary
     directions (D8) are consistent with holomorphy in $b$. This partly replaces the hostile audit's holomorphy test,
     which `code/` does not reproduce.
  3. Writer's additions: all verified. These are $C_K$, Lemma 2.3, Lemma 4.1 and $L'$, Remark 3.3(a) and (c), Remarks
     4.2, 7.4 and 7.6, the constants $r_2$, $r_3$, $\ell$, $a$, the formulations, the generality of Theorem A, and the
     Lax–Milgram argument. The generality of Theorem A and of Proposition F conflicts formally with (1.1); see R2.
  4. Remark 8.2: a sketch that claims nothing. Its steps are plausible and its Borel–Carathéodory step is correct.
  5. Citations checked only partly:
     - I confirmed the numbers [AIM, Theorems 5.3.2 and 5.5.1] through the published LMNN text, and [GO, Theorem 3]
       through later statements of it.
     - I found that the (S6)/(3.7) lower bound is false for large $K$ (R1).
     - Ahlfors, LV, Ru, Str, Ve, AB, Ast and Pom were not accessed. They are cited for standard facts, which I checked
       mathematically.
  6. Literature statements: my own search (B6) found nothing that contradicts them.
  7. Items not included: no item that the paper needs is missing.
  8. Numerical scripts: they rerun reproducibly (A6). The §9(d) table is confirmed by an independent solver (D8).
- **Credits** (l. 223–233): consistent with §1.5.
- **Audit record** (l. 235–239): "Paper audits: none yet." is to be updated by the coordinator.
- **References** (l. 241–263): confirmed (B5). The AIM electronic and print dates are noted correctly.
- **Reproducibility** (l. 265–281): confirmed. The outputs are identical except for runtimes, `code/` is 56 KB, and the
  quoted deviations agree with the outputs and with §9.
- **Status line** (l. 283–286): accurate. After the fixes, the statement "N082 PARTIAL (modest)" with (BL), (C¹) and
  (Lip) for the NPS map open remains correct.

## G. Required fixes and optional suggestions

### Required

**R1. (S6), the lower Mori inequality is false as stated.** Location: `main.tex` l. 199, item (S6), second sentence.

Old:
```latex
Mori: a $K$-quasiconformal $h\colon\D\to\D$ with $h(0)=0$ satisfies $\frac1{16}|z_1-z_2|^K\le|h(z_1)-h(z_2)|\le16|z_1-z_2|^{1/K}$ \cite[(3.7)]{NPS}, \cite[Ch.~III]{Ah}.
```
New:
```latex
Mori: a $K$-quasiconformal homeomorphism $h$ of $\D$ onto $\D$ with $h(0)=0$ satisfies $|h(z_1)-h(z_2)|\le16|z_1-z_2|^{1/K}$ \cite[Ch.~III]{Ah}, cf.\ \cite[(3.7)]{NPS}; applied to $h^{-1}$, this gives $|h(z_1)-h(z_2)|\ge16^{-K}|z_1-z_2|^K$.
```
Reason:
- $h(z)=z|z|^{K-1}$ is a $K$-quasiconformal homeomorphism of $\mathbb D$ onto $\mathbb D$ with $h(0)=0$.
- For $z_{1,2}=\pm\frac12$, $|h(z_1)-h(z_2)|=2^{1-K}<\frac1{16}=\frac1{16}|z_1-z_2|^K$ whenever $K>5$ (D4).

No proof changes. Proposition 8.1 uses only the upper bound, applied to $h$ and $h^{-1}$, exactly as in the new text. In
[NPS] the inequality is applied only with $K$ close to 1, so NPS is unaffected.

**R2. Scope of the smallness condition in (1.1).** Location: `main.tex` l. 76, first sentence of §1.2.

The problem: (1.1) includes $\|q\|<\varepsilon_0$, and Definitions 1.2 and 1.3 are stated for "a positive solution of
\eqref{eq:schr}". But the paper applies NPS-type maps well outside that range:
- Theorem A is stated for every $\lambda\ne0$;
- the remark after Theorem A uses $J_0(\sqrt\lambda|z|)$ for $0<\lambda<j_{0,1}^2$ and $I_0$ for every $\lambda<0$;
- the existence part of Proposition F is stated for $\|q\|<j_{0,1}^2$.

As written, these statements refer to objects that Definition 1.3 does not define. The proofs never use smallness
(C1–C9), so a sentence that fixes the scope suffices.

Old:
```latex
Solutions of \eqref{eq:schr} are real-valued and smooth in $\D$.
```
New:
```latex
Solutions of \eqref{eq:schr} are real-valued and smooth in $\D$. The condition $\|q\|<\eps_0$ is used only in the results quoted from \cite{NPS}, in (BL), (BL$_{\rm NPS}$), (Lip), (C$^1$), Proposition~\ref{prop:lip} and Problems~\ref{prob:bl} and~\ref{prob:lip}; in Definitions~\ref{def:admissible} and~\ref{def:nps} and in \S\S\ref{sec:admissible}--\ref{sec:proofA} it is dropped, and $q$ is any real function in $C^\infty(\D)$ with $\sup_\D|q|<\infty$ (in Theorem~\ref{thm:A}, $q\equiv\lambda$ with any $\lambda\ne0$).
```

### Optional

- **O1. Abstract** (l. 51). The amplitude is also bounded by the dilatation, and (b) is linear in $c$, not in $\kappa$.

  Old:
  ```latex
  (the phase of the Beltrami coefficient is forced, and its amplitude is constrained only by a linear condition)
  ```
  New:
  ```latex
  (the phase of the Beltrami coefficient is forced, and, apart from the dilatation bound, its amplitude is constrained only by a condition that is linear in a parameter $c$)
  ```
- **O2. Paragraph after Theorem D** (l. 150).

  Old:
  ```latex
  only the amplitude $\kappa$ is free, subject to the linear condition (b).
  ```
  New:
  ```latex
  only the amplitude $\kappa$ is free, subject to the dilatation bound (a) and to condition (b), which is linear in $c$.
  ```
- **O3. Remark 3.3(b)** (l. 273).

  Old:
  ```latex
  then (a) holds with $k=(k_\varphi+\eps)/(1-\eps)$.
  ```
  New:
  ```latex
  then (a) holds with $k=(k_\varphi+\eps)/(1-\eps)$, which is less than $1$ if $\eps<(1-k_\varphi)/2$.
  ```
- **O4. Proof of Lemma 2.2(a)** (l. 225). This is a clarity edit; the printed argument is correct.

  Old:
  ```latex
  So $b\mapsto\sigma_b$ is a power series with coefficients in $L^2$; letting $p\to2$, it is holomorphic in $|b|<1$,
  ```
  New:
  ```latex
  So $b\mapsto\sigma_b$ is a power series with coefficients in $L^2$; since $B$ is an isometry of $L^2$, $\|(\nu B)^j\nu\|_2\le\|\nu\|_2$, so it converges in $L^2$ and is holomorphic in $|b|<1$, and for each such $b$ it agrees with the $L^p$ sum for any $p>2$ with $|b|\|B\|_p<1$,
  ```
- **O5. §9(d).** Consider stating the grid dependence of the table. My independent solver gives the printed values on
  $2048^2$. They change by less than $5\cdot10^{-4}$ on $4096^2$ for the $N=16$, $|b|=0.6$ entries, but the $N=16$,
  $b=0.6$ entry is off by $1.3\cdot10^{-2}$ on $1024^2$.
- **O6. STATUS.md** (after R1). In the list of cited NPS numbers, add that the paper's (S6) gives the lower bound as
  $16^{-K}|z_1-z_2|^K$ (Mori's theorem for $h^{-1}$), because NPS's $\frac1{16}$ form holds only for $K$ near 1.

## Verdict

**PASS WITH FIXES**, with 2 required fixes (R1, R2) and 6 optional suggestions (O1–O6). All main results (Theorems A–D,
Propositions E and F) and Proposition 8.1 are correct; I re-derived them independently and confirmed them numerically.
The bibliography, quotations, build, metadata, author line and acknowledgment are in order. The paper accurately states
that the question of [NPS, §7.1] as posed, the variants (BL) and (C¹), and the one-sided bound (Lip) for the NPS map
remain open.

## Confirmation round (revision 1)

**Checked.** Revision 1, commit `cf5e1ae3`:
- `main.tex` md5 `bb57264343313c659bc6147d7f6b4f2d` and `main.pdf` md5 `44f71c04b8b846f7b684dd492b1e0486`; both match the
  stated values.
- This report, before this section, has md5 `338403bb949b1858f88b794bb35af506`, as recorded in `REVISIONS.md`.

I read `REVISIONS.md` and the full `main.tex` diff `c57f9973..cf5e1ae3` (108 lines). I did not diff the PDF, and I did
not read the other audit beyond what `REVISIONS.md` quotes.

### 1. My required fixes

- **R1** is applied verbatim in (S6) (l. 199). Only Mori's upper bound is cited, from [Ah, Ch. III], cf. [NPS, (3.7)];
  the lower bound $16^{-K}|z_1-z_2|^K$ is derived from it via $h^{-1}$. Proposition 8.1 uses only the upper bound, for
  $h$ and $h^{-1}$, so no proof is affected.
- **R2** is applied verbatim at the start of §1.2 (l. 76). All labels resolve; the PDF reads "… Proposition 8.1 and
  Problems 1 and 2; in Definitions 1.2 and 1.3 and in §§3–7 it is dropped …".

### 2. The other changes

- **Abstract** (other audit's R1). The new parenthesis, "they are parametrized by a complex amplitude subject to a
  pointwise bound and a linear condition", is correct.
  - By the proof of Theorem D, $\mu_h=\kappa\,\overline{u_z}/u_z$ with $\kappa=(1-c)/(1+\bar c)$.
  - (a) is the pointwise bound $|\kappa|\le k$, and (b) is linear in $c$.
  - $c$, and with it $\kappa$, is complex in general. Calling $c$ the amplitude matches §1.4.
- **Paragraph after Theorem D** (other audit's R2). Correct; I re-derived it.
  - Take $q\equiv0$, $\varphi\equiv1$, $F=\operatorname{Re}z$. Then $\overline{u_z}/u_z\equiv1$.
  - Every complex constant $\kappa$ with $|\kappa|<1$ still gives an admissible map $h(z)=z+\kappa\bar z$, with
    $U(w)=\operatorname{Re}(aw)$ and $a=(1-\bar\kappa)/(1-|\kappa|^2)$, since $a+\bar a\bar\kappa=1$.
  - So the phase of $\mu_h$ is not forced.
  - My O1 and O2 kept the words "the phase of the Beltrami coefficient is forced", which is wrong when $\kappa$ is not
    real. The reviser was right not to adopt them, and the new wording supersedes them.
- **§1.5, credit for the Beltrami reduction** (other audit's R3 and O2). Correct.
  - [BN] matches zbMATH: Convegno internaz. equazioni lineari alle derivate parziali, Trieste 1954, 111–140 (1955).
  - [Bo] matches Mat. Sb. (N.S.) 43(85):4 (1957), 451–503 (MR0106324); the English translation is Report 118, University
    of Jyväskylä, 2009 (zbMATH).
  - [Na] matches Crossref for doi:10.5802/aif.1256: Ann. Inst. Fourier 41 (1991), no. 1, 259–265.
  - The attribution is verbatim in NPS (arXiv v2, p. 4, TeX l. 249–259): "This idea is borrowed from Nadirashvili's
    paper [N]". There [N] is the same paper.
  - In [AM], the proof of Theorem 2.1 introduces the stream function and says that the resulting system "is just a
    special case of the elliptic systems studied by Bers and Nirenberg". It then factors $f=u+iv=F\circ\chi$, and
    Definition 2.3 defines geometric critical points through this factorization.
  - Bojarski's system $v_y=\alpha u_x+\beta u_y$, $-v_x=\gamma u_x+\delta u_y$, with measurable coefficients, is the
    stream-function system of a divergence-form equation. So "classical" is fair, and NPS are now credited only with
    using the reduction.
  - The LMNN subsection "Quasiconformal change of variables" exists (l. 571 of its source).
- **Remark 8.2** (other audit's R4 and my O3). Correct.
  - $c_0$ independent of $N$ and $\gamma$ is exactly what makes $M_1$ independent of $N$.
  - $\tilde H$ is $K$-quasiconformal on $\mathbb C$ with $K=(1+\beta)/(1-\beta)$, independent of $N$.
  - Quasisymmetry, $\tilde H(0)=0$ and $\max_{|\zeta|=1}|\tilde H|=1$ give $\min_{|\zeta|=4}|\tilde H|\ge1/\eta_K(1/4)=c(K)$.
  - Koebe's $\frac14$ theorem for $g^{-1}$ on $D(0,c(K))$, together with $|\Phi_b-z|\le C$ from (S3), gives
    $|g'(\Phi_b(0))|\ge c(K)/(4(4+2C))$.
- **Lemma 2.2(a)** (my O4 merged with the other audit's O4). Correct.
  - The $L^2$ series converges for $|b|<1$ by the isometry.
  - For each $b$ there is $p>2$ with $|b|\|B\|_p<1$, because $\|B\|_p\to1$.
  - The $L^2$ and $L^p$ sums agree because all terms vanish off $D(0,R_0)$.
- **Remark 3.3(b)** (my O3) is applied verbatim. It is correct: $(k_\varphi+\varepsilon)/(1-\varepsilon)<1$ if and only
  if $\varepsilon<(1-k_\varphi)/2$.
- **"The first of our two proofs"** (other audit's O1) is accurate. The second proof (l. 447–465) "does not use Theorems
  B and C" and never uses the residue formula.
- **§9(d), new sentence** (my O5, in the reviser's wording). The figures match `code/beltrami_fft_grid_output.txt` and
  my rerun, rounded to one significant figure:
  - largest change from $2048^2$ to $4096^2$: $5.1\cdot10^{-4}$ for $N\le16$ and $3.0\cdot10^{-3}$ for $N=32$;
  - largest change on $1024^2$: $6.1\cdot10^{-2}$, at $N=32$, $b=0.6$.
- **STATUS.md** (my O6) is applied (ll. 22–25).

I found no new error or overclaim in the changed text.

### 3. Precision of the table in §9(d)

The table is not presented as more than evidence. §9 says the scripts "are evidence only, and no proof uses them", and
the conclusion drawn from it ($D(b)$ grows roughly like $|b|\log N$) is qualitative and holds on every grid.

The $N=32$ entries of $D(b)$, however, are printed with a third decimal that is not reliable. The $1024^2$ and $4096^2$
values below are from `code/beltrami_fft_grid_output.txt`. My independent solver (`code_audit2/fft_check.py`, run
through `code_audit2/fft_n32_grid.py`, output in `code_audit2/fft_n32_grid_output.txt`) reproduces all four $4096^2$
values to five decimals, and the last column comes from it.

| $b$ | printed ($2048^2$) | $1024^2$ | $4096^2$ | $8192^2$ (own solver) |
|---|---|---|---|---|
| $0.3$ | $-0.880$ | $-0.87434$ | $-0.87661$ | $-0.87694$ |
| $-0.3$ | $0.959$ | $0.95050$ | $0.96048$ | $0.96073$ |
| $0.6$ | $-1.688$ | $-1.74920$ | $-1.68809$ | $-1.68769$ |
| $-0.6$ | $1.998$ | $1.99738$ | $2.00043$ | $2.00006$ |

- The grid sequences are not monotone. For $b=0.3$ the values are $-0.87434$, $-0.87961$, $-0.87661$, $-0.87694$. For
  $b=-0.6$ the change from $1024^2$ to $2048^2$ is $6.3\cdot10^{-4}$, and from $2048^2$ to $4096^2$ it is
  $2.4\cdot10^{-3}$. So the change from $2048^2$ to $4096^2$ is not an error bound.
- On the finest grids, three of the four printed entries are off by 2 or 3 units in the third decimal: about $-0.877$,
  $0.961$ and $2.000$, against the printed $-0.880$, $0.959$ and $1.998$.
- Rounded to two decimals ($-0.88$, $0.96$, $-1.69$, $2.00$), the values agree on the $2048^2$, $4096^2$ and $8192^2$
  grids.
- For $N\le16$ no change is needed. The changes are below $6\cdot10^{-4}$, as stated, and convergence is regular
  (first order). On $8192^2$ the two entries with the largest drift, $N=4$ and $N=8$ at $b=-0.6$, give $0.61099$ and
  $1.13496$, against the printed $0.610$ and $1.134$. That is within one unit in the third decimal, the usual tolerance
  for a rounded entry next to a stated grid change.

**R3 (required). $N=32$ row of the table in §9(d).** Location: `main.tex` l. 530, and the sentence added in l. 522.

Old (l. 530):
```latex
32 & -0.880 & -0.917 & 0.959 & 0.917 & -1.688 & -1.834 & 1.998 & 1.834
```
New:
```latex
32 & -0.88 & -0.917 & 0.96 & 0.917 & -1.69 & -1.834 & 2.00 & 1.834
```
Old (l. 522):
```latex
and by up to $3\cdot10^{-3}$ for $N=32$;
```
New:
```latex
and by up to $3\cdot10^{-3}$ for $N=32$, so for $N=32$ the table gives $D(b)$ to two decimals;
```
The first-order columns are exact values and keep three decimals. Nothing else in the paper uses these digits.

### 4. Build, metadata, author line, acknowledgment, code

- **Build.** A fresh build of `main.tex` in `/tmp`, with four pdflatex passes, exits 0 on every pass.
  - The log has no warnings, no undefined references and no over- or underfull boxes; `main.out` is unchanged on the
    last pass.
  - The output has 14 pages and 447820 bytes.
  - After normalizing the dates and /ID, it is byte-identical to the committed `main.pdf`.
- **Metadata.** The Author field is "Curated by Paata Ivanisvili", Creator and Producer are empty, and the title is
  unchanged.
- **Author line.** l. 44 reads "Curated by Paata Ivanisvili".
- **Acknowledgment.** The acknowledgment line (l. 535) is unchanged and is the only mention of software agents. The name
  and e-mail scan of `main.tex`, the PDF text and `code/` (including the new bibliography entries and
  `beltrami_fft_grid.py`) finds nothing else.
- **Code.** I reran `code/` from a copy in `/tmp`, at nice 10 with two threads, each command under `timeout 600`. Every
  script exits 0, and every output is identical to the stored one apart from runtime lines. The runtimes were longer
  than the reviser's because the machine was shared:
  - `residue_formula.py`: 5.5 s
  - `pv_quadrature.py`: 40.9 s
  - `exact_models.py`: 1.5 s
  - `beltrami_fft.py`: 69.5 s
  - `beltrami_fft_grid.py 4 8`: 288.8 s
  - `beltrami_fft_grid.py 16 32`: 260.2 s

### Verdict (revision 1)

**FAIL**, for one remaining problem with a minimal fix.

- **Problem.** The $N=32$ entries of $D(b)$ in the §9(d) table are printed to three decimals, but grid refinement
  (up to $8192^2$) shows that the third decimal is off by up to 3 units, and convergence is not monotone.
- **Fix.** R3 above: print these four entries to two decimals ($-0.88$, $0.96$, $-1.69$, $2.00$) and add the clause "so
  for $N=32$ the table gives $D(b)$ to two decimals".

Everything else in revision 1 is correct:
- my R1 and R2 are applied verbatim;
- the reworded "forced phase" passages and the new credit for the Beltrami reduction are right;
- the build, metadata, author line, acknowledgment and code reruns are clean.

With R3 applied, the paper passes.

## Confirmation round (revision 2)

**Checked.** Revision 2, commit `95558b34`:
- `main.tex` md5 `836602fc78c3e1695147a091c2b596ce` and `main.pdf` md5 `1090230ae9642ebdea81ae84c86503bf`, in the
  working tree and at the commit; both match the stated values.
- This report, before this section, has md5 `d5d5e2d89c722679b565aba2c9517e14`, as recorded in `REVISIONS.md`.

I read the "Revision 2" section of `REVISIONS.md` and the diffs `cf5e1ae3..95558b34` of `main.tex` and `code/` (text
files only; I did not diff the PDF).

### 1. The fix R3

R3 is applied verbatim. A mechanical check against the "New" blocks of R3 in this report finds:
- l. 530 is exactly `32 & -0.88 & -0.917 & 0.96 & 0.917 & -1.69 & -1.834 & 2.00 & 1.834`;
- l. 522 gains exactly ", so for $N=32$ the table gives $D(b)$ to two decimals", with nothing removed;
- each new text occurs exactly once, and neither old text remains.

The PDF text shows the row as "32 −0.88 −0.917 0.96 0.917 −1.69 −1.834 2.00 1.834", and the sentence ends as
intended.

The new entries agree with my $8192^2$ runs (`code_audit2/fft_n32_grid_output.txt`, unchanged in the commit):
$-0.87694$, $0.96073$, $-1.68769$ and $2.00006$ round to $-0.88$, $0.96$, $-1.69$ and $2.00$. They also agree with
the $2048^2$ and $4096^2$ values of `code/beltrami_fft_grid_output.txt` and with the $6144^2$ values quoted in
`REVISIONS.md`.

### 2. Nothing else changed

- **`main.tex`.** Only ll. 522 and 530 differ from revision 1 (604 lines in both).
- **`code/`.** Only two files change.
  - `beltrami_fft_grid.py`: two docstring lines, the line `dec = 3 if N <= 16 else 2`, and the rounding field of
    the print statement.
  - `beltrami_fft_grid_output.txt`: the rounding column of the four $N=32$ lines (now "2 decimals -0.88 / -0.88"
    and so on, matching the table) and the two runtime lines.

  Every five-decimal value, maximum and iteration count is unchanged, and no file is added or removed in `code/`. The
  new docstring is accurate.
- **Other files.** The other files in the range are the rebuilt `main.pdf`, `REVISIONS.md`, `STATUS.md`, the two audit
  reports and my scratch files.

### 3. Build, metadata, code

- **Build.** A fresh build in `/tmp` with four pdflatex passes exits 0 every time.
  - The log is clean: the only "warning" and "rerun" matches are package names and the unchanged-`main.out` message,
    and there are no undefined references and no over- or underfull boxes.
  - The output has 14 pages and 447900 bytes.
  - It is byte-identical to the committed `main.pdf` after normalizing the dates and /ID.
- **Metadata.** The Author field is "Curated by Paata Ivanisvili", Creator and Producer are empty, and the title is
  unchanged.
- **Author line, acknowledgment, name scan.** l. 44 is "Curated by Paata Ivanisvili", and the acknowledgment (l. 535) is
  unchanged. The name and e-mail scan of `main.tex`, the PDF text and `code/` finds only the acknowledgment line.
- **Code.** I reran from a copy in `/tmp`, at nice 10 with two threads, each command under `timeout 600`. All exit 0,
  and every output is identical to the committed one apart from runtime lines:
  - `residue_formula.py`: 5.5 s
  - `pv_quadrature.py`: 40.9 s
  - `exact_models.py`: 1.5 s
  - `beltrami_fft.py`: 80.5 s
  - `beltrami_fft_grid.py 4 8`: 182.6 s
  - `beltrami_fft_grid.py 16 32`: 199.8 s

### Verdict (revision 2)

**PASS**. R3 is applied exactly, the new entries agree with the $8192^2$ runs, nothing else changed, and the build,
metadata and code reruns are clean. No problem remains.
