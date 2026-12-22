Curated by Paata Ivanisvili

# Hostile audit A3 — N187: `constructor_A3.md` (weighted form up to a double logarithm)

Audited file: `constructor_A3.md`, md5 `7a198a087fa26c591d9c6aeedb9b3358` (as in `MAIN_READY_3.txt`), with the results it uses from `constructor_A.md` and `constructor_A2.md` (both audited). I did not read `blind_statements_C.md` or a reconstruction of A3. I had read `blind_reconstruction_A.md` and `blind_reconstruction_B.md` before, when I recorded parts A and A2; remark R1 uses one theorem of the former. Work: 22 December 2026, 00:22–01:11 PT.

## 0. Verdicts

| Item | Verdict |
|---|---|
| (2.1)–(2.3), Lemma 2.1 (growth), Lemma 2.2 (cross terms) | **VALID** |
| Section 3 (coarse groups), Lemma 3.1, Lemma 4.1 | **VALID** |
| **Theorem 9**: one weight $w_N$ for all sets of $N$ points, bound $C(1+\log(1+\log N))^4$ | **VALID** |
| §6, remarks | $N=1$, origin of the loss, numerics: correct; the last remark is marked as heuristic by the constructor and was not checked |
| §§1, 7, 10 (relation to the question) | VALID WITH FIXES (F1) |
| Novelty | new as far as I can tell |

I found no error. Two improvements come almost for free (§5 below): the exponent $4$ can be replaced by $\frac12$, and one weight serves for all $N$.

## 1. Fixes

None of them touches the statement or the proof.

**F1 (wording; "Status", §7, §10).** The text calls the weight "the first form of the question on the sheet" and "the main formulation of the sheet". The source does not mention weights. It asks for "a perturbation of the inner product of $H$", and this is answered by Theorem 5 of part A2 with an absolute constant. Since 22 December the sheet states the question with a general inner product and calls the weighted form a refinement. So Theorem 9 is a partial result on this refinement; it does not change the status of N187. In §10 remove "(constructor, audit pending)" and use the wording of §6 below.

**F2 (credits, §8).** Theorem 9 rests on Theorem 1 of part A and Theorem 6 of part A2. Refer to the credits there (errata sections of the two files). A reference for weights with double exponential decay that are analytic in a strip: H. Takahasi, M. Mori, *Double exponential formulas for numerical integration*, Publ. Res. Inst. Math. Sci. 9 (1974), 721–741.

**F3 (exponent, recommended).** State the bound with the exponent $\frac12$ and refer to `blind_reconstruction_A.md`, Theorem 1 with $C_1(B)=C(1+\log B)^{1/2}$ (R1 below).

## 2. Line by line

*(2.1)–(2.3).* With $s=|x-\frac12|$: $\varphi\le1+e^{-4A}\le2$ for $s\le1$; $\varphi\ge e^{2A(s-1)}=C_0Ne^{2A(s-3/2)}$; $\mathrm{Re}\cosh(u+iv)=\cosh u\cos v$ and $2A|t|\le\frac\pi3$. ✓.

*Lemma 2.1(a).* Borwein–Erdélyi on $[\frac14,\frac34]$ with $\delta=\frac14$, then Turán's lemma with $|J|=\frac12$, $|J'|=s+\frac14$: factor $(8e(s+\frac14))^{n-1}$. ✓. *(b).* $g$ has exponents $\sigma\le0$, so $|e^{i\sigma z}|\le1$ in the lower half-plane; $g(z)(z-i)^{-m}$ is bounded and analytic there; $\log|z-i|$ is the Poisson integral of its boundary values in $\{\mathrm{Im}\,z<0\}$. So $\log|g(x-i\tau)|$ is at most the Poisson integral of $\log|g|$. With $1+|t-\frac12|\le(1+|x-\frac12|)(1+|t-x|)$ the constant is $C_1'=\exp\frac1\pi\int\frac{\log(1+|r|)}{1+r^2}dr=2.53$ for every $\tau\le1$. No factor depends on $\tau$ or on the degrees. ✓.

