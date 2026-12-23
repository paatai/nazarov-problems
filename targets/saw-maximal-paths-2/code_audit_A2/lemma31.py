# Curated by Paata Ivanisvili
# Hostile audit A of saw-maximal-paths-2, part 2: Lemma 3.1, all local pictures around the site o.
# The eight sites around o in cyclic order: 0,2,4,6 are the neighbours of o, 1,3,5,7 the diagonal sites.  A picture: which of the eight
# sites belong to the path, and which of the eight steps between consecutive sites belong to it.  Every site of the path is an inner
# site, so it has two steps; a neighbour of o has one further neighbour (outside the picture), a diagonal site has two.
# o is open, not on the path; its four neighbours are open; diagonal sites that are not on the path may be open or closed.
from itertools import product
pictures = bad = full = 0
for on in product((0, 1), repeat=8):
    if not any(on[i] for i in (0, 2, 4, 6)):
        continue
    for ed in product((0, 1), repeat=8):              # ed[i]: step between i and i+1
        if any(ed[i] and not (on[i] and on[(i + 1) % 8]) for i in range(8)):
            continue
        deg = [ed[i] + ed[i - 1] for i in range(8)]
        if any(on[i] and not (2 - (1 if i % 2 == 0 else 2) <= deg[i] <= 2) for i in range(8)):
            continue
        # bump with o in its support: a step {neighbour a, diagonal d} whose opposite side {o, b} is free, b the other neighbour next to d
        # free turn at the diagonal site d with d* = o: both steps at d are present
        local = False
        for d in (1, 3, 5, 7):
            a, b = d - 1, (d + 1) % 8
            if ed[a] and ed[d]:
                local = True
            if (ed[a] and not on[b]) or (ed[d] and not on[a]):
                local = True
        if local:
            continue
        pictures += 1
        if all(on[i] for i in (0, 2, 4, 6)):
            full += 1
        else:
            bad += 1
print(f"Lemma 3.1: {pictures} local pictures without bump and free turn at o; all four neighbours on the path in {full}, not in {bad}")
