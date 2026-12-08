"""Hostile audit C. Does the rigidity of the staircase region V_{J,J} survive a few holes?  For V_{J,J} and for a square
box of comparable size (source at a corner), close h random sites (never the source), and compute with longest.c the
longest length L and the counts N_L, N_{L-1}, N_{L-2} and |S_n| (distinct n-prefixes of longest paths).
Usage: python3 holes_experiment.py J h samples seed"""
import sys, random, subprocess
from staircase_regions import staircase

def run(sites):
    inp = f"{len(sites)}\n" + "".join(f"{x} {y}\n" for x, y in sites)
    out = subprocess.run(["timeout", "120", "/tmp/hcC/longest"], input=inp, capture_output=True, text=True).stdout.strip()
    return out or "TIMEOUT"

def component_of_source(sites):
    S = set(sites); src = sites[0]; seen = {src}; st = [src]
    while st:
        x, y = st.pop()
        for w in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if w in S and w not in seen:
                seen.add(w); st.append(w)
    return [src] + [v for v in sites[1:] if v in seen]

if __name__ == "__main__":
    J, h, samples, seed = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    V = staircase(J, J)
    m = int(round(len(V) ** 0.5))
    B = [(0, 0)] + [(x, y) for x in range(m) for y in range(m) if (x, y) != (0, 0)]
    regions = [("staircase V_%d,%d" % (J, J), V)] + ([] if "nobox" in sys.argv else [("box %dx%d" % (m, m), B)])
    for name, region in regions:
        print(f"{name}: {len(region)} sites, h = {h}")
        for _ in range(samples):
            holes = set(rng.sample(region[1:], h)) if h else set()
            sites = component_of_source([v for v in region if v not in holes])
            print("   holes", sorted(holes), "->", run(sites))
