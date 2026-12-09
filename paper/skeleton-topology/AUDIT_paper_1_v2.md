# Paper audit 1 — version 2 — paper/skeleton-topology

- Paper: "On the topology of the skeleton of the gradient flow of the Gaussian entire function potential", `main.tex` / `main.pdf`,
  version 2 (33 pp.), commit 9ef40f45.
- md5 checked at the start: `main.tex` 322fe5a9faf5ce22c354b5c1e39ca9e2, `main.pdf` f34ca6d61c5ec27a098d192ae884146f (both match).
- Independent of paper audit 2 v2 (not read; `AUDIT_paper_2_v2.md` and `code_audit2_v2/` not opened).
- Scratch files: `code_audit1_v2/` (three small scripts and their `.txt` outputs; see §6).
- Status: COMPLETE

## Verdict: PASS WITH FIXES

Theorem 1.11 and Corollary 1.12 are correct. Nothing that version 1 proved or computed has changed.

- `code/cert_theta.py` reruns to "RESULT: CERTIFIED" in 68 s on one core, with output byte-identical to `code/cert_theta.txt`.
- The three code fixes demanded by the hostile audit are implemented as the paper describes:
  - w(s₂) and w(t₂) are bounded from the Arb enclosure;
  - P₁ is included in the distance check;
  - `box_in_disk` is exact.
- Five deliberately broken copies of the certificate all give "NOT CERTIFIED".
- An exact rational re-check of the steps that the program does in floating point agrees with the program: the (C4) distances, the (C5) marking with W and W⁺, and (C6).
- Step 4, the monotonicity argument on ℝ, is a complete proof. The independent blind reconstruction used the same argument.

There are two required fixes. Neither changes a statement or a number.

- **R1.** Lemma 8.7 assumes that the tube contains no zero of g, and Step 1 claims this follows from (C4) and (C5). It does not: (C5) only says that the zeros in W⁺ are a, ā and b, and (C4) excludes only the ten critical points from the tubes. The fact is true (my exact check finds the zeros at distance ≥ 0.69 from every piece), but the proof of Lemma 8.7 does not need it. The fix deletes the hypothesis (text only).
- **R2.** The floating-point test of (C6) intersects each piece with the vertical line through Re ã. A piece that meets the line through Re a but stops short of Re ã (the two lines are at most 10⁻¹⁰ apart) would be skipped. The 10⁻⁹ "margins" do not cover this. No such piece exists: none comes within 10⁻⁶ of the line, and the exact test passes. The fix replaces the test by an exact one (code given below and tested: CERTIFIED, and still NOT CERTIFIED when (C6) is moved to the line through s₁), and changes two sentences.

The rest passes:

- the fresh build is identical to the committed PDF up to dates and /ID;
- Figure 1(d) is fixed;
- the numbering is unchanged for all 64 labels of version 1;
- Question 12.5 and Conjecture 1.10 are stated as open, and the paper says clearly that it answers [Iva1, Question 12.4];
- the credits, the bibliography (Neumaier 1990 is correct), the author line and the writing rule pass.

## Required fixes

**R1 (Lemma 8.7 and Step 1: zeros of g in the tubes).**

*Why.* Step 1 says "by (C5) and (C4) it contains no zero of g and no critical point of U". (C4) lists only the ten critical points. (C5) gives only that every zero of g in W⁺ is one of a, ā, b. Nothing certified places a, ā, b outside P₁ ∪ ⋯ ∪ P_N. The hypothesis "no zero" is used only in the proof of Lemma 8.7, and only to make the limit-set argument applicable. Monotonicity of U along γ already keeps γ away from the zeros. Lemma 8.7 is used only in Step 1.

*Change, `main.tex` l. 994 (statement of Lemma 8.7).*
- Old: `Let $P_1,\dots,P_N$ be an admissible tube such that $P_1\cup\dots\cup P_N$ contains no zero of $g$ and no critical point of $U$.`
- New: `Let $P_1,\dots,P_N$ be an admissible tube such that $P_1\cup\dots\cup P_N$ contains no critical point of $U$.`

*Change, l. 998 (proof of Lemma 8.7).*
- Old: `If $t^*=\infty$, the limit set of $\gamma$ would be a nonempty set of critical points in the compact set $P_i$, which contains no zero (Section~\ref{sec:potential}); so $t^*<\infty$ and $\gamma(t^*)\in\partial P_i$.`
- New: `If $t^*=\infty$, then $\gamma$ stays in the compact set $P_i\cap\{U\ge U(\gamma(0))\}$, because $U$ increases along $\gamma$, and this set contains no zero of $g$; so the limit set of $\gamma$ would be a nonempty set of critical points in $P_i$ (Section~\ref{sec:potential}). Hence $t^*<\infty$ and $\gamma(t^*)\in\partial P_i$.`

*Change, l. 1014 (Step 1).*
- Old: `So the tube lies in $W^+$, and by (C5) and (C4) it contains no zero of $g$ and no critical point of $U$.`
- New: `So the tube lies in $W^+$, and by (C5) and (C4) it contains no critical point of $U$.`

