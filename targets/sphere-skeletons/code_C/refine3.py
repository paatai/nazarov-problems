"""Refinement pass: re-process the 'failed' boxes of cover3 output files with `extra` more bisection levels
(same try_cell / split as cover3.py).  Output format as cover3.py.
usage: python3 refine3.py extra out.txt nproc file1 [file2 ...]"""
import sys, time
from multiprocessing import Pool
from cover3 import try_cell, split

if __name__ == '__main__':
    extra = int(sys.argv[1]); out = sys.argv[2]; nproc = int(sys.argv[3])
    todo = []
    for f in sys.argv[4:]:
        for line in open(f):
            s = line.split()
            if s[6] == 'failed':
                todo += [(c, None, 0) for c in split(tuple(map(float, s[:6])))]
    t0 = time.time(); level = 0
    with Pool(nproc) as pool, open(out, 'w') as fo:
        while todo and level < extra:
            nxt = []
            for cell, st, m, mg, v, hint, lev in pool.imap_unordered(try_cell, todo, chunksize=1):
                if lev < extra - 1 and st in ('failed', 'notch'):
                    nxt += [(c, hint, lev + 1) for c in split(cell)]
                    continue
                vs = ' '.join(f"{z.real!r},{z.imag!r}" for z in v)
                fo.write(' '.join(repr(float(t)) for t in cell) + f" {st} {m} {mg:.5f} {vs}\n"); fo.flush()
            print(f"refine level {level}: {len(todo)} cells, {len(nxt)} to split, {time.time() - t0:.0f}s", flush=True)
            todo = nxt; level += 1
