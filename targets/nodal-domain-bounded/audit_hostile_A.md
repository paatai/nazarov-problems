Curated by Paata Ivanisvili

# Hostile audit A — target `nodal-domain-bounded` (N093), file `constructor_A.md`

**Version.** The complete audit was made on md5 `e0b84da979de7dca0c84b129af556533` (copied at 01:00 PT, 22 December 2026). The file changed twice during the audit (`a78dde207651d8681eed2fcde200b98b`, `eadc31cd768b7719215aecf0d6888f70`). The differences are two sentences: a remark after (S) (checked in Section 4, correct) and a pointer to a further companion target in Section 8. All statements and proofs are identical, so the verdicts hold for the three versions.
No `blind_*` file was read. Code: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 4 (k increasing events, uniform in the scale), with Lemmas 3.1, 3.2 | **VALID** |
| Theorem 1 (all nodal domains and all level lines are bounded) | **VALID** (one line should be added on the hypothesis of the quoted uniqueness theorem, F3) |
| Corollary 2 (examples) | **VALID** |
| Theorem 3 (box-crossing property; polynomial tails of diam and vol) | **VALID** |
| Sentence "polynomial bounds on both sides" (end of Section 1) | imprecise, fix F2 |
| Proposed sheet text (Section 11) | **VALID WITH FIXES** F1, F2, F4–F7 (wording and credit only) |
| Novelty | **new as far as I can tell**, with one unpublished result that has to be named (F1) |

No mathematical gap was found.

## 2. The questions of the brief about the tool

**Is the comparison of two Gaussian laws legitimate in infinite dimension?** No two laws are compared. There is no density, no Cameron–Martin space and no window. The field with spectral measure $\rho_0$ and the field $F$ may have mutually singular laws, and usually do; this plays no role. The proof uses only an *independent sum* $F=F_1+F_2$ with $\operatorname{spec}(F_1)=c_1\rho_0$, $\operatorname{spec}(F_2)=\rho-c_1\rho_0\ge0$.

**Where does comparability enter?** Twice, once for each inequality.
- $c_1\rho_0\le\rho$ makes the decomposition possible: $F$ contains an independent summand $F_1$ with covariance $c_1\kappa_0\ge0$.
- $\rho\le c_2\rho_0$ gives $\rho-c_1\rho_0\le(1-\theta)\rho$, $\theta=c_1/c_2$. Hence the closed linear spans $\mathcal H$ of $F$ and $\mathcal H_2$ of $F_2$ have maximal correlation at most $r=\sqrt{1-\theta}<1$. So no event of $F_2$ can (almost) exclude an event of $F$.

**Is FKG applied to a field with nonnegative covariance?** Yes, to $F_1$ only, with $F_2=\varphi$ fixed. If $E$ is increasing in $F$, then $\{F_1+\varphi\in E\}$ is increasing in $F_1$. Pitt's theorem for the finite-dimensional marginals of $F_1$, followed by monotone limits, gives Lemma 3.1. No sign of $\kappa$ or of $\operatorname{Cov}(F_2)$ is used.

**Are the events increasing?** Yes. In Section 5 Lemma 4 is applied to $A^+(I_i)^c$, complements of increasing events; $A^-$ is only used in a union bound. In Section 7 it is applied to $\mathcal H_s,\mathcal X_s,\mathcal A_s$ and rectangle crossings of $\{F>0\}$, all increasing. The events are countable combinations of $\{F>0\text{ on }K\}$, as the definition requires.

**Uniformity in the scale.** Lemma 3.2 holds for all $A\in\sigma(F)$, $\Phi\in\sigma(F_2)$, also for events that depend on the whole plane. The bound $\eta(k,q,\theta)$ is a recursion in $k,q,\theta$ only. So there is nothing to lose in the limit of large windows.

