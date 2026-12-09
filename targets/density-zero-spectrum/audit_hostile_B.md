STATUS (2026-12-09 08:35 UTC, hostile auditor B): COMPLETE. No fatal error. Every proof in `constructor_B.md` closes. Every
verification of (S1) and (S2) is correct exactly as the paper defines them (main.tex l. 111), and the numerics reproduce. The
serious problem is novelty and attribution:
(1) **S1.** Most of §1–§4 is in D. Berend, "IP-sets on the circle" (1990), which is not cited:
   - Theorem 2 (the criterion) is Berend's Prop. 2.1(1) applied to tails, proved by Berend's argument.
   - Remark 2.5 is the tail form of his Prop. 2.1(2).
   - Theorem 1(3) is the $\{-A,\dots,A\}$-digit version of his Prop. 2.2.
   - Proposition 5 is his Thm 3.2(1) with weights and smear, with the same nested-interval proof.
   - Proposition 4 uses the computation of his Ex. 5.2/5.3.
   - Lemma 2.3 is a special case of Bugeaud's Cor. 2.6 (Pisot, Vijayaraghavan, Rédei).

   §8 says the answer "is not in the literature in this form", and §9 proposes the criterion as new material for the paper.
(2) Consequently Theorem 1, the positive answer to Problem 2 (`prob:dioph`), is correct and does answer the paper's question.
But it is a short corollary of Berend's criterion and the Pisot–Vijayaraghavan theorem, and must enter the paper as such.

There are also ten minor items (m1–m10). The most important are:
- m1: the theorem behind Corollary 4.2 is Pisot's $\ell^2$ theorem, not "Pisot–Hardy". The statement used is correct and needs no
  algebraicity of $\theta$.
- m2: the §9 draft theorem omits the hypothesis on $k_1$ in its random clause, so its (S1) claim is false as written.
- m4: §5.4–§5.5 overstate Proposition 7.

# Hostile audit B of `constructor_B.md` (target density-zero-spectrum, N161)

**Audited version.** `constructor_B.md`: status line "2026-12-09, constructor B, second pass, v2 = final", 578 lines, file time
08:04 UTC. `code_B/`: as of 07:49 UTC.

**Compared against.**
- `paper/density-zero-spectrum/main.tex`, as in the repository at audit time;
- `AUDIT.md`, `audit_hostile.md`, `blind_reconstruction.md`;
- `blind_reconstruction_B.md`, read only after the verdicts below were fixed (§8).

**Scope.**
- All ledger items 1–18 of constructor_B §10.
- The factual statements in §5.3–§5.5, §8 and §9.
- Items 19–21 are labelled [conjecture], [failed] or [open]; for these only the labels were checked.

**Method.**
- Line-by-line reading of every proof.
- Exact rational arithmetic for (S1), (S2) and the conditions of Remark 5.7 of the paper.
- A 60-digit check of the Pisot example.
- Exact grid computation of $\Lambda_{[N,J]}+[-W,W]+c\mathbb Z$ at adversarial periods $c=11^a/2^m$.
- Fibre counts for Proposition 6.
- A spectrally exact quadrature check of the norm identity in Proposition 7.
- Re-run of `code_B/`.
- Literature check of every cited theorem, and a search for prior art: full text of Berend 1990 and Berend 1994 §2, Bugeaud 2012
  Ch. 2, and Weber's paper.

**Code.** Scratch code is `code_hostile_B/audit_B_checks.py`, with output in `code_hostile_B/audit_B_checks_out.txt`. The run
takes 8 s on one core at nice 10.

---------------------------------------------------------------------------------------------------------------------------------

## 1. Verdict table

| # | Claim (constructor_B §10) | Verdict | Required fix (details in §2 and §7) |
|---|---|---|---|
| 1 | Theorem 2: (H) ⟹ $\alpha\Lambda_{\ge N}$ dense mod 1 for all $\alpha\ne0$, $N$ | **VALID WITH FIXES** (the mathematics is valid; NOT NEW) | Credit [Ber90, Prop. 2.1(1)]: it applies directly to $(\alpha k_j)_{j\ge N}$, and Steps 1–4 are Berend's proof (S1) |
| 2 | Corollary 2.1 (both signs, every point; (A2) everywhere) | VALID | none |
| 3 | Remark 2.2 (bounded ratios ⟹ $\{\beta:\|\beta k_j\|\to0\}$ countable) | VALID WITH FIXES | complete the Weber reference (m8) |
| 4 | Remark 2.5 ((H) necessary for the tail statement) | VALID WITH FIXES (known) | add "cf. [Ber90, Prop. 2.1(2)]" (S1) |
| 5 | Lemma 2.3 ($\|\gamma(p/q)^j\|\to0$, $q\ge2$ ⟹ $\gamma=0$) | VALID WITH FIXES | cite [Bu12, Cor. 2.6] (m3) |
| 6 | **Theorem 1** (Problem 2 answered; tails; every point; equidistribution) | **VALID WITH FIXES** | Parts (1)–(3) are correct. Present (2) as a corollary of [Ber90, Prop. 2.1(1)] and [Bu12, Cor. 2.6]; (3) is the argument of [Ber90, Prop. 2.2] (S1) |
| 7 | Remark 2.4 (group $11W\mathbb Z[\frac12]$, solenoid dual) | VALID | none |
| 8 | **Theorem 3** (random bounded ratios, a.s.) | **VALID** | none in §3; the §9 draft statement drops the hypothesis on $k_1$ (m2) |
| 9 | **Corollary 4.2** (every non-Pisot $\theta>4A+1$) | **VALID WITH FIXES** | rename the cited fact "Pisot's theorem" and cite [Pi38], [Bu12, Thm 2.1], [Sa63, Ch. I, Thm A] (m1) |
| 10 | **Proposition 4** (Pisot $\theta=(5+\sqrt{29})/2$ fails at $c=W\theta$) | **VALID** | optional: "cf. [Ber90, Ex. 5.2–5.3]" |
| 11 | Integer $\theta$ fails | VALID | none |
| 12 | **Proposition 5** ($\sum A_jk_j/k_{j+1}<\infty$ ⟹ periodization gap) | **VALID WITH FIXES** (known in substance) | cite [Ber90, Thm 3.2(1)] and [ET57, Th. 5] (S1) |
| 13 | Corollary 5.1 (exclusions of §3 of the paper silent; Prop 7.5 non-uniform) | VALID | none |
| 14 | Cor 5.5/5.6 of the paper on $\Lambda_{(8d-5)/2}$, $\Lambda_{19/2}$ | VALID | none |
| 15 | **Corollary 5.2** (class of Problem 1 non-empty; $\sum A_jk_j/k_{j+1}=\infty$) | **VALID WITH FIXES** | notation $\Lambda_\theta$ versus $A_j=A$ (m6) |
| 16 | **Proposition 6** (Zak fibres two-sided, $\asymp N^s$) | **VALID WITH FIXES** | quantifier on $N$ in the upper bound (m5) |
| 17 | **Proposition 7** (product-type limits nonzero a.e.) | **VALID** | its paraphrases in §5.4/§5.5 overstate it (m4); optional citation (m10) |
| 18 | Numerics §6 | VALID (reproduced exactly) | none |
| 19–21 | conjecture, failed and open items | correctly labelled | none |

