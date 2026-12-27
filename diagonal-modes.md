# Low modes at the two oscillating diagonal walls

Use [the diagonal transfer](diagonal.md) and [(D2)](period.md). Put $m/W\to t_*>0$ and take $r/W\to t$ with $0<t<t_*$. For each fixed integer $k\ge1$ let
$$
     C_k=\operatorname{diag}\big(\cos((j-\tfrac12)k\pi/W)\big),
     \qquad X_k=\sum_{\text{occupied }j}(C_k)_{jj}.
$$
The particle statistic is taken at row $r$. We will show in **both** modified models that
$$
       \lim_{t\downarrow0}\lim_{W\to\infty}
                      (|EX_k|+\operatorname{Var}X_k)=0.            \tag{D4}
$$
All operator norms below are Euclidean and we use the trace norm bounded by the absolute entry sum in an orthonormal basis.

## 1. Localization at the middle frequencies

Use indices $l=j-n$ in the spectral basis and write $P_0$ for the projection on $l\le0$. For fixed $t$ the matrices $Z_r,Z_s$ in [(D3)](diagonal.md) converge in absolute entry sum, extending them by zero, to the respective rectangular matrices supported on the pairs
$$
           (a,1-a),\qquad a\ge1 .
$$
Here the entries on these pairs are $-e u_a$ and $-e v_a$ with
$$
        u_a=\exp[-2\pi t(2a-1)],\qquad
        v_a=\exp[-2\pi(t_*-t)(2a-1)] .
$$
Indeed $2\operatorname{arsinh}(\cos\theta)$ has derivative $-2$ at $\pi/2$, and the absolute deviation from zero dominates a positive constant times $|\theta-\pi/2|$ throughout $[0,\pi]$. Thus (D2) gives the individual limits and a summable exponential bound on both sides of the cut for fixed $t$.

It follows that $\mathcal P_r-P_0$ converges in trace norm to $\Pi-P_0$ on $\ell^2(\mathbb Z)$ with $\Pi$ block diagonal in the ordered pairs $(1-a,a)$, of blocks
$$
              \frac{1}{1+u_av_a}
                   \begin{pmatrix}
                      1&-ev_a\\
                      -eu_a&u_av_a
                   \end{pmatrix}.                                \tag{D5}
$$
The limiting overlap is diagonal with entries $1+u_av_a$, so its inverse is bounded. Operator convergence gives bounded inverses and convergence in operator norm for the padded finite overlaps as well. In the top-left block use $(I+F)^{-1}-I=-(I+F)^{-1}F$ with $F=Z_s^t Z_r$, which converges in trace norm. The other three blocks in (D3) follow directly.

## 2. Passing from physical to spectral tests

Write $B_k=V^t C_k V$, $\widehat B_k=V^t D^{-1} C_k D V$. The first is a band matrix of width $k$ by the cosine and sine product formulas, just as in [the rectangular argument](ends.md). At fixed offsets around $n$ it agrees with
$$
              (L_k f)_i=(f_{i-k}+f_{i+k})/2.
$$
Moreover $\|\widehat B_k-B_k\|=O_k(1/W)$. Indeed $[J,C_k]$ is bounded in norm by $O_k(1/W)$ by the nearest-neighbour structure. The bound extends to $[D,C_k]$ by the norm-convergent power series with differentiated absolute majorant on $\|J\|\le2$.

By (D3), the mean and variance of $X_k$ are
$$
 \operatorname{Tr}(\mathcal P_r\widehat B_k),\qquad
 \operatorname{Tr}\big(\mathcal P_r\widehat B_k
                 (I-\mathcal P_r)\widehat B_k\big).
$$
We can replace $\widehat B_k$ by $B_k$ with $o(1)$ errors at fixed $t$. For all terms containing $\mathcal P_r-P_0$ this follows from §1 and the operator estimate. In the remaining variance term a single replacement difference is multiplied, after cycling, by a crossing block of $B_k$ at the cut, of rank at most $k$. Two differences cost $O_k(W/W^2)$.

For the remaining mean term consider $\mathcal D=V^t D V$. Its difference contribution is
$$
    \operatorname{Tr}\big((\mathcal D P_0\mathcal D^{-1}-P_0)B_k\big).
