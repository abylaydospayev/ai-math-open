# Extra corruption test for A7 (the swapped-argument variant turned out to be another true identity).
import itertools, sympy as sp
exec(open('rv_identities.py', encoding='utf-8').read().split('# ---------- A7')[0])
def qmac(n, r, ff):
    e = sp.symbols('e0:%d' % n); s = 0
    for C in itertools.combinations(range(n), r):
        t = sp.Integer(1)
        for c in C:
            for d in range(n):
                if d not in C: t *= ff(e[d], e[c])/(e[c]-e[d])
        s += t
    return sp.factor(sp.cancel(s))
for name, bad in [('tau^2 ab', lambda a, b: 1 + tau**2*a*b - (1+tau)*a),
                  ('(1+tau^2) a', lambda a, b: 1 + tau*a*b - (1+tau**2)*a),
                  ('2a', lambda a, b: 1 + tau*a*b - 2*a)]:
    for n, r in [(3,1),(4,2)]:
        v = qmac(n, r, bad)
        print('corrupt f (%s): n=%d r=%d sum=%s  equals [n r]_tau? %s (expected False)' % (name, n, r, v, sp.simplify(v-qbin(n,r))==0))
# swapped arguments is a genuine identity too: check n=4, r=2
sw = qmac(4, 2, lambda a, b: f(b, a)); print('swapped f, n=4 r=2:', sw, sp.simplify(sw - qbin(4,2)) == 0)
