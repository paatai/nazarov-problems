Curated by Paata Ivanisvili

# N180: hostile audit A of `constructor_A.md` and `constructor_A2.md`

Audited: `targets/bounded-not-h1/constructor_A.md` (md5 21235cf4efe2132f431a23182a8852a2) with `code_A/`, and `constructor_A2.md` (md5 5effa470f14d8eee198656310fed2c15).
Audit code: `code_audit_A/`. No `blind_*` file of the target was read. Times (Pacific): started Mon Dec 21 20:16 PST 2026.
FINAL: Mon Dec 21 20:54 PST 2026. Both audited files had the md5 sums above when this report was closed.

Notation as in the audited report. [NZ], [PZ1], [PZ3] = arXiv:2203.14862, 1607.03028v2, 1701.04443 (TeX sources read; for [NZ] and [PZ1] the question, the open-problem passages and the numbers of the cited statements were also compared with the published versions: they agree).

## 1. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1 (small solutions outside $H^1$ if the positive spectrum of $A$ accumulates at $0$) | **VALID** | every step checked; no gap |
| Theorem 2 (converse for small solutions) | **VALID** | under (1.2) no smallness is needed (3.5); for bilinear $B$ smallness is essential (3.1) |
| "small bounded solutions outside $H^1$ exist iff $\operatorname{Ran}A_+$ is not closed" | **VALID** | with the word *small* |
| Theorem 3, Theorem 3⁺, 10.2, 10.3 | **VALID** | |
| Corollary 4 (a) | **VALID** | |
| Corollary 4 (b), hard spheres | **VALID**, given that (H1), (H3)–(H5) of [PZ1] hold | [PZ1, Section 1.3] asserts this; (H5) = nonzero characteristic speeds must be named |
| Section 13.3 ("answers the question as it is asked … impossible for all other $A$") | **VALID WITH FIXES** | F2 |
| Section 17, proposed sheet text | **VALID WITH FIXES** | its first sentence is **false as written** (F1) |
| "Answers the question of the sheet completely" | **ACCEPTED in the framework (1.1)–(1.2) of the source; for the bilinear model only for solutions small in $L^\infty$** | 2.2, 3.1, 3.5 |
| A2: Theorem A, Theorem B, Corollary, Theorem C | **VALID** (each) | Theorem A classical in substance, as stated there |
| A2: proposed sheet text | **VALID WITH FIXES** | G1, G2 |

Novelty: Theorems 1–3⁺: new as far as I can tell when $\sigma(A)$ accumulates at $0$ from both sides and $B$ is general. A2, Theorem B and the Corollary: new as far as I can tell. Details in Section 8.

Where the six points of the task are answered: 1 (solution class, triviality): Section 2. 2 (fixed point, $C^2$, traces): Section 4. 3 (cancellation): end of Section 4. 4 (converse, closed range): 3.1, 3.5, end of Section 4. 5 (existing results): Section 6. 6 (novelty): Section 8.

## 2. What the source asks, and how much of it is trivial

**2.1 Solution class.** [NZ, Introduction]: $x\in L^2_{loc}(0,\infty)$, $Ax\in H^1_{loc}(0,\infty)$, equation in $L^2_{loc}(0,\infty)$ ("weak $L^2_{loc}$ solution"). The constructed $x$ is in $C([0,\infty);\mathbb H)\cap L^2(0,\infty)$ with $Ax\in H^1(0,\infty)$, so it is in
this class, and it is a mild solution in the sense of [PZ1, Definition 4.1], with $x(0)\in\mathbb H$ (checked through Lemma 9(d) and [PZ1, (4.12)]). There is no jump at $t=0$ and no artificial discontinuity: $x$ is norm continuous on $[0,\infty)$, $C^1$ (for bilinear $B$: $C^\infty$) for $t>0$, and only $\int_0|x'|^2$ diverges.
The failure of $H^1$ sits at $t=0$ and nowhere else. This is forced: a small bounded solution on $(-\tau,\infty)$ is in $H^1(0,\infty)$ (Lemma 4(ii), [NZ, Theorem 1.3]). So these solutions are backward extensions of tails that lie on the manifold of [PZ1], and they cannot be continued to negative times as small bounded solutions.

