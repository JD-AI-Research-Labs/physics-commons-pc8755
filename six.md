# An explicit sufficient gap of six wall sites

The [exact pulse formula](exact.md) holds for **every integer $d\ge6$**. In fact, a diagonal end with heights $0,2$ and any positions of the twos separated by at least six steps in the list of even sites satisfies the [uniform angle criterion](criterion.md) at that end. We still impose zero heights at the corners. The result also holds with the signs of the heights reversed, by reversing all heights and interchanging the two comparison signs. Below we prove the matrix criterion directly for positive pulses. For negative pulses the same matrix bound follows by reversing the site order as detailed in §3.

## 1. Two parts of the matrix

Use [pulse §§1–2](pulse.md) with an arbitrary set $I\subset\{1,\ldots,n-1\}$ of pulse positions at distances at least six. Initially require also $i,n-i\ge6$ for each $i\in I$. The reduced matrix $R_{ij}=(H b_j)_{i+1}$ now uses either comparison sign. For the minus sign the sine evaluations of $s_j,b_j$ are respectively $2\sqrt{2/W}\, A(\theta)\sin((2j-1)\theta)$ and $2\sqrt{2/W}\, B(\theta)\cos((2j-1)\theta)$ by the same calculation using imaginary parts. After conjugation by $(-1)^j$, the symmetric part of $R$ is
$$
                  [\, a_{i-j}^{(n)}+ e\, h_{i+j}^{(n)}\,]_{i,j\in I},
$$
where, with $y_\ell,w_0$ as in [(D19)](exact.md),
$$
 a_k^{(n)}=\frac1n\sum_{\ell=1}^n
        \cos(k y_\ell)\sin(y_\ell) w_0(y_\ell),\qquad
 h_k^{(n)}=\frac1n\sum_{\ell=1}^n\sin(k y_\ell) w_0(y_\ell).
$$
Indeed the remaining sine of a difference is antisymmetric in $i,j$.

Let $a_k$ be the Fourier coefficients of the even extension of $\sin y\, w_0(y)$ from $[0,\pi]$. For $k\ge2$ they are nonpositive and their absolute values are nonincreasing. To see it, put $u=\cos^2(y/2)$. The function divided by $2(1+c)$ is
$$
                \sqrt{(1-u)(2-u)}-c(1-u).
$$
All power coefficients at orders at least two are negative, since the second derivative is $-1/[4((1-u)(2-u))^{3/2}]$. The series is absolutely convergent even at $u=1$ by the common sign and finite limit. Each $u^l$ has nonnegative Fourier coefficients $4^{-l}\binom{2l}{l-k}$ decreasing in $k\ge0$, with zero outside the binomial range. This proves the claim and absolute summability.

The midpoint formula gives $a_j^{(n)}=\sum_{b\in\mathbb Z}(-1)^b a_{j+2nb}$. In each row the differences including all such translates are separated by at least six, since the original sites lie in $(0,n)$. Besides zero their absolute coefficients therefore sum to at most $2\sum_{b\ge1}|a_{6b}|$. It follows that
$$
        [a_{i-j}^{(n)}]_{i,j\in I}
          \ \ge\ \left(a_0+2\sum_{b\ge1}a_{6b}\right)I_{\rm op}
          = C_6 I_{\rm op}.
$$
The equality is the six-point Fourier average in (D18). Direct substitution gives
$$
                \frac{6 C_6}{w_*}=\sqrt5+\sqrt{21}-4\sqrt2>1.       \tag{D27}
$$

## 2. A bound for the sum indices

We show for $0<k<2n$
$$
           0\le h_k^{(n)}
                       \le (w_*+O(n^{-2}))K_n(k),                  \tag{D28}
$$
where $K_n(k)=1/(2n\sin(k\pi/(2n)))$. Write $f=-w_0'$ on $[0,\pi]$. It is smooth, nonnegative, decreasing and convex. Indeed, writing $u=c\sin(y/2)/\sqrt{1+\sin^2(y/2)}$,
$$
       f(y)=\frac{1+c}{\sqrt2}
                  \left(\frac{1-u}{2}+\frac1{2(1+u)}\right).
$$
The variable $u$ is increasing and concave there and the outer function is decreasing and convex. This formula follows by differentiating $w_0(y)=(1+c)(\sqrt{1+2\tan^2(y/2)}-\sqrt2\tan(y/2))$, using continuity at the right endpoint.