---------------------------------------------------------------------------------------------------------------------------------

## 2. Findings by severity

### Fatal

None. I tried to break every quantifier and limit interchange, and every constant. None of the following failed:
- every inequality in (S1) and (S2), checked exactly in §3.1 and §4A;
- the closed-subgroup and greedy argument of Theorem 2;
- the 2-adic argument of Lemma 2.3;
- the reduction of Theorem 3 to countably many null events;
- the Pisot bound;
- the nested intervals of Proposition 5;
- the three-translate counting in Proposition 6;
- the five steps of Proposition 7.

### Serious

**S1. Uncited prior art: D. Berend, "IP-sets on the circle" [Ber90].** Locations:
- Theorem 2 (l. 61–108); Remark 2.5 (l. 132–136); Theorem 1(3) (l. 155–172);
- Proposition 4 (l. 239–247); Proposition 5 (l. 253–279);
- §8 (l. 509–517); §9 item 1 (l. 523–538).

[Ber90, §2] studies $\mathrm{IP}\text{-}(\alpha_n)=\{\sum_{n\in F}\alpha_n:F\subset\mathbb N\text{ finite}\}$ for an arbitrary sequence
$(\alpha_n)$ in $\mathbb T$. It proves the following.
- **Prop. 2.1(1).** If $\sum_n\|h\alpha_n\|=\infty$ for every positive integer $h$, then $\mathrm{IP}\text{-}(\alpha_n)$ is dense in
  $\mathbb T$. The proof runs as follows:
  - the closure contains the closed group generated by the limit points of $(\alpha_n)$;
  - if that group is a finite group $\{0,\frac1d,\dots,\frac{d-1}d\}$, split $(\alpha_n)$ into $2d$ classes and choose one along
    which the sums diverge;
  - sums of blocks of $d$ consecutive terms give $\beta_n\to0$ of one sign with $\sum\beta_n$ infinite, and the subsums of
    $(\beta_n)$ are dense.
- **Prop. 2.1(2).** If $\mathrm{IP}\text{-}(\alpha_n)$ is dense, then $\sum_n\|h\alpha_n\|\ge1$ for every $h$.
- **Prop. 2.2.** $\mathrm{IP}\text{-}(\alpha_n)$, ordered binarily, is u.d. iff for every $h\ge1$ either $\|h\alpha_n\|=\frac12$ for
  some $n$ or $\sum_n\|h\alpha_n\|^2=\infty$. The proof is Weyl's criterion with the product $\prod\cos\pi h\alpha_n$.
- **Thm 3.2(1).** If $\sum a_n/a_{n+1}<\infty$, then for every $\varepsilon>0$ there are uncountably many $\alpha$ with
  $\mathrm{IP}\text{-}(a_n\alpha)\subset[0,\varepsilon]$ mod 1. The proof is by nested intervals; Berend compares it with
  Erdős–Taylor [ET57, Th. 5].
- **Ex. 5.2, Prop. 5.1(2), Ex. 5.3.** For recurrences attached to a Pisot number, $\sum_{n\ge s}\|a_n\alpha\|<1$ by the decay of the
  conjugate powers, so tails of the IP-set are not dense. For Fibonacci and $\alpha=(1+\sqrt5)/2$ the sum from $n=3$ is $<1$.
- **Ex. 6.3.** Bounded perturbations of $[\vartheta u^n]$ with $u=p/q$, $q\ge2$, give IP-sets that are u.d. mod 1 for every
  irrational $\alpha$.

The density criterion is restated in [Ber94, §2], with a finite version proved by the same $2d$-class and block argument.

Consequences for constructor B:
- **(a) Theorem 2 is [Ber90, Prop. 2.1(1)].**
  - The criterion applies to the tail $(\alpha k_j)_{j\ge N}$. Since $A_j\ge1$, $\alpha\Lambda_{\ge N}+\mathbb Z$ contains
    $\mathrm{IP}\text{-}(\alpha k_j)_{j\ge N}$.
  - For $\alpha\ne0$, condition (H) with $\beta=h\alpha$ gives $\sum_{j\ge N}\|h\alpha k_j\|=\infty$ for every $h\ge1$ and $N$.
  - Steps 1–4 of the proof are Berend's proof: limit points generate a closed subgroup, then $2q$ classes, blocks of $q$, and a
    greedy subsum. The symmetric coefficients and the smear add nothing.
- **(b)** Remark 2.5 is the tail form of [Ber90, Prop. 2.1(2)]. The constructor's direct argument is correct.
- **(c)** Theorem 1(3) is the $\{-A,\dots,A\}$-digit version of the "if" half of [Ber90, Prop. 2.2]. Both use the same
  Weyl-criterion product, $D_A$ in place of $\cos\pi x$.
- **(d)** Proposition 5 is [Ber90, Thm 3.2(1)] with weights $A_j$, symmetric coefficients and the smear $W$, proved by the same
  nested intervals. The paper itself (l. 135) already calls `lem:nested` a classical nested-interval argument; [Ber90, Thm 3.2(1)]
  is the precise reference.
