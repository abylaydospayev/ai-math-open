# Independent check of CP_ASEP_PLAN steps 1-4 on small closed segments, symbolic tau.
# (1) right-regular rep of H_n(tau) built from T_w T_i = T_{ws_i} (ascent) / (1-tau)T_w + tau T_{ws_i} (descent):
#     check quadratic + braid relations, and that sum_i (R_i - 1) is the rainbow-ASEP forward generator.
# (2) P(pi_t = w) = P(pi_t = w^{-1}) for the rainbow ASEP (coefficients of t^j, j <= 5).
# (4) layout: multi-species ASEP simulated directly with classes, joint law of (Q1, -Q2) vs (N0, N0 - N_L).
import itertools, sympy as sp
tau = sp.symbols('tau'); JMAX = 5

def inv_count(w): return sum(1 for i in range(len(w)) for j in range(i+1, len(w)) if w[i] > w[j])
def rmul_Ti(w, i):  # T_w * T_i  -> dict
    ws = list(w); ws[i], ws[i+1] = ws[i+1], ws[i]; ws = tuple(ws)
    if inv_count(ws) > inv_count(w): return {ws: 1}
    return {w: 1 - tau, ws: tau}

def hecke_relations(n):
    perms = list(itertools.permutations(range(n))); idx = {w: a for a, w in enumerate(perms)}
    R = []
    for i in range(n-1):
        M = sp.zeros(len(perms))
        for w in perms:
            for v, c in rmul_Ti(w, i).items(): M[idx[v], idx[w]] += c   # column = input
        R.append(M)
    I = sp.eye(len(perms)); ok = True
    for i in range(n-1):
        ok &= (R[i]*R[i] - (1-tau)*R[i] - tau*I).expand() == sp.zeros(len(perms))
        for j in range(n-1):
            if abs(i-j) >= 2: ok &= (R[i]*R[j] - R[j]*R[i]).expand() == sp.zeros(len(perms))
            if j == i+1: ok &= (R[i]*R[j]*R[i] - R[j]*R[i]*R[j]).expand() == sp.zeros(len(perms))
    # forward generator of the rainbow ASEP: pi = site -> colour (one-line w); bond i swaps; rate 1 if w[i] < w[i+1]
    Q = sp.zeros(len(perms))
    for w in perms:
        for i in range(n-1):
            ws = list(w); ws[i], ws[i+1] = ws[i+1], ws[i]; ws = tuple(ws)
            r = 1 if w[i] < w[i+1] else tau
            Q[idx[ws], idx[w]] += r; Q[idx[w], idx[w]] -= r
    S = sum(R, sp.zeros(len(perms))) - (n-1)*I
    ok_gen = (S - Q).expand() == sp.zeros(len(perms))
    return ok, ok_gen

def evolve(state0, moves, obs):
    """Taylor coefficients of E[obs] for a chain with moves(state) -> list of (new, rate)."""
    dist = {state0: sp.Integer(1)}; out = []
    for j in range(JMAX+1):
        acc = {}
        for s, p in dist.items():
            o = obs(s); acc[o] = sp.expand(acc.get(o, 0) + p/sp.factorial(j))
        out.append(acc)
        new = {}
        for s, p in dist.items():
            for s2, r in moves(s):
                new[s2] = new.get(s2, 0) + p*r; new[s] = new.get(s, 0) - p*r
        dist = {s: sp.expand(p) for s, p in new.items() if sp.expand(p) != 0}
    return out

def swap_moves(stronger):
    def mv(s):
        res = []
        for i in range(len(s)-1):
            a, b = s[i], s[i+1]
            if a == b: continue
            s2 = list(s); s2[i], s2[i+1] = b, a
            res.append((tuple(s2), 1 if stronger(a, b) else tau))
        return res
    return mv

for n in (3, 4):
    ok, ok_gen = hecke_relations(n)
    print('n=%d Hecke relations hold: %s; sum(R_i - 1) == rainbow forward generator: %s' % (n, ok, ok_gen))
    perms = list(itertools.permutations(range(n)))
    co = evolve(tuple(range(n)), swap_moves(lambda a, b: a < b), lambda s: s)
    inv = lambda w: tuple(sorted(range(n), key=lambda c: w[c]))
    sym = all(sp.expand(co[j].get(w, 0) - co[j].get(inv(w), 0)) == 0 for j in range(JMAX+1) for w in perms)
    nontriv = any(co[j].get(w, 0) != co[j].get(inv(w), 0) for j in range(JMAX+1) for w in perms if False)
    print('n=%d  P(pi_t=w) = P(pi_t=w^-1) for all w, t^j j<=%d: %s' % (n, JMAX, sym))
    # sensitivity: the same symmetry fails if the rates are made colour-dependent in a non-Hecke way
    co_b = evolve(tuple(range(n)), lambda s: [(t2, r*(2 if min(s[i] for i in range(len(s)) if t2[i] != s[i]) == 0 else 1))
                                              for t2, r in swap_moves(lambda a, b: a < b)(s)], lambda s: s)
    symb = all(sp.expand(co_b[j].get(w, 0) - co_b[j].get(inv(w), 0)) == 0 for j in range(JMAX+1) for w in perms)
    print('n=%d  corrupted (colour 0 swaps at double rate): inversion symmetry holds? %s (expected False)' % (n, symb))

# layout check on a closed segment: sites -M+1..0 class 1, 1..L class 2, L+1..R holes (class 3 = hole = 9)
def layout(M, L, R):
    sites = list(range(-M+1, R+1))
    s0 = tuple(1 if x <= 0 else (2 if x <= L else 9) for x in sites)
    obs2 = lambda s: (sum(1 for x, c in zip(sites, s) if x >= 1 and c == 1), sum(1 for x, c in zip(sites, s) if x <= 0 and c == 2))
    lhs = evolve(s0, swap_moves(lambda a, b: a < b), obs2)
    s1 = tuple(1 if x <= 0 else 9 for x in sites)
    N = lambda s, a: sum(1 for x, c in zip(sites, s) if x > a and c == 1)
    rhs = evolve(s1, swap_moves(lambda a, b: a < b), lambda s: (N(s, 0), N(s, 0) - N(s, L)))
    ok = all(sp.expand(lhs[j].get(o, 0) - rhs[j].get(o, 0)) == 0 for j in range(JMAX+1) for o in set(lhs[j]) | set(rhs[j]))
    # sensitivity: compare with the spatially reflected one-species quantity instead
    rhs2 = evolve(s1, swap_moves(lambda a, b: a < b), lambda s: (N(s, 0), N(s, -L) - N(s, 0) - L if False else N(s, 0) - N(s, L-1) if L > 1 else N(s,0) - N(s, L) + (1 if N(s, 0) >= 2 else 0)))
    ok2 = all(sp.expand(lhs[j].get(o, 0) - rhs2[j].get(o, 0)) == 0 for j in range(JMAX+1) for o in set(lhs[j]) | set(rhs2[j]))
    return ok, ok2
for M, L, R in [(2, 1, 2), (2, 2, 2), (3, 1, 3)]:
    ok, ok2 = layout(M, L, R)
    print('layout segment sites %d..%d, L=%d: (Q1,-Q2) =_d (N0, N0-N_L) to t^%d: %s ; corrupted target matches? %s (expected False)'
          % (-M+1, R, L, JMAX, ok, ok2))
