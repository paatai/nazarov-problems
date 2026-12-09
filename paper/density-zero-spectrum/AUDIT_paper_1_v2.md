STATUS (2026-12-09, paper auditor 1, version 2): COMPLETE. Verdict: **PASS WITH FIXES.** No mathematical error in the
new material: Section 8 and the new text in Sections 1, 3, 5, 7 and 9. Five wording fixes are required (R1–R5):
- three statements claim slightly more than is proved (R1, R3, R4);
- one remark overstates what a proof uses (R2);
- one credit is broader than its source (R5).

Every new locator was checked in its source: Berend, Bugeaud, Erdős–Taylor, Salem. All 24 references are correct and cited.
The build, the scripts and hygiene pass.

# Paper audit 1 — `paper/density-zero-spectrum/main.tex`, version 2

**Audited files.**
- `main.tex`, md5 272b4fc32c86bab6d20d69ea63afeba3. This equals the file in commit beb27351.
- `main.pdf` in the working tree, md5 a66f7de8295b1210e58e91811517fa01, 22 pages.
  - The `main.pdf` inside commit beb27351 is the 15-page version-1 PDF. The commit message says the PDF is held until final.
- Both md5 values were rechecked at the end of the audit and are unchanged.

**Read.**
- `targets/ROLES.md`, `STATUS.md`, `targets/density-zero-spectrum/AUDIT.md` (both verdicts).
- `constructor_B.md`, `audit_hostile_B.md`, `blind_statements_B.md`, `blind_reconstruction_B.md`.
- For §1.6: the first-pass records in `AUDIT.md`.
- The version-1 source at a6147e05, compared through the text diff `git diff a6147e05 beb27351 -- .../main.tex` only.
- The other paper audit of version 2 was not read.

**Sources and scratch code.**
- Third-party sources were downloaded to `/tmp` only:
  - Berend 1990 (publisher PDF);
  - Erdős–Taylor 1957 (Rényi Institute Erdős archive, 1957-10);
  - Bugeaud 2012 and Salem 1963 (public full-text copies).
- Scratch code is in `code_audit1_v2/` (§9).

Line numbers refer to `main.tex`; result numbers are those of the compiled PDF.

## 1. Verdict by check

| Check | Result |
|---|---|
| (1) New statements and proofs | All proofs of §8 are complete and correct, constants included. Statements: R1, R3 and R4 claim slightly more than is proved, and R2 overstates what a proof uses. |
| (1) Blind's precisions | All are in the statements: $A_j\ge1$ (positive integers in the definition and in Prop 8.1, with Remark 8.2(2)); bounded densities in Prop 8.8, with the necessity example in Remark 8.9; Pisot's theorem for every real $\theta>1$ (Thm 8.5); norm convergence in Prop 8.13. |
| (1) Credits and novelty | Berend: all six locators are verified in the source. Bugeaud: Thm 2.1, Thm 2.5 and Cor 2.6 are verified; the names attached to Cor 2.6 need "for $\lambda=1$" (R5). Novelty is limited to Cor 8.11 with Remark 8.7(2) and to Props 8.12 and 8.13, as in `AUDIT.md`. |
| (2) Flagged items | All six checked; details in §4. [ET, Th. 5] was checked in the source and the wording is accurate. |
| (3) Consistency with version 1 | Theorem 1, Remark 3.7(1)–(4) and Problems M1 and M3 are unchanged. Problem `prob:dioph` is removed (answered), and every "no such skeleton is known" sentence is replaced consistently (§7). |
| (4) Scripts | All three were rerun; the outputs are byte-identical to the committed outputs. |
| (5) Hygiene | Pass. |
| (6) Fresh build | Pass: three passes, clean log, 22 pages. |

## 2. Required fixes

Each fix replaces one string that occurs exactly once in `main.tex`. I applied all five to a copy in `/tmp`. Three pdflatex
passes gave 22 pages and a log without warnings.

### R1. Proposition 8.8 (`prop:random`), statement, l. 677

The proposition claims: "every realization of the Riesz skeleton Λ satisfies (S1) and (S2)".
- This needs $\rho_j\in[a,a+\kappa]$ for every outcome.
- A density that vanishes outside $[a,a+\kappa]$ gives this only almost surely.
- Corollary 8.11 also takes "a realization … that satisfies (H)" and uses (S1) for it.

Old:
```
each with a density that is bounded by $D$ and vanishes outside $[a,a+\kappa]$
```
New:
```
each taking values in $[a,a+\kappa]$ and having a density bounded by $D$
```

### R2. Remark 8.9 (`rem:random`), last sentence, l. 694

