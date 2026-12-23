Curated by Paata Ivanisvili

# Paper audit 1: `paper/bounded-onb-all-frequencies`

- Paper: "Bounded orthonormal bases for exponential sums with arbitrary frequencies", 16 pages.
- Audited file: `main.tex`, md5 bac6b093a9312d2828c2e441cb6aaf4f at the start (01:06 PT) and at the end (see the last line).
- 22 December 2026, Pacific time. First version of this report 01:34, final version 02:08.
- Files: `code_audit1/fixes.diff` (all corrections), `code_audit1/optional_1.diff` and `code_audit1/optional_2.diff` (stronger statements with complete proofs; they need a second check, Section 7).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1 (credit and literature), MINOR 7.

Every numbered statement is correct as printed, and every proof is complete and correct. I found no missing hypothesis and no wrong constant or quantifier. The question of the source is quoted exactly and answered in the form in which it is asked. The one major point is that the literature on uniformly bounded orthonormal bases of function spaces (Rudin's problem, Bourgain, Shiffman, Marzo and Ortega-Cerdà, and three preprints of the last months) is not mentioned, although Theorem 3 is a general theorem about such bases.

## 2. Statement by statement

All steps were derived again by hand. The second column gives the state before this audit according to STATUS.md.

| Statement | Before | Result |
|---|---|---|
| Theorem 1 (Section 6) | twice | correct, complete |
| Theorem 2 (Sections 3, 4) | twice | correct, complete |
| Theorem 3(a) | twice | correct, complete |
| Theorem 3(b) with the exponent 1/2, Proposition 2.6 | once | **complete and correct** |
| Form (1.6) of Theorem 3 | – | correct; holds for every $B>0$ |
| Theorem 4(a) | twice | correct, complete |
| Theorem 4(b) with the exponent 1/2 | once | **complete and correct** |
| Corollary 5 | twice | correct, complete |
| Lemmas 2.1, 2.2 | twice | correct: $2\sqrt2A+(\sqrt2+1)2A<8A$ |
| Lemmas 2.3, 2.4, 2.5 | once | **complete and correct** |
| Remark 2.7 | short version new | **complete and correct** |
| Remark 2.8 | new | **complete and correct** |
| Propositions 3.1, 3.2 | twice | correct, complete |
| Remark 4.1 | proof new | **complete and correct** |
| Remark 4.2 | once | **complete and correct** |
| Lemmas 5.1, 5.2 | combination new | **complete and correct** |

What was checked in the items that had only one check:

- *Lemma 2.3.* (a) comparison of tails for an even log-concave factor. (b) $-\log(1-p)\le\frac{28}{27}p$ for $p\le\frac1{28}$; $\int e^{-3|v|^2/2}d\gamma=2^{-n}$; $\frac38+\frac1{20}-\log2<-\frac14$; $1-\frac12\log2>\frac12$. (c) $\theta'$ is Lipschitz, $\theta=\theta'=0$ outside, so both integrations by parts are legitimate and $\partial^2\rho=0$ almost everywhere outside $\Omega$; $\psi''\theta=6(1-r^4)$; the factor in (2.6) is at most $1+\frac29\cdot\frac16=1+\frac1{27}$.
- *Lemma 2.4.* $2e^{-5}<0.0135$ and $\frac12-(3\cdot0.0135)^{1/2}>\frac14$. The passage from $\mathbb R$ to $\mathbb C$ (factors $\kappa$, $\kappa^2$) is correct.
- *Lemma 2.5.* $\#Y_0\le2Bk/\tau$; $48p/k_j<1/32$; $pm/(32k)\ge p/96$; $-\frac1{96}+3072/C_0=-\frac1{192}$. The union over $y$ costs only $\#Y_0$, because $\Phi_m^{1/p}$ dominates the maximum.
- *Proposition 2.6.* $N2^{-i}\le k_i<N2^{-i}+1$; $2^\sigma\le N$; $q^\sigma\le(k_\sigma/N)^\alpha$ with $\alpha=1/(192\log2)$; both cases $N\le2B$ and $N>2B$.
- *Theorem 4(b).* $|a_\psi|\le1$ from the third inequality of Lemma 5.2 with $n=N$, Bessel constant $T/N\ge1$ from the first one, $\log(T/N)=\log^+(\operatorname{diam}\Xi/N)$.
- *Remark 4.1.* $x-2=\frac32(\cos\vartheta-1)$, $|x-2|\le\frac34\vartheta^2$, $F_n\ge4n^2/\pi^2$ for $\vartheta<1/n$, $F_n\le(\pi/\vartheta)^2$. With $\varepsilon=1$ the two points are separated as soon as $K>20$.
- *Remark 4.2.* Existence of $h$, the zeros of $F$, Taylor and Bernstein ($m^m/(2e)^mm!\le2^{-m}$), disjointness of the intervals $|t-2^j|\le m_j/(4e)$, $m_j^2/4^j\ge c/K^2$, mean over $\{|z|<2\}$.
- *Lemma 5.1.* $\phi_\eta$ is bounded because $|1-i\eta z|\ge(1+\eta^2|z|^2)^{1/2}$ in the closed half-plane. The Poisson bound costs $Cnt\le CTt$, and no factor that depends on $n$ remains. *Lemma 5.2.* $(k+1)4^{-k}\le1$, at most $4$ discs over a point, $2C_3T\rho=1$, the range of $x$ in the discs lies in $[-\frac14,\frac54]$.

Points that STATUS.md recommends for a first check: Proposition 3.1, Steps 4–6 (the key estimate $Q(r)\le a$, the density bound, $\int\eta\le N$) are correct, and so is the example after the proposition ($\int\eta\,dt=N$ holds there exactly). The bound for $\sum_j|m_j|^2$ uses only that the sets $A_j$ are disjoint and have equal length. In Section 6 absorption is applied to the whole space, as it must be.

## 3. MAJOR issue

**M1. The literature on uniformly bounded orthonormal bases of function spaces is missing.** Section 1.4 discusses the problem of Olevskii, but not the question that is closest to Theorem 3 in form and purpose: which finite-dimensional spaces of functions have orthonormal bases that are bounded independently of the dimension? For homogeneous polynomials on complex spheres this is Rudin's problem: J. Bourgain (1985, two variables; 2016, three variables), and for all dimensions two preprints of October 2026 (arXiv:2610.14160, 2610.29946). For sections of powers of positive line bundles B. Shiffman (Contemp. Math. 644, 2015) has a positive fraction of the dimension and a conjecture; J. Marzo and J. Ortega-Cerdà (Bull. Lond. Math. Soc. 47, 2015) have the fraction $1-\varepsilon$, also for polynomials on real spheres; for the latter F. Dai and J. Ran (arXiv:2612.12442, 8 December 2026) have full bases. Also Ovsepian and Pełczyński are cited only for the Haar matrices, not for their characterization of the infinite-dimensional subspaces of $L^2(\mu)$ with a uniformly bounded orthonormal basis. None of these papers contains Theorem 3 or a general theorem of its type, so the claim of novelty stands.

*Fix:* one new paragraph in Section 1.4, after the sentence that ends with "is of the order $(\log(N+1)/N)^{1/2}$; see \cite{KS2}.", and the entries Bo1, Bo2, DR, GFR, MOC, Sh, WZZ in the bibliography. In the same place one sentence and one entry (MOv) for a question that was asked publicly in 2014 and has no answer there: MathOverflow question 156854, orthonormal bases with small $\ell_\infty$ norms for a subspace of $\mathbb R^n$. Theorem 3(b) answers it (Section 7, optional 2).

## 4. MINOR issues

1. **The older paper is described too generously.** Old: "for well separated frequencies, and for polynomial clusters that are far from each other or of which all but one have bounded size." New: "for well separated frequencies, for polynomial clusters that are far from each other, and for two polynomial clusters one of which has bounded size." (Theorems C and H there; nothing is proved for three or more clusters at small distance.)
2. **Atomization needs a credit.** The replacement of a Riesz measure by point masses in the centres of mass (Proposition 3.2) is a standard method. New sentence before "The $\bar\partial$-method for the construction …": "The replacement of a Riesz measure by point masses in Section 3 is a standard method for the approximation of subharmonic functions by logarithms of moduli of entire functions; see [Yu] and [LM]." (Yulmukhametov, Anal. Math. 11 (1985); Lyubarskii and Malinnikova, J. Anal. Math. 83 (2001).)
3. **There is only one arXiv version of the source.** Old: "In the first arXiv version (arXiv:0912.3010v1, p. 2) the wording is". New: "In the arXiv version (arXiv:0912.3010v1, p. 2) the wording is".
4. **Numbering in Ball–Prodromou.** "Theorem 3" is the number in the authors' preprint; in the journal the numbers are different (arXiv:2608.12280 quotes Theorem 4 of the preprint as Theorem 1.4). Old: "(a) follows from \cite[Theorem~3]{BP} with the constant $1$:". New: "(a) follows from a theorem of Ball and Prodromou \cite{BP} with the constant $1$:".
5. **Scope of the convention on constants.** It is stated for Section 2 only, but used everywhere. Old: "The letters $c$, $C$ and $C_0,C_1,\dots$ denote …". New: "Here and in all later sections the letters $c$, $C$ and $C_0,C_1,\dots$ denote …".
6. **(S3)** is Jensen's formula and should be called so; this makes the reference to the book easier to use.
7. **Two meanings of $m_j$ in Section 4.** In Section 4.2 the $m_j$ are the multipliers, in Remark 4.2 they are multiplicities. In the remark they are now $n_j$ (five places).

The exact old and new texts are the hunks of `fixes.diff`; every old text occurs exactly once in `main.tex`. The diff applies with `patch -p1` in the paper folder; the result compiles in three runs without warnings, undefined references or overfull lines (17 pages). No number of a theorem, lemma or equation changes, only numbers in the bibliography.

*Cosmetic, no change proposed:* $\Theta$ (Sections 2.2, 3.2), $\Psi$ (Sections 3, 5) and $T$ (Sections 2.2, 5) have two meanings each, in different sections.

## 5. Consistency with `paper/bounded-onb-exponentials` (version 3.1)

- Its references to this paper are Theorems 1, 3, 4 and Corollary 5; all statements are quoted correctly, and the fixes do not change the numbers.
- Its comment (d) (state of the question) and Section 1.5 here agree: positive answer for a general inner product, open for a weight, positive for $\mathbf 1_{3I}$ in the cases of Theorem 4.
- Both quote the source in the same way. The title in the bibliography is right.
- The only mismatch is MINOR 1.

## 6. Literature: what was opened and searched

- *Source:* the published version (Math. Res. Lett. 17 (2010), p. 530) and arXiv v1 (p. 2): both quotations are exact, including $C_\epsilon N^{1-\epsilon}|I|^{-1}$. Of the 41 papers that cite the source, none treats bounded bases by title; five of them were searched for the words "orthonormal bas…", without result.
- *Olevskii's problem:* arXiv:2608.12280; Kashin (2022); Kashin–Szarek (both papers); Pisier, Remark 3.7; Ball–Prodromou (authors' version). All statements in Section 1.4 about them are correct. The order $(\log(N+1)/N)^{1/2}$ for $N$ unit vectors is in Kashin–Szarek, with a net as extremal example.
- *Clusters:* arXiv:2608.06385, Theorem 5.2 and Claim 5.4: correct; the sum of the diameters there is $\widetilde O(k^{2.75})$.
- *Bounded bases:* arXiv:1404.1508, 1405.5417, 1506.05694, 2610.14160, 2610.29946, 2611.41316, 2612.12442, 2611.10402. arXiv:2611.41316, Lemmas 7.1 and 7.2, has the same two steps "average, then Haar matrices", with a random basis and a logarithm in the first step. No general theorem of the type of Theorem 3 was found, also not in the lists of papers that cite these.
- *Bibliography:* data confirmed in the public databases for all journal articles that are listed there; Gardner, Section 9, and Nazarov, Section 1.1, contain what is used.
- *Searches:* 18 queries in the arXiv listing (until 21 December 2026), 7 web searches, 5 citation lists.

