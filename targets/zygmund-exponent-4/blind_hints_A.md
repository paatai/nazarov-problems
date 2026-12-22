Curated by Paata Ivanisvili

# Hints for a blind reconstruction, level 2 (read only after an honest attempt at level 1)

Main idea and order of the lemmas, without proofs.

1. **Gap filling (Statement D).** Let $v$ be $u$ on $G$ and $0$ elsewhere. Compare the convolution of $a$ with $v$ with $g$. By Parseval its norm is $\int|q|^2|V|^2$ with $q(z)=\sum a_kz^k$ and $V$ an exponential sum with $N$ terms. On which set is $|q|^2\ge\frac12$, and how large is it? Use (F2) for $V$ there.
2. **Relation.** Take one relation of order $n=\lfloor8R/\mu\rfloor$ between the shifts $f(\cdot+kt)$, $0\le k\le n$, from a set $B\supset E$ with $|\bigcap_k(B-kt)|\ge\mu/2$, via (F1). Choose $t\asymp d_r/(An)$ for the scale $d_r$.
3. **Order of the scales.** Fill the holes from the finest scale to the coarsest. At the scale $d_r$ the finer holes are already filled, so only coarser structure is lost under the $n$ shifts. But finer holes that lie close to a coarser hole cannot be filled before it: attach a hole of scale $d_j$ to a coarser cluster if their distance is at most $d_j/4$. Show that the attached parts stay within $O(d_{r+1})$ of the root hole of scale $d_r$, that at most two holes of one scale can be linked, and that the points around a root hole at distances of order $d_r/100$ belong to no coarser cluster.
4. **Counting.** A cluster with root scale $d_r$ meets at most about $An(\rho_r+1/Q_r)+2$ positions of the progression $x+\mathbb Zt$; the positions around it are known. Apply 1 and integrate over $x$.
5. **End.** An arc of measure $\ge\mu/2$ remains; use (F3).
6. **Statement C.** Apply 1 with $G=G_x$; why do the positions in $\partial G_x$ lie in $E$?
