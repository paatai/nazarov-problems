# Revisions — paper/turan-small-sets

Response to `AUDIT_paper_1.md` (required R1–R2, optional O1–O6) and `AUDIT_paper_2.md` (required R1–R2, optional O1–O8).
Both audits returned PASS WITH MINOR REVISIONS. Their required changes coincide: R1 corrects two sentences in the proof of
Theorem C, and R2 corrects the product formula for C_m in Remark 7.3(a). "Old l." refers to the audited `main.tex`, "new l." to
the revised one. Old and new line numbers coincide up to l. 780. Deleting Remark 8.6(b) (old l. 781) shifts every later line up
by one, so from old l. 782 on, new l. = old l. − 1.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `1ca155a086b8b8ccdf7ae7f6fb57aa3c`, 1028 | `82d1ed2414f1cb2ed4d29d997976fd1b`, 22 pp. |
| revised | `da9fe8b1f101e442f827d5d53daa4550`, 1027 | `08100088535a4db93e23919f0761a4ad`, 22 pp. |

## Changes that strengthen a statement (both auditors: please re-check)
Four changes make a statement stronger. Each one was verified as described in its item below.
1. **Audit 2 O1.** Proposition 6.5 and Remark 6.6: the rate 14.4v is replaced by 7.2v (ll. 578, 582, 586).
2. **Audit 1 O4.** Remark 6.6 now also covers sums whose active frequencies form a single κ-cluster (l. 586).
3. **Audit 2 O6.** §11, "An open instance": a new sentence says that for x ≤ 1/8 and D ≥ e^{Cs} the progression of large
   clusters is covered, with ratio at most mΓ_m(2A_N)^{s−1} = e^{O(√n)} (old l. 932, new l. 931). The last step differs from
   the auditor's suggestion: it uses Lemma 2.2 instead of Theorem A (see the item for the reason).
4. **Audit 1 O6.** §11: the inequality defining a family of counterexamples is now strict (old l. 916, new l. 915).

No other statement became stronger. The other changes correct wording (R1, R2), narrow a claim (audit 1 O2), or reword
without changing content.

## Build and checks
- Three pdflatex passes (in a scratch copy) give no warnings, no overfull or underfull boxes and no undefined references or
  citations. The only matches of "warning" or "rerun" in `main.log` are the package names `infwarerr` and `rerunfilecheck`.
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- No auxiliary file is in the paper directory. The build was done in /tmp, only `main.pdf` was copied, and `latexmk -c` was
  run in the paper directory.
- PDF metadata: the Title is unchanged, the Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer are empty.
  The `\hypersetup` line (l. 6) and the author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 49) are unchanged.
- The prescribed acknowledgment sentence is unchanged (old l. 959, new l. 958). It is still the last line before the
  bibliography, in `main.tex` and in the PDF. A grep of `main.tex` and of the PDF text finds no other mention of companies,
  labs or software agents.
- No numbered environment was added or removed, so the numbering of all results is unchanged. The page count is unchanged (22).
- Code: no number computed in `code/` depends on the changed text. `constants.py` certifies constants of Theorem 3.1,
  Theorem A, Proposition 3.4, Lemma 6.1, Proposition 6.3, Lemma 6.4, Lemma 7.2, Proposition 8.7, Remark 5.2 and Example 8.3. Of
  these, only the wording of Lemma 6.4 changed (audit 2 O4), and none of its constants did. `worst_case.py` is the
  numerical scan of §10. As a check, `constants.py` was rerun on a scratch copy pinned to 2 cores: its output is identical to
  `code/constants.txt` (33/33 PASS).

## Audit 1

**R1 (l. 641, proof of Theorem C; audit 2 R1, ll. 640–641).** Applied, as one merged text for both audits.
- Old l. 641: "Every frequency in $F_{c+1}\cup\dots\cup F_{m'}$ exceeds every frequency in $F_1\cup\dots\cup F_c$ by at least
  $d_c$, and the frequencies of consecutive clusters $F_{c_1},\dots,F_{c_2}$ lie in an interval of length at most
  $\sum_{c=c_1}^{c_2}\kappa(n_c-1)+\sum_{c=c_1}^{c_2-1}d_c$."
