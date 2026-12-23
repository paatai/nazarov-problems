Curated by Paata Ivanisvili

# Paper audit 1 of version 3 — paper/semi-one-sided (problem N134)

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 7.**

Audited file: `main.tex` md5 `47ea70094b498a3a327ee1ddcc85a447` (1028 lines, 24 pages; the same at the start and at the end); `main.pdf` md5 `93a8c291b0c26b80d1e2375137b560ab`. Base: version 2, md5 `5082bc3013f94738230855b9a402ee97` (commit 97a8c8df). Work: 21 December 2026, 23:24–23:41 PT. The file of the other auditor was not opened.

All new theorems, lemmas and proofs are correct and complete as printed. The seven issues are sentences around them. Two of these sentences are false (F1, F2) and one contradicts a remark of the paper (F3). No proof uses them. `code_audit1_v3/fixes.diff` contains all seven replacements; it applies with `patch -p1` and compiles in three runs without warnings (24 pages).

## 1. Issues (all MINOR)

Every old text occurs exactly once in `main.tex`.

| # | Place | Problem |
|---|---|---|
| F1 | Remark 10.2, first sentence (l. 934) | "no index is exceptional" is false with the definition of Step 3 (u_{j−1} > (3/2)u_j). Example: k_j = 2^j, F = {x : {2^i x} < 0.55}. Then u_{i−1} = 0.55, u_i = 0.325, quotient 1.69. Also "the exponent can be improved" is false for ν close to ½: ν(2ν−1) < 1/64 for ½ < ν < 0.515. The proof of the remark uses neither. |
| F2 | § 1.3, after Theorem G (l. 238) | "For sets of measure larger than ½ the exponent is better": false for ½ < \|F\| < 0.515, same reason. |
| F3 | § 9.4 (l. 865) | "It remains open for **all** other heads … together with sets F that contain neither a comb nor an arc …" contradicts Remark 10.3. For instance, if all distances k_j are odd (say k_j = 2^j+1, where Theorem G does not apply) and \|F\| ≥ ν > ½, that remark with m = 2 gives (L\*) with ϑ = 2ν−1. (Version 2 did not say "all".) |
| F4 | § 11, question (1) (l. 965) | Same point. For Problem Q only sets with \|F\| ≥ ν matter, and there Remark 10.3 also restricts the heads that have to be treated. |
| F5 | § 1.4 (l. 245) | "Theorem G uses one rotation for each head term": no rotation is used for j = n and for the exceptional indices. |
| F6 | § 1.5 (l. 252) | Credit. Directly after the quoted question Kozma and Olevskii add that the shifts also work when Q increases very fast. This should be said. |
| F7 | Remark 10.4(d) (l. 956) | § 9.4 refers to this remark for "none of our results covers" the head N−⌊(3/2)^j⌋. The remark does not say why Remark 10.3 does not apply. Reason, checked in exact arithmetic: every m with 2 ≤ m ≤ 3000 divides one of the numbers ⌊(3/2)^j⌋ (the largest first index is j = 45259). |

Replacements:

```
F1 old: If $|F|\ge\nu>\frac12$, the exponent can be improved, because $v(t)\ge2\nu-1>0$ for every $t$ and no index is exceptional. For $1\le j<n$ write
F1 new: Let $|F|\ge\nu>\frac12$. Then $v(t)\ge2\nu-1>0$ for every $t$, so every coefficient $a_j$ with $j<n$ can be estimated by one rotation. This gives a shorter proof and, unless $\nu$ is close to $\frac12$, a better exponent. For $1\le j<n$ write

F2 old: For sets of measure larger than $\frac12$ the exponent is better (Remark~\ref{rem:large}).
F2 new: For sets of measure close to $1$ the exponent is better (Remark~\ref{rem:large}).

F3 old: It remains open for all other heads spread over unboundedly many scales together with sets $F$ that contain neither a comb nor an arc of length bounded below.
F3 new: For other heads spread over unboundedly many scales it remains open, in general, for sets $F$ that contain neither a comb nor an arc of length bounded below (Remark~\ref{rem:residue} covers some of these heads when $|F|$ is bounded below by a number larger than $\frac12$).

F4 old: for one fixed $\nu<1$ (Proposition~\ref{prop:Lstar}(c)).
F4 new: for one fixed $\nu<1$ (Proposition~\ref{prop:Lstar}(c)), and then, by Remark~\ref{rem:residue}, only for heads such that every integer $m$ with $2\le m<\frac1{1-\nu}$ divides one of their distances from $N$.

F5 old: Theorem~G uses one rotation for each head term, and only
F5 new: Theorem~G uses at most one rotation for each head term, and only

F6 old: This question is a qualitative relative of Statement (L$^*$), and Theorem~G
F6 new: They add that such shifts also work when $Q$ increases very fast. Their question is a qualitative relative of Statement (L$^*$), and Theorem~G

F7 old: This head has at most two terms in each dyadic scale. For general sets
F7 new: This head has at most two terms in each dyadic scale. For large $n$ Remark~\ref{rem:residue} does not cover it either, unless $|F|$ is very close to $1$: every integer $m$ with $2\le m\le3000$ divides one of the numbers $\lfloor(3/2)^j\rfloor$. For general sets
```

