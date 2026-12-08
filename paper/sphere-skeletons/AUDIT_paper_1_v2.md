# Paper audit 1, version 2: `paper/sphere-skeletons` (problem N069)

**Status: PASS WITH FIXES.** The mathematics of the new Section 8 is correct. All six fixes from the second-pass audits are applied, and every item "beyond the verified lists" checks out. The numerics are labelled as evidence only. The scope matches the coordinator's verdict. The three new references say what the paper attributes to them, and the build and hygiene checks pass. Five small fixes are required:

- **M1.** Write out the proof of Theorem 1.10. Part (c) needs a three-line translation from configurations to parameters, which is missing.
- **S1.** One sentence in §10 states a numerical observation as a fact.
- **C1.** The Kidambi sentence should be made safe against the reported content of the thesis.
- **P1.** Fix a step pointer in the proof of Theorem 8.21.
- **P2.** Justify the closing sentence after Proposition 8.23 in one clause.

Files audited:

- `main.tex`, md5 b4731d9b65e4a6b82fa95e8f0de60fef;
- `main.pdf`, md5 2e18083d472d602b970d77b0c07ca3f4.

Both md5s match `STATUS.md`. The comparison is against version 1, commit `ceb7129` (`main.tex` md5 7f1e0d2d97ff5b2b4bcfe9795b0962e6). Line numbers refer to the v2 `main.tex`. I did not read `AUDIT_paper_2_v2.md` or `code_audit2_v2/`.

## Required fixes

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | §8.6, insert after the paragraph "We do not know whether Conjecture~\ref{conj:three} implies (B): …" (line 1088) and before "The next proposition proves (B) near parts of the boundary of $\Omega$." | Line 240 says "Theorem 1.10 is proved in Section 8", but no proof of Theorem 1.10 is written. Parts (a) and (b) are word for word Theorems 8.19 and 8.21. Part (c), however, is a statement about **configurations** (two local maxima, three distinct mutual distances, not on a great circle). Proposition 8.22 is a statement about the **parameter set** $\Omega$. The translation is not written anywhere. It needs the converse in Remark 8.7, Proposition 8.4(b) for the maxima, and the conjugacy paragraph after Proposition 8.4 for the saddle connections. All ingredients are proved, so this is a missing three-line proof, not a gap in the mathematics. | `\begin{proof}[Proof of Theorem~\ref{thm:three}]`<br>`Part~(a) is Theorem~\ref{thm:types} and part~(b) is Theorem~\ref{thm:P3}. For~(c), let $c\in\Omega$ and let $A$ be a configuration with $c(A)=c$. Since $c$ lies on none of the four planes, $A$ has three distinct mutual distances and does not lie on a great circle (Remark~\ref{rem:walls}). Since $U_A\circ\mu_A=U_c+C(A)$ (Proposition~\ref{prop:ball}(b)), $U_A$ has two local maxima. By the hypothesis of~(c), $U_A$ has no saddle connection, and hence neither has $U_c$, because $\mu_A$ maps the gradient curves of $U_c$ onto those of $U_A$. So $E=\emptyset$, that is, (B$'$) holds, and Conjecture~\ref{conj:three} follows from Proposition~\ref{prop:reduction}.`<br>`\end{proof}` |

### Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | §10, paragraph after Conjecture 10.1 (line 1159), last clause of the sentence "A proof by continuation …" | "a comparison of critical values does not suffice (Remark~\ref{rem:n3numerics})" states a conclusion of the numerical samples (300 of 300 samples with $U_c(s')>U_c(s_2),U_c(s_5)$) as a fact, outside the evidence remark. No proof is given that $U_c(s')>\min(U_c(s_2),U_c(s_5))$ somewhere in $\Omega$. | Replace by: "the computations in Remark~\ref{rem:n3numerics} indicate that a comparison of critical values would not suffice" |

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | §1.4, line 247: "That the number of critical points for $N=3$ is three or five in the nondegenerate case is in Kidambi's thesis~\cite[Proposition~4.3]{Kid99}." | The only first-hand reading of the thesis in this project is v1 audit 1 (`AUDIT_paper_1.md`, item 11 and Duty 3). It reports that Proposition 4.3 lists **1, 3 or 5** nondegenerate stagnation points for three vortices. That is the general-strength count; compare [KiN00], whose three-vortex charts are for vortices of general strength and have 0, 1 or 2 saddles. For identical vortices the value 1 is excluded only by the extra remark that $U_A$ has a local maximum (so $M\ge1$ and $M+S=2M+1$). I could not re-read the thesis: the USC digital library record, DOI 10.25549/usctheses-c17-434444, returns HTTP 403. The unchanged v1 sentence on line 245 ("Proposition 4.3 of [Kid99] describes the possible numbers …") is neutral and can stay. The replacement below is correct whichever way Proposition 4.3 is phrased. | Replace by: "That the number of critical points for $N=3$ is three or five in the nondegenerate case follows from Kidambi's count of the stagnation points of three vortices~\cite[Proposition~4.3]{Kid99}, since $U_A$ has a local maximum." |

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | Proof of Theorem 8.21, paragraph "Conclusion" (line 1066) | "By Steps~2 and~3, no $\Delta_k$ vanishes identically" is incomplete. Step 3 only gives $V=\emptyset$ or $V=\Omega$, and Step 4 is needed to get $V=\emptyset$, hence that no $\Delta_k$ vanishes on the ball $\mathcal N$. | Replace "By Steps~2 and~3, no $\Delta_k$ vanishes identically, so" with "By Steps~3 and~4, $V=\emptyset$, so no $\Delta_k$ of Step~2 vanishes identically on the ball $\mathcal N$ (otherwise $\mathcal N\subset E$); hence" |
| P2 | Sentence after the proof of Proposition 8.23 (line 1112), "Thus a hypothetical open set …" | The list of possible approach points is correct. It uses, without saying so, that $\partial\Omega\cap\mathrm{Ch}\subset\Sigma_0$. This holds because a parameter of $\mathrm{Ch}\setminus\Sigma_0$ with $M=1$ has three nondegenerate critical points, so its neighbours in $\mathrm{Ch}$ also have $M=1$. It also uses that $\Pi_{120}$ meets $\overline{\mathrm{Ch}}$ only on the vertical axis. | Replace "Thus a hypothetical open set" with "Since $\partial\Omega\cap\mathrm{Ch}\subset\Sigma_0$ (a parameter of $\mathrm{Ch}\setminus\Sigma_0$ with one maximum has three nondegenerate critical points, and so have the parameters near it) and $\Pi_{120}$ meets the closure of $\mathrm{Ch}$ only on the vertical axis, a hypothetical open set" |

I test-applied M1, S1, C1, P1 and P2 verbatim to a copy in `/tmp/a1v2/patched`. Every anchor text matched exactly once. The copy compiles in three passes with no warnings, no overfull or underfull boxes and no undefined references, at 34 pages. The paper itself was not edited.

## Optional suggestions (not required)

- **O1.** Proof of Proposition 8.22 (line 1081): "(B) implies (B$'$) by definition" could read "(B) implies (B$'$), since by Corollary~\ref{cor:sep}(c) a saddle connection at $c\in\Omega$ is a descending separatrix of $s'$ converging to $s_2$ or $s_5$". This is correct as written, given the sentence after the definition of $E$.
- **O2.** Remark 8.24, last sentence: "so a comparison of critical values cannot exclude" could become "so at these parameters a comparison of critical values cannot exclude". The remark is already labelled as evidence.
- **O3.** [Mar66, Theorem (11,1)] restates Bôcher's Theorems I and II on spherical force fields. It could be cited next to [Boc04] in §1.4 and after Proposition 8.1 as a modern account.
- **O4.** DOIs could be added. House style is mixed: many project papers give none. The DOIs I verified are listed in Check 5.

## Details

### Check 1: `git diff ceb7129 -- main.tex` outside §8

There are 444 insertions and 11 deletions. Apart from the block of 409 inserted lines that is the new §8, every hunk is one of the following:

