Curated by Paata Ivanisvili

# Hostile audit A of `jacobi-simon-counterpart-3/constructor_A.md` (problem N149)

**Audited file:** `constructor_A.md`, md5 `ffc2c7d5a1b1d428d22d4e65e5280f51`, read completely, including the proposed sheet text.
**Time:** 22 December 2026, started 05:14 PT, verdicts saved 05:46 PT, final version 05:50 PT (only the numbers of digits, the search details and this line changed); all times are Pacific.
**Independence:** no `blind_*` file of this target was opened before the verdicts below were saved (05:46 PT); the file name `blind_reconstruction_A.md` was seen in a folder listing at about 05:40 PT. Third-party papers were read in `/tmp` only.
**Used without a new proof:** Theorem 6 of the sheet N149 = (B1) (recorded; its proof in `jacobi-simon-counterpart-2/constructor_A.md`, Sections 3, 4, 6, was read again), and the numerical tests below check its consequences independently.

---

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Fact 0 (reduction to the circle) | **VALID** |
| Theorem 1 (a), (b), with Lemma 1 | **VALID** |
| Lukic's modified conjecture fails in both directions for real coefficients and multiplicities 3, 3, 1, 1 | **VALID.** The failure of sufficiency was known (Yan 2026, multiplicities 3, 3); the failure of necessity is new as far as I can tell |
| Theorem 2 (a), (b), with Lemma 2 | **VALID** |
| Lemma 3, Proposition 5, Lemma 4, Theorem 3 | **VALID** |
| Corollaries 1 and 2 | **VALID** |
| Conjecture C | stated as a conjecture; I found nothing against it for multiplicities $m_k\le3$ |
| Remark (iii) in 1.3 and the sentence of the sheet text on multiplicities larger than 6 | **WRONG AS STATED** (fix F4); no theorem uses it |
| Proposed sheet text | **VALID WITH FIXES** F1–F5 (wording and credits only) |

No proof has to be changed.

### Required fixes

- **F1 (sheet text (A); also the title and the first lines of the file).** "For interior zeros of multiplicity 6 the natural criterion is false in both directions" is too strong. If the only zero of $A$ in $[-2,2]$ is $0$, $1$ or $-1$, with multiplicity 6, then by Corollary 1 and Remark (ii) of the file the natural criterion is *true* in the class of Theorem 3. Write "in general false, for example for $A=(x-\sqrt2)^6$".
- **F2 (sheet text (A), (D)).** Say that the criterion is for matrices $J=J(\alpha)$, i.e. with spectrum $[-2,2]$, that it is a condition on the Verblunsky coefficients $\alpha$ of the measure on the circle and not on $p_n,q_n$, and that it is proved only for bounded variation modulo a period. "The right criterion contains one explicit cubic term" is a theorem only in this class; for general $\alpha$ it is Conjecture C. A formulation in $p_n,q_n$ belongs to "What remains".
- **F3 (credits, sheet text (E) and "Previous results").** The mechanism was foreseen by Lukic. In the introduction of the paper that states the modified conjecture he writes that he is not confident that it is true, and why: for $\alpha\in\ell^p$ with $p>3$ and generalised bounded variation, sums $\phi_a+\phi_b-\phi_c$ of critical phases are new exceptional points (Lukic, Comm. Math. Phys. 306 (2011), Theorem 1.1; also Krüger), and for large $m_k$ this could make the integral diverge there. This must be said next to the credit for Yan. For Yan's preprint: unrefereed; only the implication "decomposition $\Rightarrow$ finite integral" is refuted there; automated assistance is disclosed by the author.
- **F4 (last paragraph of sheet text (B), Remark (iii) in 1.3).** "For zeros of multiplicity larger than 6 the normal form has to be continued to higher odd orders" does not describe what happens. *Counterexample to this statement (mine):* $A=x^2(x-\sqrt2)^8$. Here the products of five waves are square summable, so only the third order matters, but (C) is still not sufficient. Let $\alpha_n=2c_n\cos\frac{\pi n}4-c_n^3\cos\frac{3\pi n}4+2e_n\cos\frac{\pi n}2$ with $c_n=c_0(n+1)^{-s}$, $e_n=e_0(n+1)^{-t}$, $s>\frac1{10}$, $t>\frac14$, $4s+2t\le1$ (for example $s=0.101$, $t=0.26$). All conditions of (C) hold ($m=4$ at $\pm\frac\pi4$, $m=1$ at $\pm\frac\pi2,0,\pi$). By Lemma 1 the gap at the critical energy $0$ is shifted to $-4\sqrt2c^2(1+O(c^2))$, and by Lemma 3 it has the length $8e(1+O(c^2))+O(c^5)$; since $e_n=o(c_n^2)$ and $c_n^5=o(e_n)$, its term $g^2(g+d)^2$ in Theorem 6 is at least $\mathrm{const}\cdot e_n^2c_n^4$, and the sum diverges (numerical check: `shift_example.py`). So for larger multiplicities the conditions on the pieces $\beta^{(k)}$ themselves have to change. Replace the sentence by: "For zeros of larger multiplicity further conditions are needed; we do not have a precise conjecture."
- **F5 (sheet text (E), Section 9).** "After a rotation his sequence is our $\alpha$": rotation by $-\frac\pi4$ gives $e^{i\pi/4}\cdot2cr_n\cos\frac{\pi n}4$. Write "after a rotation and multiplication by a constant of modulus 1" (this constant does not affect finiteness: up to finitely many boundary terms the sum rule is invariant under $\alpha\mapsto e^{i\gamma}\alpha$).

