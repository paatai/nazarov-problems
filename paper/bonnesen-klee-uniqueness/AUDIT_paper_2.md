# Paper audit 2: `paper/bonnesen-klee-uniqueness/`, version 1 (N109)

**Auditor:** independent paper auditor 2. I read no other auditor's report and did not open `code_audit1/`.

**Target:**

| Item | Value |
|---|---|
| Length | 15 pp. |
| Source commit | 81b01957 |
| `main.tex` md5 | 17adf893d694160856e25c51c547f1dd |
| `main.pdf` md5 | 82ab12f1e353e7ec77d5e4902540d99d |

**Method:** I read the paper first, on its own, deriving each key step before reading its proof. Only then did I compare it with:
- `targets/bonnesen-klee-uniqueness/AUDIT.md` (coordinator's verdict);
- `constructor_A.md`, `audit_hostile_A.md` and `blind_reconstruction_A.md`;
- `STATUS.md`;
- the N110 paper `paper/bonnesen-sections/main.tex`.

Scratch scripts and their text outputs are in `code_audit2/`. I made no git writes and did not edit `main.tex`.

## Verdict: **PASS**

I found no mathematical error, no overclaim and no formal defect, so there are no required fixes. All main results are proved as stated:
- Lemma 3.1;
- Theorems A, B and D;
- Corollary C;
- Proposition E.

The new (‡) items (Remark 3.2, Remark 4.8(2), the proof of Proposition 6.1 and Remark 6.2) are correct. Proposition 6.1 is correctly labelled as conditional, with correct hypotheses.

The numerical claims match the stored outputs, which I reproduced exactly. My own denser sup computation confirms the "≈10⁻⁴" in §1.4. The bibliography is correct. The formal requirements are met.

## Required fixes

None.

## Optional suggestions

Each old text below occurs exactly once in `main.tex`. I applied all three replacements together in a scratch copy (`/tmp/bku_a2_fixtest`). The copy builds cleanly at 15 pages, with the same single underfull vbox.

### O1. Remark 6.3(b), proof (p. 13)

G = g′ need not extend to ±1. For example, g(x) = (1−x)^{3/4} − (1+x)^{3/4} is odd and real-analytic on (−1,1), and g(⟨·,e⟩) is C¹ on S², yet g′ is unbounded near ±1. So "constant … on [−1,1]" should be said of g̃ − g + κx, not of G₋. The conclusion is unaffected.

Old:
```
being real-analytic on $(-1,1)$, it is constant there, hence on $[-1,1]$. If $G_-\equiv\kappa$, then $\tilde g=g-\kappa x$
```
New:
```
being real-analytic on $(-1,1)$, it is constant there. If $G_-\equiv\kappa$ on $(-1,1)$, then $\tilde g-g+\kappa x$ is constant on $(-1,1)$ and odd, so $\tilde g=g-\kappa x$ on $[-1,1]$ by continuity
```

### O2. §1.4 ("What is missing"), p. 4

Proposition 6.1(b) needs Lemma U_m for families that are smooth only into C^m. The text after the proposition notes that Lemma U (C^∞) suffices for families smooth into every C^k. The introduction could say so, matching hostile-audit point m1.

Old:
```
and, together with Lemma~U, for all smooth families (Proposition~\ref{prop:formal})
```
New:
```
and, together with Lemma~U, for all families that are smooth into $C^k(\Sp)$ for every $k$ (Proposition~\ref{prop:formal})
```

### O3. §6.3 "Reading", p. 13

In `code_A/bilinear_pair.txt`, the gradient-energy share of a at degree 7 for the L = 17 pair is 0.334, which is slightly more than a third.

Old:
```
with at most a third in any single degree
```
New:
```
with at most about a third ($0.334$) in any single degree
```

### O4. `STATUS.md` (not part of the paper)

Line 74 says "the 11 scripts". There are 10 scripts, giving 13 runs because `bilinear_checks.py` runs in four modes.

## Record of the checks

### 1. Theorem A (focus 1)

**Reduction.** I derived the polarization identity (1.1), V_φ − V_ψ = B(φ−ψ, φ+ψ), independently. I also derived the identity B(ℓ,·) = 0 for ℓ ∈ H₀ ⊕ H₁ and the equivalence with "no zero divisors of B on odd spherical polynomials modulo H₁". If a, b ∉ H₁, the top components of a and b have degree at least 3: a component in H₁ would be the top component only if a ∈ H₁, and odd functions have no components in even degrees.

**Top-degree identity and β_{k,l}.** I recomputed β_{k,l} independently, by averaging over the circles C_u for u on the null cone 𝒩 (fact (F5)), and obtained 2πkl(P_{k+l−2}(0) − P_{k−1}(0)P_{l−1}(0)).

For odd k = 2a+1 and l = 2b+1, this equals

  2πkl · (−1)^{a+b} 4^{−a−b} [C(2a+2b, a+b) − C(2a,a) C(2b,b)].

The bracket equals 4^{a+b} Cov(X^{2a}, X^{2b}), where X = cos α. It is therefore positive for a, b ≥ 1, in two ways:
- the argument of Lemma 3.1(c);
- Chebyshev's covariance inequality (Remark 3.2, ‡). The functions y^a and y^b are increasing in y = X², and X² is non-constant.

The bracket vanishes when a = 0 or b = 0, i.e. β_{1,l} = β_{k,1} = 0. The sign is (−1)^{(k+l−2)/2}. All values listed in Lemma 3.1 are correct.

**Binary forms (Proposition 3.4).**
- The map ι(Φ) = Φ∘n, with n(s,t) = (s² − t², i(s² + t²), 2st), is a correct identification. Its kernel on 𝒫_n is q𝒫_{n−2}, because n parametrizes the null cone.
- It maps ℋ_m isomorphically onto the binary forms of degree 2m, by a dimension count and injectivity on ℋ_m.
- The normalization (e) holds: ι(Z_m) = C(2m,m)(st)^m.
- The reality condition (d) holds.
- The product rule, π_{k+l}(YZ) ↦ ι(Φ_Y) ι(Φ_Z), is correct.

The non-vanishing step uses only that ℂ[s,t] is an integral domain. The paper works over ℂ, where it states that "ℂ[s,t] is a unique factorization domain, in particular an integral domain". No factorization over ℝ is used or needed.

Remark 3.6, the descending induction, is correct. In particular, β_{1,L} = 0 leaves the H₁ component free.

**Independent computation (`code_audit2/binary_form_check.py`, output in `binary_form_check.txt`).** The script checks four things:
- Proposition 3.4(e) exactly, for m ≤ 6.
- Proposition 3.4(d) exactly, for random real harmonics with m ≤ 5.
- The end-to-end identity ι(Φ_{π_{k+l}B(a,b)}) = β_{k,l} ι(Φ_{a_k}) ι(Φ_{b_l}). Here B(a,b) is computed by quadrature on C_u and fitted by a homogeneous polynomial of degree k+l. The test pairs have degree sets {3}×{3}, {3,5}×{3}, {1,3,5}×{3,5,7}, {5,7}×{1,5} and {3,7}×{3,5,9}, so H₁ components are included. The worst relative error is 7.5×10⁻¹⁴.
- Remark 3.2: E X^{2n} = C(2n,n)/4ⁿ exactly for n ≤ 12, and Cov = bracket/4^{a+b} > 0 for a, b ≤ 6. The bracket is also positive for 1 ≤ a, b ≤ 80.

### 2. Theorem B and Corollary C (focus 2)

**Both signs.** The constant c_L > 0 follows by compactness of the product of the unit spheres of 𝒪_L, together with Theorem A in its zero-divisor form. The estimate bounds ‖φ₁+φ₂‖·‖φ₁−φ₂‖, so neither sign is chosen in advance. I checked every step and constant.

**Lemmas 4.2–4.4.**
- Lemma 4.2: M_{K_f} is smooth in f on E_L, by the implicit function theorem at the non-degenerate maximizer.
- Lemma 4.3: the remainder ℰ = M − P + ½V_f is C³, has vanishing 2-jet, and is even in the odd part. Evenness follows from M_{−K} = M_K and P_{−K} = P_K.
- Lemma 4.4: the even-difference lemma. Together these give |ℰ(f₁) − ℰ(f₂)| ≲ ε‖a‖‖b‖, uniformly in u, which is the bound the argument needs.

**Corollary C.** φ₊φ₋ ≡ 0 holds near 0, and real-analytic functions on an interval form an integral domain. Continuation to all of I is also correct.

**Remark 4.8(2) (‡).** The functions φ_± are scalar squared norms, so the argument in ℝ[[s]] is valid. In finite dimension, infinite-order vanishing of ‖g₂ − g₁‖² gives infinite-order vanishing of g₂ − g₁.

### 3. Theorem D (= constructor Theorem 6.2; focus 3)

**Ingredients.** Lemma 5.1 (the equivalences derived from M = P at a direction), Lemma 5.2 and Lemma 5.3 (the latitude lemma) are correct. The theorem uses only the data on S^{d−1} ∩ E.

**K₂|E has constant width.** This follows from the mirror property at every horizontal direction.

**(a), d ≥ 4.** The exceptional set is null, the gradients satisfy ∇h′ ∈ span{v, e} almost everywhere, and the SO(E)-invariance argument (Fubini along orbits, then continuity) is correct.

**(b), d = 3.**
- The decomposition h = z + ω(x_h) holds, with ω odd, 1-homogeneous and Lipschitz. The paper writes ω for the brief's q.
- The face formula h_{F(K₂,±e)}(y) = r_±|y| + ω(y) (Schneider, Thm. 1.7.2) holds. The bound r_± ≤ c follows from F(K₂,±e)|E ⊂ K₂|E, and K₂|E = F(K₂,±e)|E + (c − r_±)(B³ ∩ E). All three planar sets have constant width.
- "Body of revolution about some line ⇔ ω linear ⇔ F(K₂,e) is a point or a disc" holds. For an axis e′ ≠ ±e, the paper uses the argument from the blind reconstruction:
  - the rotations about ℝe and ℝe′ generate a dense subgroup of SO(3);
  - so K₂ has constant width;
  - so K₂ is strictly convex;
  - so F(K₂,e) is a point, and ω is linear.
- Strict convexity of K₂ implies that ω is linear.
- The case r_+ = 0 is handled consistently: then F(K₂,e) is a point and ω is linear.

**Remark 5.4 and the Reuleaux prism.** The prism example is correct and shows that the horizontal data alone are sharp.

### 4. Proposition E, the mirror proposition (focus 4)

The proposition holds for every d ≥ 2 and uses only the values at u₀, via the mirror lemma (F6) of [CS]. The consequences are correct:
- K₂|u₀^⊥ + tu₀ ⊂ K₂;
- every face F(K₂,v) with v ⊥ u₀ meets the hyperplane;
- if K₂ is strictly convex, its shadow boundary lies in that hyperplane.

### 5. The unaudited (‡) items (focus 5)

**Remark 3.2.** Correct; see item 1.

**Remark 4.8(2).** Correct; see item 2.

**Proof of Proposition 6.1.**
- The normalization f_i ⊥ H₁ is valid.
- The P-order count uses only the injectivity of R on even continuous functions.
- The orders of the three M-brackets are correct. The second uses Lemma 4.4 on the convex symmetric set {φ odd : ‖e₂ + φ‖_{C^m} < r′}.
- Expanding B(b(s), a(s)) with the bilinear bound gives B(b_β, a_α) ≡ 0. This contradicts Theorem A in case (a) and Lemma U_m in case (b).
- The analytic case follows from the identity theorem for C^m-valued real-analytic maps.

**Hypotheses of Proposition 6.1.** They are stated correctly:
- Lemma R with exponent m (C³ Fréchet into C(S²), on a C^m-ball of radius r ≤ min(ε₀, 1/4));
- families f_i ∈ C^∞(I; C^m(S²)) with f_i(0) = 0;
- case (a): polynomial Taylor coefficients for **both** families;
- case (b): Lemma U_m for the same m.

**Remark 6.2.** Correct, and it correctly fixes the parenthetical after Lemma U′ in `constructor_A.md` §5 ("e.g. if one of the two families has polynomial Taylor coefficients"):
- If α ≠ β, the lower-order leading coefficient is twice a Taylor coefficient of (f₁)_o, hence a polynomial, so Lemma U with one polynomial factor suffices.
- If α = β, neither a_α nor b_α need be a polynomial.

### 6. Scope (focus 6)

The paper does not overclaim:
- The main results are exactly those the coordinator verified: Lemma 2.1, Theorems A, B and 6.2, Corollary C and Proposition 6.1, which appear in the paper as Lemma 3.1, Theorems A, B and D, Corollary C and Proposition E.
- Constructor Theorem D appears only as the conditional Proposition 6.1, with a (†) tag and a conditional label.
- Constructor Proposition 6.4(b) appears only as Remark 6.3(b), with the fix "real-analytic on (−1,1), i.e. … on S² ∖ {±e}". §1.4 describes this as "real-analytic away from the axis", which is the same condition. The original hypothesis and the open flat case are described accurately.
- The numerics are labelled as evidence everywhere, and §7 states that no script is used in a proof.
- The novelty claims match the coordinator's verdict.

**The credits paragraph (§1.5) agrees with the sources:**
- `audit_hostile_A.md`: S1, m1–m7, and m6 being moot.
- `blind_reconstruction_A.md`: R3 uses a different proof; R5 uses only the data on S^{d−1} ∩ e^⊥, adds the constant width of K₂|e^⊥, and gives the "iff" for any axis; R6 holds for all d ≥ 2.
- The statement that no (‡) item is used in the main proofs is true. Remarks 3.2 and 6.2 are never referenced. Remark 4.8(2) is referenced only in §6. Proposition 6.1 is referenced only in §6 and in the descriptive summaries in §1.4 and §1.5.

### 7. Bibliography (focus 7)

The nine entries shared with the audited N110 paper are character-identical there: ANRY23, ABR01, BF87, Gar06, Gar26, Kle69, NRZ13, NRZ14 and Sch14. The [CS] title matches the N110 title.

**New entries:**
- GRYZ12 (J. Differential Geom. 91 (2012), 261–279): confirmed by Crossref. The arXiv:1101.3364 abstract supports the text: two infinitely smooth bodies of revolution with the same inner section function, one origin-symmetric and one not.
- RY13 (Proc. Amer. Math. Soc. 141 (2013), 2869–2874): confirmed by Crossref. The arXiv:1201.0544 version has the right title and authors, and its Corollary 2.3 is exactly the statement cited (equal P and equal central section function, non-congruent, in ℝⁿ).
- GV94 (Adv. Math. 108, 367–399) and GSW97 (Bull. London Math. Soc. 29, 82–88): match the reference list of RY13.
- Maj32 (Nuovo Cimento 9 (1932), 43–50): confirmed by Crossref.
- Roc70: standard.

**Quotations and locators:**
- NRZ13: the §1 quotations ("In 1929 T. Bonnesen asked …", the Klee paraphrase, "Theorem 2 answers the analogue …") match the local copy `data/src/P073/NRZMBall2.tex`. The "p. 2 of the arXiv version" locator for the Bonnesen quotation is plausible but was not checked against a paginated copy.
- ANRY23 (§6 p. 19, §7 p. 22, Problem 1): matches `data/pdf/P137.txt`.
- Gar26 p. 37: matches the quotation recorded in `NOTE.md`.
- All 17 distinct [CS] locators resolve to the matching statements of the N110 paper (md5 bbd9a1f0…, built in `/tmp/audit2_n110`):
  - §2.1 and §2.2; (2.2) and (2.3);
  - Lemmas 2.1, 2.4 and 2.4(d); Lemma 4.1 (the mirror lemma); Lemma 5.1; Lemma 5.2 (the exact projection formula); Lemma 5.6; Lemmas 6.1 and 6.3;
  - Theorem 3.1, Steps 1 and 2; Theorem B (the defect formula, with C² hypotheses only); Theorem C; Proposition 9.4.
- The book locators are correct: Sch14 Thm. 1.7.1, Thm. 1.7.2 and Cor. 1.7.3; Roc70 Thm. 25.5; Gar06 Thm. 3.3.6 (Aleksandrov), Cor. 7.2.7 (Funk) and Ch. 3; ABR01 Ch. 5 (Fischer decomposition).

### 8. Scripts (focus 8)

**Rerun.** `code_audit2/rerun_all.sh` copies `code/` to `/tmp/audit2_rerun` and reruns all 13 runs single-threaded: 10 scripts, with `bilinear_checks.py` in four modes. Total time was 601 s, matching §7's "about ten minutes". The result (`code_audit2/rerun_summary.txt`):
- Every stored output is reproduced with 0 differing lines after masking timing tokens.
- `pair_L13/15/17.txt` are byte-identical.

**Numbers in §6.3 and §7.** All match the outputs:
- the table of ν_L and ν′_L;
- the last table row, which is the L²(S²) ratio ‖B(a,b)‖/(‖a‖‖b‖);
- ‖a‖, ‖b‖, ‖V_a‖ and ‖V_b‖;
- ‖T1‖ = ‖T2‖ = 5.0×10⁻²;
- 1.1×10⁻⁴ for the maximum over 300 directions;
- the hostile audit's values 7.0×10⁻⁴, 2.9×10⁻⁴ and 9.1×10⁻⁵;
- the eleven pairs and the error bound 3×10⁻¹⁴ for `check_B_bilinear`;
- ν₃ = 1.2832 and ν₅ = 0.2531;
- the singular values for a fixed factor.

**Independent sup computation (`code_audit2/pair_sup_check.py`, output in `pair_sup_check.txt`).** It uses a 24000-point Fibonacci grid on a hemisphere (B is even in u), followed by Nelder–Mead from the 15 best grid points. Sampled values are maxima over the same 300 random directions (seed 5) as the paper's code, and ratio = sup / sampled.

| L | Sampled max | Sup estimate | Ratio |
|---|---|---|---|
| 13 | 7.42×10⁻⁴ | 9.12×10⁻⁴ | 1.23 |
| 15 | 2.73×10⁻⁴ | 5.54×10⁻⁴ | 2.03 |
| 17 | 1.075×10⁻⁴ | 1.256×10⁻⁴ | 1.17 |

So the §1.4 claim sup|B(a,b)|/(‖a‖‖b‖) ≈ 10⁻⁴ for the L = 17 pair holds. §6.3 says correctly that sampled values are lower estimates of the sup.

In the same script, 200 random starts of the alternating minimization for ν₃ all converge to 1.28318, so ν₃/√(4π) = 0.3620. This supports "at least about 0.36 in degree 3".

### 9. Formalities (focus 9)

**Build.** I built the committed `main.tex` cleanly in `/tmp/bku_a2_cleanbuild` with three pdflatex passes:
- exit code 0, 15 pages;
- no undefined references and no overfull boxes;
- one underfull vbox (badness 3088).

The text of the shipped `main.pdf` (md5 82ab12f1…) is identical to this build under `pdftotext`.

**Author line.** It is exactly "Curated by Paata Ivanisvili", in both `\author` and `pdfauthor`. The PDF metadata has Author = "Curated by Paata Ivanisvili", with empty Creator and Producer.

**Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents."

**Company names and contact fields.** Searching the source and the PDF text found no company names other than this prescribed sentence, and no `\email`, `\address` or `\thanks`.

## Files in `code_audit2/`

| File | Contents |
|---|---|
| `rerun_all.sh`, `rerun_summary.txt` | Rerun of all 13 runs in `code/`, with diffs against the stored outputs |
| `binary_form_check.py`, `binary_form_check.txt` | Proposition 3.4(d) and (e), the end-to-end binary-form identity behind Theorem A, and Remark 3.2 |
| `pair_sup_check.py`, `pair_sup_check.txt` | Sup estimates for the saved pairs and restarts for ν₃. It imports `code/code_A/bilinear_checks.py` read-only, with bytecode writing disabled |

## Confirmation round (revision 1)

**Target:**

| Item | Value |
|---|---|
| Source commit | b1c1ad0b |
| `main.tex` md5 | 4131ea2519c36036bb48df451ad5ba76 (checked against the working tree and `git show b1c1ad0b:…`) |
| `main.pdf` md5 | 68760f41230fdc450ed38a993d5412a6, 15 pp. |

### Verdict: **PASS**

The five wording fixes introduce no error, and nothing else in `main.tex` changed.

### Diff check

`git diff 81b01957 b1c1ad0b -- paper/bonnesen-klee-uniqueness/main.tex` changes exactly five lines: 59, 152, 158, 478 and 514. The file still has 611 lines. Preamble, labels, statements, proofs, numbers and bibliography are untouched. A word-level comparison shows only the announced insertions and replacements.

### The five fixes

**1. Abstract (line 59).**
- The new sentence matches the body. Line 158 says that Lemma U is exactly second-order uniqueness near the ball for smooth bodies.
- Both directions of "equivalent" hold. Polarization (1.1) gives V_φ = V_ψ ⇔ B(φ−ψ, φ+ψ) = 0. Conversely, any smooth odd zero divisor gives φ = ½(a+b) and ψ = ½(b−a), and these are realized by families through Proposition 2.4, whose linear equation for the even terms is always solvable.
- "Modulo linear functions" (H₁) and "which is open" are correct.

**2. §1.4 (line 152).** "The first missing step, uniqueness at second order" correctly describes Lemma U as stated below it.

**3. §1.4 (line 158).**
- The statement agrees with Proposition 6.1(b), which assumes Lemma U_m with m the exponent of Lemma R, for families in C^∞(I; C^m(S²)).
- It also agrees with the remark after Proposition 6.1 that Lemma U suffices for families smooth into every C^k.
- The parenthetical definition of U_m is consistent with its formal statement in §6.1.
- This supersedes my optional suggestion O2.

**4. §6.1 (line 478).** "Heuristically is not elliptic" matches §6.3, where non-ellipticity is argued only heuristically ("it is not used").

**5. Remark 6.2 (line 514).** Correct:
- When α ≠ β, the lower-order leading coefficient is 2(φ₁)_{min(α,β)}, a polynomial. The other factor is a Taylor coefficient of class C^m, so Lemma U_m with one polynomial factor is what is needed.
- If f₂ is smooth into every C^k, that factor is C^∞, so Lemma U with one polynomial factor suffices.
- The surrounding sentences, including the case α = β and "Even Lemma U with one polynomial factor is open", are unchanged and consistent.

### Build

I rebuilt `git show b1c1ad0b:paper/bonnesen-klee-uniqueness/main.tex` in `/tmp/bku_a2_rev1_build` with three pdflatex passes:
- exit code 0, 15 pages;
- no undefined references and no overfull boxes;
- one underfull vbox (badness 3088), the same as version 1.

The PDF metadata has Author = "Curated by Paata Ivanisvili", with empty Creator and Producer. Under `pdftotext`, the shipped `main.pdf` is identical to this build. All five new passages render as intended.

### Formalities and remaining suggestions

The author line, `pdfauthor` and the acknowledgment are unchanged and correct.

My optional suggestions O1 (Remark 6.3(b), "hence on [−1,1]") and O3 ("at most a third") were not applied. They remain optional and do not affect the verdict.
