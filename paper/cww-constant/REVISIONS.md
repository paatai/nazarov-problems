# Revisions — paper/cww-constant (2026-12-06)

Response to `AUDIT_paper_1.md` (A1: 2 required, 9 optional) and `AUDIT_paper_2.md` (A2: 6 required, 4 optional).
"old l." is a line of `main.tex` as audited (both audits used the same file); "new l." is a line of the revised
`main.tex` (1006 lines). Requests that appear in both audits are treated once.

## Required revisions

**1. Φ at x = 0 (A1-R1; old l. 297–298).** The remark that Φ violates (2) for small τ "when 0 ≤ x < √3" is false at
x = 0; the slip is in NVV §2.6. New l. 302–305:
"… showing that Φ violates (2) for small τ when $0<x<\sqrt3$. There this is stated for $0\le x<\sqrt3$, but at $x=0$
the coefficient of $\tau^3$ vanishes, and Φ satisfies (2) with equality for every τ: $X(0,\pm\tau)=\pm u$ with
$u=\tau/\sqrt{1-\tau^2}$, and $\Phi(-u)+\Phi(u)=\sqrt{2\pi}=2\Phi(0)$.)"

**2. How NVV reduce (N7) (A1-R2 = A2-R5; old l. 144–146).** The §4.5 inequality is used directly in Case 3 of NVV §2.7
and involves 1/(1+x²); it is not an inequality for M alone. New l. 144–149 (A1's replacement text; "1 on (−∞, 0]" added
to the description of NVV's supersolution):
"The reverse inequality is proved in [NVV, §2.7] by checking that the function equal to 1 on (−∞, 0], to 1 − 𝒜⁻¹ on
[0, 1] and to 1/(1+x²) on [1, ∞) is a supersolution. Through [NVV, §§3.2, 3.3] and the hand computation of [NVV, §5],
this check is reduced to four elementary inequalities: three for the nonlinear mean M of Section 2 [NVV, §§4.3, 4.4,
4.6], and one, used directly in Case 3 of [NVV, §2.7], that also involves 1/(1+x²) [NVV, §4.5]. Their proofs are
computer-assisted: …". The rest of the passage (new l. 149–152) is unchanged except for line breaks.

**3. p = 22 is decided (A2-R1, with A1-O3 and A1-O4; old l. 748–749 and 767–771).**
- New script `code/p22_failure.py` (python-flint arb, 200 bits; 112 lines). Part (1): at four explicit decimal points
  (y, τ) it evaluates D(y, τ) = W(m) − ½[W(a) + W(b)] of Lemma 5.2 for λ = 1 − 2⁻²², after certifying 1 < a, m, b < x_v
  and that each of a, m, b lies inside one cell of W_*, so W = W_* is explicit there and (N7) is not used; it asserts
  D < 0 and prints D for p = 21 for comparison. Part (2): it reruns the verifier on the first strip for p = 22 and checks
  that every failed box has τ ≤ τ0', where τ0' is certified for the condition of Lemma 5.5 with its right side halved.
  Output (`code/out_p22_failure.txt`, abridged):

  ```
  (y,tau) = (1.1306860061, 0.0468089860) in strip 35 = [1.129634, 1.133447]:  a = 1.0850664063  m = 1.1306860055  b = 1.1787871094
      p = 22: D = [-2.8206720e-10 +/- 1.60e-18],  upper endpoint -2.820672e-10,  certified D < 0: True;   p = 21: D = [1.0048200e-10 +/- 4.56e-18]
  (y,tau) = (1.0415914648, 0.0424947705) ...  p = 22: D = [-7.5656657e-11 +/- 2.63e-19]  (certified D < 0)
  (y,tau) = (1.1075964258, 0.0228123908) ...  p = 22: D = [-4.3184599e-11 +/- 3.80e-19]  (certified D < 0)
  (y,tau) = (1.1544115234, 0.0240350508) ...  p = 22: D = [-3.2789360e-11 +/- 3.96e-19]  (certified D < 0)
  U = W((1-2^-22) x) is NOT a supersolution (rigorous, without (N7))
  first strip [1.000000, 1.003813], p = 22: tau0 = 0.00084573 (Lemma 5.5), boxes = 39309, failed boxes = 51, depth = 61
      failed boxes: y in [1.00084867, 1.00105743], tau in [0.00084903, 0.00105799]; a-range contains 1 in 51 of them
      tau0' = 0.00119604 certified for the condition of Lemma 5.5 with its right side halved
      every failed box lies in the strip with tau <= tau0', so h > 0 and D >= 0 on it: True
  ```
  The first point is A2's; the other three are the points of A2's table (they lie in the other three strips that exhaust
  the box budget).
- Section 5.8, new l. 777–790, replaces old l. 767–771 ("… is not decided"). Heading "For p = 22, W(λ·) is not a
  supersolution." It lists the five failing strips, says that the four budget failures are genuine, gives the point
  (1.1306860061, 0.0468089860) with a, m, b ∈ (1, x_v) (so W = W_*, no (N7)) and D(y, τ) ≤ −2.82·10⁻¹⁰ (p22_failure.py;
  D = 1.0048·10⁻¹⁰ > 0 there for p = 21), the violated triple (a/λ, m/λ, b/λ) via the identity in the proof of
  Lemma 5.2, and D ≤ −3.27·10⁻¹¹ at a point of each of the other three strips. Added argument (not in the audits): for
  fixed (y, τ), a and b do not depend on λ, m increases with λ and W is non-increasing, so D does not increase with λ;
  hence W(λ·) is a supersolution for no λ ∈ [1 − 2⁻²², 1], and, with Theorem C, p = 21 is the largest exponent for which
  W((1 − 2⁻ᵖ)·) is a supersolution.
- Section 5.8, new l. 792–800, new paragraph "The failure in the first strip is an artefact of the small-τ test."
  Writing the two sides of (5) as κ0 and κ1τ_h², the proof of Lemma 5.5 gives P(σ) ≥ κ0 − κ1σ² for 0 < σ ≤ τ_h, hence
  h(τ) = ∫₀^τ yσe^{−y²/2}P(σ) dσ ≥ ½yτ²e^{−y²/2}(κ0 − ½κ1τ_h²) for 0 < τ ≤ τ_h, so Lemma 5.5 holds with the right side of
  (5) halved. For p = 22 the halved condition is certified in the first strip with τ_h = 0.001196 (vs τ0 = 0.00085 from
  (5)); all 51 failed boxes have τ ≤ 0.00106, so h > 0 and D ≥ 0 on them (Lemma 5.4). The boxes straddle the curve
  a = 1, where the two pieces of W meet. (A1-O4: the first failure is not presented as evidence of D < 0.)
- Remark 5.8, new l. 757–759 (A1-O3 wording, A2-R1 statement): "So the width is essentially the cost of the dilation,
  and the size of the dilation is in turn limited by the accuracy of W: with the same W, W((1 − 2⁻²²)·) is not a
  supersolution (Section 5.8)." This replaces "It is limited by the size of the dilation, not by W" and "the
  verification does not succeed for p = 22".
- `code/replay.sh`: new last step `run out_p22_failure.txt python3 p22_failure.py rf2f.npz` (after the p = 22 run).
  Table 6, new l. 951–952: new row "p22_failure.py rf2f.npz | 4 s | p = 22: D ≤ −2.82·10⁻¹⁰ certified at an explicit
  point; the failed boxes of the first strip lie in the region of the halved small-τ condition"; caption (new l.
  955–957): "(the time of p22_failure.py by a separate run)". Section 7, new l. 925: "the three full runs of the box
  verifier" (p22_failure.py reruns one strip, single process). `code/timings.txt`: new last line (4.0 s).
  `code/MD5SUMS.txt` regenerated.