*Check of the new sentence.* The set {U ≥ c} is closed, because U is continuous with values in [−∞, ∞), and U = −∞ at the zeros, so the set misses them. The ascending curve γ starts at a regular point, so U(γ(0)) is finite. Section 2 (l. 250) gives the limit-set statement for any compact subset of ℂ ∖ 𝒵_g, backward in time as well.

*Alternative (not needed).* Add the three closed disks D̄(p̃, ρ₀), p ∈ {a, ā, b}, to (C4) and to the distance loop of `cert_theta.py`. They pass: see `code_audit1_v2/aud_exact_checks.txt`, where all three are separated exactly from P₁ and all 1851 pieces, at float distances 0.81, 1.01 and 0.69.

**R2 ((C6): replace the floating-point test by an exact one).**

*Why.* In `code/cert_theta_W.py`, block `[6]` (l. 175–206), a polygon is examined only if its x-range comes within 10⁻⁹ of x₀ = Re ã. Its y-interval is then computed only on the line x = x₀, and the polygon is skipped when no edge crosses that line. So the x-margin has no effect. A piece that meets the line through Re a (|Re a − Re ã| ≤ 10⁻¹⁰) but not the line through Re ã would never be tested against the segment. The cone disks are tested in the same way.

The paper's justification ("the pieces that meet this line are at vertical distance more than 0.95 from the segment, which absorbs the difference between a and ã") covers only the pieces that meet the line through Re ã. (C6) is used in Step 7, so this is a non-rigorous step in the proof, although no piece is in fact close: `code_audit1_v2/aud_exact_checks.txt` finds no piece whose x-range ends within 10⁻⁶ of Re ã, and the exact test passes.

*Code change, `code/cert_theta_W.py`.* Replace everything from l. 176, `x0 = zer['a'].real; ytop = zer['a'].imag + 2 * KR`, through l. 205, the line `log('  vertical segment x = %.6f, ... (vertical gap to the nearest piece %.4f)' % (x0, not hit, DMIN[0]))`, by the following. Keep l. 206 (`log('  Re a = %.6f lies in (m, v) ...`), which still uses `x0`.

```python
x0 = zer['a'].real
RX0, RX1 = Fraction(x0) - Fraction(KR), Fraction(x0) + Fraction(KR)
RY0, RY1 = Fraction(0), Fraction(zer['a'].imag) + 2 * Fraction(KR)
CORNERS = [(RX0, RY0), (RX1, RY0), (RX1, RY1), (RX0, RY1)]


def disk_misses_rect(c, r):
    cx, cy = Fraction(c.real), Fraction(c.imag)
    dx = max(RX0 - cx, Fraction(0), cx - RX1); dy = max(RY0 - cy, Fraction(0), cy - RY1)
    return dx * dx + dy * dy > Fraction(r) ** 2


def poly_misses_rect(quad):
    P = [(Fraction(q.real), Fraction(q.imag)) for q in quad]
    n = len(P)
    if (max(p[0] for p in P) < RX0 or min(p[0] for p in P) > RX1 or
            max(p[1] for p in P) < RY0 or min(p[1] for p in P) > RY1):
        return True
    sg = 1 if sum(P[k][0] * P[(k + 1) % n][1] - P[(k + 1) % n][0] * P[k][1] for k in range(n)) > 0 else -1
    for k in range(n):
        (ax, ay), (bx, by) = P[k], P[(k + 1) % n]
        if all(sg * ((by - ay) * (x - ax) - (bx - ax) * (y - ay)) > 0 for (x, y) in CORNERS):
            return True
    return False


hit = False
for key in CKEYS:
    sc, ep, kap, A, P1 = CONES[key]
    cK = sc + (A / 2) * ep
    rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
    if not disk_misses_rect(cK, rK) or not all(poly_misses_rect(q) for q in [P1] + TUBES[key]):
        hit = True
for (zc, r) in [(crit['v'], TRAP['v']), (crit['m'], TRAP['m'])]:
    if not disk_misses_rect(zc, r):
        hit = True
check(not hit, 'segment from Re a to a avoids e1')
log('  rectangle [Re a~ - %g, Re a~ + %g] x [0, Im a~ + %g], which contains the segment from Re a to a: '
    'disjoint from all pieces of the e1 enclosure (exact test): %s' % (KR, KR, 2 * KR, not hit))
```

What the new code tests:
- The cone disk is the one certified in (C3) (`cert_theta.py` l. 326–328, same formulas).
- The polygons are strictly convex (exact test in (C4)), so a separating edge or a separating coordinate axis proves disjointness.
- Every comparison is in `Fraction`, which the file already imports.

Then regenerate `code/cert_theta.txt`. In my test run only the `[6]` line changed.

*Test.* `code_audit1_v2/test_fix_c6.py` applies exactly this change to a /tmp copy; the output is in `code_audit1_v2/test_fix_c6.txt`.
- The patched certificate gives "RESULT: CERTIFIED" (66 s).
- With (C6) moved to the vertical line through s₁ it gives "NOT CERTIFIED" (68 s), failing only "segment from Re a to a avoids e1".

