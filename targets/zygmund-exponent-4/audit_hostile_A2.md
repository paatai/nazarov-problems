Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (multi-scale dust, any number of scales)

Target `zygmund-exponent-4`, problem N133. Object: `constructor_A2.md`, md5 `a5aaf3db93d227896dd76785c78341c8` (Theorem 6, Corollary 7). It uses (F1)–(F3), (3.1) and Lemma 1 of `constructor_A.md` (md5 `0ab722f300847d65e66a4d826f675eec`), which are audited in `audit_hostile_A.md`. FINAL VERSION, 22 December 2026, 12:16 PT (first version 12:02 PT; since then the test results in Section 3 were added, and the proof of Theorem X was moved to `theorem_X.md`; the verdicts did not change).

Not opened before this version was final: `blind_hints_A.md`, `blind_hints_A2.md`, `blind_statements_A2.md`, `blind_reconstruction_A.md`, `code_blind_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 8 (C1)–(C4), Lemma 9 | **VALID** |
| 4.1 relations, 4.2 thin batches (count of excluded steps), 4.3 thick batches | **VALID** |
| Count of batches (3.1′), Section 5 | **VALID** |
| Theorem 6 | **VALID** |
| Corollary 7 | **VALID** |
| Proposed sheet text | **VALID WITH FIXES** (wording, Section 5) |

I found no gap. Section 4 contains an addition of mine, **Theorem X**: for small holes ($\rho_j\le c_0/A$) neither the number of scales nor the ratios $Q_j\ge2$ matter, and the term $\sum1/Q_j$ is not needed. It would answer Problem 8.4 completely. It has been checked by nobody else and must not be recorded before a second reader has confirmed it.

## 2. Line-by-line check

**Batches.** Let $T=\frac{2An}{c_2}\sum\eta_j$. Thick scales: at most $T$. Maximal thin runs: at most $T+1$. Batches that are not the last of their run: when such a batch is closed, the next scale has $\eta\le\frac{c_2}{2An}$ and does not fit, so its sum is larger than $\frac{c_2}{2An}$; at most $T$. Total $1+3T$: right. $d_B^+\le d_{j+1}=d_j/Q_j$ for all $j\in B$: right.

**(C1)** One step costs $(\frac14+\frac1{64})d_{a_1}=0.2656\,d_{a_1}$. The largest scales of the later batches are at most $d_B^+16^{-i}$, $i\ge0$. Sum $0.2834\,d_B^+\le0.31\,d_B^+$. The component to which a hole is attached was in the cluster before, so the chain stays in $K$. Right, also for batch 0.
**(C2)** All components of the cluster except its root are from later batches, so (C1) gives distance to $h$ itself. $\rho_jd_j+0.7\,d_B^+\le d_j(\rho_j+\frac{0.7}{Q_j})$. Right.
**(C3)** $0.66\,d_B^++0.1\,d_a\le(0.0413+0.1)d_a<\frac{d_a}4$. Right.
**(C4)** The three cases are complete. In the third case (C1) leads to a component from a batch $\le B$, and (C3) excludes batches $<B$. It gives a point of $V_B$, not a point of the cluster of $h$; that is all that is used.
**Lemma 9.** Right. Note that $A'_B$ may meet parts of $U_B$ that come from batches $>B$; the text claims (and uses) only that $A'_B$ does not meet components from batches $\le B$.

**4.1.** $U_B$ lies in the $0.31\,d_B^+$-neighbourhood of $Z\cup Z_B$, and $x\notin Z\cup Z_B$. Near $Z$: for $a\ge2$ my value is $0.0045\,\mu$, for $a=1$ $0.0136\,\mu$. Thin: $n|I|\sum_B\eta_j\le c_2\mu$. Thick: $2\bigl(\frac{0.31}{16A}+\frac1{128A}\bigr)A\mu=0.0544\,\mu$. All below the stated values; the sum is far below $\frac\mu2$. The bounds hold for every $t\le t_B$. Right.

**4.2, count of excluded steps.** $s\le C_1c_2t_B=0.0213\,t_B$; for holes that are not free this is the computation in the proof of (C2), not the statement. For $y\ge\frac{t_B}4$ we have $s\le y$, and $l$ runs over $u\le l\le4u$, $u=y/t_B$. For $u\ge1$: $\sum\frac1l\le\frac1{\lceil u\rceil}+\log\frac{4u}{\lceil u\rceil}\le1+\log4=2.387$. For $u<1$: $l\le3$, sum $\le\frac{11}6$. Right. The number of arcs $J_{h'}$ of scale $j'$ at distance at most $nt_B$ is at most $\frac{2nt_B+0.7d_B^+}{d_{j'}}+2\le\frac{2nt_B}{d_{j'}}+3$. The sum over the scales of the batch uses $d_{j'}\le d_a=C_1Ant_B$ and $\sum_B\eta_{j'}\le\frac{c_2}{An}$. Total $2.4\cdot\frac{386}{6000}t_B=0.155\,t_B\le\frac{t_B}4$. Right. The number of scales in the batch does not enter.
*Filling.* $nt_B\le\frac{d_a}{128}\le\frac{d_a}{10}$, so (C4) applies to all $x+lt$. The set $\{(x,t):x\in\hat H_B,\ t\in T_x\}$ is a Borel set. The choice of $a^{(t)}$ (countably many neighbourhoods) is correct. The factor $\frac4{t_B}\cdot\frac{t_B}2=2$ is right, and the final factor is $\frac{Cn^3}\mu$ without any dependence on the number of scales.

**4.3.** Jumps between two arcs: gap of the holes at most $(\frac1{128}+\frac{0.7}{16})d_j=0.0516\,d_j$, so neighbouring cells. Three arcs: the visited cells form a connected piece of a line (or of a cycle with at least 4 cells), so one of them has transitions to both neighbours, and its hole has length at least $0.896\,d_j$; contradiction. $|J|\le(\frac1{64}+\frac1{16})d_j=0.0782\,d_j$; hull at most $0.165\,d_j\le\frac{d_j}5$. No wrap-around, because the lifts of consecutive positions stay in one lift of the hull. Neighbours: at most $0.0782\,d_j+\frac{2d_j}{128}=0.0938\,d_j\le\frac{d_j}{10}$, so (C4) applies. $|l|\le25.6An+n\le27An$. Right.

**Section 5.** Thin batches cost $C\log\frac{2AR}\mu$, thick batches $C(An\eta_j+1)\log\frac{2AR}\mu$. With (3.1′) the total is $C(1+An\sum\eta_j)\log\frac{2AR}\mu$. Right. The arc left has length at least $|I|-0.62\,d_1\ge0.845\,\mu$.

**Corollary 7.** $A\le2$, $16A\le32$. Right. The example ($L\le N^2$) is right.

## 3. Own numerics (evidence only)

`code_audit_A2/batches_exact.py` (exact arithmetic, own code): (C1)–(C4), Lemma 9 (both claims), the measures "near $Z$" and "near $Z_B$" of 4.1, and the chain of 4.3 with its neighbours, for arbitrary divisions of $L\le4$ scales into batches, $Q_j\in\{17,18,20\}$, adversarial placements (holes at cell walls, chains at distance exactly $\frac{d_a}4$ and just above). 36 configurations with up to 23506 holes (2 of them with four scales, 19 with more than one batch), 223 filled holes: no assertion failed. The largest chain of attached holes was $0.279\,d_B^+$ (bound $0.31$). *Limits of this test:* $A\le1.06$ in all sets; a chain of positions that jumps between two separate arcs (4.3) did not occur, touching pairs of arcs did. The first run was stopped by hand in a slow configuration, the second after 75 seconds.

`code_audit_A2/excluded_steps.py` (exact): for one arc of length $s\le\frac{t_B}4$ the excluded set of steps in 4.2 has measure at most $1.0\,s$ in 27206 cases (bound $2.4\,s$), and it is empty for $y<\frac{t_B}4$.

`code_audit_A2/forest_adversary.py` (exact, for (D1) and (D2) of `theorem_X.md`, with the constants of the proof, $A=1$): 30 trees of attached holes that are built as large as possible, with up to 4212 descendants. Largest distance $1.003\,\varepsilon d_B^+$ (bound $1.2$), largest total length $0.078\,\beta_Bd_B^+$ (bound $1$). The other steps of `theorem_X.md` were not tested by machine, except for the numerical inequalities.

## 4. Addition by the auditor: small holes, all ratios (checked by nobody else)

**Theorem X.** *There are absolute constants $c_0\in(0,1)$ and $C$ with the following property. Let $I$, $d_1>\dots>d_L$, the holes, $E$, $\mu$, $A$, $R$, $\Lambda$ be as in Theorem 6, with $d_1\le\frac\mu4$, but with arbitrary integer ratios $Q_j\ge2$, and let $\rho_j\le\frac{c_0}A$ for all $j$. Then*
$$\log C(E,\Lambda)\le C\,\frac R\mu\Bigl(1+A\sum_{j=1}^L\rho_j\cdot\log\frac{2R}\mu\Bigr).$$

*Consequences.* (a) If $\sum\rho_j\le\frac12$ and $\max\rho_j\le\frac{c_0}2$, then $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$ for any number of scales, any integer ratios and any positions. If $\sum\rho_j\le1/\log\frac{2R}\mu$, the bound is $C\frac R\mu$, without a logarithm.
(b) *(Problem 8.4, all ratios.)* Let $K\ge1$, $L\le Kn$, $\rho_j\le\frac1{n+1}$, $Q_j\ge2$, $d_1\le\frac\mu4$, $n\mu\ge8$. Then for every placement and all $\Lambda$ with $8R(\Lambda)\le n\mu$: $\log C(E,\Lambda)\le C(1+K)A\,n\log(2n)$. (For $n\ge A/c_0$ this is Theorem X with $R=\frac{n\mu}8$. For $n<A/c_0$ the general bound $C\frac{R^2}{\mu^2}\le Cn^2\le\frac C{c_0}An$ is enough.) For independent uniform positions, $L\le n$, $n\ge63$, $d_1\le|I|/24$, $n|I|\ge48$, (P) of `audit_hostile_A.md`, Section 5, gives $A\le6$, hence $\log C(E,\Lambda)\le Cn\log n$ for all these $\Lambda$, with probability at least $1-\frac{13d_1}{(n+1)^2|I|}$, uniformly in the ratios $Q_j\ge2$. This is $o(n^2)$, as asked in Problem 8.4.

*Why the ratios do not matter.* In 4.3 the whole hull $\hat H_h$, of length about $d_B^+$, counts as unknown. The holes that are really attached to $h$ fill only a small part of it: about $\sum\rho_i$ over the finer scales, in units of $d_B^+$.

*Proof.* See `theorem_X.md` (md5 `9c8cdadfd6406e4dab5c358c9add009a`), with the points to attack in its Section 10. It uses only (F1), (F3) and Lemma 1 of the first report.

## 5. Required fixes in the sheet text (wording)

- **G1.** "for these sets the factor $\log(2K)$ in \eqref{eq:arcs} is not needed": write "is replaced by $\log\frac{2R}\mu$".
- **G2.** The sentence on Problem 8.4 omits $d_1\le\frac\mu4$, $n\mu\ge8$ and $n\ge63$ for fixed placements, and must say that the problem puts no lower bound on the ratios, so that the theorem answers it for ratios at least $\max(n,16A)$ only.
- **G3.** The probability can be stated as $1-\frac{13d_1}{(n+1)^2|I|}$ (statement (P) in `audit_hostile_A.md`, elementary; to be confirmed by a second reader). With $1-9d_1/|I|$ one does not get "high probability" for a fixed ratio $|I|/d_1$.
- In the report (not on the sheet): in 4.2 "By (C2)" should read "as in the proof of (C2)", since $h'$ need not be free.

## 6. Literature and novelty

Same search as in `audit_hostile_A.md`, Section 7. Theorem 6 and Corollary 7: *new as far as I can tell.* The credit given in the report (batches of small holes and the average over steps: periodic case on the sheet; relation step: Nazarov) is right.

## 7. Accepted wording for the sheet

The theorem environment, "Gap filling", "Idea of the proof of the theorem" and "Credit and novelty" of Section 9 of `constructor_A2.md` are accepted as they stand. The paragraph after the theorem must read:

> So if $\sum_j\rho_j\le\frac12$, $\sum_{j<L}Q_j^{-1}\le1$ and $Q_j\ge32$, then $\log C(E,\Lambda)\le C\frac R\mu\log\frac{2R}\mu$, whatever the number of scales and the positions of the holes; for these sets the factor $\log(2K)$ in \eqref{eq:arcs} is replaced by $\log\frac{2R}\mu$. Problem 8.4 of the paper quoted at the end of this section concerns holes of relative size $\frac1{n+1}$ at $L\le n\asymp R/\mu$ scales, with any ratio of the scales. The theorem answers it for large ratios: if $n\ge63$, $n\mu\ge8$, $d_1\le\frac\mu4$ and all ratios are at least $\max(n,16A)$, then $\log C(E,\Lambda)\le CAn\log(2An)$ for every placement of the holes and all $\Lambda$ with $8R(\Lambda)\le n\mu$. If the positions are independent and uniform, $n\ge96$, $n|I|\ge48$, $d_1\le|I|/24$ and all ratios are at least $n$, then $A\le6$ with probability at least $1-9d_1/|I|$, and the bound is $Cn\log n$. For bounded ratios the theorem gives nothing for this problem. Holes at irregular positions were open before.

"Still open": "in particular multi-scale dust whose consecutive scales have bounded ratios, for which a bound $\log C(E,\Lambda)=o(n^2)$ is necessary for $\beta^*<2$".

If Theorem X is confirmed by a second reader, the last two sentences on Problem 8.4 change to the statement in Section 4, Consequence (b), and "Still open" to "in particular multi-scale dust with bounded ratios of the scales and holes of relative size larger than $c/A$".