*Lemma 2.2.* $v\bar u=e^{-iDx}gh$ on $\mathbb R$, with exponents $\xi-\mu'\le0$ in $g$ and $\mu''-\xi\le0$ in $h$; so the shift is downwards for both, and $|e^{-iD(x-i\tau)}|=e^{-D\tau}$. ✓. The shift is allowed: $|w_0|\le e^{-\varphi/2}$ in the strip, and $g,h$ grow polynomially. ✓. For $s\ge\frac32$: $\log(1+s)\le\log\frac52+\frac25(s-\frac32)$, hence $(n'+n'')\log(\Gamma_1(1+s))\le N\log(\frac52\Gamma_1)(1+2(s-\frac32))\le\frac14\varphi$ if $C_0\ge4\log(\frac52\Gamma_1)$ (numerically $C_0\ge20$). ✓. $C_2'$ does not depend on $C_0$. ✓. Part outside $3I=\{s\le\frac32\}$: at most $\frac{16}{3C_0}e^{-3C_0N/4}$. ✓. The hypothesis $n'+n''\le N$ is used exactly here.

*Section 3.* (3.1) is Theorem 6 with $\varepsilon=\frac12$, $J=I$, $I^{1/2}=I_2$, and $w\ge e^{-2}$ on $I_2$. Only the norms $\|v_c\|_{L^2(I)}$ are used; no bound for $\|v_c\|_w$ is claimed. ✓. (3.2): there are at most $N$ fine groups, so $\sum_c2C_4'A(n_c+A)\le2C_4'(AN+A^2N)$. ✓.

