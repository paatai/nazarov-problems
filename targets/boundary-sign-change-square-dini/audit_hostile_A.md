Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N099, follow-up: finite measure of $\mathcal Z(h)$ under the square Dini condition; quadratic dimension bound)

**Target:** `targets/boundary-sign-change-square-dini/constructor_A.md`, md5 35b5dd7962ad732486f97401bbbb2a16 (unchanged at the end of the audit); statements `blind_statements_A.md`, md5 fccffa8221422039935fa9d3a8138d7f.
**Time:** 22 December 2026, 04:10–04:34 PT (verdicts saved at 04:29 PT).
**Read:** the target, `constructor_A2.md`, and the statements file named in the task; the quoted project results (`boundary-doubling-modulus`, Lemmas 1.1 and 4; `boundary-singular-set-dimension`, Lemma 2.2; both verified) and the companion `boundary-sign-change-lipschitz` (verified). I opened no blind reconstruction and no hints file.
**Program:** `code_audit_A/recursion_2d.py`, output `.txt`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| **Theorem 1** (square Dini, bounded index: $\mathcal N(\mathcal Z(h)\cap B_{1/8},t)\le Ct^{-(d-2)}$, rectifiable) | **VALID** | new as far as I can tell; known for Dini domains (Kenig–Zhao) |
| **Theorem 2** (square Dini, no bound for the index: $\sigma$-finite and rectifiable outside the set of unbounded index) | **VALID** | new as far as I can tell |
| **Theorem 3** ($\overline{\dim}_M\le d-2+C(d,\Lambda)\tau^2$) | **VALID** | new as far as I can tell; the square law for sets close to planes is due to Mattila and Vuorinen (R1) |
| **Corollary 4** (square Dini is necessary and sufficient; the order $\tau^2$ is optimal) | **VALID**, with the verified companion | new as far as I can tell |
| Lemmas 2.1, 3.1, 4.1, 5.1, Corollary 2.2, Proposition 6.1 | **VALID** | – |

I recomputed every step and found no gap. The required changes (Section 2) concern credits and wording; no step of a proof changes. Theorems 2 and 3 have a second derivation (Section 6), which uses neither the theorem of Naber and Valtorta nor Lemma 5.1 and Proposition 6.1.

## 2. Required changes

- **R1 (credit).** P. Mattila, M. Vuorinen, *Linear approximation property, Minkowski dimension, and quasiconformal spheres*, J. London Math. Soc. (2) 42 (1990), 249–266, Theorem 4.16: if for every $p\in E$ and every small $r$ the set $E\cap B(p,r)$ lies in the $\delta r$-neighbourhood of a $k$-plane through $p$, then $\overline{\dim}_ME\le k+C(k)\delta^2$; the order $\delta^2$ is optimal. By Lemmas 2.1 and 3.1 the points of one degree have this property with $\delta=C\tau$. So the square in Theorem 3 comes from a known principle, and this has to be said in Section 0 or 8 and on the sheet.
- **R2 (7.4).** "For all $q\in\partial\Omega_f$ with $|q'|\le\frac12$" must read "for all $q\in S_f$ …" (item 1 of `constructor_A2.md`; correct).
- **R3 (scope).** The second of the "Further questions" of Gallegos (is the set $(d-2)$-rectifiable?) is answered as well: yes under the hypotheses of Theorem 1. The additional equivalent condition (d) in item 2 of `constructor_A2.md` is correct, since a $(d-2)$-rectifiable set has $\sigma$-finite $\mathcal H^{d-2}$ measure.
- **R4 (remarks after Corollary 4).** "That theorem concerns the larger set $\{h=0,\nabla h=0\}$": on the boundary of a Dini domain the two sets are equal (Gallegos, Proposition 1.9). Write: "that theorem also treats the interior singular set; on the boundary of a Dini domain $\{\nabla h=0\}=\mathcal Z(h)$. For $\{\nabla h=0\}$ the Dini condition is sharp [KZ2]."
- **R5 (Remark 2 in Section 8).** "$\mathcal Z(h)$ need not have tangent planes in the sense of a $C^1$ manifold" is not proved. I believe it (companion construction with $\sum\tau_k^2<\infty=\sum\tau_k$: at points where the slopes of all generations have the same sign the direction turns by an infinite angle), but it has to be marked as a heuristic remark.
- **R6 (bibliography).** [ENV] Paper No. 45; [G] no. 4, Paper No. 113; [KZ2] Adv. Nonlinear Stud. 23 (2023), no. 1, 20220058; [KZ1] no. 1, 1–88, with a correction on pp. 373–374. The other data are right (Crossref).