- **(e)** Proposition 4 is the computation of [Ber90, Ex. 5.2, Prop. 5.1(2)], sharpened to an explicit gap of width $0.136c$ at
  $c=W\theta$.
- **(f)** Lemma 2.3 is a special case of [Bu12, Cor. 2.6]:
  - statement: for $\xi\ne0$ and coprime $p>q\ge2$, the sequence $\{\xi(p/q)^n\}$ has infinitely many limit points;
  - attribution: Pisot, Vijayaraghavan and Rédei for $\xi=1$; general $\xi$ via Hardy's theorem [Bu12, Thm 2.5].
- **(g)** Hence Theorem 1(2) follows in two lines from [Ber90, Prop. 2.1(1)] and [Bu12, Cor. 2.6]; Theorem 1(1) is an elementary
  check. [Ber90, Ex. 6.3] is the integer-sequence, irrational-$\alpha$ precursor.

What is new is only the use for the paper's periodization question:
- checking (S1) and (S2), and noting that full periodizations hold at every point and for every tail;
- the consequences in §5.

**Why serious.** Correctness is unaffected, but the novelty statements are wrong:
- §8 says "As far as the searches show, it is not in the literature in this form".
- §8 lists the key step only as "a Kakeya/Riemann-type greedy subsum argument".
- §9 recommends putting "the criterion Theorem 2" into the paper as a theorem.

A paper following §9 would present a 1990 criterion, with its 1990 proof, as new. This is the same kind of error as finding (1)
of `audit_hostile.md`.

**Fix.**
1. **Theorem 2.** Retitle it "Berend's criterion, tail form". State it as "By [Ber90, Prop. 2.1(1)] applied to
   $(\alpha k_j)_{j\ge N}$, …". Either delete Steps 1–4, or keep them headed "Berend's argument, included for completeness".
2. **Citations at the other claims.**
   - Remark 2.5: add "(cf. [Ber90, Prop. 2.1(2)])".
   - Theorem 1(3): add "(the argument of [Ber90, Prop. 2.2])".
   - Proposition 5: add "(this is [Ber90, Thm 3.2(1)] with weights and smear; cf. [ET57, Th. 5])".
   - Proposition 4: add "(cf. [Ber90, Ex. 5.2–5.3])".
   - Lemma 2.3: add "[Bu12, Cor. 2.6]".
3. **§8.** Replace the last paragraph by: "The answer to Problem 2 is a short consequence of Berend's density criterion for IP-sets
   on the circle [Ber90, Prop. 2.1(1)] and of the theorem of Pisot, Vijayaraghavan and Rédei on $\|\xi(p/q)^n\|$ [Bu12, Cor. 2.6].
   What is new is its use for the periodization question of the paper."
4. **§9 item 1 and main.tex.**
   - Present `thm:dioph` as a proposition "with a short proof from [Ber90] and [Bu12]".
   - Add the bibliography entries. The key `[Be]` is already taken by Benedicks, so use for instance `[Brd]` and `[Bu]`.
   - Do not describe the criterion as new.
   - In the paper's sentence on `lem:nested` and `cor:fast` (l. 135), add [Ber90, Thm 3.2(1)] as the closest classical statement.

### Minor

**m1. Corollary 4.2 and the "Cited fact (Pisot–Hardy theorem)"** (l. 220–224, 226, 233, 510, 565).

The quoted statement is correct and is exactly what is needed: if $\theta>1$, $\lambda\ne0$ and
$\sum_n\|\lambda\theta^n\|^2<\infty$, then $\theta$ is Pisot and $\lambda\in\mathbb Q(\theta)$. But it is Pisot's theorem [Pi38],
and it assumes nothing about algebraicity [Bu12, Thm 2.1; Sa63, Ch. I, Thm A].

Hardy's theorem [Ha19] (see [Bu12, Thm 2.5]) is different:
- it assumes that $\theta$ is algebraic and that $\|\lambda\theta^n\|\to0$;
- its extension to transcendental $\theta$ is Hardy's open question [Bu12, Ch. 2, introduction];
- so it would not cover transcendental $\theta$ such as $\pi+2$.

The proof of Cor 4.2 uses only the $\ell^2$ form, so it is complete:
- Since $\|x\|\le\frac12$, $\sum\|\beta k_j\|<\infty$ implies $\sum\|\beta k_j\|^2<\infty$.
- The equidistribution part needs $\sum\|hk_j/c\|^2=\infty$, which is the contrapositive of the same theorem with
  $\lambda=hW/c$.

Fix:
- Rename the fact "Pisot's theorem" and cite [Pi38], [Bu12, Thm 2.1] and [Sa63, Ch. I, Thm A, p. 4].
- Drop the caveat "the theorem numbering inside Cassels' Ch. VIII was not checked".
- Add one sentence: "The $\ell^2$ form is needed; the version with $\|\lambda\theta^n\|\to0$ is known only for algebraic $\theta$
  (Hardy)."
- Change "citing Pisot–Hardy" in §8 and in ledger item 9 accordingly.

**m2. §9 draft theorem, random clause (l. 537).** The clause reads "almost surely, for $k_{j+1}=\rho_jk_j$ with independent $\rho_j$
uniform on $[a,a+1]$, $a>4A+1$". It omits $k_1=\kappa>4W(a-1)/(a-1-4A)$, which Theorem 3 assumes. Without it, (S1) fails, for
instance whenever $k_1\le4W$ (at $J=1$). Fix: insert "with $k_1>4W(a-1)/(a-1-4A)$".

**m3. Lemma 2.3** (l. 141–148). The proof is correct. Add the citation [Bu12, Cor. 2.6], which gives the stronger statement of
infinitely many limit points.

**m4. Overstatements of Proposition 7.**
- Locations:
  - §5.4 (l. 423): "Proposition 7 excludes all product-type candidates";
  - §5.5 (l. 432): "$F$ is not of product type";
  - the remark at l. 403–405: "neither idempotent … nor products of independent factors".
- What Proposition 7 actually covers:
  - limits (a.e., weak or strong) of the partial products $f_0\prod_{j\le J}(1+a_j\cos(2\pi k_jt+\varphi_j))$ of a single
    infinite product;
  - with $a_j\in PW_{W_j}$ real, $\sum_{j\ge0}W_j=W'$, and $\sup_J\|F_J\|_2<\infty$;
  - on a skeleton satisfying (S1) with $A_j=1$ and smear $W'$ (or bounded $A_j$, by the remark at l. 401).