The sentence says the proof of Proposition 8.8 uses only the non-concentration bound. It also uses two other things:
- $\rho_j\in[a,a+\kappa]$:
  - for (S1) and (S2);
  - in the (H) step, through $\|\rho_jn_j\|\le(a+\kappa)|\delta_j|+|\delta_{j+1}|$.
- The densities, for the linear independence.

Non-concentration alone does not give the linear independence. Take $A=1$, and let $\rho_j$ have an atom of mass $\frac12$ at
$13/2$ and be uniform on $[6,7]$ otherwise:
- this law satisfies $\mathbb P(\|\rho_jm\|<\frac1{12})\le\frac34$ for every $m\ne0$;
- almost surely $\rho_j=13/2$ for infinitely many $j$, and then $k_{j+1}=\frac{13}2k_j$ are linearly dependent over $\mathbb Q$.

Old:
```
The proof of Proposition~\ref{prop:random} only uses that $\mathbb P(\|\rho_jm\|<c_*)\le1-p_*$ for all $j$ and all integers $m\ne0$, for some constants $c_*>0$ and $p_*>0$.
```
New:
```
Besides $\rho_j\in[a,a+\kappa]$, the proof of (H) in Proposition~\ref{prop:random} only uses that $\mathbb P(\|\rho_jm\|<c_*)\le1-p_*$ for all $j$ and all integers $m\ne0$, for some constants $c_*>0$ and $p_*>0$; the proof of the linear independence uses the densities.
```

### R3. §1.3, paragraph after Corollary 1.3, l. 139

"The same holds" includes (S1), and (S1) fails at $J=1$ unless $k_1>4W$; Proposition 8.8 assumes $k_1>4W$. This is the
hostile audit's m2 again, now in the introduction. The abstract is correct as written: it speaks of skeletons "satisfying our
growth conditions" (see O1).

Old:
```
with bounded densities on an interval $[a,a+\kappa]$ with $a>4A+1$ (Proposition~\ref{prop:random})
```
New:
```
with bounded densities on an interval $[a,a+\kappa]$ with $a>4A+1$, when $k_1>4W$ (Proposition~\ref{prop:random})
```

### R4. Paragraph after Proposition 8.13, l. 789

Proposition 8.13 assumes $\sup_J\|F_J\|_2<\infty$.
- An $L^2$ limit implies this bound, so the $L^2$ clause is proved.
- An almost-everywhere limit does not imply it, so the a.e. clause is not proved as written.
- The hostile audit's m4 gives the scope as limits "(a.e., weak or strong)" together with $\sup_J\|F_J\|_2<\infty$.
- The abstract, §1.3, the paragraph after Problem 1 and the last bullet of §9 keep the bound, or refer to "a product as in
  Proposition 8.13", and are correct.

Old:
```
It shows that no example is the limit, in $L^2(\R)$ or almost everywhere, of the partial products of one product of this form, just as Theorem~\ref{thm:B} shows that no example is an indicator function.
```
New:
```
It shows that no example is the limit in $L^2(\R)$ of the partial products of one product of this form, nor their limit almost everywhere when they are bounded in $L^2(\R)$, just as Theorem~\ref{thm:B} shows that no example is an indicator function.
```

### R5. §1.5, second paragraph, l. 147

Bugeaud (p. 21) presents Cor. 2.6, for every $\xi\ne0$, as "an immediate consequence of Theorem 2.5". He writes that the case
$\xi=1$ "has been established independently by Pisot, Vijayaraghavan and Rédei". Lemma 8.4 is stated for every $\lambda\ne0$.
- The hostile audit's finding (f) gives the same attribution: "Pisot, Vijayaraghavan and Rédei for $\xi=1$; general $\xi$ via
  Hardy's theorem".
- Its fix 3 shortened this, and the paper copied the shortened form.

Old:
```
and Lemma~\ref{lem:rational} is a special case of a theorem of Pisot, Vijayaraghavan and R\'edei \cite[Corollary~2.6]{Bu}.
```
New:
```
and Lemma~\ref{lem:rational} is a special case of \cite[Corollary~2.6]{Bu}, which is due to Pisot, Vijayaraghavan and R\'edei for $\lambda=1$.
```

## 3. Optional suggestions

- **O1. Abstract, l. 52.** For parallelism with R3, the clause "independent random variables with bounded densities on
  $[a,a+\kappa]$, $a>4A+1$," could add "and $k_1>4W$". This is not required, because the sentence introduces these skeletons as
  "some of them", that is, Riesz skeletons satisfying the growth conditions.
- **O2. Remark 3.7(5), l. 280.** After "so neither Proposition~\ref{prop:A} nor Lemma~\ref{lem:nested} gives information on
  them", cite "(Corollary~\ref{cor:class}(ii))". That is where (A1) and (A2) are shown to hold at every point.