*Text change, `main.tex` l. 959.*
- Old: `\emph{(C6)} is checked in floating point on the binary64 vertices of the pieces, with margins of $10^{-9}$, along the vertical line through $\Re\tilde a$; the pieces that meet this line are at vertical distance more than $0.95$ from the segment, which absorbs the difference between $a$ and $\tilde a$.`
- New: `\emph{(C6)} is decided exactly, in rational arithmetic on the binary64 data: every piece of $E_{s_1,v}$ and of $E_{s_1,m}$ is disjoint from the rectangle $[\Re\tilde a-\rho_0,\Re\tilde a+\rho_0]\times[0,\Im\tilde a+2\rho_0]$, which contains the segment of (C6), since $|a-\tilde a|\le\rho_0$.`

*Text change, `main.tex` l. 921 (last sentence).*
- Old: `and the inclusions of squares in disks in (C5) are decided exactly, in rational arithmetic on the binary64 data.`
- New: `the inclusions of squares in disks in (C5), and (C6) are decided exactly, in rational arithmetic on the binary64 data.`

## Optional suggestions

- **O1 (l. 918, location of W⁺ ∖ W).** "run very close to each other into $m$, and their enclosures overlap; the $4$ squares of $W^+$ that are not in $W$ lie there" invites the reading "near m". The four squares have centres 5.2266 ± 1.0547i and 5.2578 ± 0.9609i, at distance 0.40 and 0.30 from s₁ (or s̄₁) and 2.65 from m (`code_audit1_v2/aud_exact_checks.txt`). Suggest "...lie there, at distance about $0.3$ to $0.4$ from $s_1$ and $\bar s_1$." `STATUS.md` (Version 2, flag 6) says "near m" and could be corrected the same way.
- **O2 (l. 1026, Step 5).** "The edge $e_2=(m,v)$ consists of real points, so it is disjoint from the edges of Step~1." The edge f₂ of Step 1 contains the real point t₂. Suggest "consists of real points and does not contain $t_2$, by (C1), so by Step~1 it is disjoint from the edges of Step~1."
- **O3 (l. 951, reality of b).** The symmetry argument for real centres is written for critical points; (C1) also claims that b is real. Suggest adding, after "since $q<1$.": "Since $\tilde b$ is real, the same symmetry argument shows that $b$ is real."
- **O4 (l. 921, wording).**
  - "Every quantity that enters the proof is computed from the exact coefficients $c_k$ in ... Arb" sits next to the four float steps that the paper itself lists ((C1) order relations, (C4) distances, the (C5) index conversion, and (C6) before R2). "Every quantity that depends on $g$" would be exact.
  - The exit-face inclusion is decided exactly for binary64 corner points enlarged by 3ρ₀ (`cert_theta.py` l. 343–344). Saying so would make the claim checkable.
- **O5 (code robustness).** `bbox_mark` in `cert_theta_W.py` uses `assert` for "enclosure leaves the grid", which `python3 -O` would skip. A `check(...)` would make it part of the certificate; the condition holds (my exact check: no marked square meets the frame).
- **O6 (`STATUS.md`).** The Version 2 part says that the output contains no timing lines, but `cert_theta.txt` contains "time 10s" (in the (C5) line); the rerun reproduced it byte for byte, so it does no harm.

## 1. New section and changed passages

### 1.1 Statements
- **Theorem 1.11 (l. 225–227).**
  - The c_k are the binary64 numbers nearest to the 200 decimals of `code/g125_coeffs.txt`, one per line (200 lines, all with one token). Python's `float()` rounds correctly, as the statement says.
  - The localisations of a and b (10⁻⁶) follow from the Krawczyk disks of radius ρ₀ = 10⁻¹⁰ around ã = 4.465769… + 0.731926…i and b̃ = 6.273705….
  - "(S1)–(S4) hold" is Step 8; "equivalent to Θ" is the final comparison; positive probability follows from Theorem 1.5.
- **Corollary 1.12 (l. 229–231)** and its proof (l. 1047) follow from Theorem 1.11 and the last paragraph of the proof of Proposition 1.9 (l. 855). [Iva1, Question 12.4] (`paper/gef-basins/main.tex`, §12) asks whether deg(m) − M(m) almost surely equals the number of bridges at m. A bridge in [Iva1] is a saddle whose two ascending separatrices end at the same maximum, that is, a loop of K at m. So the paraphrase with "loops" is exact, and "negative answer" is correct.
- **Paragraph l. 233.**
  - "Consistent with Conjecture 1.10, which remains open" and "does not answer Question 1.3" are correct.
  - The claim that faces bounded by 2 and by 5 edges occur with positive probability is proved by the definitions: an equivalence is a homeomorphism that maps vertices to vertices, edges to edges and marked faces onto basins. So the basins of an occurrence are bounded by exactly the images of the 2, 2 and 5 edges, and edges of K contain no vertices. This is the argument already written at l. 855 for the two-edge faces. It is consistent with l. 144, which lists 1, 3, 4 and 6. No label is needed.

