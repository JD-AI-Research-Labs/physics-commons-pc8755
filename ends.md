# Arbitrary bounded boundary heights on rectangles at the free-fermion point

Fix $a=b=1,c=\sqrt2$. Take rectangular grids of face centers $0\le i\le W$, $0\le t\le T$, converging after rescaling to an axis-parallel rectangle of fixed positive side lengths. The only hypothesis on the boundary heights is admissibility and a uniform bound. Then the **centered limit is the Dirichlet GFF with variance parameter $4/\pi$**, for the tests and off-diagonal correlations in [the decomposition](split.md).

More precisely, rescale each boundary row or column linearly to $[0,1]$. Along any subsequence with weak-* limits in $L^\infty$ of the four boundary profiles, the uncentered limit has the deterministic harmonic mean with these traces. Use piecewise constant extensions, one site per interval of mesh size $1/W$ or $1/T$. The choice of left or right endpoint, or instead piecewise linear interpolation, gives the same limits.

## 1. Bottom edge of a strip with alternating vertical sides

First impose the synchronized alternating left and right sides of [rows](rows.md) with $e_0=0$ and $T=2m$. The initial and final rows $P,Q$ may be different. We prove that the trace on the bottom edge is the weak-* limit of the initial profile. The key is to test the **whole row** by low-frequency statistics of the particles, giving estimates all the way to transfer time zero.

Write $X$ for the set of occupied indices on row $2r$, $0\le r\le m$, and
$$
          S_k(r)=\sum_{i\in X}\cos(k x_i),\qquad
          x_i=(i-\tfrac12)\pi/W
$$
for a fixed positive integer $k$. We claim that for every sequence $r/W\to0$,
$$
          E S_k(r)-S_k(0)\longrightarrow0,\qquad
          \operatorname{Var} S_k(r)\longrightarrow0 .             \tag{E3}
$$

Use the orthogonal spectral basis $V$, diagonal matrix $\Lambda$ of eigenvalues $\lambda_i$, and rank $n=W/2+O(1)$ from [rows §§2–4](rows.md). In this basis put
$$
       C=V^t\operatorname{diag}(\cos(k x_i))V,\qquad
       J=\operatorname{diag}(I_n,0).
$$
The matrix $C$ has norm at most one and bandwidth $k$. Indeed the cosine product shifts frequencies $i-1/2$ by $\pm k$. Negative frequencies reflect by evenness and frequencies past $W$ reflect with a minus sign, since $\cos((2W-\alpha)x_j)=-\cos(\alpha x_j)$.

Let $B=Z_{m/2}(P)$ and $B'=Z_{m/2}(Q)$ denote the interpolation matrices after balanced damping, allowing a real exponent $m/2$. In spectral coordinates set
$$
   \mathcal P=\binom{I}{B} (I+(B')^t B)^{-1} (I,(B')^t).
$$
The inverse has uniformly bounded operator norm by [the overlap estimate](overlap.md). When $P=Q$ this bound is immediate. The same derivation as (F2) and the generating determinant in [rows §4](rows.md), with $Q$ used at the top, gives the spectral correlation kernel at row $2r$ as
$$
         \mathcal P_r=\Lambda^{r-m/2}\mathcal P\Lambda^{m/2-r}.
$$
Indeed the span on the initial side is advanced by the first diagonal factor from the balanced span, while the top span is advanced by its inverse. Each basis change cancels with the inverse overlap. This is purely a matrix identity and requires no process defined at noninteger times.

Consequently, for $C_r=\Lambda^{m/2-r} C\Lambda^{r-m/2}$,
$$
 E S_k(r)=\operatorname{Tr}(\mathcal P C_r),\qquad
 \operatorname{Var} S_k(r)
   =\operatorname{Tr}(\mathcal P C_r(I-\mathcal P)C_r).             \tag{E4}
$$
These are the first two logarithmic derivatives of the generating determinant with diagonal entries $e^{z\cos(kx_i)}-1$. There is no self-adjointness requirement.

## 2. Uniformity at time zero

