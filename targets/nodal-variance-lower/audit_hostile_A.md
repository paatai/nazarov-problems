Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target nodal-variance-lower, problems N096, N088, N225 Q2)

Audited file: `constructor_A.md`, md5 ec43f563a9c4ebbf84c6d77e02f50cb8 (checked, equal to `MAIN_READY.txt`). Work: 21:47–22:31 PT, 21 December 2026. Read besides it: the sheets N096, N088, N225, the blocks N088, N096, N225 and leads L2–L4 of `catalog/recheck/sweep2_C2.md`, and third-party papers (in /tmp only). No `blind_*` file and no `constructor_A2.md` was opened; the statements were taken from `constructor_A.md`.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 3.1 (no chaos of odd order, none of order 2) | **VALID** | known; for the component count itself it is in print (G1) |
| Theorem 1 | **VALID** | constant sharp (test in §1); the group-averaged part of the inequality is known (G1) |
| Theorem 2, first part, all $n\ge2$, all $s>0$ | **VALID** | the proof gives $C=1$ (even $0.074$) |
| Theorem 2, asymptotics for fixed $s$ | **VALID** | constant $\frac1{16\pi^2}$ confirmed analytically and numerically |
| Corollary 3 (i), (ii) | **VALID** as conditional statements | one sentence on measurability and on $N\le n^2$ is missing (G3) |
| Proposition 5.1 (sanity check, nodal length) | **VALID** | three quoted decimals are slightly off (G4); the citation needs the erratum (G6) |
| Numbers in 5.2 | reproduced independently within $1.6$ standard errors | evidence only |
| Novelty statement (§6) | **needs FIXES G1, G2** | |
| Worth on the sheets | **remark only (conditional)** for N096 and N088; **nothing** for N225 Q2 | no unconditional statement on $\operatorname{Var}N$ is obtained |

**Overall: VALID WITH FIXES (all fixes concern credit and presentation).** No fatal error found.

## 1. Line-by-line check

*Setting.* With $\langle u,v\rangle=\frac{2n+1}{4\pi}\int uv$ the reproducing kernel is $P_n(x\cdot y)$, so $f_n$ is standard Gaussian in $(\mathcal H_n,\langle\cdot,\cdot\rangle)$, has unit variance at each point, and $|Z_s|^2=s^2$. Correct.

*Lemma 3.1.* Odd orders: $F(-u)=F(u)$. Order 2: $J_2F=\langle Mu,u\rangle-\operatorname{tr}M$ with $M$ symmetric and commuting with $SO(3)$; $\mathcal H_n$ is irreducible over $\mathbb R$ for $n\ge1$, the eigenspaces of a symmetric $M$ are invariant, so $M=\beta I$. (Only this uses irreducibility; no statement about the commutant is needed, because $M$ is symmetric.) $\|J_2F\|^2=\mathbb E[F\,J_2F]=\beta\,\mathbb E[F(u/|u|)(|u|^2-D)]=\beta\,\mathbb EF\cdot\mathbb E(|u|^2-D)=0$ by independence of $|u|$ and $u/|u|$. So scale invariance removes exactly the radial part of order 2, and rotation invariance the rest. Correct. The order-4 part is *not* removed (for $n\ge3$), as it must be.

