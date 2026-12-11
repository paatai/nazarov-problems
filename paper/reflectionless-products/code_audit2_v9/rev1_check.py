# Audit 2 (paper v9, revision 1): R1-R4 applied verbatim? (new string once, old string absent)
import sys
sys.argv = [sys.argv[0], '/dev/null']
src = open('/workspace/paper/reflectionless-products/code_audit2_v9/apply_fixes_check.py', encoding='utf-8').read()
ns = {}
exec(src.split('text = open')[0], ns)
text = open('/workspace/paper/reflectionless-products/main.tex', encoding='utf-8').read()
ok = True
for name, old, new in ns['FIXES']:
    n_new, n_old = text.count(new), text.count(old)
    applied = n_new == 1 and (n_old == 0 or old in new)
    if old in new:
        applied = n_new == 1 and n_old == 1
    print(f"{name}: new occurs {n_new}, old occurs {n_old} -> {'APPLIED VERBATIM' if applied else 'NOT APPLIED'}")
    ok &= applied
print("ALL APPLIED VERBATIM" if ok else "SOME FIX NOT APPLIED")