Justification of F4: if 2 ≤ m < 1/(1−ν) divides no distance and |F| ≥ ν, then |F| > 1−1/m, and Remark 10.3 gives √2ρ^{1−m(1−ν)}. There are finitely many such m, so the exponent has a positive lower bound that depends only on ν.

## 2. New or changed statements: line-by-line check

| Statement | Proof complete and correct? |
|---|---|
| Theorem G(i), (ii) | **Yes.** Details below. |
| Text before Lemma 10.1 (D_{j−1} divides D_j, equivalence with proper divisors, k_n ≥ 2^{n−1}, two sufficient conditions) | **Yes** |
| Lemma 10.1 | **Yes**, including \|S\| = 0 and \|S\| = 1 |
| Remark 10.2 | Bound and proof: **yes**. Introductory sentence: F1 |
| Remark 10.3 | **Yes** |
| Remark 10.4(a)–(d) | **Yes**; F7 adds a missing reason in (d) |
| Lemma 2.2(b), Lemma 2.6 with \|F\| ≥ 1−ω\|E\| | **Yes**; their proofs give the stronger form without change |
| Proposition 8.1(c) | **Yes** |
| § 1.3 (8 log C/ϑ; sets with \|F\| ≥ ν suffice; definition of the head) | **Yes** |

**Theorem G.**
- *Step 1.* ĝ(k) = (e((k−N)t)−1)ĥ(k). Positions k = N−k_i below N−k_j have i > j, and D_j | k_i. The norm of g is at most 2, and at most 2ρ on F ∩ (F−t). Lemma 10.1 with R = 2, σ = 2ρ gives (10.2); with R = 1 it gives |a_n| ≤ √2ρ^ν.
- *Step 2.* (10.3) holds. The mean of e(±k_jt)v(t) over the D_j points is the sum of |c_m|² over m ≡ ∓k_j (mod D_j). These m are multiples of D_{j−1} and not of D_j, so each of the two sums is at most u_{j−1}−u_j. This is also right when k_j ≡ −k_j (mod D_j) and the two classes coincide.
- *Step 3.* The quotients u_{j−1}/u_j are ≥ 1 and their product is at most 1/ν, so b ≤ J_ν. For the other j the mean is at least u_j ≥ ν². From v ≤ ν and |e(k_jt)−1| ≤ 2 one gets |e(k_jt)−1| ≥ ν^{1/2} and v(t) ≥ ν²/4, hence (10.4). It also holds for j = n.
- *Step 4.* The largest remaining index belongs to the lowest remaining position, so the order i_1 > … > i_b is right, and Lemma 10.1 applies each time with R = 1. If σ_r ≥ 1 for some r (including r = 0), then σ_b ≥ 1 and the claim is trivial.
- *Step 5.* σ_b^ν = (1+√2)^{ν+…+ν^b}σ_0^{ν^{b+1}}. For σ_0 < 1 this increases with b, so b may be replaced by J_ν. Constant in (i): √2(1+√2)^{1/2}(4√2)^{1/4} = 3.389 < 4. In (ii): 4√2 < 6, exponent (ν²/4)ν^{J_ν+1}.