- New l. 641:
  - It first writes $M_c=\max_{c'\le c}(\omega_{c'}+\kappa(n_{c'}-1))$, so that $d_c=\max\{0,\omega_{c+1}-M_c\}$ and
    every frequency in $F_1\cup\dots\cup F_c$ is at most $M_c$.
  - *First statement:* "If $d_c>0$, then $\omega_{c+1}=M_c+d_c$, so every frequency in $F_{c+1}\cup\dots\cup F_{m'}$,
    being at least $\omega_{c+1}$, exceeds every frequency in $F_1\cup\dots\cup F_c$ by at least $d_c$."
  - *Second statement:* "If $c_1=1$ or $d_{c_1-1}>0$, then the frequencies of the consecutive clusters
    $F_{c_1},\dots,F_{c_2}$ lie in an interval of length at most …" (the same bound as before).
  - The proof of the second statement follows: for $c_1\le c<c_2$ the maximum $M_c$ is attained at some $c'\ge c_1$.
    This is clear if $c_1=1$. If $c_1>1$, then $\omega_{c_1}=M_{c_1-1}+d_{c_1-1}>M_{c_1-1}$. Moreover
    $\omega_{c+1}\le M_c+d_c$, and the claim follows by induction on $c_2$.
- How the two replacement texts were merged: both audits give the same two corrected hypotheses ($d_c>0$, and $c_1=1$ or
  $d_{c_1-1}>0$) and the same induction. The merged text keeps both. It adds the one-line reason for the first statement and
  the reason why the maximum is attained at some $c'\ge c_1$, which both replacement texts state without proof.
- Grouping step, l. 643 (audit 2 cites it as l. 644), in the sentence after the choice of $i_*$. Old: "Then every gap $d_c$
  between consecutive groups satisfies $d_c\ge\gamma:=ns_{i_*+1}$, and each group $g$, …". New: "Then every gap $d_c$ between
  consecutive groups satisfies $d_c\ge\gamma:=ns_{i_*+1}>0$, so the first statement above applies to it, and every group
  $F_{c_1},\dots,F_{c_2}$ has $c_1=1$ or $d_{c_1-1}\ge\gamma$, so the second statement applies to it. Since the gaps $d_c$
  inside the groups are less than $ns_{i_*}$, and there are at most $m-1$ of them in all, each group $g$, …". This combines
  audit 1's insertion ("each group begins with $F_1$ or right after a gap $d_c\ge\gamma>0$, so both statements above apply")
  and audit 2's insertion ("so every group … has $c_1=1$ or $d_{c_1-1}\ge\gamma>0$"). It also says where the spread bound
  $\sigma_g\le\kappa(n_g-1)+(m-1)ns_{i_*}$ comes from.
- Case $k\ge2$, l. 655: "and by construction every frequency of a later group exceeds every frequency of an earlier group by
  at least $\gamma$" now reads "and, by the first statement above, every frequency …". This makes the case cite the corrected
  statement, applied to a gap $d_c\ge\gamma>0$.
- Unchanged, and now justified by the corrected statements:
  - Case $k=1$ (l. 649) uses the second statement with $c_1=1$.
  - The spread bounds (ll. 644–646) and the bound for $K_0$ (l. 655) use the second statement for each group.
  - $\omega'_{g+1}-\omega'_g\ge\gamma$ (l. 655) uses the first statement.
- Check: proved by hand as above. A randomized check was run with a scratch script outside the repository (pure Python, one
  core, seed 20261207). It drew 40,000 configurations with $m\in\{2,\dots,6\}$, between 2 and $m$ clusters of sizes 1–8,
  $\kappa\in\{0.1,0.5,1\}$ and $x$ log-uniform in $[10^{-8},10^{-1}]$, and grouped each configuration as in the proof.
  - The original first and second statements failed 21,694 and 4,420 times.
  - The corrected first statement failed 0 times over 50,931 cases with $d_c>0$. The corrected second statement failed
    0 times over 213,252 runs with $c_1=1$ or $d_{c_1-1}>0$.
  - The consequences the proof draws had 0 failures. These are: each group starts at $c_1=1$ or after a gap $\ge\gamma>0$;
    later groups exceed earlier ones by $\ge\gamma$; $\sigma_g\le\kappa(n_g-1)+(m-1)ns_{i_*}$; and
    $\sum_g\sigma_g\le n(1+(m-1)s_{i_*})$.
- No result changes.

**R2 (l. 673, Remark 7.3(a); audit 2 R2).** Applied. "$C_m=\prod_{j\le m}j\Gamma_j=e^{O(m^2)}$" becomes
"$C_m=\prod_{2\le j\le m}j\Gamma_j=e^{O(m^2)}$". This matches $C_1=1$ (l. 635) and $C_m=m\Gamma_mC_{m-1}$ (l. 667).

**O1 (ll. 180, 500).** Applied as suggested. In l. 180, "but it does not imply Problem~Q" becomes "but it does not give
Problem~Q". In l. 500, "does not imply Problem~Q, because" becomes "does not give Problem~Q directly, because". The row for
Remark 5.2 in `STATUS.md` is reworded in the same way.

**O2 (abstract, l. 55; l. 156).** Applied with the auditor's first wording, in both places, and also at l. 184, which makes
the same claim.
- l. 55: "…placed along an arithmetic progression with arbitrary step." becomes "…placed along an arithmetic progression with
  arbitrary step, provided that they occupy a positive proportion of its terms."
- l. 156: "there is no restriction on their number." becomes "there is no restriction on their number, provided that they
  occupy a positive proportion of its terms."
- l. 184 (what a family of counterexamples cannot be): "clusters of bounded size along an arithmetic progression or at
  comparable separations" becomes "clusters of bounded size occupying a positive proportion of the terms of an arithmetic
  progression, or at comparable separations".
- Check: for clusters of at most $s_0$ frequencies, this condition is equivalent to the hypothesis $m-1\le\kappa(n-1)$ of
  Theorem D for some fixed κ.
  - If $m-1\le\kappa(n-1)$: at least $n/s_0$ of the $m\le(\kappa+1)n$ terms are occupied, a proportion of at least
    $1/(s_0(\kappa+1))$.
  - Conversely, if a proportion $p>0$ of the terms is occupied, then $m\le n/p$, so $m-1\le\frac2p(n-1)$ for $n\ge2$.
- The change narrows the claims and strengthens nothing. "Comparable separations" (Proposition 8.7) already includes its
  density condition $\omega_k-\omega_1\le\kappa'(n-1)\gamma$.

**O3 (l. 421, Remark 3.3).** Applied. "The proof of Theorem~\ref{thm:T1} uses $t^*$ only through $\sup_K|P|=\sup_I|P|$, and
$E$ only through $|E\cap K|$. Consequently:" becomes "Rescaling windows to $I$ and applying Theorem~A gives the following
local form of Corollary~\ref{cor:A}(c):". The italic statement and the argument after "Indeed" are unchanged. The statement
is Corollary 3.2(c) for the rescaled pair $(P_K,E_K)$, whose spread is at most $n-1$. When the hypothesis of (c) on $|E_K|$
fails, the bound holds anyway, because $\min\{\frac14,(c/7.2)^2\}\ge\min\{\frac18,(c/7.2)^3\}$.

**O4 (Remark 6.6, l. 586). STRENGTHENING — please re-check.** Applied.
- The class "form a disjoint union of two $\kappa$-clusters" becomes "form a disjoint union of at most two nonempty
  $\kappa$-clusters".
- New sentence in the proof: "If there is only one cluster, Corollary~\ref{cor:A}(a) with $K=\kappa$ bounds the ratio by
  $e^{7.2u(x)n}\le e^{7.2v(x)n}$, since $x<x_0<\frac18$." The next case now begins "Otherwise, if $x'<x_0$, …". The case
  $x'\ge x_0$ (Lemma 2.2) applies to both.
- Check:
  - A single κ-cluster with $n$ frequencies has $\Lambda(P)\le\kappa(n-1)$.
  - Corollary 3.2(a) with $K=\kappa\le1$ has threshold $\min\{\frac14,\frac1{8\kappa}\}\ge\frac18$, and $x_0<\frac1{16}$
    because $x_0+\sqrt{x_0}\le\frac14$.
  - Its rate is $7.2\max\{\sqrt x,(\kappa x)^{1/3}\}=7.2u(x)\le7.2u(x+\sqrt x)\le7.2v(x)$, with $\eps_n=0\le\eps_n$ of the
    remark.

**O5 (§1.1, ε_n depending on |E|).** Declined. The remark is true (by β(x) ≤ B(x) and Lemma 1.1), but it would add a new
statement that the paper does not use, and this revision adds no new claims other than verified strengthenings of existing
ones.

**O6 (old l. 916, new l. 915, §11). STRENGTHENING — please re-check.** Applied. In the display, "$\sup_I|P_\nu|\ge
e^{c(n_\nu-1)}\sup_{I\setminus E_\nu}|P_\nu|$" becomes "$\sup_I|P_\nu|>e^{c(n_\nu-1)}\sup_{I\setminus E_\nu}|P_\nu|$". This
now matches the hypotheses of Corollary 3.2(c) and Remark 3.3 verbatim.
- Check: suppose β(x) ≥ b for all x > 0. For each $x=1/\nu$ there are arbitrarily large $n$ with $\frac1n\log M_n(x)>\frac34b$.
  Hence there is a pair $(P,E)$ with $P\in\cE_n$, $|E|\le x$ and ratio $>e^{3bn/4}\ge e^{3bn(P)/4}>e^{(b/2)(n(P)-1)}$.
- By Lemma 2.2 the ratio is at most $(A_N/(1-x))^{n(P)-1}$, so $n(P)\to\infty$ along such pairs.

## Audit 2

**R1 (ll. 640–641) and R2 (l. 673).** Applied; see audit 1 R1 and R2 (identical changes). Audit 2's "line 644" for the
grouping sentence is l. 643 of the audited file.

**O1 (Proposition 6.5, Remark 6.6; ll. 578, 582, 586). STRENGTHENING — please re-check.** Applied.
- l. 578 (statement of Proposition 6.5): $e^{14.4vn}$ becomes $e^{7.2vn}$.
- l. 582 (end of the proof).
  - Old: "By Theorem~A, $r_A(x)\le e^{7.2u(x)(n_A-1)}\le e^{7.2vn}$ and $r_B(x+\sqrt x)\le
    e^{7.2u(x+\sqrt x)(n_B-1)}\le e^{7.2vn}$ (…). Hence the ratio is at most
    $(1+e^{7.2vn})(1+c_xe^{7.2vn})\le4c_xe^{14.4vn}$."
  - New: "By Theorem~A, $r_A(x)\le e^{7.2u(x)(n_A-1)}\le e^{7.2v(n_A-1)}$ and $r_B(x+\sqrt x)\le
    e^{7.2u(x+\sqrt x)(n_B-1)}\le e^{7.2v(n_B-1)}$ (…). Since $r_A(x)\ge1$ and $c_xr_B(x+\sqrt x)\ge1$, the ratio is at
    most $(1+r_A(x))(1+c_xr_B(x+\sqrt x))\le4c_xr_A(x)r_B(x+\sqrt x)\le4c_xe^{7.2v(n-2)}\le4c_xe^{7.2vn}$."
- l. 586 (Remark 6.6): all five occurrences of 14.4 become 7.2. These are $B(x)$ (twice), the exponent
  $e^{7.2(v(x)+v(e^{-\sqrt n}))n}=e^{7.2v(x)n+\eps'_n}$, and $\eps'_n$. "$B(x)=O(x^{1/6})$" in §1.4 is unchanged. The
  $e^{14.4u(n-1)}$ in the proof of Theorem D (l. 772) is the square of $e^{7.2u(n-1)}$, unrelated, and unchanged.
- Check:
  - Lemma 6.4 bounds the ratio by $(1+r_A(x))(1+c_xr_B(x+\sqrt x))$ with $c_x=2\pi(n^2+4)/\sqrt x\ge1$.
  - $r_A,r_B\ge1$ by definition, and $A,B\not\equiv0$ because the clusters are nonempty. So $(1+a)(1+b)\le4ab$ for
    $a,b\ge1$ applies.
  - Theorem A applies to $A$ and to $B_0$: their spreads are at most $\kappa(n_A-1)$ and $\kappa(n_B-1)$, so their
    parameters are at most $u(x)\le v$ and $u(x+\sqrt x)\le v$, where $v\le\frac12$. If $n_A=1$ or $n_B=1$, the
    corresponding $r$ equals 1.
  - Since $n=n_A+n_B$, the product is at most $e^{7.2v(n-2)}$, and $4c_x=8\pi(n^2+4)/\sqrt x$.
  - The near case gives $e^{7.2v(n-1)}$, which is below the new bound.
  - In Remark 6.6, the derivation of $\eps'_n=o(n)$ is the same with 7.2 in place of 14.4.

**O2 (Lemma 2.9; l. 812 new).** Applied.
- l. 352 (proof of (b)): "\cite{MV}" becomes "\cite[Theorem~2]{MV}". That theorem contains the weighted form with
  $\frac{3\pi}2$ and the unweighted form with $\pi/\gamma$, both mentioned in the sentence.
- l. 353 (proof of (c)): new first sentence "This is a form of the mean value theorem \cite[Corollary~2]{MV}." It is placed
  in the proof, so the statement of the lemma is unchanged.
- Old l. 813, new l. 812: "replaces the mean value theorem" becomes "replaces the mean value theorem
  (Lemma~\ref{lem:hilbert}(c))". The proof of Proposition 8.7 uses Lemma 2.9(c) (old l. 800, new l. 799).
- Check: the numbering agrees with audit 2's reading of [MV], and with two later papers that cite [MV]. One cites the weighted
  inequality as "Theorem 2, (1.7)", the other cites the mean value theorem as Corollary 2.

**O3 (Corollary 8.2; ll. 711, 714).** Applied.
- l. 711, case $D<16\pi L_0$: added ", since $\sqrt x\le(K\sqrt x)^{1/3}$, as $x<1<K$". Here $x<1/(16L_0^2)<1$ and
  $K=2\pi(\kappa+1)>1$, so $\sqrt x\le x^{1/6}\le(K\sqrt x)^{1/3}$.
- l. 714: "on every class of such sums with bounded slow Lipschitz ratio" becomes "on every class of sums as in
  Corollary~\ref{cor:P8} with fixed $L_0$ and $\kappa$".

**O4 (Lemma 6.4, l. 555).** Applied. "as in Lemma~\ref{lem:CC}, without the assumption $\Omega>\sigma_A$," becomes "as in
Lemma~\ref{lem:CC} (the assumption $\Omega>\sigma_A$ of Lemma~\ref{lem:CC} follows from the hypothesis on $\Omega$ below),".
The content is unchanged: $\Omega>(16.3n+4.4\sigma_A+4.6\sigma_B)/\sqrt x>\sigma_A$, and the proof's "Note $\Omega>\sigma_A$"
stays.

**O5 (Remark 8.6(b), old l. 781).** Applied. The sentence "(b) The proof also works with the larger constant
$c_4=5C_2\max\{M_0,M_0^2\}$ in place of $2C_2M_0$." is deleted, and the label "(a)" at l. 780 is removed. Nothing in the paper
refers to Remark 8.6(a) or (b), and $c_4=2C_2M_0$ in Lemma 8.5 is unchanged. The sentence of `STATUS.md` that mentioned the
hostile value in Remark 8.6 is updated.

**O6 (§11, "An open instance"; old l. 932, new l. 931). STRENGTHENING — please re-check.** Applied, with a different last
step.
- New sentence, after "…and $D\ge D_*=e^{O(s)}$.": "For $x\le\frac18$ and $D\ge e^{Cs}$ with a suitable constant $C$, the
  configuration is covered: Lemma~\ref{lem:RF}, with the nonzero terms $e^{ijDt}h_j$ as groups, gives a set $G$ with
  $|I\setminus G|\le\frac12$ on which $|h_j|\le\Gamma_m\sup_{I\setminus E}|P|$ for all $j$, and Lemma~\ref{lem:NT} on $G$
  then bounds the ratio by $m\Gamma_m(2A_N)^{s-1}=e^{O(\sqrt n)}$."
- Check:
  - Write $e^{ijDt}h_j=e^{i(jD+\mu_j)t}\tilde h_j$, where $\mu_j$ is the smallest frequency of $h_j$. Then $\tilde h_j$ has
    smallest active frequency 0 and spread $\le\kappa s$, and the group positions $jD+\mu_j$ have gaps
    $\gamma\ge D-\kappa s\ge D/2$.
  - There are $k\le m$ groups and $\Gamma_k\le\Gamma_m=e^{O(m)}$. Also $K_0\le(13.6+3.81\kappa)s$.
  - The hypothesis $\gamma\ge\max\{4\pi,16\pi K_0\Gamma_m\}$ of Lemma 7.2 needs $\gamma\ge e^{O(s)}$.
  - Its bound $|I\setminus G|\le2x+\frac{4\pi}\gamma[1+(4C_W\Gamma_m+1)(n+\kappa sm/\pi)]$ is at most
    $\frac14+\frac14$ once $\gamma\ge e^{O(s)}$, because $s\asymp m\asymp\sqrt n$.
  - So $D\ge e^{Cs}$ suffices, with $C$ depending on κ and the implied constants.
  - On $G$, $\sum_j|h_j|\le\Gamma_mm_S$. Lemma 2.2 with $J=I$, $F=G$ and $|G|\ge\frac12$ gives
    $\sup_I|h_j|\le(2A_N)^{n_j-1}\sup_G|h_j|\le(2A_N)^{s-1}\Gamma_mm_S$. Summing over at most $m$ terms gives the bound.
- Why not Theorem A for each cluster, as suggested: its hypothesis $u\le\frac12$ can fail for an $h_j$ with few terms and
  spread close to $\kappa s$ when $sx$ is large, for example $n_j=2$. Lemma 2.2 needs only $|G|\ge\frac12$, and since
  $n_j\le s=O(\sqrt n)$ it loses only $e^{O(\sqrt n)}$.
- This explains the upper limit $D\ll e^{Cs}$, and it is consistent with item (2) of §11 and with l. 184.

**O7 (l. 189; audit 2 cites l. 188).** Applied. "\ref{prop:P8}, \ref{prop:P10} and~\ref{prop:P5} are new." becomes
"\ref{prop:P8} and~\ref{prop:P10}, and the conditional Proposition~\ref{prop:P5}, are new."

**O8 (old l. 813, new l. 812).** Applied. "for every value of the common gap" becomes "for every value of the minimal gap
$\gamma$". Proposition 8.7 assumes only $\omega_{g+1}-\omega_g\ge\gamma$, and its constants do not depend on γ.

## `STATUS.md`
Updated:
- the header line with the new md5 values and line count;
- the sentence on the hostile value of $c_4$, which was mentioned in the deleted Remark 8.6(b);
- the rows for Remark 5.2 ("does not give Q directly") and for Proposition 6.5 / Remark 6.6 ($B=7.2v(x)$, at most two
  clusters);
- "## Status";
- a new dated line in "## Audits".
