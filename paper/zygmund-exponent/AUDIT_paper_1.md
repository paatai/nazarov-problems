# Paper audit 1 — `paper/zygmund-exponent/main.tex`

Audited version: `main.tex` md5 b7e697bcd409929077dddd796171a0be, `main.pdf` md5 72d04bd96a03673a2e813dc94bc64e89. Both match `STATUS.md`
and were re-checked at the end of the audit.

**Status: PASS WITH FIXES.** Every proof in the verified scope is complete and correct, with the stated constants: Theorem 3.1
(Lemmas 3.2–3.7), Theorem 4.1, Corollaries 4.3 and 4.5, Proposition 5.3, Theorem 5.8, Corollary 5.9, Propositions 6.2, 6.3 and 6.5
(for $S_p$), and Proposition 7.1. The items beyond the verified list are also proved, with two exceptions. Two side statements are
false as printed: the last sentence of Remark 4.6 and the extension clause of Proposition 6.5. The abstract and four later places
(§1.2(4), Remark 7.2, Problem 8.5, the §8 summary) state the Swiss-cheese result for a wider class of sets than Corollary 5.9 covers. One bibliography note says more than its source.
The summary of Theorem 3.1 in §1.2 drops the hypothesis $\tau\le1$. All fixes are local text changes; no proof needs to change.

## Required fixes

The replacement texts are LaTeX to be pasted into `main.tex`. Line numbers refer to the audited `main.tex`.

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | Remark 4.6 (`rem:span`), last sentence, l. 441 ("In terms of the extremal function: if $\log N(\mu)=\mu^{-o(1)}$, then … grows with exponent $1$.") | False without a lower bound on $N(\mu)$. If $N(\mu)\le N_0$ is bounded, then $\Lambda$ has at most $N_0+1$ elements, and [Na1, Theorem 1.4] with Chebyshev's inequality gives $\log C(E,\Lambda)\le2N_0\log\frac{28}\mu+\log\frac2\mu$ for every $E$. So the exponent is $0$, not $1$. The upper half of the claim (Corollary 4.5) is right. The lower half needs room for $S_p$ with $p\asymp1/\mu$. | Replace the sentence by: `In terms of the extremal function: if $N(\mu)\ge\mu^{-2}$ and $\log N(\mu)=\mu^{-o(1)}$, then $\sup\{C(E,\Lambda):\Lambda\in\cZ_R,\ \Lambda\subset[a,a+N(\mu)],\ \mu(E)\ge\mu\}$ grows with exponent $1$ (for the lower bound, the set $S_p$ in the proof of Proposition~\ref{prop:lower}(ii) lies in $[0,2p^2)$ with $2p^2\le\frac{8}{9\pi^2e^4\mu^2}<\mu^{-2}$). Some lower bound on $N(\mu)$ is needed: if $N(\mu)$ is bounded, then $\Lambda$ has boundedly many elements, and Theorem~1.4 of \cite{Na1} gives $\log C(E,\Lambda)=O(\log\frac1\mu)$.` |
| M2 | Proposition 6.5 (`prop:dimension`): last sentence of the statement (l. 644) and last sentence of the proof (l. 648) | The bound on $\dim V$ carries over to every $\Lambda\supset S_p+N$ through $e_NW$. The eigenvalue count does not. For $\Lambda=\{0,1,2,\dots\}\supset S_p$, $T_J$ is the Toeplitz operator on $H^2$ with the real nonconstant symbol $\chi_J$, and such an operator has no eigenvalues (Hartman–Wintner: $T_\varphi f=\lambda f$ forces $(\varphi-\lambda)\lvert f\rvert^2\in\overline{H^1_0}$; this function is real, hence $0$, and $f\ne0$ a.e., so $\varphi$ would be constant). The count does hold when $R(\Lambda)<\infty$, e.g. for $\Lambda_\infty$, because then $T_J-\mu I$ is Hilbert–Schmidt (proof of Lemma 2.1). | Statement: replace "The same holds for every $\Lambda\supset S_p+N$, $N\in\Z$; for instance …" by `The bound for $\dim V$ holds for every $\Lambda\supset S_p+N$, $N\in\Z$, and so does the eigenvalue count if moreover $R(\Lambda)<\infty$; for instance for $\Lambda_\infty$ and arcs of length $\frac1{12\pi ep_l}$.` Proof: replace "For $\Lambda\supset S_p+N$ use the subspace $e_NW\subset L^2_\Lambda$." by `For $\Lambda\supset S_p+N$ use the subspace $e_NW\subset L^2_\Lambda$. If moreover $R(\Lambda)<\infty$, then $T_J-\mu I$ is a Hilbert--Schmidt operator (proof of Lemma~\ref{lem:bad}), so the spectrum of $T_J$ in $[0,\mu)$ consists of eigenvalues of finite multiplicity, and the min--max principle applies there.` |

### Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | Abstract, l. 46, the sentence "We prove the power $1$, up to a logarithmic factor, for periodic multi-scale (``Swiss cheese'') sets … although the one-step bound gives nothing uniform for these sets." | (i) Corollary 5.9 needs holes of relative size $\rho\le\frac1{n+1}$, where $n=[8R/\mu]$, while Definition 5.1 allows any $\rho\in(0,1)$. (ii) "Nothing uniform" is proved (Proposition 5.3) only for $\rho=\frac1{n+1}$ and $L\ge2$. For small $\rho$ it is false: if $(n+1)L\rho\le\frac14$, a union bound gives $\mu(E_t)\ge\frac58\mu(I)$ for $t\le\mu(I)/(8n)$, so $\tau_E\ge\mu/(8n)$ uniformly in $Q$. This is hostile fix F6 ("'Uniform in $Q$' refers to this family only"), which was applied in §1.2(4) apart from the side conditions (S4), but not here. | `We prove the power $1$, up to a logarithmic factor, for a family of periodic multi-scale (``Swiss cheese'') sets with at most $n=[8R/\mu(E)]$ levels of holes of relative size at most $\frac1{n+1}$, uniformly in the ratio of consecutive scales; for holes of relative size exactly $\frac1{n+1}$ the one-step bound gives nothing uniform for these sets.` |
| S2 | §8, "Summary of the scope", l. 732: "and for periodic Swiss cheese with at most $n$ levels (uniformly in the ratio of scales);" | Same overstatement as S1 (i). | `and for the periodic Swiss-cheese sets of Corollary~\ref{cor:Z3}, with at most $n$ levels of holes of relative size at most $\frac1{n+1}$ (uniformly in the ratio of scales);` |
| S3 | Problem 8.5 (`prob:beta>1`), l. 729, "by Corollary~\ref{cor:Z3} it cannot be built from periodic Swiss cheese with at most $n$ levels."; Remark 7.2, l. 695, "… on periodic Swiss cheese." | Same overstatement as S1 (i). | Problem 8.5: `by Corollary~\ref{cor:Z3} it cannot consist of the periodic Swiss-cheese sets of that corollary (at most $n$ levels, holes of relative size at most $\frac1{n+1}$).` Remark 7.2: `Corollary~\ref{cor:Z3} verifies the conclusion of (ML1), $C(E,\Lambda)\le e^{w_{A'}(\mu)}$, on the periodic Swiss-cheese sets of that corollary.` |
| S4 | §1.2 item (4), l. 140, the parenthesis "(an arc with $L\le n$ levels of periodic holes of relative size $\rho\le\frac1{n+1}$, the scales decreasing by a factor $Q$)" | It omits the side conditions $4\mid\rho Q$, $d_1<\mu/2$, $M\ge8$ of Theorem 5.8 and Corollary 5.9 (hostile fix F6). No proof is given without them; the small-$M$ case is the one F4 left as a sketch. | `(an arc with $L\le n$ levels of periodic holes of relative size $\rho\le\frac1{n+1}$, the scales decreasing by a factor $Q$, under the side conditions $4\mid\rho Q$, $d_1<\mu/2$ and $M\ge8$ of Theorem~\ref{thm:B9} and Corollary~\ref{cor:Z3})` |

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | Bibliography [Ma], l. 752: "Cited as in \cite{Be}, where the theorem quoted in \S\ref{sec:problem} is located on p.~84." | The only checked source for "p. 84" is the abstract of [Be]. It says that Belov gives a new proof of "a theorem of Mandelbrojt (Quasianalytic classes of functions, ONTI, Leningrad–Moscow, 1937, p. 84) and its generalizations". It does not say that this theorem is the three-part equivalence quoted in §1.1 from [Na1]. Neither the paper's sources nor this audit include the text of [Be] or of [Ma]. | `Cited as in \cite{Be}, whose abstract refers to a theorem of Mandelbrojt on p.~84 of this book.` |

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §1.2 item (1), l. 130 (summary of Theorem 3.1) | The hypothesis $0<\tau\le1$ of Theorem 3.1 is missing, and $\gamma>0$ is not stated. As printed, the statement is false for large $\tau$: by Remark 3.8(1), $f=e_m$ has $\kappa=0$ for every $\tau$, while the right-hand side tends to $0$ as $\tau\to\infty$. | Insert `Let $n\ge1$ and $0<\tau\le1$.` at the start of the item (after "(Theorem~\ref{thm:B})."), and replace "on a set of measure $\gamma$" by `on a set $G$ of measure $\gamma>0$`. |

Recommended but not required items are listed in §8 of the details.

## Details

### 0. Sources and method

I read all of `main.tex` (780 lines) line by line, together with `STATUS.md`, `targets/zygmund-exponent/AUDIT.md`,
`targets/zygmund-exponent/audit_hostile.md` §§4–5 and the relevant parts of `blind_reconstruction.md`. I checked every quotation and
line reference against the N93 source `data/pdf/arch_paper.tex` (md5 347f6f8b717c4c5e0c658726c2e49bb3; dated 28/DEC/1992 at its l. 330).
The following were downloaded to `/tmp` only:

- the archived [Na2] file `logp.tex` (md5 facde7aa6ce56eca03532fe066ad1608);
- the arXiv sources of [NNS] (1301.0529) and [Sa] (2101.06985);
- Crossref, zbMATH and OpenAlex metadata, including the abstract of [Be].

I did not read `AUDIT_paper_2.md`.

I wrote an independent numerical check script, `code_audit1/audit1_checks.py`: single-threaded, numpy and mpmath, about 2.5 s,
31/31 checks pass, output in `code_audit1/audit1_checks_output.txt`. I also re-ran the paper's own `code/check_constants.py` in `/tmp`:
25/25 checks pass, and the output is byte-identical to `code/check_constants_output.txt`.