### 1.2 The flagged items
- **(a) Step 4 (l. 1024): monotonicity instead of the sign of w(s₂). VALID.**
  - [m, v] ⊂ [m, t₂) ⊂ closure(int T) by Step 2 and the order in (C1).
  - By Step 3, the only zeros and critical points there are a, ā, b and the ten points. Of these, only m, s₂ and v lie in [m, v]: a and ā are non-real, b > v and t₂ > v, and the other six have squares off ℝ.
  - ∇U = Ḡ is real on ℝ, so ℝ is invariant. Each of (m, s₂) and (s₂, v) is a single gradient curve converging to its endpoints, and U is strictly monotone on it. Since m and v are strict local maxima, U increases towards m and towards v.
  - So both curves terminate at s₂, and they are its two ascending separatrices.
  - The remark that this agrees with w(s₂) > 1 is right: for real h and real w, Hess U(h) = (w − 1)h. The sign is not used.
  - The blind reconstruction (`targets/skeleton-topology/blind_reconstruction_B.md`, Part E) proves the real edge by the same argument.
- **(b) Floating-point checks.**
  - The hostile audit's three fixes are implemented:
    - K1: `cert_theta.py` l. 271–277 bounds Re w(s₂) from below and Re w(t₂) from above with the Arb balls, checking `ws2_lo > 1` and `wt2_hi < -1`.
    - K2: l. 431 loops over `[P1] + pieces`.
    - K3: `box_in_disk` in `cert_theta_W.py` is exact, in `Fraction`.
  - The code differs from `targets/skeleton-topology/code_B/` only by these three changes and docstrings.
  - The remaining float steps:
    - **(C1) order relations:** comparisons of binary64 centres whose gaps are ≥ 0.29, against ρ₀ = 10⁻¹⁰. Harmless.
    - **(C4) distances:** float `seg_dist` with threshold 10⁻⁶ and an exact inside test of the centre; the minimum is 0.0128. Rounding is about 10⁻¹⁵, so this is rigorous in substance. My exact separating-axis re-check confirms it for all 18,510 pairs of (piece, Krawczyk square).
    - **(C5) index conversion:** conservative. My exact re-marking with the paper's definition (every piece, disks included, enlarged by exactly 10⁻⁹) gives the same 4168 marked squares as the program. It also gives the same W (41,024 squares) and the same W⁺ (41,028).
    - The program pads the bounding boxes of polygons but not of disks. This makes no difference here, and the argument needs only a superset.
    - **(C6):** not covered by the margins as written; required fix R2.
- **(c) Reruns.** `cert_theta.py`, which runs `cert_theta_W.py`, gives "RESULT: CERTIFIED". Its output is byte-identical to `code/cert_theta.txt` (md5 135a5eca…), including the line "time 10s". It ran in 67.6 s wall time on one core, which matches "about 70 seconds".
- **(d) Perturbations (`code_audit1_v2/negative_controls.txt`).** Every control gives "RESULT: NOT CERTIFIED":
  - N1, initial guess for s₂ moved to v: fails "s2 is saddle", the K1 type check, the order and the exclusion.
  - N2, saddle uniqueness disks shrunk to radius 10⁻⁶: the exact `box_in_disk` rejects, so the exclusion fails.
  - N3, P₁ extended back over the saddle: the entrance and tube checks fail, and the K2 distance check prints "no critical point in P1 and pieces: False" for all five tubes.
  - N4, centre of a shifted by 3·10⁻¹⁰: the Krawczyk test for the zero a fails.
  - N5, (C6) tested on the line through s₁: (C6) fails.
- **(e) 2- and 5-edge faces:** proved; see §1.1.
- **(f) Neumaier.** The book's copyright page reads "© Cambridge University Press 1990 … First published 1990", and the author lists it as "Cambridge 1990". The 25 January 1991 date on the publisher's page is a later print date. `[Neu90]` with 1990 is correct.
- **(g) [Iva1, Question 12.4].** [Iva1] still lists it as open. The paper says explicitly that it answers it: Corollary 1.12 ("In particular, [Iva1, Question 12.4] has a negative answer"), the credit in §1.6 (l. 238), the abstract, §9 and §10(2). Proposition 1.9 is still stated conditionally, which remains a true statement.

### 1.3 Line-by-line notes on §8.2–§8.5 and the remarks
- **§8.2 (l. 861).**
  - Hess U(h) = conj(wh) − h, with eigenvectors e₊ = e^{−i arg w/2} and ie₊ for |w| − 1 and −|w| − 1: checked.
  - The symmetry statements follow from the real coefficients.
  - Table 1 (l. 865) agrees with `cert_theta.txt` (centres to 12 digits, |w|, types).
- **Tubes, enclosures, W, W⁺ (l. 870–900).** Checked against the code:
  - the gates Σ_i, the walls and the outward flow at Σ_i;
  - pieces = disk D_{s,p}, P₁, …, P_N and D_p;
  - marking with bounding boxes enlarged by 10⁻⁹;
  - flood fill from the frame of the box ℛ = [1.5, 9.5] × [−3.5, 3.5], with 512 × 448 squares of side 1/64;
  - W⁺ = W ∪ the squares meeting E_{s₁}.
- **Proposition 8.3 (C1)–(C6) (l. 902–915).** Every number agrees with `cert_theta.txt`:
  - ρ₀ = 10⁻¹⁰, w(s₂) ≥ 2.0507, w(t₂) ≤ −4.3177;
  - trap radius 0.08, ε = 0.062, κ, A, μ;
  - N − 1 = 151, 529, 254, 656, 256;
  - 8480 disks; 41,024 squares, 4168 of them marked; W⁺ ∖ W = 4 squares;
  - 20,604 evaluations; uniqueness radii 0.04 and 0.02, with |w| > 1.11.