- **O3. §1.6, l. 150.** "among them Corollary~\ref{cor:fast}(b) and Remarks~\ref{rem:fast} and~\ref{rem:B6riesz}," could read
  "among them Corollary~\ref{cor:fast}(b), Remark~\ref{rem:fast}(1)--(4) and Remark~\ref{rem:B6riesz},".
  - Item (5) of Remark 3.7 is new in version 2, so the two version-1 audits did not check it.
  - Its content was checked by the second-pass hostile audit (§§3.7–3.8 of its report).
- **O4. Sentence after Proposition 7.3, l. 534.** Proposition 8.12 describes the sets $K(\alpha)$, which contain the spectra of
  the fibres; it does not describe the fibres $g_\alpha$ themselves. Suggested: "For the skeletons of Section~\ref{sec:dioph},
  the sets that contain the spectra of the fibres are described in Proposition~\ref{prop:fibres}."
- **O5. §1.3, l. 139.** "If $F_0$ and the real functions $a_j$ are band-limited and" could read "If $F_0$ and the real functions
  $a_j$ are band-limited, with summable bandwidths, and". Proposition 8.13 needs $W'=\sum_jW_j<\infty$.
- **O6. Proof of Proposition 8.1.** No change is needed. For the record, the written proof selects the class $I$ by divergence of
  $\sum_{j\in I}\|qx_j\|$ alone, while Berend selects a class with divergence for every $h$ by a product trick. Both are correct,
  and "his argument" is accurate (§4, item 1).

## 4. The writer's flagged items

1. **Proposition 8.1 against Berend's proof of [Brd, Prop. 2.1(1)] (p. 577).** The steps are the same:
   - the closure contains the closed group generated by the limit points;
   - in the finite case, $2q$ classes $[\frac{i-1}{2q},\frac i{2q})$ and convergence to the endpoint in $q^{-1}\mathbb Z$;
   - blocks of $q$ consecutive terms, one-signed with divergent sum;
   - density of the subsums.

   The paper writes out the semigroup-is-a-group step and the greedy step, which Berend calls clear and evident. Every step was
   checked: the limit points of the class lie in the closed arc intersected with $q^{-1}\mathbb Z$, which is $\{e\}$; then
   $\|qx_j\|=q|x_j-e|$; and $\sum_{n\in F}\beta_n$ is congruent to an element of $E$ because $qe\in\mathbb Z$. Correct.

2. **The Lemma 3.5 step in Proposition 8.10(c).**
   - $\eta_j=k_j/k_{j+1}\le a_j\le\frac1{16}<\frac12$.
   - With $P_0=(1+\eta_N)/k_N$, the first hypothesis of Lemma 3.5 holds with equality.
   - The second hypothesis, $(1+2\eta_{j+1})k_{j+1}/2\le k_{j+1}$, is equivalent to $\eta_{j+1}\le\frac12$.
   - $N$ exists: $k_j\to\infty$, and $r_{j+1}/k_{j+1}=a_j+(r_j/k_j)\eta_j\to0$.
   - The bound: $Pr_N$ and $PW$ are each at most $\frac{17}{16}\cdot\frac1{17}=\frac1{16}$, and
     $\sum_{j\ge N}A_j\|Pk_j\|\le\sum_{j\ge N}a_j\le\frac1{16}$. The total is $\frac3{16}<\frac14$.
   - Exact-arithmetic run of the proof on three truncated skeletons, with weights $A_j=j$, $A_j=1$ and $A_j=j^2$ (§9, part A):
     largest value 0.0205.

3. **Constants of Proposition 8.12.**
   - (ii) Let $J$ be least with $k_{J+1}\ge4(Nc+W)$.
     - Distinct centres $\mu\in\Lambda_{\ge J+1}$ differ by more than $k_{J+1}/2$. At the largest differing index $j^*$,
       $|\mu-\mu'|\ge k_{j^*}-2r_{j^*}>k_{j^*}/2$.
     - Each translate has radius $r_{J+1}<k_{J+1}/4$, so a window of length $2(Nc+W)\le k_{J+1}/2$ meets at most two
       translates.
     - $W\theta^J<4N(c+W)$ gives $(2A+1)^J<(4N(c+W)/W)^s$, and the case $J=0$ is trivial.
     - Hence $c_2=2(4(c+W)/W)^s$ for every $N\ge1$, as the hostile's m5 requires.
   - (iii) Let $J$ be largest with $r_J+W+c\le Nc$.
     - Maximality and $r_{J+1}<k_{J+1}/4$ give $\theta^{J-1}>2Nc/(W\theta^2)$ for $N\ge2(W+c)/c$.
     - With the uniform count $C_JW/c$ from Cor 8.6(iii), this gives $c_1=(W/c)(2c/(W\theta^2))^s$.
   - Brute force (§9, part B: $\theta=11/2$, $c\in\{2.5,3,7,30\}$, $N\le10^4$).
     - The largest value of count$/(c_2N^s)$ is 0.14.
     - The smallest value of count$/(c_1N^s)$ is at least 2.8 for $N\ge10$ ($N\ge300$ when $c=30$). This is consistent with
       "$N\ge N_0$".