*House style:* author line, pdfauthor, Acknowledgments subsection and its sentence are exactly as required; no other names, no e-mail addresses, no internal jargon; abstract and introduction claim nothing beyond the theorems; "as far as we know" stands with the claim of novelty; existence without construction is said in the abstract and in Section 1.5.

## 7. Optional additions (separate diffs, need a second check)

Both diffs are made against `main.tex` with `fixes.diff` applied. They are independent of each other; all four combinations were compiled without warnings (18, 18 and 20 pages). The numbers of Theorems 1–4 and Corollary 5 do not change.

**`optional_1.diff`: a stronger Theorem 4 for the unperturbed space $L^2(3I)$.**

- (a) $C(k+\log K)^{1/2}$ in place of $C(Kk)^{1/2}$. Proof: the same functionals with a common net for all merged groups, combined with all phases $\omega\in\{1,i,-1,-i\}^{k''}$. The Bessel constant is $C4^kK$, and Theorem 3(b) turns it into $k+\log K$. For $k=1$ this contains the bound in (b).
- (b) $C(1+\log^+\min\{\operatorname{diam}\Xi/N,N\})^{1/2}$. So **every** set of $N$ frequencies has a basis, orthonormal in $L^2(3I)$, with the bound $C(1+\log N)^{1/2}$ on $I$. This answers partly the question in Section 1.5, where the bound grows with $\operatorname{diam}\Xi/N$. Proof: a Nikolskii inequality up to the end points, $\sup_{3I}|f|\le Cn\|f\|_{L^2(3I)}$, from the trace of the derivative on $e^{\sigma y}H(\Lambda)$ in $L^2(-\infty,0)$ (Lemma 7.1); cross terms of two sets with a gap $g$ are at most $CN^2(g^{-1}+e^{-g/N^3})$ (Lemma 7.2); cut at all gaps of length at least $CN^6$, use the known bound for each part, and orthonormalize symmetrically. Numerical checks (evidence only; `check_endpoint.py`, `check_crossterms.py`): the trace identity holds to 15 digits, the kernel at the end point is at most $n^2/3$ on $[-1,2]$, and the norm of the cross terms is between $0.01$ and $0.5$ times $n^2/g$.
- If it is used, comment (d) of the older paper can be sharpened; it stays correct as it is.