**2.2 Is this the reading of the authors?** Yes, as far as a text can show it. [PZ1] and [NZ] define the manifold by smallness of $\|x\|_{H^1(0,\infty)}$, a norm that sees $t=0$; the abstract of [NZ] says that $L^\infty$-small solutions "lie *eventually* in the $H^1$ stable manifold"; the open problem asks for solutions that are not in it from the start and says that none was produced. In a talk
abstract of July 2025 (workshop in Konstanz, July 21–25, 2025) the second author still says that instantaneous smoothing "shows that the $H^1$ concept is sufficient to capture all solutions decaying in sup norm"; no construction is mentioned. The equation (1.1) is posed in [NZ] under (1.2), and the bilinear model enters "for solutions with $\sup|x|$ sufficiently small" [NZ, Remark 1.1]: this favours the small-amplitude reading.
On the other hand the words "moving toward construction of full heteroclinic orbits" that follow show that solutions of the bilinear model that are *large* in $L^\infty$ are of interest too; these are not covered (3.1).

**2.3 Four levels of the question.**

| Reading | Status |
|---|---|
| (a) for *some* $\mathcal G$ | trivial ($\mathcal G=0$), or explicit: $B(x,x)=\beta x_0x$, 10.5 of the report |
| (b) for *every* $\mathcal G$: $\|x\|_{H^1(0,\infty)}$ finite but arbitrarily large ($\sup|x|$ small in the bilinear case) | easy with the tools of [NZ]: Observation T below. Also covered by 10.3 |
| (c) for *every* $\mathcal G$: one solution, bounded up to $t=0$, not in $H^1(0,\infty)$ | Theorem 1; not trivial, but short |
| (d) bilinear model, solutions that are large in $L^\infty$ | not treated; the criterion of Theorem 2 fails there (3.1) |

**Observation T (mine; for the record, not needed in any proof).** *(i) Let $\mathcal G$ satisfy (1.2). For every $g\in\mathbb H_+$ there is exactly one solution $x_g\in L^2(0,\infty)$ with $A_+^{1/2}x_+(t)\to g$ as $t\to0$. If $g\notin\operatorname{Ran}A_+^{1/2}$, the solutions $x_g(t_0+\cdot)$, $t_0>0$, are bounded, decay exponentially, are in $H^1(0,\infty)$, and their $H^1(0,\infty)$ norms tend to $\infty$ as $t_0\to0$.
(ii) Let $B$ be bounded bilinear and let $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for all $\varepsilon>0$. There is $\rho_0(B)>0$ such that for all $\rho\in(0,\rho_0)$ and $K$ there is an exponentially decaying solution $y\in H^1(0,\infty)$ of $(Ay)'=-y+B(y,y)$ with $|y|\le\rho$ and $\|y\|_{H^1(0,\infty)}\ge K$.*
Proof. (i) $x\mapsto u_g+(T1_+\mathcal G(x))|_{(0,\infty)}$ is a contraction of $L^2(0,\infty)$ with constant $\frac14$; trace: Lemmas 2(a), 3(d). For $t>0$ use Lemma 4(iii) ([NZ, Remark 1.5]). If the norms stayed bounded, then $x_g\in H^1(0,\infty)$ and $g=A_+^{1/2}(x_g)_+(0)$.
(ii) Let $\tilde{\mathcal G}(x)=\chi(|x|^2/\rho^2)B(x,x)$, globally $\gamma$-Lipschitz with $\gamma=C_B\rho\le\frac14$, equal to $B(x,x)$ for $|x|\le\rho$, and let $x_g$ be as in (i) for $\tilde{\mathcal G}$; $\|x_g\|\le|g|$. By Lemma 4(iii) $|x_g(t)|^2\le2\|x_g\|\,\|x_g'\|_{L^2(t,\infty)}\le2|g|^2/t$. Take $a\in\sigma(A)$, $a>0$ small, a unit vector $e\in E((\frac a2,\frac{3a}2))\mathbb H$,
$g=\rho(a/2)^{1/2}e$. Then $|x_g|\le\rho$ on $[a,\infty)$, so $y=x_g(a+\cdot)$ solves the original equation. $\|x_g-u_g\|\le\gamma|g|$, $|u_g|\ge c_5|g|a^{-1/2}$ on $(a,2a)$, $|u_g|\le\sqrt2e^{-2k/3}|g|a^{-1/2}$ on $(ka,(k+1)a)$. For a fixed large $k$ and small $\gamma$ there are $t_1\in(a,2a)$, $t_2\in(ka,(k+1)a)$ with
$|x_g(t_1)-x_g(t_2)|\ge\frac{c_5}2|g|a^{-1/2}=c\rho$. So $\int_a^\infty|x_g'|^2\ge c^2\rho^2/((k+1)a)\to\infty$ as $a\to0$. $\square$
Consequence for the wording: the sheet should not suggest that reading (b) was hard. The new content is (c), its sharpness (Theorem 2) and the manifold (Theorems 3, 3⁺).