- Fix: write "$F$ is not a limit of the partial products of one product of this form (Proposition 7)".

**m5. Proposition 6(2)** (l. 337–338). As written, the quantifier "$N\ge N_0$" also seems to govern the upper bound. The proof gives
the upper bound for all $N\ge1$, with $c_2=2(4(c+W)/W)^s$, which is independent of $\alpha$ and $M$. Fix: "for all $\alpha,M$ and all
$N\ge1$: $\#(K(\alpha)\cap[M-N,M+N])\le c_2N^s$ with $c_2=2(4(c+W)/W)^s$".

**m6. Notation in Corollary 5.2** (l. 295 versus l. 320). $\Lambda_\theta$ is defined with $\varepsilon_j\in\{-1,0,1\}$, that is
$A=1$. Corollary 5.2 then uses "$\Lambda_\theta$ for every non-Pisot $\theta>4A+1$ (with $A_j=A$)". Fix: define
$\Lambda_{\theta,A}=\{W\sum_jm_j\theta^j:|m_j|\le A\}$.

**m7. Summary, l. 38.** "beyond all known exclusions" should read "beyond all exclusions known to the paper", as in §5.1 (l. 307).

**m8. Weber reference in Remark 2.2** (l. 127–129).
- The citation is correct. Weber's Remark 2.7 reads: "It was proved by Eggleston [8, Theorem 16] … that, if $(q_n)$ is bounded and
  $u$ is a strictly increasing sequence in $\mathbb N$, then $\tau_u(\mathbb R)$ is countable. The proof … works without any change
  also for real-valued sequences."
- The title "On characterized subgroups of $\mathbb R$ and $\mathbb R/\mathbb Z$" is correct.
- Journal and year are missing; the paper cites 2017 and 2018 works, so it is from 2018 or later. Fix: add them, or an arXiv number.

**m9. Theorem 2, "$A_j\in\mathbb N$"** (l. 61). The proof uses $A_j\ge1$ in Steps 2 and 4, which matches the paper's convention of
positive integers (main.tex l. 102). With $A_j=0$ allowed, the statement is false (`blind_reconstruction_B.md`, Remark 1.2(i)). Fix:
write "$A_j\ge1$".

**m10. Proposition 7, Steps 3 and 4** (optional; not an error).
- Step 3 is the continuous analogue of Kolmogorov's theorem on a.e. convergence of lacunary partial sums of $L^2$ Fourier series.
- Step 4 is the classical log-product argument for Riesz products [Zy, Vol. I, Ch. V §7; Pe].
- One sentence saying so would place Proposition 7 correctly as a routine extension.

---------------------------------------------------------------------------------------------------------------------------------

## 3. Detailed checks

### 3.1 (S1) and (S2) exactly as in the paper

The paper (main.tex l. 111) defines:
- (S1): $k_J>4(r_J+W)$ for all $J\ge1$;
- (S2): $C_J/k_J\to0$;
- with $r_J=\sum_{j<J}A_jk_j$ (so $r_1=0$) and $C_J=\prod_{j<J}(2A_j+1)$.

For $k_j=W\theta^j$ and $A_j=A$ we have $r_J=AW(\theta^J-\theta)/(\theta-1)$. This gives the exact identity
$$1-\frac{4(r_J+W)}{k_J}=\Bigl(1-\frac{4A}{\theta-1}\Bigr)+4\theta^{-J}\,\frac{(A-1)\theta+1}{\theta-1}.$$
- The second term is positive.
- So (S1) holds for all $J$ when $\theta\ge4A+1$, and the infimum over $J$ is $1-4A/(\theta-1)$.
- The constructor assumes $\theta>4A+1$, which is enough. The boundary case $\theta=4A+1$ is an integer, hence Pisot, and so it is
  irrelevant.

(S2) holds because $C_J/k_J=(2A+1)^{J-1}/(W\theta^J)\to0$ iff $\theta>2A+1$.

Exact Fraction arithmetic for $J\le80$ (§4A) gives infima consistent with the closed form:

| $\theta$ | $A$ | infimum of margin | closed form |
|---|---|---|---|
| $11/2$ | 1 | $0.11111$ | $1/9$ |
| $21/4$ | 1 | $0.0588$ | $1/17$ |
| $13/2$ | 1 | $0.2727$ | $3/11$ |
| $19/2$ | 2 | $0.0588$ | $1/17$ |
| $27/2$ | 3 | $0.04$ | $1/25$ |
| $5$ | 1 | $0$ (not attained) | margin $\theta^{-J}$ |
| $49/10$ | 1 | negative | (S1) fails |

The checks of the other conditions:
- **Theorem 3(1).** $r_J\le Ak_J/(a-1)$, and $4W<k_J(a-1-4A)/(a-1)$ because $k_J\ge\kappa$. Correct.
- **Proposition 4.** $\theta\approx5.1926>5$, so the Theorem 1 computation applies.
- **Remark 5.7 conditions** (main.tex l. 386).
  - The factor $4(d-1)$ gives margin $1-4(d-1)/(\theta-1)+(\text{positive})$, which is nonnegative iff $\theta\ge4d-3$.
  - For $\theta=(8d-5)/2$ the infimum is $1/(8d-7)$; checked exactly for $d=2,\dots,6$.
  - The factor $8r$ with $r=1$ on $\theta=19/2$ gives infimum $1/17$.
- **Corollary 5.1(2).** $(r_J+W)/k_J=(1-\theta^{-J})/(\theta-1)$.
  - So $k_J\ge32(r_J+W)$ for all $J$ iff $\theta\ge33$.
  - $k_J/W_J=(\theta-1)/(1-\theta^{-J})\le\theta$.
  - The displayed consequence of (7.6) follows.

### 3.2 Theorem 2 (the density argument)

- **Step 1.** $T=\bigcap_N\overline{\Sigma_N}$ is a closed subgroup. In the addition step the index sets are disjoint, so the
  coefficient bounds are preserved.
