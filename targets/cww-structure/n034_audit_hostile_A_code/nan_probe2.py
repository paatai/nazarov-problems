# Curated by Paata Ivanisvili
"""Audit: every call x.lower(), x.upper() in cert_zones.py is replaced (syntax tree) by a function that records non-finite arguments."""
import ast,sys,collections
from flint import arb
cnt=collections.Counter()
def _lo(x):
    if isinstance(x,arb) and not x.is_finite(): cnt[('lower',sys._getframe(1).f_code.co_name,sys._getframe(1).f_lineno)]+=1
    return x.lower()
def _up(x):
    if isinstance(x,arb) and not x.is_finite(): cnt[('upper',sys._getframe(1).f_code.co_name,sys._getframe(1).f_lineno)]+=1
    return x.upper()
class T(ast.NodeTransformer):
    n=0
    def visit_Call(s,c):
        s.generic_visit(c)
        if isinstance(c.func,ast.Attribute) and c.func.attr in('lower','upper') and not c.args:
            T.n+=1; return ast.copy_location(ast.Call(func=ast.Name(id='_lo' if c.func.attr=='lower' else '_up',ctx=ast.Load()),args=[c.func.value],keywords=[]),c)
        return c
for fn in ('cert_zones_fixed.py',):
    tree=T().visit(ast.parse(open(fn).read())); ast.fix_missing_locations(tree)
    g={'__name__':'probe','_lo':_lo,'_up':_up}; exec(compile(tree,fn,'exec'),g); print('replaced calls',T.n); r=g['main']()
print('non-finite arguments of lower/upper:',dict(cnt))