4. **Steps 3–4 of Proposition 8.13 (Step 1 also checked).**
   - Step 1: the shells $\{k_j-r_j-W'\le|\xi|\le k_j+r_j+W'\}$ are disjoint, because $k_j-r_j-W'>3(r_j+W')$ and the previous
     outer radius is $r_j+W'$.
   - Step 3, spectra: $\operatorname{spec}v_j\subset\pm k_j+[-W',W']$ follows from the stated fact applied to $F_0a_j$ and a
     modulation.
   - Step 3, cut-off: $\widehat{\psi_{R_J}}=1$ on the shells $j\le J$. It is $0$ on the shells $j>J$, because
     $k_{J+1}-W'>4k_J+3W'\ge2R_J$.
   - Step 3, convergence: a Schwartz $\psi$ has an integrable radially decreasing majorant and $\int\psi=1$, so [St, Ch. III §2]
     gives $V*\psi_R\to V$ almost everywhere. Then $F_0\ne0$ almost everywhere.
   - Step 4: $1+u_j$ is entire and equals 1 at the zeros of the cosine, so its real zeros are isolated.
     $|\log(1+x)-x|\le x^2$ for $|x|\le\frac12$. The a.e. limit equals the $L^2$ limit, by a subsequence.
   - Correct.

5. **§1.6 Verification.** Checked sentence by sentence in §6. It is accurate.

6. **[ET, Theorem 5].** Checked in the source (p. 603): "Suppose $\{n_k\}$ is such that $\sum t_k^{-1}$ converges; then for any
   $\{\mu_k\}$ the series $\sum|\sin(n_kx-\mu_k)|$ converges absolutely for values of $x$ in a set of power continuum." Here
   $t_k=n_{k+1}/n_k$, and the proof uses nested intervals.
   - Berend writes after his Theorem 3.2 (p. 581): "The first part of the theorem should be compared with [2, Th. 5]", where
     [2] is Erdős–Taylor.
   - The paper's "(compare \cite[Theorem~5]{ET})" is therefore accurate and cautious. No change is needed.

Also checked in full:
- Remark 8.2;
- Lemma 8.3: the two-sided fibres, using compactness of $\mathbb T$ and (S1);
- Lemma 8.4;
- Cor 8.6(i)–(iii): the margins, $\|x\|^2\le\|x\|/2$, $D_A$ and $\kappa_A$, uniformity over arcs;
- Remark 8.7: the group $11W\mathbb Z[\frac12]$, $\theta=19/2$ with $d=3$ and $r=1$;
- Prop 8.8: the cover of $\{\|\rho m\|<c_*\}$ by at most $\kappa|m|+2$ intervals, $D\kappa\ge1$, the countable union
  $\mathcal E(j_1,n)$, the bound $2^{-L-1}$;
- Prop 8.10(a): the bound $0.4310989$ and the share $13.78\%$; Prop 8.10(b);
- Cor 8.11;
- the paragraph after Cor 8.11: $k_J/(r_J+W)\le\theta$, and $k_J\ge32(r_J+W)$ for all $J$ only if $\theta\ge33$.

## 5. References

Every locator in the new text, checked in the source:

