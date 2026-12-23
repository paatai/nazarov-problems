Curated by Paata Ivanisvili

# N082, second folder: hostile audit A of `constructor_A.md`

22 December 2026, PT. Work began 11:43. Audited file: `constructor_A.md`, md5 cd8b4744883e2f3075f88d6b8fe317ee; statements: `blind_statements_A.md` (md5 1df14bd3e0d90b3129d7b36cda7e047f), read because the task names it. No other `blind_*` file was opened. Source: the TeX file of arXiv:math/0402412 (Section 3 and Section 7.1) and the sheet N082. The proofs were read line by line; the parts named in the task were read twice. Numerical checks are in `code_audit_A/`.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (Statement A), and "(LIN) has no constant independent of $f$" | **VALID** |
| Theorem 3 (Statement D), with Lemmas 2–5 and Corollary 1 | **VALID** (clarifications F2, F4) |
| Theorem 2 (Statement B) | **VALID** (clarification F3) |
| Corollary 2 (Statement B') | **VALID** |
| Theorem 4 (Statement C) | **VALID** |
| "The question of Section 7.1 has a negative answer" | **VALID WITH FIXES**: true if $\varphi$ is fixed before $F$ (Section 1); this must be said in the first sentence on the sheet (fix F1) |

No fatal and no major error was found. F1 is required; F2–F6 are clarifications (Section 8).

## 1. Which reading of the question is answered

Wording of the source (TeX file, checked):
* Lemma 3.3: the equation "admits a positive solution $\varphi$ with $1-c_1\|q\|\le\varphi\le1$". The proof defines $\varphi=\psi/\|\psi\|$, $\psi=\sum F_i$, $F_0=1$, $\Delta F_{i+1}=-qF_i$, $F_{i+1}|_{\mathbb T}=0$. So this $\varphi$ depends on $q$ only.
* Lemma 3.4: "Let $F$ be any non-zero solution [...]. Then there exist a $K$-quasiconformal homeomorphism $h\colon\mathbb D\to\mathbb D$ with $h(0)=0$ and a harmonic function $U$ [...] such that $F=\varphi\cdot(U\circ h)$." $\varphi$ is not quantified again; it is the function of Lemma 3.3.
* Section 7.1: "the lemma states that, for any solution $F$ [...] there exist a harmonic function $U$, a positive function $\varphi$, and a quasi-conformal homeomorphism $h$ [...]. It remains unclear to us whether $h$ can be chosen to be $C^1$-smooth (or Lipschitz) with controlled differential: $\|dh\|,\|dh^{-1}\|\le C(\|q\|)$."

| Reading | Status after this file |
|---|---|
| (R1) $\varphi$ is the function of Lemma 3.3, or any positive solution fixed before $F$; only $h$ (and $U$) may be chosen | **answered: no** (Theorem 2, if $q\not\equiv0$ in $\frac12\mathbb D$) |
| (R2) $\varphi$ is a positive solution that may depend on $F$ (restatement on our sheet) | open; Theorem 4 excludes only bounds $L\le1+M\|q\|$, and Corollary 2 shows that no single $\varphi$ works for all $F$ |
| (R3) $\varphi$ is any positive function that may depend on $F$ (the literal words of Section 7.1) | not treated |
| one-sided bounds | not treated |

(R1) is the natural reading, because the question is whether *$h$* can be chosen. But the recollection of the lemma in Section 7.1 puts $\varphi$ after $F$, so the sheet must name the reading. The passage from $\|dh\|,\|dh^{-1}\|\le C$ on $\mathbb D$ to "$2C$-bi-Lipschitz on $\frac12\mathbb D$" (Section 4 of the file) is correct, for $C^1$ and for Lipschitz maps. The theorem even allows every plane domain as the image of $h$.

## 2. Theorem 1 (Part I)

**Independent derivation.** In $\mathbb D$ let $\Xi=\log\frac1{|z|}$ and let $\Psi=\Lambda P$, $P=\operatorname{Re}\mathcal H$, $S=e^{-\mathcal H}$. We want $S\Psi_z+b'\Xi_z=0$ with $b'$ holomorphic. Since $\Psi_z=\frac\Lambda2\mathcal H'$ and $\Xi_z=-\frac1{2z}$, this forces $b'=\Lambda zS\mathcal H'=-\Lambda zS'$, which is holomorphic. So the choice of the file is the only one, the large terms cancel exactly, and $-\Xi_{zz}=-\frac1{2z^2}$ remains. The rest is the size of three quantities: $(1-|z|^2)|b'|\le\frac12$ (univalence), $\Lambda\int\mu e^{-\mu}d\theta\to0$ (cost at the boundary), $\int_{|z|<1/2}|S\phi'|\Psi\,dA\ge c\Lambda$ (gain). I checked:
* Lemma 1: the expansion of $z^N\tilde\mu_n$, both cases $N(1-r)\ge K$, $\le K$, the sum of the errors $\eta=2^{-n-1}a$, and (iii). Correct. (2) follows, since $5e^{-1}<2$.
* Transfer (3) with $\phi''=b'\phi'$; the cut-off terms; $\int|\nabla\beta_t||S\Psi|dA\to\int|S\Psi|d\theta$; the lower bound with Harnack; Runge; the scaling to $\mathbb D$ (factor $R^{-1}$). Correct.
* (LIN) $\Rightarrow$ (1) with constant $4C$. Correct for $V\in W^{1,1}_{loc}$ (F5). Inequality (1) and (LIN) are those of `../nodal-bilipschitz/NOTE.md`.
* *Attack:* it is known that Riesz products do not give singular measures of the Zygmund class (Duren; quoted in doi 10.1007/BF01099309), so $\log\phi'=-\Lambda\mathcal H$ would not be admissible. This does not concern the proof: it uses only the relative bound $(1-|z|^2)|\nabla P|\le5aP$, and $|S'|=|\nabla P|e^{-P}$ is bounded because $Pe^{-P}$ is.

**Numerical check** (`check_theorem1.py`, $a=\frac12$, $\Lambda=\frac12$, frequencies $8,128,2048$). $\sup(1-|z|^2)|\nabla P|/P=0.56$; $\sup(1-|z|^2)|z\phi''/\phi'|=0.094$; winding numbers of $\phi(|z|=0.9999)$ around 400 random points are $0$ or $1$. The quantity $f\psi_\zeta-\Theta_{\zeta\zeta}$ was computed in the $\zeta$-plane by finite differences, with $\phi^{-1}$ from Newton's method: $|(f\psi_\zeta-\Theta_{\zeta\zeta})\phi'^2+\frac1{2z^2}|\le5\cdot10^{-5}$ at 24 random points, where $|f\psi_\zeta\phi'^2|$ is as large as $18$. Both sides of (1), with a $C^1$ function $\chi$ and $t\to0$: left $1.147\,\Lambda$; right $6.18+6.28$ ($\|\Delta\Theta\|_1$) $+\,2.20+$ boundary layer, which tends to $\frac\pi2$ when the number of layers grows. So for many layers the quotient is about $0.07\Lambda$, and it exceeds $1$ for $a<0.017$. The boundary cost $\Lambda\int\mu_ne^{-\mu_n}d\theta$ for separated layers is below the bound of the text ($a=0.5,0.25,0.1$, $n$ up to $100a^{-2}$).

## 3. Section 5: data, responses, compactness

* *Becker in the discs $|z-iR|<R$:* $R^{-1}(R^2-|z-iR|^2)=2y-|z|^2/R\le2y$. The extension is $3$-quasiconformal with $\infty\mapsto\infty$, also in the limit $R\to\infty$. Correct.
* *Conjugate function:* $\Omega'=h(\Omega)$ is simply connected, so $V$ is single valued; $|\nabla U|\circ h\le L|\nabla u|$ holds everywhere because $u$ and $U$ are $C^1$. $\tilde{\mathbf v}$ is Lipschitz up to $\mathbb R$, and $|\mathbf m'|\le(L^2+1)|F|$ a.e. follows by integration on lines $y=\epsilon$ and dominated convergence. The roughness of $\partial\Omega$ plays no role, because everything is written on $\mathbb R$.
* *Limits:* $\phi_i$, $h_i\circ\phi_i$, $\mathbf u_i$, $\tilde{\mathbf v}_i$ are equi-Lipschitz on $\overline{\mathbb H}$. The lower bound for $h\circ\phi$ comes from the lower bound for $h_i$ and from the injectivity of the limit $\phi$ (Becker for the limit $b$). $h(\overline\Omega)$ is the closure of $h(\Omega)$; orientation is preserved by degree theory. Correct. Orientation reversing $h$ are reduced to this case by conjugation. Correct.
* *Second version (used in Section 9):* $u_i$ is not harmonic, but only $U_i$ harmonic, $|\nabla u_i|$ bounded and $\Delta u_i\to0$ are used. Correct. $\mathbf v_i$ is defined by the flux on $\mathbb R$; its convergence is an assumption and is verified in Section 9.
* *$A_R$, $\mathfrak s$, $\mathcal N$:* subadditivity, Fekete, upper semicontinuity (translate $x$ to $[0,2\pi]$). Correct.

## 4. Section 6: composition of structures

* $\sup2y|(b^N)'|<\frac12$: for $Ny\ge K$ all fine terms together are at most $C'nKe^{-K}$; for $Ny\le K$ the coarse term is $O(K/N)$, and at most one fine term is not damped by $e^{-\frac12\log N}$, because the arcs $J_k$ are disjoint. The parameters are chosen in the order: structures and arcs, $K$, $N$. Correct. Numerical test (`check_section8.py`, C) with a coarse part and two fine parts, each with $\sup2y|b'|=0.49$: the supremum for the sum is $0.597,0.504,0.492,0.490,0.490$ for $N=2^4,2^7,2^{10},2^{14},2^{20}$.
* On $J_k^-$ the shift $i\tau_k$ is real, so the blow-up is the fine structure up to a translation; the constant $b_1(x_*)$ is removed by similarities. The windows give $\mathbf m'\le\mathfrak M$ for limits. Correct.
* $\sup_{\mathcal L}\ge2\pi R\,\mathcal N(F_0)$: the composed structure is a structure, so $A_R\ge2\pi R\,\mathcal N(F_0)$, and near-extremal responses converge. Correct. This is the point where extremality enters.
* Corollary 1: $\mathcal N$ is upper semicontinuous with the sub-mean value property for circles that do not enclose $0$; homogeneity gives $\nu''+\nu\ge0$, hence continuity and second order expansions a.e. Correct. Euler's identity gives $\ell\ne0$ where $\mathcal N>0$; the proof needs this.

## 5. Section 7: large scales

$\mathcal L$ is closed under limits (the condition $\mathbf m'\le\mathfrak M$ is $\mathbf m(\beta)-\mathbf m(\alpha)\le\int_\alpha^\beta\mathfrak M$) and under translations by $2\pi$ ($\phi(z+2\pi)=\phi(z)+2\pi$, because $e^{b_1}$ has mean $1$). (b) follows by subtracting the upper bounds for the two outer parts of the long interval: the error is $2jR_j\cdot j^{-2}+C$. For the limit, $\hat{\mathbf W}/(F_0+i\mathfrak s')$ is real and increasing on $\mathbb R$, entire, of polynomial growth, and $O(y^2)$ on $i\mathbb R$; so it is linear. Correct. (d) can be seen directly: $|\hat\phi_1'|=|F_0+i\mathfrak s'|/|\nabla\hat U\circ\hat\phi_1|\in[L^{-1},L]\cdot|F_0+i\mathfrak s'|/|F_0|$.

## 6. Section 8: the improvement step

**Conclusion first.** The infimum over structures is $0$, and the argument is not circular. It is a proof by contradiction at one point $F_0$ with $\mathcal N(F_0)>0$ and a second order expansion. No structure is claimed to attain the infimum. The size $\Lambda\gtrsim C_L/(\kappa|\ell|)$ is not uniform when $|\nabla\mathcal N|\to0$, but uniformity is not needed: $L,F_0,\ell,K$ are fixed first, then $M$, then $\kappa$, and then $a\to0$.

**Constants.** I followed each constant. $\omega_0,s,q,\delta$ depend on $L$ and $\varrho$; the constant in (7) on $|\mathfrak F(z_j)|\to|F_0+i\mathfrak s'|\in[\varrho,C]$; $C_L$ in 8.3(iii) on $L$ and on the absolute bound $2y|\phi_1''/\phi_1'|\le6$. None depends on $a$, $n$, $\Lambda$ or the frequencies. This is the decisive point, because $|b_1|$ is of size $\Lambda\to\infty$.

* *8.1.* $\fint|\mathcal G|^2\ge1-3e^{-2}$; $2y|b_1'|\le\frac14$. Correct.
* *8.2.* $|\arg\mathfrak F|\le\omega_0$ in $\mathbb H$, not only on $\mathbb R$: $U$ has no critical points, $\tilde w$ is $(\mathbf u,\mathbf v)\mapsto(\mathbf u,\tilde{\mathbf v})$, $D$ lies above a Lipschitz graph, and the Denjoy–Wolff argument gives $\operatorname{Im}(e^{i\omega}/\mathfrak F)\ge0$. Correct. (7): Hölder with $q'/q=s$. Correct.
* *8.3.* (iii) is the only place where the bi-Lipschitz property is confronted with the rough domain: $\langle p\operatorname{Re}b_1\rangle\ge-C_L$. Correct.
* *8.4.* $\langle\mathfrak e_+\rangle\le C\kappa^2$ because $\mathfrak n\le\mathfrak M$, and $\langle\mathfrak e\rangle\ge-o(1)$ because $\mathfrak s'\ge\mathfrak n_0$; so $\langle|\mathfrak e|\rangle\le C\kappa^2$. (9): I recomputed $\mathfrak c_2,\mathfrak c_3$. (10): correct.
* *8.5, (11).* Correct with the sentence F2.
* *Lemma 5.* (12), (13), the layers $D_k=\Phi_k(x,N_kx)$, (14), the off-diagonal terms (oscillation of $c$ on $I'$ by quasisymmetry; mean of $fp$ on $I$ by Pinsker), the diagonal terms, and the sums over $k$: $\sum_ka\sqrt{\bar e_k}\le a\sqrt n\sqrt E$, $\sum_ka^2m\sqrt{\bar e_k}\le a^2m\sqrt n\sqrt E\le CM\sqrt E$, $na/m\le CM^{-1}$, $na^2m^{-1/2}\le CM^{-1/2}$. Correct; $na^2\le41$ is what makes the constants independent of $a$.
* *8.6.* The main term is $\frac\kappa2|\mathfrak c_2|\mathfrak g$. Correct.

**Numerical checks** (`check_section8.py`). A: the boundary problem $p\,\mathfrak F\circ\mathbf h=F_0+\kappa\mathcal G+i(\mathfrak n_0+\kappa\operatorname{Re}(\bar\ell\mathcal G))$ was solved for three random $(F_0,\mathfrak n_0,\ell)$ and $\kappa=0.04,0.02,0.01$: $\sup|\log p-\kappa\operatorname{Re}(\mathfrak c_2\mathcal G)|/\kappa^2$ is constant in $\kappa$ (between $0.2$ and $1.1$), and $\langle p\hat{\mathcal K}\rangle$ divided by the main term of 8.6 tends to $1$ ($0.996$–$0.9995$ for $\kappa=0.01$). So signs, $\mathfrak c_2$, and the convention for the Hilbert transform are right. B: Lemma 5 for three layers, $a=\frac12$, and eight families of densities $p=e^{\epsilon T}/\text{mean}$, $\epsilon\le1$: the difference is at most $0.003\sqrt E$. (Three layers only; the summation over $n\approx40a^{-2}$ layers was checked by hand.)

**Test of the statement by explicit responses (mine).** Let $(b,g)$ be a structure, $F=F_0e^g$, $|F|\ge\delta$ in $\mathbb H$, $B_0=\sup2y|g'|$. For $0<n_0\le c(L,B_0)\delta$ the flow $\dot z=n_0y/(F+isn_0)$, $0\le s\le1$, is the identity on $\mathbb R$, moves points by a bounded hyperbolic distance, and $\frac d{ds}\operatorname{Re}(\mathbf w+isn_0z)=-n_0y+n_0y=0$ along it. With its time-one map $H_0$, $h=\phi\circ H_0\circ\phi^{-1}$ is an $L$-bi-Lipschitz response with $\mathbf m=n_0x$ (use $|h-\mathrm{id}|_{Lip}\le Cn_0/\delta$ and that quasidisks are uniform domains). Hence $\mathfrak s(b,g;F_0)\ge c(L,B_0)\inf_{\mathbb H}|F_0e^g|$. So Theorem 3 is not trivial (for the half plane and $g=0$ the shear $h=x+i(y+sx)$ has $\mathbf m=sx$), and a structure with small $\mathfrak s$ and bounded $B_0$ must bring $|F_0e^g|$ close to $0$ somewhere. The proof is consistent with this: $F$ oscillates at every stage, and $\mathcal N(F)\to0$ as $F\to0$ by homogeneity.
*Heuristic cross-check (not a proof).* For $\Lambda\to\infty$, 8.3(iii) forces $p\approx1$ at all scales, so $\mathbf F=F_t+in_t$ must be a conformal martingale together with $F_t$; as $n_t$ is real, it is constant. If the structure runs $F_t$ until $|F_t|\le\delta$ (planar Brownian motion gets there), then $n\le(L^2+1)\delta$. This is Theorem 3.

## 7. Sections 9 and 10

**Section 9.**
* *Step 1.* $\nabla u_*=\mathbf e+O(r)$; $\varrho_0\approx|\nabla\eta(\zeta_0)|\pi r^2>0$. Correct.
* *Step 2.* Lemma 2 gives $\varepsilon_1$ by compactness in $x\in J_k$ and in $\tilde F$. $\Phi^N$ is univalent since $1-|\xi|^2\le2y$. Correct.
* *Step 3.* Mergelyan (or Lavrentiev) on the union of the arcs; $\mathcal A$ is a fixed polynomial, chosen before $N$, so its derivative does not matter: on the scale $1/N$ it is constant. $H^N=O(1/N)$ although $\nabla H^N=O(1)$, because the integrand is $O(e^{-Ny})$. $w^N=O(1/N)$ in $C^1$. (15) recomputed: correct. The error $(\varphi^{-1}\mathcal A-F_a)(e^{g^N}-e^{b^N})$ is small only on $\bigcup J_k$; elsewhere $e^{g^N}-e^{b^N}=O(1/N)$ on $\mathbb R$. Correct.
* *Step 4.* $\int\mathfrak n^N=0-\int_{\Omega^N}\Delta u^N=\int\nabla\eta\cdot\nabla u^N\to\varrho_0$; the sign fits the one-sided bound of Theorem 3. $V$ is single valued, $\tilde v$ is periodic. The rescaled data satisfy the assumptions of the second version of Lemma 2 ($\Phi^N$ is injective on $|x-x_N|<\pi$, the Laplacian is $O(1/N)$). Correct.
* *Step 5.* Lax–Malgrange for $\Delta+q$, $q$ smooth: $\mathbb D\setminus G$ has no component that is compact in $\mathbb D$. The limit of $h_i$ on $\overline G$ is $L$-bi-Lipschitz. Correct.

**Corollary 2.** Compactness of $\{\varphi>0,\ \varphi(0)=1\}$ by Harnack; the bad set is open. Correct (if there is no positive solution, the statement is empty).

**Theorem 4.** (16) recomputed: $\Delta(H_1-\varphi_1H)=-H+H-2\nabla\varphi_1\cdot\nabla H$. The rigidity theorem gives $V_i$ bounded in $W^{1,p}$, so the Taylor remainder is $O(\lambda_i^2)$. Two rotations at each point catch every direction of $\nabla\varphi_1$. $r,\gamma$ depend on $C_0$ only, and $a$ is chosen last. Correct.

**The explanation at the end of Section 10** (why Theorem 2 does not extend to (R2)) is marked as not proved and is not used. I recomputed (17) and the deduction $|A|\ge c\varepsilon^2$ from Carleman's inequality (the inequality itself is classical; I did not look it up). The heuristic statement with $1/\log(1/\tau_0)$ was not examined.

## 8. Fixes and clarifications (all minor)

* **F1 (required, wording).** Sections 0, 11, 15: say "for $\varphi$ fixed before $F$" in the first sentence, and add that Section 7.1 of the source recalls the lemma with "a positive function $\varphi$" after $F$, so that (R2) and (R3) stay open. "So $h$ cannot be chosen" $\to$ "So for this $\varphi$ the map $h$ cannot be chosen".
* **F2 (clarification, one sentence).** 8.5, ($c_j$): $\mathcal Q1$ is unbounded, so the constant in the bound for the means of $\gamma_2$ must be uniform in $\alpha,\beta$. It is; add: "(10) on $[\alpha R_j,\beta R_j]$ holds with a constant $C$ that does not depend on $\alpha,\beta$ (only the $o(1)$ does); so every weak-$*$ limit of $\gamma_2(R_j\cdot)$ is bounded by $C\kappa^{\frac12+\delta}$."
* **F3 (clarification, order of choices).** Section 9: take $\varepsilon_1\le1$, arcs $J_k$ with $\bigcup J_k\ne$ circle, and state the order $\varepsilon\to(J_k,b_{(k)},g_{(k)},R_k)\to\varepsilon_1\to J_k^-,T_k\to\varepsilon_2,\mathcal A\to N$; $C_1,C_2$ depend on $L$ and $\sup|F_a|$ only.
* **F4 (clarification).** 8.2: say that $D$ is a chord-arc domain, so that $\mathbf W'$ has boundary values a.e. and $\mathbf W|_{\mathbb R}$, $\mathbf h$, $\mathbf h^{-1}$ are locally absolutely continuous; this justifies (6) and the change of variables in (7).
* **F5 (clarification).** Section 1: the class of $V$ ($W^{1,1}_{loc}$).
* **F6 (references).** Section 13: add references for Becker's criterion (J. reine angew. Math. 255 (1972), from memory), Lax and Malgrange (1956), Carleman's inequality; replace "not searched systematically" by the result of Section 9 below.

## 9. Novelty

Searches 12:03–12:08 PT: the 52 works that cite the source in OpenAlex (newest first, up to 17 December 2026; titles, and a keyword search in the text of two of them), and five web searches (three on bi-Lipschitz versions of the factorization, two on the tools). I found no paper that answers Section 7.1 or contains Theorems 1–4. Closest: K. Le Balc'h, D. A. Souza, Anal. PDE 19 (2026), 1061–1106, Lemma 3.3: a map of this type is bi-Lipschitz with constant $32$ **at distances $\ge\varepsilon$**, if $K-1$ is small compared with $1/\log\frac1\varepsilon$ (from Mori's theorem). This does not contradict Theorem 2, which concerns small distances. Known tools: singular inner functions with small Bloch norm, conformal maps with $\log\phi'$ of small Bloch norm, Riesz products. Verdict: **new as far as I can tell; the search is not exhaustive.**

## 10. Wording that I accept for the sheet

> **Negative answer if $\varphi$ is fixed before $F$, as in \cite[Lemma 3.4]{NPS}.** Let $q\in C^\infty(\overline{\mathbb D})$ be real, $q\not\equiv0$ in $\frac12\mathbb D$, and let $\varphi>0$ be any solution of $\Delta\varphi+q\varphi=0$ in $\mathbb D$, for example the function of \cite[Lemma 3.3]{NPS}, which depends on $q$ only. For every $L<\infty$ there is a solution $F$ of $\Delta F+qF=0$ in $\mathbb D$ such that no homeomorphism $h$ of $\mathbb D$ onto a plane domain with $F=\varphi\,(U\circ h)$, $U$ harmonic, is $L$-bi-Lipschitz on $\frac12\mathbb D$. So for this $\varphi$ the map $h$ cannot be chosen $C^1$ or Lipschitz with $\|dh\|,\|dh^{-1}\|\le C(\|q\|)$. No single $\varphi$ serves all $F$: for every $L$ there are finitely many solutions $F_1,\dots,F_m$ such that every positive solution $\varphi$ fails for one of them. If $\varphi$ may depend on $F$ and $|\varphi-1|\le C_0\|q\|$, then a bound $1+M\|q\|$ for the bi-Lipschitz constant is impossible (constant $q=\lambda$, $|\lambda|$ small). The linearized problem has no solution with a constant independent of $F$.
> **Still open:** a bi-Lipschitz $h$ with constant $C(\|q\|)$ when $\varphi$ is chosen after $F$ (the restatement above; Section 7.1 of \cite{NPS} recalls the lemma with "a positive function $\varphi$" for each $F$), and one-sided bounds for $dh$ or $dh^{-1}$.

Status line: "partial negative answer". The words "the question is answered" without the reading are not acceptable.

## 11. Code

`check_theorem1.py`, `check_theorem1.txt` (Section 2); `check_section8.py`, `check_section8.txt` (Sections 4 and 6). The proofs do not depend on them.