- **Step 2.** Limit points of $(x_j)$ lie in $T$. This uses $A_j\ge1$.
- **Step 3.** The closed subgroups of $\mathbb T$ are $\mathbb T$ and the finite groups $Z_q$.
- **Step 4.**
  - $\mathrm{dist}(x_j,Z_q)\to0$, by compactness and Step 2.
  - $|y_j|=\|q\alpha k_j\|/q$, since $q|y_j|\le\frac12$.
  - One of the $2q$ classes has divergent $\sum|y_j|$.
  - On that class, block sums are $z_b=\sum_{B_b}|y_j|$, since $q\cdot a/q\in\mathbb Z$.
  - The first $B$ with $Z_B\ge u+1$ gives $Z_B\in[u+1,u+1+\delta)$, and the element used lies in $\Sigma_N$.
- **Step 5.** The rescaling is correct.

**Is (H) sufficient for every $\alpha\ne0$?** Yes. For $\alpha\ne0$ and $h\ge1$, $\beta=h\alpha\ne0$, so (H) gives
$\sum_{j\ge N}\|h\alpha k_j\|=\infty$ for every $N$. That is exactly Berend's hypothesis for every tail.
- No Kronecker-type independence and no Weyl sums are needed for density.
- (H) is also necessary when the $A_j$ are bounded (Remark 2.5).
- [Ber90, Prop. 2.1(1)] confirms the statement independently.

### 3.3 Corollary 2.1, Remarks 2.2, 2.4, 2.5

- **Corollary 2.1.** $\lambda=k_J+\lambda'$ with $|\lambda'|\le r_J<k_J/4$, so $\lambda>\frac34k_J$. Correct.
- **Remark 2.2.** The recursion $n_{j+1}=\lfloor(k_{j+1}/k_j)n_j\rceil$ holds once $|e_{j+1}|+M|e_j|<\frac12$. Countability follows.
  The Eggleston and Weber attributions were checked (m8).
- **Remark 2.4.** The identity $11^j/2^j-m\cdot11/2^{j-1}=11/2^j$ with $2m=11^{j-1}-1$ is correct, so the group is
  $11W\mathbb Z[\frac12]$.
- **Remark 2.5.** Correct.

### 3.4 Lemma 2.3 and Theorem 1

- **Lemma 2.3.**
  - $qa_{j+1}=pa_j$ for $j\ge j_0$, so $q^n\mid a_{j_0}$ for all $n$; hence $a_{j_0}=0$ and then $\gamma=0$. Correct.
  - Classical: [Bu12, Cor. 2.6].
- **Theorem 1(1).** See §3.1.
- **Theorem 1(2).** Lemma 2.3 gives (H), and Theorem 2 applies.
- **Theorem 1(3).**
  - $\widehat{\mu_J}(h)=\prod_{j\le J}D_A(hk_j/c)/(2A+1)$.
  - $|D_A(x)|\le(2A+1)(1-\kappa_A\|x\|^2)$ with $\kappa_A>0$; numerically $\kappa_1=8/3$ (minimum at $x=\frac12$), $\kappa_2=3.2$,
    $\kappa_3=3.43$, $\kappa_5=3.64$.
  - The small-$x$ expansion of $D_A$ is correct.
  - $\sum_j\|hk_j/c\|^2=\infty$ by Lemma 2.3.
  - Weak convergence to Haar measure is uniform over intervals, and the points $\iota(m)$ are distinct by (S1). Correct.

### 3.5 Theorem 3

- **(1)** See §3.1.
- **(2)** The span of $k_1,\dots,k_j$ over $\mathbb Q$ is countable and $\rho_j$ has a density. Correct.
- **(3) Reduction.** On the event that some $\beta\ne0$ has $\|\beta k_j\|\to0$, the integers $n_j=\lfloor\beta k_j\rceil$ satisfy
  $n_{j+1}=\lfloor\rho_jn_j\rceil$ for $j\ge j_0$, with $n_{j_0}\ne0$. So the event lies in the countable union
  $\bigcup_{j_0,n}E_{j_0,n}$.
- **(3) Each $E_{j_0,n}$ is null.**
  - Conditionally on $\rho_{<j}$, $\rho_j\nu_j$ is uniform on an interval of integer length $|\nu_j|\ge1$, so $\rho_j\nu_j$ mod 1
    is exactly uniform.
  - This is where the uniform law on an interval of length 1 is used. For laws with atoms the claim can fail
    (`blind_reconstruction_B.md`, Remark 4.6). The theorem as stated is not affected.
  - Hence $\mathbb P(\|\rho_j\nu_j\|<\frac14\text{ for }L\text{ consecutive }j)=2^{-L}$, and $\mathbb P(E_{j_0,n})=0$. Correct.

### 3.6 Corollary 4.2, Proposition 4, integer $\theta$

- **Corollary 4.2.** See m1 for the citation. The examples are right:
  - $\sqrt{30}$ has conjugate $-\sqrt{30}$, so it is not Pisot;
  - $\pi+2>5$ is transcendental;
  - transcendental $\theta$ gives $\mathbb Q$-independent $k_j$;
  - the Pisot numbers form a countable closed set (Salem).
- **Proposition 4.**
  - $\theta^2-5\theta-1=0$ (residual $2.5\cdot10^{-60}$ at 60 digits), $\theta'=-1/\theta$, and $L_n\in\mathbb Z$.
  - $\|\lambda/c\|\le\sum_{n\ge1}|\theta'|^n=1/(\theta-1)=0.2385165$ and $W/c=1/\theta=0.1925824$, with total
    $0.4310989<0.432$.
  - Enumerating $\Lambda_{\le14}$ at $c=W\theta$ gives $\max\|\lambda/c\|=0.238516$, the supremum up to $10^{-6}$; no point enters
    $(0.432c,0.568c)+c\mathbb Z$.
  - The cited (A1) is Prop. 3.3 of the paper, correctly used.
- **Integer $\theta\ge6$.** $\Lambda\subset W\theta\mathbb Z$, and Cor. 3.4(a) applies with $c=W\theta>2W$.

### 3.7 Proposition 5

- **The proof.**
  - Choose $j_0$ with $\tau<\frac1{16}$; then $\eta_j<\frac14$.
  - Nested intervals $V_j=\{P>0:\|Pk_j\|\le\eta_j\}$ produce $P$ with $\|Pk_j\|\le\eta_j$ for all $j\ge j_0$.
  - The resulting bound $\|\xi/c\|\le\frac38$ is correct.