| Citation | Used at | Source check |
|---|---|---|
| [Brd, Prop. 2.1(1)] | §1.5, Prop 8.1 | p. 576: if Σ‖hα_n‖ = ∞ for every h ∈ ℕ, then IP-(α_n) is dense in 𝕋 |
| [Brd, Prop. 2.1(2)] | §1.5, Rem 8.2(1) | p. 576: density of IP-(α_n) implies Σ‖hα_n‖ ≥ 1 for every h |
| [Brd, Prop. 2.2] | §1.5, Cor 8.6(iii) | pp. 576–579: the u.d. criterion, proved by the Weyl-criterion product of cosines |
| [Brd, Thm 3.2(1)] | §1.5, Rem 3.7(5) | pp. 580–581: $\sum a_n/a_{n+1}<\infty$ gives uncountably many $\alpha$ with IP-$(a_n\alpha)\subset[0,\varepsilon]$; nested intervals |
| [Brd, Ex. 5.2, 5.3] | §1.5, Prop 8.10(a) | p. 586: Fibonacci, Σ_{n≥3}‖F_nλ_1‖ < 1; Pisot recurrences in general |
| [Bu, Thm 2.1] | after Thm 8.5 | p. 16: α > 1, ξ ≠ 0 real with Σ‖ξα^n‖² < ∞ imply α Pisot and ξ ∈ ℚ(α); no algebraicity assumed |
| [Bu, Thm 2.5] | after Thm 8.5 | pp. 20–21: α algebraic and ‖ξα^n‖ → 0 imply α Pisot (Hardy; Pisot) |
| [Bu, Cor. 2.6] | §1.5, Lemma 8.4 | p. 21: for $\xi\ne0$ and coprime $p>q\ge2$, $\{\xi(p/q)^n\}$ has infinitely many limit points; Pisot, Vijayaraghavan, Rédei for $\xi=1$ (R5) |
| [ET, Th. 5] | §1.5 | p. 603; see §4, item 6 |
| [Sa, Ch. I, §3, Thm A] | after Thm 8.5 | §3 "Characterization of the numbers of the class S", p. 4: the $\ell^2$ theorem |
| [Pi] | Thm 8.5 | It is Bugeaud's [565] and Berend's [7]: Ann. Sc. Norm. Sup. Pisa (2) 7 (1938), 205–248 |
| [St, Ch. III, §2] | Prop 8.13, Step 3 | the standard approximate-identity theorem; hypotheses checked in §4, item 4 |

- **Bibliographic data.** Crossref metadata for the DOIs match the entries:
  - [Brd]: vol. 42, no. 4, pp. 575–589, 1990;
  - [ET]: (3) 7, no. 1, pp. 598–615, 1957;
  - [Bu]: 2012.
- **Citations.** All 24 entries are cited at least once. The version-1 entries are unchanged and were checked by the
  version-1 audits.
- **Novelty.** The claims follow the coordinator's second-pass verdict.
  - §1.5 says that "only the application of these facts to Question 1.1 (Corollary 8.11 and Remark 8.7(2)) and
    Propositions 8.12 and 8.13 are new".
  - Remark 8.7(2) is the constructor's application of Corollaries 5.5–5.6 to these skeletons (constructor_B §5.1, which the
    hostile audit checked).
  - Proposition 8.8 is called a short corollary of known results. This is more modest than the hostile's "new as far as we can
    tell; routine", and is not a strengthening.
  - The abstract and §1.3 credit Berend and Pisot.

## 6. §1.6 Verification, sentence by sentence

- **Two passes, each with an adversarial audit and an independent blind reconstruction.** Correct. The blind reconstructions
  read the statements only (`blind_statements*.md`).
- **First pass, both checks confirmed:** Theorems 1 and 2, Cor 6.2, and the bounded-degree exclusion (Lemma 3.5, Cor 3.6(a)).
  - Correct: blind D1–D4, where D4 is Theorem H with Cor H.1; the hostile found these VALID.
  - Cor 6.3 (H.2) was confirmed by the audit only and is correctly not listed.
  - "Weaker growth conditions … follows it": blind D2 and D3; correct.
- **"The other results of Sections 3–7 were confirmed by the audit".** Correct. The first-pass hostile table lists them; the two
  INVALID items were removed from the paper.
- **Statements first written for version 1 were checked by its two audits.** Correct, up to item (5) of Remark 3.7 (O3).
- **Second pass, both checks confirmed:**

  | Paper | Blind reconstruction B | Hostile audit B |
  |---|---|---|
  | Prop 8.1 | R1 | Theorem 2 |
  | Lemma 8.4 | Lemma 2.2 | Lemma 2.3 |
  | Cor 8.6(i), (ii) | R2, R4 | Theorem 1(1)–(2), Cor 4.2 |
  | Prop 8.8 | R4 | Theorem 3 |
  | Prop 8.10 | R3(a)–(c) | Prop 4, integer $\theta$, Prop 5 |
  | Prop 8.13 | R5 | Prop 7 |

  Correct.
- **"Forms … follow the reconstruction; the audit checked … uniformly distributed ratios, under (S1), weak convergence".**
  Correct:
  - the constructor's Theorem 3 has $\rho_j$ uniform on $[a,a+1]$ and a stronger condition on $k_1$;
  - the constructor's Proposition 5 assumes (S1);
  - the constructor's Proposition 7 claims weak convergence;
  - the blind's Lemma 2.1 uses $k_1>4W$, its R3(c) needs no size condition, and its R5 gives norm convergence.
