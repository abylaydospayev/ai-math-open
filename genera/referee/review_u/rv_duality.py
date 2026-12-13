# Independent check of A1: L_{ASEP(1,tau)} D(., x)(eta) = L^{(k)}_{ASEP(p,q)} D(eta, .)(x) on a closed segment,
# D(eta,x) = prod_i (1 - eta(x_i)) tau^{P_{x_i}(eta)}, P_x = #particles strictly right of x. Symbolic tau.
import itertools, sympy as sp
tau = sp.symbols('tau')
def D(eta, x):
    r = sp.Integer(1)
    for xi in x:
        if eta[xi]: return sp.Integer(0)
        r *= tau**sum(eta[xi+1:])
    return r
def check(L, k, p, q):
    bad = 0
    for eta in itertools.product((0, 1), repeat=L):
        for x in itertools.combinations(range(L), k):
            lhs = 0
            for z in range(L-1):
                if eta[z] == 1 and eta[z+1] == 0: r = 1
                elif eta[z] == 0 and eta[z+1] == 1: r = tau
                else: continue
                e2 = list(eta); e2[z], e2[z+1] = e2[z+1], e2[z]
                lhs += r*(D(e2, x) - D(eta, x))
            rhs = 0; xs = set(x)
            for i, xi in enumerate(x):
                for step, rate in ((1, p), (-1, q)):
                    y = xi + step
                    if 0 <= y < L and y not in xs:
                        x2 = tuple(sorted(xs - {xi} | {y}))
                        rhs += rate*(D(eta, x2) - D(eta, x))
            if sp.expand(lhs - rhs) != 0: bad += 1
    return bad
for L, k in [(4,1),(5,1),(5,2),(5,3),(6,2)]:
    print('L=%d k=%d  dual ASEP(tau,1): mismatches=%d   corrupted dual ASEP(1,tau): mismatches=%d'
          % (L, k, check(L, k, tau, 1), check(L, k, 1, tau)))
