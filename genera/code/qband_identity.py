# Band identity at tau != 1: for 0<=M<=N,
# sum_j g1^j g2^(k-j) tau^((k-j)(M-j)) [M,j][N-M,k-j] =?= sum_{k1} phi_{k1} [M,k1][N-k1,k-k1],
# guess phi_{k1} = g2^(k-k1) prod_{i<k1} (g1 - g2 tau^i)
import sympy as sp
t,g1,g2=sp.symbols('tau g1 g2')
def qb(n,k):
    if k<0 or k>n: return 0
    r=1
    for i in range(k): r*= (1-t**(n-i))/(1-t**(i+1))
    return sp.cancel(r)
ok=True
for N in range(0,7):
  for M in range(0,N+1):
    for k in range(0,N+1):
      L=sum(g1**j*g2**(k-j)*t**((k-j)*(M-j))*qb(M,j)*qb(N-M,k-j) for j in range(k+1))
      R=sum(g2**(k-k1)*sp.prod([g1-g2*t**i for i in range(k1)])*qb(M,k1)*qb(N-k1,k-k1) for k1 in range(k+1))
      if sp.simplify(L-R)!=0: ok=False; print('fail',N,M,k)
print('band identity holds N<=6:',ok)