- **The reconstruction showed $A_j\ge1$ is needed (Rem 8.2(2)), and that non-concentration is needed (Rem 8.9).** Correct: the
  blind's Remarks 1.2(i) and 4.6. The example in Remark 8.9 is right: for $\rho_j\in\{6,7\}$ and $k_1=6W$, $\Lambda\subset6W\mathbb Z$.
- **Audit-only list.** Correct, with Lemma 8.3 = `lem:twosided` and Lemma 8.4 = `lem:rational`. The list is Remark 8.2(1),
  Lemma 8.3, Cor 8.6(iii), Remark 8.7, the linear independence, Cor 8.11 and Prop 8.12.
- **"No error that affects the statements; most of the Diophantine part is in Berend; required the attributions".** Correct:
  `AUDIT.md`, and hostile S1, fixes 1–4.
- **"Numerical evidence only; no proof depends on them".** Correct. Every constant used in a proof is derived analytically.

## 7. Consistency with version 1

- **Unchanged.** No diff hunk touches the statement of Theorem 1, Remark 3.7(1)–(4), or the statements of Problems M1 and M3.
  Problem M3 is now Problem 2.
- **New in Remark 3.7.** Item (5) is added and is consistent with Prop 8.10 and Cor 8.6.
- **Problem `prob:dioph`.** It is removed. It is answered by Cor 8.6, and the text says so twice: in §1.5 and after Problem 1.
- **Problem 1′ ($\theta=11/2$, $A=1$).** It lies in the class (Cor 8.6). The claim "by dilation the value of $W$ is irrelevant"
  is correct.
- **"No such Riesz skeleton is known" sentences.** Every version-1 occurrence is replaced consistently:
  - abstract;
  - §1.4;
  - the paragraph after Cor 5.3;
  - §9, bullets 1–2 and the paragraph after Problem 1.
- **Known exclusions.** The §9 bullets list exactly the exclusions proved: Cor 3.4, Cor 3.6, Prop 8.10(a)–(c), and Nazarov
  (3.4). "Riesz skeletons with fast growth" became "$\sum_jA_jk_j/k_{j+1}<\infty$", which contains Cor 3.6(b).
- **Numbering.** The labels of the fresh build agree with version 1 for every version-1 label, except `sec:open` (8 → 9) and
  `prob:M3` (3 → 2).
- **No strengthening of version-1 claims.** The novelty of Theorem 1 is still "in its generality". Its extra information is
  still confined to skeletons with full periodizations that violate (3.4); such skeletons now exist. N161 stays PARTIAL, and
  the abstract and §1.4 say the question is open.

## 8. Build, scripts, hygiene

- **Fresh build.**
  - Steps: `main.tex` was copied to `/tmp/audit1v2_build/` and built with three pdflatex passes (nice 10, timeout 600).
  - Log: no warnings, no undefined references, no overfull or underfull boxes. The only match of "warning" is the package name
    infwarerr.
  - `pdfinfo`: 22 pages, letter size, Title is the paper title, Author "Curated by Paata Ivanisvili", Creator and Producer
    empty.
- **Scripts.** `code/checks.py`, `code/dioph_numerics.py` and `code/audit_B_checks.py` were rerun from copies in `/tmp`, with
  `nice -n 10` and `timeout 600`, single-threaded, about 14 s in total.
  - All three outputs are byte-identical to `checks_out.txt`, `dioph_numerics_out.txt` and `audit_B_checks_out.txt`.
  - The values quoted in Remark 8.14 match the outputs:
    - margin $1/9$;
    - Pisot maximum 0.238516;
    - full cover for $\theta=11/2$ and failure at $c=W\theta$ (Pisot) and at $c=6W$ ($\theta=6$);
    - fibre counts;
    - the norm identity.