- **§8.3.**
  - The Krawczyk test for (Re G, Im G), with Jacobian [[Re w − 1, −Im w], [Im w, Re w + 1]] enclosed on the disk of radius √2ρ₀(1 + 10⁻⁹) ⊇ Q_p, and the contraction test for zeros, are correct ([Kra69, Moo77, Neu90]).
  - Sides of polygons: the disk with radius ½|Q − P|(1 + 10⁻⁹) + 10⁻¹³ covers [P, Q] despite the rounded midpoint. The test is Re(G(c)n) − r_G|n| > 0, with at most 14 bisections.
  - Exclusion: (i) and (ii) are correct. The injectivity of G on the uniqueness disks follows from convexity of the w-enclosure, since G(z₂) − G(z₁) = w₀(z₂ − z₁) − conj(z₂ − z₁), which is ≠ 0 when |w₀| ≠ 1.
- **Lemma 8.4 (φ-form).** φ(h) = e^{−λh}g(c + h) with λ = L(c), so φ₁ = 0 and 2φ₂/φ₀ = w(c). The Cauchy tails use M = e^{|λ|R}P(|c| + R), and the bounds for G − G(c) and w − w(c) follow. Checked. The Taylor (PlainBox) variant and the zero and critical-point exclusion criteria near zeros are correct.
- **Lemma 8.5 (trap disk).** |w| < 1 on D together with (1 + q)|p − p̃| < (1 − q)r makes ∇U point inward on ∂D, and the limit set is {p}. Correct. Step 1 checks 2√2ρ₀ < (1 − q_p)·0.08.
- **Lemma 8.6 (cone).** Conditions (8.2): ε(1 + κ²) < 2κμ and ε(1 + κ²)^{1/2} < μ − 1. These give strict inflow on the side rays and growth of α. The L1 eigenvector argument identifies the separatrix inside the cone. Checked, with the margins of l. 918 (2κμ ≈ 0.129 and μ − 1 ≈ 0.287 for s₁).
- **Lemma 8.7 (tube).** Correct apart from the zero hypothesis (R1). Inflow at entrances and walls, including the vertices, follows from strict inflow and convexity.
- **Lemma 8.8 (symmetric Jordan curve).** Int C ∩ ℝ is the open interval between the two real points of C. Correct. It is used in Step 2 with T ∩ ℝ = {m, t₂} and Z ∩ ℝ = {m, v}.
- **Steps 1–8 (l. 1014–1045).**
  - Step 1 is correct after R1. The ten separatrices avoid ℝ because their limit points are off ℝ.
  - Steps 2, 3 and 4 are correct; Step 3 is the flood-fill argument.
  - Step 5 is correct (see O2).
  - Step 6: Euler's formula (P4) gives 1 + 1 − 4 + 6 = 4 faces, with Ω₊, Ω₋, Ω₀ identified.
  - Step 7 is correct after R2: (Re a, a] lies in Ω₊, by symmetry ā ∈ Ω₋, b ∈ Ω₀, and invariance with the limit-set argument identifies the faces with the basins.
  - Step 8 gives (S1)–(S4).
  - The final comparison with Θ by rotation systems ([MT01, §3.2]) is correct. At m the cyclic order is e₂, e₁, f₁, f₃, e₃, and at v it is e₁, e₂, e₃. This matches Figure 1(d) with ū in the role of w.
- **Remark 8.9.** It matches the two reports, including [2.5, 8.5] × [−2.4, 2.4], 15,917 segment inequalities, winding numbers, mpmath, and Re(Gn)/|n| ≥ 9.2·10⁻⁵. It says the checks are not needed for the proof. Fine.
- **Remark 8.10, §9 (l. 1070), §10(2).** They are consistent with the numerics files: 509 + 2509 = 3018 degree-3 maxima and 0 thetas.

## 2. Consistency with version 1
- I rebuilt version 1 (`git show 9ef40f45^:…/main.tex`, md5 d61296e3…, 25 pp.) in /tmp and compared the `\newlabel` entries.
  - All 64 labels of version 1 have the same numbers in version 2.
  - The 17 new labels are Theorem 1.11, Corollary 1.12, §§8.1–8.5, Table 1, Proposition 8.3, Lemmas 8.4–8.8, eq. (8.2) and Remarks 8.9 and 8.10.
  - So every cross-reference into version 1 material is unchanged.
  - The log of version 2 has no undefined references or citations, and `pdftotext | grep -c '??'` gives 0.
- I read the `main.tex` diff from version 1 to version 2 in full (353 lines). All numbers of version 1 are unchanged (12,938 maxima, 3018 vertices, 4.7, the certificates of §6).
  - The passages of version 1 that the new theorem made false were all rewritten: "We do not know whether Θ occurs…" in §1.5, "consistent with an affirmative answer to [Iva1, Question 12.4]" in §9, and §10(2).
- Abstract and introduction:
  - Question 12.5 "remains open" (abstract; l. 79; §10, l. 1074).
  - Conjecture 1.10 "remains open" (l. 233).
  - The abstract's last two sentences describe Theorem 1.11 and Corollary 1.12 accurately.