**Proposition 8.1(c).** a′_k = a_k/(2(1−ν)) ≥ a_k because ν ≥ ½, so |E_k| ≤ a′_k is allowed in Lemma 2.6; 2u+u_3 = 1; ω|E_k| ≤ 1−ν; the number of head terms is at most 4(1+η′)a′_k(b_k+|λ|). Both choices of the far part have smallness integral at most β_f(b_k). The exponents balance exactly for C_Q > 4(1+η′)log C/((1−ν)ϑ). The special cases 8 log C/ϑ and 16A are right.

**Remark 10.2.** ⌊q/2⌋/q ∈ [1/3, 1/2] for q ≥ 2; 2√(2/3) < 1.64; √2·3^{3/4} = 3.224 < 4; the example h = z^N O gives exactly ρ^{|F|}.

## 3. Consistency of the whole text

I read all of `main.tex` once. The difference to version 2 consists exactly of the changes listed in `REVISIONS.md`.
- No sentence calls the lacunary head open. All places where it occurs (§§ 1.3, 1.4, 1.5, 8, 9.4, 10, 11) agree with Theorem G.
- Abstract, §§ 1.3, 1.6, 8, 9.4 and 11 agree on what is proved, and all say that Problem Q stays open and that Theorem G gives no new case of it. Nothing is claimed beyond the theorems or the sheet N134. The explicit constants in Theorem G(ii) go beyond the sheet; they have a complete proof in the paper.
- No old constant (32 log C/ϑ, 64A, "|F| ≥ ½" in Lemma 2.6) is left over.
- Author line, PDF metadata and the acknowledgment sentence are as prescribed. The abstract has 1912 characters. My own build has 24 pages and no warnings, and its text equals that of `main.pdf`.

## 4. Sources and credit

- *Kozma–Olevskii* (arXiv:1202.5538, end of § 4, opened): the definition, the example {−2^n} ∪ Z⁺ with the shift 2^{−k}, and the quoted sentences are as printed, word for word. One relevant sentence is not reported (F6). Bibliographic data confirmed by Crossref. OpenAlex lists no citing paper.
- *Nakazi* (Studia Math. 78 (1984), 7–14; scan of the original opened): the paper computes the distance from 1 to the span of the frequencies {−n, …, −1, 1, 2, …} in L²(w) for every n. After multiplication by z^N this is the full-block problem of § 8, and w^{−1} is bounded here. The parenthesis is correct.
- *Novelty sentence of § 1.5:* arXiv searches on Privalov and Menshov spectra, one-sided lacunary spectra and Turán lemmas in Hardy spaces gave nothing that changes it.

## 5. Computations (evidence only; no proof depends on them)

- The three scripts in `code/` were rerun from a copy: 20/20, 28/28, 44/44, output identical to the stored files.
- `code_audit1_v3/check_audit1_v3.py` (own code, 15/15): Steps 2 and 3 in exact arithmetic on heads built from random divisor chains; *true extremal values* of the coefficients (inverse Gram matrices) against Lemma 10.1, (10.2), Remarks 10.2 and 10.3, largest quotient 0.67; the constants; the counterexamples for F1 and F2; the divisibility statement in F7.

## 6. Optional addition (needs a second check before it is used)

`code_audit1_v3/optional_addition.diff`, to be applied after `fixes.diff`; tested, 24 pages, no warnings. It adds two remarks at the end of Section 10, each with a complete proof.

1. **Remark 10.5 (a few violations of (10.1)).** Theorem G(ii) holds for *every* head if J_ν is replaced by J_ν+r, where r is the number of indices j < n with D_j | k_j. So (L\*) holds, with constants depending on r only, for all heads with at most r violations. Proof: Step 1 and (10.3) never use (10.1), Step 2 uses it only for the index in question, and the violating indices are treated as exceptional. This is a stronger form of note (c) in `targets/semi-one-sided-2/audit_hostile_A.md`, § 3. Steps 2 and 3 were tested on 400 arbitrary heads.
2. **Remark 10.6 (Privalov spectra).** If D_j = gcd(k_{j+1}, k_{j+2}, …) does not divide k_j for all large j, then {−k_j} ∪ Z⁺ is a Privalov spectrum in the sense of Kozma and Olevskii. I checked the "possible addition" at the end of the first part of `STATUS.md`: it is correct for L² functions, and the same argument gives this form for convergent series.