| Location | Change | Verdict |
|---|---|---|
| Abstract (l. 46) | "six" → "five" explicit maps for $N=3$. A new sentence summarises §8: centre of mass conjugate to $w\mapsto1/w^2$, the parameter ball, no dumbbell, a.e. Morse–Smale, and the reduction to the absence of saddle connections on an explicit connected open set. "Whether almost every configuration **of $N\ge4$ points** is Morse–Smale …" | Consistency (Thm 1.10(a),(b)). "Reduce … to" is used correctly: Proposition 8.22 gives (B$'$) ⇒ Conjecture C only, and the paper says explicitly that the converse is unknown. |
| §1.1 (l. 69) | One sentence on $N=3$ | Consistency |
| Remark 1.3(b) (l. 103) | "which we prove for $N\le3$ (Theorems 1.8 and 1.10) and only conditionally for $N\ge4$" | Consistency: $N\le2$ is Thm 1.8(a),(b) and $N=3$ is Thm 1.10(b) |
| Figure 1 caption (l. 213) | Dumbbell not realised (Thm 1.10); Conjecture C now asserts that none of (3)–(6) is realised | Consistency |
| §1.3 (ll. 229–240) | New Theorem 1.10 and the summary paragraph | New result. See Check 3 and M1 |
| §1.4 (l. 247) | New attribution paragraph for §8 | See Checks 4–5 and C1 |
| §1.5 (l. 250) | "for $N\ge4$ we do not know …", "which we prove for $N=3$"; for Conjecture C, the reduction to (3), (5), (6) and to the absence of saddle connections | Consistency |
| §1.6 (l. 253) | Adds "Section 8 treats three points and proves Theorem 1.10" | Consistency |
| §3 (ll. 384, 402) | "For $N\ge4$ we do not know whether almost every configuration is Morse–Smale"; "For $N=3$, Conjecture 3.1 holds … (Theorem 8.21) … For $N\ge4$ we do not know how to prove Conjecture 3.1" | Consistency. The Melnikov paragraph of v1 is kept for $N\ge4$ |
| §9 (l. 1120) | Pointer to Remark 8.24 | Consistency |
| §10 (ll. 1153, 1159) | "of $N\ge4$ points", "which holds for $N=3$"; reduction paragraph for Conjecture C | Consistency, except one clause (S1) |
| Bibliography | +[Boc04], [Mar66], [Pra04] | See Check 5 |

No v1 claim is weakened. Theorem 1.8(c) ("one of the six maps") is unchanged and is now refined by Theorem 1.10(a). All open-problem statements of v1 are kept, restricted to $N\ge4$ where Theorem 8.21 settles $N=3$. No v1 claim is strengthened beyond what the new §8 proves.

### Check 2: §8 line by line (ll. 709–1116), and the audit fixes

I read every line of §8 and re-derived all formulas: (8.1)–(8.7), Proposition 8.1, Lemmas 8.2–8.3, Proposition 8.4, the chord formula (8.6) and the crossing formula. I checked every proof step against the statements it cites. I found no mathematical error. The six fixes from the second-pass audits:

1. **Degenerate-maximum convention in Theorem 8.14.** Applied. $M(c)$ counts maxima "degenerate or not" (l. 950), and (b) ends with "$M(c)=1$ if $c\in\Sigma_0$". Proof step (iii) gives the argument from `audit_hostile_B.md` Fix 2:
   - a second critical point $x$ in $S_0^{\rm in}$ that is degenerate or a maximum contradicts Remark 5.6(a), with $m_0,d,x$;
   - if $x$ is a saddle, moving $c$ along the chord $(c,h_0(d))$ makes $d$ a nondegenerate saddle (Lemma 8.8(c)), so there would be four saddles, again contradicting Remark 5.6(a). Remark 5.6(a) is the [LSL15] bound of at most $2(n-1)=2$ zeros with $|r'|\le1$ and at most $3(n-1)=3$ zeros with $|r'|>1$, for $n=N-1=2$;
   - so $d$ is alone and has index $n(S_0^{\rm in})=0$;
   - the Hessian has eigenvalues $0$ and $-\kappa<0$ (Lemma 8.12), so the ridge Lemma 8.13 shows that $d$ is not a local maximum.

   Correct.
2. **Tube Lemma hypotheses.** Applied (Lemma 8.16): a closed down-set, one critical point $s$ in the interior and none elsewhere in $R$ (including $\partial R$), and $S^2\setminus R$ connected. Corollary 8.17 checks them for $R_2,R_5$, which are closed discs with open complements. This matches `blind_reconstruction_B2.md` §8, item 1.
3. **Orientation of $T_0$.** Consistent. $\mathrm{Ch}$ has $c_3>0$, so by Lemma 8.9 $C_0$ is crossed from $\{|w|>1\}$ to $\{|w|<1\}$ ((8.7), l. 872). $T_0$ is the component of $\mathbb D\setminus(\alpha_2\cup\alpha_5)$ containing $Q$, and it is forward-invariant. The blind reconstruction worked in the other chamber $K$, where $T_0\subset\{|w|\ge1\}$; the paper uses $\mathrm{Ch}$ throughout. This agrees with STATUS v2 ("orientation").
4. **Splitting function tied to one labelled separatrix (Theorem 8.21).** Applied. In Step 2, for $k\in P$, $\delta_k(c_0)$ is the ascending separatrix $\sigma_{j(k)}$ of $s_{i(k)}$. $\Delta_k$ is the $b$-coordinate on the transversal $\Sigma_{j(k)}$ of Lemma 8.20, and "$\delta_k(c)$ can converge to a saddle only along the continuation of $\sigma_{j(k)}$". So $E\cap\mathcal N=\bigcup_{k\in P}\{\Delta_k=0\}$ with $|P|\le2$. The Step 3 identity-theorem argument then works on the connected set $\Omega$, which is disjoint from $\Sigma_0$; so the null-set issue raised by B2 at $\Sigma_0$ does not arise. Step 4 anchors at the dipole $c_{\rm ax}$. See P1 for the step pointer in the conclusion.
5. **No fold point for $w\in\{0,\infty\}$.** Applied. Lemma 8.8(c) gives $k(0)=k(\infty)=0$, so $\nu_c=0$ along the whole vertical diameter. The sentence after the lemma (l. 855) says so explicitly.
6. **Proposition 8.22.** Correct form. It states "(B) and (B$'$) are equivalent, and they imply Conjecture 10.1", and "Conjecture 10.1 is equivalent to [the endpoint statement] for every $c\in\Omega\setminus E$". It does **not** claim (B) ⇔ C. The paper adds (l. 1088): "We do not know whether Conjecture 10.1 implies (B): at a point of $E$ where a function $\Delta_k$ … vanishes without changing sign, the parameters on both sides could be of type theta."

Other checks made in Check 2 (all VALID):

- the Klein-model remark is labelled as unused;
- in Lemma 8.6, $T^\#$ is constant and $\int (T^\#)^2=4\pi$, so $T$ is an isometry;
- the converse in Remark 8.7 works because every (anti-)Möbius map preserving $Z$ is in $\mathcal D$ (6 + 6 maps), and $U_{c'}-U_c$ is constant only if $c'=c$;
- Lemma 8.10 is checked against (8.6);
- Lemma 8.11 is proved by half-spaces;
- the down-set index counts in Lemma 8.12 include points of $Z$ in the interior;
- Lemma 8.15 (forward invariance; at corners the field points into the open tangent cone, $S_3$);
- Lemma 8.18(a),(b), the type table and the exclusion of the dumbbell;
- Lemma 8.20 (passage near $s_2$, $s_5$; [CFL03] for analytic dependence);
- Theorem 8.21 Conclusion: Lindelöf, Proposition 1.5 for degenerate configurations, and preimages of null sets under the submersion $c$;
- Proposition 8.23 (a)–(c): the alternation along mirror circles and the strict concavity of $\sum\log|2\sin\frac{\theta-\theta_j}2|$. In (b) and (c) I checked the region bookkeeping: for example, the closure of $S_5^{\rm out}$ meets the closure of $S_0^{\rm in}$ only at $1$, and the closures of $S_5^{\rm in}$ and $S_1^{\rm in}$ meet only at $0$.

### Check 3: items beyond the verified lists (STATUS v2, 16 items)

| Item | Verdict |
|---|---|
| Ridge Lemma 8.13 (index 1 at a maximum with Hessian eigenvalues $0,-\kappa$) | VALID |
| New proof of Proposition 8.1 (gradient formula via $y=h_A(x)$) | VALID. For $N=1$ it reduces to $-\nabla_S\log\lvert x-a\rvert=P_x(a)/(2(1-x\cdot a))$ |
| New proof of Lemma 8.3 ($h_A=\mu_A\circ h_0\circ\mu_A^{-1}$ by Möbius covariance (8.1)) | VALID |
| New proof of Proposition 8.4 ((a) $\mu^\#$ and the chordal identity, (b) $U_A\circ\mu_A=U_c+C$, (c) bijection to $B^3$ and submersion) | VALID |
| (8.6) and the proofs of Lemmas 8.8, 8.9 | VALID |
| Lemma 8.2 | VALID |
| Lemma 8.6 / Remark 8.7 (including the converse) | VALID. The converse is terse but complete |
| Lemma 8.11 | VALID |
| Lemma 8.12 (down-set counts, points of $Z$ in the interior) | VALID |
| Theorem 8.14 as written | VALID (fix 1 above) |
| Lemma 8.18(b) | VALID |
| Theorem 8.21 restructured | VALID with P1 |
| Proposition 8.22 | VALID |
| Proposition 8.23 rewritten, and its closing paragraph | VALID with P2 (the justification of the closing sentence) |
| Theorem 1.10(c) wording | VALID: the hypothesis is exactly (B$'$) transported to configurations. Its proof is not written (M1) |
| Remark 8.24 counts | VALID; see "Numerics" below. Labelled "evidence only; not used in any proof; no interval arithmetic" |

**Numerics (Remark 8.24) against the four sources.** "Four independently written programs" are `code_B`, `code_auditB`, `code_blindB` and `code_blindB2`. Parameters in $\Omega$ with computed endpoints of $\delta(s')$:

| Source | Samples |
|---|---|
| `constructor_B.md` §10–§11 | 137 of 3000 uniform configurations; 300 through $\Phi(D_2)$ |
| `audit_hostile_B.md` | 179 of 4000 uniform; 2000 through $D_2$; 15 of 2000 clustered |
| `blind_reconstruction_B.md` §6 | 2500 chamber parameters; 89 of 2000 uniform |
| `blind_reconstruction_B2.md` §7 | 85 of 3000 uniform in $K$; 1500 via the $(w,\nu)$ chart; 800 uniform with $M=2$ ("OmegaU"); 800 next to the fold ("OmegaF") |

The total is about 8400 > 8000 ✓. The figures quoted in the remark all match the sources:

- 137/179/89 of 3000/4000/2000 ✓;
- 800 next to $\Sigma_0$ ✓;
- the single inconclusive sample at relative distance about $10^{-5}$ from $\Sigma_0$, where the root finder merged $m'$ and $s'$ (`constructor_B.md` §10) ✓;
- 17 678 five-critical-point parameters on a 150×150 grid on $\Pi_{60}$, all with order $m',s',m_0$ and type theta (`audit_hostile_B.md` t4) ✓;
- $U(s')>U(s_2),U(s_5)$ in 300/300 (`blind_reconstruction_B2.md`, `saddle_heights.py`) ✓.

### Check 4: scope

- Conjecture C is open: Conjecture 10.1, §1.5 and §10. Theorem 1.10(c) is conditional ✓.
- $N\ge4$ is open: §1.5, §3 and §10 all say "for $N\ge4$ we do not know" ✓.
- Conjecture P is proved for $N=3$ only (Theorem 8.21, Remark after Cor 3.2, §10) ✓.
- Credits in §1.4 (l. 247) and after Proposition 8.1:
  - Laguerre's centre of mass [Mar66 §13], [Pra04 Thm 1.1.6] ✓;
  - the gradient formula is "known in substance" from Bôcher [Boc04, Thms I–II] together with Laguerre, "although we have not found it stated" ✓;
  - the conjugacy is Möbius covariance ✓;
  - the 3-or-5 count is credited to Kidambi 1999 ✓ (wording: C1);
  - [KiN00] concerns streamline topologies, a different question ✓.
- Novelty: "As far as we can tell, Theorem 8.14, Theorem 8.19, Theorem 8.21 and Proposition 8.23 are new." This matches the coordinator's verdict (Theorem A, Theorem 8.3, Theorem P3, Proposition 10.1) under the numbering map of STATUS v2 ✓.

### Check 5: references (20 entries)

The three new entries were checked against the sources (texts read in /tmp or via the web; nothing saved in the repository):

- **[Boc04]** Proc. Amer. Acad. Arts Sci. 40 (1904), no. 11, 469–484; DOI 10.2307/20021983 (Crossref: vol 40, no 11, 1904) ✓. §1 states exactly two numbered theorems on the spherical field of particles of total mass zero, projected stereographically from $P_0$:
  - I: "The direction of the force at any point $P$ of the spherical field is the stereographic projection of the direction of the force at the corresponding point $p$ of the plane field";
  - II: "The intensity … is equal to the intensity at the corresponding point $p$ of the plane field multiplied by $\frac12(1+r^2)$".

  The paper's description ("described the force fields of particles on the sphere through their stereographic images [Boc04, Theorems I and II]") is accurate. "Known in substance … together with Laguerre's centre of mass" is fair: $X_A$ is Bôcher's field for $\{a_i:+1\}\cup\{P_0:-N\}$ plus $N$ times the field of the pole.
- **[Mar66]** 2nd ed., Math. Surveys 3, AMS 1966 (DOI 10.1090/surv/003) ✓. §13 "Zeros of the polar derivative" (p. 49) states Laguerre's Theorem (13,1) for the polar derivative $nf(z)+(\zeta-z)f'(z)$. Its second proof writes a zero $Z$ as the **centroid** after $w=(Z-z)^{-1}$, which is Laguerre's centre of mass. Both citations of [Mar66, Section 13] are accurate. §11, "Covariant force fields", Theorem (11,1), is Bôcher's theorem (O3).
- **[Pra04]** Algorithms Comput. Math. 11, Springer 2004 (DOI 10.1007/978-3-642-03980-5) ✓. Theorem 1.1.6: "Let $f(z)=(z-z_1)\cdots(z-z_n)$. Then the center of mass of the roots of $f$ with respect to an arbitrary point $z$ is given by the formula $\zeta_z=z-nf(z)/f'(z)$." This is exactly $h_A$. §1.1.4 defines the polar derivative $(\zeta-z)f'+nf$ ✓.

The other entries were checked against Crossref, DataCite and arXiv. All data agree:

| Key | Data in paper | DOI / arXiv (verified) | Cited statement |
|---|---|---|---|
| CFL03 | IUMJ 52 (2003) no. 2, 329–360, part II | 10.1512/iumj.2003.52.2407 | Remark 1 after Thm 1.1 (analytic dependence on parameters); checked in v1 ✓ |
| CGS18 | J. Phys. A 51 (2018) no. 16, 165202 | 10.1088/1751-8121/aab349; arXiv:1710.11326 ✓ | Thm 2; v1 ✓ |
| Die17 | GTM 173, 5th ed., 2017 | 10.1007/978-3-662-53622-3 | Lemma 4.2.2, Thm 4.2.9; v1 ✓ |
| Hat02 | CUP 2002 | — | Prop 2B.1; v1 ✓ |
| HPZ21 | Ann. Probab. 49 (2021) no. 1, 287–321 | 10.1214/20-AOP1452; arXiv:1704.08238 ✓ | Prop 1, Thm 4, §1.1 quote; v1 ✓ |
| Iva1, Iva3 | project preprints, "Curated by Paata Ivanisvili", 2026 | — | Thm B; Thm 1.4 and §2.4; v1 ✓ |
| KhN06 | PAMS 134 (2006) no. 4, 1077–1085 | 10.1090/S0002-9939-05-08058-5 | Thm 1, Prop 1; v1 ✓ |
| Kid99 | Ph.D. dissertation, USC, 1999 | 10.25549/usctheses-c17-434444 (DataCite; title and author match; library returns 403) | Prop 4.1 ✓ (v1); Prop 4.3: see C1 |
| KiN00 | Phys. D 140 (2000) no. 1–2, 95–125 | 10.1016/S0167-2789(99)00233-X | Classification of streamline topologies ✓ (zbMATH review) |
| LSL15 | CMFT 15 (2015) no. 3, 439–448 | 10.1007/s40315-015-0110-6 | Thm 1.1; v1 ✓ |
| Mil06 | Ann. of Math. Stud. 160, 3rd ed., 2006 | 10.1515/9781400835539 | Thm 8.6 (Fatou); standard |
| MT01 | Johns Hopkins 2001 | — | §3.2; standard |
| NSV07 | GAFA 17 (2007) no. 3, 887–935 | 10.1007/s00039-007-0613-z; arXiv:math/0510654 ✓ | Question 12.6 quote; v1 ✓ |
| PdM82 | Springer 1982 | 10.1007/978-1-4612-5703-5 | Ch. 2, 4; v1 ✓ |
| Pei62 | Topology 1 (1962) no. 2, 101–120 | 10.1016/0040-9383(65)90018-2 | v1 ✓ |
| Sun15 | J. Geom. Anal. 25 (2015) no. 1, 269–280 | 10.1007/s12220-013-9425-6; arXiv:1303.5349 ✓ | Thm 1.4; v1 ✓ |

### Check 6: hygiene

- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` ✓. PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty (`pdfinfo`) ✓.
- No affiliation, address or email ✓.
- The acknowledgment (l. 1180) is the project's standard one-sentence acknowledgment, identical to the one in v1 ✓.
- No company or AI-lab names elsewhere in the source. The grep matched only the acknowledgment and the word "addresses" in the HPZ quotation ✓.
- Build in `/tmp/a1v2/build` (three `pdflatex` passes): 33 pages. The log has no "Warning", no overfull or underfull boxes, and no undefined references or citations ✓. The text of the /tmp PDF is identical to the committed `main.pdf` (`pdftotext` diff empty).
- md5s match STATUS v2 (see header) ✓.

### Independent spot checks (`code_audit1_v2/check_s8.py`; evidence only)

The script is single-threaded numpy, 20 KB including `results.txt`. Run as `python3 check_s8.py 1 3000` and `python3 check_s8.py 2 20000`. It uses only the definitions of $U_A$, $U_c$, $\mu_A$, $c(\mu)$, $\mathrm{Ch}$ and the sectors, with derivatives evaluated directly in $\R^3$ or in conformal charts. It does not use the paper's formulas (8.5)–(8.6). Worst errors over both runs:

- Proposition 8.1 for $N=3,4,5$ (1200 points): relative error $4\cdot10^{-14}$.
- Proposition 8.4(a), the formula for $\mu^\#$: $10^{-13}$.
- Proposition 8.4(b), $U_A\circ\mu_A-U_c$ constant: $6\cdot10^{-14}$.
- Lemma 8.3, $h_A\circ\mu_A=\mu_A\circ h_0$: $7\cdot10^{-14}$.
- Lemma 8.9, the formula for $n\cdot X_c$ on the four mirror circles: $2\cdot10^{-11}$.
- Lemmas 8.8(c), 8.12 and 8.10 (fold points):
  - at $c^*(w)$, $w$ is critical, with residual $3\cdot10^{-14}$;
  - the Hessian has eigenvalues $\approx0$ (ratio $\le4\cdot10^{-7}$, the finite-difference level) and $<0$;
  - $w$ is a maximum on $(\xi,c^*)$ and a saddle on $(c^*,\eta)$, with 0 failures;
  - $c^*(w)\in\mathrm{Ch}\Leftrightarrow w\in S_0^{\rm in}$ for about 4000 random $w$, with 0 mismatches.
- Theorem 8.14, for 23 000 random $c\in\mathrm{Ch}$:
  - the critical points are found as the fixed points of $w\mapsto\overline{g(w)}$ with $g(w)=(\bar b-(1+c_3)w^2)/((1-c_3)-bw^2)$, $b=c_1+ic_2$. I derived this equation from $\partial_w\big(\log|w^3-1|-\tfrac32\log Q_c\big)=0$, and residuals of $X_c$ are $\le4\cdot10^{-10}$;
  - a maximum in $S_0^{\rm out}$, saddles in $S_2^{\rm in}$ (with $5\pi/6<\arg<\pi$) and in $S_5^{\rm in}$, and nothing or a maximum and a saddle in $S_0^{\rm in}$, all in **23 000/23 000**;
  - $M=1$ in 22 193 samples and $M=2$ in 807.
- Proposition 8.23(c), for 574 parameters on $\Pi_{60}$ with five critical points:
  - maximum, saddle, maximum on the ray at $60^\circ$ in this order from $0$ to $\infty$, with the first inside and the last outside $C_0$: 574/574;
  - the other two saddles exchanged by $w\mapsto\omega\bar w$: 574/574.

## Re-review of revision 1

**Verdict: PASS.** My five required fixes are applied with exactly the text I gave. The other audit's change, which covers a point of $A$ at $\infty$ in §8.1 and in the proof of Proposition 8.1, is correct. Nothing else changed, and the build is clean. No required fix remains. As before, I did not read `AUDIT_paper_2_v2.md` or `code_audit2_v2/`.

Files re-reviewed (version 2, revision 1):

- `main.tex`, md5 60028d5b8ed80f9eea9f6fd60255381f;
- `main.pdf`, md5 5022f8623b7a56da73436d5b706e79dc, 34 pp.

Both md5s match `STATUS.md` and `REVISIONS.md`. The md5s recorded there for version 2 before revision 1 (`main.tex` b4731d9b65e4a6b82fa95e8f0de60fef, `main.pdf` 2e18083d472d602b970d77b0c07ca3f4) are those of the files audited above.

### My required fixes

For this audit I had made a /tmp copy of v2 with M1, S1, C1, P1 and P2 applied. The revised `main.tex` coincides with that copy except at lines 722 and 735, which carry the other audit's change. So each fix is in the paper verbatim, at the place I gave.

- **M1** (lines 1088–1091). A new unnumbered "Proof of Theorem 1.10" follows the paragraph "We do not know whether Conjecture 10.1 implies (B) …". Parts (a) and (b) are Theorems 8.19 and 8.21. Part (c) now contains the step from configurations to parameters:
  - let $c\in\Omega$ and $c(A)=c$;
  - $c$ lies on none of the four planes, so $A$ has three distinct mutual distances and does not lie on a great circle (Remark 8.7);
  - $U_A$ has two local maxima, because $U_A\circ\mu_A=U_c+C(A)$ (Proposition 8.4(b));
  - so, by the hypothesis of (c), exactly as stated in Theorem 1.10(c), $U_A$ has no saddle connection;
  - $\mu_A$ is conformal, so it maps the gradient curves of $U_c$ onto those of $U_A$ as unparametrised curves, and hence $U_c$ has no saddle connection either;
  - thus $E=\emptyset$, which is (B′), and Proposition 8.22 gives Conjecture 10.1.

  The argument is complete. ✓
- **S1** (line 1163): "… the computations in Remark 8.24 indicate that a comparison of critical values would not suffice." ✓
- **C1** (line 247): "… three or five in the nondegenerate case follows from Kidambi's count of the stagnation points of three vortices [Kid99, Proposition 4.3], since $U_A$ has a local maximum." ✓
  - The sentence is right whether the thesis lists 1, 3 or 5, or only 3 or 5.
  - $U_A$ tends to $-\infty$ at $A$, so it has a maximum. By Poincaré–Hopf $S=M+1$, so the count is $2M+1\ge3$, which excludes 1.
  - The neutral sentence on Proposition 4.3 in the general paragraph (line 245) is unchanged.
- **P1** (line 1066): "By Steps 3 and 4, $V=\emptyset$, so no $\Delta_k$ of Step 2 vanishes identically on the ball $\mathcal N$ (otherwise $\mathcal N\subset E$); hence". The pointer now names the steps that prove $V=\emptyset$. ✓
- **P2** (line 1116): "Since $\partial\Omega\cap\mathrm{Ch}\subset\Sigma_0$ (a parameter of $\mathrm{Ch}\setminus\Sigma_0$ with one maximum has three nondegenerate critical points, and so have the parameters near it) and $\Pi_{120}$ meets the closure of $\mathrm{Ch}$ only on the vertical axis, a hypothetical open set …". The parenthesis justifies the inclusion: nondegenerate critical points persist and no new ones appear nearby, so such a parameter has a neighbourhood with $M=1$ and is not in $\partial\Omega$. ✓

### The other change: a point of $A$ at $\infty$

- **§8.1, line 722 (new sentences).** Correct.
  - Let $\infty\in A$, $z\in\mathbb C\setminus A$, and let $T$ be a Möbius map with $\infty\notin T(A)$.
  - The map $T_0\circ T^{-1}$, with $T_0(u)=1/(z-u)$, sends $T(z)$ to $\infty$. By the centre-of-mass property of $h_{T(A)}$ and (8.1), $T_0(h_A(z))$ is the mean of the points $T_0(a_i)$.
  - As $T_0(\infty)=0$, this mean is $\frac1N\sum_{a_i\ne\infty}1/(z-a_i)=p'(z)/(Np(z))$. So $h_A(z)=z-Np(z)/p'(z)=-1/R(z)$, with $p$ as in (1.2) and $\deg p=N-1$.
- **Proof of Proposition 8.1, line 735.** Correct.
  - After the rotation, $x=-e_3$ is $z=0$, and a point of $A$ lies at $\infty$ exactly when $-x\in A$.
  - The rest of the proof uses formula (2.1) of Lemma 2.1(a), which is stated with $p=\prod_{a_i\ne\infty}(z-a_i)$ and so holds when $\infty\in A$.
  - It also uses $h_0=h_A(0)=-Np(0)/p'(0)$, which the new sentences justify in that case. $h_0\ne0$ because $p(0)\ne0$ (as $x\notin A$), and the conformal factor $\lambda(0)=2$ and the differential of the chart at $0$ are unchanged.
  - The v2 proof assumed $\infty\notin A$ after the rotation, so it did not cover $x$ with $-x\in A$. That case also follows by continuity in $x$, but the paper did not say so, and I did not flag it in my v2 audit. Revision 1 covers it directly.
- **Numerical check.** `code_audit1_v2/check_inf.py` puts one point of $A$ at the north pole. It compares $X_A(x)$ with $\frac N2P_x(y)/(1-x\cdot y)$, where $y=h_A(x)$ is computed from $h_A(z)=z-Np(z)/p'(z)$ with $\deg p=N-1$, for $N=3,4,5$:
  - 900 random $x$: maximal relative error $1.1\cdot10^{-13}$;
  - 900 configurations at $x=-e_3$, that is, with $-x\in A$: maximal relative error $2.9\cdot10^{-15}$.
- **Optional O5 (not required).** The unchanged next sentence reads "Its fixed points are the points of $A$: for $z\in\C$ we have $h_A(z)=z$ if and only if $p(z)=0$, and $h_A(\infty)\ne\infty$ because $\deg(Np-zp')\le N-1=\deg p'$".
  - It is proved in the standing chart of §8.1, "written in a chart with $\infty\notin A$". The statement does not depend on the chart, so nothing is wrong.
  - Right after "So this formula holds in every chart", a reader may apply the last clause to a chart with $\infty\in A$, where $h_A(\infty)=\infty$.
  - Possible wording: "Its fixed points are the points of $A$: in a chart with $\infty\notin A$, for $z\in\C$ we have …".

### Nothing else changed; build

- The full diff of revision 1 against the audited v2 has exactly seven changed places: my five and the two above. `REVISIONS.md` (§ "Version 2, revision 1") lists the same seven, with the same texts.
- The `main.aux` label tables of my v2 and revision-1 builds have the same 93 labels with the same numbers. The new proof is unnumbered, and only page numbers moved.
- Build: three pdflatex passes on a copy of `main.tex` in /tmp.
  - The output is 34 pages.
  - `main.log` has 0 warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The extracted text of the build is identical to that of the committed `main.pdf`.
- Metadata and hygiene:
  - pdfinfo gives Author "Curated by Paata Ivanisvili" and empty Creator and Producer; the `\author` line is unchanged.
  - The acknowledgment is unchanged (identical in v1, v2 and revision 1).
  - There are no auxiliary files in the paper folder.
  - In this report, line 196 of Check 6 now describes the acknowledgment instead of quoting it, so that the report itself names no products, as the writing rule of `targets/ROLES.md` requires.
