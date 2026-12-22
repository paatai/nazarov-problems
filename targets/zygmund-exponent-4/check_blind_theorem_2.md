Curated by Paata Ivanisvili

# Second reading of Theorem 2 of `blind_reconstruction_A.md` (dust without the factor $A$)

Target `zygmund-exponent-4`, problem N133. 22 December 2026, 12:20 PT. Object: Section 6 of `blind_reconstruction_A.md` (md5 `3a288c9828deeab7e8e2ff7f3439a991`), which was added there after the blind proofs and is marked "one reader only; needs a second check". The reader of this file is the author of the hostile audits; both audit reports were final (12:16 PT) before he opened the blind report.

## Verdict: VALID (Theorem 2 and its Corollary). No gap, no correction.

**Statement.** *Let $E$ be dust as in `constructor_A.md`, Theorem 2 (arc $I$ of $M$ cells of length $d_1$, integer ratios $Q_j=d_j/d_{j+1}$, at most one hole of length $\le\rho_jd_j$ at an arbitrary position in each cell of length $d_j$). Assume only $M\ge4$, $\rho_j\le\frac1{64}$ and $Q_j\ge8$. Let $\mu_j$ be the measure of $I$ without the holes of the scales $d_1,\dots,d_j$; $\mu_0=|I|$, $\mu_L=\mu=|E|$. Then $\mu_j\ge(1-2\rho_j)\mu_{j-1}$, in particular $\mu>0$, and for $R\ge1$, $R(\Lambda)\le R$*
$$\log C(E,\Lambda)\le CR\Bigl(\frac1{|I|}+\sum_{j\le L}\frac{\rho_j}{\mu_j}+\sum_{j<L}\frac1{Q_j\mu_j}\Bigr)\log\frac{2R}\mu\le C\,\frac R\mu\Bigl(1+\sum_{j\le L}\rho_j+\sum_{j<L}\frac1{Q_j}\Bigr)\log\frac{2R}\mu .$$
*Corollary. If every cell of length $d_j$ in $I$ contains a hole of length at least $\kappa\rho_jd_j$ $(0<\kappa\le1)$, then $\sum_j\rho_j/\mu_j\le4/(\kappa\mu)$. If moreover $\rho_j\ge\rho>0$ for all $j$, then $\log C(E,\Lambda)\le\frac C{\kappa\rho}\,\frac R\mu\log\frac{2R}\mu$ for every number $L$ of scales.*

*Meaning.* It contains Theorem 6 and Corollary 7 of `constructor_A2.md` (there $4d_1\le\mu$ gives $M\ge4$, and $16A\ge8$).

*How much is new in the Corollary.* For sets of Cantor type with bounded ratios and holes of relative size at least $\kappa\rho$ the known bound $C\frac R\mu\log(2K)$ for unions of $K$ arcs (sheet N133) already gives the power $1$ with one logarithm: $\log K\le C\sum_j\log Q_j$ and $\log\frac{|I|}\mu\ge c\kappa\rho L$, so $\log K\le C\frac{\log\max Q_j}{\kappa\rho}\log\frac{|I|}\mu$. So the gain of the Corollary is only that the constant does not depend on the ratios. The bounds of `constructor_A.md` and `constructor_A2.md`, with the factor $A$, give nothing for such sets.

*A better consequence (two lines, from the Theorem and the first part of the Corollary).* If every cell of length $d_j$ in $I$ contains a hole of length at least $\kappa\rho_jd_j$, and $\rho_jd_j\ge d_{j+1}$ for $j<L$, then $\sum_{j<L}\frac1{Q_j\mu_j}\le\sum_{j<L}\frac{\rho_j}{\mu_j}\le\frac4{\kappa\mu}$, hence
$$\log C(E,\Lambda)\le\frac C\kappa\,\frac R\mu\log\frac{2R}\mu ,$$
with no lower bound for $\rho_j$, for any number of scales and any ratios $Q_j\ge8$. For small $\rho_j$ this is better than the bound for unions of arcs.

## Line-by-line check

**(6.1)–(6.3).** A hole of scale $j$ is *relevant* if it is not contained in the union of the coarser holes; $m^*_j$ is their number.
- Let $H$ be relevant, in the half-open cell $c$, and let $c$ meet a coarser hole; take $H'$ of the coarsest scale $k$ that meets $c$. $H'$ is relevant: otherwise a point of $H'\cap c$ lies in a hole of a scale coarser than $d_k$. $c\not\subset H'$, since $H\not\subset H'$. So $c$ contains an end point of $H'$, and different cells contain different end points. Hence $m^*_j\le\frac{\mu_{j-1}}{d_j}+2\sum_{k<j}m^*_k$. Right.
- Induction: $\mu_{k-1}\le(\frac{32}{31})^{j-k}\mu_{j-1}$, $\frac1{d_k}\le\frac{8^{-(j-k)}}{d_j}$, $4\sum_{r\ge1}(\frac4{31})^r=\frac{16}{27}$; $1+\frac{16}{27}\le2$. Right.
- Only relevant holes remove measure, at most $2\rho_j\mu_{j-1}$ at scale $j$. Right.
- $\sum_{k\le j}m^*_k\le\frac{2\mu_j}{d_j}\cdot\frac{32}{31}\cdot\frac{31}{27}=\frac{64}{27}\frac{\mu_j}{d_j}$; $\frac{\mu_j}{d_j}\ge\frac{31}8$ because $M\ge4$; $\frac8{31}\le\frac{17}{27}$. Right.