- **Hygiene.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`, with no address, e-mail,
    `\thanks` or affiliation.
  - The acknowledgment is an unnumbered subsection, the last text before the bibliography. It is exactly the required sentence,
    checked character by character; per the writing rule it is not reproduced here.
  - No other company or product name occurs in `main.tex` or `code/`. "University" occurs only in publisher names in the
    bibliography.
  - No e-mail address occurs in `main.tex` or `code/`.

## 9. Scratch code (`code_audit1_v2/`, evidence only)

`check_constants.py` runs with `nice -n 10 timeout 600 python3 -B check_constants.py` in 6 s on one core. Its output is in
`check_constants_out.txt`. It has three parts:
- **A.** Proposition 8.10(c): the proof is run in exact rational arithmetic on three truncated skeletons, with unbounded weights
  in two of them. It checks:
  - the choice of $N$;
  - the hypotheses of Lemma 3.5;
  - the nested intervals;
  - $\max(\|P\lambda\|+PW)\le\frac3{16}$ over all of $\Lambda_{\le J}$.
- **B.** Proposition 8.12(ii), (iii) by brute force, as in §4, item 3.
- **C.** Proposition 8.8, the non-concentration bound, computed exactly for uniform and two-step densities and $1\le m<400$. The
  largest value of $\mathbb P(\|\rho m\|<c_*)$ is 0.30, below $\frac12$.

## Confirmation round (version 2, revision 1)

**Verdict: FAIL, for one phrase only.** All five of my fixes are resolved verbatim, and nothing outside the fixes changed. Of the
other auditor's fixes, one introduces an error. Its §1.3 wording "If $F_0\ne0$ and the real functions $a_j$ are band-limited"
drops the hypothesis that $F_0$ is band-limited, and without that hypothesis the sentence is false. The required fix below is the
only change needed; every other check in this round passes.

**Inputs.**
- Source commit 2cbf5f20.
- `main.tex` md5 a914b02886554f56c05322b42e1ea463, the same as `git show 2cbf5f20:paper/density-zero-spectrum/main.tex`.
- `main.pdf` md5 c2b268214be7f5774583962003be8d57 (working tree, not committed); `pdfinfo` gives 22 pages and Author "Curated
  by Paata Ivanisvili".
- Only the text diff was used: `git diff beb27351 2cbf5f20 -- paper/density-zero-spectrum/main.tex`. The PDF was not diffed.

### Required fix (exact)

**§1.3, paragraph after Corollary 1.3, l. 139 (p. 3), the sentence citing Proposition 8.13 (`prop:products`).**

The problem:
- "If $F_0\ne0$ and the real functions $a_j$ are band-limited" reads as two conditions: $F_0\ne0$, and the $a_j$ are
  band-limited. The sentence no longer requires $F_0$ to be band-limited.
- Read this way, the sentence is false. Take $F_0=\mathbf 1_{[0,1]}$ and $a_j=0$. The partial products equal $F_0$, so they are
  bounded in $L^2(\R)$, and their limit vanishes outside $[0,1]$.
- Proposition 8.13 assumes $F_0\in PW_{W_0}$ with $F_0\ne0$, and the revised abstract says "nonzero band-limited $F_0$".
- In revision 0 the sentence required $F_0$ to be band-limited but not nonzero ("If $F_0$ and the real functions $a_j$ are
  band-limited"). The other auditor's R3 added "nonzero" but lost "band-limited".

Old text (it occurs once):

```
If $F_0\ne0$ and the real functions $a_j$ are band-limited and the partial products
```

New text:

```
If $F_0$ is nonzero and band-limited, the real functions $a_j$ are band-limited, and the partial products
```

A scratch copy with this replacement builds cleanly in three passes: 22 pp., no warnings, no overfull or underfull boxes.

### The changed lines

Diffed word by word, `main.tex` has 902 lines before and after, and exactly 7 lines changed.

| Line | Change | Source | Check |
|---|---|---|---|
| 52, abstract | "the spectra of the fibres of the periodization lie in sets that" | audit 2 R4 | correct |
| 52, abstract | "nonzero band-limited $F_0$" | audit 2 R3 | correct |
| 139, §1.3 | ", when $k_1>4W$" | audit 1 R3 = audit 2 R2 | verbatim, applied once |
| 139, §1.3 | "If $F_0\ne0$ and the real functions …" | audit 2 R3 | **error**, see the required fix |
| 147, §1.5 | Bugeaud's Cor. 2.6, due to Pisot, Vijayaraghavan and Rédei for λ = 1 | audit 1 R5 | verbatim |
| 677, Prop 8.8 | ρ_j taking values in [a, a+κ], with a density bounded by D | audit 1 R1 | verbatim |
| 694, Rem 8.9 | "Besides … (H) in … the linear independence uses the densities." | audit 1 R2 | verbatim |
| 789, after Prop 8.13 | the a.e. limit only when the partial products are bounded in L² | audit 1 R4 = audit 2 R1 | verbatim (my wording) |
| 802, §9 fourth bullet | "the Fourier coefficients of … vanish outside sets $K(\alpha)$ that" | audit 2 R4 | correct |

**My fixes R1–R5.** A script compared the old and new texts of §2 with revision 1. For each fix, the old text occurs once in
revision 0 and not in revision 1, and the new text occurs exactly once in revision 1. All five are resolved.

**The other auditor's fixes R1–R4.** I checked their texts in `AUDIT_paper_2_v2.md` the same way.
- R1 overlaps my R4 and was applied in my wording, so its own new text correctly does not occur.
- R2 is my R3.
- R3, abstract: correct. With $F_0=0$ the conclusion fails, and Proposition 8.13 assumes $F_0\ne0$.
- R3, §1.3: see the required fix.
- R4, abstract and §9: correct.
  - By Lemma 3.2(i) (`lem:zak`) with $p=1/c$, $\operatorname{spec}F\subset\Lambda+[-W,W]$ implies that the Fourier coefficients
    of the fibres $g_\alpha$ vanish outside $K(\alpha)$.
  - Proposition 8.12 proves that $K(\alpha)$ is unbounded in both directions and has of the order of $N^s$ elements in
    $[-N,N]$.
  - The new texts state no more than these two results give, and they no longer call the fibres themselves "unbounded".

**Nothing else changed.**
- No other word of `main.tex` changed.
- The new build has the same 69 label numbers as the revision-0 build (compared from `main.aux`).
- `code/` is unchanged (empty diff), so the script reruns of §8 still apply.
- The new entry in `REVISIONS.md` describes exactly these changes.

**Fresh build** (`/tmp/audit1v2_rev1/`, three `pdflatex` passes, `nice -n 10`, `timeout 600`):
- the build is from the committed `main.tex` (md5 a914b028…);
- no errors, no warnings, no undefined references, no overfull or underfull boxes; 22 pp.;
- `pdfinfo`: Title is the paper title, Author "Curated by Paata Ivanisvili", Creator and Producer empty.

**Hygiene.**
- The diff touches neither `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 46) nor `pdfauthor` (l. 5).
- The acknowledgment is unchanged; it is not reproduced here.
- The changed lines contain no company or product name, no e-mail and no affiliation.

