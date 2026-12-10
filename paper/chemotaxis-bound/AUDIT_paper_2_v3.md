# Paper audit 2 of version 3: `paper/chemotaxis-bound/`

Problem N178. Title: "On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions".

Audited files: `main.tex` md5 `3abfb3fab4e15a959fcc6e83e0390a75` (commit `b2cea8f8`, unchanged against HEAD);
working-tree `main.pdf` md5 `eecbc73da71451f0a31cb1cb1e5a8b46` (31 pages); `STATUS.md`; `code/`.
Records compared: `targets/chemotaxis-bound/AUDIT.md` (md5 `33ee4eab…`, as listed in STATUS), `audit_hostile_C.md`,
`blind_statements_C.md`, `blind_reconstruction_C.md`, `constructor_C.md`, `code_C/`, `code_hostile_C/`.
Scripts of this audit: `code_audit2_v3/rerun.sh` (reruns) and `code_audit2_v3/apply_fixes.py` (uniqueness of the Old strings,
and a build of the patched copy). No git write command was run, and no file other than these three was written in the repository.

## Verdict: PASS WITH FIXES

Section 8 (Theorem J, Proposition 8.12, Theorem I, Proposition 8.18) is correct at referee level. The build is clean, the
formalities hold, all code checksums match STATUS, and every rerun reproduces its stored output. Five small fixes are required:
a wrong DLMF equation number, one sentence of Section 1.6 that contradicts the proof of Theorem I, one numerical remark that is
not what its stored output shows, one sentence of the credits that overstates what was incorporated, and one misrounded value.
None of them affects a theorem.

## Required fixes

Each Old string occurs exactly once in `main.tex`. `apply_fixes.py` checks this, applies all five fixes to a copy in a fresh
`/tmp` directory and runs pdflatex four times: 0 errors, 0 warnings, no undefined references, no over- or underfull boxes,
no `??`, 31 pages.

**R1 (proof of Lemma 8.1, DLMF pointer).** DLMF 8.2.7 is \(\gamma^*(a,z)=\Gamma(a)^{-1}\int_0^1t^{a-1}e^{-zt}\,dt\). The
identity \(\gamma^*(a,z)=z^{-a}P(a,z)\) quoted in the text is DLMF 8.2.6 (checked on the DLMF section page; the error goes back
to fix m1 of `audit_hostile_C.md`, and STATUS repeats it).
- Old: `\cite[8.7.1 and 8.2.7]{DLMF}`
- New: `\cite[8.7.1 and 8.2.6]{DLMF}`

**R2 (Section 1.6, Proposition 8.12 is used).** Two sentences earlier, Section 1.6 names Proposition 8.12 as the ingredient
inside the annulus, and the proof of Theorem I uses it through Lemma 8.16 ("For \(a\in[a_1,1)\) and \(r_0\le1\) this is
Proposition iii"). So "neither is needed for Theorem I" is false for the proof given. (The blind's variant, Remark 8.17(e),
avoids it, but that is not the proof in the paper.)
- Old: `(Proposition~\ref{prop:iii}), and the other is false as stated (Proposition~\ref{prop:iifalse}); neither is needed for Theorem~\ref{thm:I}.`
- New: `(Proposition~\ref{prop:iii}), which is used in the proof of Theorem~\ref{thm:I}; the other is false as stated (Proposition~\ref{prop:iifalse}) and is not needed.`

**R3 (Remark 7.4(d), traceability).** The stored output `code/radial_bound/check_Fprime_out.txt` ends with
"max ratio (value/bound) over all cases: 0.21705", which is above 0.217. Its grid also covers \(x\) up to 1.5 only for
\(\gamma=100\) (8 values in \([0.6,1.5]\)). For \(\gamma=10^3\) it covers 7 values in \([r_1,1]\), for \(\gamma=10^4\) it
covers 6 values in \([r_1,0.8]\), and for every \(\gamma\) it uses 5 values of \(u\), from \(10^{-3}\) to \(10\).
- Old: `$x$ from $0.6$ to $1.5$ and $10^{-3}\le u\le10$, the computed $e^{H(x)}q_u(x,x)$ is at most $0.217$ times`
- New: `between six and eight values of $x$ in $[0.6,1.5]$ (in $[r_1,1]$ for $\gamma=10^3$ and in $[r_1,0.8]$ for $\gamma=10^4$) and five values of $u$ from $10^{-3}$ to $10$, the computed $e^{H(x)}q_u(x,x)$ is at most $0.218$ times`

