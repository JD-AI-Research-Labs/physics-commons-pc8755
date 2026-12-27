# Alternating sides at the free-fermion point

In this note $a=b=1$ and $c=\sqrt2$, so $\Delta=0$. We use the notation and limiting inputs of [the decomposition](split.md). Our additional ingredients are finite-dimensional determinant identities proved here. The underlying use of exterior powers for free-fermion weights is classical. See, for instance, [Aggarwal, Borodin, Petrov and Wheeler, §2](https://storage.lpetrov.cc/papers/38-free_fermion_six.pdf#page=22) for conventions on the free-fermion relation. We do not need a formula for their boundary measures.

## 1. Statement

Consider rectangles of face centres $(i,t)$, $0\le i\le W$, $0\le t\le T$, with unit steps in lattice coordinates. After rescaling, they converge to a fixed nondegenerate axis-aligned rectangle. Take bounded admissible deterministic boundary heights. Assume that on the two vertical sides they are
$$
     j+e_t,\qquad l+e_t,\qquad e_t\in\{0,1\},\quad e_{t+1}=1-e_t .
$$
Here $j,l$ are fixed integers (pass to subsequences if necessary) of compatible parity ($W+l-j$ even), and the starting phase may vary with mesh. The bottom and top need not alternate.

Then in every limit (S1) the harmonic trace is **deterministic** on these two sides, equal respectively to $j+1/2,l+1/2$. In particular, if all four sides carry the same alternating pair $j,j+1$ and $W,T$ are even, the full uncentred limit is
$$
          j+\tfrac12+\sigma\Gamma^D,\qquad \sigma^2=4/\pi.          \tag{F1}
$$
This includes convergence on compact finite-energy tests in law and all moments and locally uniform convergence of the off-diagonal multipoint functions. The trace result also combines with [the local comparison](arcs.md) on any remaining portions of the wall.

## 2. Row transfer

First assume $T=2m$, $e_0=0$ and the top and bottom have the same height data. Row $t$ is encoded by the set of occupied indices $1\le i\le W$ at which the horizontal step is $+1$. The row count is
$$
                 n=(W+l-j)/2=W/2+O(1).
$$
All estimates below are for sufficiently large $W$, so $0<n<W$. For an upward change of $+1$ on both sides, the old and new sets $P,Q$ must satisfy
$$
          |P\cap[1,i]|-|Q\cap[1,i]|\in\{0,1\}
              \quad (0\le i\le W).
$$
This is exactly the vertical step constraint, equivalently $p_1\le q_1\le p_2\le q_2\le\cdots\le p_n\le q_n$ in increasing order. The complete square in column $i$ has weight $\sqrt2$ just when the vertical step switches sign there, i.e. at $P\triangle Q$. The row weight is therefore $2^{|Q\setminus P|}$ on interlacing pairs and zero otherwise.

Define the lower triangular $W\times W$ matrix $A$ by $A_{ip}=1$ for $i=p$, $2$ for $i>p$, and zero for $i<p$. That row weight is $\det A_{Q,P}$. Indeed if $q_1<p_1$ the first row is zero and if $q_1>p_2$ the first two columns coincide. When $q_1<p_2$ and $q_1\ge p_1$, expansion in the first row removes $q_1,p_1$ with the correct factor. When $q_1=p_2$, subtract column one from column two and expand in column two, now $(-1,0,\ldots,0)^t$. This removes $q_1$ and leaves on the remaining rows exactly the columns for $p_2,\ldots,p_n$, since columns one and two had agreed there. This proves the identity by induction starting with a singleton. A side step of $-1$ gives the transposed transition.

Thus the two-step row transfer consists of the minors of $K=A^t A$, by Cauchy–Binet. In the rest of the proof superscript $t$ on a matrix denotes transpose. If $P$ is the starting set and $E_P$ is its matrix of coordinate columns, the occupation set $X$ on row $2r$ has law proportional to
$$
      \det (K^r E_P)_{X,:}\ \det (K^{m-r} E_P)_{X,:}.               \tag{F2}
$$
The square weights here account for all interactions, since the finite-domain convention of [Averous et al., §1.2](https://arxiv.org/pdf/2610.07454) counts only complete squares. There is no weight from a vertex at which one of the four face centres is absent.

## 3. Spectral estimates uniform away from the ends

Reflecting the $W$ coordinates takes $K$ to $AA^t$, with
$$
                (AA^t+I)_{ij}=4(\min(i,j)-1/2).
$$
The inverse of the matrix with entries $\min(i,j)-1/2$ is tridiagonal with diagonal $(3,2,\ldots,2,1)$ and off-diagonal $-1$, by taking differences. Its eigenvectors are the half-step sines with angle $\theta_a=(a-1/2)\pi/W$, $1\le a\le W$. This follows by the second-difference identity with an odd reflection at the lower end and even reflection at the upper end. Reflecting back, the orthonormal eigenbasis and eigenvalues of $K$ are
$$
 V_{ia}=\sqrt{2/W}\cos((i-1/2)\theta_a),\qquad
                  \lambda_a=\cot^2(\theta_a/2).
$$
The normalization follows by summing the cosine progression at twice the angle. Let $V_0,V_1$ be its first $n$ and last $W-n$ columns. We will use the orthogonal projection $P_0=V_0 V_0^t$.

Put $x_i=(i-1/2)\pi/W$. The square matrix $E_P^t V_0$ is invertible. Indeed after removing the common factors $\sqrt{2/W}\cos(x_i/2)$ from its rows, its columns evaluate at the distinct $\cos x_i$ the polynomials
$$
             F_k(\cos x)=\frac{\cos((k+1/2)x)}{\cos(x/2)}
                  \qquad(0\le k<n).
$$
They have degrees $k$ by the cosine recurrence. Define
$$
        Z=(V_1^t E_P)(V_0^t E_P)^{-1}.
$$
For each $\eta>0$ we have
$$
            |Z_{a-n,b}|\le C_\eta e^{\eta(a-b)}
                    \qquad (a>n,\ b\le n).                       \tag{F3}
$$
The constants may depend on the uniform boundary height bound.

To show this, the starting positions have bounded discrepancy,
$$
       \left||P\cap[1,i]|-ni/W\right|\le C ,
$$
by the height rule. Hence $|\sum_{i\in P}\cos(kx_i)|\le C'(1+k)$ for integers $k\ge1$, by comparing to the constant-density integral on $(0,\pi)$ using partial summation, or by the $O(1/n)$ displacement of the ordered nodes from the uniform grid. For the polynomial
$$
 Q(z)=\prod_{i\in P}(1-2z\cos x_i+z^2)
$$
this gives uniform bounds for $Q$ and $1/Q$ on each closed disk of radius less than one. In fact the analytic logarithm vanishing at zero has expansion
$$
              -2\sum_{k\ge1}\frac{z^k}{k}\sum_{i\in P}\cos(kx_i).
$$
The row indexed by $a$ of the interpolation problem expresses $F_{a-1}$ at these nodes in the basis $F_{b-1}$, with coefficients $Z_{a-n,b}$. To compute these coefficients, use
$$
           (1+z)F_k((z+z^{-1})/2)=z^{-k}+z^{k+1}.
$$
For $d=a-1-n\ge0$ choose a polynomial $R$ of degree $2d$ with $R(z)=z^{2d}R(1/z)$, taking its coefficients through degree $d$ from $[(1+z)Q(z)]^{-1}$ and completing by symmetry. Then
$$
 z^{-(a-1)}\{1+z^{2a-1}-(1+z)Q(z)R(z)\}
$$
is a linear combination of $z^{-(b-1)}+z^b$ for $1\le b\le n$. Indeed the first $d+1$ coefficients within braces vanish and the coefficients are symmetric in degree $2a-1$. At $z=e^{ix_i}$ the term with $Q$ vanishes for $i\in P$, proving that the desired coefficients are those at degree $a-b$ within braces. Cauchy's estimate at radius $e^{-\eta/2}$ bounds the coefficient at degree $k$ of each of $(1+z)Q(z)$ and $R(z)$ by $C_\eta e^{\eta k/2}$, including the reflected part of $R$. Convolution gives (F3).

Write $\Lambda_0,\Lambda_1$ for the two diagonal eigenvalue blocks. The column space of $K^r E_P$ is represented by the matrix
$$
                 B_r=V_0+V_1 Z_r,\qquad
                 Z_r=\Lambda_1^r Z\Lambda_0^{-r}.
$$
When $r,m-r\ge\epsilon W$ both $Z_r$ and $Z_{m-r}$ have bounded sums of absolute entries uniformly in $W$. Indeed $(\log\cot^2(\theta/2))'=-2/\sin\theta\le-2$. In (F3) take $\eta=\pi\epsilon$. The remaining bound $C_\epsilon e^{-\pi\epsilon(a-b)}$ is summable across the cut $b\le n<a$, with at most $k$ pairs of gap $k$.

## 4. Kernel and the wall

Set $s=m-r$. The matrix $L=B_s^t B_r=I+F$ has $F=Z_s^t Z_r$ with uniformly bounded sum of absolute entries. Its determinant is at least one, since
$$
          F=\Lambda_0^{-s} Z^t \Lambda_1^m Z\Lambda_0^{-r}
$$
is diagonally similar to a positive semidefinite matrix. The operator norm of $L^{-1}$ is uniformly bounded. Indeed its norm is the product of the largest $n-1$ singular values of $L$ divided by $|\det L|$, and each singular value of $L$ is at most one plus the corresponding singular value of $F$ by the min-max principle. Their product in this bound is at most the exponential of the sum of the singular values of $F$, controlled by the entry sum using the triangle inequality for the trace norm. Finally
$$
                     L^{-1}-I=-F+FL^{-1}F
$$
also has bounded sum of absolute entries since every entry of $L^{-1}$ is bounded. All constants here may depend on $\epsilon$.

Changing column bases in (F2), the generating function for occupation events is
$$
 E\prod_{i\in X}(1+z_i)=
     \frac{\det(B_s^t(I+\operatorname{diag} z)B_r)}{\det L}
     =\det(I+\operatorname{diag}(z)P_r),\qquad
                P_r=B_r L^{-1} B_s^t .
$$
Use Cauchy–Binet and the rectangular determinant identity. In the $V$ basis, $P_r-P_0$ has blocks
$$
       \begin{pmatrix}
          L^{-1}-I & L^{-1} Z_s^t\\
          Z_r L^{-1} & Z_r L^{-1} Z_s^t
       \end{pmatrix}
$$
where in this display $P_0$ is the **spectral projection** defined in §3. The four blocks have uniformly bounded sums of absolute entries. Since $|V_{ia}|\le\sqrt{2/W}$,
$$
                     P_r(i,k)=P_0(i,k)+O_\epsilon(W^{-1}).         \tag{F4}
$$
No symmetry is assumed of the row kernel.

Take $1\le i\le W/4$ and $0.4W\le k\le0.6W$. For $p\le i$ and $q>k$, $P_0(p,q)=O(1/W)$ by the cosine sum formula, as both $x_p-x_q$ and $x_p+x_q$ stay away from $2\pi\mathbb Z$. Express $h(i,2r)$ as its value at the left wall plus the first $i$ increments and $h(k,2r)$ as its right wall value minus the increments strictly to the right of $k$. The generating identity gives occupation covariance $-P_r(p,q)P_r(q,p)$ at distinct sites. Therefore
$$
      |\operatorname{Cov}(h(i,2r),h(k,2r))|
      \le4\sum_{p\le i,\ q>k}|P_r(p,q)P_r(q,p)|
      \le C_\epsilon i/W .                                       \tag{F5}
$$
For the mean use the diagonal formula
$$
     2P_0(p,p)-1=\frac{2n}{W}-1+
                    \frac{\sin(2n x_p)}{W\sin x_p}.
$$
For $p\le W/4$ the last term is $(-1)^{p-1}/[\pi(p-1/2)]+O(p/W^2)$, using $|2n-W|=O(1)$. The infinite alternating sum is $1/2$ by the arctangent series, with truncation error $O(1/i)$. Thus
$$
                 E h(i,2r)=j+\tfrac12+O_\epsilon(i/W+1/i).         \tag{F6}
$$
The corresponding estimates at the right side follow by horizontal reflection, interchanging $j,l$.

## 5. Identification and comparison

Normalize the limiting width to one. In any subsequential limit (S1), use mesh points on even rows tending to $(x,y)$ and $(1/2,y)$, where $0<x<1/4$ and $y$ is any interior ordinate. The estimates (F5)–(F6) pass to this limit by locally uniform convergence off diagonals. In particular
$$
 \lim_{x\downarrow0} E H(x,y)=j+\tfrac12,\qquad
 \lim_{x\downarrow0}\operatorname{Cov}(H(x,y),H(1/2,y))=0,
$$
as the Dirichlet Green term vanishes. At almost every $y$, $H(x,y)$ tends almost surely and in all finite moments to the bounded trace $U(y)$ by [the boundary discussion](zoom.md). For such $y$, $z\mapsto\operatorname{Cov}(U(y),H(z))$ is harmonic, nonnegative by the same discussion, and zero at $(1/2,y)$. Hence it vanishes throughout the rectangle. Taking $z\to(0,y)$ horizontally gives zero variance of the trace. This proves the claimed left trace, and reflection proves the right one. If $e_0=1$, apply the argument to the negative heights with the two integers replaced by $-j-1,-l-1$.

It remains to allow different bottom and top data. If $T$ is even, use on **both** horizontal edges the pointwise minimum of the two given rows for a lower comparison and their maximum for an upper comparison. These are valid rows of the same parity with the prescribed lateral endpoints. Repeating either row and adding $e_t-e_0$ constructs an admissible configuration. The common-square lattice comparison of [even §2](even.md) gives stochastic bounds for the original law. For $T$ odd first retain only rows $0,\ldots,T-1$ and condition on row $T-1$. The cut interactions all use conditioned sites. This row is bounded in absolute value by the old bound plus one. Use minima and maxima over all its possible values and the original bottom row, so the two comparisons are deterministic, have bounded data, and again use identical horizontal ends. This preserves the order after averaging.

Take a common subsequence of all three limits. The harmonic parts are stochastically ordered at each fixed point by testing on interior harmonic measures and then approaching the boundary in the test radius, as in [arcs §3](arcs.md). Passing to horizontal limits at almost every common good ordinate therefore squeezes the middle trace between two equal constants at each side. This proves the general trace statement. With all four sides alternating and both dimensions even, rotation applies the result to the other two sides. The bounded harmonic extension is then constant, proving (F1) from (S1)–(S2).
