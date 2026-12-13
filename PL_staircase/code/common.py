"""Referee E: shared definitions (own code). Basis per site: 0 = empty, 1 = occupied; site 1 is the most significant
kron factor. Generator convention: M[B, A] = rate(A -> B) (columns = from)."""
import itertools
def boundary(q, r, al, ga, de, be, E, L):
    """Section 14 E1 parameters (E = e^lam). Returns (eps_-, m12_-, m21_-), (eps_+, m12_+, m21_+)."""
    a = (1 - q)/4
    dL = (ga - al + (1 - q)/2)/2; dR = (be - de - (1 - q)/2)/2
    em = a/dL; ep = -a/dR
    pm = (em, em*ga/(E*2*a*r), em*al*E*r/(2*a))
    pp = (ep, -ep*de*r**L/(2*a), -ep*be*r**(-L)/(2*a))
    return pm, pp
def c0(q, al, ga, de, be, L):
    return -(1+q)*(L-1)/2 - (al+ga+be+de)/2 - (1+q)/4 - (1-q)**2/(4*(1+q))
def generator(L, q, al, ga, de, be, E, zeros, one=1):
    """tilted generator as nested list; E = e^lam; zeros() makes a zero matrix"""
    N = 2**L; M = zeros(N)
    def occ(s, j): return (s >> (L-1-j)) & 1      # site j = 0..L-1 (site 1 = j=0)
    def flip(s, j): return s ^ (1 << (L-1-j))
    for s in range(N):
        for j in range(L-1):
            if occ(s, j) == 1 and occ(s, j+1) == 0:
                t = flip(flip(s, j), j+1); M[t, s] += one; M[s, s] -= one
            if occ(s, j) == 0 and occ(s, j+1) == 1:
                t = flip(flip(s, j), j+1); M[t, s] += q; M[s, s] -= q
        if occ(s, 0) == 0: M[flip(s, 0), s] += al*E; M[s, s] -= al
        else: M[flip(s, 0), s] += ga/E; M[s, s] -= ga
        if occ(s, L-1) == 0: M[flip(s, L-1), s] += de; M[s, s] -= de
        else: M[flip(s, L-1), s] += be; M[s, s] -= be
    return M