**`optional_2.diff`: consequences of Theorem 3 (Section 2).**

- Remark 2.7: the bound in (b) is best possible for all $B\ge1$ and all $N\ge1+\log B$ (orthogonal sums of nets), not only for $N\approx\log B$.
- New remark on subspaces $W\subset\mathbb F^n$ with $\gamma=\max_k|P_We_k|^2$: an orthonormal basis with $|w_j(k)|^2\le C\gamma(1+\log(1/\gamma))/N$. The question 156854 asks for $\sum_j\max_k|w_j(k)|^2\le\gamma(\log N)^{C}$; the answer is no in general, with a proof.
- New Section 2.6: if $\sum_{y\in Y}|f(y)|^2\le A_1N\|f\|^2$ and $\sup|f|\le A_2\max_Y|f|$ on an $N$-dimensional space $V$, then $V$ has an orthonormal basis bounded by $CA_1^{1/2}A_2$. Consequence, with a complete proof: for a line bundle $L$ over a compact complex manifold with $\dim H^0(M,L^k)\ge c_Lk^m$ (in particular for positive $L$) the spaces $H^0(M,L^k)$ have orthonormal bases bounded uniformly in $k$. **This is the conjecture of Shiffman** (arXiv:1404.1508, Section 1); I found no earlier proof. Before it is claimed, a separate literature check is advisable. It may deserve a paper of its own.