### 1. Proofs (audit item 1)

Every step below was checked by hand. "OK" means complete and correct with the constants as printed.

**§2.**
- Lemma 2.1 (exceptional subspace) is OK. The Hilbert–Schmidt bound is $Rm(1-m)$. $(N+1)s_{N+1}^2\le Rm(1-m)$ with
  $N+1>4R(1-m)/m$ gives $s_{N+1}<m/2$. The endpoint case $m\ge\frac{4R}{4R+1}$ is handled by $\lVert Q_F\rVert\le m/2$, so
  $D_R(m)\le2/\mu_*$ for $m\ge\mu_*$ (used in §7) holds, including at $m=\mu_*$.
- Lemma 2.2 (shift step) is OK: $N(F)\le[4R/m]\le n$ because $m\ge\mu/2$, followed by Cauchy–Schwarz.
- The multiplier identity (2.1) is OK. The lattice form (2.2) of [Na1, Lemma 2.1] is OK with $\varepsilon=\tau/2$; the extension
  to indicators is justified.
- The three quoted results of [Na1] (Theorems 1.4, 1.5, Lemma 2.1) match l. 1114–1125, 1237–1245 and 1711–1712.

**Theorem 3.1.** OK, including every constant.
- Lemma 3.2.
  - Step 0: the measurable choice via a countable subcover; $b$ is Borel and countably valued.
  - Step 1: at most $n$ arcs of normalized length at most $\delta=16e\eta/\pi$, from Theorem 1.4 and the zero count of $h$.
  - Step 2: $\mu(G)\le\frac1{4\tau}$ and the bad set has measure at most $\tau/4$, so $\sum_j\rho^2(\xi_j)\ge\eta^{2n}/4$.
  - Step 3: the covering induction is correct.
- Lemma 3.4.
  - Choice of $t_0$: Markov's inequality, then the symmetry of $\tilde G$ forces an even count, hence $0$.
  - Root normalization: the inequality $\lvert z-\zeta\rvert\le\frac2{1+r}\lvert z-z_j\rvert$ (the derivative in $c$ is right) gives $\lvert P\rvert\le2^d\lvert q\rvert$.
  - Lower bound: $\lvert P\rvert\ge2^d\delta^n\prod\theta_\tau$ on $\bigcup I_k$, including the indices $j>d$.
  - Constants: $K_1(n)^2=\delta^{-2n}(4(n+1)(16e/\pi)^{2n}+1)$, and $384e/\pi\approx332.26\le333$.
- Lemma 3.5 is OK; it is [Na1, Lemma 3.2] (l. 3346–3372), and its short proof is correct.
- Lemma 3.6 is OK.
  - $\lvert m-\lambda_j\rvert\le\frac3\tau\theta_\tau$ on $W_k$, and the factors outside $\tilde W_k$ equal $1$.
  - $\tau\le1$ is used only for $(6\pi/\tau)^{n_k}\le(6\pi/\tau)^n$, as Remark 3.8(1) says.
