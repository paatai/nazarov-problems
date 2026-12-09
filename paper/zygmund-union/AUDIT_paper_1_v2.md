# Paper audit 1, version 2: `paper/zygmund-union/` (problem N132)

**Object audited.**
- `main.tex` md5 fc11856b72f9a4a69df19e1f4bfd5206. It is identical at commit c0d0f834 and in the working tree.
- `main.pdf` md5 79f8f3a8f8037c743fdacc7d525100d9. This is the uncommitted working-tree file; it was not modified. The PDF committed at
  c0d0f834 is still the version 1 file, as that commit's message says.
- `code/` at c0d0f834.

**Compared with.** Version 1, `main.tex` at b97c4ecf (md5 5e65a45150ef6251c5442830b5aab737). Only text files were diffed
(`git diff b97c4ecf c0d0f834 -- paper/zygmund-union/main.tex`).

**Record read.**
- `targets/ROLES.md`;
- `paper/zygmund-union/STATUS.md` (the v2 item table and the writer's flagged list);
- `targets/zygmund-union/AUDIT.md` (the coordinator's verdict, second pass);
- `constructor_B.md`, `audit_hostile_B.md` (m1–m12, §5, §6), `blind_statements_B.md`, `blind_reconstruction_B.md` and `NOTE.md`;
- the version 1 paper audits.

**Numbering.**

| Record name | Paper numbering |
|---|---|
| Lemma D (R1) | Lemma 10.1 |
| Proposition C (R3) | Proposition 10.3 |
| Proposition F (R2) | Proposition 10.5 |
| Lemma B | Lemma 10.7 |
| Corollary B | Corollary 10.8 |
| Question 9.1 | `q:test` |

The compiled numbering comes from a fresh build.

## Verdict: **PASS WITH FIXES**

There is one required fix, a wording error in Section 11 that contradicts §9 and Remark 10.2(3). Everything else checked is correct, as
listed below:
- every new statement agrees with the record and is not strengthened;
- every new proof was checked line by line;
- every number printed in Section 10 was reproduced, and the certificates were re-certified by a third, independent method;
- all scripts reproduce their committed outputs byte for byte;
- the build is clean (22 pages);
- the author line and acknowledgment follow the rules.

## Required fix

**R1.** Location: Section 11 (Concluding remarks, `\label{sec:open}`), `main.tex` line 750, the sentence right after "We do not know
the answer to Question~\ref{q:test}."

Old:
```
By Lemma~\ref{lem:padding} it is not a special case: it is equivalent to (S) for all pairs with $R(\Lambda_1)\le1$ and $R(\Lambda_2)\le2$, and the smallest open case is that of two Sidon sets.
```
New:
```
By Lemma~\ref{lem:padding} it is not a simplification: it is equivalent to (S) for all pairs with $R(\Lambda_1)\le1$ and $R(\Lambda_2)\le2$, and the smallest open case is that of two Sidon sets.
```
Reason: Question 9.1 *is* a special case of (S).
- Remark 10.2(3) (l. 637) calls it "the case $(1,2)$ of (S)".
- §9 (l. 567) says "A negative answer would disprove (S) for $R=2$".
- What Lemma 10.1 shows is that restricting to displaced copies loses nothing within the case $(1,2)$. §1.5 (l. 158) says this
  correctly: "so it is not a simplification".
- The §11 sentence is the one place where the hostile audit's §5 fix ("simplest") was phrased differently, and as written it
  overstates Lemma 10.1.

## Optional suggestions (no change required)

- **O1 (§11, l. 750).** For consistency with §1.5, add the qualifier and the reference. Replace "and the smallest open case is that of
  two Sidon sets." with "and, in terms of the pair $(R(\Lambda_1),R(\Lambda_2))$, the smallest open case is that of two Sidon sets
  (Remark~\ref{rem:padding}(3))."
- **O2 (proof of Proposition 10.3(b), l. 654; also Remark 10.4(3), l. 668).** The two scripts round the eigenvector differently:
  `certificate_arb.py` uses 200-bit dyadics and `certificate_exact.py` uses 30 decimal digits. So "$q(v)$ … in two independent
  ways" refers to two different vectors $v$. Each value is within $10^{-33}$ (respectively $10^{-34}$) of the printed number, and
  either vector alone proves the claim, so nothing is wrong. Possible wording for l. 654: "We take for $v$ a rounded bottom
  eigenvector of $M_S$ and evaluate $q(v)$ rigorously; this is done in two independent ways, with two different roundings, described
  after this proof."
- **O3 (Remark 10.10, l. 746).** The rank-one example needs $|c|>m-\delta(m)$; otherwise the joint count is $0$. Replace "(take
  rank-one blocks $e_{a_d}\mapsto c\,e_{b_d}$ with distinct $a_d$)" with "(take rank-one blocks $e_{a_d}\mapsto c\,e_{b_d}$ with
  distinct $a_d$ and $|c|>m-\delta(m)$)".
- **O4 (Remark 10.10, l. 746).** $B_d=A_d+d\subset A+d$, so in fact $R(B_d)\le R(A)\le1$, and the count improves to
  $32m(1-m)K^2$. The stated $48m(1-m)K^2$, from $R(B_d)\le2$, is correct, so a change is only needed if a sharp count is wanted.
- **O5 (Proposition 10.5, Step 4, l. 696).** The phrase "because $K_1\ge1$" also uses $k_1,R\ge1$ and $m<1$. The step ends with the
  lower bound $\frac m{4K_1}\|f\|^2$; ", so $C(E,\Lambda)\le4K_1/m$" would make the link with $\Phi_F$ explicit.
- **O6 (§1.6, l. 160).** "which proved the statements from their formulations alone" is a slight simplification.
  - The second-pass reconstruction was given the statements with the earlier results of the paper as tools (Theorem 1.5,
    Lemmas 2.2(b), 2.4) and the witness $J_A,J_B$.
  - It also saw `NOTE.md` §§4–7, which contain one-line ledger statements without proofs and nothing from the second pass
    (`blind_reconstruction_B.md` l. 6–7).
  - "Without access to our proofs" is accurate.
  - Possible wording: "from their formulations (in the second pass, together with the earlier results of the paper), without access to
    our proofs".
- **O7 (§1.6).** When both version 2 paper audits are complete, the writer may add a sentence like the one for version 1. It would
  record that this version was checked by two audits, which also checked the items that are new in the paper and absent from the
  record (STATUS flagged item 1):
  - the count $\lceil D/2\rceil$ and the rotation argument in Remark 10.6;
  - Remark 10.2(3);
  - the values in Remark 10.4(2);
  - the count and the example in Remark 10.10.

  This audit also re-certified the bound of Remark 10.4(3); see §1 below. At present §1.6 correctly claims none of this.
- **O8 ("The computations", l. 657).** The directory `code` also contains the version 1 scripts `checks.py` and `smallest_case.py`,
  which the paper does not mention. `smallest_case.py` takes about 2 minutes, so "each runs in a few seconds" holds only for the
  scripts of this paragraph. Replace "The scripts are in the directory \texttt{code} accompanying this paper; each runs in a few
  seconds" with "The scripts for these computations are in the directory \texttt{code} accompanying this paper; each runs in a few
  seconds".

## 1. New statements against the record (no strengthening)

| Paper item | Record | Finding |
|---|---|---|
| Lemma 10.1(a),(b), including the Sidon variant | Lemma D (`AUDIT.md` l. 52), R1 (`blind_reconstruction_B.md` l. 79, l. 94), `blind_statements_B.md` l. 13 | Same statement. $\cq=1/\Phi_{1,2}$, $\cq'=1/\Phi_1$. Not strengthened. |
| Remark 10.2(1) | gluing for $\cZ_{R_1}\times\cZ_{R_2}$ (audit; the blind also states it) | Correct: Lemma 4.1 keeps the two bounds separately (common $L_j,D_j$). |
| Remark 10.2(2) | hostile §5 | Correct. |
| Remark 10.2(3) | new in the paper | Correct: $R(\Lambda_1)=0\Rightarrow\#\Lambda_1\le1$, adding a point adds at most 2 representations, so $R\le R(\Lambda_2)+2$ and (Naz) applies. |
| Proposition 10.3(a) | Proposition C(a), R3(a) | Same statement ($l\le9$, sharp). |
| Proposition 10.3(b) | Proposition C(b), R3(b) | The paper states $\cq(1/4)<2.1212\cdot10^{-15}$ and $C>4.714\cdot10^{14}$. These are the record's numbers; the paper never uses the rounding "$\le2.12\cdot10^{-15}$", which would be false. |
| Remark 10.4(3), $\cq(1/4)<1.3889\cdot10^{-16}$ | blind only (`AUDIT.md` l. 60, l. 74) | Clearly labelled "not among the statements verified as described in Section 1.6". **I verified it myself**: I reran both certificate scripts and used a third method (below). |
| Proposition 10.5 | Proposition F, R2 | Same hypotheses: $D_1,D_2\in\N$ (m11), $D_1\mid D_2\ge2\diam\Lambda$, $\Lambda_i\in\cZ_R$ finite. The blind's word "disjoint" is dropped, which is harmless (the blind notes it is not used). Constants $q_0$, $J_0$, $\Phi_F$ as in R2. |
| Remark 10.6 | the `constructor_B.md` example with $k\ge D/4$; m12 | Strengthened to $k\ge\lceil D/2\rceil$, new in the paper; verified below. The Fejér credit (m12) is present here and in §1.4. |
| Lemma 10.7, Corollary 10.8 | Lemma B, Corollary B | Same statements. m3 is handled: $\beta$ is defined and nondecreasing on all of $\R$. m4: $N=2R(4L+1)^\rho$ is stated, with no "singled out" or "equivalently" claims. |
| Remark 10.9 | `constructor_B.md` B5/B6 | Correct: $E_D\in\mathfrak B_{2,1}$; (N2) with $K=2/\beta(m')$ from $\eta=\beta(m')/2$; Remark 6.2 shows that the level is sharp. The limitation is stated as "we do not know". |
| Remark 10.10 | block structure, Missing Lemma A, m5 | Theorem 1.7 is cited through its proof, which works one pair at a time, as fix m5 requires; Lemma D is not used. Count and example verified below. |

Hostile minor fixes that concern the paper:
- m3, m4, m5, m10 (the paper states a radius below $10^{-34}$, and the rerun gives $1.27\cdot10^{-35}$), m11 and m12 are all
  respected.
- §5 is respected: "simplest" now appears only in the title of [Na2] (l. 776). §1.5 and Remark 10.2(3) name two Sidon sets as the
  smallest open case.
- §6 is respected: the $B_2$ note is at l. 561, and §1.3 defines "Sidon set" as $R\le1$.
- m2, m6 and m7–m9 concern material that is not in the paper. The sentence added to §9 (l. 599) only compares Table 1 with
  Proposition 10.3(b) and imports none of the B7 claims.

## 2. Writer's flagged items (STATUS flagged items 1 and 2)

- **Remark 10.4(2): the $[0,12)$ and $[0,9)$ enclosures.**
  - `certificate_arb.py` (rerun) gives the Arb enclosures $\lambda_{\min}(M_{[0,12)})\in[8.5854351593298029540\cdot10^{-16}\pm4.66\cdot10^{-36}]$
    and $\lambda_{\min}(M_{[0,9)})\in[1.1770120783819084314\cdot10^{-11}\pm3.86\cdot10^{-31}]$.
  - The inertia check (§6) gives the two-sided bounds $8.585\cdot10^{-16}<\lambda_{\min}<8.586\cdot10^{-16}$ and
    $1.1770\cdot10^{-11}<\lambda_{\min}<1.1771\cdot10^{-11}$ in two interval libraries.
  - The printed values $8.59\cdot10^{-16}$ and $1.177\cdot10^{-11}$ are correct.
  - The ratio is $1.177\cdot10^{-11}/2.1212\cdot10^{-15}=5549$, which matches "about 5500".
  - "20 integers in $[1,61]$ with $R(J_A\cup J_B)=13$" is correct, and $R([0,12))=11$.
  - "These two eigenvalues are enclosed rigorously by `certificate_arb.py`" is correct: both appear as Arb eigenvalue enclosures in
    `certificate_arb.txt`, at l. 51 and l. 73.
- **Remark 10.4(3): re-certification.**
  - Arb: $[1.3888146263431505521\cdot10^{-16}\pm2.51\cdot10^{-36}]$.
  - Exact: $1.388814626343150552074938\cdot10^{-16}$.
  - The printed $1.3888146263431505520\cdot10^{-16}$ with error below $10^{-34}$ is correct (actual error $8\cdot10^{-36}$).
  - The inertia check gives $1.38881\cdot10^{-16}<\lambda_{\min}<1.38882\cdot10^{-16}$.
  - The padded test-case pairs of both scripts verify ($L=2271$, minimum $i=18287$ for the exact script).
  - The 20-element configuration gives $q(v)=1.6939003\ldots\cdot10^{-15}$ (inertia: $(1.6939,1.6940)\cdot10^{-15}$).
- **Remark 10.6.**
  - If $F_1=\T$ and $H$ is closed with empty interior and $\mu(H)>0$, then $E=\{D_2x\in H\}$ is closed with empty interior.
  - A set $\{Dx\in F\}$ with $F\in\cA_k$ and $\mu(F)>0$ contains an open set $U$, and $U\setminus E$ is open and nonempty.
  - $E_D=\bigcup_{j=0}^{\lceil D/2\rceil-1}[j/D,(j+\frac12)/D]$ up to a null set (the point $1/2$ when $D$ is even), so it has
    $\lceil D/2\rceil$ arcs of length $1/(2D)$ separated by gaps. This was checked by hand and in exact rationals for
    $D=2,\dots,200$ (`checks_v2.py` (3)).
  - Rotation argument: a subset of $[0,\frac12]$ of positive measure invariant under $x\mapsto x+1/D'$ would meet
    $(\frac12,1)$ in positive measure when $D'\ge2$, since some iterate of the rotation moves part of it there. So $D'=1$, and then
    $F=E_D$ a.e. needs at least $\lceil D/2\rceil$ arcs.
  - "Theorem 1.6 gives no bound uniform in $D$" follows.
- **Remark 10.10.**
  - The ranges of the $X^{(d)}$ lie in the mutually orthogonal $L^2_{B_d}$, so $|X_E|^2=\sum_d|X^{(d)}|^2$.
  - $A\cup B_d\subset A\cup(A+d)$, and $K=F_{1,2}(m)$ by Theorem 1.5, with $K\ge1/m$.
  - The proof of Theorem 1.7 (a)⇒(c) applied to the pair $(A,B_d)$ with $C=K$ and $\delta=1/(4K)$ gives
    $16(R(A)+R(B_d))m(1-m)K^2\le48m(1-m)K^2$ (see O4).
  - Both directions of (a)⇔(c) work one pair at a time: Lemma 2.5, and Proposition 3.4 for (c)⇒(a). So the family version with
    $R=2$ holds.
  - Rank-one example: $\sum_d|Y_d|^2=|c|^2P$ with $P$ a projection of rank $\#I$. So each block count is $1$ and the joint count is
    $\#I$, which is unbounded (see O3).
  - Checked numerically on 20 random test-case pairs (`checks_v2.py` (5)).
- **Remark 10.2(3).** Verified; see §1.
- **Remark 10.9 wording.** Verified; see §1.
- **§1.6 Verification paragraph.** Every claim was checked against the record:
  - the description of both passes;
  - the first-pass confirmations, including that the form of Theorem 1.5 and the mechanism of the proof of Theorem 1.6 follow the
    reconstruction;
  - the version 1 audits and what they re-derived, which matches `AUDIT_paper_1.md` and `AUDIT_paper_2.md`;
  - the second-pass confirmations;
  - which proofs follow the reconstruction, which matches STATUS flagged item 2 and the blind's R1, R2 and R3(a);
  - the audit's exhaustive re-check and exact re-certification;
  - the "audit only" list, a harmless understatement for Remark 10.2(1), which the blind also states;
  - the labelling of the bound in Remark 10.4(3).

  All are correct; see O6 and O7.

## 3. Line-by-line checks of the proofs that follow the blind reconstruction

- **Lemma 10.1(a).**
  - The claim: elements of $Z$ exceed those of $S$; differences $x-y$ with $x=M4^j$ lie in $I_j=[3M4^{j-1},M4^j+M]$, namely
    $[M4^j-M,M4^j+M]$ if $y\in S$ and $[M4^j-M4^{j-1},M4^j-4M]$ if $y=M4^l$ with $l<j$.
  - The intervals $[1,2M],I_1,I_2,\dots$ are pairwise disjoint, since $2M<3M$ and $M4^j+M<3M4^j$.
  - Each $r\in I_j$ has the single representation $(M4^j,M4^j-r)$, and $N(-r)=N(r)$.
  - The construction: $i(x_j)=b_j+M4^j\ge3M$, $i(a_j)=M4^j-a_j\ge3M$; the map is injective with image $B$; $A\cap B=\emptyset$.
  - The case $S_1=\emptyset$ or $S_2=\emptyset$ and the convention $M\ge1$ are covered.
  - 1482 random instances confirm the claim and the construction (`checks_v2.py` (2)).
- **Lemma 10.1(b).**
  - $T(m)\le\Phi_{1,2}(m)$ is immediate.
  - The converse: reduce to $\mu(E')=m$; exhaust by finite $S_1\subset\Lambda_1$, $S_2\subset\Lambda_2\setminus\Lambda_1$ (with
    $R(\Lambda_2\setminus\Lambda_1)\le2$); pad by (a); use monotonicity.
- **Proposition 10.5.**
  - Facts (i)–(iv) are correct. (iv) is Cauchy–Schwarz with $\sum_{t\ne0}|\hat\chi_H(t)|^2=\mu(H)-\mu(H)^2\le\frac14$.
  - Step 1: $|s_t|\ge q|t|-q/2\ge q|t|/2$, which gives $\frac{2k_1}{\pi q}\cdot\frac{\pi}{2\sqrt3}=\frac{k_1}{\sqrt3q}$; for
    $r=0$, $|s_t|=q|t|$ gives $\frac{k_1}{2\sqrt3q}$.
  - Step 2: at most $2\lfloor d/D_1\rfloor+1\le q+1\le2q$ nonzero coefficients, and $\|u\|=\|f\|_4^2\le2(1+R)^{1/2}\|f\|^2$, which
    gives $\eps_q$.
  - Step 3: $K_1=F^{\rm arc}_{R,k_1}(m)$ by shrinking arcs and monotonicity.
  - Step 4: $\eps_q\le m/(4K_1)$ is equivalent to $q\ge\frac{128}3k_1^2(1+R)K_1^2/m^2$; then $\mu(H)\ge m/2$ and
    $\int_E|f|^2\ge\frac m{4K_1}\|f\|^2$.
  - Step 5: $\#\Lambda_\rho\le\lfloor q/2\rfloor+1\le\lceil q_0/2\rceil=J_0$ for $q\le q_0-1$, then the Turán lemma.
  - $\Phi_F=\max\{4K_1/m,1/c_{J_0}(m)\}$.
  - Numerical evidence, `checks_v2.py` (4), 60 random cases with $H$ having up to 300 arcs: the worst ratios to the Step 1 bounds are
    0.253 ($r\ne0$) and 0.363 ($r=0$), and to $\eps_q$ 0.032. No coefficient off $D_1\Z$ is nonzero.
- **Proposition 10.3(a).**
  - $\#S_1\le4$: ten distinct differences need diameter $\ge10$.
  - $\#S_2\le6$: $\binom{\#S_2}2\le8\cdot2+1=17<21$.
  - The gaps are $1,1,2,2,3$ with $s_1=0$, $s_6=9$. The 1's are not adjacent, and at most one adjacent pair is $\{1,2\}$.
  - The three-way case split (both 1's interior, one at an end, both at ends) is exhaustive. Its outcomes are exactly the four
    orderings $(1,3,1,2,2)$, its reverse $(2,2,1,3,1)$, $(1,3,2,2,1)$ and $(1,2,2,3,1)$, confirmed by enumerating all 30 orderings
    (`checks_v2.py` (1)).
  - The stated contradictions hold: $N_{S_2}(4)=3$ for $\{0,1,4,5,7,9\}$ and its mirror; $S_1=\{2,3,5,7\}$ and $\{2,4,6,7\}$ have
    $R=2$.
  - The splitting counts $2,4,7,12,19,26,27,22,14,0,0,0$ were reproduced by an independent enumeration.
  - The "if" direction: $[0,9)=\{0,1,4,6\}\cup\{2,3,5,7,8\}$, then restriction and Lemma 10.1(a).

## 4. Consistency with version 1

The text diff `b97c4ecf..c0d0f834` touches:
- the preamble (two macros);
- the abstract;
- §1.3 (new paragraph), §1.4 (credit paragraph) and §1.5 (rewritten), plus the new §1.6 and the Organization paragraph;
- §9, at l. 561 (no "simplest", $B_2$ note), l. 567 (Lemma 10.1 sentence), l. 573 (the $A_p$ restriction, Proposition 10.5) and a
  sentence added at the end of l. 599;
- the new Section 10 and Section 11.

Theorems 1.5 and 1.7, their proofs, and Table 1 are unchanged.

The abstract agrees with Lemma 10.1, Proposition 10.3 and Proposition 10.5. Its "can exceed $4.7\cdot10^{14}$" follows from
$C(J,A\cup B)>4.714\cdot10^{14}$.
§9 and §11 are consistent with Section 10 except for R1. "The simplest undecided case" has been removed everywhere.

## 5. Script reruns

Each run used `taskset -c 1 nice -n 10 timeout 600`, one BLAS/OpenMP thread, and a copy of `code/` in `/tmp`.

| Script | Time | Output vs committed `.txt` |
|---|---|---|
| `splittings.py` | 0.06 s | identical |
| `splittings_hand.py` | 0.02 s | identical |
| `certificate_exact.py` | 0.46 s | identical |
| `certificate_arb.py` | 0.70 s | identical |
| `checks.py` | 1.23 s | identical |
| `smallest_case.py` | 112.5 s | identical (29113 bytes) |

"Each runs in a few seconds" (l. 657) holds for the Section 10 scripts. `smallest_case.py` is a version 1 script that the paper does not
mention (see O8).

## 6. Independent checks (`code_audit1_v2/`)

- **`inertia_certificates.py`** writes `inertia_certificates.txt` in 0.5 s.
  - **Method.** This is a third certification method, different from both of the paper's. It uses Sylvester's law of inertia for an
    interval $LDL^{\mathsf T}$ factorization of $M_S-tI$ at rational shifts $t$. The entries use the exact values of
    $\sin(\pi r/4)$ and rigorous enclosures of $\sqrt2$ and $\pi$. It runs in mpmath.iv (90 digits) and in python-flint arb (320 bits),
    and every pivot is certified nonzero.
  - **Prop. 10.3(b):** $2.12110\cdot10^{-15}<\lambda_{\min}(M_S)<2.12111\cdot10^{-15}$. So $\cq(1/4)<2.1212\cdot10^{-15}$ and
    $C(J,A\cup B)>4.7145\cdot10^{14}$. Also $3.07\cdot10^{-12}<\lambda_2<3.08\cdot10^{-12}$.
  - **26-element configuration:** $(1.38881,1.38882)\cdot10^{-16}$.
  - **20-element configuration:** $(1.6939,1.6940)\cdot10^{-15}$.
  - **$[0,9)$:** $(1.1770,1.1771)\cdot10^{-11}$.
  - **$[0,12)$:** $(8.585,8.586)\cdot10^{-16}$.
  - **40-element padded union of `certificate_exact.py`:** $(2.12110777,2.12110778)\cdot10^{-15}$, matching the printed
    $2.1211078\cdot10^{-15}$.
  - **Re-implemented padding.** Lemma 10.1(a) was re-implemented and checked in exact integers for every witness.
- **`checks_v2.py`** writes `checks_v2.txt` in 6.3 s and covers items (1)–(5) above: the splittings and the case analysis, Lemma
  10.1(a), $E_D$, Proposition 10.5, and Remark 10.10. All checks pass.

## 7. Author line, acknowledgment, names

- The author line is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 45), with `pdfauthor={Curated by Paata
  Ivanisvili}` (l. 5).
- `pdfinfo` gives Author "Curated by Paata Ivanisvili" and empty Creator and Producer, for both the fresh build and the
  working-tree PDF.
- The acknowledgment (l. 753) is exactly the prescribed sentence and the only text under "Acknowledgments". It is the last line
  before the bibliography.
- A case-insensitive search of `main.tex` and `code/` for company, lab, product and agent names and for e-mail addresses finds no
  other occurrence. There are no affiliations.
- University names occur only inside bibliography entries ([Ko], [Na1], [Na2]), unchanged from version 1.

## 8. Fresh build

- Three `pdflatex` passes in `/tmp/audit1v2/build`, all with exit code 0.
- The log contains no warnings, undefined references, or overfull or underfull boxes.
- The PDF has 22 pages, with Title "On Nazarov's question about unions of two Zygmund spectra".
- The working-tree `main.pdf` also has 22 pages and the same metadata. PDFs were not diffed or text-processed.

## Confirmation round (version 2, revision 1)

**Verdict: PASS.**

**Object.**
- Source commit 3d86b0c2.
- `main.tex` md5 0b970c85efea48986cb32ca8106703ac, the same at the commit and in the working tree.
- `main.pdf` md5 c4e430969a983b4ad85a528102bd7c74. This is the uncommitted working-tree file; it was not modified.

**R1 is resolved.**
- `git diff c0d0f834 3d86b0c2 -- paper/zygmund-union/main.tex` changes one line: l. 750, in §11.
- The word diff is exactly "special case:" → "simplification:", which is R1 verbatim.
- The sentence now reads "By Lemma~\ref{lem:padding} it is not a simplification: it is equivalent to (S) for all pairs with
  $R(\Lambda_1)\le1$ and $R(\Lambda_2)\le2$, …". This is consistent with §1.5 (l. 158), §9 (l. 567) and Remark 10.2(3) (l. 637).

**Nothing else changed.**
- No other line of `main.tex` differs.
- `code/` is unchanged between c0d0f834 and 3d86b0c2, so the first-round reruns and certificates still apply.
- The commit's other files are the two audit reports, their scratch directories, `STATUS.md` (status line) and `REVISIONS.md`. The
  new `REVISIONS.md` section "Version 2, revision 1" describes exactly this one change.
- The author line, `pdfauthor` and the acknowledgment lie outside the diff and are unchanged.
- The optional suggestions O1–O8 were not applied; none was required.

**Fresh build.**
- Built in `/tmp/audit1v2/build_v2r1_confirm` from `git show 3d86b0c2:paper/zygmund-union/main.tex`: three `pdflatex` passes, all
  with exit code 0.
- The log has no warnings, errors, undefined references, or overfull or underfull boxes. The only case-insensitive match for
  "warning" is the banner of the `infwarerr` package.
- The PDF has 22 pages, with Title "On Nazarov's question about unions of two Zygmund spectra", Author "Curated by Paata Ivanisvili",
  and empty Creator and Producer.
- The working-tree `main.pdf` has 22 pages and the same metadata. PDFs were not diffed or text-processed.
