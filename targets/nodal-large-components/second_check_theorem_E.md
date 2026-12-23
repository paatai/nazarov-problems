Curated by Paata Ivanisvili

# Second check of Theorem E (`audit_lead_variance.md`, Section 2)

Audited file: md5 f00c9075fd81d52524abc2871afbf1d6. I am the author of `nodal-variance-cubic/blind_reconstruction_B.md` (md5 e2ffa37b7e76f8848977a6c3e9383912), which proves the same exponent. That report was final before I opened the audited file. For this check I also read `nodal-variance-cubic/constructor_A.md` (md5 462c9e57a3b615ca1e9f723850774ad1, complete), and of this target `AUDIT.md`, `blind_statements_A.md` and Sections 1, 2, 7 of `blind_reconstruction_A.md`.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Lemma E1 | **VALID** |
| (E1), Lemma E2, Lemma E3 | **VALID** |
| (a) $\operatorname{Var}N(f_n)\le Cn^{5/2}$ | **VALID** |
| (b) $\operatorname{Var}N(R)\le CR^{5/2}$, with (E3) | **VALID** |
| (d) reduction to $m_n(L)\le AL^a$ | **VALID**, ranges correct |
| (c) $\frac52-c$ | **VALID**, given the bound (7.3) of `blind_reconstruction_A.md` for arcs on the sphere and Theorem 2 of this target in the plane |
| Remark (1) (convex domains), Remark (2), second route (i) | **VALID**; the numbers in (2) agree with mine |

No gap, no necessary correction. Four small remarks are in Section 7.

## 2. Line by line

**Lemma E1.** Put $D=\nu\sin\theta$. From $D\ge16K$ and $D\le\nu$ we get $K\le\nu/16$.
* $|\gamma_k|\le\frac{2K}{\sin\theta}=\frac{2K\nu}D\le\frac\nu8$. $\alpha_k^2=\nu^2-k(k-1)$, so $0.99\,\nu\le\alpha_k\le\nu$ for $|k|\le K+1$ and large $\nu$; $|\alpha_{k+1}-\alpha_k|=\frac{2|k|}{\alpha_{k+1}+\alpha_k}\le\frac{2K}\nu$; $\gamma_k-\gamma_{k-1}=\cot\theta$.
* Hence $\frac\nu2(t_k^2+t_{k+1}^2)\le\mathcal E_k\le2\nu(t_k^2+t_{k+1}^2)$.
* The difference formula: from $2\gamma_kt_k=\alpha_{k+1}t_{k+1}+\alpha_kt_{k-1}$ one gets $\alpha_{k+1}t_{k+1}^2-2\gamma_kt_kt_{k+1}=-\alpha_kt_{k-1}t_{k+1}$ and $-\alpha_kt_{k-1}^2+2\gamma_kt_kt_{k-1}=\alpha_{k+1}t_{k+1}t_{k-1}$. Adding, $\mathcal E_k-\mathcal E_{k-1}=(\alpha_{k+1}-\alpha_k)(t_k^2+t_{k+1}t_{k-1})-2(\gamma_k-\gamma_{k-1})t_kt_{k-1}$. Correct.
* So $|\mathcal E_k-\mathcal E_{k-1}|\le(\frac{2K}{\nu^2}+\frac2D)(\mathcal E_k+\mathcal E_{k-1})$, and $\frac{1+\delta}{1-\delta}\le e^{3\delta}$ for $\delta\le\frac14$. The total exponent is $3K\delta\le\frac{12K^2}{\nu^2}+\frac{6K}D\le0.05+0.38<1$. Correct.
* The recurrences (3.3) hold for all $|k|,|l|\le K<n$; the four initial values are bounded in Lemma 3.2 of the constructor for all $D\ge1$ (not only for $K^2\le c_0D$). For $n=\infty$ there are up to $2K$ steps with $\delta=\frac2D$, exponent at most $\frac{12K}D<1$.

This is a real improvement of Lemma 3.2 there, whose induction needs $K^2\le c_0D$. The range $16K\le D\le K^2$ is exactly what is needed below.

**(E1).** Row and column sums: $(2K+1)C/D$ for $D\ge16K$, at most $1$ always because $T$ is a contraction. $\kappa^2\le\|T\|_{HS}^2\le(2K+1)\tau$. Correct.