*Lemma 3.1.* Fine groups in different components have disjoint intervals $\mathcal B_c,\mathcal B_{c'}$, neighbours or not; so $D\ge r_c+r_{c'}$. The first term of Lemma 2.2 is at most $e^{(n_c+n_{c'})(\log C_2'-C_4'/2)}e^{-C_4'A}\le(C_0N)^{-20}$, and $e^{-t/8}\le t^{-20}$ for $t\ge1200$. Cauchy–Schwarz over at most $N$ groups and (3.1) for $v$ and $u$. ✓.

*Lemma 4.1.* Transfer from $L^2(I_2)$ to $L^2(w)$ with $\|f\|_{L^2(I_2)}\le e\|f\|_w$; the constant $2$ in (B3) is $(\frac32)^{1/2}\frac43=1.63\le2$. ✓.

*Section 5.* $\Gamma=1+\Delta$ with $\|\Delta\|\le(C_0N)^{-17}$; $|(1+t)^{-1/2}-1|\le|t|$ on $[-\frac12,\frac12]$; $\tilde u_a$ is orthonormal; (5.1). ✓. $\psi''<0$, and $1+\log K_j\le8+\log(1+\ell_j/\nu_j)$; Jensen's inequality with the weights $\nu_j/N$. ✓. Absorption in $(H(\Xi),\langle\cdot,\cdot\rangle_w)$. ✓. The weight depends only on $N$. ✓.

*Order of the constants.* $C_1',C_2',C_4'$ do not depend on $C_0$; $C_0$ is chosen last. ✓. *Edge cases.* $N=1$; one group; coinciding points; $\Xi$ with arbitrarily large gaps: no change is needed. ✓.

## 3. The points named by the constructor (§9)

1. Poisson majorization: correct, no dependence on $\tau$. 2. Sign of the shift and growth against $\varphi/4$: correct. 3. (3.1) on $I$ only: correct. 4. Groups that are not neighbours: correct. 5. Concavity: correct. 6. Order of the constants: correct.

## 4. Numerics (evidence only)

*Cross terms* (`weight_check.py`). $s(D)=\sup|\int_{3I}v\bar uw_N|$ over unit vectors of $L^2(I)$, ball arithmetic. For two clusters $1+1$, $3+3$, $6+2$, $8+8$ and for random sets $5+5$ the decay in $D$ is at least as fast as $e^{-\pi D/(6A)}$, and the prefactor grows geometrically with $n'+n''$, as in Lemma 2.2. Example ($8+8$, $N=64$, $A=6.24$): $s=2.6\cdot10^6$, $2.3\cdot10^5$, $1.3\cdot10^3$, $1.3\cdot10^{-2}$, $7\cdot10^{-12}$ for $D=22,44,89,178,356$. The large values for small $D$ show that a distance of order $A(n'+n'')$ is needed with this weight.

*Angles* (constructor's §6). For $\mathcal P_{n-1}$ and $e^{8inx}\mathcal P_{n-1}$ I get in $L^2(3I)$ the cosines $0.203,0.350,0.629,0.912,0.9989$ for $n=4,8,16,32,64$, and in $L^2(w_{2n})$ with $A=\log8n$: $5.9\cdot10^{-3},2.0\cdot10^{-3},2.1\cdot10^{-4},1.1\cdot10^{-5},7.5\cdot10^{-8}$. This confirms the constructor's values.

*Bases* (`weighted_basis.py`). For 12 sets with $N=12$–$32$ (the sets of `code_audit_A2/hard_examples_sets.py`), smallest $\max_j\sup_I|u_j|$ found by descent for orthonormal bases of $H(\Xi)$:

| $\Xi$ | $N$ | fine groups | coarse groups | found in $L^2(w_N)$ | found in $L^2(3I)$ | random basis, $L^2(w_N)$ |
|---|---|---|---|---|---|---|
| two clusters $8+8$, distance 200 | 16 | 2 | 2 | 0.61 | 0.50 | 1.44 |
| two clusters $8+8$, distance 128 | 16 | 2 | 2 | 0.58 | 0.50 | 1.44 |
| $0$, $2^i$ with multiplicity $2^i/40$, $i\le9$ | 26 | 6 | 3 | 0.65 | 0.52 | 1.59 |
| $0$, $2^i$ with multiplicity $2^i/20$, $i\le8$ | 26 | 5 | 1 | 0.63 | 0.53 | 1.56 |
| self-similar, $2^4$ points, ratio $2.2$ | 16 | 16 | 2 | 0.73 | 0.59 | 2.03 |
| self-similar, $2^5$ points, ratio $2.2$ | 32 | 32 | 4 | 0.73 | 0.59 | 2.12 |
| self-similar, $2^4$ points, ratio $3$ | 16 | 16 | 8 | 0.73 | 0.58 | 1.79 |
| random, mean gap 24 | 16 | 9 | 4 | 0.74 | 0.60 | 1.96 |
| random, mean gap 24 | 32 | 13 | 3 | 0.76 | 0.64 | 2.01 |
| progression, step 28 | 24 | 24 | 1 | 0.73 | 0.59 | 1.91 |
| progression, step 22 | 24 | 24 | 1 | 0.73 | 0.59 | 1.90 |
| gaps from $10^{-7}$ to $1300$ | 12 | 5 | 3 | 0.74 | 0.58 | 1.62 |

Here $A=\log4N$, the fine groups are those of the recipe of part A2 with $\varepsilon=\frac12$, and the radius of the intervals $\mathcal B_c$ is $A(n_c+A)$. The values in $L^2(w_N)$ are larger than those in $L^2(3I)$ by a factor of about $1.2$, because $w_N\le1$ is smaller than $1$; they do not grow with $N$ or with the number of groups. The union of the bases of the fine groups is already almost orthonormal in $L^2(w_N)$ (smallest eigenvalue of its Gram matrix at least $0.99$).

*Universal weight of R2* (`universal_weight.py`). The inequalities used for $q$ hold with room on a grid, and for the clusters $1+1$, $2+2$, $4+4$, $8+1$ the cross terms at $D=640$ are $7\cdot10^{-17}$, $2\cdot10^{-15}$, $1\cdot10^{-12}$, $3\cdot10^{-12}$, far below the bound of R2.

## 5. Remarks of the auditor (own, short proofs, not audited)

**R1 (exponent $\frac12$).** `blind_reconstruction_A.md` proves Theorem 1 of part A with $C_1(B)=C(1+\log B)^{1/2}$. So Lemma 4.1 holds with $C(1+\log K_j)^{1/2}$. In §5 replace $\psi$ by the concave function $1+\log(1+t)$:
$$\frac1N\sum_a\sup_I|f_a|^2\le C\sum_j\frac{\nu_j}N\Bigl(1+\log\Bigl(1+\frac{\ell_j}{\nu_j}\Bigr)\Bigr)\le C\bigl(1+\log(1+CA^2)\bigr).$$
Hence Theorem 9 holds with $\sup_I|u_j|\le C(1+\log(1+\log N))^{1/2}$.

**R2 (one weight for all $N$).** Let $q(s)=(\frac94-s^2)^{-1}$ and
$$w_*(x)=\exp\bigl(-e^{q(x-1/2)}\bigr)\mathbf 1_{3I}(x),\qquad\text{so}\quad e^{-9/4}\mathbf 1_{I_2}\le w_*\le\mathbf 1_{3I}\quad(q\le\tfrac45\text{ on }I_2).$$
*Claim: for this weight, which depends neither on $N$ nor on $\Xi$, every multiset $\Xi$ of $N$ points has a basis of $H(\Xi)$, orthonormal in $L^2(w_*)$, with $\sup_I|u_j|\le C(1+\log(1+\log N))^{1/2}$.*

*Cross terms.* Let $\Xi',\Xi'',n',n'',D,v,u$ be as in Lemma 2.2, without the condition $n'+n''\le N$, and $\omega(D)=D/(144\log^2(2+D))$. Then $|\int v\bar uw_*|\le C^{n'+n''}e^{-\omega(D)}\|v\|_{L^2(I)}\|u\|_{L^2(I)}$. *Proof.* Write $s=x-\frac12$, $d=\frac32-|s|$ and $y(s)=\frac1{36}(\frac94-s^2)^2$. As $\frac94-s^2=d(3-d)\in[\frac32d,3d]$, we have $\frac1{16}d^2\le y\le\frac14d^2$, $y\le1$ and $|y'|\le1$. Let $0\le t\le y(s)$ and $p=\frac32\mp s\ge d$. The number $(p\pm it)^{-1}$ has real part at least $\frac1p-\frac{t^2}{p^3}\ge\frac1p-\frac d{16}$ and imaginary part at most $\frac t{p^2}\le\frac14$ in modulus. Since $q(z)=\frac13\bigl((\frac32-z)^{-1}+(\frac32+z)^{-1}\bigr)$, we get $\mathrm{Re}\,q(s-it)\ge q(s)-\frac1{16}$ and $|\mathrm{Im}\,q(s-it)|\le\frac16$, so $\mathrm{Re}\,e^{q(s-it)}\ge\frac12e^{q(s)}$. Therefore the integrand, continued analytically as in Lemma 2.2, tends to $0$ at the end points of $3I$ in the region $0\le t\le y(s)$, and the integral over $3I$ equals the integral over the curve $s-iy(s)$. On this curve $|e^{-iDz}|=e^{-Dy(s)}$, and $|gh|\le C^{n'+n''}$ by Lemma 2.1 with $\tau=y(s)$. There remains the factor $\exp(-\frac1{16}Dd^2-\frac12e^{1/(3d)})$, because $q\ge\frac1{3d}$. If $d\ge(3\log(2+D))^{-1}$, the first term is at least $\omega(D)$; otherwise the second is at least $\frac12(2+D)\ge\omega(D)$. $\square$