$$
In this basis $J$ pairs each mode with its opposite $W+1-j$, since $CJ=-JC$ and the spectrum is simple. Its entry within such a pair has modulus $2\sin\theta_j$. Thus $\mathcal D$ acts by symmetric hyperbolic boosts on each pair, with equal diagonals and determinant one. The off-diagonal entries in the conjugated projection are antisymmetric, so they give zero trace against the real symmetric $B_k$. The only nonzero diagonal entries of $B_k$ are when reflection of a shifted frequency at zero or $\pi$ gives the same mode. These are within $k$ of the two ends, where $\mathcal D=I+O_k(1/W)$ on the pairs, proving the replacement. More explicitly, on the leading block there is exactly one diagonal entry $e/2$ if $k$ is odd, at $j=(k+1)/2$, and none if $k$ is even.

## 3. The trace computation

By the preceding sections the limit of the mean is
$$
        (e/2){\bf1}_{k\ {\rm odd}}
                +\operatorname{Tr}\big((\Pi-P_0)L_k\big).
$$
The second term is zero for even $k$, and equals
$$
                  -\frac e2\frac{u_a+v_a}{1+u_a v_a}
                  \qquad (2a-1=k)
$$
for odd $k$. Since $u_a\to1$ this gives zero mean in (D4).

The limit of the variance is
$$
                   \operatorname{Tr}\big(\Pi L_k(I-\Pi)L_k\big).
$$
Indeed the pure $P_0$ term only sees entries at bounded offsets from the cut and all other terms follow by trace-norm convergence and bounded strong convergence of the band tests. At each $t>0$ the displayed product is trace class by the same expansion.

We can let $t\downarrow0$ termwise in the sum of its diagonal entries. For clarity take $t<t_*/2$. At offsets $|l|>2k+2$ the pure $P_0$ diagonal is zero. In expanding a diagonal entry about $P_0$, every diagonal correction in (D5) is bounded by $v_a$. If off-diagonal terms occur, the two bounded shifts alone cannot return from a single exchange of far opposite modes. There must be two exchanges, one with a $v$ factor. The corresponding indices $a$ are within $2k+2$ of $|l|$, giving a uniform summable exponential bound. At $t=0$ the range of the bounded projection (D5) is exactly the subspace $f_a=-e f_{1-a}$, invariant under $L_k$. Hence $(I-\Pi)L_k\Pi=0$. To deduce the trace conclusion without any cyclic permutation of a divergent trace, use the reversed product
$$
                   \operatorname{Tr}\big((I-\Pi)L_k\Pi L_k\big)
$$
already for $t>0$. This equals the original trace: their difference is the trace of the commutator of $\Pi$ and $L_k$ times $L_k$, zero for the trace-class correction $\Pi-P_0$ by cyclicity and for the pure cut by the two equal counts of across-cut shifts. Equivalently verify the equality by finite truncation of the paired matrices. The same diagonal domination applies to this reversed order. Its product vanishes at $t=0$, proving (D4).

## 4. Returning to the original law

For the zigzag heights $h_i$ on row $r$, summation by parts gives
$$
        X_k=W\sin(k\pi/(2W))\,Y_k,\qquad
        Y_k=\frac1W\sum_{i=1}^{W-1}h_i\sin(k\pi i/W)
$$
since the endpoints are zero. For $k=1$ the statistic $Y_1$ is increasing. Both its positive and negative second parts in the actual law are bounded by the corresponding parts in the upper and lower comparison laws respectively. Thus $E Y_1^2$ tends to zero in the two limits by (D4). For every fixed $k$, use $|\sin(kx)|\le k\sin x$ on $[0,\pi]$. The difference of mean $Y_k$ between either comparison and the actual law is in absolute value at most $k$ times the difference of the mean $Y_1$ in absolute value, by pointwise stochastic ordering. This proves zero limiting means in all the modes.

Now follow [the trace argument in ends §3](ends.md) in the original model, with the two coordinate levels of a zigzag converging to the same horizontal line. Uniformity of the one- and two-point limits on the separated compact pieces justifies these alternating sites. The mean test may discard the end intervals by the uniform mean bound in the original law, and the variance test discards pairs by positive association. The bottom trace is therefore deterministically zero. Reflection gives the same top trace. Both lateral traces are zero by [the constant-arc comparison](arcs.md). Consequently the entire bounded harmonic term in (S1) vanishes, proving [the asserted result](diagonal.md).
