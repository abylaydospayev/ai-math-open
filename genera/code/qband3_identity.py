# Band identity A4_N for N = 3 bands (ranks 1..M1 | M1+1..M2 | M2+1..N):
# sum_{|J|=k} prod_p g_p^{|J cap B_p|} tau^{sum J - k(k+1)/2} = sum_{d} prod_p phi_{p,d_p} [M1,d1][M2-d1,d2][N-d1-d2,d3],
# phi_{p,n} = prod_{i<n}(g_p - g_{p+1} tau^i), g_4 = 0.
import sympy as sp, itertools
t=sp.symbols('tau'); g=sp.symbols('g1:4')
def qb(n,k):
    if k<0 or k>n: return 0
    r=1
    for i in range(k): r*=(1-t**(n-i))/(1-t**(i+1))
    return sp.cancel(r)
G=list(g)+[0]
phi=lambda p,n: sp.prod([G[p]-G[p+1]*t**i for i in range(n)])
ok=True
for N in range(0,6):
  for M1 in range(N+1):
    for M2 in range(M1,N+1):
      band=lambda r: 0 if r<=M1 else (1 if r<=M2 else 2)
      for k in range(N+1):
        L=sum(sp.prod([g[band(r)] for r in J])*t**(sum(J)-k*(k+1)//2) for J in itertools.combinations(range(1,N+1),k))
        R=sum(phi(0,d1)*phi(1,d2)*phi(2,k-d1-d2)*qb(M1,d1)*qb(M2-d1,d2)*qb(N-d1-d2,k-d1-d2) for d1 in range(k+1) for d2 in range(k+1-d1))
        if sp.simplify(sp.expand(L-R))!=0: ok=False; print('fail',N,M1,M2,k)
print('A4_3 holds for N<=5:',ok)