- **Figure 1(d)** (rendered to PNG at 120 and 400 dpi from the fresh build, p. 4) is correct:
  - the vertices m, v, u, w are dots;
  - three edges join m to v inside the triangle m, u, w;
  - all three bounded faces are shaded;
  - the cyclic orders at m and at v match the certified configuration.

## 3. Credits and novelty
- Web searches (Question 12.5 and the skeleton; certified separatrix computations) found no work after [NSV07, NS10] on the question, on Θ or on loop counts. Certified computation of separatrix graphs exists for other flows. The paper presents its tools as standard validated numerics [Tuc11, Kra69, Moo77, Neu90]. Credit for the question is correct: [NSV07, §12.4] and the quotation from [NS10].
- [Iva1, Question 12.4] is credited as the companion paper's question and stated as answered (l. 238).
- `STATUS.md` (Version 2) credits the constructor's report, the hostile audit (its own re-verification and mpmath checks) and the independent blind re-certification `blind_reconstruction_B.md`. Remark 8.9 describes both checks, without names, as repetitions not needed for the proof. Adequate.

## 4. Bibliography
- New entries checked:
  - [Kra69]: R. Krawczyk, Computing 4 (1969), 187–201.
  - [Moo77]: R. E. Moore, SIAM J. Numer. Anal. 14 (1977), 611–615.
  - [Neu90]: Cambridge Univ. Press, Encyclopedia of Mathematics and its Applications 37, 1990; see §1.2(f).
  - [Tuc11]: Princeton Univ. Press, 2011.
- The entries cited for the libraries (Arb, IEEE Trans. Comput. 66 (2017)) are correct. As in version 1, no entry carries a DOI, which is consistent.

## 5. Author line, acknowledgment, writing rule
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 49). The PDF Author field is the same; Creator and Producer are empty; there is no XMP stream.
- The acknowledgment (l. 1085) is the only line naming software tools other than the open-source libraries of the certification. It is the last line before the bibliography.
- No e-mail address appears: the only `@` in `main.tex` is a `tabular` column specification at l. 865.
- A grep of `main.tex` and of the PDF text for company names finds only the acknowledgment line.

## 6. Compilation and code reruns

**Build.**
- A fresh copy of `main.tex` was built in /tmp with four pdflatex passes; each exited with 0, and the four took 2.1 s together.
- Log: no warnings, no overfull or underfull boxes, and no undefined references or citations. "warning" occurs only in the package name infwarerr. `pdftotext | grep -c '??'` gives 0.
- 33 pages, letter size.
- pdfinfo: the Title is as in `\hypersetup`, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is no metadata stream.
- The rebuilt PDF has the same size as the committed one (579,644 bytes). After blanking the CreationDate, ModDate and /ID entries in both files, their md5 sums agree (002fa0d0…). So the committed PDF is current. No diff of the PDF was made.

**Code reruns.** Each script ran in a /tmp copy, on one core, at nice 10, with timeout 900.

| script | result | wall time |
|---|---|---|
| `cert_theta.py` (runs `cert_theta_W.py`) | RESULT: CERTIFIED; output byte-identical to `cert_theta.txt` | 67.6 s |
| `constants.py` | identical to `constants.txt` apart from the shell timing lines stored in the file | 0.07 s |
| `cert_triangular_theta.py` | identical apart from the stored timing lines | 2.1 s |
| `cert_tilings.py` | identical apart from the stored timing lines | 0.23 s |
| `numerics/bridge_degrees.py 500000 300 1` | identical apart from timing lines | 217 s |
| `numerics/cut_vertices.py 700000 600 1` | identical apart from timing lines | 428 s |
| `numerics/theta_search.py 700000 600 1` | identical apart from timing lines | 423 s |
| `numerics/theta_search.py`, seeds 701000–703999 | not rerun: about 35 CPU-minutes, beyond the 900 s timeout | — |

The numerics scripts import the Monte Carlo pipeline of the companion paper through a relative path (`paper/gef-basins/code/montecarlo`), so the /tmp copy reproduces that layout.

**Scratch checks** (`code_audit1_v2/`, run in /tmp copies of `code/`):
- `aud_exact_checks.py` → `aud_exact_checks.txt` (68 s). It first reruns the certificate in-process (CERTIFIED), then checks:
  - (C4) exactly for 18,510 (piece, Krawczyk square) pairs;
  - the disks of a, ā, b against P₁ and all pieces: all separated, at float distances 0.81, 1.01 and 0.69;
  - (C6) exactly for 686 pieces, with no piece whose x-range ends within 10⁻⁶ of Re ã;
  - (C5) marking by the paper's definition: the same 4168 squares as the program; W (41,024 squares) and W⁺ (41,028) also equal the program's;
  - no marked square and no square of E_{s₁} meets the frame;
  - the centres of the four squares of W⁺ ∖ W.
- `negative_controls.py` → `negative_controls.txt` (N1–N5, about 70 s each): all NOT CERTIFIED; see §1.2(d).
- `test_fix_c6.py` → `test_fix_c6.txt` (the code change of R2):
  - patched certificate: CERTIFIED (66 s);
  - with (C6) moved to the line through s₁: NOT CERTIFIED (68 s), failing only "segment from Re a to a avoids e1";
  - in the patched run the only output line that differs from `cert_theta.txt` is the `[6]` line.