- **"Strictly contains Cor. 3.6(b)".**
  - The hypotheses of Cor. 3.6(b) imply (S1), by Remark 3.7(4) (main.tex l. 263).
  - They also give $\sum A_jk_j/k_{j+1}<\infty$.
  - Proposition 5 needs neither the factor 9 nor the $j^2$ growth.

### 3.8 Corollaries 5.1 and 5.2: what "Problem 1" is, and whether thm:B has content

**What Problem 1 is.** "Problem 1" is `prob:M1` (main.tex l. 584–586). Its class consists of the Riesz skeletons satisfying (S1)
and (S2) such that $\Lambda+[-W,W]+c\mathbb Z$ has full measure for every $c>0$. The problem asks whether some nonzero
$F\in L^2(\mathbb R)$, vanishing off a set of finite measure, has $\operatorname{spec}F\subset\Lambda+[-W,W]$. The class is
non-empty: $\Lambda_{11/2}$ belongs to it by Theorem 1.

**Does thm:B have genuine content?** Yes, relative to every exclusion stated in the paper:
- The paper itself says (l. 579 and l. 594) that thm:B adds information exactly on skeletons with full periodizations that violate
  (3.4).
- Remark 3.7(2) shows that (3.4) fails for every Riesz skeleton with (S1).
- On $\Lambda_{11/2}$, (A1) and (A2) hold at every point, so Prop. 3.3, Cor. 3.4 and Cor. 3.6 are silent.
- Nazarov's §3.5 is silent, and Prop. 7.5 does not apply because $\theta<33$.
- thm:B still excludes all indicator functions.
- This is not a triviality: $\mathbf 1_S=\mathbf 1_S^2$ gives no support contradiction, because $Q+Q\supset Q$.

thm:B does not answer Problem 1 for general $F$. The paper's sentences "no such Riesz skeleton is known" (l. 357, l. 579) and
"we have not proved this" (l. 594) must be revised, together with the abstract and §1.4 as listed in constructor_B §9. Corollaries
5.5 and 5.6 of the paper on $\Lambda_{(8d-5)/2}$ and $\Lambda_{19/2}$ are correct (§3.1).

### 3.9 Proposition 6

- **Injectivity.** $n\mapsto\lambda$ is injective, because $c>2W$ and $\Lambda$ is $4W$-separated.
- **Upper bound.**
  - $\Lambda$ is a disjoint union of translates $\mu+\Lambda_{\le J}$, whose centres $\mu$ are more than $k_{J+1}/2$ apart.
  - An interval of length at most $k_{J+1}/2$ meets at most two translates.
  - Take $J$ minimal with $k_{J+1}\ge4(Nc+W)$. This gives $2(2A+1)^J\le2(4(c+W)N/W)^s$ for $N\ge1$ (m5).
- **Lower bound.**
  - Use the uniform-in-$\alpha$ count from Theorem 1(3) for intervals of length $2W\le c$.
  - Each such $\lambda$ satisfies $|n|\le(r_{J+1}+W+c)/c$.
  - Take $J$ maximal with $r_{J+1}+W+c\le Nc$.
- Correct. Numerics are in §4D.

### 3.10 Proposition 7

How (S1) enters, and what the proof does not use:
- (S1) enters only through the disjointness of the spectral shells, which gives the norm identity (Step 1) and the orthogonality
  (Step 3).
- No martingale is used, and no probabilistic independence.

The five steps:
- **Step 1.**
  - Every cross term is an $L^1$ function with spectrum in $[-2W',2W']$, times $e^{2\pi i\nu t}$.
  - Here $\nu=\sum n_jk_j$ with $n_j\in\{-2,\dots,2\}$, not all zero.
  - $|\nu|\ge k_{j_0}-2\sum_{j<j_0}k_j>4W'$, so the cross terms integrate to 0. Checked by quadrature (§4F).
- **Step 2.** Monotone convergence. The zeros of $f_0$ are isolated, so $\sum a_j(t)^2<\infty$ a.e.
- **Step 3.**
  - $m(\xi/R_J)=1$ on $B_1\cup\dots\cup B_J$.
  - $m(\xi/R_J)=0$ on $B_j$ for $j>J$, since $k_{J+1}-W'>4k_J+3W'>2R_J$.
  - So $H_J=h*\psi_{R_J}$, and the approximate identity converges a.e. for $h\in L^2$ (radially decreasing integrable majorant).
- **Step 4.**
  - The zeros of each entire $u_j\not\equiv0$ are isolated.
  - $|x_j|\le\frac12$ eventually, and $|\log(1+x)-x+x^2/2|\le|x|^3$.
  - Convergence of $\sum x_j$ and $\sum x_j^2$ gives a nonzero limit.
- **Step 5.**
  - Vitali on bounded sets, with $\int_E|F_J-F||g|\le(M+\|F\|_2)\|g\mathbf 1_E\|_2$.
  - Bounded sequences plus a dense class give weak convergence.
  - Every weak subsequential limit equals the a.e. limit.

Correct.

### 3.11 §5.3–§5.5, §8

- **§5.3.** Correct.
- **§5.4.** Correct, apart from the overstatement in m4.
- **§5.5.** Correct, apart from m4.
- **§8.**
  - arXiv 2609.20805 exists and concerns completeness of exponentials in $L^p(S)$ for $|S|<1$.
  - The open bibliographic index reports 7 citing works in the record and lists 6 under the `cites` filter. Immaterial.
  - The novelty paragraph is wrong (S1).

---------------------------------------------------------------------------------------------------------------------------------

## 4. Independent numerics (`code_hostile_B/`, evidence only)

- **A. Exact (S1) and (S2), and the Remark 5.7 factors.** This is the table in §3.1.
  - $C_{80}/k_{80}\le3\cdot10^{-18}$ in all cases.
  - The factors $4(d-1)$, $d=2,\dots,6$, on $(8d-5)/2$ give margins $1/(8d-7)$; the factor $8$ on $19/2$ gives $1/17$.
