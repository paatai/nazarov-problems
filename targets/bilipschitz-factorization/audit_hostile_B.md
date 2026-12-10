# Hostile audit B — N082, second pass: `constructor_B.md`

Auditor role: hostile referee (protocol `targets/ROLES.md`). Goal: find a fatal error.
Version audited: `constructor_B.md`, 436 lines, md5 `0fbb4f2b8d979fe3ad4f333bf07a62b2` (computed at the start of the audit,
Dec 10, 2026, 12:50 UTC). Also read: `NOTE.md`, `AUDIT.md`, `paper/bilipschitz-factorization/main.tex` (= [P]; all of §§1–8), the NPS source
`data/src/P034/main.tex` (§3, Lemmas 3.3–3.4), `code_B/`. Not read: `blind_reconstruction_B.md`, `code_blind_B/`.
Scratch code of this audit: `code_hostile_B/` (outputs `.txt`). All runs at `nice -n 10`, at most 2 threads.
Owner directive on constants respected: constants are only checked for validity where the proof needs them; nothing is optimized.

Status: complete (Dec 10, 2026, 13:10 UTC).

## 0. Summary

**Overall verdict: VALID WITH FIXES.** There is no fatal, serious or moderate error. One minor fix is needed (C3-a, one line) and
one wording correction outside the proofs (S-a); three further points are optional (§9).

- **Lemma C: VALID.** The uniformity in $N$ is genuine.
  - Because $j|p_j|=1$, the lower-order Taylor terms form a geometric series in $\delta/r$. Its sum is bounded by $4\delta/r$ for every $N$.
  - The other errors are $3\Lambda r^2\le r$ (Helmholtz corrections), $16Gr/N$ (division by $\varphi$) and $Gr$ (variation of $m$).
  - In total the error is $\le A(\delta/r+r)$ with $A=16+97G$.
  - An independent 80-digit check ($N\le2000$, $\beta\approx0.58$, proved range non-empty) shows no growth in $N$.
- **Lemma M: VALID; KNOWN.** It is the upper half of Belinskiĭ's modulus inequality.
- **Proposition P: VALID.**
  - The Dini sum over dyadic scales is bounded by its two end values, independently of $\delta$.
  - The composition with $h_0^{-1}$ is correct.
  - Mori is applied only to $h$, a $K$-qc self-map of $\mathbb D$ fixing $0$, so within its hypotheses.
- **Theorem 1: VALID.** No derivative bound and no compactness argument is used; only Lemma C, $\|\mu\|_\infty\le k_\varphi$, Mori and Lemma M.
- **Theorem 2: VALID.**
  - Every lemma of [P] is used within its hypotheses.
  - Theorem 1 supplies the equi-Lipschitz bound that Remark rem:missing lacked.
  - Hurwitz's theorem correctly replaces the normal-family step.
