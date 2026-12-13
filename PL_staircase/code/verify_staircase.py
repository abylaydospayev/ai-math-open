"""Coordinator's own check: P_L (rate factor of det M_L, from review_E/jq_fast_*.pkl) vs the Corteel-Williams
staircase tableaux partition function Z_L(alpha,beta,gamma,delta; q, u=1). Own enumeration from the definition:
shape (L, L-1, ..., 1), rows top to bottom, the diagonal box is the last box of each row and the bottom of its column.
 1. diagonal boxes nonempty; 2. boxes left of a beta/delta (same row) are empty; 3. boxes above an alpha/gamma
 (same column) are empty. Empty boxes: left of beta -> u, left of delta -> q; otherwise by the nearest letter below
 in the column: alpha/delta -> u, beta/gamma -> q.  u = 1.
Z is accumulated as {q-exponent: integer} at integer rate points, so everything is exact."""
import sys, pickle, sympy as sp
from fractions import Fraction

def Z(L, rates):
    a, b, g, d = rates
    val = {'a': a, 'b': b, 'g': g, 'd': d}
    out = {}
    rows = [L - i for i in range(L)]           # row i has L-i boxes, columns 0..L-i-1
    col_below = [None] * L                      # nearest letter below in each column
    def row(i, k, j, blocked, w, qe):           # row i, processing column j right to left
        if j < 0:
            if i == 0:
                out[qe] = out.get(qe, 0) + w
            else:
                row(i - 1, rows[i - 1], rows[i - 1] - 1, None, w, qe)
            return
        diag = (j == rows[i] - 1)
        below = col_below[j]
        # empty choice
        if not diag:
            if blocked is not None:
                e = 0 if blocked == 'b' else 1
            else:
                e = 0 if below in ('a', 'd') else 1
            if blocked is not None or below is not None:
                row(i, k, j - 1, blocked, w, qe + e)
        if blocked is not None or below in ('a', 'g'):
            return
        for s in 'abgd':
            old = col_below[j]; col_below[j] = s
            row(i, k, j - 1, s if s in 'bd' else None, w * val[s], qe)
            col_below[j] = old
    row(L - 1, rows[L - 1], rows[L - 1] - 1, None, 1, 0)
    return out

def P_from_pkl(L, rv):
    s = pickle.load(open(f'../../paper_dgz/segment/review_E/jq_fast_L{L}_{rv}.pkl', 'rb'))['det']
    D = sp.sympify(s, locals={n: sp.Symbol(n) for n in ['alpha', 'beta', 'gamma', 'delta', 'r']})
    num, den = sp.fraction(sp.factor(D))
    S = {x.name: x for x in D.free_symbols}
    P = [f for f, m in sp.factor_list(num)[1] if S['alpha'] in f.free_symbols][0]
    return P, S

if __name__ == '__main__':
    L = int(sys.argv[1]); rv = sys.argv[2]           # rv: 'sym' or e.g. '1_2'
    pts = [(2, 3, 1, 5), (1, 4, 3, 2), (3, 1, 2, 1)]
    P, S = P_from_pkl(L, rv)
    rvals = [sp.Rational(3, 7), sp.Rational(5, 2)] if rv == 'sym' else [sp.Rational(*map(int, rv.split('_')))]
    ok = True
    for p in pts:
        z = Z(L, p)
        for rr in rvals:
            zq = sum(sp.Integer(c) * (rr**2)**e for e, c in z.items())
            sub = {S['alpha']: p[0], S['beta']: p[1], S['gamma']: p[2], S['delta']: p[3]}
            if 'r' in S: sub[S['r']] = rr
            pv = sp.nsimplify(P.subs(sub))
            ratio = sp.nsimplify(zq / pv)
            print(L, rv, p, rr, 'Z/P =', ratio, flush=True)
            ok &= (ratio == 1)
    print('ALL EQUAL' if ok else 'MISMATCH')
