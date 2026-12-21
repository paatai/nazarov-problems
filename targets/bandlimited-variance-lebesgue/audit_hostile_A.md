Curated by Paata Ivanisvili

# Hostile audit A — target `bandlimited-variance-lebesgue` (N094, follow-up to item (9))

Audited file: `constructor_A.md`, md5 at start 1d2e9fb440c6cd7f61aa50d3ca15d4d3 (428 lines); code `code_A/tail_check_s2.py`
(md5 a280010e5f855da6da5f2999756f596b) with `code_A/tail_check_s2_output.txt` (md5 3b89ca3cc5880a56c02e9e0b7687d4ca).
md5 at end (12:18 PT): 1d2e9fb440c6cd7f61aa50d3ca15d4d3, unchanged.

**Verdict: VALID WITH FIXES.** (L1), (L2) and (L3) hold on every closed manifold, for every smooth $V$ and every $0\le\alpha<1$, with
the band of the sheet ($\alpha^2T^2\le\mu_j\le T^2$, so negative eigenvalues are excluded at $\alpha=0$). (L3) is no longer
conditional: (V1) is the first bound of item (9), verified by the coordinator at 11:32 PT (`bandlimited-variance-upper/AUDIT.md`).
Every step of §§2–5 of `constructor_A.md` was checked line by line; I found no gap. The required fixes F1–F6 are all in the proposed
sheet text (§8 of the constructor's file): a theorem number and a simpler hypothesis check for the local Weyl law (Seeley is not
needed), a wrong multiplier in the proof in brief, a dangling sentence about the blind reconstruction, the credit for the $L^2$
bound and for (L1), one word in the statement, and the bibliography.
Literature: (L1) is KNOWN (classical; exact sources in §4), and (L3) is NEW AS FAR AS WE CAN TELL.

## 1. Per-claim table

| # | Claim (constructor's label) | Verdict | Notes |
|---|---|---|---|
| L0 | Lemma 2.1: $K_T=\chi_{\lambda_+}-\chi^<_{\lambda_-}$, both conventions at $\alpha=0$ | holds | $s\mapsto(s+c)^{1/2}$ is increasing on $[-c,\infty)$; $\mu_j<0\iff\nu_j<c^{1/2}$. The sheet's band at $\alpha=0$ is convention (ii); the formula $\lambda_-=(\alpha^2T^2+c)^{1/2}$ covers it with no special case. |
| A | Sharp local Weyl law for $Q=(P+c)^{1/2}$; (A1) $W_k\le C(1+k)^{m-1}$, (A2), (A3) | holds; **citation fixed (F1)** | [Hor68, Theorem 1.1] applies verbatim to the second-order operator $P+c=-\Delta_g+V+c$ (formally positive: $(Pu,u)\ge(u,u)$). With $t=\nu^2$ it gives $\chi^<_\nu(x,x)=k_m\nu^m+O(\nu^{m-1})$ uniformly, hence (A1)–(A3). Theorem B (Seeley) is correct but not needed. |
| L-FPS | Lemma 3.1, finite propagation speed for $\cos(tQ)$ by the energy method | holds | Balls of radius $\le r_0\le\operatorname{inj}/2$ have smooth boundary; moving-domain formula, Green's formula, $|u_t\partial_\nu u|\le\frac12(u_t^2+|\nabla u|^2)$, $W\ge1$. Smoothness of $u$ from (A2) and elliptic regularity. |
| L-M | Lemma 3.2: $\hat g_{\lambda,r}$ supported in $|t|\le r/2$; $|m_\lambda-g_{\lambda,r}|\le C_N(1+r|\tau-\lambda|)^{-N}$ on $\tau\ge0$ | holds | The proof gives the constant $2C_N$ (rename; R2). Evenness of $m_\lambda=\mathbf 1_{[-\lambda,\lambda]}$ is essential (see F2). |
| L-S | Lemma 3.3: kernel of $g_{\lambda,r}(Q)$ continuous, zero for $d(x,y)>r/2$ | holds | Weak form via Fubini ($\int|\hat g|<\infty$, Bessel), then pointwise by continuity. The choice $R=\min(d(x,y_0)-\eta,r_0)>r/2$ checked, including the strict inequality $d(z,y_0)>\eta$ for $z\in B(x,R)$. |
| L-T | Prop. 3.4: $\int_{d(x,y)>r/2}|\chi_\lambda(x,y)|^2dV(y)\le C_1\lambda^{m-1}/r$, $1/\lambda\le r\le r_0$ | holds; classical | Window step $\sup_{[k,k+1)}(1+r|\tau-\lambda|)^{-1}\le2(1+r|k-\lambda|)^{-1}$ verified for all $r\le1$ (two cases, $|k-\lambda|\le1$ and $>1$). Tail $k>2\lambda$ needs $r\lambda\ge1$, used. Same bound: [Hor69, Theorem 6.1, (6.2)] at $\alpha=0$ with $\sigma=1$ from [Hor68, Theorem 1.1] (§4). |
| L1 | Thm 4.1, Cor. 4.2: $\sup_x\int|K_T(x,y)|dV(y)\le CT^{(m-1)/2}$, $T\ge1$ | holds; KNOWN | Dyadic bookkeeping checked: $s_k\in[2/\lambda,r_0]$, $s_K>r_0/2$, $A_\infty\subset\{d>r_0/2\}$, ratio $2^{(m-1)/2}>1$. Stated in [Seeg91, p. 472] (§4). |
| LW | Lemma 4.4: $K_T(x,x)=k_m(1-\alpha^m)T^m+O(T^{m-1})$ uniformly | holds | Agrees with [BV] Lemma 2.4(d); the numerics in §5 match $(1-\alpha^2)/(4\pi)$ on $\mathbb T^2$ with a potential. |
| L2 | Cor. 4.3: $\iint|\tilde K_T|\le CT^{-(m+1)/2}$, $T\ge T_1$ | holds | $\iint|\tilde K_T|\le(\min_xK_T(x,x))^{-1}\operatorname{vol}(M)\sup_x\int|K_T(x,\cdot)|$. |
| L3 | Cor. 5.1: $\operatorname{Var}N,\operatorname{Var}\Omega\le CT^{(3m-1)/2}$ | holds (unconditional now) | (V1) of the sheet plus (L2). $\operatorname{Var}\Omega\le2\operatorname{Var}N+b^2/2$. The first bound also holds for $\Omega$, so the statement keeps "bounds" (F5). |
| Lit | (L1) classical; (L3) new | agree, with corrected sources | §4. The constructor's description of [Hor69] ("via the wave equation") is wrong: that paper works with the resolvent (R4). |
| Num | $\mathbb S^2$ tail ratio and $\Lambda(\lambda)/\lambda^{1/2}$ bounded | reproduced; extended | Output reproduced identically. Independent checks on $\mathbb S^2$, $\mathbb S^3$ and on $\mathbb T^2$ with a potential that has 4 negative eigenvalues, with negative controls (§5). |