**R4 (credits, Section 1.9).** Two of the thirteen changes of `audit_hostile_C.md` were not made anywhere:
- m8 asked to correct six under-rounded constants in the write-up's proof of item (ii) on \([a_2,1]\). `constructor_C.md`
  still has 54.6 and 78.6. Its timestamp, 12:15, predates the audit, 12:44.
- m9 asked to annotate part (b) of `code_C/check_F2.py`. That part is unannotated, and the file dates from 11:54.

Both concern material that the paper does not reproduce, so "all incorporated" is inaccurate, while the other eleven changes
are in the text (checked one by one: m1–m7 and m10–m13).
- Old: `required thirteen minor changes, all incorporated:`
- New: `required thirteen minor changes, all incorporated except the two that concern only material not reproduced here (the six constants and the script mentioned below):`

**R5 (proof of Proposition 8.12, rounding).** The formula gives
\(\varepsilon(400)=0.0147461\ldots\) (`hc_constants_out.txt`: 0.01474607749; `iii_constants_out.txt`: 0.01475). So
"0.0148" is a double rounding. The † bound \(\le0.015\) is unaffected.
- Old: `$\varepsilon(400)=0.0148$`
- New: `$\varepsilon(400)=0.0147$`

## Optional suggestions

1. The writer should update the files outside this audit's write permission together with R1, R3 and R5:
   - STATUS lists the DLMF pointers with "8.2.7".
   - `code/README.txt` repeats "ratio at most 0.217", "x from 0.6 to 1.5" and "eps(400) = 0.0148 (printed 0.01475)".
2. Proposition 8.18 uses \(\kappa_\gamma\), and Section 8.2 uses \(\kappa\) for a different quantity. A different letter
   would avoid the clash.