**A lead, not proved.** For the weighted question of Section 1.5: for $w=\mathbf 1_{[a,b]}$ the reproducing kernel $K$ of $H(\Xi)$ satisfies $(\partial_x+\partial_y)K(x,y)=K(x,b)\overline{K(y,b)}-K(x,a)\overline{K(y,a)}$, and $\int_{I_1}(|K(x,a)|^2+|K(x,b)|^2)dx$ is the derivative of the bounded monotone function $\int_{I_1}K(x,x)dx$ of the end points. So one can choose $a$, $b$ near the end points of $3I$ such that this integral is at most $CN$, and then the component of $K$ that belongs to two different groups $i$, $j$ at a distance $D_{ij}$, large compared with their diameters, has a Hilbert–Schmidt norm on $I_1\times I_1$ of at most about $\alpha_i\alpha_j/D_{ij}$ with $\sum_i\alpha_i^2\le CN$. This suggests that different groups interact on $I$ only weakly, through functions that are concentrated near the end points, and that a loss that grows with $N$ may be avoidable.

## 8. End

md5 of `main.tex` at the end: bac6b093a9312d2828c2e441cb6aaf4f (unchanged). md5 of the diffs: `fixes.diff` 43218f0b2a3f2f76df27b056f1eed6de, `optional_1.diff` 48906ee1216c91c624636e692f9da24b, `optional_2.diff` 0114d38c6d11c3380996f06b926ca074.

## Cross-check of the optional diffs of audit 2 (02:13–02:30 PT)

Read: `AUDIT_paper_2.md` (md5 bcb51be2b8250cbb0ae4a09e248b0e67), `code_audit2/optional_A.diff` (f4d30b95f61272583ab715fcdbee0f46), `optional_B.diff` (5eacaea8796902dcbc50e670771054b7), `optional_C.diff` (c292360bae4b9f0f1a184f3375e06bfd). All steps were derived again. The three diffs were compiled on the audited text in all combinations that matter (A, B, C, AB, AC, BC, ABC, CBA): no warnings, 17–19 pages. `checks.py` run again: output identical.

| Diff | Verdict | Belongs in the paper? |
|---|---|---|
| A: Theorem 4 with $C(k+\log K)^{1/2}$ and $C(1+\log^+\min\{N,\operatorname{diam}\Xi/N\})^{1/2}$ | **VALID WITH FIXES** (one missing credit) | **No.** Theorem U (`targets/flat-orthonormal-bases/blind_reconstruction_C.md`, Section 1) contains it with an absolute constant. The same holds for my `optional_1.diff`. |
| B: flat bases of $H^0(M,L^k)$, the conjecture of Shiffman | **VALID** | **Yes**, wherever Theorem 3 is: in this paper as last section, or better together with Theorem 3 in a paper of its own (see below) |
| C: the order in Theorem 3(b) is best possible for all $N\ge\log_5B$ | **VALID** | **Yes**, in Remark 2.7 |

A, B and C agree with my `optional_1.diff` and `optional_2.diff`, which were written independently. So each of the three results has now two derivations; for the two lemmas behind A(b) the proofs are different.

### A(a)