*Theorem 1.* Law of $f_n+v$: $\rho_v\gamma$, $\|\rho_v\|_{L^2(\gamma)}=e^{|v|^2/2}$; $\mathbb E[F\rho_{gw}]=\mathbb EF(f_n+gw)=\mathbb EF(g(g^{-1}f_n+w))=\mathbb EF(f_n+w)$: the direction of the action is right and in any case irrelevant (Haar measure is invariant under inversion). $\mathbb E[h_k(v)h_k(v')]=\langle v,v'\rangle^k/k!$; $J_k$ commutes with the Bochner integral; $\|J_kZ\|^2=\int\langle w,gw\rangle^k/k!\,dg$ by invariance of the inner product. $D_F(w)=\sum_{k\ge4,\,even}\mathbb E[J_kFJ_kZ]$, then Cauchy–Schwarz. All terms are $\ge0$, so sum and integral may be exchanged. The denominator is positive because $\cosh t-1-t^2/2>0$ for $t\ne0$ and the integrand is continuous and positive at $g=1$. Correct.

*An exact test of the constant (mine).* Let $F=h_4:=\frac1{4\pi}\int H_4(f_n)d\sigma$. It is not scale invariant, but the proof uses only $J_kF=0$ for $k=2$ and odd $k$. Here $D_F(Z_s)=\frac{s^4}2\int_{-1}^1P_n^4dt$ and $\operatorname{Var}F=24\cdot\frac12\int_{-1}^1P_n^4dt$, and the right side of (1.1) is $\operatorname{Var}F\cdot(1-O(s^4))$. So (1.1) becomes an equality as $s\to0$; no factor is lost.

*A shorter form for zonal shifts (mine).* Since $\langle u,gZ_s\rangle=s\,u(ge)$, the function $Z$ of the proof is $Z=e^{-s^2/2}\frac1{4\pi}\int_{\mathbb S^2}e^{sf_n(x)}d\sigma(x)$, so $D_F(s)=\operatorname{Cov}\bigl(F(f_n),\,e^{-s^2/2}\tfrac1{4\pi}\int e^{sf_n}d\sigma\bigr)$. The covariance of $e^{sf_n(x)-s^2/2}$ and $e^{sf_n(y)-s^2/2}$ is $e^{s^2P_n(x\cdot y)}-1$, which gives $\Theta_n(s)$ without any integral over $SO(3)$. This confirms the kernel and the factor $\frac12$ independently. It also shows what the hypothesis of Corollary 3 means: $N$ must be correlated with this one explicit functional.

*Theorem 2.* $\langle Z_s,gZ_s\rangle=s^2P_n(e\cdot ge)$, $e\cdot ge$ uniform on $[-1,1]$ (Archimedes), hence the factor $\frac12$. $(2j+4)!\ge24(2j)!$. Bernstein's inequality is Szegő, Theorem 7.3.3 (checked). The integral bound gives $\Theta_n(s)\le\frac{s^8e^{s^2}}{48n^2}\bigl(1+\frac4\pi\log\frac{\pi n}2\bigr)\le0.074\,s^8e^{s^2}\frac{\log n}{n^2}$ for all $n\ge2$ and **all** $s>0$; nothing in it depends on the size of $s$. Asymptotics: Szegő, Theorem 8.21.13 (checked, with $k(\theta)=(\frac12\pi\sin\theta)^{-1/2}$, $\gamma=-\frac\pi4$), $\cos^4$ has mean $\frac38$, $\int d\theta/\sin\theta=2\log n+O(1)$; $\int P_n^4=\frac3{\pi^2}\frac{\log n}{n^2}+O(n^{-2})$, which agrees with the known $\operatorname{Var}\int H_4(f_n)d\sigma\sim576\,n^{-2}\log n$. The terms $y^6e^{|y|}/720$ contribute $O_s(n^{-2})$ because $\int P_n^6=O(n^{-2})$. Correct.

*Corollary 3.* (i) $n^2\cdot n^{-2\varepsilon}/(C(\varepsilon\log n)^4n^\varepsilon\log n)=n^{2-3\varepsilon-o(1)}\ge n^{2-4\varepsilon}$, uniformly in $s$. (ii) $n^2(c\log n)^2/\log n$. Correct. (i) is of interest only for $\varepsilon<\frac12$.

*Proposition 5.1.* Re-derived: mean of $e^{-a/2}(1+\frac b4-\frac{b^2}{64})$, $\int b=2\int a$, mean values $\frac38,\frac14,\frac32$ (times $A^2$), total $-\frac1{128}A^2$, $D_{\mathcal L}(s)\sim-\frac{s^4\log n}{16\sqrt2\pi n}$, quotient $\frac1{32}\log n$. Correct (numerical slope of $nD_{\mathcal L}(1)$ in $\log n$ between $1000$ and $4000$: $-0.01408$; predicted $-0.01407$).

## 2. Required fixes

**G1 (credit, important).** The text says: "New as far as we can tell: averaging the shift over the group and removing the chaos of order 2". The first half is known. E. Abbe, J. M. Pereira, A. Singer, *Estimation in the group action channel*, IEEE ISIT 2018, 561–565, arXiv:1801.04366, Theorem III.2 ("Chapman–Robbins for orbits"), is the Hammersley–Chapman–Robbins inequality for a Gaussian vector, with the shifted law replaced by its average over a compact group; Lemma III.3 there computes the leading term $\frac1{d!}\|\int(gw)^{\otimes d}dg\|^2=\frac1{d!}\int\langle w,gw\rangle^ddg$ of the $\chi^2$-divergence from $\mathbb E[\rho_v\rho_{v'}]=e^{\langle v,v'\rangle}$. The same is in E. Abbe, T. Bendory, W. Leeb, J. M. Pereira, N. Sharon, A. Singer, arXiv:1710.02793v3, Theorem III.5. For $x=0$, the Haar measure, and $F$ in place of the estimator (their proof does not change), this is Theorem 1 without the removal of the order 2, that is with $\int(e^{\langle w,gw\rangle}-1)dg$ in the denominator. The removal of the orders 1 and 2 for functionals invariant under rotations and scaling is Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076, Corollary 2.18; their Corollaries 2.19 and 2.20(v) state it for Betti numbers of $\{f_n=0\}$, so for $N$ itself. New as far as I can tell are only the *combination* of the two, the evaluation for zonal $w$, and the use for $N$.

**G2 (wrong attribution).** Beliaev–McAuley–Muirhead (Probab. Math. Phys. 3 (2022)) do not use the Chapman–Robbins inequality. They change the field slightly (by a nearly constant Cameron–Martin function; for the plane wave by a factor), bound the *total variation* distance, and get the lower bound for the fluctuations from a lemma of Chatterjee and a second-moment estimate (Section 2.3 "Outline of the method" and Section 3; checked in arXiv:1908.10708). In this project the Chapman–Robbins form with one shift is in item (9) of the sheet N225.

**G3 (one sentence missing).** "$N\le n^2$ (Courant), so $N$ is an invariant functional" needs two more facts. (a) *Measurability:* the set $\{(u,x):u(x)=0\}$ is semialgebraic, so by Hardt's theorem $\mathcal H_n\setminus\{0\}$ is a finite union of semialgebraic sets on which $N$ is constant; hence $N$ is Borel. (Or: $N$ is locally constant on the open set of $u$ with regular nodal set, whose complement is a null set for the laws of $f_n$ and $f_n+w$.) (b) *The bound:* Courant gives at most $n^2+1$ nodal *domains*; every component of $\{u=0\}$ contains a closed curve (the nodal set is a finite graph without endpoints or isolated points), so $N\le\#\{\text{domains}\}-1\le n^2$ for every $u\ne0$.

**G4 (cosmetic).** In 5.1 the values for $n=200,1000,4000$ are $0.0642$, $0.1042$, $0.1410$ (two independent quadratures), not $0.065,0.105,0.142$. In §6, "which makes the bound $n^2/\log n$ times larger" is true only for both steps together, compared with one shift: averaging gives a factor of order $n$, removing the order 2 another factor of order $n/\log n$.

**G5 (scope, to be said where the result is quoted).** The hypothesis of Corollary 3 is a *sufficient* condition; it is open, and no unconditional bound for $\operatorname{Var}N(f_n)$ follows. The reduction is also close to a direct one: letting $s\to0$, or by the Cauchy–Schwarz inequality alone, $\operatorname{Var}N\ge\operatorname{Cov}(N,h)^2/\operatorname{Var}h$ with $h=\int H_4(f_n)d\sigma$ and $\operatorname{Var}h\sim576\,n^{-2}\log n$ (D. Marinucci, M. Rossi, I. Wigman, Ann. Inst. H. Poincaré Probab. Stat. 56 (2020), 374–390; checked in arXiv:1705.05747), so "$|\operatorname{Cov}(N,h)|\ge n^{-\varepsilon}$" would do as well. What Theorem 2 adds is that this covariance may be replaced by the change of the mean under one *deterministic* shift, which has a geometric meaning. This should be mentioned for a fair picture.

**G6 (citation, version).** In 5.1 the variance of the nodal length is quoted from I. Wigman, Comm. Math. Phys. 298 (2010), 787–831. The published Theorem 1.1 has the constant $\frac{65}{32}$, which is wrong; the value $\frac1{32}$ is in the erratum, Comm. Math. Phys. 309 (2012), 293–294 (arXiv:0907.1648v3). Cite the erratum too. (The block N088 of `sweep2_C2.md` has the same incomplete reference.)

*Other cited theorems, checked against the source:* Szegő 7.3.3 and 8.21.13; arXiv:2512.17076, Corollary 2.18 (hypotheses: compact group, irreducible real orthogonal representation, $E(\gamma)$ square integrable, invariance under the group and under $\gamma\mapsto t\gamma$: all satisfied); Courant's theorem (see G3).

## 3. Worth on the sheets

* **N096.** Goal (b) ("$\operatorname{Var}N(f_n)\gtrsim n^\sigma$ with an explicit, larger $\sigma$") is *not* reached; the unconditional lower bound stays that of Nazarov–Sodin (2020), with a small unquantified $\sigma$. The result is a **remark**: the lower half of the conjecture would follow from a statement about the mean. Label: *conditional on X*, with X = "for every $\varepsilon\in(0,\frac12)$ and all large $n$ there is $s$ with $0<s^2\le\varepsilon\log n$ and $|D_n(s)|\ge n^{-\varepsilon}$".
* **N088.** Only the remark that $|D_n(s)|\ge c\log n$ for one fixed $s$ would disprove the exact form (a). The line "No progress yet" should stay (or: "no progress; one conditional remark").
* **N225 Q2.** Nothing. The argument needs a compact group acting irreducibly; for the plane wave in a disc neither the count nor the Cameron–Martin space has this symmetry. The file says so itself.
* The inequality (1.1) is unconditional and may be of use for other functionals; the test on the nodal length (exact order and constant) is a good argument for it.

## 4. Numerical checks (evidence only; `code_audit_A/`)

* `check_kernel.py`: $\sup\Theta_n(s)n^2/(s^8e^{s^2}\log n)=0.021$ over $n\in\{2,\dots,12,20,\dots,4000\}$, $0<s\le12$ (attained at $n=2$, $s\to0$); $n^2\int P_n^4-\frac3{\pi^2}\log n$ converges ($0.807$ at $n=4000$); $\int\langle w,gw\rangle^2dg=\frac{s^4}{2n+1}$; Bernstein's inequality; Proposition 5.1.
* `check_thm1.py`, part A: $n=2$, $\mathcal H_2=$ traceless symmetric $3\times3$ matrices, three invariant functionals, nine shifts $w$ (zonal and not), $1.5\cdot10^6$ samples: (1.1) holds in all cases. Part B: $F=N$, $n=3,\dots,10$, $s\le3$: no violation; $N\le n^2$ always.
* `check_identity.py`: $\mathbb E[F(Z-1)]=\mathbb EF(f_n+w)-\mathbb EF(f_n)$ for $n=2$ ($s=2.5$: $0.030\pm0.003$ and $0.0283\pm0.0006$) and for $F=N$, $n=6,10$; $\operatorname{Var}Z=\int e^{\langle w,gw\rangle}dg-1$ and its part of order 2, $\frac{s^4}{2(2n+1)}$, agree with the simulation.
* `check_n20.py`: $n=20$, 12000 samples, other code than the constructor's: $D_n(3)=-0.61\pm0.08$, $D_n(3.5)=-1.12\pm0.08$, $D_n(4)=-1.67\pm0.08$, $\frac1{24}\operatorname{Cov}(N,\frac1{4\pi}\int H_4)=-0.0115\pm0.0006$, $\operatorname{Var}N/n^2=0.120$. The file has $-0.56\pm0.06$, $-0.96\pm0.06$, $-1.53\pm0.06$, $-0.0117\pm0.0004$. At $n=20$ the lower bound of Theorem 1 for these $s$ is at most $0.15$, while $\operatorname{Var}N\approx48$.

## 5. Literature and novelty

*Read:* arXiv:1801.04366 (full text), arXiv:2512.17076 (Section 2), arXiv:1908.10708 (Sections 2.3 and 3), Nazarov–Sodin 2020 (Sections 1, 2). *Web searches:* variance lower bounds for nodal component counts 2025–26; shifts averaged over $SO(3)$ and the fourth chaos; Chapman–Robbins inequality with group averages; topological functionals of random waves; the two theorems of Szegő. No improvement of the lower bound $n^\sigma$ and no inequality of the form (1.1) for random waves was found.

*Novelty verdict.* Lemma 3.1: **known**. The group-averaged Chapman–Robbins inequality: **known** (2017/2018, statistics of group actions). Theorem 1 (with the order 2 removed), Theorem 2 and Corollary 3: **new as far as I can tell**, of low technical novelty (Cauchy–Schwarz against an explicit test function); as an observation about the sheet N096 it is worth a remark.

## 6. Wording that I accept on the sheets

**N096**, at the end of "Our progress" (the main label of the sheet does not change):

```latex
\noindent\emph{Remark: a sufficient condition for the lower half of the conjecture (conditional; no new unconditional lower bound).}
Let $P_n$ be the Legendre polynomial, $e\in\mathbb S^2$, and for $s>0$ let
$D_n(s)=\mathbb E N\bigl(f_n+sP_n(\langle\cdot,e\rangle)\bigr)-\mathbb E N(f_n)$. There is an absolute constant $C$ with
\[
\operatorname{Var}N(f_n)\ \ge\ \frac{n^2\,D_n(s)^2}{C\,s^8e^{s^2}\log n}\qquad(n\ge2,\ s>0).
\]
So if for every $\varepsilon\in(0,\frac12)$ and all large $n$ there is $s>0$ with $s^2\le\varepsilon\log n$ and
$|D_n(s)|\ge n^{-\varepsilon}$, then $\operatorname{Var}N(f_n)\ge n^{2-4\varepsilon}$ for all large $n$. This condition concerns only the
\emph{mean} number of components after adding one fixed zonal harmonic of small energy. It is open, so goal (b) is not reached; the best
unconditional lower bound is still that of \cite{NS20}. (Monte Carlo for $n=20$: $D_n(4)\approx-1.6$.)
\emph{Proof in brief.} The Cameron--Martin formula and the Cauchy--Schwarz inequality for the shift averaged over $SO(3)$ (the
Chapman--Robbins inequality for orbits, Abbe--Pereira--Singer 2018). The terms of order $1$, $2$ and $3$ in the Wiener chaos expansion drop
out, because $N(f_n)$ is invariant under rotations and under multiplication by constants (Gass--Marinucci--Peccati--Pistolato--Stecconi 2025,
for the orders $1$ and $2$), and $\int_{-1}^1P_n^4\,dt=O(n^{-2}\log n)$.
```

**N088**, in "Previous results" or as a remark under "Our progress: No progress yet":

```latex
\emph{Conditional remark.} With $D_n(s)$ as in the remark on problem N096: if $|D_n(s)|\ge c\log n$ for some fixed $s,c>0$ and all large $n$,
then $\operatorname{Var}N(f_n)\ge c'n^2\log n$, and the exact form (a) would fail by a logarithmic factor. Whether this holds is open.
```

**N225**: no entry.

*Not acceptable:* "lower bound $n^{2-4\varepsilon}$" without the hypothesis in the same sentence; "partial result" for goal (b); "new inequality" without the credit in G1.
