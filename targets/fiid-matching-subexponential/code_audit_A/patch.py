# Curated by Paata Ivanisvili
# Hostile audit A of N196: write the ball B(o,R) of a graph of graphs.py in the format read by ge.hpp.
import sys
from graphs import GRAPHS, ball


def write(name, R, fn, vmax=4000):
    G = GRAPHS[name](); o, nb = G
    while True:
        L, dist = ball(G, R)
        if len(L) <= vmax: break
        R -= 1
    idx = {v: i for i, v in enumerate(L)}; d = len(nb(o))
    with open(fn, "w") as f:
        f.write(f"{len(L)} {d}\n")
        for v in L: f.write(" ".join([str(dist[v])] + [str(idx.get(w, -1)) for w in nb(v)]) + "\n")
    return len(L), d, R


if __name__ == "__main__":
    print(write(sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4000))