*Conclusion.* Let $A=\log(C_0N)$ and $r_c=C_4''(n_c+A)\log^2(2+n_c+A)$. If $C_4''$ is a large absolute constant, then $D\ge r_c+r_{c'}$ implies $\omega(D)\ge C'(n_c+n_{c'}+2A)$ with $C'$ as large as needed. So Lemma 3.1 holds for $w_*$, and (3.2) becomes $\sum_j\ell_j\le CA^3N$. The rest of the proof, with R1, does not change. $\square$

**R3 (what is left).** The loss comes only from fine groups whose distance, divided by their size, lies between a constant and a power of $\log N$. Two observations may help to remove it.
 - At such distances the entanglement of large groups is a boundary effect. Two clusters of size $n$ at distance $Kn$ have an angle in $L^2(3I)$ that tends to $0$ as $n\to\infty$. But the projection of a normalized Legendre function of one cluster on the other one is at most $0.5(Kn)^{-1/2}$ on $I$ (computed for $K=4,8,16$, $n\le128$; `boundary_effect.py`).
 - If $y\in H(\Xi_c)$, $\|y\|_w=1$, has all but a part $\theta$ of its mass outside $I_2$, then $\sup_I|y|^2\le2e^2\theta n_c$ by (B5). So functions that live near the end points of $3I$ do no harm on $I$.

What remains is the interaction of functions of one group that reach the end points with the groups at relative distance $2^s$, $1\le2^s\le(\log N)^C$. If it is estimated by absolute values, every $s$ contributes about the same amount. So the number of the $s$, about $\log\log N$, is lost again. This agrees with the constructor's remark in §6 that an argument of the type of Carleson's theorem seems to be needed. All this is heuristic.

## 6. Match with the sheet, and accepted wording

Theorem 9 concerns the weighted form on the sheet ("our refinement; the source does not mention weights"). Accepted text, to be inserted before "What remains open" (exponent $\frac12$ if the reconstruction confirms it, otherwise $4$; test-compiled in a copy of the sheet, no overfull boxes):

```latex
\smallskip\noindent\textbf{Theorem E (weighted form up to a double logarithm).} \emph{For every $N\ge1$ there is a weight $w_N$, depending only on $N$, with
$e^{-2}\mathbf 1_I\le w_N\le\mathbf 1_{3I}$, such that for every multiset $\Xi$ of $N$ real numbers $H(\Xi)$ has a basis $u_1,\dots,u_N$, orthonormal in
$L^2(w_N)$, with $\sup_I|u_j|\le C(1+\log(1+\log N))^{1/2}$ for all $j$. One can take
$w_N(x)=\exp\bigl(-2e^{-2A}\cosh(2A(x-\frac12))\bigr)\mathbf 1_{3I}(x)$ with $A=\log(C_0N)$ and an absolute constant $C_0$.}

\smallskip\noindent\emph{Idea.} The weight is analytic in a strip of width about $1/\log N$ and decays doubly exponentially. A shift of the line of
integration shows that groups of $n$ and $n'$ frequencies are orthogonal in $L^2(w_N)$, up to a power of $1/N$, if their distance is at least
$C\log N\,(n+n'+\log N)$. So the groups of Theorem~B can be united to larger ones that are almost orthogonal and whose diameters have sum at most
$CN\log^2N$. Theorem~C with $k=1$ costs a factor $(1+\log K)^{1/2}$ in a group with $K$ times as much length as points; on average over the groups
this is a double logarithm.
```

In "What remains open" replace the sentence with Theorem C by: "Theorem E gives this up to the factor $(1+\log(1+\log N))^{1/2}$." In the header line replace "One refinement stays open: an inner product given by a \emph{weight} for all frequency sets." by "For an inner product given by a \emph{weight} (our refinement) the bound holds for all frequency sets up to a power of $\log\log N$; a bound without loss is open."

## 7. Literature and novelty

No result on the weighted form for general frequency sets was found (searches of 21–22 December 2026 for parts A and A2, and two further web searches for this part: weights of double exponential decay, change of density for spans of exponentials). For clusters of at most $R$ frequencies and a fixed smooth positive weight there are two unrefereed preprints of December 2026 (DOI 10.5281/zenodo.24810800 and 10.5281/zenodo.24891084), with bounds that depend on $R$. Recent work on changes of density and sampling (arXiv:2611.10402, arXiv:2612.13781) does not give bounded bases. **Verdict: Theorem 9 is new as far as I can tell.** The method (analytic weight, shift of the contour) is standard.

## 8. Files

`code_audit_A3/`: `weight_check.py/.txt`, `weighted_basis.py/.txt`, `universal_weight.py/.txt`, `boundary_effect.py/.txt`. They use modules of `code_audit_A/` and `code_audit_A2/`.