**4. Chang–Wilson–Wolff issue (A2-R2; old l. 955).** New l. 987: "no.~1" → "no.~2". Verified: the Mathematical Reviews
record MR0800004 gives number 2 (A2 also reports the printed code 0010-2571/85/020217-30); the issue 1 in the DOI
metadata, against which A1 checked, is a digitisation artefact.

**5. "lower solution" (A2-R3; old l. 58, 168, 185, 787).** Replaced by "lower bound" (the term of Theorem A):
abstract new l. 59 "The lower bound W suggests …"; §1.5 new l. 171 "what the lower bound W_* of Theorem A suggests";
§1.6 new l. 188 "the dilation U(x) = W(λx) of the lower bound W of Theorem C"; Section 6 new l. 816 "numerical
observation about the lower bound W_* of Theorem A". Also in code comments: `upper_verify.py` l. 4 ("the certified lower
bound (W <= B) built from the certificate of lower_rigorous.py") and the docstring of `prepare_W`, `structure_survey.py`
l. 1. No occurrence remains in `main.tex` or `code/`.

**6. Grammar (A2-R4; old l. 129).** New l. 129–130: "There is no nondegenerate interval $J\subset(0,\sqrt3)$ on which
$\BB=\alpha\Phi+\beta$ for some $\alpha,\beta\in\R$. Consequently:"