3. Section 1.5, after Theorem G ("The same order holds on every disk \(\{|x|\le r_1+K\gamma^{-1/2}\}\) … with constants
   \(e^{O(K^2)}\)") is still true. It could point forward: "(Theorem I below gives it on the whole plane with absolute
   constants)".
4. [BS] could carry its series name, "Probability and Its Applications", like [IM] and [RY] carry theirs.
5. Remark 8.17(b)'s "\((5.5+o(1))\)" is an upward rounding of 5.411 (`hc_constants_out.txt`). That is fine as an upper
   bound; "5.42" would be sharper.
6. Outside the paper: the m9 annotation of `targets/chemotaxis-bound/code_C/check_F2.py` is still missing.

## What was verified

### 1. Consistency after the change
I searched for surviving version-2 statements: the radial bound holding only near the rim, conj:F or conj:L(ii)/(iii) being
open, "Section 9/10" numbering, and `320+34`. None survives unrevised except the sentence fixed by R2.
- Theorem G and Theorem 7.13 remain, as the paper says (Remark 7.10(e): Corollary H builds on them).
- Abstract, Sections 1.5–1.9, 7.4/7.6, 10(b),(f) and 11.1–11.5 agree with Theorem I, Theorem J, Proposition 8.12 and
  Proposition 8.18.
- Version 2's conj:L(ii),(iii) are restated faithfully in Section 8.5 and Remark 11.3.

Every `\ref` resolves, and the numbering in the build `.aux` matches the numbers that STATUS uses:
- Lemma 8.1, Propositions 8.2/8.4, Remark 8.5, Lemma 8.6, Corollary 8.7, Remark 8.8, Lemmas 8.9–8.11;
- Proposition 8.12, Corollary 8.13, Lemmas 8.14–8.16, Remark 8.17, Proposition 8.18;
- Remark 7.16 and Problems 11.1–11.6.

### 2. Credits and markers (against AUDIT.md, third pass)
The record supports each statement in Section 1.9 and the marking:
- **Hostile audit.** It re-derived the steps, rechecked the constants in ball arithmetic, reran the scripts, and ran an
  independent return-part solver.
- **Blind reconstruction.**
  - Its statements R1–R6 match. It proved Propositions 8.2/8.4 and Theorem J with the same constants, and Theorem F with
    \(4/x^2+2\sqrt2/(x\sqrt u)\).
  - It proved Theorem I with \(\max\{320,4.46+3.10\gamma^{1/4}\}\) and Proposition 8.12 for \(a\in[r_1,1)\) with 570.
  - It did not reproduce 51.4 or the monotonicity, hence the † marks. It proved that (ii) is false and found the 0.1962
    error.
  - It saw the claims-only summary (AUDIT.md lines 60–71). The paper discloses this.
- **Writer's additions (‡).** There are exactly three, and each is correct:
  - Remark 7.16: Theorem I gives the delay coefficient ½.
  - Remark 8.8(a): the Gaussian limit \(1/(4\sqrt\pi)=0.14105\).
  - The paragraph after Proposition 8.18: \(-\log S\sim2\log a\) and \(\delta_a\to\frac\gamma4\log(2-r_1)\).
- **Novelty.** The index-uniform conj:F bound and the \(\gamma^{1/4}\) radial bound are new as far as we can tell; the
  mixture formula is classical ([JKB, Ch. 29], [Fe]). This matches the verdict.
- **Other passes and the 13-item list.** The one-pass marks on Proposition C and the older items are unchanged from
  version 2. The list of thirteen changes matches m1–m13, apart from R4.

### 3. Bibliography (checked against Crossref, arXiv, publisher catalogue records and the DLMF site)
- **[BMR]** Byczkowski, Małecki, Ryznar, "Hitting times of Bessel processes", Potential Anal. 38 (2013), no. 3, 753–786,
  DOI 10.1007/s11118-012-9296-7; arXiv:1009.3513 has the same title and authors. Correct.
- **[BS]** Borodin–Salminen, *Handbook of Brownian Motion — Facts and Formulae*, 2nd ed., Birkhäuser, Basel, 2002
  (Probability and Its Applications; ISBN 978-3-7643-6705-3). Correct.
- **[DLMF]** Olver, Lozier, Boisvert, Clark (eds.), *NIST Handbook of Mathematical Functions*, Cambridge University Press,
  2010. Correct. The printed handbook uses the online equation numbers.
  - Pinpoints checked on the DLMF section pages: 5.6.1 (Stirling bounds), 8.7.1, 10.25.1, 10.25.2, 10.29.4 (with
    \(\mathscr Z_\nu=e^{\nu\pi i}K_\nu\) from §10.25(ii)), 10.40.1 and 10.40.2. All are correct.
  - 8.2.7 is wrong (R1).
- **[Fe]** Feller, Vol. II, 2nd ed., Wiley, New York, 1971 (ISBN 0-471-25709-5). Correct.
  - The pinpoint Ch. XIII §1 ("Definitions. The continuity theorem") contains Theorem 1a: a measure is determined by its
    Laplace transform on an interval \((a,\infty)\). This is exactly what Lemma 8.6(d) needs.
- **[JKB]** Johnson, Kotz, Balakrishnan, *Continuous Univariate Distributions*, Vol. 2, 2nd ed., Wiley, New York, 1995
  (ISBN 978-0-471-58494-0). Correct. Chapter 29 is the noncentral \(\chi^2\) distribution.
- Style is consistent with the other entries (city only, no publisher names).

### 4. Mathematics of Section 8 (referee level; explicit constants not re-derived, per the owner directive)
- **Section 8.1.**
  - Eq. (21) and the scaling \(p_t=t^{-1}p_1(\cdot/t,\cdot/t)\).
  - Lemma 8.1: the Poisson–Gamma mixture, from 10.25.2 and 8.7.1/8.2.6.
  - Propositions 8.2 and 8.4 (Stirling, the maximum of the Gamma density, and the sup over the Poisson index), Lemma 8.3,
    and the erratum.
- **Lemma 8.6.**
  - The ODE for \(\phi(y)=y^{\mu/2}K_\mu(\sqrt{2\lambda y})\) via 10.25.1, and monotonicity via 10.29.4.
  - The martingale property via Doob's \(L^\mu\) inequality, and the Dambis–Dubins–Schwarz time change on an enlarged space.
  - The reflection bound \(g_y(h)\le(\pi h)^{-1/2}\); Helly selection plus Laplace uniqueness [Fe]; the flux bound.
- **Theorem J.**
  - The Markov property at \(s-h\), domination by the killed density, and both cases.
  - \(C_F=(1+\sqrt{2/\pi}\gamma^{-1/2})e^{-1/2}\le0.655\), and the factor 1.5271.
- **Corollary 8.7.** The scaling, (a) and (b).
- **Lemmas 8.9–8.11.**
  - The Girsanov density for diffusion coefficient \(\sqrt2\), and the ground-state bound \(V\ge-(\gamma/2+1)\).
  - The lag \(\ell=16\gamma^{-2}\) with \(\bar M\le0.0915\gamma^2\), and the pathwise-comparison tail.
- **Proposition 8.12.** Disjoint unions of lag intervals give the density bound \(\varepsilon(\gamma)\), and the replacement
  of \(1-a\) by 0.2929 is monotone. The value and the monotonicity (†) were not re-derived.
- **Corollary 8.13, Lemma 8.14 (a.e. first-passage form), Lemma 8.15 (bathtub), Lemma 8.16.** In Lemma 8.16 the
  decomposition at \(\tau_1\) with independent \(\sigma\) is correct, and so is the bound \(4C_F\gamma^{1/2}|B|\).
- **Proof of Theorem I.** Cases 1–6, with the reduction by symmetry (eq. 17) in Case 2, and the final
  \(\max\{640\pi,66.9+60.9\gamma^{1/4}\}/(2\pi)\).
- **Proposition 8.18.** Brownian scaling of \(dR=(1-\gamma/4)R^{-1}dt+\sqrt2\,d\beta\) on \((1,\infty)\), the identity
  \(p^{(\lambda\ell)}_{\lambda^2u}(\lambda x,\lambda y)=\lambda^{-1}p^{(\ell)}_u(x,y)\), the fact that paths reaching
  \(a/2\) visit \(a'\), positivity of \(\kappa_\gamma(1)\), and the contradiction with any \(c>0\) as \(a\to\infty\).
- No gap found.

### 5. Code
- **Checksums and sizes.**
  - All 14 files of `radial_bound/` and `radial_bound_indep/`, and `README.txt` (`8a1c37f3…`), match STATUS.
  - They are byte-identical to `code_C/` and `code_hostile_C/`.
  - All 63 files in `code/` are under 1 MB. The largest is `README.txt` at 20819 B, and the largest new file is
    `hc_constants_out.txt` at 10185 B. There is no `__pycache__`.
- **Reruns.** `rerun.sh` ran all of them in a fresh copy, one thread, with a 300 s limit. Each output is identical to the
  stored one:

  | Script | Time |
  | --- | --- |
  | `iii_constants` | 0.3 s |
  | `check_F2b` | 2.3 s |
  | `check_Fprime` | 0.7 s |
  | `hc_constants` | 0.3 s |
  | `hc_return_large_a` | 5.9 s |
  | `hc_return_larger_a` | 1.4 s |
  | `hc_return_part` | 221.9 s |
  | `besq_density_sup` | 1.2 s |
  | `rim_kernel` | 0.8 s |
  | `kernel_check` | 0.2 s |
  | `lemmaF_check` (\(\gamma=100\) and \(10^3\)) | 101.8 s |

  - The one difference: `iii_constants_out.txt` also contains the two RuntimeWarning lines that the original stderr wrote,
    as README says.
  - Skipped (over 5 min): `lemmaF_check.py` with `METHOD=dehoog` for \(\gamma=10^4\) (README: about 6 min). For that case
    the stored values 0.1382 and 0.1410 were compared with the paper only.
- **Traceability of Section 8.** Each printed number is either in a proof or in a stored output:
  - Lemma 8.3 (0.4100, −0.8703, 0.4189) and Theorem J (1.5271, 0.305, 1.0798, 0.655): `hc_constants`.
  - Remark 8.5 (all seven values): `check_F2b_out.txt`.
  - Remark 8.8(a): `lemmaF_out.txt`. Remark 8.8(b), 0.233: `blind_reconstruction_C.md`.
  - Lemma 8.10 (4.4079, 0.1632, 0.0915): `iii_constants` and `hc_constants`.
  - Proposition 8.12 (51.31, 51.37, 0.2929, 0.992): `iii_constants` and `hc_constants`. Its value 0.0148 is R5.
  - Lemma 8.16 (7.76, 2.62, 5.14), the Theorem I constants (66.9, 60.9, 10.7, 9.7, 640π, 980.7) and Remark 8.17(b) (5.411):
    `hc_constants`. Remark 8.17(e): the blind's report.
  - Section 11.2 and Remark 11.3: `hc_return_*` and `constructor_C.md`.
  - The `SLIP` flags in `hc_constants_out.txt` are float equalities or constants of the unreproduced proof (m8). None of
    them is printed in the paper.

### 6. Build and formalities
- **Build.** Four pdflatex passes of the unmodified `main.tex` in a fresh `/tmp` directory, and again of the patched copy:
  0 errors, 0 warnings (the only match is the `infwarerr` package banner), no undefined references, no over- or underfull
  boxes, no `??`, 31 pages.
- **Built PDF against `main.pdf`.** The pdftotext output of the built PDF is identical to that of the working-tree
  `main.pdf`. Only the embedded timestamps differ.
- **Formalities.**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is present, and pdfinfo shows Author "Curated by Paata
    Ivanisvili" with the correct Title.
  - "This work was done with Grok Bot and Cursor agents." occurs exactly once, and these are the only occurrences of
    those names.
  - No e-mail address, affiliation, URL or other company name appears. "NIST" appears only in the DLMF title.

## Confirmation of revision 1

**PASS.** Checked against commit `e492dcb8`: `main.tex` md5 `ec2d44e6c12e9cd647910256eda2deda`, equal to the working tree.
The working-tree `main.pdf` has md5 `8b65e9ffb98945129db5071f9a4bc7b1` and 31 pages.

**(a) My fixes.**
- R1, R2 and R5 are in place verbatim. Each New string occurs once and each Old string does not occur.
- R3 is in place with my grid wording verbatim and the bound 0.2171. That bound is valid, since the stored maximum is
  0.21705.
- R4 is in place in substance. The text now reads "required thirteen minor changes. Eleven are incorporated: …".
  - Six under-rounded constants (m8) were dropped from the list; the list now covers m1–m7 and m10–m13.
  - So was the annotation (m9).
  - A closing sentence names these two as concerning material that is not reproduced. That is accurate: `check_F2.py` is
    not in `code/`, and the proof in question is not in the paper.

**(b) The other changes.**
- **Proposition 8.12, monotonicity.** With \(v_*=\frac{1+r_1}2u-\sqrt2\), the exact \(u\)-derivative is
  \(4/u-0.4267767\,(0.2116812\,u-0.6436250)\).
  - The new coefficients 0.4267, 0.2116 and 0.6437 are rounded in the safe direction; the old 0.4268 and 0.2117 were not.
  - The new bound is \(-0.228\) at \(u=10\) and decreasing, so the conclusion stands.
- **κ.** The definition \(\kappa:=\gamma(1+r_1)/2\) added to Lemma 8.11 agrees with the proofs of Lemma 7.7 and Lemma 8.9.
- **New † marks** on Lemma 8.11, Lemma 8.16 and the explicit part of Proposition 8.12 match `blind_reconstruction_C.md`:
  - The blind proved only an absolute constant, 570, so that part of Proposition 8.12 correctly stays unmarked.
  - It replaced Lemma 8.11 by Markov iteration with Lemma E.
  - It replaced Lemma 8.16 by Theorem J at every level \(a\ge1\).
- **The two Section 1.9 sentences** agree with these marks and with Remark 8.17(e).

**(c) Nothing else changed.** The diff `b2cea8f8..e492dcb8` of `main.tex` touches only lines 298, 313, 315, 621, 877,
1000, 1015, 1019, 1029 and 1065 (1397 lines before and after). Every change is one of the replacements listed in STATUS.
`code/` is unchanged.

**(d) Build.** Four pdflatex passes in a fresh `/tmp` directory: 31 pages, 0 errors, 0 warnings, no undefined references,
no over- or underfull boxes, no `??`. The pdftotext output is identical to that of the working-tree `main.pdf`, which
differs only in embedded timestamps. Author, Title and the single acknowledgment are unchanged.