**Lemma E2.** $J_q\Delta(x)=\sum\Phi_{k_1\dots k_q}{:}a_{k_1}(x)\cdots a_{k_q}(x){:}$ and the reality of $J_q\Delta(y)$ give $q!\,|\langle T^{\otimes q}\Phi,\Phi\rangle|$, up to transposition of $T$. The tensors at $x$ and $y$ are equal in the two frames because $\Delta$ is invariant under rotations about $o$. Polar decomposition and Cauchy–Schwarz for the positive form $|T|^{\otimes q}$: correct, with $U|T|U^*=|T^*|$. $A\otimes A\le\frac12(A^2\otimes I+I\otimes A^2)$ is $(A\otimes I-I\otimes A)^2\ge0$. The weights: ${:}a_{k_1}\cdots a_{k_q}{:}$ has weight $\sum k_i$ under rotations about $o$, so only $\sum k_i=0$ occurs and the $\Phi_k$ are orthogonal. $(T^*T)_{kk}\le\tau$, and $(TT^*)_{kk}\le\tau$ for the other factor. Correct for all $q\ge2$.

**Lemma E3.** $\kappa^2\tau\le\min(1,\frac{CK^2}D)\min(1,\frac{CK}D)$, and $D\ge\frac2\pi d(x,\pm y)$. The three integrals are $CK^2$, $CK\cdot K^2$ and $CK^3\log^+\frac n{K^2}$. If $K^2>Cn$, the second one is at most $CKn\le CK^3$. For $J_{\ge2}$: $CKn$ (for $K\ge n$ the trivial bound $Cn^2$ is smaller). Correct; in the plane $|x-y|\le2R$ replaces $Cn$.

**(a), (d).** $\Delta_i$ inherits the invariance under rotations about $x$. $K_0^{3/2}\cdot L^{-2}=CL^{-1/2}$ and $K_0^{1/2}L^{-2}=CL^{-3/2}$ give (E2); the terms $i\ge1$ are $\sum_iK_i^{3/2}2^{-K_{i-1}/12}\le C2^{-cL}$. A power of two in $(\frac n{40},\frac\nu{40}]$ does not exist, since $\nu<n+\frac12$ and $40\cdot2^i$ is an integer; so the hypothesis of (d) covers all $L$ that are used. $m^\circ(1)=1\le A$. The sums: see Section 6.

**(b).** The bound $\|N_L-\tilde N_L\|_2\le CR$ holds for all $L\le R/8$ (strip of area $CRL$, each curve has length $>L$). For $L>\sqrt R$ the second bound of Lemma E3 is used for $J_{\ge2}$, so no cancellation in the second chaos is needed there. For (E3): $\|J_2\tilde N_L\|_2^2=\frac1{4\pi}\int|\widehat{\mathbf 1_{B_R}}(2\sin\frac\eta2)|^2s(\eta)^2d\eta$, $s(0)=0$, $|s(\eta)|\le\frac{\eta^2}2\sum k^2|\sigma_k|$. The part $|\eta|\le\frac1L$ is at most $CR\cdot L^{-2}(L^{5/2}\|\psi^L\|+2^{-cL})^2$, the rest at most $CRL^3\|\psi^L\|^2$. With $\|\psi^L\|\le CL^{-1}$ this is $CRL$. Correct.

**(c).** Let $4\le L\le\kappa_0n$. A component in the definition of $m_n(L)$ contains an arc of span $\frac L4$ that starts in a disc of radius $4L$, and arcs of different components are disjoint. A bounded number of discs of radius $\frac L4$ covers this disc. So $m_n(L)\le C(\mathbb EM_{L/4}^2)^{1/2}\le CL^{1-c}$ by (7.3) of `blind_reconstruction_A.md`. For $\kappa_0n<L\le\frac n{40}$ use arcs of span $\frac{\kappa_0n}4$. Correct. *Theorem 1 of N091 is not sufficient here:* it bounds the number of large components on the whole sphere, and a bound for its second moment gives only $m_n(L)\le CnL^{-c}$. One needs the local statement for arcs on the sphere, which is proved in the blind reconstruction and was read once more by the recorder of N091, but is not on the sheet of N091. I read Sections 1, 2 and 7 there, not Sections 3–6.