**7. Internal file reference (A2-R6 = A1-O7; `code/upper_verify.py` l. 10).** "Reduction (see constructor_A.md)" →
"Reduction (Lemma 5.2 of the paper)". `code/MD5SUMS.txt` regenerated. No reference to a project file remains in `code/`.

## Optional suggestions

- **A1-O1 (old l. 354), applied.** New l. 362: "If $\bar X\le0$, then $\BB(X)=1\ge w_0$ for all $X\le\bar X$."
- **A1-O2 (old l. 368–370), applied.** New l. 376–379: "… $\mu'=\lo(1-\lambda')$ clipped at $0$. For $k=K$, $\Lambda$ is
  the ball for $\Phi(\bar X)/T_K$, $\lambda'=\lo(\Lambda)$ and $\mu'=0$; no clipping is needed there, since
  $0<\Phi(\bar X)\le T_K$." Checked against `lower_rigorous.py` (`landing`) and the 189 records with k = K
  (λ' ∈ [0.495, 1), μ' = 0).
- **A1-O3, A1-O4:** item 3.
- **A1-O5 (old l. 58 and 931), applied.** Abstract, new l. 58: "Numerical lower bounds for $c$ saturate at
  $1.2861124774$, and we believe that this is $c$ to ten digits." Question 8.1, new l. 962–963: "Numerical lower bounds
  saturate at $1.2861124774$ (Section 6), and we believe that this is $c$ to ten digits."
- **A1-O6 = A2-S4 (certify the chain bound), not applied.** It would change a stated result (Theorem A(i)) and add a new
  certificate; both audits confirm that the paper labels the chain values correctly as uncertified.
- **A1-O7:** item 7.
- **A1-O8, applied.** `upper_verify.py`, `lemma_tau0`: `bu = float(br.upper()); assert math.isfinite(bu);
  brU = arb(max(0.0, up(bu)))` (the same assertion is in `p22_failure.py`). `negtest_full.py`: optional 5th argument
  `nproc` (default 8); the command in `replay.sh` is unchanged.
- **A1-O9 / A2-S1, partly applied.** [NVV], new l. 999–1000: "translated from Algebra i Analiz 33 (2021), no. 4", as in
  Mathematical Reviews MR4471257. Not applied: the page numbers 66–106 of the Russian original (not verified), and a URL
  for [Iv] (no verifiable URL found; the entry still says "available on the author's web page").
- **A2-S2 (old l. 239), applied.** New l. 243–244: "Theorem A uses (N1)–(N5), and (N6) only to identify
  $\BB(\sqrt3)/\Phi(\sqrt3)$ with the constant $c$ in $\BB=c\Phi$ on $[\sqrt3,\infty)$; …"
- **A2-S3 (old l. 695–696), applied.** New l. 704–705: "… which also contains the smallest value of $D$ in the sample of
  Section 5.8, $5.1\cdot10^{-13}$ at $(y,\tau)\approx(1.0012,0.0012)$." The sentence of Section 5.8 (new l. 804–805)
  already names its sample (1199 × 6000 points) and is unchanged.

Source-only changes: the lines at new l. 150–152, 171–176 and 188–192 were rewrapped.

## Checks

- **Replay.** A copy of the revised `code/` was replayed in full in `/tmp` (`bash replay.sh`, exit 0, 8 processes). Every
  stored `out_*.txt` was reproduced, identical apart from run times (per-strip times in `out_upper_verify_p21.txt` and
  `out_upper_verify_p22.txt`, total time in `out_negtest_p34.txt`). That run used `p22_failure.py` before the final
  wording of two printed lines; its numbers are identical to those of the stored `out_p22_failure.txt`, which comes
  from a run of the final script in `code/`. The other stored outputs and the times in `timings.txt` are those of the
  original final replay.
- **Compilation.** `latexmk -pdf` (three pdflatex runs): 17 pages, no warnings, no undefined references, no overfull or
  underfull boxes. Changed passages checked in the `pdftotext` output. `latexmk -c` run afterwards.
- **Numbering.** Lemma 5.2 = reduction, Lemma 5.4 = Jensen, Lemma 5.5 = small τ, (5) = small-τ condition, Section 5.8 =
  controls, as cited in `p22_failure.py` and `upper_verify.py`.
- **Writing rules.** A search for company and product names in `main.tex`, `main.pdf` and `code/` finds only the
  permitted acknowledgment line (new l. 982). All files are under 1 MB.

## Checksums

```
99941d6ddfb0cfa73add56c90fd8c3d7  main.tex
2febe8b35974e5989e835bcdb68adba8  main.pdf   (17 pages)
07377a11d57ca5b3ed543c49c25a36f0  code/MD5SUMS.txt
0b49735d314c42ce1feda6abf438e5c8  code/out_p22_failure.txt
9f1b65eeeebd5c3ae0c709f7099424ca  code/timings.txt
```