*Optional.* In Theorem 1 the constant depends only on $d$, $\omega$, $\sup|\nabla f|$ and $S(h)$: in 7.1 the radius $R$ is fixed by conditions on $\omega$, $\sup|\nabla f|$ and $m$ only. A stronger statement is in Section 7.

## 3. The proofs, step by step

| Step | Result | What was recomputed |
|---|---|---|
| (F), examples (i), (ii), (1.1) | correct | $B(p,s)\subset B(x,65R)$; Lemma 1.1 needs $\omega(2s)\le\frac1{4(1+L)}$, $s\le\frac14$; $\theta\le\frac1{10}$ from $\omega(128R)\le\frac1{20}$ |
| $(H_m)$ passes to smaller balls | correct | $B(y,R')\subset B(x,R)$ forces $y=x$ or $R'\le R/2$; then $B(y,65R')\subset B(x,33R)$ |
| (2.1), (2.2) | correct | at $r_p/2$ the index is $\le\mu_{m-1}-\frac12$, so (Q2) applies, also for $r_p=2R$; exponents $m+\frac12$ and $m-\frac12-\frac1{4\log2}=m-0.8607$; only the second one needs $r\ge r_p$ |
| Lemma 2.1, Step 1 | correct | boundary values of $h-Q_r$ are $-Q_r=O(\theta M)$ because $Q_r$ vanishes on $\nu_p^\perp$; $w_1$ is compared with the solution in the half-ball at the cost $\theta^{1/2}\mathbf e(r)$, on both parts of $\partial U$; $C$ in (2.3) does not depend on $\lambda$; order $\lambda\to\tau_m$. The exceptional sets are graphs over $\mathbb S^{d-2}$ (since $\rho^2+g^2$ increases along rays), so they have capacity $0$ |
| Steps 2, 3 | correct | $\lambda^{m-7/8-l}\le\lambda^{1/8}$ for $l\le m-1$; the recursion for the lower degrees starts at the scale $r_p$ with a bounded value; the double sum gives the weight $\lambda^{\lvert j\rvert\alpha}$ |
| Corollary 2.2 | correct | Schur's test; scales $s<t$ contribute $\theta(t)^2\le C\int_t^{2t}\theta^2\frac{ds}s$ |
| Lemma 3.1 | correct | part of degree $m-1$ of $P(v+x)-Q(x)$; only the homogeneity of $Q$ is used, so the different normals $\nu_p,\nu_q$ do not matter; $\mathbf q(\xi)>0$ because $(x\cdot\nu)^m$ is not harmonic for $m\ge2$; $\xi$ depends on $p,r$ only |
| Lemma 4.1 | correct | (4.2) for radii up to $16r$ uses (4.1) only below $r$; $\beta_\mu(p_i,s)=0$ for $s\le r_i$ and $r_j<s$ for $p_j\in B(p_i,s)$, both by disjointness; scales $4\bar s\in(4r_i,8r]$, $2\bar s\in(2r_j,4r]$ lie in the range of $\delta_0$; exchange of the sums; radius between $3\varrho$ and $6\varrho\le12r$; the constant in (4.1) is exactly the constant of the quoted theorem, so $C_5$ depends on $d$ only |
| Lemma 5.1 | correct | growth $\lvert x\rvert^{m+1/2}$ at infinity and $\lvert x\rvert^{m-7/8}$ at $0$ force degree $m$; periods of a polynomial form a linear space; if $\dim W=d-2$, then $P=c_0\operatorname{Im}(x\cdot e+ix_d)^m$ and $\partial_dP=c_0m(x\cdot e)^{m-1}$ on $x_d=0$; $p_i\in\mathcal Z$ enters through (Q1), $r_{p_i}\ge\kappa$ through (2.1) |
| Proposition 6.1 | correct | $A(T)<\infty$; $R_1=4\rho r/\kappa_m$ is a power of $2$, $R_1\le\frac1{16}$, $B(z_j,R_1)\subset B(x,1)$; $\rho^{-(d-3)}(4\rho)^{d-2}=4^{d-2}\rho$; $r_q>\delta r\ge4R_2$ gives $(H_{m-1})$ on $B(y,R_2)$; $r_p^*$ is dyadic because $\kappa$ is; $C_7'$ and $C_5$ do not depend on $m$, so $\rho$ can be fixed before $\delta,\kappa_m,\tau_m$ |
| 7.1–7.3 | correct | $\omega(0+)=0$ follows from the square Dini condition; the pieces $E_{m,i}$ are Borel ($\mathcal Z(h)$ is relatively closed, $N_h(\cdot,r)$ is continuous on $\partial\Omega$), and countably many balls suffice; in Theorem 3 the maximal $Q$ satisfies $\log Q\ge\frac{\tau_m^2}{2\tau^2}$, $q$ is a power of $2$, the centres stay in $\lvert x\rvert\le\frac3{16}$ |
| 7.4 | correct with R2 | localization by compactness; $\nabla\tilde f$ has the modulus $\omega(\frac r2)\le\omega(r)$; index $\le7\log2+C\tau$ on the scales $2^{-9}\le r\le2^{-8}$ at all points of $S_f$; $d\ge4$ by Fubini |

**The points named in the task.**
- *Almost monotonicity without convexity.* No frequency function is used. (Q2) replaces it: the index cannot pass a half-integer level. This is legitimate because $\tau_m(1+\mu_m)$ is small.
- *$\beta$-numbers and the error $\omega^2$.* The distance $D(p,r)$ to the homogeneous polynomials satisfies a *linear* recursion with the forcing term $\theta(r)$. The square appears only when $\beta^2\lesssim D^2$ is summed. The planes for different scales may turn; the theorem of Naber and Valtorta does not need that they converge.
- *Splitting near the boundary.* Lemma 3.1 is quantitative (linear in $D$). Lemma 5.1 is a compactness lemma. That is enough, because its constants enter only through $\delta$.
- *$d=3$.* $(d-3)$-planes are points, $V$ lies in one ball of radius $\rho r$, there is one $z_j$, and the factor is $4\rho$. All steps remain true.
- *An example against Lemma 5.1.* $h=x_3(3x_1^2+\varepsilon x_2^2-\varepsilon)-(1+\frac\varepsilon3)x_3^3$ in the half-space, $m=3$. The points $q=(0,\pm1,0)$ have $r_q\approx\varepsilon$, the points of $\mathcal Z$ near $x_2=0$ have $r_p\approx\sqrt\varepsilon$. So $r_q\le\delta$ excludes $r_p\ge\kappa$ if $\delta\ll\kappa^2$, as the lemma says.

*Numerical test* (exact solutions in the plane by a conformal map, 24 scales, 60 random cases with and without a part of lower degree): the quotient of the two sides of Lemma 2.1 with $\alpha=\frac12$ is at most $0.65$; $D$ is linear in the size of the perturbation; for $\theta_j\approx0.05/(\sqrt j\log j)$ the sum of $D^2$ is $0.007$.

## 4. External theorems and quoted results

- **Naber–Valtorta**, arXiv:1504.02043, Theorem 3.4: quoted correctly. In the source the condition is required only for balls with $\mu(B(z,r))\ge\epsilon_nr^k$ and $\beta$ is set to $0$ on small mass; the version in the target asks for more. The proof there is only sketched ("up to minor differences"). This does no harm: **Edelen–Naber–Valtorta**, Theorem 2.20 U), has a complete proof and suffices. Apply it in $B(z,2r)$ with $\mu_i=1$, $M=1$: the double integral over $s\le4r$ is bounded as in the target (now with $\bar s\le4r$, $4\bar s\le16r\le16\rho_0$), and Chebyshev's inequality gives (4.1) with a constant that depends only on $d$.
- **Azzam–Tolsa**, arXiv:1501.01572, Corollary 1.3: $E$ is $\mathcal H^n$-measurable, $\mathcal H^n(E)<\infty$, $\int_0^1\beta_2^2\frac{dr}r<\infty$ almost everywhere on $E$. All hypotheses are verified in 7.2.
- **(Q1), (Q2)**: the hypotheses are exactly those of the verified lemmas (flatness in $B(p,2r)$, respectively in $B(p,64r_0)$ with $\tau(1+\mu_l)\le c_1$), and (F) contains them.

## 5. What is known, and what is new

- *$C^{1,\mathrm{Dini}}$ domains:* $\{h=|\nabla h|=0\}$, up to the boundary, has finite $(d-2)$-dimensional Minkowski content and is rectifiable (Kenig–Zhao 2022, Theorem 1.1). For this set the Dini condition is sharp (Kenig–Zhao 2023, positive functions). At the boundary it is equal to $\mathcal Z(h)$ in Dini domains (Gallegos 2023, Proposition 1.9). Critical sets: Kenig–Zhao 2025 and Jiang–Wang 2026 (Theorem 1.7). With potentials: Wang–Zhu, arXiv:2609.21988.
- *Convex domains:* dimension bounds (McCurdy 2023); the finiteness of the content on the regular part of the boundary is called open there.
- *Small Lipschitz constant:* $d-1-\epsilon_1$ (Gallegos 2023); quasiconvex domains: Cai 2025. *$C^1$:* $\mathcal H^{d-1}(\{\partial_\nu h=0\})=0$ (Tolsa 2023); $\overline{\dim}_M\mathcal Z(h)\le d-2$ (this project), for a bounded index in substance Kenig–Zhao 2025 with Jiang–Wang 2026, Theorem 4.8.
- *In the interior* Jiang and Wang need Dini coefficients for finite measure. They control the turning of the tangent maps, which is a first order effect, and for that Dini is the right condition.
- *Square Dini conditions* are classical where only squares of deviations matter: Carleson 1967 (boundary values of quasiconformal maps), Fabes–Jerison–Kenig 1984 (elliptic measure), Maz'ya–McOwen.
- *Searches* (22 December 2026): arXiv, 18 queries (square Dini; singular set, nodal set, unique continuation, doubling index, frequency function with boundary); papers citing Kenig–Zhao 2022, 2023 and Gallegos 2023; DataCite, 10 queries; the survey of Kenig and Zhao (La Matematica 5 (2026), 34) and the thesis of Gallegos (2025). Nothing on $\mathcal Z(h)$ for moduli that are not Dini, and no bound of the form $d-2+C\tau^2$.

**Novelty verdict:** Theorems 1–3 and Corollary 4 are new as far as I can tell, with the credit R1.

## 6. A second route to Theorems 2 and 3

Let $k=d-2$. **(MV)** *There are $\delta_0,C>0$, depending on $k$: let $E\subset\mathbb R^d$, $0<t\le R_0$, $\delta(\cdot)\le\delta_0$, and let $E\cap B(p,r)$ lie in the $\delta(r)r$-neighbourhood of a $k$-plane through $p$, for all $p\in E$ and $r=2^{-i}R_0\ge t$. Then $\mathcal N(E\cap B(p,R_0),t)\le C(\frac{R_0}t)^k\exp\bigl(C\sum_{2^{-i}R_0\ge t}\delta(2^{-i}R_0)^2\bigr)$ for $p\in E$.* This is the proof of Theorem 4.16 of Mattila and Vuorinen with a $\delta$ that depends on the scale. One step replaces a thin cylinder over a $k$-cube of half side $r$ by $(2N)^k$ cylinders over $k$-cubes of half side $(1+C\delta^2)\frac r{2N}$, $N=N(k)$.

**Theorem 2, finite measure.** For $E=E_{m,i}\cap B(x,\frac R4)$ Lemmas 2.1 (with $r_p=0$) and 3.1 give (MV) with $\delta(r)=C(\bar D(2r)+\bar D(4r)+\theta(4r))$, which is square summable. So $\mathcal N(E,t)\le Ct^{-k}$.

**Claim.** *For every $m$ there are $\tau,\kappa\in(0,1)$ and $A,B<\infty$, depending on $d,m$: if (F) holds with $\theta\le\tau$ and $N_h(p,s)\le\mu_m$ for $p\in\partial\Omega\cap B(x,R)$, $s\in\mathcal D$, then for $t\in\mathcal D$*
$$\mathcal N(\mathcal Z\cap B(x,\kappa R),t)\le A\Bigl(\frac Rt\Bigr)^k\Bigl(1+\log\frac Rt\Bigr)^m\exp\Bigl(B\int_t^{64R}\theta(s)^2\frac{ds}s\Bigr).$$
*Proof.* Induction on $m$; for $m=1$ the set is empty by (Q1). Let $m\ge2$ and $\mathcal Z_s=\{p\in\mathcal Z:r_p\le s\}$.
(i) For $p,q\in\mathcal Z_s$ and $Ms\le r\le\frac RM$, Lemmas 2.1 and 3.1 give (MV) with $\delta(r)\le C[\sum_\sigma\min(\frac r\sigma,\frac\sigma r)^\alpha\theta(\sigma)+(\frac rR)^\alpha+(\frac sr)^\alpha]$. This is $\le\delta_0$ if $M$ is large and $\tau$ is small, and $\sum\delta(r)^2\le C(1+\int_s^{64R}\theta^2\frac{d\sigma}\sigma)$. So for every fixed $\eta$: $\mathcal N(\mathcal Z_s\cap B(x,\kappa R),\eta s)\le C_\eta(\frac Rs)^k\exp(C\int_s^{64R}\theta^2\frac{d\sigma}\sigma)$.
(ii) Let $r_p=s>t$. Then $N_h(p,\frac s2)\le\mu_{m-1}-\frac12$. There are $i_0,\eta$, depending on $d,m$, with $N_h(q,2^{-i_0}s)\le\mu_{m-1}-\frac12$ for all $q\in\partial\Omega\cap B(p,\eta s)$. By compactness it is enough to see this for a function $v$ in the half-space with $\int_{B_\varrho}v^2=\sum_lb_l\varrho^{2l+d}$, $\sum b_l=1$, $\sum b_l2^{2l+d}\le e^{\mu_{m-1}-1/2}$. Then $\sum_{l\ge m}b_l\le\frac12e^{-1/2}<\frac13$, so the index of $v$ at $0$ and radius $2^{-i}$ is at most $\mu_{m-1}-\log2+2\cdot4^{-i}$. By (Q2) the hypothesis for $m-1$ holds in a ball $B(p,c s)$, $c=c(d,m)$.
(iii) The points with $r_p\le t$ are counted by (i). For each $s=2^jt\le2R$ cover the points with $r_p=s$ by the balls of (i) with a small $\eta$ and use the induction hypothesis in each of them; $(\frac Rs)^k(\frac st)^k=(\frac Rt)^k$, and there are at most $2+\log_2\frac Rt$ values of $s$. $\square$

For $\theta\equiv\tau$ the Claim gives Theorem 3 (start with (Q2) at the radius $r_0$). Under the square Dini condition it gives Theorem 1 up to a power of $\log\frac1t$. So the quoted Reifenberg theorem, Lemma 5.1 and the choice of $\rho$ in Proposition 6.1 serve exactly to remove this logarithm.

## 7. Optional: one estimate that contains Theorems 1 and 3 (mine; needs a second check before it is used)

**Theorem U.** *For every $\Lambda$ there are $\tau_\Lambda,C_\Lambda>0$, depending on $d,\Lambda$: let $0<r_0\le2^{-10}$, let $\theta:(0,64r_0]\to[0,\tau_\Lambda]$ be nondecreasing, let (F) hold with $R=r_0$ and this $\theta$ for all $x\in\partial\Omega$, $|x|\le\frac3{16}$, and let $N_h(p,r_0)\le\Lambda$ for $p\in\partial\Omega\cap B_{1/4}$. Then for $0<t\le r_0$*
$$\mathcal N(\mathcal Z(h)\cap B_{1/8},t)\le C(d,\Lambda,r_0)\,t^{-(d-2)}\exp\Bigl(C_\Lambda\int_t^{64r_0}\theta(s)^2\,\frac{ds}s\Bigr).$$

*Proof.* Let $m$ be the least integer with $\Lambda\le\mu_m-\frac12$. By (Q2) $N_h(p,2^{-i}r_0)\le\mu_m$ for all $i\ge0$, if $\tau_\Lambda$ is small. Let $K=\max(A_m,1)(2/\kappa_m)^k$ with $A_m,\kappa_m$ from Proposition 6.1. Put $R_0=r_0$. Given $R_j$, let $Q_j$ be the largest power of $2$ with $\int_{R_j/Q_j}^{64R_j}\theta^2\frac{ds}s\le\tau_m^2$ ($Q_j=\infty$ if there is no largest one), and $R_{j+1}=\frac{2R_j}{\kappa_mQ_j}$. If $\tau_\Lambda$ is small, all $Q_j$ are so large that $R_{j+1}\le\frac{\kappa_m}{256}R_j$. As in 7.3, $\mathcal Z(h)\cap B(x,\kappa_mR_j)$ is covered by $A_mQ_j^k\le K(R_j/R_{j+1})^k$ balls $B(x',\kappa_mR_{j+1})$ with $x'\in\mathcal Z(h)$. Let $t=2^{-i}r_0$ and let $J$ be the largest $j$ with $R_j\ge t$. Then $\int_t^{64R_J}\theta^2\frac{ds}s\le\tau_m^2$, because $Q_J=\infty$ or $\frac{R_J}{Q_J}=\frac{\kappa_m}2R_{J+1}<t$. So Proposition 6.1 holds for $(x',R_J,t)$, and
$$\mathcal N(\mathcal Z(h)\cap B(x,\kappa_mr_0),t)\le K^J\Bigl(\frac{r_0}{R_J}\Bigr)^kA_m\Bigl(\frac{R_J}t\Bigr)^k\le K^{J+1}\Bigl(\frac{r_0}t\Bigr)^k .$$
For $j<J$ the integral of $\theta^2\frac{ds}s$ over $I_j=[\frac{R_j}{2Q_j},64R_j]=[\frac{\kappa_m}4R_{j+1},64R_j]$ is larger than $\tau_m^2$. Since $64R_{j+2}\le\frac{\kappa_m}4R_{j+1}$, a point lies in at most two of these intervals, and $I_j\subset[\frac{\kappa_m}4t,64r_0]$. So $J\tau_m^2\le2\int_t^{64r_0}\theta^2\frac{ds}s+2\tau_\Lambda^2\log\frac4{\kappa_m}$, that is, $J\le1+\frac2{\tau_m^2}\int_t^{64r_0}\theta^2\frac{ds}s$. $\square$

- $\theta\equiv\tau$: Theorem 3. $\theta(s)=2\omega(2s)$, square Dini: Theorem 1, with a constant that depends only on $d,\omega,\sup|\nabla f|,S(h)$. For *every* $C^1$ domain and every $h$ with bounded index: $\mathcal N\le Ct^{-(d-2)}\exp(C\int_t^1\omega^2\frac{ds}s)$.
- *Optimal up to the constants in the exponent.* In the companion (first proof, 5.5) $\sum_{k'\le k}\tau_{k'}^2\ge c\int_{\sigma_k}^1\omega^2\frac{ds}s-C$, so by (5.2), (5.3) there $\mu(B(x,r))\le Cr^{d-2}\exp(-c\int_r^1\omega^2\frac{ds}s)$. Hence $\mathcal N(\mathcal Z(h)\cap B_{1/8},t)\ge ct^{-(d-2)}\exp(c\int_t^1\omega^2\frac{ds}s)$ for these examples.

## 8. Accepted wording for the sheet

> **Theorem 5.** Let $d\ge3$, and let $\Omega$, $f$, $h$, $\mathcal Z(h)$ be as in Theorem 3.
> (a) Let $f\in C^1$ and $|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|)$ with a nondecreasing $\omega$ and $\int_0^1\omega(r)^2\frac{dr}r<\infty$ (*square Dini condition*), and let the index be bounded: $\sup\{N_h(p,r):p\in\partial\Omega\cap B(0,\frac14),0<r<\frac1{16}\}<\infty$. Then $\mathcal N(\mathcal Z(h)\cap B(0,\frac18),t)\le Ct^{-(d-2)}$ for $0<t<1$. So the $(d-2)$-dimensional Hausdorff measure of this set is finite; and the set is $(d-2)$-rectifiable.
> (b) Let $f$ be as in (a) and $h$ arbitrary. Remove from $\mathcal Z(h)$ the points with unbounded index. The rest is a countable union of sets of finite $(d-2)$-dimensional measure, and it is $(d-2)$-rectifiable.
> (c) For every $\Lambda$ there are $\tau_\Lambda,C_\Lambda>0$, depending only on $d$ and $\Lambda$: if $\operatorname{Lip}f\le\tau\le\tau_\Lambda$ and $N_h(p,r_0)\le\Lambda$ for all $p\in\partial\Omega\cap B(0,\frac14)$ and one $r_0\in(0,2^{-10}]$, then $\overline{\dim}_M(\mathcal Z(h)\cap B(0,\frac18))\le d-2+C_\Lambda\tau^2$.

With Theorem 4: *for functions with bounded index the square Dini condition is necessary and sufficient for finite (equivalently: $\sigma$-finite) measure and for rectifiability in all domains with the modulus $\omega$, and the order $\tau^2$ is the right one.* Not allowed: "for all harmonic functions" without the hypothesis on the index in (a); "$C(d)\tau^2$" in (c); any statement about $\{\partial_\nu h=0\}$ or about variable coefficients. Credits next to the theorem: Naber–Valtorta, Azzam–Tolsa, Mattila–Vuorinen, Kenig–Zhao, Gallegos.

*Open:* finite measure in square Dini domains if the index is unbounded; a constant in (c) that does not depend on the index.