Set $\delta=\pi/n$ and $\theta=k\delta$. Summation by parts gives
$$
    h_k^{(n)}/K_n(k)= w_*-\sum_{j=0}^n \gamma_j\cos(j\theta)
$$
with $\gamma_j$ the integral of $f$ in the cell centered at $j\delta$ of length $\delta$, cut to $[0,\pi]$. The $\gamma_j$ are nonnegative and sum to $w_*$, proving the lower bound. Their cosine sum equals the trapezoidal sum of $\delta f(j\delta)\cos(j\theta)$ with endpoint weights one half, up to $O(\delta^2)$ uniformly in $k$. Here the approximation concerns only the integrals of $f$, with errors $O(\delta^3)$ in an interior cell and $O(\delta^2)$ in either end cell.

This trapezoidal sum is nonnegative. Subtract the constant $f(\pi)$, whose weighted sum vanishes at these frequencies. The remaining samples are convex decreasing to zero and extend by zeros to a convex sequence on the nonnegative integers. They are nonnegative combinations of $(l-j)_+$, using their second differences. Each such ramp has nonnegative cosine sum with half weight at zero, since twice the sum is $\left|\sum_{j=0}^{l-1}e^{ij\theta}\right|^2$. This gives (D28).

Order $I$ as $i_1,\ldots,i_N$. Its gaps including the ends give $i_l\ge6l$ and $n-i_l\ge6(N+1-l)$. The function $(x+y)\sin(\pi x/(x+y))$ increases in each positive argument, by differentiation. Use $x=i_l+i_j$, $y=2n-i_l-i_j$ to get
$$
             K_n(i_l+i_j)\le \tfrac16 K_{N+1}(l+j).
$$
The matrix on $1\le l,j\le N$ with entries $K_{N+1}(l+j)$ has norm at most one. Indeed it is the symmetric part of the matrix with entries $K_{N+1}(l+j)+K_{N+1}(l-j)$. By the sine identity of [exact §1](exact.md) the latter is $S\,\operatorname{diag}(\psi)\,C^t$ for the rows
$$
 S_{la}=\sqrt{2/(N+1)}\,\sin(l y_a),\qquad
 C_{la}=\sqrt{2/(N+1)}\,\cos(l y_a),
$$
using the $N+1$ midpoint angles and $\psi(y)=1-y/\pi$. Each family of rows is orthonormal by the finite cosine sums. Thus (D28) and entrywise domination of absolute values prove
$$
                    \|[h_{i+j}^{(n)}]_{i,j\in I}\|
                                  \le w_*/6+O(n^{-2}).
$$

## 3. Consequences

By (D27) the symmetric part in §1 is uniformly positive for both signs at large width. Hence $R^{-1}$ is uniformly bounded. The update formula [(D9)](defect.md) gives the desired bound on the graphs, since the applied column changes have disjoint supports. For negative pulses replace $s_j$ by $b_{j+1}$ instead. Reversing the order of the pairs and reversing the two sites within each pair maps these changes to the positive-pulse column changes up to column signs. It interchanges the signs of the two ends of the swap $T$, leaving $S$ unchanged. It therefore takes $D$ and the leading spectral subspace to the ones for the opposite comparison sign, preserving singular values. This proves the negative version.

At most two pulses were excluded by the extra distances to the corners. They may now be inserted by (D6), once for each change. Indeed its finite partition comparison used only uniform bounds on the data. At each step the old leading matrix is uniformly invertible by the preceding estimates. The determinant ratio then bounds the inverse of the changed block of fixed size exactly as in [defect §3](defect.md), without any need for (D8). The full pulse matrix $R$ with both corner changes included still has bounded inverse. Indeed, writing $B_0$ and $B^{\prime}_0$ for the original flat and final leading matrices in the update bases, $(B^{\prime}_0)^{-1}B_0$ restricted to the changed row and column indices is $R^{-1}$ by block triangularity. The update bases only change the two-column blocks by fixed invertible matrices.

Finally $C_d\ge C_6$ for $d\ge6$ by the same Fourier coefficient monotonicity in §1, since $C_d=a_0+2\sum_{l\ge1}a_{dl}$. In particular $\rho<1$ in [exact §2](exact.md). That proof uses large $d$ only to ensure this inequality, a bounded inverse in the pulse update, and the conclusions of the end-graph argument. All three are now available by the present proof and [the uniform criterion](criterion.md). This establishes (D18) for every $d\ge6$.