`code/MD5SUMS.txt` (scripts and data; `md5sum -c` passes):

```
7bc439c2dec7b8bb7dabcb559b961bcd  chain_value.py
a6283a323bca1440812f804141a24752  check_lower.py
2dc77ce30149cb6c8e84f341b123e5f9  constants.py
6f92c7ac7fbf773d51fd667a225b8aa1  enclosure_table.py
5fd3ea0e1392cd94da8e2900f91743c4  lower_rigorous.py
f0f486d7a8421d9b35be487e9b70b358  negclaim.py
152391d1fb41c6663699bdfeeff037d9  negtest_full.py
e1bf24f74d33377f9655f6687bea130c  p22_failure.py
b4b9f6265f88913b5ac945462c6139e6  range_recheck.py
bd823e173fd8867cbb56ee3868a99166  structure.py
001b0f2ab02cf22e475b542541f1c715  structure_survey.py
56938a6f845dda45214089d45f1cad00  upper_selftest2.py
93fe770b1a2b0600d3f946cb977ecf84  upper_selftest3.py
6f258357c82fecbd8403c26d2d35b790  upper_selftest4.py
dd1ac334bd14f958dd2240edfd9eae5f  upper_selftest.py
dbf0f8f4aa9a10dacaddbb70e9f674a5  upper_verify.py
8352d70665be732ab5d75914cf5aa33f  lr_u3200.npz
d6f7827b034731367122892a8431c7b4  rf2f.npz
8609eb817a17ef5c129800404cb0016a  replay.sh
```

## Second round (after the re-reviews)
- Audit 1 re-review, remaining item (l. 789–790): "Together with Theorem C, p = 21 is the largest exponent …" now says that the failure for
  λ ∈ [1−2^{−22}, 1] does not use (N7), and that, conditionally on (N7) (needed for Theorem C), p = 21 is the largest exponent for which
  W((1−2^{−p})·) is a supersolution. Recompiled.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (2026-12-21 23:15 PT): credits only
| Location | Change |
|---|---|
| First page | version number and date |
| Abstract | "Their results and the Chang–Wilson–Wolff inequality give 1.2572 ≤ c ≤ 2.1382" → "Their results, the Chang–Wilson–Wolff inequality and a known example for sums of independent random signs give 1.2681 ≤ c ≤ 2.1382" |
| §1.2 | "We are not aware of other bounds in the literature" replaced by two paragraphs: "Constant coefficients" (𝔹 as a supremum over sums of random signs with coefficients that depend on the past; Pinelis 1994, Bobkov–Götze–Houdré 2001, Bentkus–Dzindzalieta 2015; c ≥ 1/(4Φ(√2)) = 1.26810…; the theorem for constant coefficients does not extend to 𝔹) and "What is contained in [BGH, BD15]" |
| §2.2, (N6) | "(this inequality is already in [BGH, proof of Theorem 4.2])" |
| §3, end of the first paragraph | the violation for 0 < x < √3 also follows from the computation in [BGH, proof of Theorem 4.2] |
| Table 6 | placement option only |
| Acknowledgments | sentence replaced |
| References | [BD15], [BGH], [Pin94] added |

## Note on later results (31 December 2026, 08:07 PT)

1. Section 1.3, last sentences. Old: "Open remain a closed form of $c$ and a complete description of $\BB$ on $(1,\sqrt3)$." New: "Open remains a closed form of $c$. A complete description of $\BB$ on $(1,\sqrt3)$ was found later [CWWs, Theorem 1.1] (computer-assisted; this sentence was changed on 31 December 2026)."
2. Subsection "Numerical picture and open problems", first sentence. Old: "A closed form of $c$, and a description of $\BB$ on $(1,\sqrt3)$, remain open (see the note in Section 1.3)." New: "A closed form of $c$ remains open; for a description of $\BB$ on $(1,\sqrt3)$, found later, see Section 1.3."
3. Section 8, third question, added at the end: "(Added on 31 December 2026: yes for the first and the third part; the second holds in a modified form, in which the points of the bridge are replaced by intervals [CWWs, Theorem 1.1].)"
4. References: [CWWs] added.

No theorem, proof or number changed. The new sentences were not read by the paper auditors. `main.tex` md5 `a4e818c288bf650a572439145d6399a5` (before: `b97f7b86744fec0be872114cbff38e83`), `main.pdf` md5 `c2478187fd2493fbe66233feff2d10eb` (before: `5313725b8e79d76b949e5fa8b64cc92e`).