**Remarks.** (1) $\int_0^{\Lambda}\ell J_1(r\ell)\frac{d\ell}r=r^{-3}\int_0^{r\Lambda}vJ_1(v)dv=O(r^{-5/2}\Lambda^{1/2})$ on a chord of length $\Lambda$; the chords of one direction form a set of width $\le CR$. This gives $CR^{3/2}r^{-5/2}$, then $\|J_2\tilde N_L\|_2^2\le CR^{3/2}L^{1/2}$ and a total of $CR^{7/8}$ for the norm. Correct. (2) His $S_4$ and my $\Lambda=4\pi n^2S_4$ (`check_order4.py`) were computed with different programs for different $n$: his range $0.40$–$1.28$ becomes $5.0$–$16.1$, mine is $4.995$–$16.03$. (i) The density of the sum of three unit vectors has only a logarithmic singularity (at modulus 1), so the measure of the $\delta$-disc is $O(\delta^2\log\frac1\delta)$ uniformly in the centre; Nikolskii's inequality for degree $K$ in three angles gives $(2K+1)^3$. Correct; the logarithm costs a factor $\log R$ in the final variance.

## 3. Tests

`code_second_check/check_E1_E2.py`, written independently (matrices from $e^{-i\theta J_y}$): for $n=100,300,600$ and $K\le32$, $\sup_{D\ge16K}|t_{kl}|^2D=0.64$, $\sup\tau D/K=1.43$, $\sup\kappa^2D/K^2=2.68$. The inequality of Lemma E2 for all symmetric invariant tensors, $n=120$, $(q,K)=(2,4),(3,3),(4,1),(4,2),(4,3),(5,2)$, 30 angles: the best constant is between $0.63$ and $0.996$, so it holds with constant 1 and is sharp for $q=2$.

## 4. Are the two proofs independent?

**Found independently, same main idea, different proofs of the key estimate.** Neither author saw the other text before his own proof was complete.
* *Common.* Splitting by the diameter, local functionals, truncation to $CL$ modes and the vanishing of the chaoses of order $1,2,3$ come from the proof of the cubic bound; he takes them from `constructor_A.md`, I take them from my blind reconstruction, and those two are independent of each other. The new idea is the same: two of the four factors give the decay $K^2/D$, and one further factor is averaged over directions, which gives $K/D$.
* *Different.* He bounds the matrix elements $t_{kl}$ by a discrete energy method for the recurrences in $k$ (Lemma E1), and uses the invariance of $\Delta$ to see only the diagonal of $T^*T$. I do not use matrix elements: I bound $\Pi_y$ by a localization operator, integrate over $y$, and compute the eigenvalues of the resulting one-particle operator from the mass of one mode in a disc, with the differential equation in $\theta$. My Proposition 2 does not need the invariance of the functionals.

So the exponent has two complete proofs and, with this check, two readers for his. An error in the common part (truncation, second chaos) would affect both; that part has passed its own audit and blind reconstruction.

## 5. Which proof is better

For the **sheet** the statements coincide; use the wording in Section 6. For the **paper** I recommend a combination that is shorter than both. With $A=\Pi_x\Pi_y$ and the kernel $\tau_x$ of $J_q\Delta(x)$, $q\ge2$, one line gives
$$|\langle\tau_x,\tau_y\rangle|=|\langle\Pi_y^{(1)}\tau_x,A^{(3)}\cdots A^{(q)}\Pi_x^{(2)}\tau_y\rangle|\le\kappa^{q-2}\|\Pi_y^{(1)}\tau_x\|\|\Pi_x^{(1)}\tau_y\|$$
(my Step 1, instead of the polar decomposition), and his invariance argument gives $\|\Pi_y^{(1)}\tau_x\|^2=\sum_k\|\Pi_ye_k^x\|^2\|\Phi_k\|^2\le\tau\|\tau_x\|^2$ (instead of my Steps 2 and 3). The two bounds $\tau\le CK/D$, $\kappa^2\le CK^2/D$ follow from $\Pi_y\le\frac CK\int_{B(y,CK)}K_z\otimes K_zdz$ and the pointwise bound $e_k^x(z)^2\le C/D(x,z)$ for $D\ge C|k|$, both from the same differential equation. Then neither recurrences, nor Szegő's asymptotics, nor my Lemma 1 are needed.