**The exponent in Borell's inequality.** With $a=1-r$ and $a'=a/(a-1)$ one has $1-a'=1/(1-a)$, so $(1-a)/(1-a')=(1-a)^2=r^2$, which is the required condition. *Independent check:* Theorem 1(ii) of Chen–Dafnis–Paouris (arXiv:1306.2410) says: if a centred Gaussian vector $(X,Y)$ has covariance matrix $T\ge\operatorname{diag}(p_1T_{11},p_2T_{22})$, then
$\mathbb Ef(X)g(Y)\ge(\mathbb Ef(X)^{p_1})^{1/p_1}(\mathbb Eg(Y)^{p_2})^{1/p_2}$ for $f,g\ge0$. As $2|\mathbb E\xi\zeta|\le r(\mathbb E\xi^2+\mathbb E\zeta^2)$ for $\xi\in\mathcal H$, $\zeta\in\mathcal H_2$, the hypothesis holds with $p_1=p_2=1-r$. This is (3.2) in one line, without singular value decomposition and tensorization.

**Where the tool must fail (my remark).** Lemma 4 is *false* for every field without spectral mass near $0$. Take $\psi\ge0$, $\psi\not\equiv0$, a Schwartz function with $\hat\psi$ supported in $\{|\omega|<a\}$, where $\rho(\{|\omega|<a\})=0$. Then $\int\psi F=0$ a.s., so for a disc $A$ of generic radius the increasing events $\{\int_A\psi F>0\}$ and $\{\int_{A^c}\psi F>0\}$ have probability $\frac12$ and are disjoint. For the random plane wave it is explicit: $\oint_{|x|=r}F\,ds=2\pi rJ_0(r)F(0)$, so
$\{\oint_{|x|=1}F>0\}$ and $\{\oint_{|x|=3}F>0\}$ are disjoint. The hypotheses exclude this (Section 8 of the file: $\kappa_0\ge0$ forces $\rho_0(\{|\omega|<\epsilon\})\ge c\epsilon^2$). The case $b=2$ in Corollary 2(iii) shows the same: the density vanishes at $0$, and the correlation of two such averages tends to $-1$ (Section 5). So "$b>2$" is sharp for the method. For the plane wave any extension must use special events, not all increasing ones.

## 3. Which part of N093 is answered

The source (Section 1.1.3) and the sheet ask, for the whole class $(\rho1)$–$(\rho4)$ in every dimension $m\ge2$: (a) is $\operatorname{vol}(G_0)<\infty$ a.s.; (b) efficient tail estimates. The random plane wave is the most prominent example, but it is not the question itself.

The fields of Theorem 1 belong to this class: (S) contains $(\rho1)$–$(\rho3)$, and $(\rho4)$ holds because $0\in\operatorname{spt}\rho$ (Appendix C.2 of the source). This should be said (F6).

- **Answered:** (a) positively for $m=2$ and all fields with (S)+(C); (b) by polynomial upper bounds with unspecified exponents, for $m=2$, (S)+(C), the symmetries of the square and decay $|x|^{-\beta}$, $\beta>4$.
- **Not answered:** the random plane wave and all planar fields without spectral mass near $0$; spectral densities with a jump, for example the uniform density on a disc; $m\ge3$ (there the answer to (a) is negative for many fields); exact exponents.
- The literature status stays PARTIALLY SOLVED. "Our progress" may say: partial result, a positive answer to (a) for $m=2$ for a class of fields with sign-changing covariance.

## 4. Line-by-line check

**Section 3.** Checked completely (see Section 2). Further points: conditional probabilities given $F_2$ are computed by independence; the lattice form of the monotone class theorem gives closure under countable unions and intersections; approximation of $A$, $\Phi$ in measure by cylinder events is enough, because (3.2) for indicators is continuous in measure; the pairs $(X_i,Y_i)$ are independent since all variables are jointly Gaussian. In the proof of Lemma 4, $\Phi=\{W_j\ge w_j/2\}\in\sigma(F_2)$ and $E_{j+1}\in\sigma(F)$, as needed;
$\mathbb P(\Phi)\ge w_j/2$ uses $W_j\le1$. $\eta$ is decreasing in $k$ and increasing in $q$; both are used later. Remark 3.3 is correct and unused.

**(S) and the new remark after it.** If $\kappa_0\in L^1$, $\kappa_0\not\equiv0$, then $\rho_0$ has the continuous density $(2\pi)^{-2}\hat\kappa_0$, with value $(2\pi)^{-2}\int\kappa_0>0$ at $0$; so $\rho\le c_2\rho_0$ has no atoms and $\rho\ge c_1\rho_0\ge c\,d\omega$ near $0$. Correct.

