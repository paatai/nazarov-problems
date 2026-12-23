Curated by Paata Ivanisvili

# N005, N004: hostile audit E of Sections A and B of `catalog/recheck/forward_audit_13.md` (arbitrary coefficients a_J > 0)

Tuesday 22 December 2026, from 15:46 PT (end: last line). Object: `catalog/recheck/forward_audit_13.md`, Sections A and B, and the changes 3 and 4 (also 7, 9, 13) of `/tmp/coord/forward/13.md`; the sheet N005 in its version of 15:53. Programs, all my own: `code_audit_E/`. No `blind_*` file of this target was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| The five conditions of the published version are those of Section A | **YES**, read in the published version (Section 2) |
| A, Example 1: (2_w) can fail alone | **VALID WITH FIX** E1 (positive weights) |
| A, Example 2: (S_w) can fail alone | **VALID WITH FIX** E1; all constants recomputed |
| A, conclusion: for arbitrary coefficients each of the five conditions can fail alone | **VALID**, with the precise reading E2; stronger form in Section 4 (one bounded sequence a for all five) |
| B: for p ≠ 2 the L^p version of the Sawyer type theorem fails for arbitrary coefficients | **VALID**; simpler example in Section 6 |
| Change 3 (`our_status`) | **not acceptable as it stands** (E3); new text in Section 7 |
| Change 4 (head of the sheet; on the sheet since 15:53) | **true**; it can be sharper now, Section 7 |
| Example for (1.2) that is on the sheet now (w = 1+2^n on [n,n+2^{−n}), v = 1) | **VALID**, positive weights, no gluing needed |

**Required fixes.**
- **E1.** In the source a weight is positive almost everywhere (p. 909), and in our paper all averages have to be positive ("admissible"). The weights w of both examples vanish on a large part of [0,1). Add a small constant: for w+δ in place of w and the coefficients defined by the same formulas, nothing new appears, because w is constant where it was 0. For a fixed block only finitely many J have Δ_Jw ≠ 0 or Δ_Jv ≠ 0, and all quantities are continuous in δ → 0; at intervals I on which w = δ the left side of (S_w) is quadratic in δ and the right side is linear. The change 9 (paper) contains the same slip; the change 7 was put on the sheet with other, positive weights (checked, `sheetE.py`). Section 4 gives examples without this problem.
- **E2.** "Independent" has two readings in the published version, where a is fixed first. (i) For every a the conditions on (v,w) are independent: false, by Theorem A for a_J = 1. (ii) There are a, v, w …: true, by Section A. So "the answer is the opposite" and "our title is false for the list printed there" are too strong. The precise statement: it depends on a; not independent if 0 < inf a ≤ sup a < ∞, independent for a suitable sequence.
- **E3.** Change 3 quotes the example as "v = 1, a_I = ⟨w⟩_I^(−1/2)" without w. For w = 1 the condition (1.2) holds. New text in Section 7.

## 2. The source