- **Corollary 3: VALID WITH FIXES.** "(S) holds" needs $\inf\varphi>0$, i.e. $c_1|\lambda|<1$ (or the bound from NPS's proof).
- **Scope: correct.** Only the NPS map is ruled out; (Lip), (BL) and (C¹) stay open.
- **Numerics.** (N1) and 30 runs of (N2) are reproduced exactly. My independent Lemma C test and a true-coefficient FFT test of the
  mechanism are consistent. The ratio $S(1)/S(R)$ lies in $[1.29,1.80]$ for all $N\le64$ and all $\delta$ tested; it is $>1$, and it is
  flat for $16\le N\le64$.
- **Novelty.** Lemma M is KNOWN, and the method of Proposition P is known. Lemma C, Theorem 1, Theorem 2 and Corollary 3 are NEW AS FAR AS WE CAN TELL.

## 1. Lemma C (§2): the Beltrami coefficient near $z^*$, uniformly in $N$

Re-derived line by line.

*Helmholtz bounds.* For $j\ge1$, $t\le1$: $|E_j(t)-1|\le e^{|\lambda|t/4}-1\le\Lambda t$ and $|E_j'(t)|\le\Lambda$, from $j!/(j+k)!\le1$.
Correct. I also checked the three-term identity $E_{j-1}=E_j-\frac{\lambda t}{4j(j+1)}E_{j+1}$ from the series and used it in my code.

*Step 1.* $\partial_\zeta(\zeta^jE_j(\zeta\bar\zeta))=j\zeta^{j-1}E_j+\zeta^j\bar\zeta E_j'$, $\partial_\zeta(\bar\zeta^jE_j)=\bar\zeta^{j+1}E_j'$ ($E_j$ real). With
$jp_j=e^{i\alpha}$, dividing the $j$-th term by $e^{i\alpha}\delta^{-N}\zeta^{N-1}$ gives $(\delta/\zeta)^{N-j}\bigl[E_j+|\zeta|^2E_j'/j+e^{-2i\alpha}\bar\zeta^{j+1}E_j'/(j\zeta^{j-1})\bigr]$.
The bracket has modulus $\le1+3\Lambda r^2$ for every $j$, and the $j=N$ bracket minus $1$ has modulus $\le3\Lambda r^2$. So
$|\mathcal R|\le3\Lambda r^2+(1+3\Lambda r^2)\sum_{k=1}^{N-1}(\delta/r)^k$. The geometric series is bounded by $\frac{\delta/r}{1-\delta/r}\le2\delta/r$
for **every** $N$; nothing else depends on $N$. Then $3\Lambda r\le\frac{3\Lambda}{1+3\Lambda}<1$ gives $3\Lambda r^2\le r$ and $1+3\Lambda r^2\le2$.
So $|\mathcal R|\le r+4\delta/r\le4(\delta/r+r)\le a(\delta/r+r)\le\frac12$ (using $a\ge4$ and $\delta/r\le1/C_1\le1/(4a)$, $r\le r_1\le1/(4a)$).
Correct.

*Step 2.* $\frac1{N-k}\le\frac{k+1}N\iff k(N-1-k)\ge0$, true for $0\le k\le N-1$. Hence
$\sum_{j\le N}x^j/j\le\frac{x^N}N(1-1/x)^{-2}\le4x^N/N$ for $x\ge2$ (here $x\ge C_1\ge16$). With $|E_j|\le1+\Lambda r^2\le2$:
$|F_\delta|\le8x^N/N$, $|\partial_zF_\delta|\ge\frac14x^N/r$, so $|F_\delta|/|\partial_zF_\delta|\le32r/N$. Correct; the bound even improves with $N$.

*Step 3.* $|\partial_z\varphi|=\frac12|\nabla\varphi|$ for real $\varphi$; $|\mathcal S|\le16Gr/N\le16Gr$ on $\overline{D(z^*,s_0)}$ ($r\le r_1\le s_0$).
$|\eta|\le|\mathcal R|+|\mathcal S|(1+|\mathcal R|)\le4(\delta/r+r)+24Gr\le a(\delta/r+r)$. Correct.

*Step 4.* The factor $\delta^{-N}/(2\varphi)$ is positive, so $\overline{u_z}/u_z=e^{-2i\alpha}(\bar\zeta/\zeta)^{N-1}\frac{1+\bar\eta}{1+\eta}$, and
$|\frac{1+\bar\eta}{1+\eta}-1|=\frac{2|\operatorname{Im}\eta|}{|1+\eta|}\le4|\eta|$ for $|\eta|\le\frac12$. Correct.

*Step 5.* $\nabla m=-\frac{4\varphi}{(1+\varphi^2)^2}\nabla\varphi$ and $4\varphi^2\le(1+\varphi^2)^2$ give $|\nabla m|\le|\nabla\varphi|/\varphi\le G$ on the
convex disc $\overline{D(z^*,s_0)}$. Then $|\mu_{F_\delta}-b(\bar\zeta/\zeta)^{N-1}|\le|m(z)|\cdot4|\eta|+|m(z)-m(z^*)|\le4a(\delta/r+r)+Gr$.
The last inequality of (2.2) follows from $1/C_1\le\frac{1-k_\varphi^2}{4A}$ and $r_1\le\frac{1-k_\varphi^2}{4A}$. Correct.

**The error term, exactly.** For $C_1\delta\le r\le r_1$ (with $A=G+4a=16+97G$):
(i) the lower-order Taylor terms $j<N$ contribute at most $(1+3\Lambda r^2)\frac{\delta/r}{1-\delta/r}\le4\delta/r$ to $|\mathcal R|$. This is a
geometric series because $j|p_j|=1$ for all $j$, so its sum is bounded independently of $N$.
(ii) The Helmholtz corrections of the top term contribute at most $3\Lambda r^2\le r$.
(iii) Division by $\varphi$ contributes $|\mathcal S|\le16Gr/N$.
(iv) Passing from $\eta$ to the phase costs a factor $4$.
(v) The variation of $m$ contributes at most $Gr$.
The uniformity in $N$ is genuine, including $N\to\infty$ for fixed $\delta$. The only $N$-dependent sums are the geometric series in (i)
and $\sum x^j/j$ in Step 2, and both are bounded uniformly in $N$.

**Numerics (independent).** `code_hostile_B/lemmaC_indep.py`, output `out_lemmaC_indep.txt`. My implementation is independent of
`code_B`. $E_j$ is seeded at $j=N,N+1$ from the Bessel form $j!(2/x)^jJ_j(x)$ ($I_j$ for $\lambda<0$) and obtained by the downward
recurrence above; it agrees with the series to $10^{-80}$. $u_z$ is computed by 80-digit central differences of $u=F/\varphi$, not from the
closed formula. Most importantly, I took $\varphi=2J_0(|z|)$ ($\lambda=1$), $\varphi=\frac12I_0(|z|)$ ($\lambda=-1$) and $\varphi=2J_0(\sqrt3|z|)$
($\lambda=3$). These are positive solutions bounded above and below with $\beta=|m(z^*)|\approx0.55$–$0.58$ and $k_\varphi=0.6$.
I chose $\delta=r_1/(4C_1)$, so that the proved range $[C_1\delta,r_1]$ is a genuine interval, and also used the wide range $[2\delta,\frac14]$
with $\delta=10^{-3}$. There are $N\in\{1,2,5,20,100,500,2000\}$ and 12 points per range (random points and the bottom of the range).

| $\varphi$ | proved $a$ / $A$ | $\max\lvert\eta\rvert/(\delta/r+r)$, proved range, $2\le N\le2000$ | $\max Q$, proved range | wide range $[2\delta,\frac14]$: $\max\lvert\eta\rvert/(\cdot)$, $\max Q$ |
|---|---|---|---|---|
| $2J_0(\lvert z\rvert)$ | 11.1 / 44.6 | 0.803–0.815 | $\le0.92$ | $\le1.99$, $\le1.15$ |
| $\frac12I_0(\lvert z\rvert)$ | 10.5 / 42.4 | 0.803–0.815 | $\le0.95$ | $\le1.99$, $\le1.15$ |
| $2J_0(\sqrt3\lvert z\rvert)$ | 27.3 / 110.2 | 0.801–0.847 | $\le0.83$ | $\le1.99$, $\le1.03$ |

There is no growth in $N$. The value $1.99$ on the wide range is the geometric series at $r=2\delta$, where
$\sum_k(1/2)^k=1=\frac{\delta/r}{1/2}$. This is the predicted size of term (i), so the $\delta/r$ part of the bound is sharp in order.
**Verdict on Lemma C: VALID.**

*Remark on the constructor's evidence (N1) (minor; nothing depends on it).* I reran `check_lemmaC.py`; the output is byte-identical
to `code_B/out_check_lemmaC.txt`. But (N1) tests the $N$-dependence only weakly, for two reasons.
(a) The proved range $[C_1\delta,r_1]$ is empty for $\delta=10^{-2},10^{-3}$ in all three runs ("maxQ[C1 d,r1]=0.000"), and for
$\lambda=3$ also for $\delta=10^{-6}$. The table of §6 reports the wide range and says so.
(b) The runs have $\beta=0.013$ ($\lambda=0.5$), $0.108$ ($\lambda=-0.5$) and $0.076$ ($\lambda=3$). Then $Q$ is dominated by the
$N$-independent term $|m(z)-m(z^*)|/r\approx|\nabla m|$; for example $0.111\approx G=0.144$ for $\lambda=0.5$. The $N$-dependent factor $|m|\cdot4|\eta|$ is
multiplied by $\beta$.
The independent test above, with $\beta\approx0.58$ and $\eta$ reported directly, closes this gap. *Fix (optional):* add a large-$\beta$
run, or report $|\eta|$, in §6 (N1).

## 2. Lemma M (§1): radial modulus estimate

Re-derived line by line.
- The case $d_2\le d_1$ is trivial because $\kappa\ge1$. Correct.
- (i) $\exp$ is injective on strips of height $2\pi$, so $f\circ\exp$ is qc, hence ACL there by (Q1). Two strips cover all directions.
  Fubini in $dA=t\,dt\,d\theta$ then gives, for a.e. $\theta$: the ray image $\sigma_\theta$ is absolutely continuous on $[\rho_1,\rho_2]$
  (absolute continuity in $x=\log t$ transfers to $t$), and at a.e. point of the ray $f$ is differentiable with $K_f\le\kappa(t)$.
  The identity $(|f_z|+|f_{\bar z}|)^2=K_fJ_f$ is exact. Correct.
- (ii) $t_0=\max\{t\le\rho_2:\phi\le d_1\}<\rho_2$ and $t_1=\min\{t\ge t_0:\phi\ge d_2\}$ exist by continuity. On $(t_0,t_1)$ we have
  $d_1<\phi<d_2$, and $\log\phi$ is absolutely continuous because $\phi\ge d_1>0$ ($f$ is injective). Hence
  $\log(d_2/d_1)=\int_{t_0}^{t_1}\phi'/\phi\le\int\rho(\sigma_\theta)|\sigma'_\theta|$. Correct.
- (iii) Apply Cauchy–Schwarz on each ray and integrate in $\theta$. Then the change of variables (Q1) gives
  $\iint_{f(A)}\rho^2\le\iint_{A'}|w'-w_0|^{-2}=2\pi\log(d_2/d_1)$, using that $\rho$ is supported in $A'$. Correct.
- Use in Proposition P: $f=\tilde h$ is qc on $h_0(\mathbb D)\supset\overline{D(0,\rho_2)}$; $\kappa$ is a measurable step function
  ($K'$, then $1+4\epsilon$). The translation $f-f(0)$ is built into the definitions of $d_1,d_2$. The hypotheses hold.

**Verdict on Lemma M: VALID.** Novelty: KNOWN (§8).

## 3. The model map and Proposition P (§3)

*Model map.* Checked:
- $(h^{(n,b)})^n=\zeta^n+b\bar\zeta^n$ and $\mu=b(\bar\zeta/\zeta)^{n-1}$.
- The derivative of the argument is $2\operatorname{Re}\frac1{1+q}-1=\frac{1-|q|^2}{|1+q|^2}>0$.
- The total increase is $2\pi$, since $1+q$ has winding number $0$.
- By homogeneity, $h^{(n,b)}$ is a homeomorphism of $\mathbb C$.
- (3.1) holds because $|1+q|^{1/n}\in[(1-|b|)^{1/n},(1+|b|)^{1/n}]\subset[1-|b|,1+|b|]$.

All correct.

*Proposition P.* Checked line by line.
- **Images of discs.** $h_0(D(z^*,\rho))\supset D(0,(1-|b|)\rho)$ and $h_0^{-1}(\overline{D(0,\rho_2)})\subset\overline{D(z^*,r_1)}$ follow from (3.1).
- **Composition with the inverse model map.**
  - Formula (Q2) transfers from a.e. $z$ to a.e. $w$, because $h_0$ is a diffeomorphism off $z^*$.
  - The everywhere bound $|\mu_{\tilde h}|\le\frac{k+|b|}{1+k|b|}$ is correct. The written "$=K'$" is literally an identity only when $K=\frac{1+k}{1-k}$.
  - For a $K$-qc map, however, $|\mu_h|\le\frac{K-1}{K+1}$ a.e. Running the same bound with $\frac{K-1}{K+1}$ in place of $k$ gives
    $K_{\tilde h}\le KL_b=K'$ in all cases. So the statement is correct as written; at most "$=$" should read "$\le$" (presentation).
- **Good range.**
  - For $t_a\le|w|\le\rho_2$, (3.1) gives $r=|h_0^{-1}(w)-z^*|\in[\frac{|w|}{1+|b|},\frac{|w|}{1-|b|}]\subset[C\delta,r_1]$, so (3.2) applies.
  - $|1-\overline{\mu_{h_0}}\mu_h|\ge1-k|b|$. Hence $|\mu_{\tilde h}(w)|\le\epsilon(|w|)$, with $\epsilon\le\frac12$ and $\frac{1+\epsilon}{1-\epsilon}\le1+4\epsilon$. Correct.
- **Dyadic (Dini) summability, the crux of uniformity in $\delta$.**
  - $\epsilon(t)=c\,(\frac{(1+|b|)\delta}t+\frac t{1-|b|})$ is a decreasing power of $t$ plus an increasing one.
  - So $\int_{t_a}^{\rho_2}\epsilon\,dt/t\le c(\frac{(1+|b|)\delta}{t_a}+\frac{\rho_2}{1-|b|})=c(\frac1C+r_1)$.
  - Over dyadic scales the contributions form two geometric series, bounded by their end values. The bound is independent of the number
    $\approx\log_2(r_1/C\delta)$ of scales, i.e. of $\delta$. Correct.
- **Lemma M step.** With $\kappa=K'$ on $(\rho_1,t_a)$ and $1+4\epsilon$ on $[t_a,\rho_2)$, Lemma M gives
  $\frac{d_1}{\rho_1}\ge e^{-2}(\frac{\rho_1}{t_a})^{K'-1}\frac{d_2}{\rho_2}$. This also holds, trivially, when $d_2\le d_1$. Correct.
- **Mori and its hypotheses.**
  - (Q3) is applied to $h$ itself, a $K$-qc homeomorphism of $\mathbb D$ onto $\mathbb D$ fixing $0$; these are exactly Mori's hypotheses.
  - The lower bound $16^{-K}|z_1-z_2|^K$ is Mori's upper bound for $h^{-1}$, which is also a $K$-qc self-map of $\mathbb D$ fixing $0$.
  - Mori is never applied to $\tilde h$, whose domain $h_0(\mathbb D)$ is not a disc. Correct.
- **Bottom scale.** $|h_0^{-1}(w)-z^*|\le\rho_1/(1-|b|)=\delta$. Correct.
- **Arithmetic of (3.3).** Recomputed; correct.

**Verdict on Proposition P: VALID.**

## 4. Theorem 1 (§4)

*Hypotheses of Proposition P.*
- **The map.** $h_\delta$ is, by [P, def:nps], a $K$-qc self-map of $\mathbb D$ with $h_\delta(0)=0$ and $\|\mu\|_\infty\le k_\varphi$.
  The rotation ambiguity does not affect $\lambda_\delta$. The map is well defined for every $\delta>0$: $F_\delta(z^*)=0<\varphi(z^*)$
  and $F_\delta\not\equiv0$ (its lowest Taylor term is $\operatorname{Re}(e^{i\alpha}\zeta/\delta)$), so $F_\delta/\varphi$ is never constant.
- $\overline{D(z^*,r_1)}\subset\mathbb D$, because $r_1\le s/2$.
- $(1+\beta)C_1\delta<(1-\beta)r_1$ follows from $\delta<\delta_0$ and $\beta\le k_\varphi$.
- $\frac{A}{1-k_\varphi\beta}(C_1^{-1}+r_1)\le\frac12$ follows from $C_1\ge\frac{4A}{1-k_\varphi^2}$ and $r_1\le\frac{1-k_\varphi^2}{4A}$.
- (3.2) is Lemma C with $A'=A$, $C=C_1$, $n=N$.

*Constants.*
- Every factor of (3.3) is nonincreasing in $|b|$; the last one has base $<1$ and exponent $KL_b-1$ increasing.
- At $|b|=k_\varphi$ we have $L_{k_\varphi}=K$, which gives (4.2).
- $c_0$ and $\delta_0$ depend only on $\Lambda,k_\varphi,s,G$. They do not depend on $N$, $\alpha$ or $\delta$.
- Remark (b) ($c_0\to e^{-2}/16$ as $\lambda\to0$) is correct but not needed.
- The constants were checked only for validity (owner directive).

*Does the proof really avoid any derivative bound?* **Yes.** The inputs are:
- Lemma C, an explicit computation of $\mu_{F_\delta}$ that uses no property of $h_\delta$;
- the global bound $\|\mu_{h_\delta}\|_\infty\le k_\varphi$;
- Mori's theorem for $h_\delta$;
- Lemma M.

No $|Dh_\delta|$, no Lipschitz hypothesis and no compactness or normal-family argument enters. Below the scale $C_1\delta$ only the dilatation bound $K'$ is used, over the fixed ratio $t_a/\rho_1=(1+\beta)C_1/(1-\beta)$. This is consistent with the numerics: the analogue of $\lambda_\delta$ is about $1.5$–$2.0$ in my runs and about $1.35$–$1.55$ in the constructor's, far above $c_0$.

**Verdict on Theorem 1: VALID.**

## 5. Theorem 2 (§5)

Re-derived (a)–(f), checking every lemma of [P] against its hypotheses ([P] read in full).

(a) **Renormalized blow-ups.**
- $\delta_i<s/8$, so $\tilde H_i$ is defined on $D(0,s/\delta_i)\supset D(0,8)$.
- $h_{\delta_i}$ is continuous and in $W^{1,2}_{\rm loc}$. With $|Dh|\le L$ a.e. on the convex set $D(z^*,s)$ it is $L$-Lipschitz there (Q4).
- By Theorem 1 (we have $\delta_i<\delta_0$), $\tilde H_i$ is $L/c_0$-Lipschitz.
- Arzelà–Ascoli and a diagonal argument give a limit $\tilde H$ with $\max_{|\zeta|\le1}|\tilde H|=1$, by uniform convergence on $\overline{\mathbb D}$.

This is exactly the ingredient that Remark rem:missing lacked, and Theorem 1 supplies it.

(b) **Limit coefficient.** [P, Lemma blowup(a)] applies with $P=e^{i\alpha}\sum\zeta^j/j$. Then $P'=e^{i\alpha}G_N$ and
$\overline{P'}/P'=e^{-2i\alpha}\nu_N$. The convergence holds off the finite set $Z(G_N)$, hence a.e. Correct.

(c) **Structure of the limit (Hurwitz).**
- (S2) Stoilow applies.
- (S4) needs a uniform bound $\le k_\varphi<1$ and support in the fixed compact set $\overline{D(0,4)}$; both hold.
- The estimate on $Q$ uses that $\tilde H_i$ is $L/c_0$-Lipschitz and converges uniformly on $\overline{D(0,4)}$. Correct.
- The $g_i$ live on the varying domains $\Phi^{(i)}(D(0,4))$, while (Q4) is stated for a fixed domain. The constructor's argument
  ("every compact $Q\subset\Omega_b$ lies in $\Phi^{(i)}(D(0,4))$ for large $i$") is what is needed: apply Hurwitz on each
  subdomain $\Omega'\Subset\Omega_b$, then exhaust $\Omega_b$. Correct; minor presentation point T2-a in §9.
- $g$ is not constant, because $\tilde H(0)=0$ and $\max_{\overline{\mathbb D}}|\tilde H|=1$.

(d) **Lower bound for $|g'(\Phi_b(0))|$.**
- $k_{D(0,4)}(0,\zeta_1)\le\int_0^1\frac{dt}{4-t}=\log\frac43$.
- (S5) (Gehring–Osgood) applies to the $K_\beta$-qc map $\Phi_b|_{D(0,4)}$, since $|b\nu_N|=\beta$ a.e. there. Its constant matches $C_{K_\beta}/4$ of [P, Lemma distortion].
- The Koebe/Bieberbach bound $|g''/g'|\le4/d$, the bound $|\log d(w)-\log d(w_0)|\le\kappa$, the length bound $\kappa e^\kappa d_0$, and
  $d_0\le|\Phi_b(4)-\Phi_b(0)|\le4+2C(\beta,4)$ by (S3) are all correct.

(e) **Upper bound for $\log|\partial_z\Phi_b(1)|$.**
- [P, Lemma distortion] applies to $H=\Phi_b|_{D(0,4)}$, a $K_\beta$-qc map onto a bounded domain, with $g$ conformal there, at the points $0,1$.
- [P, Lemma holo(b)] needs $\nu$ real-analytic near $1$. The zeros of $G_N$ are the $N$-th roots of unity other than $1$, at
  distance $\ge2\sin(\pi/N)$ from $1$, so the disc $D(1,\sin(\pi/N))$ is free of zeros.
- $|D\tilde H(1)|=(1+\beta)|g'(\Phi_b(1))||\partial_z\Phi_b(1)|\le L/c_0$, because the norm of the derivative at a point of differentiability is at most the Lipschitz constant.
- (5.1)'s $M_1$ follows. Correct.

(f) **Contradiction.**
- $f_1=\log\partial_z\Phi_b(1)$ is well defined and holomorphic on $|b|<1$, since $\partial_z\Phi_b(1)$ is zero-free there by [P, Lemma holo(c)].
- The maximum principle for $\operatorname{Re}f_1$ on $|b|\le\beta<1$ and the Schwarz-lemma (Borel–Carathéodory) step are correct.
- Theorem C applies with $D=D(0,4)\supset Z(G_N)\cup\{1\}$ and gives $|f_1'(0)|=H_N-1$.

*Quantifiers.*
- $N$ is fixed by (5.1) before $\alpha$; $M_1$ does not depend on $N$ or $\alpha$; and $H_N\to\infty$, so such an $N$ exists.
- (5.1) forces $H_N>1$, i.e. $N\ge2$.
- Negating "for every $\alpha$ there is $\delta_\alpha$" yields one $\alpha$ and $\delta_i\to0$ with the bound failing, as stated. Correct.

**Verdict on Theorem 2: VALID** (an optional presentation fix, T2-a).

## 6. Corollary 3 and scope (§5)

*Problem prob:lip* ([P], line 503) asks for $\varepsilon_1,L$ such that $|Dh_F|\le L$ a.e. in $\frac12\mathbb D$ for **every** $q$ with
$\|q\|\le\varepsilon_1$ and every $F$ with $F/\varphi$ non-constant, where $\varphi$ is NPS's own solution. One $q\equiv\lambda$ per
$\varepsilon_1$ suffices to answer negatively, as the constructor does. The steps:
- $\varphi\not\equiv1$ on $D(0,\frac14)$, because $\Delta\varphi=-\lambda\varphi\ne0$ there.
- $D(z^*,\frac14)\subset\frac12\mathbb D$.
- Failure on $D(z^*,s)$ implies failure on $\frac12\mathbb D$.

All correct.

*Use of NPS Lemma 3.3 and its hypotheses* (`data/src/P034/main.tex`, lines 691–721). The lemma states: "If $\varepsilon_0$ is
sufficiently small, then (3.1) admits a positive solution $\varphi$ with $1-c_1\|q\|\le\varphi\le1$." The constructor writes "Then
$1-c_1|\lambda|\le\varphi\le1$, so (S) holds". But (S) requires $\inf_{\mathbb D}\varphi>0$, and the displayed bound gives it only if
$c_1|\lambda|<1$, which is not stated. Positivity in the open disc alone does not give a positive infimum. The gap is trivial to
close, either way:
- Add $c_1|\lambda|<1$ to the choice of $\lambda$. This is allowed, since only smallness of $|\lambda|$ is needed.
- Or use the proof of NPS Lemma 3.3. It takes $\varepsilon_0<\frac1{2c_0}$, gets $\|\psi-1\|\le2c_0\|q\|$, and sets $\varphi=\psi/\|\psi\|$,
  so $\varphi\ge\frac{1-2c_0|\lambda|}{1+2c_0|\lambda|}>0$.

This is finding C3-a (minor).

*Scope.* Correctly stated.
- Corollary 3 rules out only the NPS map $h_F$, normalized as a self-map of $\mathbb D$ fixing $0$, with NPS's $\varphi$.
- (Lip) of [P] (any $\varphi\in[c_*,C_*]$, any $K_0$-qc $h$), (BL) and (C¹) stay open.
- Remark rem:single of [P] (normalizing $\varphi$ at $z^*$) is correctly invoked to show that the obstruction is not intrinsic.
- No claim in `constructor_B.md` overreaches. Theorem 2 is for one point $z^*$ and one $\varphi$. Theorem 1 holds for every
  $\varphi$ in (S), but Theorem 2 needs $\varphi(z^*)\ne1$.

**Verdict on Corollary 3: VALID WITH FIXES** (C3-a, minor). **Scope: correct.**

## 7. Numerics (§6): reruns and independent checks

*Reruns.* Scripts are copied into `code_hostile_B/` (`rerun_*.py`, `run_rerun.sh`), with output paths changed so that nothing in `code_B/`
was written.
- (N1): `out_rerun_check_lemmaC.txt` is identical to `code_B/out_check_lemmaC.txt`, apart from timing stamps.
- (N2): I reran a subset of 30 runs: blow-up coefficient and pole phase at $R=2,4,8$ with $N=4,16,32$; $N=64,128$ at $h=\frac1{256}$; and
  the model coefficient. All 30 lines agree with the corresponding lines of `code_B/out_fft_scale.txt` digit for digit (0 differences).
- The tables of §6 match the output files. I spot-checked the $2^{-\alpha}$ predictions ($0.552$, $1.377$), the model values
  $(1+|b|)^{1/N}$ ($1.0678$, $1.0298$), and the first-order value $e^{b(1-H_{64})}=0.325$.

*Independent check of Lemma C* (§1 above): no growth in $N$ up to $2000$, with $\beta\approx0.58$.

*Independent check of the mechanism with the true coefficient* (`scale_true_coeff.py`, `run_true_coeff.sh`, output
`out_scale_true_coeff.txt`). (N2) uses the blow-up limit $b\nu_N$, so the $O(r)$ part of Lemma C's error is absent there. I used
instead the actual coefficient $\mu_{F_\delta}(z^*+\delta\zeta)$ for $\lambda=1$, $\varphi=2J_0(|z|)$ ($\beta=0.584$), cut off smoothly
between $|\zeta|=R$ and $1.25R$, and computed the principal solution with my own periodic FFT Beltrami solver.
Here $S(\rho)=\max_{|\zeta|\le\rho}|\Phi-\Phi(0)|/\rho$; $S(1)$ is the analogue of $\lambda_\delta$, and $S(R)$ is the scale factor at the outer scale.

| $\delta$ | $R$ | mesh | $b$ | $N=4$: $S(1)$, $S(1)/S(R)$ | $N=16$ | $N=32$ | $N=64$ |
|---|---|---|---|---|---|---|---|
| 0.02 | 8 | 1/64 | $-0.584$ | 1.515, 1.295 | 1.522, 1.395 | 1.524, 1.411 | |
| 0.02 | 8 | 1/64 | $+0.584$ | 1.775, 1.492 | 1.942, 1.757 | 1.962, 1.796 | |
| 0.005 | 8 | 1/64 | $-0.584$ | 1.513, 1.291 | 1.521, 1.393 | 1.523, 1.410 | |
| 0.005 | 8 | 1/64 | $+0.584$ | 1.772, 1.493 | 1.940, 1.757 | 1.961, 1.795 | |
| 0.005 | 4 | 1/256 | $-0.584$ | | | 1.532, 1.342 | 1.530, 1.343 |
| 0.005 | 4 | 1/256 | $+0.584$ | | | 1.971, 1.667 | 1.983, 1.683 |
| 0.002 | 16 | 1/64 | $-0.584$ | | 1.521, 1.433 | 1.523, 1.454 | |

Observations:
- $S(1)$ and $S(1)/S(R)$ are bounded below and essentially flat in $N\in[16,64]$ and in $\delta$.
- Refining the mesh from $h=\frac1{64}$ to $\frac1{256}$ changes them by $<0.6\%$.
- The ratio is always $>1$: the map expands more at the inner scale than at the outer scale, which is the safe direction for Theorem 1.

Every run converged to residual $<10^{-10}$, with $\max|\mu|\le0.596<1$.

*What the numerics do and do not show.*
- They are consistent with Theorem 1 and with its mechanism, including the $O(r)$ terms.
- They test only a few weights ($\lambda\in\{\pm\frac12,\pm1,3\}$), moderate $N$ ($N\le128$ for the FFT, $N\le2000$ for Lemma C), and $\delta\ge0.002$ in the FFT runs. They cannot test the limit $\delta\to0$.
- Nothing in the proof depends on them.

## 8. Literature and novelty

Searches done:
- (1) Web searches on follow-ups to NPS 2005 (Amer. J. Math. 127) and §7.1, on Lipschitz or bi-Lipschitz quasiconformal changes of variables
  for Schrödinger or Helmholtz equations, on Stoilow factorization with Lipschitz bounds, and on local growth of qc maps (Dini conditions,
  Teichmüller–Wittich–Belinskiĭ).
- (2) OpenAlex `filter=cites:W2019921075` gives 54 citing works, the same count as at the first audit.
  - I screened all titles, and read the abstracts of the six 2026 citing works. These are: sign balance of random eigenfunctions; heat
    profile and hot spots; lemniscate areas; sharp volume bounds for nodal and positivity sets of harmonic functions in $\mathbb R^n$,
    $n\ge3$; a discrete one-sided Liouville theorem; and a paper on automated mathematical research.
  - None addresses the Lipschitz or bi-Lipschitz question for the factorization $F=\varphi(U\circ h)$.
- (3) Le Balc'h–Souza, Anal. PDE 19 (2026) 1061–1106. Their qc change of variables has a two-sided Lipschitz bound only at scales $\ge\varepsilon$
  ((3-19) there), a Mori-type statement for $K$ close to $1$. This is unrelated to Theorem 1.
- (4) Gutlyanskiĭ–Sugawa, *On Lipschitz continuity of quasiconformal mappings*, Report Univ. Jyväskylä 83 (2001), 91–108, and the
  references there.

Labels:

| Claim | Label |
|---|---|
| Lemma M | **KNOWN.** Belinskiĭ's modulus inequality (Belinskiĭ 1954; Lehto–Virtanen, 2nd ed., p. 222; Gutlyanskiĭ–Sugawa 2001, Cor. 2.11–2.14). With $\operatorname{mod}\{r<\lvert z\rvert<R\}=\log(R/r)$ it reads $\operatorname{mod}f(A)\le\frac1{2\pi}\iint_AK_f\lvert z\rvert^{-2}$. Monotonicity of the modulus ($\{d_1<\lvert w-w_0\rvert<d_2\}\subset f(A)$) then gives (1.1). The self-contained proof in `constructor_B.md` is correct. |
| Lemma C | **NEW AS FAR AS WE CAN TELL.** Elementary and specific to the polynomials $P=e^{i\alpha}\sum\zeta^j/j$ of [P]. |
| Proposition P | **Method KNOWN; statement NEW AS FAR AS WE CAN TELL.** Dini-type control of the dilatation giving growth bounds at a point is classical (Teichmüller–Wittich–Belinskiĭ–Lehto; Gutlyanskiĭ–Sugawa 2001, Thm. 3.2, Lipschitz continuity at a point). Applying it after composition with the Teichmüller-type model of [P, Prop. E(a)] was not found. It is a routine combination. |
| Theorem 1 | **NEW AS FAR AS WE CAN TELL.** |
| Theorem 2, Corollary 3 | **NEW AS FAR AS WE CAN TELL.** They settle Problem prob:lip of [P] (the project's own question) negatively for the NPS map. They do not settle NPS §7.1, or (Lip), (BL) and (C¹) of [P]. |

## 9. Findings (graded, with exact fixes)

No fatal, serious or moderate findings.

| # | Grade | Where | Finding | Exact fix |
|---|---|---|---|---|
| C3-a | minor | Corollary 3 | "Then $1-c_1\lvert\lambda\rvert\le\varphi\le1$, so (S) holds": (S) needs $\inf\varphi>0$, which needs $c_1\lvert\lambda\rvert<1$, not stated. | Replace by: "Take moreover $c_1\lvert\lambda\rvert<1$. Then $0<1-c_1\lvert\lambda\rvert\le\varphi\le1$, so (S) holds." (Or cite the proof of NPS Lemma 3.3: $\varphi\ge\frac{1-2c_0\lvert\lambda\rvert}{1+2c_0\lvert\lambda\rvert}>0$ since $\varepsilon_0<\frac1{2c_0}$.) |
| S-a | minor | Summary, "Mechanism", last sentence | "the pointwise derivatives ... differ by factors $\approx N^{\pm c\beta}$ (Theorem C of [P])": Theorem C gives only the first-order coefficient $1-H_N$ at $b=0$. The power law is numerical (§6 (N2) and the first hostile audit). | Replace by: "...while the pointwise derivative of the blow-up at $1$ drifts with $N$. By Theorem C of [P], $\log\lvert\partial_z\Phi_b(1)\rvert=\operatorname{Re}(b)(1-H_N)+O_N(\lvert b\rvert^2)$. Numerically $\lvert\partial_z\Phi_b(1)\rvert\approx N^{-b}$ while $\lvert\partial_z\Phi_b(0)\rvert\approx1$ (§6)." |
| T2-a | minor (presentation, optional) | Theorem 2(c) | (Q4) is stated for a fixed domain; the $g_i$ live on $\Phi^{(i)}(D(0,4))$. | After "By Hurwitz (Q4)" insert: "applied on each domain $\Omega'\Subset\Omega_b$, which lies in $\Phi^{(i)}(D(0,4))$ for large $i$ by the above, and then on an exhaustion of $\Omega_b$". |
| P-a | minor (presentation, optional) | Prop. P proof, first bullet | "$K_{\tilde h}\le\frac{(1+k)(1+\lvert b\rvert)}{(1-k)(1-\lvert b\rvert)}=K'$" is an identity only if $K=\frac{1+k}{1-k}$. | Write "$K_{\tilde h}\le KL_b=K'$, since $\lvert\mu_h\rvert\le\min\{k,\frac{K-1}{K+1}\}$ a.e." |
| N-a | minor (evidence only) | §6 (N1) | The proved range is empty for most of the runs, and $\beta\le0.11$, so (N1) tests the $N$-dependence weakly. (N2) uses the limit coefficient, without the $O(r)$ terms. | Optional: add a large-$\beta$ run (e.g. $\varphi=2J_0(\lvert z\rvert)$) and a true-coefficient run, as in §1 and §7 here; or note the limitation. |

## 10. Verdicts

| Claim | Verdict |
|---|---|
| Lemma M | VALID (KNOWN) |
| Lemma C (uniform in $N$, error $A(\delta/r+r)$) | VALID |
| Proposition P | VALID |
| Theorem 1 ($\lambda_\delta\ge c_0$, no derivative bound) | VALID |
| Theorem 2 | VALID (optional presentation fix T2-a) |
| Corollary 3 (negative answer to Problem prob:lip for the NPS map) | VALID WITH FIXES (C3-a, minor) |
| Scope ((Lip), (BL), (C¹) open) | correct |
| Numerics §6 | reproduced exactly; consistent with independent checks |

**Overall verdict: VALID WITH FIXES.** The single needed fix is C3-a, one line. S-a is a wording correction outside the proofs.
T2-a, P-a and N-a are optional. I did not find a fatal, serious or moderate error after a line-by-line check of every inequality,
quantifier, cited hypothesis and constant used.