## 2. Line-by-line findings

Numbers in brackets are line numbers of `constructor_A.md`.

**The constructor's §7 list.**
1. *Theorem A with a potential* [74–92, 287–289]. [Hor68] (read; see §4) states in the introduction the hypotheses: $\Omega$ a
   paracompact $C^\infty$ manifold, $P$ an elliptic differential operator with $C^\infty$ coefficients, *formally positive*,
   $(Pu,u)\ge c(u,u)$ on $C_0^\infty$ with $c>0$, $(u,v)=\int u\bar v\,dx$ for a positive $C^\infty$ density; $\tilde P$ a self-adjoint
   extension with lower bound $c$; $e(x,y,\lambda)$ its spectral function (kernel of $E_\lambda$); $R(x,\lambda)=e(x,x,\lambda)-(2\pi)^{-n}\lambda^{n/m}\int_{B_x}d\xi$,
   $B_x=\{\xi\in T^*_x:p(\xi)<1\}$. **Theorem 1.1:** on every compact subset of $\Omega$, $R(x,\lambda)=O(\lambda^{(n-1)/m})$ uniformly. Here
   $n=\dim M$ (the sheet's $m$), the order is $2$, $\Omega=M$ is compact, $dx=dV$, $p(x,\xi)=|\xi|^2_{g(x)}$, and $P+c\ge1$. The extension is unique
   on a closed manifold, and $E_\lambda$ is normalized left-continuous (stated in [Hor69]), so $e(x,x,\nu^2)=\chi^<_\nu(x,x)$. This gives (A3)
   for $\chi^<$, then for $\chi$ by right limits, and (A1)–(A2) as in [94–100]. No pseudodifferential calculus is needed. The
   constructor's route (first-order version for $Q$, plus Seeley) is also correct. [Hor68] proves Theorem 1.1 exactly that way: in
   the proof of Theorem 5.1 it sets $A=\tilde P^{1/m}$ "(Seeley [14])" and applies Theorem 4.4. But the sheet should cite the
   statement it uses (F1).
2. *Lemma 3.1* [112–127]. Correct. The derivative of $\int_{B(x_0,R-s)}F$ is $\int\partial_sF-\int_{\partial B}F\,d\sigma$ (radius decreasing at
   unit speed, geodesic polar coordinates; radii $<\operatorname{inj}$). $E'(s)\le0$, $E(0)=0$, $E\ge0$, so $E\equiv0$ on $[0,R)$ and $u_t=0$ on
   $B(x_0,R-s)$. $W\ge0$ is used for $E\ge0$ and in the boundary term. In Lemma 3.3 only balls of radius $R\le r_0$ are used, so the
   reduction "when $d(x_0,y_0)$ is large" is handled by $R=\min(\cdot,r_0)$ and needs no global argument.
3. *Lemma 3.3* [143–152]. $\hat g_{\lambda,r}(t)=2t^{-1}\sin(\lambda t)\hat\rho(t/r)$ is bounded and supported in $|t|\le r/2$. Evenness gives
   $g(\tau)=(2\pi)^{-1}\int\hat g(t)\cos(t\tau)dt$, so only $\cos(tQ)$ enters; $e^{itQ}$ would not do, since the half-wave group has no
   finite propagation speed. Fubini is justified by $\int|\hat g|<\infty$ and $\sum_j|\langle f,\varphi_j\rangle\langle h,\varphi_j\rangle|\le\|f\|\|h\|$.
   The identity $\iint G\,h\,f=\sum_jg(\nu_j)\langle f,\varphi_j\rangle\langle h,\varphi_j\rangle$ uses uniform convergence of the kernel series ([102–106]).
   Weak vanishing on $B(x_0,\eta)\times B(y_0,\eta)$ plus continuity gives $G(x_0,y_0)=0$. Correct.
4. *Prop. 3.4* [154–164]. Both cautions hold: the window step needs $r\le1$, and I checked it for every $r\le1$ (for $|k-\lambda|\le1$
   the left side is $\ge1\ge\frac{1+r}{2}$; otherwise the difference is $\ge\frac{1-r}2$). The tail $k>2\lambda$ needs $r\lambda\ge1$
   ($N=m+1$, $\sum_{k>2\lambda}k^{m-1-2N}\lesssim\lambda^{m-2N}$). Parseval is applied to a uniformly convergent orthonormal expansion with
   square-summable coefficients. Correct.
5. *Theorem 4.1* [168–180]. Correct as stated in the table; the case $\lambda<2/r_0$ is trivial.
6. *Endpoints* [66–72, 182–193]. $\chi^<_\lambda=\chi_{\lambda'}$ for $\lambda'$ just below $\lambda$; $\chi^<_\lambda=0$ when no $\nu_j<\lambda$ (the text
   says "if $\lambda\le1$"; the empty-max case $1<\lambda\le\nu_1$ is the same; R3). Finitely many negative $\mu_j$: they have
   $\nu_j\in[1,c^{1/2})$ and are removed by $\chi^<_{c^{1/2}}$ in convention (ii), whose diagonal is $O(1)$. Correct.
7. *(L3)* [214–221]. Uses (V1) exactly as on the sheet (normalized kernel, every smooth $V$, every $\alpha<1$). (V1) is now verified,
   so the status "conditional on (V1)" [5–7, 20–21, 54, 218–220] is outdated (R1).

**Further points.**
- [11–12, 79–87] The detour through Theorem B is unnecessary (F1).
- [46] The ledger writes $\mathbf 1_{[0,\lambda]}$ while Lemma 3.2 uses $m_\lambda=\mathbf 1_{[-\lambda,\lambda]}$. On $\tau\ge0$ they agree, so the file is
  fine, but the proposed sheet text [327–328] says "smoothing $\mathbf 1_{[0,\lambda]}$". As written that is false: $\mathbf 1_{[0,\lambda]}*\rho_r$ is
  not even, $g(Q)$ then involves $e^{itQ}$, and its kernel is not supported in $d\le r/2$. On the spectrum it differs from the even
  version by $\int_{r\nu}^{r(\nu+\lambda)}\rho$, which is of order one for $\nu\lesssim1/r$ (F2).
- [326–327] "the difference of two spectral projectors $\chi_\lambda$ of $Q$, at $\lambda=(T^2+c)^{1/2}$ and $\lambda=(\alpha^2T^2+c)^{1/2}$": the lower
  projector must be onto $[0,\lambda_-)$ (strict, as in Lemma 2.1), since the band contains $\mu_j=\alpha^2T^2$. This does not affect the
  bound, but the sheet text should be exact (F2).
- [329] "The remainder is a rapidly decreasing sum over windows of length $1/r$ around $\lambda$" is imprecise (F2).
- [330] "$\sum_{k\le\nu_j<k+1}\varphi_j(x)^2\lesssim k^{m-1}$": true (since $W_0=0$), but $(1+k)^{m-1}$ is the safe form (F2).
- [336–347] The constructor's credit proposal attributes to [CT91] "(Riesz means of every order $\delta\ge0$)" from the zbMATH review
  only. It also does not credit Hörmander's $L^2$ bound, which is Prop. 3.4 (F4).
- [300–389] §8 does not touch the sentence on the blind reconstruction (sheet lines 356–358). Its last clause ("on $\mathbb S^m$ it derives the
  summation formula by orthogonality") refers to the sphere sentence that §8(b) deletes (F3).
- [311] "The same bound holds" (singular) drops the verified Ω-version of the first bound (F5).
- [376–389] `\bibitem{See67}` becomes uncited after F1; `\bibitem{Hor69}`, `\bibitem{Seeg91}` are needed for F4 (F6).
- [254–257] "[Hö69] ... the origin of the kernel estimates for Riesz means via the wave equation": inaccurate. [Hor69] uses the
  Stieltjes transform (resolvent) and a pseudodifferential parametrix (its introduction, read). Its data are now checked (§4) (R4).
- [282] "(L1) KNOWN (classical: [Hö68]+[Sog02] method; [CT91] per review)": correct conclusion; exact sources now in §4.

## 3. Required fixes

All fixes concern the proposed sheet text; the mathematics of `constructor_A.md` needs no change. Exact replacement text for every
fix is in §6.

- **F1 (local Weyl law: theorem number and hypothesis check).** In the proof in brief, cite `\cite[Theorem~1.1]{Hor68}` for the
  second-order operator $-\Delta_g+V+c$, and delete "(for $Q$, a pseudodifferential operator by \cite{See67})". Theorem 1.1 needs only
  an elliptic, formally positive differential operator, which $-\Delta_g+V+c\ge1$ is. The unit-window bound follows with $t=\nu^2$.
- **F2 (the multiplier).** Smooth the *even* indicator $\mathbf 1_{[-\lambda,\lambda]}$, so that $g(Q)=(2\pi)^{-1}\int\hat g(t)\cos(tQ)\,dt$. State the
  remainder as $|\mathbf 1_{[0,\lambda]}-g|\le C_N(1+r|\tau-\lambda|)^{-N}$ on the spectrum. Write the window bound as $\lesssim(1+k)^{m-1}$. Make
  the lower projector strict, onto $[0,\lambda_-)$.
- **F3 (blind-reconstruction sentence, sheet lines 356–358).** Restrict it to the first bound of (9) and delete the clause about the
  summation formula on $\mathbb S^m$, which no longer has an antecedent. The coordinator adds a sentence on this target's blind
  reconstruction once it is audited.
- **F4 (credit).** Credit the $L^2$ bound to [Hor69, Theorem 6.1] with the remainder of [Hor68, Theorem 1.1]. State that (L1) is
  in print in [Seeg91, p. 472]. Describe [CT91] neutrally, since the primary source has not been read. Keep [Gro14] and [Lif] for
  $\mathbb S^2$ and lattice balls. Say that our proof follows [Sog02, §3]. In the list of new results, replace "the bound $T^{-m/2}$ for
  the $L^1$ norm of the normalized kernel from the local Weyl law" by "the resulting bound $T^{(3m-1)/2}$ on every closed manifold".
  Also delete "on spheres" after "the exponent of (9)" (constructor's §8(c), accepted).
- **F5 (statement).** Keep "The same bounds hold for $\operatorname{Var}\Omega(f_T)$" (plural): $\operatorname{Var}\Omega\le2\operatorname{Var}N+b^2/2$ gives the
  first bound for Ω as well. That bound is verified, and the old sheet states it.
- **F6 (bibliography).** Delete `\bibitem{Sze}`: after the edits there is no `\cite{Sze}` (now only at lines 351, 352, 453, all
  removed). Do not add `See67`. Add `Hor68`, `Hor69`, `Sog02`, `Seeg91` with the checked data of §6(j). `\cite{Gro14}`, `\cite{Lif}`,
  `\cite{CT91}` remain cited.

The constructor's proposals for the paragraph after the statement, "What remains", the header and the audit-record line
(§8(a) second half, (d), (e), (f)) are accepted unchanged.

## 4. Literature and credit

**(1) The sharp local Weyl law with a potential: readable source and theorem number.**
- [Hor68] L. Hörmander, The spectral function of an elliptic operator, Acta Math. 121 (1968), 193–218. The publisher's PDF was
  blocked from here (script challenge). I read a full text extraction obtained through a web search tool and a second rendering of
  the same paper. Both were copied to /tmp; the theorem statements agree in both. Content used:
  - introduction: the hypotheses quoted in §2 item 1, and **Theorem 1.1**, $R(x,\lambda)=O(\lambda^{(n-1)/m})$ uniformly on compact sets;
  - §4: Theorem 4.4, the first-order pseudodifferential version, near the diagonal;
  - §5: **Theorem 5.1**, differential operators near the diagonal and off it. Its proof sets $A=\tilde P^{1/m}$ "(Seeley [14])" and says
    "In particular, we have proved Theorem 1.1". The text then says: "Theorem 5.1 allows us to apply Theorems 6.1–6.4 in
    Hörmander [8]", where [8] is [Hor69].
- Conclusion: for the sheet, `\cite[Theorem~1.1]{Hor68}` applied to $-\Delta_g+V+c$ is the exact citation. Seeley's theorem enters only
  inside Hörmander's proof. Seeley's paper itself was not opened; after F1 nothing on the sheet depends on it. The constructor's
  alternative citations ([SZ02], [Sog17]) are not needed.

**(2) (L1) at $\delta=0$: KNOWN.**
- **[Hor69]** L. Hörmander, On the Riesz means of spectral functions and eigenfunction expansions for elliptic differential operators,
  Some Recent Advances in the Basic Sciences, Vol. 2 (Proc. Annual Sci. Conf., Belfer Grad. School Sci., Yeshiva Univ., New York,
  1965–1966), Yeshiva Univ., New York, 1969, 155–202, MR0257589. The data agree in two independent reference lists that give the MR
  number and in a third listing. The English original is not online. I read the Russian translation, Matematika 12:5 (1968),
  91–130 (PDF from the Russian mathematical portal, text layer, 40 pages; in /tmp only). The numbering matches the references in
  [Hor68] ("Theorem 5.3 in [8]" is the localization theorem; "Theorems 6.1 and 6.2" give the $L^p$ localization theorem).
  - Theorem 5.3, hypothesis (5.9): $|e_j(x,x;t)-(2\pi)^{-n}\int_{p(x,\xi)<t}d\xi|\le Ct^{(n-\sigma)/m}$, $x\in K$, $t>1$, with $0<\sigma\le1$.
  - **Theorem 6.1, (6.2):** if $x\in K$ and $f(y)=0$ for $|x-y|<r<1$ ($y$ in the chart $\omega$), then
    $|e^\alpha(x,f;t)|\le Ct^{n/2m}(1+rt^{1/m})^{-\sigma/2-\operatorname{Re}\alpha}\|f\|$ for $\operatorname{Re}\alpha>0$ or $\alpha=0$.
  - With $\alpha=0$ and $\sigma=1$ (supplied by [Hor68, Theorem 1.1]), duality gives
    $\int_{|x-y|\ge r}|e(x,y;\lambda^m)|^2dy\le C\lambda^n(1+r\lambda)^{-1}\le C\lambda^{n-1}/r$. That is Prop. 3.4 (chart distance and geodesic
    distance are comparable; finitely many charts).
  - I found no statement of the $L^1$ bound at $\delta=0$ in [Hor69] (introduction and the statements of Theorems 5.2, 5.3, 6.1–6.4,
    7.1, 7.2 read). Its $L^1$-type results (Theorems 6.3, 6.4) interpolate between the pointwise bound (5.11) at $p=1$ and (6.2) at
    $p=2$, and need $\operatorname{Re}\alpha>n-\sigma$ at $p=1$. Its §7 treats lattice points and multiple Fourier series (Landau, Stein).
- **[Seeg91]** A. Seeger, Endpoint estimates for multiplier transformations on compact manifolds, Indiana Univ. Math. J. 40 (1991),
  no. 2, 471–533 (read). p. 472, for $A$ the square root of a second-order positive elliptic operator, $S^\lambda_t=(1-A/t)^\lambda_+$,
  $\lambda(p)=d|1/p-1/2|-1/2$: "Using arguments in Christ and Sogge [9] one can show that for $1\le p\le p_0$ and large $t>0$ the operator
  norm $\|S_t^\lambda\|_{p-p}$ is uniformly bounded if $\lambda>\lambda(p)$, bounded by $c\log t$ if $\lambda=\lambda(p)$ and bounded by
  $c\,t^{\lambda(p)-\lambda}$ if $0\le\lambda<\lambda(p)$." At $p=1$, $\lambda=0$ this is $\|\mathbf 1_{[0,t)}(A)\|_{1\to1}\le ct^{(d-1)/2}$. Since
  $\|\cdot\|_{1\to1}$ of a symmetric kernel is $\sup_x\int|K(x,y)|dy$, this is (L1) for $A=Q$, up to the endpoint convention. This is
  an exact citation of (L1) in print (a statement with the method indicated).
- **[CT91]** Colzani–Travaglini, J. Funct. Anal. 96 (1991). Primary source still NOT read: the publisher's page gave 307/403, the
  repository has no full text, and the preprint mirror and archive services were blocked or rate-limited. Its zbMATH review (via the
  constructor) says that Theorems 1–2 give sharp $L^1$ and $L^\infty$ norm estimates of Riesz means. I cannot confirm that $\delta=0$ is
  included. The sheet should cite it neutrally (F4).
- **[Sog02]** (method; read): §3 proves $L^1$ bounds for Riesz means of order $\delta>(n-1)/2$ on manifolds with boundary, from finite
  propagation speed and unit-band bounds. The constructor's §§3–4 are this argument at $\delta=0$ on a closed manifold. Their proof is
  independent of [Hor69] (wave equation in place of the resolvent).
- Credit for (L1): classical. The $L^2$ bound is Hörmander's (1966/69, with the 1968 remainder). The $\delta=0$, $p=1$ statement via the
  $L^2$ method is in Seeger (1991, after Christ–Sogge). Sharp orders on $\mathbb S^2$ and for lattice balls are [Gro14] and [Lif].

**(3) Novelty of (L3).** The searches of `bandlimited-variance-upper` (constructor and hostile audit; about 80 arXiv queries,
citation lists, web searches) found no upper bound $o(T^{2m})$ with a rate for $\operatorname{Var}N(f_T)$ on a closed manifold. Fresh
searches today (12:05–12:10 PT):
- arXiv API, sorted by date, through Dec. 2026: nodal & variance & manifold & components (2 results); band-limited & nodal (10);
  "number of nodal domains" & variance (2); "Lebesgue constant" & Gaussian (2); excursion set & components & manifold & variance (2);
  "nodal components" & variance (2); abstract "number of components" & variance & Gaussian (13); "spectral projector" & nodal (0);
  "Lebesgue constants" & manifold (2).
- Two web searches: variance of nodal component counts on compact manifolds in 2026; Lebesgue constants of eigenfunction expansions
  and [Hor69].
- Relevant hits: arXiv:2607.09946 (variance of the nodal *volume* of Riemannian random waves, all spectral regimes) and NS20 (lower
  bound $L^\sigma$ on $\mathbb S^2$). Neither bounds the variance of the number of components on a general closed manifold.
- Verdict: **(L3) NEW AS FAR AS WE CAN TELL.** It combines (V1), itself new and verified, with the classical (L1).

**(4) Upgrade or new item.** Upgrade item (9). The new bound supersedes both $T^{3m/2}$ and the sphere/torus case, and the
structure of (9) (first bound plus a Lebesgue-constant bound) is unchanged. A new item would leave a superseded statement on the
sheet.

## 5. Numerics (evidence only)

All runs used `nice -n 10`, at most 2 threads, and `python3 -B` (no `__pycache__`). Code and outputs are in `code_audit_A/`.

- **Reproduction.** `code_A/tail_check_s2.py` re-run: output identical to `code_A/tail_check_s2_output.txt` (tail ratio $0.137$;
  $\Lambda(\lambda)/\lambda^{1/2}$ from $1.389$ to $1.570$, $8\le\lambda\le512$).
- **`sphere_bands.py`** (output `sphere_bands_output.txt`, 1.2 s). Zonal band kernels on $\mathbb S^2$ ($T=16,\dots,256$) and $\mathbb S^3$
  ($T=16,\dots,128$), band $\alpha^2T^2\le l(l+m-1)\le T^2$:

  | | $\int|K_T|/T^{(m-1)/2}$, $\alpha=0;\,0.5;\,0.9$ | $T^{(m+1)/2}\iint|\tilde K_T|$, same $\alpha$ |
  |---|---|---|
  | $\mathbb S^2$ | $1.45\to1.56$; $1.58\to1.75$; $1.55\to1.85$ | $229\to246$; $333\to368$; $1041\to1517$ (last values 1391, 1521, 1469, 1517) |
  | $\mathbb S^3$ | $0.83\to0.81$; $0.89\to0.87$; $1.05\to0.99$ | $884\to939$; $1095\to1144$; $3479\to4167$ |

  - Negative control "mono" (one degree, the $\alpha\to1$ limit): $T^{(m+1)/2}\iint|\tilde K_T|$ doubles with $T$ ($1562\to24627$ on
    $\mathbb S^2$; $5057\to40426$ on $\mathbb S^3$). So the bounded values above are not an artefact of the method.
  - Control "smooth" (smooth spectral cutoff): $\int|K|/T^{(m-1)/2}\to0$ like $T^{-(m-1)/2}$. The $T^{(m-1)/2}$ growth comes from the
    sharp cutoff.
  - $\mathbb S^3$ tail ratio of Prop. 3.4 ($\nu_l=(l(l+2)+1)^{1/2}$): $0.0466\to0.0442$.
- **`torus_potential.py`** (output `torus_potential_output.txt`, 61 s). $\mathbb T^2=\R^2/2\pi\Z^2$ with
  $V=3\cos x_1+2\cos(x_1+2x_2)+\cos3x_2$. Lowest eigenvalue $-2.357$, **4 negative eigenvalues**, $c=1-\min V=6.999$. Exponential basis
  $|k|\le40$, kernels by FFT on a $256^2$ grid, 37 base points (sup over $x$ approximated by them), $T=8,\dots,28$:
  - $\max_x\int|K_T|/T^{1/2}$: $1.99$–$2.01$ ($\alpha=0$, sheet convention), $2.10$–$2.23$ ($\alpha=0.5$); control $V=0$: $1.89$–$1.97$.
  - $\min_xK_T(x,x)/T^2\to(1-\alpha^2)/(4\pi)$: $0.0787$ vs $0.0796$, $0.0594$ vs $0.0597$ (Lemma 4.4).
  - $U=T^{3/2}\operatorname{vol}(M)\max_x\int|K_T|/\min_xK_T(x,x)$, an upper bound for $T^{(m+1)/2}\iint|\tilde K_T|$ up to the sampling of $x$:
    $1009$–$1114$ ($\alpha=0$), $1426$–$1485$ ($\alpha=0.5$).
  - Negative control (unit window $(T-1)^2<\mu_j\le T^2$): $U=4104\to14379$, ratio $3.50$ for $T$ ratio $3.5$, i.e. linear growth.
  - Kernel imaginary part $\le1.3\cdot10^{-13}$ (sanity check).
  - Tail ratio of Prop. 3.4 for $Q$ with this $V$: $0.134\to0.149$ ($\lambda=8,\dots,28$).
- **`torus_tail_v0.py`** (output `torus_tail_v0_output.txt`, 0.3 s). Same tail ratio for $V=0$ up to $\lambda=128$: $0.136$, $0.142$, $0.147$,
  $0.155$, $0.157$, $0.148$. It fluctuates with lattice-point counts and has its maximum at $r\lambda\approx3$, so the slow rise for $V\ne0$
  is not a trend.
- Reading: every quantity that the proof bounds stays bounded across the ranges, and each negative control grows at the predicted
  rate.

## 6. LaTeX I would accept

Line numbers refer to `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` as of this audit (558 lines).

**(a) Header, line 45.** Replace
```latex
$c\,T^m\le\operatorname{Var}N(f_T)\le C\,T^{3m/2}$, with $C\,T^{(3m-1)/2}$ on round spheres and flat tori, also for nodal
```
by
```latex
$c\,T^m\le\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$, also for nodal
```

**(b) Item (9), lines 212–214 (F5 included).** Replace
```latex
$\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-m/2}$; hence $\operatorname{Var}N(f_T)\le C\,T^{3m/2}$. On the round $\mathbb S^m$ and on
the flat $\mathbb T^m=\R^m/2\pi\Z^m$, with $V$ constant, $\iint|\tilde K_T|\le C\,T^{-(m+1)/2}$, hence
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$. The same bounds hold for $\operatorname{Var}\Omega(f_T)$. The constants $C$, $T_0$
```
by
```latex
$\sup_{x\in M}\int_M|K_T(x,y)|\,dV(y)\le C\,T^{(m-1)/2}$, so that $\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-(m+1)/2}$; hence
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$. The same bounds hold for $\operatorname{Var}\Omega(f_T)$. The constants $C$, $T_0$
```

**(c) Paragraph after (9), lines 217–218.** Replace
```latex
So $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{3m/2}$ on every closed manifold, by (7) and (9), and
$\operatorname{Var}N(f_T)\lesssim T^{(3m-1)/2}$ on round spheres and flat tori. No upper bound of order $T^m$ is known for these
```
by
```latex
So $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{(3m-1)/2}$ on every closed manifold, by (7) and (9). No upper bound of order $T^m$
is known for these
```

**(d) Proof in brief, lines 349–354 (F1, F2).** Replace the text from "The second follows by Cauchy--Schwarz and" (line 349) through
"by Yudin's argument as in (3)." (line 354) by
```latex
The second is a Lebesgue-constant bound. Let $c=\max(1,1-\min V)$, $Q=(-\Delta_g+V+c)^{1/2}$, $\nu_j=(\mu_j+c)^{1/2}$, and let
$\chi_\lambda$ be the kernel of the spectral projector of $Q$ onto $[0,\lambda]$. Then $K_T$ is the kernel of the difference of the
spectral projectors of $Q$ onto $[0,\lambda_+]$ and $[0,\lambda_-)$, $\lambda_+=(T^2+c)^{1/2}$, $\lambda_-=(\alpha^2T^2+c)^{1/2}$ (for
$\alpha=0$ the second one removes the negative eigenvalues). For $1/\lambda\le r\le r_0=\min(1,\operatorname{inj}(M,g)/2)$ let
$g=\mathbf 1_{[-\lambda,\lambda]}*\rho_r$, with $\rho_r$ real and even and $\hat\rho_r$ supported in $|t|\le r/2$. Then
$g(Q)=(2\pi)^{-1}\int\hat g(t)\cos(tQ)\,dt$, and finite propagation speed for $\cos(tQ)$ (energy method, $V+c\ge1$) shows that the
kernel of $g(Q)$ vanishes for $d(x,y)>r/2$. On the spectrum of $Q$, $|\mathbf 1_{[0,\lambda]}-g|\le C_N(1+r|\tau-\lambda|)^{-N}$, so
orthogonality and the window bound $\sum_{k\le\nu_j<k+1}\varphi_j(x)^2\lesssim(1+k)^{m-1}$, which follows from the sharp local Weyl law
for $-\Delta_g+V+c$ \cite[Theorem~1.1]{Hor68}, give $\int_{d(x,y)>r/2}|\chi_\lambda(x,y)|^2\,dV(y)\lesssim\lambda^{m-1}/r$; this is also
\cite[Theorem~6.1]{Hor69} with the remainder of \cite[Theorem~1.1]{Hor68}. Cauchy--Schwarz on the shells $d(x,y)\approx2^k/\lambda$
gives $\int_M|\chi_\lambda(x,y)|\,dV(y)\lesssim\lambda^{(m-1)/2}$, uniformly in $x$; this is the argument of \cite[\S3]{Sog02} (there for
Riesz means of order $\delta>(m-1)/2$) at $\delta=0$. With $K_T(x,x)\asymp T^m$ uniformly (the local Weyl law again),
$\iint|\tilde K_T|\lesssim T^{-(m+1)/2}$.
```
"Nodal domains: as in (7)." (line 355, right after the replaced text) stays.

**(e) Blind-reconstruction sentence, lines 356–358 (F3).** Replace
```latex
Our blind reconstruction proved (9) along the same lines, with its own normalization: it works with the pointwise normalized field
$f_T/K_T(x,x)^{1/2}$, whose discriminant normals have inner product $\tilde K_T$, and on $\mathbb S^m$ it derives the summation formula
by orthogonality.
```
by
```latex
Our blind reconstruction proved the first bound of (9) along the same lines, with its own normalization: it works with the pointwise
normalized field $f_T/K_T(x,x)^{1/2}$, whose discriminant normals have inner product $\tilde K_T$.
```
The coordinator then adds one sentence on how this target's blind reconstruction proved the Lebesgue-constant bound, after it has
been audited.

**(f) Credit, line 446 (F4).** In "gives $R^{(3m-1)/2}$, the exponent of (9) on spheres; that case is not stated there" delete " on spheres".

**(g) Credit, lines 450–453 (F4).** Replace
```latex
uniform in $T$ and in the base point, full two-point rank near the diagonal, and the bound $T^{-m/2}$ for the $L^1$ norm of the
normalized kernel from the local Weyl law. The Lebesgue-constant bounds behind the last bound of (9) are classical (\cite{Gro14} on
$\mathbb S^2$, \cite[Theorem~1.1]{Lif} for lattice balls, and \cite{CT91} for eigenfunction expansions on compact manifolds); on
$\mathbb S^m$ we derive them from Szeg\H{o}'s formulas \cite{Sze}. For $\alpha=0$, $V=0$ on $\mathbb T^m$, (9) is the ball case of (3).
```
by
```latex
uniform in $T$ and in the base point, full two-point rank near the diagonal, and the resulting bound $T^{(3m-1)/2}$ on every closed
manifold. The Lebesgue-constant bound $\sup_x\int_M|K_T(x,y)|\,dV(y)\lesssim T^{(m-1)/2}$ is classical. It follows from
H\"ormander's $L^2$ bound \cite[Theorem~6.1]{Hor69}, with the remainder of \cite[Theorem~1.1]{Hor68}, by Cauchy--Schwarz on dyadic
shells, and it is stated, for Riesz means of every order $0\le\delta<(m-1)/2$ of the eigenfunction expansion of the square root of a
positive second-order elliptic operator, in \cite[p.~472]{Seeg91}; \cite{CT91} estimates the Riesz kernels of such expansions, and
\cite{Gro14} and \cite[Theorem~1.1]{Lif} treat $\mathbb S^2$ and lattice balls. Our proof of it follows \cite[\S3]{Sog02}. For
$\alpha=0$, $V=0$ on $\mathbb T^m$, (9) is the ball case of (3).
```

**(h) What remains, lines 466–469.** Replace
```latex
\item For band-limited ensembles on compact manifolds: the order of $\operatorname{Var}N(f_T)$, which lies between $T^m$ (7) and
$T^{3m/2}$ (9), with $T^{(3m-1)/2}$ on round spheres and flat tori. On a general closed manifold the first bound of (9) gives
$T^{(3m-1)/2}$ as soon as $\sup_x\int_M|K_T(x,y)|\,dV(y)\lesssim T^{(m-1)/2}$; bounds of this order for the Lebesgue constants of
eigenfunction expansions on compact manifolds are in \cite{CT91}, and this step has not been checked. Reaching $T^m$ requires the
```
by
```latex
\item For band-limited ensembles on compact manifolds: the order of $\operatorname{Var}N(f_T)$, which lies between $T^m$ (7) and
$T^{(3m-1)/2}$ (9). Reaching $T^m$ requires the
```

**(i) Audit records, line 499.** Replace
```latex
\item item (9): \texttt{targets/bandlimited-variance-upper/AUDIT.md}.
```
by
```latex
\item item (9): \texttt{targets/bandlimited-variance-upper/AUDIT.md} and, for the Lebesgue-constant bound,
\texttt{targets/bandlimited-variance-lebesgue/AUDIT.md}.
```

**(j) Bibliography (F6).** Delete lines 551–552 (`\bibitem{Sze}`; after (d) and (g) there is no `\cite{Sze}`). After
`\bibitem{CT91}` (lines 555–556) add
```latex
\bibitem{Hor68} L.~H\"ormander, \emph{The spectral function of an elliptic operator}, Acta Math.\ \textbf{121} (1968), 193--218,
DOI 10.1007/BF02391913.
\bibitem{Hor69} L.~H\"ormander, \emph{On the Riesz means of spectral functions and eigenfunction expansions for elliptic differential
operators}, in: Some Recent Advances in the Basic Sciences, Vol.~2 (Proc.\ Annual Sci.\ Conf., Belfer Grad.\ School Sci., Yeshiva
Univ., New York, 1965--1966), Yeshiva Univ., New York, 1969, 155--202; Russian transl.\ in Matematika \textbf{12} (1968), no.~5,
91--130.
\bibitem{Sog02} C.~D.~Sogge, \emph{Eigenfunction and Bochner Riesz estimates on manifolds with boundary}, Math.\ Res.\ Lett.\
\textbf{9} (2002), no.~2, 205--216, DOI 10.4310/MRL.2002.v9.n2.a7; arXiv:math/0202032.
\bibitem{Seeg91} A.~Seeger, \emph{Endpoint estimates for multiplier transformations on compact manifolds}, Indiana Univ.\ Math.\ J.\
\textbf{40} (1991), no.~2, 471--533, DOI 10.1512/iumj.1991.40.40024.
```
Checked data:
- Hor68: Crossref (title, author, Acta Math. 121, 193–218, 1968).
- Hor69: two reference lists with MR0257589 and a third listing (Vol. 2, Yeshiva Univ., New York, 1969, 155–202); the Russian
  translation's own record (Matematika 12, no. 5, 91–130, 1968).
- Sog02: Crossref (Math. Res. Lett. 9, no. 2, 205–216, 2002).
- Seeg91: Crossref (Indiana Univ. Math. J. 40, no. 2, first page 471) and the paper itself (pp. 471–533, Vol. 40, No. 2).

Keys cited after the edits: `Hor68` (d, g), `Hor69` (d, g), `Sog02` (d, g), `Seeg91` (g), `CT91` (g), `Gro14` (g), `Lif` (g, and
line 258). Not cited: `Sze` (deleted), `See67` (not added).

## 7. Optional remarks

- **R1.** `constructor_A.md` [5–7, 20–21, 54, 214–221]: the status "(L3) CONDITIONAL on (V1)" is outdated. (V1) was verified at
  11:32 PT, so (L3) is proved.
- **R2.** Lemma 3.2(b): the proof gives $2C_N$ for $0\le\tau\le\lambda$; rename the constant.
- **R3.** [66]: "$\chi^<_\lambda=0$ if $\lambda\le1$" should read "if no $\nu_j<\lambda$" (empty maximum).
- **R4.** [254–257]: [Hor69] uses the resolvent (Stieltjes transform) and a pseudodifferential parametrix, not the wave equation.
  Its full data are in §6(j).
- **R5.** The paragraph after (9) could add: "On round spheres with $\alpha=0$ the Lebesgue constants are $\asymp T^{(m-1)/2}$
  (\cite{Gro14} for $m=2$), so the first bound of (9) gives exactly $T^{(3m-1)/2}$ there." The numerics of §5 show
  $T^{(m+1)/2}\iint|\tilde K_T|$ bounded away from $0$ for $\alpha=0.5$ and $0.9$ as well, so (V1)+(L1) cannot do better on spheres.
- **R6.** Theorem B and Remark 4.5(a) can be dropped from any write-up; neither is used after F1.

## 8. Progress log (PT, from `TZ=America/Los_Angeles date`)

- 11:49 start; md5 of `constructor_A.md` recorded. Read `targets/ROLES.md`, `constructor_A.md` in full, `AUDIT.md` of this target and
  of `bandlimited-variance-upper` (VERIFIED 11:32), the N094 sheet (header, item (9), proof in brief, credit, What remains, audit
  records, bibliography), and the constructor's code and output.
- 11:50–11:59 literature: text of [Hor68] (Theorems 1.1, 4.4, 5.1 and their hypotheses) via a web search tool and a second rendering;
  [Seeg91] read (p. 472 remark); [Sog02] §3; zbMATH and publisher pages for [CT91] (full text unreachable); citation lists from
  a citation database.
- 12:00 md5 unchanged. Constructor's numerics reproduced identically. Line-by-line check of §§2–5 complete: no gap.
- 12:02 `sphere_bands.py` run ($\mathbb S^2$, $\mathbb S^3$, three bands, two controls, $\mathbb S^3$ tail ratio).
- 12:03–12:05 `torus_potential.py` run ($\mathbb T^2$ with a potential, 4 negative eigenvalues, unit-window control).
- 12:05 `torus_tail_v0.py` run (tail ratio to $\lambda=128$).
- 12:05–12:10 fresh novelty searches (9 arXiv API queries, 2 web searches). Russian translation of [Hor69] found and read:
  Theorems 5.3, 6.1 (6.2), 6.2–6.4; [Hor68] §5 remark "Theorem 5.1 allows us to apply Theorems 6.1–6.4 in [8]". Bibliographic data
  checked (Crossref, reference lists).
- 12:14 md5 unchanged; sections 1–7 written.
- 12:15–12:17 statements of Theorems 5.2, 7.1, 7.2 of [Hor69] checked (no $\delta=0$ $L^1$ bound); line references to the sheet and
  to `constructor_A.md` re-checked; scan for forbidden names; no `__pycache__`.
- 12:18 end. md5 of `constructor_A.md` at end: 1d2e9fb440c6cd7f61aa50d3ca15d4d3 (428 lines), **unchanged** since the start.