**Section 4.** $\kappa\in C^8$, $F\in C^3$, Bulinskaya's lemma, finitely many sign changes on $S_n$: correct. $A^+(I)$ is an intersection of increasing events in annuli, because only finitely many components meet $S_n$. Lemma 4.1: the chord in $\operatorname{int}B_n$ and $\sigma\subset\mathcal E_n$ form a Jordan curve; the two sides of the chord contain $x_2$ and $x_4$; $D_2,D_4$ do not meet the curve. In (ii) the crosscut $\gamma_1\cup\text{chord}\cup\gamma_3$ of $B_N$ separates $y_2$ from $y_4$. Correct.

**Section 5.** No atoms give ergodicity. Severo's Theorem 1.1 (centred, stationary, ergodic, continuous; I: $\kappa\in C^8$; II: $(f(0),\nabla f(0))$ non-degenerate; III: $\hat\kappa$ has uniformly positive density near $0$) is quoted correctly and does not need $\kappa\ge0$; his Remark 1.3 says so. Under (S) $\rho$ may have a singular part near $0$. III is used only in his Lemma 2.5, to find $h\ge0$, $h(0)>0$, a Schwartz function in the Cameron–Martin space with $\operatorname{supp}\hat h\subset B_\delta$. Under (S) this still works: $d\omega=w\,d\rho$ on $B_\delta$ with
$0\le w\le1/c$, and $h$ is represented by $\hat h\,w\in L^2(\rho)$ (F3). Passage from $\{F\ge0\}$ to $\{F>0\}$: correct, since $\nabla F\ne0$ on $Z(F)$. Step 1, the continuity of $p(a,b)$ and $\lim_{b\downarrow a}p(a,b)\ge\frac12$ in Step 2: correct. Step 3: in the bad case all $m\le4$ arcs have $\mathbb P(A^+(I_i)^c)\ge\frac18$ and cover $S_n$ up to finitely many points, so $\varepsilon_n\ge\eta(4,\frac18,\theta)$, a constant independent of $n$; correct. Step 4 is a union bound. Level sets: correct,
simultaneously for all $a$. No symmetry and no decay is used.

**Section 6.** (i) $\kappa_0=c_N|x|^{N-1}K_{N-1}(|x|)>0$, eighth moment iff $N>5$. (ii) correct. (iii) $-\Delta e^{-|x|^2/2}=(2-|x|^2)e^{-|x|^2/2}$ in the plane, density $\frac1{2\pi}(b-2+|\omega|^2)e^{-|\omega|^2/2}$; the bounds for $g*g$ hold ($1+|\frac\omega2\pm v|^2\ge\max(1,|\omega|^2/8)$ for $|v|\le1$ is $(|\omega|-4)^2\ge0$). The band-limited example with density $\asymp(1-|\omega|)^{3/2}$ and the remark on jumps are correct.

**Section 7.** (7.1) follows from duality, the diagonal reflection and $F\sim-F$. Lemma 7.1: $\frac14\le\phi(\alpha)+2\mathbb P(\mathcal H_s(\alpha,\frac s2))$ gives $\frac1{16}$; five events. (7.2): $4\cdot(3+2)=20$ or $4\cdot(9+8)=68$ events. Lemma 7.2, case 1: the endpoints of consecutive paths are interlaced on the line, seven events give height $2s$. Case 2: with $a=\alpha_{2s/3}\le\frac s6$ both squares contain $B_{s/3}$, the segment $\{\frac s3\}\times[-a,a]$ corresponds to $[0,2a]$ in $\mathcal R$, $\alpha_s\le2a\le\frac s2$, and $\mathcal R\cup\mathcal R'$ has size
$\frac{4s}3\times s$. Lemma 7.3: (P2) at scale $t$ with $\alpha=s\in[\alpha_t,\frac t2]$; $A_s\subset[-t,t]\times[-\frac t2,\frac t2]$. Lemma 7.4: the annuli lie in $B_{T/2}$ at mutual distance $\ge s$; the event "crossing to $\{0\}\times[0,s]$, none to $\{0\}\times[s,\frac T2]$" excludes every circuit; the contradiction $\frac18\le\mathbb P<\frac18$ holds for $s\ge s_0(\kappa)$. Lemma 7.5: growth by the factor $2$ against $\alpha_u\le\frac u4$. Proof of (a): consecutive circuits meet because neither lies inside the other. Proof of (b): correct. All constants $\bar c_i,C_1,C_3$ depend on $\theta$ only; $s_0,s_1$ depend on $\kappa$.
I found no place where the FKG inequality is used in a quantitative form (square-root trick, or products over many scales) that Lemma 4 cannot replace: each application concerns a number of events that is bounded independently of the scale.