## 3. Findings (errors in wording; none in a proof)

**3.1 The headline of the sheet text is false without "small".** It reads: "solved for every bounded bilinear $\mathcal G(x)=B(x,x)$ and every bounded self-adjoint $A$: bounded, exponentially decaying solutions outside $H^1(0,\infty)$ exist if and only if the positive part of $A$ does not have closed range." Counterexamples to "only if" (mine):

*(E1)* $\mathbb H=\mathbb R^2$, $A=\operatorname{diag}(1,0)$, $B(x,y)=(0,x_2y_2)$, $x(t)=(0,1_{(0,1)}(t))$. Then $Ax=0$ and $-x+B(x,x)=0$ a.e., so $x$ is a bounded weak $L^2_{loc}$ solution with compact support; it has a jump at $t=1$, so $x\notin H^1(0,\infty)$; $\operatorname{Ran}A_+$ is closed.

*(E2) with $A$ injective.* $\mathbb H=\mathbb R\oplus\ell^2$, $A=\operatorname{diag}(1;-2^{-n})_{n\ge1}$ ($A_+$ has rank one), $B(x,x)=(0;x_0x_n+\varepsilon_nx_0^2)$. Let $R>1$, $x_0(t)=Re^{-t}$, $\Phi(t)=\int_0^t(1-x_0)=t-R(1-e^{-t})$, $M_n=2^n\int_0^\infty e^{-2^n\Phi}x_0^2$, $\varepsilon_n=2^{-n/2}/M_n$, and
$$x_n(t)=2^n\varepsilon_n\int_t^\infty e^{-2^n(\Phi(\tau)-\Phi(t))}x_0(\tau)^2d\tau ,\qquad\text{so}\quad x_n'=2^n[(1-x_0)x_n-\varepsilon_nx_0^2],\ \ x_n(0)=2^{-n/2}.$$
$\Phi$ is convex, $\Phi<0$ on $(0,t_1)$ and $\Phi(t_1)=0$ for some $t_1>\log R$. $M_n\ge2^n\int_0^{t_1}x_0^2$, so $\varepsilon\in\ell^2$ and $B$ is bounded. For $t\le t_1$: $x_n(t)\le e^{2^n\Phi(t)}x_n(0)\le2^{-n/2}$. For $t\ge t_1$: $\Phi(\tau)-\Phi(t)\ge c_1(\tau-t)$, $c_1=1-x_0(t_1)>0$, so $x_n(t)\le\varepsilon_nx_0(t)^2/c_1$.
Hence $x\in C([0,\infty);\mathbb H)$ is a bounded solution, $|x(t)|\le Ce^{-t}$. For $0<t<2^{-n}$ and $n$ large, $x_n(t)\ge\frac12e^{-(R-1)}2^{-n/2}$ and $|x_n'|\ge2^n(x_0-1)x_n\ge c_R2^{n/2}$, so $\int_0^{2^{-n}}|x_n'|^2\ge c_R^2$ for all large $n$ and $\int_0^1|x'|^2=\infty$. $\square$
(Numerics, `audit_large_counterexample.py`, $R=4$: $\int_0^1|x_n'|^2=1.426$ for $n=1$, $1.4997$ for $n=10$, $1.5000$ for $n=20$, limit $(R-1)/2$; $\sup_t(\sum x_n^2)^{1/2}\le1$; the formula agrees with a backward ODE solver to about 6 digits. For $R=1.1$ the same energies tend to $0.05=(R-1)/2$.)

The example works for every $R>1$, and with $x_n(0)=\delta2^{-n/2}$ in place of $2^{-n/2}$; then $\sup_t\|D\mathcal G(x(t))\|\le R+O(\delta)$ is as close to $1$ as we like. So the hypothesis of Theorem 2 (Lipschitz constant $<1$ on the range of $x$) is sharp, and for large solutions of the bilinear model the range of $A_+$ is not the right criterion.
Theorem 2 itself and the sentence "Hence: *small* bounded solutions outside $H^1(0,\infty)$ exist if and only if …" in Section 1 of the report are correct.

**3.2 Section 13.3, first sentence.** "… for every $A$ for which this is possible, and Theorem 2 shows that it is impossible for all other $A$" is false for the same reason. For the bilinear model Theorem 2 excludes only solutions that are small in $L^\infty$.

**3.3 Boltzmann.** The sheet sentence "Theorem 1 applies to the steady Boltzmann equation with hard spheres near an equilibrium" omits hypothesis (H5) of [PZ1] (nonzero characteristic speeds), which Section 11 of the report does state.

**3.4 A2, example for the sheet.** $A=\operatorname{diag}(1;2^{-k};-2^{-n})$ is *not* covered by the proof in 4.1–4.3 of A2, where consecutive moduli must have ratio $\le\frac1{16}$. The example is correct; the missing line is (mine): here $m_{nk}=2^n/(2^n+2^k+1)$, which is $\ge\frac12$ for $k<n$ and $\le2^{-(k-n)}$ for $k>n$. As $\eta$ is decreasing and
$\sum_{j\ge1}2^{-j}/j=\log2$, $c_n\ge\eta_n(\frac12\sum_{j<n}\frac1j-\log2)\ge\eta_n(\frac12\log n-\log2)\ge\frac14\eta_n\log n\ge\frac1{8\sqrt n}$ for $n\ge16$. (Numerics: $c_n\sqrt n\ge1.27$ for $16\le n<3000$.)

**3.5 A free strengthening that the report misses (mine).** Lemma 4(v) uses only that $\mathcal G$ is $\gamma$-Lipschitz, $\gamma<1$, on the range of $x$. So smallness is not needed under the standing hypothesis of the source:
*Let $A$ be bounded and self-adjoint and let $\mathcal G$ satisfy (1.2). Then every bounded weak solution of (1.1) belongs to $H^1(0,\infty)$ if and only if $\operatorname{Ran}A_+$ is closed.* ("If": Lemma 4(v), with $\gamma=\frac14$ and no condition on $\|x\|_\infty$. "Only if": Theorem 1.) For $\mathcal G(x)=B(x,x)$, $|B(u,v)|\le b|u||v|$, the same holds for all weak solutions with $\|x\|_\infty<\frac1{2b}$, because
$|B(x,x)-B(y,y)|\le b(|x|+|y|)|x-y|$. The bound $\frac1{2b}$ cannot be improved in general: in (E2) $b\le\frac12+|\varepsilon|$, and $2b\|x\|_\infty\to1$ as first $\delta\to0$ and then $R\to1$. This makes the answer complete in the framework (1.1)–(1.2) in which the question is posed; I recommend this form for the sheet.

## 4. Line-by-line check of `constructor_A.md`

| Item | What was checked | Result |
|---|---|---|
| (F1)–(F4) | four quadrants in (F2); constant $\le4[f]_s^2$; range $\frac12<s<\frac32$ in (F3); (F4) through $\mathcal E$ | correct |
| Lemma 1 | $\operatorname{Re}\langle(i\omega A+I-L)v,v\rangle\ge(1-q)\lvert v\rvert^2$ on the complexification, also for the adjoint; norm of the complexified $L$; uniqueness in $L^2(\mathbb R)$; Plancherel in $\dot H^s$ | correct |
| Lemma 2 | signs on $\mathbb H_-$; kernel bound on $P_n$; (a) with the constant $\frac12$, for a.e. $t$; (b) | correct |
| Lemma 3 | scaling $a^{1-2s}$; $s=1$; (c) uses $L^2$ only to kill $\mathbb H_-$; (e): disjoint intervals, $\sum a_n^{2-2s}<\infty$ for $s<1$, $\sum a_n\cdot a_n^{-1}=\infty$ | correct |
| Lemma 4 | energy identity = [NZ, Lemma 2.3]; sign argument for $\varphi$; (6.1); $(1/I)'\ge4(1-\gamma)^2p^{-2}$, also when $p$ vanishes on a null set; uniformity in $\tau$; $c=c_0/4=(1-q)/(4\alpha)$; (v): $\lvert A_+^{-1/2}w\rvert^2\le\varepsilon^{-1}\lvert w\rvert^2$ | correct |
| Theorem 2 | $\mathcal G$ is $\gamma$-Lipschitz on the convex ball; $\mathbb H_+=\{0\}$ and $\ker A\ne0$ allowed | correct |
| Lemma 5 | only $C^2$ is used: bounds for $D^2\mathcal G$ on one ball by continuity at $0$ (no uniform continuity on balls is claimed); $\mathsf K$ compact (Mazur) and inside $B_r$; identity for $\Phi(t)-\Phi(\tau)$; arguments differ by $(1-\eta)k(\tau)+\eta k(t)$; $o(\lVert k\rVert_s)$ | correct |
| 8.1 | $\lVert B(u,v)\rVert_s\le2bC_s\lVert u\rVert_s\lVert v\rVert_s$; self-map and contraction constant $\frac12$ under $32bC_s\eta\le1$; no symmetry of $B$ is needed | correct |
| Proposition 6 | $\Xi$ is $C^1$, $D\Xi(0)=I$; (a) both directions; (c) $\mathsf V_L$ maps $H^1(0,\infty)$ to itself (even reflection) | correct |
| Proposition 7 | closedness of $\mathcal S_s$, $\mathcal S_1$; open mapping theorem; (8.2); existence of $h\in\mathcal S_0$ with $A_+^{1/2}h_+(0+)=g$ for *every* $g$; Lemma 4(iii) for unbounded $L^2$ solutions; translates in $\mathcal S_1$; no circularity | correct |
| 8.3 | $x_\theta\notin H^1$ from (c); $\int_0^1\lvert x'\rvert^2=\infty$ because $x\in L^2(0,\infty)\cap H^1(1,\infty)$ | correct |
| Lemma 8 | constant $\frac12(\frac{2s+1}{2s-1})^2$; $m(0+)=0$ | correct |
| Lemma 9 | (9.1); $\rho_n=P_n\rho_m$ and convergence; trace; $s=1$: $\zeta'(0)=0$, $\mathbb H_-$ part through $L^2$; (d) | correct |
| Lemmas 10, 11 | Stein–Weiss with $w\ge\mu$; scaling $D_\lambda S_A=S_{A/\lambda}D_\lambda$; endpoint $\sigma=1$ with factor $1+(\mu/2)^{1/2}$; constant at $\sigma=\frac34$ independent of $A$, $\lVert A\rVert=1$ | correct |
| 9.5 | implicit function theorem; all small solutions; immersion; $H^1$ criterion, direction $\kappa\in\operatorname{Ran}A_+^{1/2}\Rightarrow x\in H^1$, for $\kappa$ not small in $\mathcal K_1$: the bound $\lVert x_{j+1}'\rVert\le\lVert(U\kappa)'\rVert+\gamma\lVert x_j'\rVert$ needs only $\lVert x_j\rVert_\infty<r$ | correct |
| 10.1, 10.2 | minimal extension commutes with $\mathcal B(\mathbb H)$ acting pointwise; $\Delta_hy^\circ=T\Delta_hf^\circ$; $\mu$-weights | correct |
| Lemma 12, Section 11 | cross terms cancel because $R$ is symmetric; factorization of $A$ through $\tilde A$; reduction against [PZ1, (4.2)–(4.5)] | correct |
| 10.4 | the truncated $\mathcal G$ satisfies (1.2); [NZ, Theorem 1.3] applies | correct |
| Quotations and numbers | quotations from [NZ], [PZ1], [PZ3]; [NZ] Lemma 2.3, Theorem 1.3; [PZ1] Definition 4.1, Lemma 4.4, (4.12), Lemma 5.1, Theorem 5.7; [PZ3] Theorem 1.5, Section 3.2 | correct |
| Table in Section 16 | code re-run | reproduced |

**Can the nonlinear correction cancel the divergence?** No. If $x\in H^1(0,\infty)$, then $\mathcal N(x)$, $\mathsf V_L\mathcal N(x)$ and $\Xi(x)=x-\mathsf V_L\mathcal N(x)$ are in $H^1(0,\infty)$, while $\Xi(x_\theta)=\theta h\notin H^1(0,\infty)$. The argument uses no lower bound and no smallness beyond $\|x\|_\infty<r$. For $L\ne0$ the linear part is inside $h$, and there Proposition 7 excludes a cancellation
for *some* $h\in\mathcal S_s$, which is all that is claimed.

**Definitions of "closed range".** $A_+$ as an operator on $\mathbb H_+$, $A_+=AE((0,\infty))$ on $\mathbb H$, and $\sigma(A)\cap(0,\varepsilon)=\varnothing$ give the same condition ($A_+$ is injective and self-adjoint on $\mathbb H_+$; the case $\mathbb H_+=\{0\}$ counts as closed). It is *not* the condition "$\operatorname{Ran}A$ closed" of the older items (ii), (iv) of the sheet: for $A=\operatorname{diag}(1;-2^{-n})$
$\operatorname{Ran}A$ is not closed, $\operatorname{Ran}A_+$ is. The sheet should say this once.

## 5. Special cases tried

- $A=0$, $A\le0$, $\mathbb H_+$ finite-dimensional, $\ker A\ne0$: consistent (Theorem 2 with $x=0$ if $A\le0$).
- Diagonal $A\ge0$, $B(x,x)=\beta x_0x$: explicit; criterion of Theorem 3 confirmed.
- $D\mathcal G(0)=\theta I$, $|\theta|<1$: $\mathcal S_s$ is explicit ($e^{-(1-\theta)tA_+^{-1}}\kappa$), agrees with Theorem 3⁺ and with Theorem 3 ($\kappa=(1-\theta)x_+(0)$).
- $\|D\mathcal G(0)\|=1$ is excluded and must be ($A=0$, $\mathcal G=\mathrm{Id}$).
- Attempts to break Theorem 2 with small solutions, $A_-$ accumulating at $0$: impossible by $\langle Az,z\rangle\le\langle A_+z_+,z_+\rangle$. With large solutions of the bilinear model it breaks: (E1), (E2).
- Two-sided $A$, irregular spectrum, random $B$ that mixes all modes, independent solver by even reflection (not the scheme of the constructor), `audit_main.py`: $\int_0^1|x'|^2/\epsilon^2=1.902,3.902,5.901,7.902,9.903$ for $N=4,8,12,16,20$ modes, $\sup|x|/\epsilon\le1.488$.
- $\|D\mathcal G(0)\|=0.9$, non-symmetric, two-sided $A$, `audit_linear_part.py`: growth of $\int_0^1|x'|^2$ about linear in $N$ for prescribed $\kappa$; $\|x'\|/(|A_+^{-1/2}\kappa|/\sqrt2)$ between $0.93$ and $1.09$, inside the interval $[1/(1+\gamma),1/(1-\gamma)]$ of (9.3) and 10.3.
- Linear lemmas on random data, `audit_operator_S.py`: Lemmas 3(b), 8, 9(c) ($\|(Sf)'\|/\|f'\|\le0.9913$ in 400 trials), traces: confirmed. Without the trace correction $\|(T1_+f)'\|^2\sim|f(0)|^2/(2a)$, so the correction is needed.

## 6. Relation to the existing results on the sheet (`paper/nonsmooth-decay`, `targets/dini-threshold`)

No contradiction. (iv), $\operatorname{Ran}A$ closed: bounded solutions are Lipschitz on $(0,\infty)$; Theorem 1 does not apply, Theorem 2 agrees. (i)–(iii), Lipschitz or $C^1$ nonlinearities, singular times $t_0>0$: these solutions are $C^\infty$ on $[0,t_0)$, hence in $H^1(0,\infty)$ for $\gamma<1$; they are of a different kind, and Theorem 2 permits them when $\operatorname{Ran}A_+$ is closed.
(vi)–(viii), interior $W^{1,p}$ and $C^1$ regularity: statements on $(\delta,\infty)$ or on the open half-line; the solutions of Theorem 1 satisfy them, and the bound $|x'(t)|\le C/t$ of [NZ] is compatible with $\int_0^1|x'|^2=\infty$ (for the $\kappa$ of Lemma 3(e), $|x'(t)|\approx t^{-1/2}$).
**Statements of openness must be changed together with the sheet:** `paper/nonsmooth-decay/main.tex` l. 44 (abstract, last sentence), l. 78 (last sentence), l. 943 ("The problem … remains open"); on the sheet the end of the status line at the top ("the question of the source for the motivating bilinear model … remains open"), the paragraph "These results concern the Lipschitz version only and do not answer the question of the source"
(still true for (i)–(viii), but not for the sheet as a whole) and the first sentence of "Open"; the indexes. An internal note (`PROGRESS.md`, Dec 20, 19:58 PT) rejected the small-amplitude route because small bounded solutions are $C^\infty$ for $t>0$; this overlooks $t=0$ and is superseded.

## 7. Audit of `constructor_A2.md`

**Lemma 1 (uniqueness).** The limit of $\varphi=\langle Ad,d\rangle$ at $t=0$ is a product of a norm limit ($Ad$) and a weak limit ($d_\pm$): correct, and $(Ad)_\pm(0)=A_\pm d_\pm(0)$. Valid for every $A$.
**Theorem A.** Checked: kernel bounds (3.1); $Uh\in Y$; superposition in the weighted Hölder space; the splitting of $g(t)-g(s)$ at $s-d$ and the algebra of the four $e(\cdot)$ terms; all exponential weights; the $\mathbb H_-$ part with $\int\|K_-\|\le\alpha/\varepsilon$; the invariant subspace $Y_0$ and continuity at $0$. **VALID.**
**Theorem B.** Checked: boundedness of $B$ (Hilbert's inequality); $x_+$ is forced by the weak trace; formula for $\langle x_-,f_n\rangle$ on a finite interval; $|g_n|\le C\delta^2$, $r_n=O(e^{-T_1/(2|b_n|)})$ square summable; $m_{nk}\ge\frac23$ ($k<n$), $\le4^{-(k-n)}$ ($k>n$), also for spectral measures that are not point masses;
$c_n\ge\frac1{6\sqrt n}$ for $n\ge e^3$; Fatou and Bessel. The conclusion holds for every $\delta\ne0$ and every $T>0$, for one fixed $B$ and $h_1$. **VALID.** (`audit_theoremB.py`: no violation of the bounds in 4000 random spectral configurations and for $21\le n<3000$; quadrature on $(0,T_1)$ agrees with $c_n$ up to $e^{-T_12^n}$.)
**Corollary.** (2)$\Rightarrow$(1), second case, uses Theorem 3 with $\mathcal K_s=\mathbb H_+$ and the inverse function theorem. **VALID.**
**Theorem C.** (Z1)–(Z5) checked, in particular the constant $4$ in (Z5) and the lower bound on disjoint intervals $[a_j,2a_j]$; (Z4) is the standard identity $B^{1/2}_{2,1}=(L^2,H^1)_{1/2,1}$. **VALID.** It contains Theorem 1 for bilinear $B$.
Remarks 4.5(c), (d), (g): correct. The Rademacher–Menshov remark is marked as heuristic and must stay so. No contradiction with [PZ3, Theorem 1.5]: for the $B$ of Theorem B the space $\mathbb H_*$ is not closed under $B$.

## 8. Novelty

Searches (Dec 21, 2026): works citing [NZ]: none in Crossref, OpenCitations and a third citation index; citing [PZ1]: five, [PZ2]: three, [PZ3]: none (third index); the only recent one is R. Duan, Z. Li, Z. Zhang, arXiv:2608.23056 (shock profiles for a gas mixture; mentions the manifolds in one sentence). OpenAlex could not be queried (daily quota of the shared address exhausted), so the counts "ten" and "eight" of the report were not reproduced.
arXiv listings of the three authors through Dec 15, 2026: nothing on (1.1) after March 2022. arXiv and web queries on degenerate evolution equations, bisemigroups, stable manifolds in fractional or interpolation spaces, ill-posed and forward–backward problems, half-space problems for the Boltzmann equation. General theorems checked: ElBialy (J. Funct. Anal. 262, 2012) and Cheng–de la Llave (J. Differential Equations 268, 2020) need a nonlinearity
of strictly lower order; Shatah–Zeng (arXiv:2602.17844) allows the same order but takes data in the domain of a power $\ge2$ of the generator, so it gives no solution outside $H^1$.

**Verdict.** NEW AS FAR AS I CAN TELL: Theorems 1, 2, 3, 3⁺ when $\sigma(A)$ accumulates at $0$ from both sides and $B$ is a general bounded map; Theorem B, the Corollary and Theorem C of A2. Known in substance: $\mathcal G=0$; $A\ge0$ (fully nonlinear parabolic theory); $B$ with absolutely bounded kernel ([PZ3, Theorem 1.5]; I checked that this theorem indeed gives solutions outside $H^1$: $h\mapsto h-B(u_h(0),u_h(0))_+$ is a local
diffeomorphism of $\mathbb H_+$, so its range is not contained in $\operatorname{Ran}A_+^{1/2}$); hard spheres (boundary layers for bounded incoming data). The report discloses all of this. The proof of Theorem 1 is short: it is the scheme of [PZ1] with $H^1$ replaced by $H^s$, $\frac12<s<1$. [PZ1, Section 1.4.2] says that the scheme works in $H^s$, $s\ge1$, and asks for "the weakest possible space". This is quoted in 13.2 of the report but not in the sheet text;
it must be there (F5). Recommended additional credit for the linear step (boundedness of $(A\frac d{dt}+I)^{-1}$ on the line for an operator with spectrum on both sides): A. Mielke, Math. Ann. 277 (1987), 121–133; W. Arendt, M. Duelli, J. Evol. Equ. 6 (2006), 773–790.

## 9. Required fixes

Main report and its sheet text:
- **F1.** Replace the first sentence of the sheet text by the wording in Section 10: for the bilinear model "small in $L^\infty$" is indispensable.
- **F2.** Section 13.3, first sentence: "Theorem 2 shows that for all other $A$ no such solution is small in $L^\infty$" (and, by Lemma 4(v), there is none at all under (1.2)).
- **F3.** Boltzmann sentence: "near an equilibrium with nonzero characteristic speeds (hypothesis (H5) of [PZ1])".
- **F4.** "What remains": add large solutions of the bilinear model, with example (E2), as in Section 10.
- **F5.** Credit: [PZ1, Section 1.4.2] already mentions $H^s$, $s\ge1$, and asks for the weakest possible space.
- **F6.** Change the statements of openness listed in Section 6 (sheet, paper, indexes) at the same time.
- **F7.** "there is a small $\kappa\in\operatorname{Ran}A_+^{s-1/2}\setminus\operatorname{Ran}A_+^{1/2}$": say "small in the graph norm of $\operatorname{Ran}A_+^{s-1/2}$".
- **F8** (recommended). State the form of 3.5. One sentence on Observation T, so that the reader knows which part is easy; one sentence that the singularity sits at $t=0$ only; one sentence that "$\operatorname{Ran}A_+$ closed" differs from "$\operatorname{Ran}A$ closed".

A2 and its sheet text:
- **G1.** The example $\operatorname{diag}(1;2^{-k};-2^{-n})$ needs the one-line estimate of 3.4 (the proof in 4.1–4.3 assumes ratios $\le\frac1{16}$).
- **G2.** Write "there are a bounded bilinear $B$ and arbitrarily small $h\in\mathbb H_+$ such that no bounded solution … exists", and add: "$B$ is not the collision operator; nothing is claimed for the Boltzmann equation itself".

None of these touches a proof.

## 10. Wording that I accept for the sheet

```latex
\noindent\textbf{Our progress:} the question of the source is answered, for the bilinear model in the range of solutions that are small in
$L^\infty$. Let $A_+$ be the positive part of $A$. (a) Let $\cG$ satisfy (1.2). Every bounded weak solution of (1.1) belongs to $H^1(0,\infty)$ if
and only if $A_+$ has closed range; if the range is not closed, that is, if the positive spectrum of $A$ accumulates at $0$, there are arbitrarily small,
continuous, exponentially decaying solutions on $[0,\infty)$ with $\int_0^1|x'|^2dt=\infty$ and $x\in H^1(t_0,\infty)$ for every $t_0>0$. (b) For
$\cG(x)=B(x,x)$, with any bounded bilinear $B$, the same holds for the solutions that are small in $L^\infty$ ($\sup|x|<1/(2\|B\|)$ suffices). Solutions
of the bilinear model that are large in $L^\infty$ are not covered, and for them the criterion fails.
```

Theorems 1–3 of the proposed text can stay as they are (in Theorem 2 add: "under (1.2) no smallness is needed"). In "What remains":

```latex
\noindent\emph{What remains.} (1) Solutions of the bilinear model that are not small in $L^\infty$ (global stable manifold, heteroclinic orbits).
For them the range of $A_+$ is not the right criterion: for the injective operator $A=\operatorname{diag}(1;-2^{-n})_{n\ge1}$, where $A_+$ has
rank one, and $B(x,x)=(0;\,x_0x_n+\varepsilon_nx_0^2)$ with a suitable $\varepsilon\in\ell^2$, there is a continuous, exponentially decaying
solution with $x_0(t)=4e^{-t}$ and $\int_0^1|x'|^2dt=\infty$. (2) The exact set of traces $x_+(0)$ of small bounded solutions when $\sigma(A)$
accumulates at $0$ from both sides.
```

In the credit paragraph: "\cite[\S1.4.2]{PZ1} notes that the construction works in $H^s(\R_+)$, $s\ge1$, and asks for the weakest possible space; the new point is that $\frac12<s<1$ is admissible and leaves $H^1$. If ``not small in $H^1$'' is read as ``of finite but arbitrarily large $H^1$ norm'', examples follow already from the contraction in $L^2(0,\infty)$ and the smoothing estimates of \cite{NZ}."
