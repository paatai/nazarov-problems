Curated by Paata Ivanisvili

# Programs for paper/centres-circumcentre-high-dimensions

| Program | Part of a proof? | What it does | Output |
|---|---|---|---|
| `four_variables.cpp` | yes (Theorem 1, Lemma 2.3 and Lemma 2.4) | proves two inequalities in four real variables for d = 8 by branch and bound; interval arithmetic with outward rounding; one file, only the standard library; about one minute | `four_variables.txt` |
| `polygons.py` | the numbers can be checked by hand | Theorem 4: the two polygons in rational arithmetic (Python 3, no packages) | `polygons.txt` |

Commands: `g++ -O2 -o four_variables four_variables.cpp && ./four_variables`; `python3 polygons.py`.