**Quasi-independence.** Corollary 1.2 of Beliaev–Muirhead–Rivera is quoted correctly: $f$ a.s. $C^2$, $(f(x),\nabla f(x),f(y),\nabla f(y))$ non-degenerate, $|\partial^\alpha\kappa|<c_1$ for $|\alpha|\le2$ between the two sets; bound $c_2|\mathcal F_1||\mathcal F_2|\max\int_{F_1\times F_2}|\kappa(x_1-x_2)|$; no sign condition; unions of square annuli are affine stratified sets. The bound is (area)$^2\times$ decay $=u^4v^{-\beta}$, so $\beta>4$ is needed here. In Lemma 7.4 it is used $J=J(\theta)$ times, in (b) along $\asymp\log R$ scales $\ge R^{1/2}$ with total error $\le C(\log R)^2R^{(4-\beta)/2}$. Correct.

## 5. Numerics (own code)

1. `tool_check.py`: stationary sequences with spectral density in $[c_1,c_2]$, $\theta=0.05,0.2,0.5$ (low mass at low frequencies, so that block sums are negatively correlated). $\sup\operatorname{corr}(\mathcal H,\mathcal H_2)^2=1-\theta$ is attained. The joint probabilities of $k\le4$ increasing events are smaller than the products (so FKG fails) and far above $\eta(k,q,\theta)$. Lemma 3.2 holds in all tested cases. The exponent $1/(1-r)$ is sharp in one dimension: for $A=\{X>a\}$, $\Phi=\{Y<-a\}$ the ratio of the logarithms is $0.76,0.84,0.92,0.97$ for $a=1,2,4,8$ ($r=0.5$).
2. `field_sim.py`: $\kappa=(b-|x|^2)e^{-|x|^2/2}$, $b=2.05,2.5,4$ ($\min\kappa/\kappa(0)=-0.13,-0.08,-0.03$) and the Bargmann–Fock field, scales $4\le s\le35$. Squares are crossed with probability $0.50$, $2\times1$ rectangles with probability $0.21$–$0.24$ at $s=4$ and $0.15$–$0.19$ at $s=35$ (percolation value $0.176$), circuits in annuli of ratio $8$ with probability about $0.04$–$0.05$ on all scales. $\mathbb P\{\text{extent of }G_0\ge R\}$ decays polynomially with local exponents $0.09$–$0.15$, close to $\frac5{48}$; the last ones are distorted by the finite window. Agrees with Theorem 3 also for sign-changing $\kappa$.
3. `limits_of_tool.py`: the correlation between $\int_{|x|<1.2L}\psi_LF$ and $\int_{|x|>1.2L}\psi_LF$, $\psi_L=e^{-|x|^2/2L^2}$. For $b=2$: $-0.51,-0.70,-0.81,-0.89,-0.94$ for $L=2,4,8,16,32$; for $b=2.05$ and $2.5$ it stays above $-0.53$ and $-0.10$.

## 6. Comparison with known results