**Optional (pre-existing, not part of the verdict).** Proposition 8.12 assumes a period $c>2W$, as §1.3 says. The abstract and the
§9 fourth bullet do not repeat this condition. For example, the bullet could say "for periods $c>2W$".

## Confirmation round 2 (version 2, revision 2)

**Verdict: PASS.** The required fix of the first confirmation round is resolved, and nothing else in `main.tex` changed.

**Inputs.**
- Source commit 5a6e5f66.
- `main.tex` md5 f0247df9a185fdb32bfcf7a8914ef97f, the same as `git show 5a6e5f66:paper/density-zero-spectrum/main.tex`.
- `main.pdf` md5 3d983cee8acf618512a1d0a4e21d076e (working tree); `pdfinfo` gives 22 pages and Author "Curated by Paata
  Ivanisvili".
- Only the text diff was used: `git diff 2cbf5f20 5a6e5f66 -- paper/density-zero-spectrum/main.tex`. The PDF was not diffed.

**The fix.** Line 139 (§1.3) now reads: "If $F_0$ is nonzero and band-limited, the real functions $a_j$ are band-limited and the
partial products of $F_0\prod_j(1+a_j\cos(2\pi k_jt+\varphi_j))$ are bounded in $L^2(\R)$, then they converge to a function that is
nonzero almost everywhere".
- This is the replacement from my final reply of the first confirmation round, applied verbatim.
- It has no comma after "are band-limited", unlike the exact text in the section above. The comma is not needed: the sentence is
  a list of three conditions, it states that $F_0$ is nonzero and band-limited, and it reads correctly without the comma.
- The hypotheses now match Proposition 8.13 and the abstract. The old text "If $F_0\ne0$ and the real functions" no longer occurs.

**Nothing else changed.**
- Diffed word by word, `main.tex` has 902 lines in both revisions. Only line 139 changed, and only in this phrase.
- The new build has the same 69 label numbers as the revision-1 build (compared from `main.aux`).
- `code/` is unchanged (empty diff).
- The entry "Version 2, revision 2" in `REVISIONS.md` describes exactly this change.

**Fresh build** (`/tmp/audit1v2_rev2/`, three `pdflatex` passes, `nice -n 10`, `timeout 600`):
- the build is from the committed `main.tex` (md5 f0247df9…);
- no errors, no warnings, no undefined references, no overfull or underfull boxes; 22 pp.;
- `pdfinfo`: Title is the paper title, Author "Curated by Paata Ivanisvili", Creator and Producer empty.

**Hygiene.**
- The diff touches neither the author line (l. 46), nor `pdfauthor` (l. 5), nor the acknowledgment.
- The changed line contains no company or product name, no e-mail and no affiliation.

**Status of all fixes.** Both auditors' required fixes for version 2 are now in place: my R1–R5, the other auditor's R1–R4, and
the fix from the first confirmation round. The optional note on $c>2W$ at the end of the previous section still stands and is not
required.