- **B. Pisot example.** The algebra was checked at 60 digits; the numbers are in §3.6.
- **C. Coverage of $\Lambda_{[N,J]}+[-W,W]+c\mathbb Z$ for $\theta=11/2$, $A=1$, $W=1$.**
  - Periods: $c=11^a/2^m$ with $a\le5$, $2<c\le2\cdot10^5$, 46 periods in all. These periods lie in the group of the skeleton, so
    exact coincidences mod $c$ are most likely there.
  - Method: exact computation on the grid $\mathbb Z/D$ with $D=11^{\max(a-N,0)}2^{J-m}\le6\cdot10^7$.
  - Results:
    - 45 of the 46 periods are fully covered by level $J\le13$.
    - For $c=11^5$ only 12 levels fit in the grid. There $3^{12}\cdot2W/c\approx6.6$, and $c=11^5/2$ is covered at $J=13$. This is
      a computational limit, not a counterexample (Theorem 1(2) proves coverage).
    - Tails starting at $N=m+1$ and $N=m+4$ are covered for all six test periods.
    - With smear $\to0$, the largest gap of $\Lambda_{[N,N+L]}/c$ mod 1 is exactly $2^{-(L+1)}$, for $L=8,12,16$ and two periods.
      It tends to 0, as density requires; the dyadic rate reflects the denominator $2$ of $11/2$.
- **D. Proposition 6** ($s=\log3/\log5.5=0.6444$; $J=12$, so $3^{12}$ points, within the complete range).
  - Parameters: $c\in\{3,2\pi,50\}$ and $\alpha/c\in\{0,0.37,0.81\}$.
  - Centred counts for $N=10^3,\dots,10^8$ satisfy $\#/N^s\in[0.22,1.10]$.
  - The maximal window counts over $[M-N,M+N]$ satisfy $\#/N^s\in[0.33,1.10]$.
  - Positive and negative parts are balanced.
  - Fitted exponents are $0.62$–$0.64$; the residual comes from the log-periodic oscillation with period $\log\theta$.
- **E.** $\kappa_A>0$ for $A=1,2,3,5$ (values in §3.4).
- **F. Proposition 7, Step 1.**
  - Setup: three factors with phases and amplitudes $b_j\in\{1.3,0.8,2.0\}$; amplitudes above 1 make the factors change sign.
  - Result: $\|F_3\|_2^2=\int|f_0|^2\prod(1+a_j^2/2)$ to relative error $5\cdot10^{-16}$. The quadrature is a Riemann sum that is
    exact for band-limited integrands.
- **Re-run of `code_B/dioph_numerics.py`.** The output is identical to `code_B/dioph_numerics_out.txt` (4 s). Every number quoted in
  constructor_B §6 matches it:
  - R: 171/171 periods covered; RND: 160/160;
  - P fails at $c=\theta$ and $c=\theta+1/5$; I6 fails at $c=6$ and $c=36$;
  - Pisot $\max\|\lambda/c\|=0.238516$.

---------------------------------------------------------------------------------------------------------------------------------

## 5. Literature, per claim