Put $u_i=\log\lambda_i$, $d_i=W|u_i-u_n|$. Since $(\log\cot^2(\theta/2))'=-2/\sin\theta$, one has $d_i\ge2\pi|i-n|$. The subexponential estimate (F3) of [rows](rows.md) and $m/W$ bounded below by a positive constant imply for some $c_0>0$
$$
    |B_{a-n,b}|+|B'_{a-n,b}|
          \le C_* e^{-c_0(d_a+d_b)}\qquad(b\le n<a).
$$
Indeed the damping is exactly $\exp[-m(d_a+d_b)/(2W)]$. By the bounded inverse estimate the matrix $F=\mathcal P-J$ satisfies
$$
               |F_{ij}|\le C_*'e^{-c_0(d_i+d_j)}.                 \tag{E5}
$$
To check the first block set $A=(B')^tB$ and use
$(I+A)^{-1}-I=-A+A(I+A)^{-1}A$.
The corresponding rows and columns of $A$ have exponentially small norms. For the other blocks multiply the identity plus this difference by $B$ or $(B')^t$ as appropriate.

For every fixed integer $q$ and every $\eta>0$,
$$
      W|u_i-u_j|\le C_{\eta,q}+\eta d_i
                          \quad\text{if }|i-j|\le q.             \tag{E6}
$$
Indeed the derivative bound on a central fraction of indices gives the constant there. Uniformly up to either end the difference $|u_i-u_j|$ remains bounded in terms of $q$ by the explicit cotangents at half-grid angles. Thus the $\eta d_i$ term suffices near the endpoints, with the remaining compact angular interval handled by the derivative estimate. Equivalently, on any sequence with $i/W\to0$ or $1$ the ratio $|u_i-u_j|/|u_i-u_n|$ tends to zero.

Expand (E4) in $J+F$. Terms containing only $J$ and $I$ are independent of $r$ because both commute with $\Lambda$. In every other trace there is at least one $F$. For one $F$ the closed index string includes at most two shifts of size $k$ from an endpoint of that $F$. For two $F$'s each $C_r$ is adjacent to an $F$. Thus (E6) with $q=2k$ and $m/W$ bounded above allows all powers from the one or two $C_r$ entries to be absorbed in half the exponent in (E5), by taking $\eta$ sufficiently small. In particular every sum is dominated by a summable array in the offsets of the $F$ indices from $n$, uniformly for $0\le r\le m$. At fixed offsets the nonzero entries of $C_r$ differ from those of $C_0$ by $o(1)$ when $r/W\to0$, since the logarithmic eigenvalue differences are $O_k(1/W)$ there. Dominated convergence applied to the differences of the traces proves (E3), since the configuration at $r=0$ is deterministic.

## 3. Identifying the whole bottom trace

Normalize the width to one, with limiting height $\tau>0$. Write $\lambda$ for the weak-* limit of the bottom profile along the chosen subsequence and $U$ for the random bottom trace of $H$ in [the decomposition](split.md). For $1\le k<W$ define
$$
     Y_k(r)=\frac1W\sum_{j=1}^{W-1}
         \sin(k\pi j/W)\,h(j,2r).
$$
By summation by parts,
$$
        S_k(r)-S_k(0)=W\sin(k\pi/(2W))(Y_k(r)-Y_k(0)).
$$
Indeed the endpoint heights are the same on every even row and consecutive cosine weights differ by $2\sin(k\pi j/W)\sin(k\pi/(2W))$. Thus (E3) applies to $Y_k$ as well.

Fix $0<y<\tau$ and take $2r/W\to y$. Locally uniform convergence of the means gives the limit
$$
       \lim E Y_k(r)=\int_0^1\sin(k\pi x) E H(x,y)\,dx .
$$
The discarded end pieces cost at most a constant times their length, by the maximum bound on the means (Lemma 4.2 of [the convergence preprint](https://arxiv.org/pdf/2610.07454)). As $y\downarrow0$, (E3) and bounded trace convergence show
$$
         \int_0^1\sin(k\pi x)(EU(x)-\lambda(x))\,dx=0.
$$
Here and below (E3) applies to the iterated limit by a diagonal choice of meshes at successively smaller positive $y$. Completeness of the sine basis gives $EU=\lambda$ almost everywhere.

For variance use just $k=1$. Take two disjoint closed intervals $A,B$ in $(0,1)$ at positive distance apart. By association every summand of the variance is nonnegative. Keeping only pairs in $A\times B$ and passing to the limit at fixed $y$ therefore gives
$$
  \liminf \operatorname{Var}Y_1(r)
    \ \ge\int_{A\times B}\sin(\pi x)\sin(\pi x')
            \operatorname{Cov}\big(H(x,y),H(x',y)\big)\,dx\,dx'.
$$
We used off-diagonal convergence and dropped a nonnegative Dirichlet Green term. As $y\downarrow0$ the left bound tends to zero by (E3) and the covariance on the right converges almost everywhere to the corresponding trace covariance. This covariance is bounded and nonnegative almost everywhere by [the zoom argument](zoom.md). Exhausting pairs of disjoint intervals gives $\operatorname{Cov}(U(x),U(x'))=0$ almost everywhere on the square. Hence every integral of $U$ against a bounded test has zero variance, by Fubini. A countable determining family now shows $U=\lambda$ almost surely as a boundary function. In particular no passage of near-diagonal correlation asymptotics up to the corners was needed.

## 4. Removing all side assumptions

For a given bottom side arrange the parity convention by adding a constant zero or one so that the bottom-left height is even. Pass to a subsequence to keep that choice constant, and subtract it at the end. Take the largest even height $2m\le T$. If $T$ is odd, condition on row $2m$. It is bounded in absolute value by the old bound plus one, and cut interactions involve only pinned sites in the retained rectangle. We can make all comparisons below independently of this random row.

Let $K$ be a fixed integer bounding all the retained boundary heights. Choose $j$ an even integer bigger than $K+2$, and $l\in\{j,j+1\}$ with $l-j\equiv W\bmod2$. Use left and right sides $j+e_t,l+e_t$ for an upper comparison, where $e_t=t\bmod2$. If the original bottom row is $v_i$, take bottom row
$$
                     v_i^+=\max(v_i,j-i,l-W+i).
$$
This has the correct parity, unit steps and endpoints, dominates $v$ and changes at most a bounded number of sites near each corner. For the upper top row use the same maximum construction starting from any bounded checkerboard of the prescribed parity dominating $K$, with both values at most $j$. For a lower comparison use left and right sides $-j+e_t,-l+e_t$, bottom row
$$
                     v_i^-=\min(v_i,-j+i,-l+W-i),
$$
and the minimum construction at the top starting from a checkerboard of the prescribed parity no larger than $-K$ and no smaller than $-j$. These deterministic data are uniformly bounded. They are admissible for large $W$: on each individual side the Lipschitz bound holds, across adjacent sides it follows by the common corner, and opposite sides are separated by a diverging distance. They therefore extend by minimizing the boundary value plus graph distance, which preserves parity.

The common-square comparison of [even §2](even.md) bounds the original conditional law between these two laws, hence also the unconditioned law. Both bottom traces are the same deterministic $\lambda$ by §§1–3, since only a bounded number of bounded entries were changed. On any common convergent subsequence the harmonic parts at each fixed point are stochastically ordered. Indeed test the fields against a positive interior harmonic measure on a disk exhaustion in conformal coordinates as in [the decomposition](split.md), then send its Dirichlet variance to zero. Now approach the bottom along verticals at common almost-everywhere trace points. The resulting order between two copies of the deterministic value $\lambda(x)$ identifies the middle trace at almost every $x$ as claimed.

Rotate and reflect to apply this argument separately to each of the four sides. The bounded harmonic extension is determined by these traces. This proves the uncentered assertion by (S1)–(S2). For centered convergence along the whole sequence use weak-* subsequence compactness of the bounded profiles. Every such subsequence gives the same centered answer.