---

## 2. What exactly Lukic conjectured, and what is refuted

**Source.** M. Lukic, Constr. Approx. 38 (2013), 161–169 (arXiv:1210.6953), Conjecture 1.2, verbatim up to notation: *Let $m_1,\dots,m_l\in\mathbb N$, and let $\theta_1,\dots,\theta_l$ be distinct elements of $[0,2\pi)$. Then $\int\prod(1-\cos(\theta-\theta_k))^{m_k}\log w\,\frac{d\theta}{2\pi}>-\infty$ is equivalent to the existence of sequences $\beta^{(1)},\dots,\beta^{(l)}$ with $\alpha=\sum\beta^{(k)}$, $(S-e^{-i\theta_k})^{m_k}\beta^{(k)}\in\ell^2$ and $\beta^{(k)}\in\ell^{2m_k+2}$.*
- *Hypotheses:* every probability measure with infinite support, complex Verblunsky coefficients, no decay assumed. So real coefficients are covered; they are exactly the measures invariant under conjugation. The restriction to $\alpha_n\to0$ in (LJ) loses nothing: both sides of the equivalence imply it (Rakhmanov's theorem, respectively $\beta^{(k)}\in\ell^{2m_k+2}$).
- *Sum rules* are not part of the conjecture. They are the tool: Nazarov–Peherstorfer–Volberg–Yuditskii on the line, Denisov–Kupin and Breuer–Simon–Zeitouni on the circle. The file uses the first one through Theorem 6 and Fact 0.
- *Weight.* For $A=(x-\sqrt2)^6$, $W_A$ is 64 times the weight (1.3), and (1.2) of the file is literally the condition of the conjecture for the four points $\pm\frac\pi4,0,\pi$ and the multiplicities $3,3,1,1$. For $A=(2-x)^2(x-1)^4$: points $0,\pm\frac\pi3,\pi$, multiplicities $3,2,2,1$.
- Theorem 1 (a) refutes "decomposition $\Rightarrow$ finite integral", Theorem 1 (b) refutes "finite integral $\Rightarrow$ decomposition", and even "finite integral $\Rightarrow\prod(S-e^{-i\theta_k})^{m_k}\alpha\in\ell^2$", which is common to the conjectures of Simon and Lukic.
- *No conflict with proved cases:* one critical point (Lukic 2016, Yan 2018), $\sum m_k\le2$, $(2,1)$ at opposite points (Theorem 9 of the sheet), $\alpha\in\ell^4$ (Golinskii–Zlatoš 2007). In each of them all products of three critical phases are critical or their amplitudes are square summable.

**Earlier counterexamples.** Checked: Lukic 2011, 2013, 2016; Golinskii–Zlatoš; Simon–Zlatoš; Breuer–Simon–Zeitouni (they regard their $(2,1)$ result as evidence *for* the conjecture); Gamboa–Nagel–Rouault (arXiv:1604.06934, 2004.13566, 2301.09473, 2509.23814: at most the remark that the result of Breuer–Simon–Zeitouni is evidence for the conjecture); Rouault 2020; Yan 2018; Du 2023 (believes the conjecture); Piao 2026 (arXiv:2601.12332 claimed a proof; the arXiv comment says that two steps are incorrect). The only counterexample is **Yan, arXiv:2607.26419 (29 July 2026)**: points $0,\frac\pi2$, multiplicities $3,3$, $\alpha_n=c(n+1)^{-3/20}(1+(-i)^n)$, direction "decomposition $\not\Rightarrow$ finite integral" only. No paper that cites it is known to Semantic Scholar (22 December 2026).

---

## 3. Line-by-line check

### 3.1 Szegő map, Geronimus relations, Fact 0
The relations (1.1) agree with Lukic 2016, Section 4 (there $a_{n+1}^2=(1-\beta_{2n-1})(1-\beta_{2n}^2)(1+\beta_{2n+1})$, $b_{n+1}=(1-\beta_{2n-1})\beta_{2n}-(1+\beta_{2n-1})\beta_{2n-2}$; $p_m=a_m$, $q_m=b_{m+1}$), and with my own test by moments (error $2\cdot10^{-13}$). $\sigma'_{ac}(2\cos\theta)=w/(2\pi\sin\theta)$, the factor $2\sin^2\theta/w$ and the constant $1/\pi$ are right. $J(\alpha)-J_0$ is compact and there are no eigenvalues outside $[-2,2]$, so $J(\alpha)\in\mathcal J$. The orders $2m_k$: $\mu/2$ at interior points, $\mu(\pm2)+1$ at $0,\pi$ (because of $\sin^2\theta$ and since $2-2\cos\theta$ has a double zero). Right.

### 3.2 Theorem 1
- *Lemma 1.* Index offsets in $p_m^2$, $q_m$, the reflection $e_n\leftrightarrow e_{3-n}$, the four $2\times2$ blocks, the characteristic polynomials and the assignment of the roots to the gaps were recomputed by hand and by computer algebra from the definitions (`exact_families.py`). The gap at $-\sqrt2$ is $|2v-(s_1-s_2)|$ with $s_1-s_2=4u/(s_1+s_2)$.
- *Families.* (A): gap $2\sqrt2c^3+\sqrt2c^5+\dots$, and the lower bound $2\sqrt2c^3(1-c^2)\ge2c^3$ is right. (B): gap $\sqrt2c^7+O(c^9)$.
- *Use of Theorem 6.* $\sum|p_{n+4}-p_n|+|q_{n+4}-q_n|<\infty$ since $|\alpha_{n+8}-\alpha_n|=O(n^{-s-1})$. All edges of $J_k$ differ from those of $M_{u,v}$ by $O(k^{-s-1})$ (Weyl). The sums: at $-\sqrt2$ the exponent $\mu$ is $0$, so the term is $g^2$; for $\alpha$ it is $\ge c\,k^{-6s}$ and $6s\le1$; for $\alpha'$ it is $O(k^{-10s}+k^{-2s-2})$; at $\sqrt2$: $k^{-s(\mu_0+2)}$, $s(\mu_0+2)\ge8s>1$; at $0$ and at the edges: $O(k^{-2s-2})$ whatever the multiplicities are. So "all other zeros are arbitrary" is right.
- *(1.2) for $\alpha$, and $P_A(S)\alpha'\notin\ell^2$:* right; the frequency $\frac{3\pi}4$ is not critical exactly because $A(-\sqrt2)\ne0$.

### 3.3 Theorem 2
All formulas of Lemma 2 were recomputed: $F$, $\Pi^2$, $H=72b^2c^4+\dots$ for $e=0$, and for $e=-2bc^2$ the expansions of $H,H_1,E_1,E_+,E_-$ through degree 10. All agree. (5.1) is right ($5\le|F''|\le7$). The divisibility of $H$ by $BC^2$ follows from the three identities that are listed. Exponents: $8s_0>1$, $6s_1>1$, $2s_0+4s_1\le1$ are compatible; $12s_1>1$ (edge $-2$), $6s_0+4s_1>1$ (corrected gap), $12s_0>1$. Right.

### 3.4 Lemma 3 and the constants of the cubic form
- *Step 1.* The three-term relation for $\sigma_m$ holds for every solution of the Szegő recursion (computer algebra); $c_{m+N}/c_m=\rho^{-1}$; so the multipliers agree. Independent numerical test: band edges of the periodic CMV matrix and of $J(\alpha)$ agree to $3\cdot10^{-15}$ for periods $N=2,3,4,5,7$.
- *Step 2.* $U_{n+1}(I+K)U_n^{-1}=\hat S_n$, periodicity of $U^0_n$, and "$|\Delta|>2\iff|v|>|\operatorname{Im}u|$" are right.
- *Step 3.* I derived the third order again: $K^3=-\langle B^1_{n+1}A_nB^1_n\rangle$; coefficient $x_j/((x_j-1)(x_l-1))$ over $j+l-k\equiv h$; with $w_h=w_jw_{-k}w_l$ this is $w_jw_{-k}/((1-w_{-k}w_l)(1-w_jw_{-k}))=c(w_j,w_{-k},w_l)$. The factors $(1-\alpha_n^2)^{-1/2}$ contribute only $O(A^2|a_h|+A^5)$ (parity in $\alpha$). Right.
- *Step 4.* Gap length $4|v(\eta_c)|(1+O(A^2))$, shift $O(A^2)$, the factor $8\sin\theta_h$, and the edges ($E_+=2\cos\omega_0$, $\omega_0=2|a_0-\mathcal T_0|$) are right.
- *Special values:* $c(w,w,w)=-1/(4\sin^2\theta_0)$ and $c(1,w,w)+c(w,1,w)+c(w,w,1)=-1/(2\sin^2\frac{\theta_0}2)$. Right.
- *Test* (`cubic_form_test.py`): error divided by $c^5$ stays bounded for $c=0.08,\dots,0.01$ and $N=3,\dots,7$; with the sign reversed, with the numerator $w_1w_2$ replaced by $1$, or without the cubic term it grows like $c^{-2}$.

### 3.5 Averaging: Proposition 5 and Theorem 3
- *From $J$ to local periodic matrices.* The coefficients of $J_k$ use $\alpha_n$, $Pk-1\le n\le Pk+P$; the periodic continuation of one block differs there by at most $e_k$, $\sum e_k<\infty$, and the terms in Theorem 6 are Lipschitz functions of the edges. Right.
- *$cM_k\le F_k\le CM_k$.* With $p_h\le8$: $A\le CM^{1/8}$, noncritical $|a_h|\le CM^{3/8}$, all errors in $G_h$ are $O(M^{5/8})$, so they change $\sum|a_h-\mathcal T^c_h|^2$ by $O(M^{9/8})$. At critical $h$ the error is $O(M^{3p_h/8})=O(M^{3/2})$. The upper bound needs $A^{4m_h}g_h^2\le CM$; the exponent is $\frac{m_h}2+\frac1{m_h+1}\ge1$, with equality for $m_h=1$. This is where $m_k\le3$ is sharp (compare F4). Test: minimum and maximum of $F/M$ over 4000 random configurations are stable for $M=10^{-6},\dots,10^{-12}$ for seven weights.
- *Lemma 4.* The exponents $(6,2)\to3$ and $(8,2)\to4$, the two-step argument with $s=\frac83$, and the cut-off are right.
- *Theorem 3, (i).* The jumps of $\beta^{(h)}$ between blocks are summable; $\mathcal N_3(\beta)$ on a block is $\sum_{h\notin\mathcal H_c}\mathcal T^c_hw_h^n$. Right.
- *Theorem 3, (ii).* The filters $F_w(S)$; no term of $\mathcal N_3$ has a critical product; $\Delta(\gamma\gamma\gamma)\in\ell^2$ by $\frac14+\frac18+\frac18$; critical points that are not multiples of $\pi/N$ carry $\beta^{(k)}\in\ell^{q_k}$ and do not matter. The symmetry $\beta^{(k')}=\overline{\beta^{(k)}}$ is not used in this direction, so it is harmless in the definition. Right.
- *Corollary 1.* From (1.2) to (C): the pieces can be symmetrised by averaging, then $\rho=-\mathcal N_3(\beta)$; back: the $\ell^2$ term is added at the point $0$. Right. *Corollary 2:* the conditions "$3\theta_0$ (respectively $2\theta_0$) is not critical" are translated correctly.

---

## 4. Test with long finite sections (`long_sections.py`)

This test uses neither Theorem 6 nor the Jacobi side. $L_N=-\frac1\pi\int W\log w_N\,d\theta$, $w_N$ the density for $(\alpha_0,\dots,\alpha_{N-1},0,\dots)$; computed by quadrature of $\log|\Phi_N^*|^2$ ($N=504,2016$, $8N$ points) and by traces of powers of the cut-off CMV matrix (agreement in 5–9 digits; for the worst case, Theorem 2 with $N=2016$, in 12 digits with $64N$ points), then by traces up to $N=2^{21}$. The increments of $L_N(\alpha)-L_N(\alpha')$ over $[N/2,N]$ are compared with the leading term of the gap ($2048\,c^6$ per block of 8 for Theorem 1).

| case | $L_N$ for $\alpha$, $N=2^{17},\dots,2^{21}$ (Th. 2: $6\cdot2^{14},\dots$) | $L_N$, corrected sequence | last increment of the difference / prediction |
|---|---|---|---|
| Th. 1, $s=0.14$ | 92.096, 92.331, 92.615, 92.947, 93.332 (increasing) | 83.437, 83.366, 83.308, 83.261, 83.222 (converges) | 0.42399 / 0.42102 |
| Th. 1, $s=\frac16$ | increasing from $N=2^{18}$ on | converges | 0.04352 / 0.04332 |
| Th. 2, $s_0=0.13,s_1=0.17$ | 93.415, 93.511, 93.625, 93.757, 93.903 (increasing) | 80.351, 80.287, 80.237, 80.196, 80.164 (converges) | 0.17851 / 0.17675 |

After subtraction of the energies of the frozen periodic problems (exact discriminant) the partial sums converge for both sequences; extrapolated limits are stable in 6 digits for Theorem 1 (89.2426 and 83.6555 for $s=\frac16$; 88.7202 and 82.9481 for $s=0.14$) and in 4 digits for Theorem 2 (89.56 and 79.68). So the averaging step, the constants and both directions of Theorems 1 and 2 are confirmed.

---

## 5. Novelty

- **New as far as I can tell:** Theorem 1 (b) and Theorem 2 (b), i.e. the failure of necessity, on the line and on the circle; the statements for Jacobi matrices; Theorem 2 (a) and Corollary 2 (b) (interior multiplicity 4 with a double zero at the edge; on the circle multiplicities $3,2,2,1$); Lemma 3, $\mathcal N_3$, Theorem 3 and Corollaries 1, 2.
- **Known:** failure of sufficiency on the circle for multiplicities $3,3$ (Yan 2026). Theorem 1 (a) contains it, because $W_A\le C(1-\cos(\theta-\frac\pi4))^3(1-\cos(\theta+\frac\pi4))^3$. **Foreseen:** the mechanism (Lukic 2011, 2013).
- *Relation to the sheet.* Theorem 6 already decides $\Lambda_A(J)<\infty$ in this class through gaps. Theorem 3 makes the condition explicit in the coefficients and shows how it differs from the conjectured one.
- *Searches (22 December 2026):* arXiv (12 queries: Lukic conjecture, higher-order Szegő, sum rules with Verblunsky coefficients or Jacobi matrices, spectral gems), works citing Lukic 2013 and 2016, Breuer–Simon–Zeitouni, Yan 2018 and 2026, Golinskii–Zlatoš, Simon–Zlatoš, NPVY (Semantic Scholar; the first three and Yan 2018 also in OpenAlex), two web searches. A problem collection on the web (entry of 8 October 2026) lists the conjecture as open.

**For a separate note on the circle (mine; sketch, not checked by anybody else).** The two zeros at $0$ and $\pi$ in Theorem 1 come only from the Szegő map. Lemma 3 (Steps 2–4) holds for complex $\alpha$ with $\overline{a_k}$ in place of $a_{-k}$, and with the sum rule of Breuer–Simon–Zeitouni in place of that of NPVY the averaging gives, for $m_k\le3$ and bounded variation modulo a period: $\int W\log w>-\infty$ if and only if $\alpha=\sum\beta^{(k)}+\sum c(w_i,\overline{w_j},w_k)\beta^{(i)}\overline{\beta^{(j)}}\beta^{(k)}+\ell^2$, the second sum over the noncritical $w_i\overline{w_j}w_k$. So for two critical points that are not opposite, with a rational angle, the modified conjecture would fail in *both* directions for multiplicities $(3,3)$ and already for $(3,2)$, and be right in this class for $(3,1)$ and $(2,2)$. Numerical support for $(3,3)$ and $(3,2)$ at $0,\frac\pi2$: third and fourth run of `long_sections.py`.

---

## 6. Wording that I accept for the sheet

Theorems 10 and 11 as in Section 11 (B) of the audited file, with "interior zeros" read as zeros in $(-2,2)$. The other parts:

**(A) Status line** (replaces the last sentence "Open: general $J$ for all other $A$ ..."):

```latex
For matrices with spectrum $[-2,2]$, written in the Verblunsky coefficients of the corresponding measure on the circle, the natural criterion (the analogue of Lukic's modified conjecture: a decomposition of the coefficients into
pieces that oscillate at the zeros of $A$) is in general false in both directions if $A$ has an interior zero of multiplicity $6$, for example for $A=(x-\sqrt2)^6$, or an interior zero of multiplicity $4$ and a double zero at an
edge, for example for $A=(2-x)^2(x-1)^4$. If the zeros in $(-2,2)$ have multiplicity at most $6$ and those at $\pm2$ at most $2$, then for coefficients of bounded variation modulo a period the exact criterion is this decomposition
with one explicit cubic correction. Open: general $J$ for all other $A$ with a zero of multiplicity at least $4$ in $[-2,2]$.
```

**(B) Last paragraph after Theorem 11:**

```latex
\medskip We conjecture that \eqref{eq:C} is the criterion for all real $\alpha\to0$ and all $A$ as in Theorem~11. For zeros of larger multiplicity further conditions are needed, and we do not have a precise conjecture. For
$\beta$ equal to $2c_0r_n\cos(\theta_0n)$ as in (b), $\mathcal N_3(\beta)$ is $-c_0^3r_n^3\cos(3\theta_0n)/(2\sin^2\theta_0)$: three waves at critical frequencies open a gap of the local periodic matrix at a noncritical energy, and
$\mathcal N_3$ closes it.
```

**(D) Item (i) of "What remains":**

```latex
(i) Interior zeros of multiplicity at least $4$. Apart from the case in (iii), the condition cannot consist of (r2) and an $\ell^r$ condition. Theorem~8 settles the case that $0$ is the only zero and has multiplicity $4$. For
matrices with spectrum $[-2,2]$ and multiplicities at most $6$ in $(-2,2)$ and at most $2$ at $\pm2$, \eqref{eq:C} is the conjectured criterion, as a condition on $\alpha$; it is proved if $\alpha$ is of bounded variation modulo a period
(Theorem~11). Open are general $\alpha$ (even for one zero of multiplicity $4$ at a point $x_0\ne0$), a formulation in terms of $p_n$ and $q_n$, multiplicities larger than $6$, and matrices with eigenvalues outside $[-2,2]$. For
coefficients of bounded variation modulo a period and every $A$ the condition is given by Theorem~6.
```

**(E) Credits:**

```latex
\emph{Theorems 10 and 11.} Lukic was not confident that his modified conjecture is true \cite[Introduction]{Lu13}: for coefficients in $\ell^p$, $p>3$, combinations of three critical frequencies can be new exceptional points
\cite[Theorem~1.1]{Lu11}, and he noted that for large multiplicities this may contradict the conjecture. That it is false was shown by Yan \cite{Yan26} (unrefereed; automated assistance disclosed by the author): for the critical
points $0,\frac\pi2$ with multiplicities $3,3$ the decomposition exists, but the integral is $-\infty$. After a rotation and multiplication by a constant of modulus $1$ his sequence is the sequence $\alpha$ of Theorem~10. We have
not found in print the failure of the other implication, the statements for Jacobi matrices, the case of multiplicity $4$ in Theorem~11(c), the proof through exact periodic spectra, the term $\mathcal N_3$ and the criterion of Theorem~11.
They are new as far as we can tell.
```

**"Previous results"**, last sentence of the item on Lukic's conjecture: "Lukic's modified conjecture is false in general as well: Yan \cite{Yan26} (unrefereed, 2026; automated assistance disclosed by the author) gives a sequence with the decomposition, for multiplicities $(3,3)$, for which the integral is $-\infty$; for the converse implication see Theorem~10."

---

## 7. Files (`code_audit_A/`)
`exact_families.py` (Lemmas 1, 2, Step 1 of Lemma 3; computer algebra), `cubic_form_test.py` (Geronimus relations, Lemma 3, Proposition 5), `long_sections.py` (Section 4), `shift_example.py` (F4); outputs in the `.txt` files.