## Confirmation round (version 2, revision 1)

- Revision checked: commit 547201d3. I read `REVISIONS.md` (section "Version 2, revision 1") and the diffs 9ef40f45..547201d3 of `main.tex` (22 changed lines) and of `code/` (`cert_theta.py`, `cert_theta_W.py`, `cert_theta.txt`). I did not read the other auditor's report beyond what `REVISIONS.md` quotes. No diff of the PDF was made.
- md5 checked (all match the task statement and `REVISIONS.md`):
  - `main.tex` dfc8bf41a9472a4df3626cd78c689622, `main.pdf` 966be0d2b9fb36ac6de09de354789859 (33 pp.);
  - `code/cert_theta.txt` a2d4c7905e9a4dc506a61ec79bd15d46, `code/cert_theta.py` a0978b2b41ba63b1692f31d0573ba3dd, `code/cert_theta_W.py` 742a10dbab676d0c7601affec252e350;
  - unchanged: `code/ballg.py` a3f381d65e0f7abd5eafbaa7d65ee6ba, `code/g125_coeffs.txt` 0dda6dd7caf7f0ee48e6beac6e1f28a5;
  - this report before this section: 8eb429378f75c1a99e9d70b7ec0d6f42 (the md5 cited in `REVISIONS.md`).

### Verdict: PASS

Both required fixes are applied as written. The new exact (C4) and (C5) tests are correct, and every decisive comparison of the certificate is now one of three kinds: an Arb ball comparison, an exact rational test, or a binary64 computation whose stated margin exceeds its rounding. The certificate reruns to "RESULT: CERTIFIED" and matches the committed output. All four perturbations are detected. The fresh build is clean and agrees with the committed PDF.

### (1) R1 and R2

- **R1, Lemma 8.7 (l. 994) and Step 1 (l. 1014):** my new texts, verbatim.
  - The lemma now assumes only that the tube contains no critical point of U.
  - Step 1 places the tube in W⁺ through the enlarged bounding boxes, and gets "no critical point" from (C5) and (C4).
- **R1, proof (l. 998):** the reviser took audit 2's wording instead of mine; it is correct and equivalent.
  - P_i ∩ {U ≥ U(γ(0))} is compact and contains no zero of g, since U → −∞ at a zero.
  - So an ascending curve that stays in P_i would have a nonempty limit set of critical points in P_i, which is excluded.
  - The vertices where the entrance and the walls meet are now treated explicitly.
- **The phrase "contains no zero of $g$ and no critical point"** still occurs at l. 957 ((C5)(i), about a grid square) and at l. 1024 (Step 4, about [m, v]). Both uses are correct and unrelated to the lemma.
- **R2, code:** the (C6) block of `cert_theta_W.py` (l. 187–225, `disk_misses_rect`, `poly_misses_rect`) is my block, character for character, checked by string comparison. Line 75 of `cert_theta.txt` is the rectangle line, "(exact test): True".
- **R2, text:** the l. 959 text is mine, verbatim, and "(C6)" is now in the l. 921 list of exact decisions.

### (2) The other changes

- **Exact (C4)** (`cert_theta.py` l. 433–445; `seg_dist2` at l. 169):
  - `fr` converts the binary64 data to fractions exactly, and `seg_dist2` is the exact squared distance to a closed segment, with the projection parameter clamped to [0, 1].
  - Each known critical point and its mirror image is accepted only if its centre is not strictly inside the polygon (exact `inside_convex`) and its squared distance to every side exceeds 10⁻¹². A centre on the boundary gives 0 and fails.
  - `inside_convex` needs strictly convex counter-clockwise polygons:
    - P₁ passes the exact test `convex_ccw` at l. 347;
    - every tube piece passes it in `verify_piece` (l. 402);
    - a failed sub-piece sets `nbad > 0`, so its tube fails anyway.
  - Hence each true critical point, which lies within √2ρ₀ of its centre, is outside the closed polygon at distance more than 10⁻⁶ − √2ρ₀.
  - The printed minima 0.012750 and 0.042500 match the l. 955 text (0.01275 and 0.0425).
- **Exact (C5) marking** (`cert_theta_W.py` l. 15–36: `DELTA` = 10⁻⁹, `bbox_mark`, `poly_bbox`, `disk_bbox`):
  - All arithmetic is in fractions of the binary64 data. With δ = 10⁻⁹ and h = 1/64, i₀ = ⌈(x_min − δ − X₀)/h⌉ − 1 and i₁ = ⌊(x_max + δ − X₀)/h⌋, and the same in y with Y₁. These select exactly the closed squares that meet the enlarged box, as l. 957 defines.
  - The counts are unchanged: 4168 marked squares, W = 41,024 squares, W⁺ = 41,028. These are the numbers of my exact recount by the paper's definition (§6).
  - "enclosure leaves the grid" is now a `check` (my O5), so it counts towards the result even under `python3 -O`. The `max(i0, 0)` clamp stops a failing case from wrapping around through negative indices (control N6 below).
  - W⁺ ∖ W (`EXTRA`, l. 73–77) uses the same exact marking.