**Active indices.** $e_i\le\frac{d_{i+1}}6\le\frac{d_i}{48}$. The complement of $E_i$ is the union of the $e_i$-neighbourhoods of the relevant holes of the scales $\le i$ and of the complement of $I$: at most $\frac{3\mu_i}{d_i}$ arcs, so $|E_i|\ge\mu_i(1-\frac6{48})=\frac78\mu_i$ and $8\le n_i\le\frac{64R}{7\mu_i}\le\frac{10R}{\mu_i}$. $\sum_{j=i'}^i\frac{2e_i}{d_j}\le\frac8{21Q_i}\le\frac1{2Q_i}$. Right.

**Heavy step.** $e_{i-1}=5e_i+2\rho_id_i+2s\le(\frac5{48}+\frac1{32}+\frac1{32})d_i=\frac{d_i}6$. Exceptional measure at most $\frac{3\mu_i}{d_i}\cdot\frac{d_i}{64}=\frac{3\mu_i}{64}<\frac{|E_i|}2$. Two consecutive gaps $\le s$ would give $d_i\le2e_i+2s+\ell\le0.131\,d_i$. So a chain stays in at most two intervals of length $\ell=\rho'_id_i$, $|G_x|\le\frac{2\ell}t+2=128n_i\rho'_i+2\le Cn_i\rho'_i$, because $n_i\rho'_i>c_1$. The positions next to the chain lie in $Y$ and outside all $K_k$, so in $E_i$. Right.

**Light step.** By (6.2) $\mu_i\ge(1-2\eta)\mu_h\ge\frac12\mu_h$. $|U^*|\le\sum_jm^*_j\rho'_jd_j\le2\mu_h\eta\le4\mu_i\eta$, so $n_i|U^*|\le4c_1\mu_i$. Coarser holes: $\frac{3\mu_h}{d_h}\cdot\frac{d_{h+1}}{16}\le\frac3{64}\mu_i$, or $\frac{d_1}{16}\le\frac{\mu_0}{64}\le\frac{\mu_i}{32}$ for $h=0$. The sum is at most $0.051\,\mu_i<\frac7{16}\mu_i$. Isolated points: $|K|\le16c_1T<\frac T2$; probability $\frac{2|K|}{lT}$; $\frac DT\le l<\frac{2D}T+1$; sum of $\frac1l$ at most $3$; at most $\frac{n_iT}{d_j}+3$ intervals per scale; $\frac{d_j}T\le16n_i$; total $2(6+18\cdot16)n_i\eta=588\,n_i\eta\le0.49$. Right. The number of scales in the block does not enter.

**Sum.** Heavy: $n_i\rho'_i\le\frac{10R}{\mu_i}(\rho_i+\frac1{3Q_i})$. Light, $h\ge1$: minimality of $h$ gives $1<\frac{10R}{c_1\mu_i}\bigl(\sum_{j=h}^i\rho_j+\frac1{2Q_i}\bigr)$, and $\mu_i\ge\frac12\mu_j$ for $h\le j\le i$; every $j$ occurs at most twice. The arc left has length at least $\frac{11}{12}|I|$; its cost $C\frac R{|I|}\log\frac{2R}\mu$ also pays for the last light step. Right.

**Corollary.** For $j\ge2$ at least $\frac{\mu_{j-1}}{d_j}-2\cdot\frac{3\mu_{j-1}}{d_{j-1}}\ge\frac{\mu_{j-1}}{4d_j}$ cells of length $d_j$ are free of coarser holes. So $\mu_{j-1}-\mu_j\ge\frac\kappa4\rho_j\mu_{j-1}$, $\frac{\rho_j}{\mu_j}\le\frac4\kappa\bigl(\frac1{\mu_j}-\frac1{\mu_{j-1}}\bigr)$, and the sum telescopes. $\sum_{j<L}\frac1{Q_j\mu_j}\le\frac1{8\rho}\sum_j\frac{\rho_j}{\mu_j}$. Right.

The basis (Section 4 of the blind report: heavy and light steps, the claim on isolated points) was read in full as well: right. It uses (F1), Turán's lemma and its Statement C only.

## Own test (evidence only)

`code_audit_A2/relevant_holes.py`, exact integers, 160 sets with 2 to 5 scales and up to 16384 cells, holes at random places, at cell walls and across the end points of coarser holes: (6.1), (6.2), (6.3) and the inequality behind the Corollary hold at all 559 levels. Largest values: $1.03$ (bound $2$), $1.03$ (bound $2$), $1.27$ (bound $3$), $1.12$ (bound $4$).

## Wording that is safe

"The factor $|I|/\mu$ is not needed" and "if in addition every cell contains a hole of length at least $\kappa\rho_jd_j$ and $\rho_jd_j\ge d_{j+1}$, then the power $1$ holds up to one logarithm, with a constant that depends on $\kappa$ only, for any number of scales". Not safe: to call the case of bounded ratios and holes of fixed relative size new without the remark on unions of arcs. Not covered: $\rho_j>\frac1{64}$, or ratios below $8$ (for small holes and all ratios see `theorem_X.md`, there with the factor $A$).