| Work | Class | Relation |
|---|---|---|
| Alexander 1996, Theorem 3.4 | $\kappa\ge0$, $\kappa\to0$, $C^1$ | the case $\rho=\rho_0$, $\kappa_0\to0$ of Theorem 1 |
| Alexander 1996, Theorem 3.10, Conjecture 3.11 | $\kappa\to0$, density with a minorant that decays more slowly than exponentially, no sign condition | alternative: bounded or treelike. Theorem 1 excludes "treelike" for (S)+(C) |
| Beffara–Gayet 2017 ($\beta>325$), Beliaev–Muirhead ($\beta>16$), Rivera–Vanneuville 2019 ($\beta>4$), Muirhead–Vanneuville 2020 ($\beta>2$) | $\kappa\ge0$ or $q\ge0$, symmetries | the box-crossing property at level $0$; Theorem 3(a) removes $\kappa\ge0$ in favour of (C), with the $\beta$ of Rivera–Vanneuville |
| Köhler-Schindler–Tassion 2023 | positive association and symmetries | needs FKG |
| Muirhead–Rivera–Vanneuville 2023 | $D_4$-symmetric, $\kappa\to0$, no sign condition | only levels $\ell\ne0$; they state that level $0$ is not settled |
| Muirhead 2022 | additive planar fields, no sign condition | bounded; box-crossing iff the variances are equal. Disjoint from (S): the spectral measure lies on two lines |
| Beliaev–Muirhead–Wigman (Kostlan ensemble) | asymptotically nonnegative correlations | negative correlations vanish at large scales; different situation |
| Beffara–Gayet, *Percolation without FKG*, version 3 (June 2026) | Ising model at high temperature, lattice | no Gaussian field; level lines of smooth Gaussian fields are "beyond what we were able to do" |
| Vanneuville, personal communication 2024, reported in the same paper | sign of a Gaussian field, not necessarily positively associated | "a lower bound for the crossing probability of rectangles at all scales … under decay assumptions for the correlation kernel, though with conditions on the rate of decay that depend on the shape of the rectangle". **Possible overlap with Theorem 3(a); not mentioned by the constructor** |
| Severo 2024 | spectral density positive near $0$ | uniqueness, used here; he says that boundedness at level $0$ is known only for positively correlated fields |
| Vernotte 2024 (arXiv:2410.01453); Klausen–Kravitz 2026; Baldasso, July 2026 (arXiv:2607.13308) | lengths of crossings; lattice models in half-planes; abstract criterion with FKG as a hypothesis | no overlap |

*My audit of `nodal-domain-tail`.* The classes are disjoint and there is no contradiction: additive fields violate (S), and their covariance does not tend to $0$. There the exponent of $\operatorname{diam}(G_0)$ is exactly $0.1577…$; here only a polynomial upper bound with an unspecified exponent is claimed.

## 7. Novelty

Searches on 22 December 2026: arXiv (percolation of Gaussian fields; "without FKG", "positive association", "reverse hypercontractivity", "nodal lines", "Russo–Seymour–Welsh" since 2024; new papers of the authors above), 34 indexed works citing Muirhead–Rivera–Vanneuville, several web searches. The lists of works citing Severo's paper and Muirhead 2022 could not be loaded (rate limits).

- Lemma 4: every ingredient is known (Pitt; Borell; reverse Hölder for correlated Gaussian vectors), and Borell's inequality has been used for increasing events of Gaussian vectors by Keller–Mossel–Sen (arXiv:1206.1210). I found no earlier use of the decomposition with a maximal correlation bound as a substitute for FKG in percolation. **New as far as I can tell.**
- Theorem 1, Corollary 2: **new as far as I can tell.** I know of no earlier proof of boundedness at level $0$ for a smooth planar field with a sign-changing covariance that tends to $0$.
- Theorem 3: **new in print as far as I can tell**; Vanneuville's unpublished bound must be named.
- The problem is not trivialised: for $\theta$ close to $1$ a perturbative argument would do, but the result holds for every $\theta>0$ and for covariances with a deep negative part.

## 8. Required fixes (all minor)