- Lemma 3.7 is OK.
  - The identity for $e_{\nu,r,h}$ and the bound $2\pi rh$ are correct.
  - The frequencies stay distinct for $nh<\min\lvert\nu_i-\nu_{i'}\rvert$.
  - Constant: $632=2\cdot316$ via Chebyshev.
- Final assembly is OK. The step $2\le8(n+1)^2(6\pi/\tau)^{2n}K_1^2$ is fine. $8(n+1)^2(4n+5)\le632\cdot4^n$,
  $(4n+5)^{1/2}\le3^n$, $2\cdot632\cdot6\cdot8\cdot16\cdot2=1941504$, and $1941504e\approx5.2776\cdot10^6<A''$.

**Remarks in §3.**
- Remark 3.3 is exact. The Cayley map $s=-i\frac{z-1}{z+1}$ sends the arc to $[-\tan\frac{\pi\ell}2,\tan\frac{\pi\ell}2]$ and $\infty$ to $-i$.
  The Green function value is $\log\frac{1+\sec}{\tan}=\log\cot\frac{\pi\ell}4$. On $\mathbb T$ the maximum is at the antipode.
  Then $\ell\le\frac4\pi\arctan\frac\delta{4e}<\delta$.
- Remark 3.3 calls N93 l. 3138–3140 correct, not wrong, as required.
- Remark 3.8(3): the four N93 slips are confirmed at l. 3314, 3323, 3403 and 4003.

**§4.**
- Theorem 4.1 is OK: $G=E$, $\gamma=\mu$, $\tilde\kappa^2=\int_E\lvert f\rvert^2$, and $(C_{\tau_E})$ holds.
- (4.1) is OK: $1+\frac{4(n+1)}\mu\le\frac{37R}{\mu^2}$.
- Lemma 4.2 is OK. The implication "$x+kt\notin[a_i,b_i)$ implies $x\ge b_i-kt$" has no wrap-around issue.
- Corollary 4.3 is OK, checked with the constants $A_1=1024A''$.
- Corollary 4.5 is OK. The bathtub level set is continuous because the level sets of a nonconstant trigonometric polynomial are finite.
  $F$ has at most $N$ arcs by the zero count.
- Corollary 4.7 is OK, with $c=1/(64R)$ and $(32R/\mu)c\mu^{1-\beta}=\frac12\mu^{-\beta}$. In (ii), $\mu'\in[\mu/2,\mu]$ and $K'\le\mu'/\ell$.
  The "in particular" clause follows directly from Corollary 4.3.
- Remark 4.4 is OK: $m(m-1)\le2R(N-1)$ gives $m\le1+\sqrt{2RN}$, so (a) holds with $\sigma=\frac12$. On the constant $B(R)$, see §8.
- Remark 4.6: the comparisons are fine (Turán with Chebyshev; bathtub with the longest arc). The last sentence is false; see M1.

**§5.**
- Lemma 5.2 is OK, by induction on $c_j$; (F2) uses $d_{j+1}/d_i\in\mathbb N$.
- Proposition 5.3 is OK. The coset argument modulo $d_L=2(n+1)u$ works. $[8R/\mu(E')]\ge n$ for $E'\subset E_{SC}$. $K\ge\mu/d_L\ge\mu Q^{L-1}$
  because every component has length at most $(1-\rho)d_L$.
- Lemma 5.4 is OK. $\frac{c_jd_j}{\mu(W_j)}<\frac12+\frac98\cdot\frac{128}{119}=1.71008$, then $0.428$ and $0.572$. Only $Q\ge16$ is used.
- Lemma 5.5 is OK. Root reflection gives $\lvert P(w^K)\rvert\le K^d\prod\lvert w-v_i\rvert\le(2K)^d\lvert q(w)\rvert$, so with $K=4$, $\lVert G\rVert^2\le64^n\kappa^2$.
- Lemma 5.6 is OK.
  - (a) has at most $n$ distinct $z_l$ and a characteristic recurrence of order $d\le n$.
  - (b) holds in both sign cases, and $\lvert js\rvert\le(1-\rho)Q<Q$.
- Remark 5.7 is OK: $n+1$ frequencies fail (sum over roots of unity), and the range of $s$ is nonempty iff $\rho\le\frac1{n+1}$.
  $Q\ge16n^2$ is nowhere used.
- Theorem 5.8 is OK.
  - $n\ge8$ gives $\rho\le\frac19$, and $\rho Q\ge4$ gives $Q\ge36$.
  - $t_j=\rho d_j/4\in d_{j+1}\mathbb N$ and $t_j<d_j/(4n)$.
  - Claims 1 and 2 hold. Claim 2 uses Lemma 5.6(b) with $s=\rho Q$, and $e\in\{-1,0,1\}$ keeps the point inside $J_{j-1}$; there is no wrap-around.
  - Recursion: $S_j\le X S_{j-1}+Y$ with $X=1+n(n+1)$ and $Y=(n+1)64^n\kappa^2$. Also
    $\frac Y{X-1}=\frac{64^n\kappa^2}n\le\frac{8\cdot64^n}\mu\int_E\lvert f\rvert^2$, and $\lvert J_L\rvert\ge Md_1-\frac{72}{35}d_1$ (this uses $Q\ge36$).
- Corollary 5.9 is OK: $\ell\ge0.742Md_1\ge\frac8{11}\mu$, $(11/8)^5\le5$, $22R/\mu+8R/\mu=30R/\mu$, $192\cdot64=12288\le5A_1$, and $8e<22$.
- Remark 5.10(1)–(4) is OK.
  - In (2), $b<1$ because $n\ge22R>8eR$. $\mu\in(\frac{8R}{n+1},\frac{8R}n]$ for large $N_1$, and $d_1\le e\mu/8<\mu/2$.
  - In (3), $C(E_{SC},S_p)\ge C(I,S_p)\ge C(J_p,S_p)$, and $\lvert I\rvert<e\mu$.
  - The only inaccuracy is the "$Q\ge16$ only" wording in (1); see §8.

**§6.**
- Lemma 6.1 is OK: the quadratic $z^2-\sigma z+k_1k_4$ over $\mathbb F_p$, and gaps of at least $p+1$.
- Proposition 6.2 is OK: $p-1$ moment conditions, the Taylor remainder, $\frac{2p}{3e^2}\le\frac{p-1}{e^2}$ for $p\ge3$, and
  $C\ge\frac{e^{2p-2}}{p\ell_p}=\frac{3\pi}2e^{2p}$. In (ii), $x\ge3$ and Bertrand's postulate apply.
- Proposition 6.3 is OK.
  - The difference ranges $[p_l+1,2p_l^2)$ and $(4p_l^2,7p_l^2)$ are disjoint and increasing, because $p_{l+1}>2X_{l+1}\ge10p_l^2$.
  - Cross representations are unique because $\lvert y-y'\rvert\le X_l<p_l+1$, and $p_1$ is odd.
- Remark 6.4 is OK.
  - Mandelbrojt (c)⇒(a) for $\Lambda_\infty$ ($p_l$ elements in a window of length $2p_l^2$).
  - The Hadamard count $1+\log_q(N+1)$.
  - Rudin's $\sqrt p$: $\lvert g\rvert\ge k\cos\frac\pi6\ge\frac k2$ on $\lvert x\rvert\le\frac1{6N}$, and $p=\log(3N)\ge2$ for $N\ge3$, so $k\le4e^2C^2\log(3N)$.
- Proposition 6.5 is OK for $S_p$: $\pi p^2\mu=\frac p{12e}$, $m\ge p/3$, $16^{-m}=4^{1-p}$, $p\le4^{p-2}$, and $W\cap V^\perp=\{0\}$.
  The extension clause is not OK; see M2.
- The paragraph after Proposition 6.5 and Remarks 6.6–6.7 are OK. The NNS dimension bound $[C'p^2\mu^{-1/p}]$ by a Hilbert–Schmidt
  argument and the power 6 were confirmed in the NNS source.

**§7.**
- Proposition 7.1(a) is OK: a geometric sum, with $\beta^*\ge1$ from Proposition 6.2.
- Proposition 7.1(b), the new proof, is OK for every $A\ge1$.
  - $m_k\le2m_{k-1}$ because $d(m)\le m$, so $d(m_k)\le2^{1+\alpha}(m_k-m_{k-1})$.
  - $F$ is decreasing on $(0,1)$, and $\int_\mu^1F\le\frac{\mu^{-1-\alpha}}{1+\alpha}\log\frac{AR}\mu$.
  - $1+\frac{2^{1+\alpha}}{1+\alpha}\le\frac{2^{2+\alpha}}{1+\alpha}$.
  - The case $m'\ge\mu_*$ is handled by Lemma 2.1.
  - The worst-case recursion is checked numerically (maximum ratio 0.426).
- "Nazarov's step is (ML2) with $\alpha=1$, $c=\frac1{32}$" matches N93 l. 4183–4185.
- Remarks 7.2 and 7.3 are OK. The converse in Remark 7.2 uses (a) and $E^+=\mathbb T$.

**§1.** The $\log^s$ consequence is OK: $\mu(E)\le(B/2\lambda)^{1/\beta}$ gives integrability for $s<1/\beta$. The definition of $\beta^*$ is
consistent with the use of the sharpness remark.

### 2. Items beyond the verified list (audit item 2)

The list is from `STATUS.md`.

| # | Item | Verdict |
|---|---|---|
| 1 | Corollary 4.7 | Proved. |
| 2 | Proposition 6.3 | Proved. |
| 3 | Proposition 7.1(b), new proof, $A\ge1$, constant $2^{2+\alpha}$ | Proved. |
| 4 | Remark 3.3 (Green function) | Proved, exact. |
| 5 | Remark 6.4 (Hadamard count, Rudin derivation, Mandelbrojt for $\Lambda_\infty$) | Proved; the Rudin inequality is cited. |
| 6 | Remark 5.10(1),(2),(4) | Proved. Wording nit in (1), see §8. |
| 7 | Theorem 5.8 constant | Proved. |
| 8 | Proposition 5.3 bounds | Proved. |
| 9 | Remark 3.8(1),(2) | (1) is proved. (2) is a correctly labelled alternative route; wording nit, see §8. |
| 10 | Proposition 6.5 extension to $\Lambda\supset S_p+N$ | **Partly false**: the dimension part holds, the eigenvalue part needs $R(\Lambda)<\infty$ (M2). |
| 11 | §1.1 $\log^s$ consequence | Proved. |
| 12 | Remark 4.6, last sentence | **False as stated** (M1). |
| 13 | Remark 7.2 | Proved; scope wording (S3). |

### 3. Hostile fixes F1–F14 (audit item 3)

| Fix | Status in the paper |
|---|---|
| F1 | Applied. Remark 3.3 says N93 l. 3138–3140 is correct and supplies the Bernstein–Walsh justification. |
| F2 | Applied. Remark 3.8(3) gives l. 3403 and l. 4003; all four slips confirmed in the source. |
| F3 | Applied. Step 0 of Lemma 3.2 gives the measurable choice. The progression form is not in the paper, and Theorem 5.8 needs no measurability (remark after its proof). |
| F4, F5 | Applied. There is no Remark B9a. Theorem 5.8 keeps $d_1<\mu/2$, $M\ge3$ and $4\mid\rho Q$. |
| F6 | Applied in Theorem 5.8, Corollary 5.9 and mostly in §1.2(4). **Not applied** in the abstract, §8, Problem 8.5 and Remark 7.2 (S1–S4). |
| F7 | Applied. There is no $e^{\Theta(n^2\log n)}$ claim. Problem 8.4 is restricted to random holes, and its heuristic is labelled. |
| F8 | Applied. No (ML3)–(ML5). |
| F9 | Applied. "Sidon" appears only as "$B_2$ (a Sidon set in the sense of additive number theory)" (l. 602) and in Remark 6.4, which separates the harmonic-analysis notion. |
| F10 | Applied. Lemma 5.4 assumes $Q\ge16$; $Q\ge16n^2$ appears nowhere. |
| F11 | Applied (§1.2, "Throughout, $R\ge1$"). |
| F12 | Superseded. The new proof of Proposition 7.1(b) needs no condition on $P$, and is correct for $A\ge1$. |
| F13 | Not applicable: no explicit $P=16$ bookkeeping in the paper. |
| F14 | Applied ("Let $p_1$ be an odd prime"). |

The arc case is credited to Mandelbrojt and Belov–Mikheev and is not claimed (§1.2 Credits, Remark 4.4, §1.4). No superseded
NOTE-level statements remain.

### 4. Scope and novelty (audit item 4)

The paper says PARTIAL throughout: the title ("On the optimal exponent …"), the abstract ("partial answer: it does not determine
$\beta^*$"), the §1.1 Scope paragraph, Problem 8.1 and the §8 summary. Novelty is hedged per claim, as in `audit_hostile.md` §4.2:

- Theorem 3.1 is credited to Nazarov; the paper adds a proof and a constant.
- Theorem 4.1 is "implicit in [Na1]".
- The arc case is classical and not claimed.
- "As far as we can tell", the cases of $K\ge2$ arcs, bounded span and Swiss cheese are new.
- $\beta^*\ge1$ is known.
- The exceptional-subspace phenomenon is "known" (Landau–Widom).

The only scope problems are the Swiss-cheese overstatements (S1–S4).

### 5. References and quotations (audit item 5)

All 13 entries exist and are correctly described. There are no invented references.

| Ref | Bibliographic check | Cited statement |
|---|---|---|
| [Be] | DOI resolves (Crossref); Math. USSR-Sb. 28 (1976) no. 3, 389–419; title matches. | The abstract confirms a new proof of "a theorem of Mandelbrojt (… p. 84)". See C1 for what it does not confirm. |
| [ET] | DOI resolves; J. London Math. Soc. 16 (1941) 212–215. | The classical construction; Lemma 6.1 is reproved in full anyway. |
| [Iv] | Companion paper; title identical to `paper/rademacher-exponent/main.tex`. | Remark 6.7 matches its abstract (dimension $O(\log\frac2\mu)$, power 6 lowered to 4). |
| [LW] | DOI resolves; J. Math. Anal. Appl. 77 (1980) 469–481. | Asymptotics for time–frequency limiting on the line; checked at title and abstract level. |
| [Ma] | Book not available; cited through [Be]. | See C1. |
| [Mi] | DOI resolves; Math. USSR-Sb. 27 (1975) 481–502; N93 cites it as "On series with gaps", the same Mat. Sb. 98 (1975) 538–563. | "See also"; [Na2] l. 212 says "Mandelbrojt-Belov-Miheev theorem". |
| [Na1] | Zbl 0822.42001; translation data correct; the archived file is `data/pdf/arch_paper.tex`, dated 28/DEC/1992. | All quotations match; see the list below. |
| [Na2] | The archived `logp.tex` downloads; title matches. The year 1995 is not in the file but agrees with [Sa]'s bibliography. | l. 44–52 (both bounds), l. 53–55 (Hadamard gaps satisfy (3.1)), l. 77–83 ($\frac4p+\varepsilon$), l. 187–193 ($\log^{10}$), l. 212: all found. |
| [NNS] | DOI and arXiv correct. | Power 6 at l. 318 of the arXiv source; Hilbert–Schmidt dimension bound at l. 779–910. |
| [Ra] | DOI resolves. | Theorem 5.5.7 is the standard numbering of the Bernstein–Walsh lemma; not checked against the book's text. |
| [Ru] | DOI resolves. | The $\sqrt p$ bound for Sidon sets is the standard result of this paper; not checked against the text. |
| [Sa] | DOI and arXiv correct. | Appendix B proves Nazarov's $\Lambda(p)$ theorem "for completeness"; confirmed. |
| [Zy] | zbMATH: Ann. Soc. Polon. Math. 21 (1948) 52–69. | Recalled through [Na1]. |

The [Na1] quotations match their source lines:

- l. 3697–3717: Zygmund's theorem.
- l. 3754–3776: Theorem 3.6 and Corollary 3.7.
- l. 3785–3793: the sharpness remark.
- l. 5326–5362: Mandelbrojt's theorem. The quote silently prints the source's "$[0,\BN]$" as $[0,N]$.
- l. 3854–3866: the case $M\tau>1$. The hypotheses of Corollary 3.5 (l. 3639–3642) confirm the paper's description of $f$ and $\tilde\kappa$.
- l. 1114–1125, 1237–1245, 1711–1712: Theorems 1.4, 1.5 and Lemma 2.1.
- l. 3138–3140: "$2\pi\delta$ … Turan lemma".
- l. 4088–4095: the quote; the paper says 4087–4095.

The line references l. 2916–2926, 3795–3804, 3911–4073, 3221–3335, 3346–3372, 3491–3519, 3094–3097, 4180–4211 and 4243–4245 are also correct.

### 6. Hygiene (audit item 6)

- The author line is exactly "Curated by Paata Ivanisvili", also in the PDF Author field. There is no affiliation, email or thanks.
- The final acknowledgment is exactly the required sentence, and it is the only place where any company or product name occurs.
- A clean build in `/tmp` (pdflatex, 3 passes) gives no warnings, no undefined references or citations, and no overfull or
  underfull boxes. It has 17 pages, 506090 bytes, and text identical to the repository PDF.
- PDF Creator and Producer are empty.
- `STATUS.md` md5 values match.
- `code/` is 9 KB, `code_audit1/` is 24 KB.

### 7. Numerical evidence

`code_audit1/audit1_checks.py` checks, independently of the paper's script:

- the Theorem 3.1 constants;
- the Green-function maximum, and the Bernstein–Walsh arc bound on 300 random polynomials;
- the arithmetic of §5;
- Lemma 5.6(b) exhaustively for $n\le7$, $Q\le96$ (4,069,270 cases);
- the Remark 5.7 counterexample;
- Lemma 5.6(a) on 2000 random examples;
- Proposition 5.3 and Lemma 5.4 on three Swiss-cheese sets on the $d_{L+1}$ grid (minimum ratio 0.6875);
- Lemma 6.1 for $p\le79$;
- Proposition 6.3 for $p_1=3,5$;
- Propositions 6.2 and 6.5 for $p\in\{3,5,7,11\}$ at 80 digits;
- Remark 6.4;
- the worst case of Proposition 7.1(b);
- Remark 4.4;
- for M1, $\log C(\text{arc},\{0,\dots,10\})$ at 120 digits: 51.0, 76.3, 99.4, 124.7 for $\mu=0.1, 0.03, 0.01, 0.003$. This is about
  $21\log\frac1\mu$, so $\mu\log C\to0$ and the exponent is $0$.

### 8. Recommended (not required) improvements

1. §1.2 Credits (l. 145): "the bound $\exp(B(R)/\mu)$". The statement of Mandelbrojt's theorem quoted in §1.1 does not say how the
   constant in (c) depends on $\Lambda$. Write `a bound $\exp(B/\mu)$`, or cite a source where the constant depends only on
   $\sigma$ and the constant in (a). The same caveat applies to "$\lesssim RK/\mu$" in Remark 4.4 and "$\lesssim RN/\mu$" in Remark 4.6.
2. Remark 4.6 (l. 441): "Theorem~3.6, $\log C\lesssim R^2\mu^{-2}\log\frac R\mu$". Theorem 3.6 as stated gives $\mu^{-2-\varepsilon}$; the
   form with the logarithm comes from its proof (N93 l. 4243–4245, keeping the logarithm). Write
   `the proof of Theorem~3.6 (\S\ref{sec:budget}), $\log C\lesssim R^2\mu^{-2}\log\frac R\mu$`.
3. §1.3 (l. 148): `(l.~4088--4095)` instead of "(l.~4087--4095)".
4. Quote of Mandelbrojt's theorem (l. 107): the source has "$[0,\BN]$". Either keep it with "[sic]" or add `(the source has $[0,\mathbb N]$)`.
5. Remark 5.10(1) (l. 594): "The proof uses $Q\ge16$ only, which is automatic". The proof of Theorem 5.8 also uses $Q\ge36$, for
   $\frac{2Q}{Q-1}\le\frac{72}{35}$. Write `The proof uses only $Q\ge36$, which is automatic`.
6. Remark 3.8(2), last sentence: "With the constant $14$ of Theorem~1.4 in Step~1 …". Step 1 does not depend on Lemma 3.7(b), so
   the sentence is confusing. Write `This route gives Theorem~\ref{thm:B} with another absolute constant.`
7. Abstract, "the power $1$, up to a factor $\log K$" and "up to a factor $\log N$": the bounds also contain $\log\frac1\mu$. Consider
   `the power $1$, up to logarithmic factors (depending on $K$ only through $\log K$)`, and the same for $N$.
8. Corollary 4.7(ii): "in particular" could read `in particular (by Corollary~\ref{cor:arcs})`.
9. Throughout, "Theorem 3.6" (Nazarov's) sits next to the paper's own Lemma 3.6. Writing `\cite[Theorem~3.6]{Na1}` at its first use
   in each section would avoid confusion.

## Re-review of revision 1

Reviewed version: `main.tex` md5 60eaa1b059091b4321d0d8a51df759d4, `main.pdf` md5 a8f26972a21a278c1b62cb75ee8d7938 (18 pp.). Both match
`STATUS.md`. I read `REVISIONS.md` and the revised paper; I did not read `AUDIT_paper_2.md`.

**Verdict: PASS.** No required fix remains. Every required fix of this audit is applied correctly. The other changes introduce no
error, and nothing else in the paper changed.

**Method.** I compared revision 0 (from commit 900034c, md5 b7e697bc…) with revision 1 word by word.
- Exactly 19 source lines changed: l. 46, 107, 130, 140, 141, 145, 148, 152, 373, 441, 449, 594, 644, 648, 695, 729, 732, 752 and 776.
- Each of these is listed in `REVISIONS.md`. Every other line is byte-identical, and `code/` is unchanged.

### Required fixes of this audit

| Fix | Location | Status |
|---|---|---|
| M1 | Remark 4.6, l. 441 | Applied. The two-part form is correct: exponent at most 1 by Corollary 4.5, and exactly 1 if $N(\mu)\ge\frac{8}{9\pi^2e^4\mu^2}$ for small $\mu$. The bounded-$N$ caveat is included. |
| M2 | Proposition 6.5, l. 644 and l. 648 | Applied, and correct. The bound on $\dim V$ is stated for every $\Lambda\supset S_p+N$; the eigenvalue count needs $R(\Lambda)<\infty$. In that case $T_J-\mu I$ is Hilbert–Schmidt with norm at most $(R\mu(1-\mu))^{1/2}$, so the min–max values below $\mu$ are eigenvalues, and the bound $\mu p4^{1-p}\le\frac\mu4<\mu$ gives at least $\lceil p/2\rceil$ of them. |
| S1 | Abstract, l. 46 | Applied: the hole size is at most $\frac1{n+1}$ with $n=[8R/\mu(E)]$, plus "(under mild divisibility and size conditions)", and "nothing uniform" is restricted to holes of size exactly $\frac1{n+1}$. |
| S2 | §8 summary, l. 732 | Applied, including the side conditions $4\mid\rho Q$, $d_1<\mu/2$, $M\ge8$. |
| S3 | Problem 8.5, l. 729; Remark 7.2, l. 695 | Applied. Both now name the sets of Corollary 5.9 with their hypotheses. The added clause in Remark 7.2, "which (ML1) gives through Proposition 7.1(a)", is correct: Proposition 7.1(a) turns (ML1) into $D_R(\mu)\le e^{w_{A'}(\mu)}$. Corollary 5.9 gives $\log C\le153\frac R\mu\log\frac{18A_1R}\mu$, which is of that form. |
| S4 | §1.2(4), l. 140 | Applied, with exactly the replacement text proposed. |
| C1 | [Ma], l. 752 | Applied, with exactly the replacement text proposed. |
| P1 | §1.2(1), l. 130 | Applied ("Let $n\ge1$ and $0<\tau\le1$."; "a set $G$ of measure $\gamma>0$"). |

**The constant in M1.** It is correct, and it is exactly what the argument gives.
- In the proof of Proposition 6.2(ii), $p\le2x$ with $x=\frac1{3\pi e^2\mu}$.
- Hence $\max S_p\le2p^2-p-1<2p^2\le8x^2=\frac{8}{9\pi^2e^4\mu^2}$, so $S_p\subset[0,N(\mu)]$.
- The arc $J_p$ has length $\ell_p\ge\mu$, and $\log C(J_p,S_p)\ge2x=\frac{2}{3\pi e^2\mu}$.
- "For small $\mu$" covers the hypothesis $\mu\le\frac1{9\pi e^2}$ of Proposition 6.2(ii).
- `code_audit1/rereview_rev1.py` (standard library, single-threaded) checks every prime $p\in(x,2x]$ on a grid of $\mu$ from
  $\frac1{9\pi e^2}$ down to $1.4\cdot10^{-7}$: 300,169 pairs $(\mu,p)$, PASS. The largest ratio of $2p^2$ to $\frac{8}{9\pi^2e^4\mu^2}$ is
  $1.0000$, so the threshold cannot be lowered within this argument. The output is in `code_audit1/rereview_rev1_output.txt`.

### Other changes

None introduces an error.
- §1.2(5), l. 141: "for $0<m\le\frac1{9\pi e^2}$" and "arcs of length $\mu=\frac1{12\pi ep}$" match Propositions 6.2(ii) and 6.5 exactly.
- Remark 3.8(2), l. 373: now labelled "(Sketch, not used in this paper.)", and its last sentence is shortened. The sketch is sound:
  [Na1, Lemma 3.3] applied to the separated frequencies, then a limit by continuous dependence of the solutions on the coefficients.
- Content-neutral edits:
  - l. 107: the note "[the source prints $[0,\mathbb N]$ here]" is accurate; the source defines `\BN` as `{\Bbb N}` (its l. 211) and prints `[0,\BN]` at l. 5357.
  - l. 148: "(l. 4088–4095)" is now correct.
  - Remark 4.6, first sentence (l. 441): "the proof of Theorem 3.6 (§1.3)".
  - Remark 5.10(1), l. 594: "$Q\ge36$, which follows from $\rho Q\ge4$ and $\rho\le\frac19$" is correct ($4\mid\rho Q$ gives $\rho Q\ge4$; $n\ge8$ gives $\rho\le\frac19$).
  - Corollary 4.7(ii), l. 449: "by Corollary 4.3" is correct: $K\le e^{c\mu^{1-\beta}}$ gives $\log C\le\frac14\mu^{-\beta}+O(\frac R\mu\log\frac R\mu)$.
  - §1.2 Credits (l. 145) and the end of §1.3 (l. 152): restricted to "the Swiss-cheese sets of Corollary 5.9".
  - [Zy], l. 776: "(Zbl 0032.06301)" is right; zbMATH gives Zygmund, *On a theorem of Hadamard*, Ann. Soc. Polon. Math. 21 (1948), 52–69.
- No other statement or constant changed. Among the theorem environments, only the extension clause of Proposition 6.5 changed (M2)
  and the justification in Corollary 4.7(ii). The only proof change is the added last sentence of the proof of Proposition 6.5.

### Build and hygiene

- A clean build from a `/tmp` copy of `main.tex` (pdflatex, 3 passes) gives no warnings, no undefined references or citations, and no
  overfull or underfull boxes. It has 18 pages and 507673 bytes, and its text (pdftotext) is identical to the repository `main.pdf`.
- PDF Title and Author ("Curated by Paata Ivanisvili") are unchanged; Creator and Producer are empty.
- The author line and the mandatory acknowledgment sentence are unchanged. The acknowledgment is still the only mention of any company or product.

The optional items not taken (§8 items 1, 7, 9 above) remain optional. I accept the reasons given in `REVISIONS.md`.