The shifts $c_l$ exist because $\operatorname{diam}\Lambda_l\le(K+40)N\le T=(K+41)N$. The union $\Lambda$ of the shifted sets, with sums of multiplicities, has $N\le T$ points, so $H(\Lambda_l-c_l)\subset H(\Lambda)$ and $\max(\#\Lambda,\ell)=T$ in Lemma 5.2. The added sentence in Lemma 5.2 is right: Lemma 5.1 is used with $T$, and only the last step, (5.2) with $\delta=\frac18$, sees the number of frequencies, which is $\#\Lambda'$ for $f\in H(\Lambda')$. Norms: $\sum_l(C_4n_l)^{1/2}\|v_{(l)}\|\le(C_4N)^{1/2}(\sum_l\|v_{(l)}\|^2)^{1/2}$, then (7.2). Bessel constant: orthogonality of the characters $\omega_l$ gives $4^{k''}C_4T\sum_l\|v_{(l)}\|^2_{L^2(I_1)}\le C4^kKN\|v\|^2$, that is, $B=C4^kK\ge1$ after division by $C_6N$. Theorem 3(b): $|\psi((u_j)_\omega)|\le C(1+\log B)^{1/2}\le C(k+\log K)^{1/2}$, because $k\ge1$. End: for every complex number one of the four rotations has an argument in $[-\frac\pi4,\frac\pi4]$; so $\sum_l|g_l(x)|\le\sqrt2|v_\omega(x)|\le4\sqrt2\max_\psi|\psi(v_\omega)|$. Correct. This proof is shorter than mine, because Lemma 5.2 is applied to $v_\omega$ as a whole.

### A(b)

- *Lemma 5.3, half-line.* The functions $f(x-t)e^{-\alpha t}$ are combinations of $t^re^{-\mu t}$, $\mu=\alpha+i\lambda$; the $\hat e_k$ lie in the image; the sign in $\hat e_k\overline{\hat e_j}=-2\alpha(s+\mu_k)^{-1}(s+\mu_j)^{-1}\prod_{j<i<k}(\cdot)$ is right, since $\overline{s+\mu_j}=-(s-\bar\mu_j)$ for $\operatorname{Re}s=0$; $s\hat e_k(s)\to(2\alpha)^{1/2}$. So $|g(0)|^2\le2n\alpha\|g\|^2$. My own proof is the trace identity $\sum_j|g_j(0)|^2=2\operatorname{Re}\operatorname{tr}\frac d{dy}=2n\alpha$; it needs four lines.
- *Lemma 5.3, interval.* $[x-1,x]\subset J_*$ for $x\ge\frac12$; the part outside $3I$ has length at most $c_1n^{-2}$ and contributes $2C_5c_1S=\frac S4$; for $t\ge1$, $(Ct)^{2n-2}\le e^{C_5nt}$ if $C_5\ge2(1+\log C)$, and this part contributes $2ne^{-C_5n}S\le\frac S4$ if $e^{-C_5}\le\frac18$. Correct.
- *Lemma 7.1.* No group has a diameter larger than $10N/\varepsilon$, so the two sets are unions of groups. $\Phi=M_p-M_0$ is bounded on $\mathbb R$, $\kappa*f=f$, and $\kappa^**g=0$, because $\overline{\Phi(\bar z)}$ has zeros of order $m(\xi)$ at the real points $\xi\in\Xi''$. Fubini: $\kappa\in L^1$ with compact support. $G$ vanishes outside the $\varepsilon$-neighbourhoods of $-1$ and $2$, and $\varepsilon\le1$. Both factors are at most $C\varepsilon^{1/2}N$ by Lemma 5.3; for $f$ one needs $\varepsilon\le c_1N^{-2}\le c_1(\#\Xi')^{-2}$. Correct. (My proof: shift of the path of integration by $N^{-3}$.)
- *End.* Parts have diameters at most $10N^6/c_2$; $|E_{ij}|\le Cc_2N^{-2}$ with $C$ independent of $c_2$; the entries of $E^q$ are at most $2^{-q}N^{-q-1}$; $E$ is Hermitian, so $A(\mathrm{Id}+E)A^*=\mathrm{Id}$. Correct.
- **Fix (credit; it concerns my `optional_1.diff` as well).** For $x\in3I$ Lemma 5.3 is known: G. Kós, *Two Turán type inequalities*, Acta Math. Hungar. 119 (2008), no. 3, 219–226 ($|f(0)|\le2n\|f\|_{L^2(0,1)}$ if all exponents have real parts $\ge0$), and T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), no. 3, 433–464, arXiv:1602.02315 (constant $\pi n/2$ on the whole interval; the half-line inequality is Lemma 12.4 of the arXiv version, from the theory of Müntz–Legendre polynomials). A bound slightly outside the interval is in arXiv:2607.10501. With the theorem of Kós the proof has two lines: apply it on $J_*$ and absorb the part of $J_*$ outside $3I$. Then "Half-lines" and (5.3) can be omitted.

**Why A is not needed.** Theorem U: for every finite multiset $\Xi$ the space $H(\Xi)$ has a basis that is orthonormal in $L^2(3I)$ and bounded on $I$ by an absolute constant. I read Sections 1.0–1.4 of `blind_reconstruction_C.md` line by line and derived them again (Lemma 1.1 from the Carleson–Hunt theorem; the identity $\int(x-a)|K(x,a)|^2+\int(b-x)|K(x,b)|^2=N$; $D-D^*=-i(Q_b-Q_a)$; $\lambda_j'=m_j$; at most two eigenvalues cross a level; (1.2)–(1.6)). I found no error. It also settles the "lead" at the end of Section 7 above.

### B

*Proposition 8.1.* (1.6) holds for every $B>0$, since $|a_y|\le B^{1/2}$ follows from (1.5). With $BN$ in place of $B$ it gives $|\psi(u_j)|\le CB^{1/2}$. Correct.

*Theorem 6.* Frame: multiplication by $\exp(\frac12\varphi'(0)+\sum_i\partial_i\varphi'(0)z_i)$ subtracts the real Taylor polynomial of degree one from $\varphi'$, so $\varphi=O(|z|^2)$, $\nabla\varphi=O(|z|)$, uniformly by compactness. For $|z|<k^{-1/2}$ the function $k\varphi$ is bounded and $|\nabla(k\varphi)|\le Ck^{1/2}$. (8.1) is the sub-mean value property of $|f|^2$ in a ball of volume $c\,\delta^{2m}k^{-m}$. (8.2) is Cauchy's estimate for $f$ together with the bound for $\nabla(k\varphi)$. Net: for small $\delta$ the net point next to the maximum lies in the chart, and $|s(y)|\ge\frac12\|s\|_\infty$; the balls of radius $\frac12\delta k^{-1/2}$ are disjoint and contain the sets $\{|z_y|<c\delta k^{-1/2}\}$, so $\sum_Y|s(y)|^2\le Ck^m\|s\|^2$. Dimension $\ge ck^m$ for $k\ge k_0$. The finitely many other $k$ do no harm. Correct; the constants depend only on $M,\omega,L,h$. As audit 2 says, only the lower bound for the dimension uses that $L$ is positive; the Kähler property is not used at all.

*Statement of Shiffman* (arXiv:1404.1508, Section 1): "we conjecture that there exists a uniformly bounded sequence of orthonormal bases for the spaces $H^0(M,L^k)$, $k\in\mathbb Z^+$", for $(L,h)$ positive over a compact Kähler manifold. Theorem 6 is exactly this. *Novelty:* new searches (arXiv listing, web) and the four papers of 2026 on bounded bases, which cite Shiffman but do not mention other manifolds: no proof found. One search service reports the conjecture as solved in 2026; its sources treat only Rudin's problem, that is, projective space.

*Technical:* the first hunk of B does not apply to revision 1 of the paper (the paragraph in Section 1.4 is different there); its one new sentence can be inserted by hand after "but it gives only the existence of the basis."

### C

$q=\lfloor N'/N\rfloor\ge N'/(2N)$, so $qN\ge N'/2$; there are $N'q$ pairs $(i,j)$, hence a pair with $|P_{\mathcal H_i}v_j|^2\ge1/(2q)\ge N/(2N')$; the net gives the factor $\frac78$; $N\ge c(1+\log B)$. The Bessel inequality holds with the same $B$, because the copies are orthogonal. Correct. For $\mathbb F=\mathbb C$ the same real family works with $\frac78\cdot2^{-1/2}$. My version in `optional_2.diff` also says what happens for $B<5$ and for small $N$; either text can be used.

### The required fixes of audit 2 and revision 1

F1–F9 are correct. F1 is a true gap in one sentence, which I had overlooked: the first column and the column $(0,0)$ of the Haar matrix have the same support. F4, F7, F8, F9 are improvements that my list does not have. Revision 1 (`main.tex` 549b102c60c9370409dd01cd7f608efa) was compared word by word with the audited text: it contains exactly the changes listed in STATUS.md, no statement or proof is touched otherwise, and it compiles without warnings (17 pages). **Revision 1 is confirmed.**

### Recommendation for the structure

Theorem U answers the question of the source in its strongest form, with a proof of three pages that uses neither Theorem 2 nor Theorem 3. I suggest two papers. (1) Exponential sums: Theorem U as main theorem, its corollaries (Theorems 1 and 4 and Corollary 5 with the inner product of $L^2(3I)$), and Theorem 2 as a separate result on groups of frequencies. (2) Flat orthonormal bases: Theorem 3, Remarks 2.7 (with C) and 2.8, and B. The second paper has other readers, and the conjecture of Shiffman should be visible in its title or abstract. If everything stays in one paper, Theorem U must come first, and B becomes the last section, with one sentence in the abstract.

## Audit of revision 2 (Theorem U as main theorem), 02:33–03:05 PT

- Audited file: `main.tex`, md5 e8ea304fa45f861cb6cee5b5e5b67633, 20 pages. It compiles in three runs without warnings; no missing label or citation, no uncited item.
- Read line by line: abstract, Sections 1.1–1.6, all of Section 2, the proof of Corollary 4, Remark 5.5, Section 5.5, the new items of the bibliography. The parts that STATUS.md calls unchanged were compared with revision 1 word by word by a program: they are unchanged, except for the new name $C_3$ of a constant and $n$ for $D$, as stated there.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.** Theorem 1 and Corollary 2 are correct, their proof is complete, and they answer the question of the source in the strongest form that it mentions (an orthonormal basis of the Hilbert space itself).

### Statement by statement

| Statement | Result |
|---|---|
| Theorem 1, Corollary 2 | **proof complete and correct** |
| Lemma 2.3 (Carleson–Hunt for integrals) | correct |
| Lemma 2.4 (identity) | correct |
| Lemma 2.5 (at most two eigenvalues pass a level) | correct |
| Lemmas 2.6, 2.7 | correct; new combination, see below |
| Remark 2.8 | correct, (a) and (b) |
| Proposition 2.9 | **proof complete and correct** |
| Proposition 2.10 | **proof complete and correct** |
| Corollary 4 | **proof complete and correct** |
| Remark 5.5, second paragraph, also for complex scalars | correct |
| Propositions 5.7, 5.8 | correct; one hypothesis on the coordinates has to be written down (R6) |

### Derivations

- *Lemma 2.3.* For $m/M\le x\le(m+1)/M$ the integral of $f_M$ is $\sum_{k<m}c_ke^{ik\theta}\int_0^{1/M}e^{-i\lambda t}dt$ plus a rest of modulus at most $\sup|f|/M$, $\theta=-\lambda/M$. $g$ has only the frequencies $M,\dots,2M-1$, so $S_{M+m-1}g=e^{iM\theta}P_m$. $d\lambda=M\,d\theta$. Both sides scale with the length of $S$. Fatou's lemma is applied to $\mathbf 1_{|\lambda|\le\pi M}\sup_x|\int_0^xf_M|^2$, which converges for every $\lambda$.
- *Lemma 2.4.* Exchange of the indices, $[e_j\bar e_k]_a^b$, $|K(x,p)|^2$; integration by parts with $x-c$; $\frac\ell2\pm(x-c)$. Correct.
- *Section 2.4.* $D^*=D+i(Q_b-Q_a)$; (2.4); $\lambda_j'=m_j$. *Lemma 2.5:* $n=n_0-n_1$ because $\lambda_j(0)\le\lambda_j(1)$; $\lambda_i(A_1)\le\lambda_{i+2}(A_0)$ for a non-negative perturbation of rank at most $2$.
- *Lemma 2.6 (point 3 of the list).* If $\ell_{i+1}<x-a\le\ell_i$, then $x\in S_i=[a+\ell_{i+1},b]$. The integral $\alpha_\lambda(x)$ ends at $b$, the right end point of every $S_i$, so the last sentence of Lemma 2.3 applies with $\tau=b$. The supremum over $i$ is bounded by the sum. $t\in S_i$ means $\ell_i\le2(t-a)$, and these $\ell_i$ have the sum at most $4(t-a)$. With Lemma 2.4 the two halves give $4C_0N$ together. Correct.
- *Lemma 2.7 (point 4).* From $-iv'+pk_a+qk_b=\lambda v$: $(e^{-i\lambda x}v)'=-ie^{-i\lambda x}(pk_a+qk_b)$, $\alpha_\lambda'=-e^{-i\lambda x}k_a$, $\beta_\lambda'=e^{-i\lambda x}k_b$, so $c'=0$. $|p|^2,|q|^2\le\frac54|v|^2$ at the end points. Mean over the middle half: $\frac6\ell+\frac{15}\ell mF$. End: $3(3+\frac{15}2+\frac54)$, that is $9+26.25\,mF\le9+27\,mF$. The function $F$ depends only on $k_a$, $k_b$, not on $s$ and $j$; this is what Lemma 2.5 needs. Correct.
- *Section 2.6 (end of the proof).* $9N+27\cdot2\cdot4C_0N=(9+216C_0)N$; absorption for $d^{1/2}f$ on $J$; for $2M_0$ Chebyshev's inequality. Correct.
- *Remark 2.8.* (a) $|u|^2=2\kappa e^{-2\kappa(b-x)}/(1-e^{-2\kappa\ell})$. (b) $K(a,a)=N^2/\ell$.
- *Proposition 2.9.* $w'=-2\kappa\operatorname{sgn}(x)w$, no boundary terms, $D^*=D+2i\kappa T$, $v'=i\lambda v+\kappa Tv$; $2\kappa^2\cdot\kappa^{-1}\int_L|Tv|^2$; $w(x)\le e^2w(t)$. The constant $2e$ is right.
- *Proposition 2.10.* Nested intervals: the period is $2\pi/\xi_k$, the good part $\pi/(2\xi_k)$, so $4\pi/\xi_k$ is enough. $(\mathrm{Id}+P)^{-1}=\mathrm{Id}-\frac12P=\frac34\mathrm{Id}-\frac14S$. $(N-1)/(8N^{1/2})\ge N^{1/2}/16$ for $N\ge2$. Correct.
- *Corollary 4.* $d\ge\frac12$ on $I$ for $J_1=(-\frac12,\frac32)$; $\sum_j|c_j|^2=\sum_i\|v_i\|^2_{L^2(J_1)}$; (1.3) with $J=I$ and with $J=J_1$, $I^{1/4}\subset J_1$, $J_1^{1/4}\subset3I$; $\sum_i\operatorname{diam}\Xi_i\le40N$. Correct.
- *Numerical test* (`check_theorem1.py`, evidence only): one point of multiplicity up to 128, two clusters, random clusters. $D-D^*=-i(Q_b-Q_a)$ holds to rounding errors. In these examples, for $s=0,\frac12,1$, the mean of $\sup_Jd|v_j|^2$ is at most $0.49$ and the maximum over $j$ at most $0.72$. For progressions with multiplicities the maximum is unbounded, see R7.

### Proposition 5.8 and the conjecture of Shiffman

- *Source.* Published version (Contemp. Math. 644 (2015), 227–240), Section 1, and arXiv version, same words: "we conjecture that there exists a uniformly bounded sequence of orthonormal bases for the spaces $H^0(M,L^k)$, $k\in\mathbb Z^+$". Setting there: $(L,h)\to(M,\omega)$ a Hermitian holomorphic line bundle over a compact Kähler manifold with positive curvature $\Theta_h$, $\omega=\frac i2\Theta_h$; inner product from $h^k$ and $\frac1{m!}\omega^m$; sup norm with respect to $h^k$.
- *Match.* Proposition 5.8 with $dV=\frac1{m!}\omega^m$ is this statement. It is more general: any smooth positive $dV$ and $h$, no Kähler condition, positivity replaced by $\dim H^0(M,L^k)\ge c_Lk^m$. For positive $L$ this follows from the source's (1.1) for large $k$; small $k$ are harmless.
- *Priority.* The four preprints of October to December 2026 on bounded bases treat spheres only. The lists of papers that cite Shiffman (14) or Marzo and Ortega-Cerdà (12) contain, by title, nothing on the general case. arXiv listing until 21 December 2026 and web searches: nothing. The hedge "as far as we know" is right.

### MINOR issues (all in `code_audit1/fixes_rev2.diff`, made against revision 2, tested: 20 pages, no warnings)

- **R1** (after Lemma 2.4). "if $Z$ is a point with multiplicity $N$, then $\|k_a\|^2=N^2/\ell$" is true for *real* points only. Insert "real".
- **R2** (Section 1.5). "For one frequency with multiplicity $N$ one can take the normalized Legendre polynomials": the frequency must be real, and the polynomials must be multiplied by $e^{i\xi x}$.
- **R3** (Sections 1.5, 1.6). Theorems 7.1 and 7.2 of [Er] are the numbers of the arXiv version; in the author's file of the published version they are Theorems 2.6.1 and 2.6.2. Write "of the arXiv version" (two places).
- **R4** (after Proposition 2.9). "is not bounded by a multiple": the space is finite-dimensional; write "by an absolute multiple".
- **R5** (Section 1.2). The inner product in Proposition 2.10 lies between $\frac12\|\cdot\|^2_{L^2(I)}$ and $\|\cdot\|^2_{L^2(3I)}$; add "up to a factor $2$".
- **R6** (proof of Proposition 5.8, my own text). The first inequality in (5.10) uses that the density of $dV$ in the coordinates $z_p$ is bounded from below; this has to be in the list of properties of the coordinates.
- **R7** (end of Section 1.6). The paper asks whether *every* normalized eigenvector $v$ of $\frac12(D+D^*)$ satisfies $|v|\le Cd^{-1/2}$. **The answer is no, also for real frequencies**, see the optional diff below. The question must not be printed as open. Minimal fix (in `fixes_rev2.diff`): ask instead whether $\sum_j\sup_Jd|v_j|^2\le CN$ for $s=0$, that is, whether the average over the parameter is necessary. This I do not know; in all my numerical tests the mean stayed below $1.3$.

### Optional addition: `code_audit1/optional_rev2.diff` (after `fixes_rev2.diff`; needs a second check)

New Section 2.8 with **Proposition 2.11**: there are an absolute $m$ and $c>0$ such that for $\Xi=\{2\pi j:1\le j\le n\}$, each point with multiplicity $m$, $J=(0,m+\frac12)$, all large $n$ and *every* $s\in[0,1]$, the normalized eigenfunction of $A_s$ for the largest eigenvalue satisfies $|v(x)|\ge cn^{1/2}$ at a point with $d(x)\ge\frac12$. This is the largest order that (1.1) permits. So the Haar matrices in the proof of Theorem 1 cannot be omitted, for any $s$. The text of Section 1.6 changes accordingly; no number of an existing statement changes; 21 pages, no warnings.

*Idea.* (1) $i\mapsto f(x+i)$ is a polynomial of degree less than $m$, so $f(0)$ is a fixed combination of $f(1),\dots,f(m)$: a large value at the end point has an echo inside $J$. (2) The largest eigenvalue is at least $(2\pi+c)n$: the test function $T(x)e^{2\pi inx}u(x)$ sees the periodic weight $W(x)=\sum_{x+i\in J}T(x+i)^2$, which has a jump by the factor $\binom{2m}m$ at $0$; next to a large jump a function with negative frequencies can have increasing phase. (3) $\lambda-D$ is then bounded from below by $cn$, so $(\lambda-D)v=(s+\frac i2)v(L)k_b+(s-\frac i2)v(0)k_a$ and $\|k_a\|,\|k_b\|\le Cn^{1/2}$ force $|v(0)|+|v(L)|\ge cn^{1/2}$. Numerical check: `check_single_eigenfunction.py`.

### Remarks

Credits of Section 1.5: [AGKLS], Section 2, (2.1), is indeed called the Krein–Sobolev identity there; [SSZ], Theorem 1.2, gives the loss $c(\log n/\log\log n)^{1/2}$; [AK] contains the theorem on translation invariant spaces. The older paper (version 3.2) cites Corollary 2 and Theorem 5 correctly. House style is respected. No theorem number changes by the fixes.

md5: `main.tex` (revision 2) e8ea304fa45f861cb6cee5b5e5b67633, unchanged during this audit; `code_audit1/fixes_rev2.diff` d9e4f3a10f64a5fd7481d1dd405d9cab; `code_audit1/optional_rev2.diff` 19eb84ff5591cab2196511874fa211ef.