- **F1 (credit).** In the header, Section 8, Section 9 and the sheet text: name Vanneuville's unpublished lower bound for crossing probabilities (quoted in Beffara–Gayet, version 3, "Related works") and write "we know of no earlier proof" instead of "these seem to be the first … known". Do not write on the sheet that the authors "withdraw an earlier claim"; it is enough that the Gaussian application is not part of version 3.
- **F2.** "Together with Proposition B … polynomial bounds on both sides" is not correct as it stands: the bound $1/(4R)$ of Proposition B(i) concerns *some* nodal domain that meets the unit disc, not $G_0$, and B(ii) is stated for isotropic fields with spectrum in an annulus. Either say this, or use Remark 1 of Section 10 below.
- **F3.** Add after the quotation of Severo's theorem: "his assumption III is used only in his Lemma 2.5, and there $\rho\ge c\,d\omega$ near $0$ is sufficient." (Not needed on the sheet, where $\rho$ has a density near $0$.)
- **F4.** Sheet, "Proof in brief": the sentence "So the conditional probability of $A$ given $F_2$ cannot be small on a set of positive probability" is false (it can be small on a set of small probability). Replace it by: "So on every event of $F_2$ whose probability is bounded below, the conditional probability of $A$ given $F_2$ is bounded below on average."
- **F5.** "For $\rho=\rho_0$, (3) is Alexander's theorem": add "if $k\to0$" (his Theorem 3.4 assumes it).
- **F6.** State that the fields satisfy $(\rho1)$–$(\rho4)$, so that (3) and (4) concern the class of the question.
- **F7.** References: Borell, Pitt and Mossel et al. are "quoted from memory". The statements used are correct; cite for (3.2) also W.-K. Chen, N. Dafnis, G. Paouris, *Improved Hölder and reverse Hölder inequalities for Gaussian random vectors*, arXiv:1306.2410, Theorem 1(ii) (checked), which contains it. The two-function form on the discrete cube is Corollary 3.3 of Mossel–O'Donnell–Regev–Steif–Sudakov (checked).
- **F8 (recording).** Harmonize with `nodal-domain-tail`: "the only known class" there and "still open" in its sheet text must be adapted; see Section 9. The statements on `nodal-half-plane` and `nodal-slit-plane` in Section 8 of the file were not audited here and must not enter the sheet before their own audits.

## 9. Wording I would accept on the sheet

```latex
\begin{quote}
\textbf{Partial result on (a) and (b) for $m=2$: fields whose covariance may change sign and tends to $0$.}

Let $F$ be a centred stationary Gaussian field on $\R^2$ with covariance $k$ and spectral measure $\rho$. Assume that $\int|\lambda|^8d\rho<\infty$, that $\rho$ has no atoms, that near $0$ it has a density bounded below by a positive constant, and that
\[
c_1\rho_0\le\rho\le c_2\rho_0\qquad(0<c_1\le c_2<\infty)
\]
for some finite measure $\rho_0$ whose Fourier transform is nonnegative on $\R^2$. Such fields satisfy $(\rho1)$--$(\rho4)$.
\begin{itemize}
\item[(3)] Almost surely all nodal domains and all level lines of $F$ are bounded; in particular $\P\{\operatorname{vol}(G_0)<\infty\}=1$. Nothing is assumed about the sign of $k$, about symmetries or about a rate of decay. Examples: every $\rho$ with a density between $c(1+|\lambda|^2)^{-N}$ and $C(1+|\lambda|^2)^{-N}$, $N>5$; the covariance $k(x)=(b-|x|^2)e^{-|x|^2/2}$ for every $b>2$; $h+\varepsilon M$ for every $\varepsilon>0$, where $h$ has a bounded, compactly supported spectral density and $M$ is an independent field with spectral density $(1+|\lambda|^2)^{-6}$.
\item[(4)] If moreover the law of $F$ is invariant under the symmetries of the square, the derivatives of $k$ of order $\le2$ tend to $0$, and $|k(x)|\le C|x|^{-\beta}$ for some $\beta>4$, then the box-crossing property holds at level $0$, and there are $c',C'>0$ with $\P\{\operatorname{diam}(G_0)>R\}\le C'R^{-c'}$ and $\P\{\operatorname{vol}(G_0)>t\}\le C't^{-c'/2}$. This applies to $k(x)=(b-|x|^2)e^{-|x|^2/2}$, $b>2$.
\end{itemize}
If $k\ge0$ and $k\to0$, then (3) is Alexander's theorem. The assumptions force spectral mass near $0$; so the random plane wave is not covered, and neither are spectral densities with a jump, for example the uniform density on a disc.
\end{quote}

\noindent\emph{Proof in brief.} Write $F=F_1+F_2$ with independent $F_1,F_2$ and spectral measures $c_1\rho_0$ and $\rho-c_1\rho_0\le(1-c_1/c_2)\rho$.
\begin{itemize}
\item \emph{Conditional positive association.} Given $F_2$, $F$ is a field with nonnegative covariance plus a fixed function. So by Pitt's theorem the FKG inequality holds for the conditional law.
\item \emph{Reverse hypercontractivity.} The correlation between linear functionals of $F$ and of $F_2$ is at most $r=(1-c_1/c_2)^{1/2}<1$. By Borell's inequality $\P(A\cap\Phi)\ge(\P(A)\P(\Phi))^{1/(1-r)}$ for all events $A$ of $F$ and $\Phi$ of $F_2$. So on every event of $F_2$ whose probability is bounded below, the conditional probability of $A$ given $F_2$ is bounded below on average. It follows that $j$ increasing events of probability $\ge q$ occur together with probability $\ge\eta(j,q,c_1/c_2)>0$, at every scale.
\item \emph{(3).} Zhang's four-arm argument needs only this. The four arcs of a large circle are chosen by continuity, so no symmetry is used. The unbounded components of $\{F>0\}$ are unique by a theorem of Severo \cite{Sev24}, which does not assume positive correlations.
\item \emph{(4).} Tassion's box-crossing argument \cite{Tas16} glues, on every scale, a bounded number of events of probability bounded below. Distant regions are asymptotically independent by \cite{BMR20}.
\end{itemize}

\noindent\emph{Novelty and credit.} We know of no earlier proof that the nodal domains are bounded for a smooth planar field whose covariance changes sign and tends to $0$. Box-crossing estimates without positive association are known for additive fields \cite{Mui22} and for the Ising model at high temperature (Beffara and Gayet \cite{BG26}, June 2026; they describe level lines of smooth Gaussian fields as beyond their method). The same paper reports an unpublished result of H.~Vanneuville (2024): lower bounds for crossing probabilities at all scales for the sign of a Gaussian field that need not be positively associated, under decay conditions that depend on the shape of the rectangle. The ingredients (Pitt, Borell, Zhang, Tassion, Severo) are known; the substitute for the FKG inequality is new as far as we can tell.
```