- **Merged l. 921 paragraph:** correct.
  - It lists the decisions made exactly in rational arithmetic:
    - convexity and orientation;
    - the exit-face inclusion, through binary64 corners enlarged by 3ρ₀, where the margin 3ρ₀ − √2ρ₀ absorbs the rounding;
    - the (C4) test;
    - the marking and the square-in-disk inclusions of (C5);
    - the (C6) test.
  - For the remaining binary64 steps it points to explicit margins. Each is stated where the paragraph says:
    - 4ρ₀ for the cone disks (l. 907);
    - √2ρ₀(1 + 10⁻⁹) for the disks of Q_p and 10⁻⁹ for the (C1) order relations (l. 951);
    - ½|Q − P|(1 + 10⁻⁹) + 10⁻¹³ for the side disks (l. 955);
    - √2h(1 + 10⁻⁹) for the squares (l. 957).
- **Sweep for float shortcuts.** I listed every `check` in both scripts and every flag that feeds one. Each is one of the following:
  - an Arb "upper < lower" comparison: Krawczyk tests, the types of s₂ and t₂, the cone conditions `c1` and `c2`, `seg_ok`, trap disks, uniqueness disks, exclusion;
  - an exact rational test: `convex_ccw`, `inside_convex`, `seg_dist2`, `bbox_mark`, `box_in_disk`, the (C6) rectangle test, the exit-face corners;
  - a Boolean array test: the frame and the symmetry of W;
  - a comparison of centres with margin 10⁻⁹ > 2√2ρ₀: the order relations and m < Re a < v.

  The remaining float comparisons (for example `cert_theta.py` l. 229, 312, 376 and 393) only steer the construction of cones, gates and tubes, which are then certified as above. The float test at l. 393 is followed by the Arb test at l. 396. No float shortcut remains.
- **Optional suggestions:** O1 (l. 918), O2 (l. 1026), O3 (l. 951), O4 (l. 921), O5 (code) and O6 (`STATUS.md` l. 241–242) are adopted correctly, as is audit 2's "and symmetry" at l. 1042. The l. 921 claim "about 70 seconds on one processor core" agrees with my 76 s.

### (3) Reruns

- **Certificate.** I ran `cert_theta.py` in a fresh /tmp copy of `ballg.py`, `cert_theta.py`, `cert_theta_W.py` and `g125_coeffs.txt`, on one core at nice 10, with timeout 900. It runs `cert_theta_W.py` in the same process (l. 453).
  - Result: "RESULT: CERTIFIED", exit 0, 76.1 s wall time, empty stderr.
  - The output equals `cert_theta.txt` except for the timing field at l. 68, which read "time 11s" instead of "time 10s" because the other core was running the controls.
  - With that one field normalized, both files have md5 4e762f00d0ed476c6ac1228c6ca1a489.
- **Other scripts.** They do not use the changed files and were not rerun; their outputs were confirmed in §6.
- **Negative controls.** Each control is one textual change in a fresh /tmp copy, and they ran one after another on the second core.

| control | change | result | failing checks |
|---|---|---|---|
| N1 | initial guess of s₂ moved to v (`crit0['s2']` 4.763096 → 5.055160) | NOT CERTIFIED (77 s) | s2 is saddle; types of s2 and t2; order; uniqueness disk s2; exclusion |
| N3 | P₁ stretched back over the saddle (`eta = 0.15 * A` → `1.5 * A`) | NOT CERTIFIED (75 s) | initial box and tube for all five pairs; the exact (C4) line is False in all five |
| N6 | grid cut at `Y1 = 2.0` | NOT CERTIFIED (78 s) | "enclosure leaves the grid" (twice) and "frame outside W"; the run ends with a RESULT line, no crash |
| N5 | (C6) rectangle moved to the vertical line through s₁ | NOT CERTIFIED (71 s) | only "segment from Re a to a avoids e1" |

### (4) Build, metadata, author line, acknowledgment

- **Build.** I built a fresh copy of `main.tex` in /tmp with four pdflatex passes. Each exited with 0, and together they took under 3 s.
- **Log.** There is no "Warning" line, no overfull or underfull box, no undefined reference or citation, and no error. "warning" occurs only in the infwarerr banner, and "rerun" only in rerunfilecheck info lines. `pdftotext | grep -c '??'` gives 0.
- **Pages and metadata.** The PDF has 33 pages. pdfinfo shows the Title as in `\hypersetup` and the Author "Curated by Paata Ivanisvili". Subject, Keywords, Creator and Producer are empty, and there is no metadata stream. The committed PDF shows the same.
- **Comparison with the committed PDF.** The rebuilt PDF has the committed PDF's size (581,342 bytes). After blanking CreationDate, ModDate and /ID in both files, their md5 sums agree (ade82479e1415df21ba8b046c70df428), so the committed PDF is current.
- **Author line and acknowledgment.** The author line (l. 49) and the one-line acknowledgment (l. 1085) are unchanged. The acknowledgment is still the only line naming software tools other than the open-source libraries of the certification, both in `main.tex` and in the PDF text.
- **Addresses and links.** The only `@` is the column specification at l. 865, and revision 1 adds no names, addresses or links.

### Remark (no action needed)

- `STATUS.md` l. 241 says that every rerun reproduced "time 10s". This field is wall-clock time and was 11 s here, so "apart from this one timing field" would be safer wording. It does not affect the paper or the certificate.
