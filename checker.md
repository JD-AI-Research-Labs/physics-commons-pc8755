# A wall taking just two consecutive heights

Use the [mixed zigzags](mixed-input.md) at $c=\sqrt2$. Take the end marks from $\{0,1\}$, with even sites at height zero and odd sites at height one when prescribed. The two corners are prescribed at zero. Thus every gap of two leaves one genuinely free site. With $U$ the common deterministic trace of [the mixed theorem](mixed-final.md), we have
$$
   0\le U\le1,\qquad
   U=\begin{cases}
     0&\text{for just the even sites},\\
     1&\text{for just the odd sites and the corners},\\
     3/4&\text{for every site prescribed}.
   \end{cases}                                                \tag{Pin6}
$$
In particular fixing *both* layers gives a value different from the height at either layer and from their mean. The statements are in absolute height, almost everywhere along the end. Translation and reflection in height give the other consecutive pairs.

## 1. The two one-layer comparisons

In the ordinary rectangle with equal zero lateral heights, the even-only wall has trace zero by [the constant arc comparison](arcs.md). For the odd-only wall, sum over all bottom even vertices except the corners, as in [mixed input §4](mixed-input.md). Each gives a constant $1+c$. Every exposed vertex along the open bottom side is now at height one, so the trace is one by the same comparison. One can use an ordinary flat opposite end in both tests. These are physical traces and hence the two modified transfers have the indicated absolute traces too, by [mixed final §3](mixed-final.md).

For any mixed pattern the even-only wall gives a lower comparison. At each additional odd pin the value under the lower law is at most one, and at each missing even site the value under the mixed law is at least zero. The odd-only wall gives an upper comparison by the same inequalities with the roles placed accordingly. Meet and join therefore preserve the restrictions. Passing to the trace gives the bound in (Pin6). In fact a wall marking every even vertex has trace at most $3/4$, and one marking every odd vertex has trace at least $3/4$, by comparison with the fully specified zigzag.

## 2. A uniform inverse for the alternating end

For the fully specified zigzag use the plus sign in [the transfer](diagonal.md). Write $E$ for the odd coordinate columns in the space of $W=2n$ steps and $P=2EE^t-I$. Put $C=S+T$, $J=S-T$, and let $\Pi=V_0V_0^t$ be the positive spectral projection of $C$. Then $PC+CP$ is nonnegative, with entries two on the two endpoint diagonals and zero elsewhere. Therefore $\Pi P\Pi$ is nonnegative. Indeed on the positive spectral subspace it is the integral from zero to infinity of
$$
            e^{-sC}\Pi(PC+CP)\Pi e^{-sC}.
$$
Consequently the least singular value of $V_0^tE$ is at least $1/\sqrt2$, by multiplying this square matrix by its transpose. Since
$$
       \|D^{-1}-I\|\le
           \exp\big(\tfrac12\operatorname{arctanh}(1/c)\big)-1
                <1/\sqrt2,
$$
the least singular value of $V_0^tD^{-1}E$ is bounded below by an absolute positive constant.

This gives the bulk limit at any pair whose distance from both ends tends to infinity. In fact with $B_0=D^{-1}\Pi D^{-1}$ the projection is
$$
             Q=E(E^t B_0 E)^{-1}E^t B_0 .
$$
Recenter at that pair and extend the finite matrices $C,J$ by zero to the doubly infinite chain of pairs. They converge strongly to their translation-invariant versions by finite range. So do $D^{\pm1}$ by continuous functional calculus, and $\Pi$ by spectral approximation, since the limiting $C$ has no zero eigenvector by its Fourier symbol below. For the latter assertion approximate the spectral cutoff by continuous cutoffs outside a shrinking interval at zero. The squared error on any fixed vector is bounded by the spectral mass of that interval, bounded in turn by a continuous majorant with arbitrarily small limiting integral. The compressed matrices $E^tB_0E$ extended by the identity off their finite intervals also converge strongly. They have a uniform positive lower bound by the preceding calculation, so their inverses converge strongly. This proves the claimed bulk limit for $Q$. The matrix $K=[D,X]D^{-1}$ in (Mix3) has the corresponding bulk limit by uniform exponential decay of $D^{\pm1}$, since $[D,X]_{ij}=(j-i)D_{ij}$. Here every cell has length one.

## 3. Evaluation of the correction

On pair waves $e^{ikj}$ with $-\pi<k<\pi$ put $t=e^{-ik/2}$. The upper-right entries of the Hermitian symbols of $C,J$ are $1+e^{-ik}$ and $1-e^{-ik}$, with zero diagonals. Thus the positive spectral row of $C$ is proportional to $(1,t)$. With
$$
     \theta=\tfrac12\operatorname{arctanh}(\sin(k/2)/c),
     \qquad a=\cosh\theta,\quad b=\sinh\theta,\quad
     \varphi=\arctan(b/a)
$$
one has
$$
    D=\begin{pmatrix}a&i b t\\-i b/t&a\end{pmatrix},\qquad
    Q=\begin{pmatrix}1&t e^{-2i\varphi}\\0&0\end{pmatrix}.
$$
Indeed $(1,t)D^{-1}=(a+i b,t(a-i b))$, and $Q$ projects onto the first coordinate along the kernel of this row.

The commutator $[D,X]$ has symbol $-2iD'+[D,\operatorname{diag}(0,1)]$ since successive pairs are two steps apart. The derivatives of $t$ and $1/t$ cancel the second term. Multiplication by $D^{-1}$ gives $K_{11}=0$ and $K_{21}=-2\theta'/t$. Therefore
$$
     \operatorname{Re}\operatorname{Tr}(QK)
             =-2\theta'\cos(2\varphi)=-2\varphi'.
$$
The imaginary part integrates to zero by symmetry. At $k=\pi$ the one-sided value of $\tanh\theta$ is $\sqrt2-1$, so $\varphi(\pi)=\pi/8$. The mean over the circle of the matrix trace is $-1/4$. This is precisely the bulk sum of the two diagonal entries of $QK$ per pair. All entries used here are uniformly bounded by §2. Thus (Mix4) gives the constant $1/2-(-1/4)=3/4$, proving (Pin6).
