# Curated by Paata Ivanisvili
"""production driver: python3 prod.py <seconds> n1 n2 ...   works through the dimensions (side jobs first), runs check_cover when a cover is complete.
exit code 3 = work left, 0 = everything finished"""
import sys, os, json, time, io, contextlib
import cover, check_cover
D = cover.DATA


def status(n):
    f = os.path.join(D, 'check_n%d.txt' % n)
    if os.path.exists(f) and 'THEOREM n=%d: OK' % n in open(f).read(): return 'proved'
    f = os.path.join(D, 'n%d_state.json' % n)
    if not os.path.exists(f): return 'new'
    S = json.load(open(f)); return 'todo' if S['todo'] else ('stuck' if S.get('stuck') else 'covered')


if __name__ == '__main__':
    T = float(sys.argv[1]); t0 = time.time(); left = False
    if not os.environ.get('NOSIDE'): cover.side_jobs(tmax=min(200, T / 2))
    for n in [int(z) for z in sys.argv[2:]]:
        st = status(n)
        if st in ('proved', 'stuck') or os.path.exists(os.path.join(D, 'check_n%d.txt' % n)): continue
        rem = T - (time.time() - t0)
        if rem < 25: left = True; break
        if st in ('new', 'todo'):
            if cover.main(n, rem) > 0: left = True; break
            if status(n) == 'stuck': print('n', n, 'STUCK boxes', flush=True); continue
        rem = T - (time.time() - t0)
        if rem < 40: left = True; break
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): check_cover.main(n)
        open(os.path.join(D, 'check_n%d.txt' % n), 'w').write('Curated by Paata Ivanisvili\n' + time.strftime('%Y-%m-%d %H:%M:%S UTC ') + '\n' + buf.getvalue()); print(buf.getvalue(), flush=True)
    sys.exit(3 if left else 0)