**Harmonization of the two targets.** If both are recorded: (i) in the text of `nodal-domain-tail` replace the last paragraph ("Still open in general …") by: "Still open: part (a), and upper bounds for the tail, for planar fields without spectral mass near $0$, in particular for the random plane wave; the exact exponents for all planar fields whose covariance tends to $0$; additive fields with different variances."
(ii) In "Previous results", title of the bullet "$m=2$, sign-changing covariance that tends to $0$: open": keep it as the state of the literature and add "(see Section 3 for a partial result)". (iii) "What remains" (b): "the exact exponents for planar covariances that tend to $0$, and upper bounds outside the classes of items (1) and (4)."

## 10. Optional remarks (mine; not part of the claim, not needed for the verdict)

1. *Lower bound for $G_0$ itself.* Under (S) alone, for every $\varepsilon>0$, $\mathbb P\{\operatorname{diam}(G_0)>R\}\ge c_\varepsilon R^{-1-\varepsilon}$ and $\mathbb P\{\operatorname{vol}(G_0)>t\}\ge c_\varepsilon t^{-1-\varepsilon}$. The proof of Proposition B(ii) of `nodal-domain-tail` applies word for word. It uses isotropy and the annulus only for two things. First, the vector $(F(z_i),\nabla F(z_i))_{i\le N}$ must be non-degenerate for distinct points: here an exponential polynomial $\sum_i(c_i+\sqrt{-1}\langle v_i,\omega\rangle)e^{\sqrt{-1}\langle z_i,\omega\rangle}$ that vanishes $\rho$-a.e. vanishes on a disc, hence everywhere, so all coefficients are $0$.
Second, a large square must be crossed with probability $\ge\frac12$ in one of the two directions: this holds for every stationary field by duality. All moments of $\|F\|_{C^2}$ on a square are finite since $F\in C^3$. With this remark the sentence in F2 becomes true.
2. For the sheet the statement that the tool fails for the plane wave (Section 2, last paragraph) may be worth one line, because it shows why the plane wave needs a different idea.

Completed on Tuesday 22 December 2026, COMPLETION_TIME PT.