| Claim | Status | Source |
|---|---|---|
| Theorem 2 | **KNOWN** | [Ber90, Prop. 2.1(1)], restated in [Ber94, §2]; same proof |
| Remark 2.5 | KNOWN (tail form) | [Ber90, Prop. 2.1(2)] |
| Remark 2.2 | KNOWN | [Eg52, Thm 16]; real sequences [We, Rem. 2.7] |
| Lemma 2.3 | KNOWN | [Bu12, Cor. 2.6]; [Pi38]; [Ha19] |
| Theorem 1(1) | elementary | none |
| Theorem 1(2) | new only as an answer to `prob:dioph`; immediate from known results | [Ber90, Prop. 2.1(1)] and [Bu12, Cor. 2.6]; integer-sequence precursor [Ber90, Ex. 6.3] |
| Theorem 1(3) | KNOWN in substance | [Ber90, Prop. 2.2] (digits $\{0,1\}$; same Weyl product) |
| Theorem 3 | NEW AS FAR AS WE CAN TELL; routine | none |
| Corollary 4.2 | immediate from known results | [Pi38] = [Bu12, Thm 2.1], with [Ber90] |
| Proposition 4 | mechanism known | [Ber90, Ex. 5.2, 5.3, Prop. 5.1(2)]; the explicit gap is a computation |
| Proposition 5 | KNOWN in substance | [Ber90, Thm 3.2(1)]; cf. [ET57, Th. 5] |
| Corollaries 5.1, 5.2 | new (statements about the paper's notions) | none |
| Proposition 6 | NEW AS FAR AS WE CAN TELL; routine | none |
| Proposition 7 | NEW AS FAR AS WE CAN TELL as stated; classical method | Kolmogorov's lacunary a.e. theorem; Riesz products [Zy], [Pe] |

**Searches.**
- Full text of [Ber90] §1–§6 and of [Ber94] §2.
- [Bu12] Ch. 2, for Pisot's theorem, Hardy's theorem, Cor. 2.6 and Hardy's question.
- Weber's paper, for Eggleston.
- The constructor's own searches.
- Lacunary sequences: Berend's IP-set results are the relevant literature, and Erdős–Taylor [ET57] is the source he compares with.
- Bohr sets: no further overlap found.

---------------------------------------------------------------------------------------------------------------------------------

## 6. Answers to the specific questions in the task

1. **Do (S1) and (S2) hold exactly as the paper defines them for the explicit skeletons?** Yes, proved exactly. See the closed form
   in §3.1. The margin for $\theta=11/2$ is $1/9$.
2. **Is (H) sufficient for density of $\alpha\Lambda_{\ge N}$ mod 1 for every $\alpha\ne0$?** Yes.
   - $\beta=h\alpha$ is nonzero for every $h\ge1$, so every tail satisfies Berend's hypothesis $\sum\|h\alpha_n\|=\infty$.
   - No Kronecker or Weyl independence is needed.
   - The constructor's proof is correct and is Berend's.
3. **Is Lemma 2.3 classical?** Yes. It is a special case of [Bu12, Cor. 2.6] (Pisot 1938, Vijayaraghavan, Rédei; general $\xi$ via
   Hardy's theorem). The 2-adic proof given is correct.
4. **Is the Pisot computation right?** Yes. The bound is $0.4311<0.432$, and enumeration up to level 14 attains the supremum
   $1/(\theta-1)$.
5. **Proposition 7: a.e. convergence and non-vanishing.**
   - There is no martingale: a.e. convergence comes from the approximate identity, and non-vanishing from the log-product.
   - The independence from (S1) is orthogonality of disjoint spectral shells.
   - Correct. The claims built on it in §5.4–§5.5 are worded too broadly (m4).
6. **Does the citation in Corollary 4.2 give what is needed, including for non-algebraic $\theta$?**
   - The statement used is Pisot's $\ell^2$ theorem, which needs no algebraicity, so it covers transcendental $\theta$.
   - $\sum\|\beta\theta^j\|<\infty$ implies the $\ell^2$ hypothesis.
   - Hardy's theorem ($\theta$ algebraic, $\|\lambda\theta^n\|\to0$) would not suffice; the name should change (m1).
7. **What is "Problem 1", and does thm:B then have genuine content?**
   - Problem 1 is `prob:M1`, and its class is non-empty.
   - On $\Lambda_{11/2}$, thm:B is the only stated result that excludes indicator functions. This is genuine content relative to
     the paper's exclusions.
   - Problem 1 itself stays open (§3.8).
8. **Novelty.**
   - The criterion is known [Ber90].
   - The positive answer to `prob:dioph` is new only because the question is new; it follows in a few lines from [Ber90] and
     [Bu12].
   - Proposition 5 and the Pisot mechanism are in [Ber90].
   - Theorem 3, Propositions 6 and 7 and Corollaries 5.1–5.2 appear new but routine.

---------------------------------------------------------------------------------------------------------------------------------

## 7. Required fixes (consolidated)

**Serious.**
- S1, fixes 1–4: attribute the material to Berend and Bugeaud in Theorem 2, Remark 2.5, Theorem 1(3), Proposition 4, Proposition 5
  and Lemma 2.3. Rewrite the novelty paragraph of §8, and the presentation plan in §9 item 1.
- For the paper: present `thm:dioph` as a proposition derived from [Ber90] and [Bu12], add [Ber90] and [Bu12] to the bibliography,
  and cite [Ber90, Thm 3.2(1)] at l. 135.

**Minor.**
- m1: rename the cited fact to Pisot's $\ell^2$ theorem and add the precise references.
- m2: add $k_1>4W(a-1)/(a-1-4A)$ to the §9 draft theorem.
- m3: cite [Bu12, Cor. 2.6] for Lemma 2.3.
- m4: narrow the paraphrases of Proposition 7.
- m5: Proposition 6 upper bound for all $N\ge1$, with explicit $c_2$.
- m6: notation $\Lambda_{\theta,A}$.
- m7: summary wording.
- m8: complete the Weber reference.
- m9: write $A_j\ge1$.
- m10: optional classical pointers for Proposition 7.

None of these changes a mathematical conclusion.

---------------------------------------------------------------------------------------------------------------------------------

## 8. Cross-check with `blind_reconstruction_B.md` (read after the verdicts were fixed)

- It independently reconstructs the criterion (R1), the positive answer (R2), sharpness for integer and Pisot $\theta$ (R3),
  non-Pisot and random ratios (R4), and product-type candidates (R5). It finds none of them false.
- Its two caveats agree with this audit:
  - $A_j\ge1$ is needed (m9);
  - random ratios need a non-concentration hypothesis on the law, which the uniform law of Theorem 3 satisfies (§3.5).
- It uses Pisot's $\ell^2$ theorem with no algebraicity assumption, as in m1.
- It does not cite [Ber90] either, so finding S1 applies to its literature section as well.
- No point of it contradicts a verdict above.

---------------------------------------------------------------------------------------------------------------------------------

## References (as checked in this audit)

- [Ber90] D. Berend, *IP-sets on the circle*, Canad. J. Math. **42** (1990), no. 4, 575–589. doi:10.4153/CJM-1990-030-8.
  Used: Prop. 2.1(1),(2), Prop. 2.2, Cor. 2.1–2.2, Thm 3.2, Ex. 5.2–5.3, Prop. 5.1, Ex. 6.3.
- [Ber94] D. Berend, *On the roots of certain sequences of congruences*, Acta Arith. **67** (1994), no. 1, 97–104.
  doi:10.4064/aa-67-1-97-104. Used: §2, "Dense parallelepipeds on the circle".
- [Bu12] Y. Bugeaud, *Distribution Modulo One and Diophantine Approximation*, Cambridge Tracts in Mathematics **193**, 2012. Used:
  §2.1, Thm 2.1 (Pisot), Thm 2.5 (Hardy; Pisot), Cor. 2.6 (Pisot, Vijayaraghavan, Rédei), and Hardy's question at the start of
  Ch. 2.
- [Eg52] H. G. Eggleston, *Sets of fractional dimensions which occur in some problems of number theory*, Proc. London Math. Soc. (2)
  **54** (1952), 42–93. Used: Thm 16.
- [ET57] P. Erdős and S. J. Taylor, *On the set of points of convergence of a lacunary trigonometric series and the equidistribution
  properties of related sequences*, Proc. London Math. Soc. (3) **7** (1957), 598–615. Used: Th. 5.
- [Ha19] G. H. Hardy, *A problem of Diophantine approximation*, J. Indian Math. Soc. **11** (1919), 162–166.
- [Pe] J. Peyrière, *Étude de quelques propriétés des produits de Riesz*, Ann. Inst. Fourier **25** (1975), 127–169. Already cited in
  the paper.
- [Pi38] C. Pisot, *La répartition modulo 1 et les nombres algébriques*, Ann. Sc. Norm. Sup. Pisa (2) **7** (1938), 205–248.
- [Sa63] R. Salem, *Algebraic Numbers and Fourier Analysis*, Heath, Boston, 1963. Used: Ch. I, Theorem A.
- [We] H. Weber, *On characterized subgroups of $\mathbb R$ and $\mathbb R/\mathbb Z$*, 2018 or later; journal not identified here.
  Used: Remark 2.7.
- [Zy] A. Zygmund, *Trigonometric Series*, 2nd ed., 1959. Already cited in the paper.