Published version (J. Amer. Math. Soc. 12 (1999), 909–928; archived copy of the publisher's file), read completely; pp. 924–926 as page images, because the absolute values are lost in the text layer. Section 4 (p. 923): "fix some sequence a = {a_J} of positive numbers". Δ_Jf = ½(⟨f⟩_{J₊}−⟨f⟩_{J₋}) (p. 920). P. 924: (1) ⟨w⟩_I⟨v⟩_I ≤ 4Ca_I^{−2}; (2_w) |I|^{−1}Σ_{J⊂I}a_J²[Δ_Jw]²⟨v⟩_J|J| ≤ C⟨w⟩_I; (2_v) dual; A_J^{(w)} = Δ_Jw/⟨w⟩_J. P. 926: T̃_0f = Σa_J|A_J^{(w)}||A_J^{(v)}|⟨f⟩_Jχ_J, with the absolute values, and "a list of five conditions in terms of v, w": (1), (2_v), (2_w) and the two conditions of Section 2 for T̃_0. So the five conditions of Section A are exactly those of the source, with the factor ½ and one power of a_J in T̃_0.
*Three forms of the testing condition.* Section 2 states it with ∫_I|T̃_0(wχ_I)|²v; it also mentions the integral over ℝ (Sawyer) and the relaxed form with Σ_{J⊂I}. Section A treats the relaxed form and the full test functions; I checked all three.
arXiv version (TeX): coefficients ±1, no a_J; Δ without ½; the sum over I ⊂ J. The sheet quotes it correctly. Quotation of p. 926 in the changes 6 and 12: exact.

## 3. Section A, line by line

*Example 1.* a_J²⟨v⟩⟨w⟩ = 1, or ⟨w⟩_J = 0; Δ_Jv = 0 kills (2_v), (S_w), (S_v). For J = [0,2^{−k}), k < n: ⟨w⟩_J = |Δ_Jw| = 2^k, so a_J²|Δ_Jw|²⟨v⟩_J|J| = 1. Correct.
*Example 2.* |A^v| = 2^{1−1/L}−1 ∈ [0.414, 1). (1), (2_w): Σ_{m≤k<n}L^{−2} ≤ 1. (2_v): 1/(1−2^{−1/L}) ≤ 2L for L ≥ 2. (S_v): a_{I_k}|A^wA^v|⟨v⟩_{I_k} = (A/L)σ_k^{1/2} and 1/(1−2^{−1/(2L)}) ≤ 4L; so C = 16. J ⊋ I: (A/L)Σ_{k<m}σ_k^{−1/2}σ_m ≤ 4σ_m^{1/2}; so C = 64 in all three forms. Subintervals of I_k∖I_{k+1} and of I_n: 16. (S_w): the L terms (i−1)L ≤ k < iL give at least A2^{(i−1)/2}, the v-mass is 2^{−i}−2^{−i−1}, i ≤ L−1. Sum A²(L−1)/4. All correct.
*Gluing.* One block on each unit interval. For |J| = 2^j > 1 it is enough that a_J²v(J)w(J) ≤ 1: then (1) holds for J, the terms of (2_w) are at most a_J²⟨w⟩_J²v(J) ≤ 4^{−j}w(J), and in (S_w) the level j has the norm at most 2^{−j}w(I)^{1/2} in L²(v), also for J ⊋ I with the full test function; dually for v. Sum over j. Correct.
*(1) alone:* the pair of the sheet, v = w = k+1 on [2^{−k−1},2^{−k}), a = 1; recomputed: the constants approach 3 (= 12/4) and 1.1589 (= (96 ln 2−48)/16) in the normalization with ½. (2_v), (S_v): exchange v and w.
*Brute force* (`exE.py`; all dyadic test intervals, three forms): Example 1, n ≤ 9: (2_w) = n, the others 1, 0, 0, 0. Example 2, L = 2, 3. Direct sums for L ≤ 64 (`singleE.py`): (S_w) = 21.3, 63.4, 153.9, 337.6 for L = 8, 16, 32, 64; the others at most 1, 1, 0.17, 8.1 (relaxed) and 31.9 (full). The numbers in Section A are right.

## 4. Single examples without gluing, and one sequence for all five conditions (mine)

I_k = [0,2^{−k}), R_k = I_k∖I_{k+1}. All weights are constant on each R_k and equal to 1 off [0,1), and have the average 1 on [0,1); so Δ_J = 0 unless J is one of the I_k. Let w_1(I_k) = 1/(k+1), that is, w_1 = 2^{k+1}/((k+1)(k+2)) on R_k, and v_1(I_k) = e^{−√k}.

**Example 1′.** v = 1, w = w_1, a_J = ⟨w⟩_J^{−1/2} for all J. Then (1) holds with C = 1, and (2_v), (S_w), (S_v) with 0. The left side of (2_w) for I = [0,1) is Σ_k|A^w_{I_k}|²w(I_k) = Σ_kk²/((k+2)²(k+1)) = ∞.

**Example 2′.** v = v_1, w = w_1, a_{I_k} = 2^{−k}e^{√k/2} = ((k+1)⟨v⟩_{I_k}⟨w⟩_{I_k})^{−1/2}, and a_J = (⟨v⟩_J⟨w⟩_J)^{−1/2} for the other J. *Only (S_w) fails.*
*Proof.* (1): C = 1. Let S(m) = Σ_{k≥m}e^{−√k/2}; by comparison with the integral S(m) ≤ (4√m+9)e^{−√m/2} ≤ 13√(m+1)e^{−√m/2}. It is enough to test at I_m (for the relaxed form).
(2_w): Σ_{k≥m}(k+1)^{−1}|A^w|²w(I_k) ≤ Σ_{k≥m}(k+1)^{−2} ≤ 2w(I_m). (2_v): Σ_{k≥m}(k+1)^{−1}|A^v|²v(I_k) ≤ (m+1)^{−1}e^{−√m/2}S(m) ≤ 13v(I_m).
(S_v): a_{I_k}⟨v⟩_{I_k} = e^{−√k/2}; so ∫_{I_m}(…)²w ≤ S(m)²w(I_m) ≤ 169v(I_m). For the full test functions let I ⊂ I_l, l maximal with I ≠ I_l. The J = I_k ⊋ I add at most v(I)Σ_{k≤l}e^{√k/2}χ_{I_k}, whose norm in L²(w) is at most v(I)Σ_{k≤l}e^{√k/2}(k+1)^{−1/2} ≤ 4v(I)e^{√(l+1)/2}; its square is at most 16e·v(I), because v(I) ≤ e^{−√l}.
(S_w) fails: a_{I_k}⟨w⟩_{I_k} = e^{√k/2}/(k+1), and |A^wA^v| ≥ 0.3 for k ≥ 3. Let r = ⌊√m⌋, m ≥ 12, 2m ≤ j < 4m. On R_j the sum over m ≤ k ≤ j is at least 0.3·r·e^{√(j−r)/2}/(4m) ≥ 0.06(r/m)e^{√j/2}, and v(R_j) ≥ e^{−√j}/(8√m). Summation over j gives at least 4·10⁻⁴m^{−1/2}, while w(I_m) = 1/(m+1). ∎ (Numerically the constant at I_m is about 12√m; every inequality of this proof was also checked by program, `slackE.py`.)

**Consequence.** Let a be the sequence with a_J = 1 for J ⊂ [0,1), the translates of the sequences of the Examples 1′ and 2′ for J ⊂ [1,2) and J ⊂ [2,3), and a_J = 1 for all other J. It is bounded (sup a = 1.74). *For this one sequence, for each of the five conditions there are weights v, w that satisfy the other four but not this one:* take the pair of the sheet divided by 2 (average 1) on [0,1), or Example 1′ on [1,2), or Example 2′ on [2,3), or the last two with v and w exchanged (a is symmetric), and v = w = 1 elsewhere. By Theorem A, inf a = 0 is necessary for such a sequence. Brute force on [0,4) for the five pairs: `commonE.py`.

*Remarks.* (a) In Example 1′ v = 1 is an A_∞ weight and (1) holds, but the operators are not uniformly bounded. So for arbitrary coefficients the next sentence of the source (p. 926: "if either weight w or weight v satisfy the A_∞ condition, then only (1) is enough") is also false (for a = 1 see `audit_hostile.md`, Section 5). (b) Example 2′ shows that a proof of (T0-1) from the other four conditions, the open problem of the sheet, would have to use that the coefficients are bounded below.

## 5. Section B, line by line

p > 2, v = 1. ⟨w⟩_{R_m} = (1+2^m)y/2: consistent. |Δ_Jw| = y/2 on a phase interval, a_J|Δ_Jw| = ½y^{1/p}.
*Testing.* As v = 1, ∫|T_σg|^pdx ≤ C_p∫(Σa_J²|Δ_Jg|²χ_J)^{p/2}dx for every σ (dyadic square function); so the supremum over σ is controlled, not only the mean. J ⊂ I: C2^{−i} pointwise, and ⟨w⟩_I ≥ 2^{−i} for I = phase interval and I = R_m. J ⊋ I: |Δ_J(wχ_I)| = w(I)/|J|, triangle inequality; the masses of successive phase intervals decrease at least by the factor 4. Dual: |Δ_Jχ_I| = |I|/|J| for J ⊋ I and a_Jw(J)^{1/p′} = |J|^{1/p′}, a geometric series; this uses only a_J ≤ ⟨w⟩_J^{−1/p′}. "Tiny" is made precise by a_I = (NM)^{−1}⟨w⟩_I^{−1/p′}. Correct.
*Norm.* w(F_i∖F_{i+1}) ≤ 2^{−i}|F_i|; ‖f‖^p ≤ N+1. With e_i = 2^{i/p′}⟨fw⟩_J (phase i), a_J|Δ_J(fw)| = ½(1+2^{−M})−2^{−M}2^{−1/p′}e_{i+1} ≥ c. |F_N| ≥ 1/e. Khintchine. Correct. p < 2: duality. Correct.
*Numbers* (`lpE.py`): N = 4096: 2.476 (p = 3), 4.654 (p = 4); testing constant (J ⊂ I) 0.555, 0.728. As stated. Brute force on trees of depth ≤ 12, all dyadic test intervals, terms J ⊋ I included: bounded.

## 6. A simpler example for N004 (mine)

**Let p > 2, N ≥ 1. Let C_0 = [0,1), and let C_{n+1} consist of the first and the third quarter of every component of C_n. Put w = 1, v = 1+2^Nχ_{C_N} on [0,1), v = 2 off [0,1), and a_J = ⟨v⟩_J^{−1/p}, except for the halves J of the components of C_0, …, C_{N−1}, where a_J = N^{−1}⟨v⟩_J^{−1/p}. Then the testing conditions hold with constants that depend only on p, but sup_σ‖T_σ‖_{L^p(dx)→L^p(v)} ≥ c_pN^{1/2−1/p}.**
*Proof.* A component J of C_n has v(J) = 2^{−n}+4^{−n}. Its two halves have the same v-measure, so Δ_Jv = 0 for n < N; Δ_Jv ≠ 0 only for the halves of these components.
*Direct testing.* Δ_Jχ_I ≠ 0 only for J ⊋ I, and |Δ_Jχ_I| = |I|/|J|. So for every σ, ‖T_σχ_I‖_{L^p(v)} ≤ Σ_{J⊋I}a_J(|I|/|J|)v(J)^{1/p} ≤ |I|Σ_{J⊋I}|J|^{−1/p′} ≤ C_p|I|^{1/p}.
*Dual testing.* J ⊋ I: the norm in L^{p′}(dx) is at most v(I)Σ_{J⊋I}a_J|J|^{−1/p} ≤ v(I)Σ_{J⊋I}v(J)^{−1/p} ≤ C_pv(I)^{1/p′}, because v(K) ≥ 2v(J) if J ⊂ K, |K| = 4|J|. J ⊂ I: only the halves of components count; those of one level n contribute at most N^{−1}(Σ⟨v⟩_J|J|)^{1/p′} ≤ N^{−1}v(I)^{1/p′} to the norm of the square function in L^{p′}(dx).
*Norm.* Let f = 2^{n/p} on the second quarter of every component of C_n, 0 ≤ n < N, and f = 0 elsewhere. Then ‖f‖_p^p = Σ_{n<N}2^n·2^{−n}/4 = N/4. If J is a component of C_n, n < N, its first and third quarter have the same average of f, so |Δ_Jf| = 2^{n/p}/4 and a_J|Δ_Jf| ≥ 2^{−1/p}/4. On C_N the square function is at least √N/8, and v(C_N) ≥ 1. Khintchine's inequality gives the bound. ∎
It is a dyadic relative of the example of Lai and Treil for paraproducts (J. Funct. Anal. 274 (2018), Lebesgue measure against a Cantor measure). Brute force for N ≤ 6, p = 3, 4, 8: `lpE.py`. For p = 2 the quotient stays bounded, as it must.

*One example:* put the pair with the parameter N on [N,N+1), N = 1, 2, …, with a_J = 2^{−n}N^{−1}⟨v⟩_J^{−1/p} for the halves of the components of C_n, and a_J = 2^{−1/p} for |J| ≥ 2; all testing constants stay bounded, and the uniform norm is infinite.

## 7. Texts that I accept

**`problems.yaml`, N005, in place of change 3:** "… and the symmetric question for (T0-2). The published version of the source admits arbitrary fixed coefficients a_I > 0; there each of the five conditions can fail while the other four hold (own examples, with coefficients that are not bounded away from 0). So the answer NO holds for coefficients with 0 < inf a_I ≤ sup a_I < ∞, in particular ±1; paper final". (The changes 1 and 2 are also needed: short_title and the beginning of `our_status` have to name the coefficients ±1.)

**Sheet N005, head, last sentence of change 4:** "For arbitrary fixed coefficients $a_I>0$, as in the published version, each of the five conditions can fail while the other four hold; see the end of the section \emph{Our progress}."

**Sheet N005, paragraph "Arbitrary coefficients":** first sentence new, the example for (1.2) as it is now, and after it:

```latex
Also (T0-1) does not follow from the other four. Let $I_k=[0,2^{-k})$, $k\ge0$. Let $v$ and $w$ be constant on each $I_k\setminus I_{k+1}$ and equal to $1$ off $[0,1)$, with $\int_{I_k}v=e^{-\sqrt k}$ and $\int_{I_k}w=\frac1{k+1}$. Let $a_{I_k}=2^{-k}e^{\sqrt k/2}$, and
$a_I=(\langle v\rangle_I\langle w\rangle_I)^{-1/2}$ for the other $I$. Then (1.1) holds with $C=1$, and only the intervals $I_k$ contribute to the other conditions. (1.2) follows from $\sum_{k\ge m}(k+1)^{-2}\le\frac2{m+1}$, and (1.3), (T0-2) follow from
$\sum_{k\ge m}e^{-\sqrt k/2}\le13\sqrt{m+1}\,e^{-\sqrt m/2}$. But for $J=I_m$, $m\ge1$, the sum in (T0-1) is on $I_j\setminus I_{j+1}$ at least $c\sum_{k=m}^je^{\sqrt k/2}/(k+1)$, and this gives a constant $\ge c'\sqrt m$. For (1.3) and (T0-2) exchange $v$ and $w$; for (1.1) take $a_I=1$ and
$v=w=W$ as above. So in this setting the five conditions are independent, as the authors expected, and Theorem~A does not extend to arbitrary coefficients.
```

**Sheet N004, after "it says nothing about other sequences.":** the example of Section 6 (or change 13, which is also right):

```latex
For arbitrary sequences $a$ the sentence on p.~911 is right, so it does not contradict our theorem. Example for $p>2$: let $N\ge1$, $C_0=[0,1)$, and let $C_{n+1}$ consist of the first and the third quarter of each component of $C_n$. Let $w=1$, $v=1+2^N\chi_{C_N}$ on $[0,1)$, $v=2$ off $[0,1)$, and
$a_J=\langle v\rangle_J^{-1/p}$, except for the halves $J$ of the components of $C_0,\dots,C_{N-1}$, where $a_J=N^{-1}\langle v\rangle_J^{-1/p}$. Then the Sawyer-type testing conditions hold with constants that depend only on $p$; here one uses that $\langle v\rangle_{J_-}=\langle v\rangle_{J_+}$ for the components $J$
of $C_n$, $n<N$. Let $f=2^{n/p}$ on the second quarter of each component of $C_n$, $0\le n<N$, and $f=0$ elsewhere. Then $\|f\|_{L^p}^p=N/4$, but the square function $\bigl(\sum_Ja_J^2|\Delta_Jf|^2\chi_J\bigr)^{1/2}$ is at least $\frac14\sqrt N$ on $C_N$, and $v(C_N)\ge1$. So the uniform norm is at least
$c_pN^{1/2-1/p}$ by Khintchine's inequality. For $p<2$ use duality. (Lebesgue measure and a Cantor measure were used in this way for paraproducts by Lai and Treil~\cite{LT}.)
```

with [LT] = J. Lai, S. Treil, *Two weight L^p estimates for paraproducts in non-homogeneous settings*, J. Funct. Anal. 275 (2018), no. 1, 45–72, DOI 10.1016/j.jfa.2017.11.008. (On the sheet Δ_J is without ½; so the bound is √N/4 there and √N/8 in Section 6.)

**Paper, change 9:** use the example of the sheet, w = 1+2^n on [n,n+2^{−n}), w = 1 elsewhere, in place of w = 2^nχ; the weights have to be admissible.

*Second reading.* The examples 1′, 2′ and Section 6 are mine and have no other reader yet (a few lines each). The examples of Sections A and B with the fix E1 have two readers.
*Noticed:* at 16:01 `problem.pdf` of N005 was older than `problem.tex`.

## 8. Novelty

The question is stated as open for the published setting in the source; searches of 22 December 2026 (web, later papers of the authors on individual Haar multipliers, on t-Haar multipliers, on paraproducts) found no text on the independence of the five conditions for general coefficients. (The later paper of the authors on individual Haar multipliers also says that the coefficients of the family are arbitrary and fixed.) The examples are short; I would call the result an observation that completes the answer, new as far as I can tell. The failure of the L^p theorem is asserted by the authors without proof (p. 911), and an unpublished example of Nazarov is reported in the literature; so no novelty is claimed for the statement of Section B, only that a printed example is missing.

(First version 16:02, final version 16:04 PT.)