## 6. The reduction, checked once more; text for the sheet

For powers of two $L$ the bound is
$$\|N(f_n)-\mathbb EN(f_n)\|_2\le Cn\sum_{L\le\sqrt n}L^{-1/2}m_n(L)\Bigl(1+\log\frac n{L^2}\Bigr)^{1/2}+C\sum_{\sqrt n<L\le n/40}\Bigl(\frac nL\Bigr)^{3/2}m_n(L)+Cn\sqrt{\log n}.$$
Let $m_n(L)\le AL^a$. *Second sum:* $n^{3/2}\sum_{L>\sqrt n}L^{a-3/2}\le Cn^{3/4+a/2}$ for all $a\le1$. *First sum:* with $L\approx2^{-l}\sqrt n$ it is $n^{3/4+a/2}\sum_{l\ge0}2^{-l(a-1/2)}(3+2l)^{1/2}$ over $l\le C\log n$. This is $\le C(a-\frac12)^{-3/2}n^{3/4+a/2}$ if $a>\frac12$, $\le Cn(\log n)^{3/2}$ if $a=\frac12$, and $\le C(\frac12-a)^{-1}n(\log n)^{1/2}$ if $a<\frac12$ (here the small scales dominate). Squares: exponents $\frac32+a$, $2$, $2$. At $a=1$: $\frac52$; the three cases agree at $a=\frac12$ up to powers of $\log n$. The ranges in (d) and in my Theorem 2 are correct.

> **Theorem.** There is an absolute constant $C$ such that $\operatorname{Var}N(f_n)\le Cn^{5/2}$ for all $n\ge1$. For the random plane wave $\operatorname{Var}N(R)\le CR^{5/2}$ for all $R\ge1$, and $R^{-5/2}\operatorname{Var}N(R)\to0$.
>
> **Reduction.** For $n\ge40$ and $1\le L\le n/40$ let $m_n(L)$ be the $L^2$ norm of the number of nodal components of $f_n$ that are contained in a fixed disc of radius $4L/n$ and have diameter between $\frac L{4n}$ and $\frac{4L}n$. Always $m_n(L)\le CL$. Let $0\le a\le1$ and $A\ge1$. If $m_n(L)\le AL^a$ for all these $L$ (for the given $n$), then
> $$\operatorname{Var}N(f_n)\le\begin{cases}C_aA^2\,n^{3/2+a},&\frac12<a\le1,\\ CA^2\,n^2(\log n)^3,&a=\frac12,\\ C_aA^2\,n^2\log n,&0\le a<\frac12 .\end{cases}$$
> So the upper half $n^{2+o(1)}$ of the conjecture would follow from $m_n(L)\le L^{1/2+o(1)}$, uniformly in $n$.

($R^{-5/2}\operatorname{Var}N(R)\to0$ is the addition in Section 5 of my report B; it follows from $m(L)=o(L)$, which is Lemma 7.1 of `constructor_A.md`. For the sphere it is not known without the theorem on large components.)

**Combination with the theorem on large components.** It gives $n^{5/2-c}$ and $R^{5/2-c}$ with the *same* $c$ as in (7.3) and in Theorem 2 of this target, and not more by this method: the sum over $L$ is dominated by $L\approx\sqrt n$, where the bound is $n^{3/2}m_n(\sqrt n)^2\le Cn^{3/2}\cdot n^{1-c}$. (If $c$ were $\ge\frac12$, the result would be $n^{2+o(1)}$.) It is enough to have the bound for arcs with spans between $n^{1/2-\delta}$ and $n^{1/2+\delta}$ wavelengths.

## 7. Small remarks (none necessary)

1. Lemma E1, plane: say that there are at most $2K$ steps.
2. (E3): the first formula holds with the factor $\frac1{4\pi}$; the inequality as printed is true.
3. (c): name (7.3) on the sphere as the statement that is used, not "the theorem on large nodal components of problem N091" (see Section 2). The accepted wording for the sheet should be changed in the same way, or (7.3) should be added to the sheet of N091.
4. One can add $R^{-5/2}\operatorname{Var}N(R)\to0$ to (b).
