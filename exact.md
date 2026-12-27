# Exact effective height for a periodic train of pulses

Use the notation and hypotheses of [the pulse example](pulse.md), including a sufficiently large fixed $d$. In fact the bottom trace is constant with exact value
$$
 \boxed{\quad \alpha_d=\frac2\pi\arctan\frac{w_*}{d C_d},\qquad
 C_d=\frac2d\sum_{0<b<d/2}\sin(2\pi b/d)\,
                       w(\pi/2-\pi b/d)\quad} .                    \tag{D18}
$$
The sum runs over integers. Thus the **uncentered** law converges along the full sequence to the Dirichlet GFF with the harmonic extension of $\alpha_d$ at the bottom and zero on the other three sides. There is no divisibility assumption relating $d$ and $W$. As a check, $C_d=C+O(1/d)$ by the Riemann sum in [pulse §2](pulse.md). This recovers (D17), with the sharper remainder $O(d^{-2})$.

## 1. The folded inverse problem

Use the plus sign as before. Let $I=\{d,2d,\ldots,Nd\}$ for $N=\lceil n/d\rceil-1$, $n=W/2$. Multiply row and column $j\in I$ of $R$ by $(-1)^j$, writing $\widetilde R$ for this conjugation, and put $y_\ell=(\ell-1/2)\pi/n$, $w_0(y)=w((\pi-y)/2)$. In the order of $I$, for $1\le i,j\le N$ the formulas in [pulse §1](pulse.md) give
$$
 \widetilde R_{ij}
 =\frac1n\sum_{\ell=1}^n w_0(y_\ell)
   \left\{\sin\big((d(i-j)+1)y_\ell\big)+
                                  \sin\big(d(i+j)y_\ell\big)\right\}. \tag{D19}
$$
Indeed substitute $y=\pi-2\theta$, reversing frequency order.

Embed $N$ coordinates isometrically as step functions on $N$ equal intervals in $(0,1)$, multiplying each value by $\sqrt N$. Use orthogonal projection onto the steps when applying a matrix to general functions. Let $\mathcal C,\mathcal S$ take the standard basis of $\ell^2(\mathbb N)$ to
$$
     \sqrt2\cos((a-\tfrac12)\pi x),\quad
     \sqrt2\sin((a-\tfrac12)\pi x),\qquad a\ge1
$$
respectively. Both are unitary onto $L^2(0,1)$ by even or odd reflection in the Fourier basis. We claim the strong operator limit
$$
                   \widetilde R\longrightarrow
             C_d I_{\rm op}+(w_*/d)\mathcal S\mathcal C^*.         \tag{D20}
$$

To prove this, put $\psi(y)=1-y/\pi$. Expand the first sine in (D19). The resulting cosine and sine coefficients at $k=d(i-j)$ have weights
$$
  a(y)=\sin y\,w_0(y),\qquad
  b(y)=\cos y\,w_0(y)-w_*\psi(y)
$$
after removing a sine coefficient with weight $w_*\psi$. At $k=d(i+j)$ there is just a sine coefficient with weight $c(y)=w_0(y)-w_*\psi(y)$ after the same removal. All three weights are smooth on the closed interval, and $b,c$ vanish at both ends.

First treat these three remainders. Each of the normalized grid coefficients is bounded by
$$
                   C'(1+\operatorname{dist}(k,2n\mathbb Z))^{-2}.
$$
Indeed extend $a$ evenly, and $b,c$ oddly, to the circle. Their Fourier coefficients are $O((1+|k|)^{-2})$ by integration by parts on the smooth pieces. Sampling on the $2n$ midpoint grid collects coefficients with indices congruent modulo $2n$, up to signs, proving the bound by absolute summation. At fixed index the grid coefficient tends to the corresponding integral normalized by $1/\pi$.

For $k=d(i-j)$ these estimates give a summable majorant in $|i-j|$ and each fixed shift of the steps tends strongly to the identity, with zero padding at the ends. Thus the difference part converges strongly to the scalar sum of the limiting coefficients over all differences. Those from $b$ cancel by antisymmetry. Those from $a$ give the average of its even extension at the $d$th roots of unity by its absolutely convergent Fourier series. This is $C_d$. For $k=d(i+j)$ the row and column absolute sums are uniformly bounded. On inputs supported on a fixed compact subinterval the entries in use are $O_d(N^{-2})$, so the sum part converges strongly to zero by density.

For the removed terms use the exact identity
$$
 \frac1n\sum_{\ell=1}^n\psi(y_\ell)\sin(k y_\ell)
     =K_n(k):=\frac{1}{2n\sin(k\pi/(2n))}
             \qquad(k\notin 2n\mathbb Z),\qquad K_n(0)=0.
$$
It follows by multiplying the sum by $2\sin(k\pi/(2n))$, taking adjacent cosine differences and using the finite geometric sum. For nonintegral positive $M$ use the same expression $K_M$ wherever its denominator is nonzero, and value zero at zero. Thus $K_n(dj)=K_{n/d}(j)/d$ here. We show that
$$
          \big[K_{n/d}(i-j)+K_{n/d}(i+j)\big]_{i,j=1}^N
                    \longrightarrow\mathcal S\mathcal C^* .
$$
Compare with the matrix having entries $K_N(i-j)+K_N(i+j-1)$. This latter matrix is exactly $S_N\,\operatorname{diag}(\psi((\ell-1/2)\pi/N))\, C_N^t$, where $S_N,C_N$ are the orthogonal sine and cosine matrices with entries $\sqrt{2/N}$ times the sine or cosine of $(j-1/2)(\ell-1/2)\pi/N$. Its strong convergence follows by testing the converging columns of $C_N$ at each fixed frequency. The matrix to be compared is uniformly bounded in norm by (D19), the remainder bounds and the uniform bound on $R$ from [pulse §2](pulse.md). For inputs supported on a compact subinterval the entry differences are $O_d(N^{-2})$. Indeed $0<n/d-N\le1$, and the derivative in $M$ of $K_M(k)$ is $O(N^{-2})$ when $M\asymp N$ and $|k|\le N$ along this comparison, including for small $k$ by cancellation of the $1/(\pi k)$ singularity. For the sum indices the arguments stay a fixed fraction of $N$ from both singular ends, so shifting the argument by one also costs $O(N^{-2})$. Density proves the desired convergence, completing (D20).

## 2. The graph at the middle frequencies

Take $d$ large enough that $\rho=w_* /(d C_d)<1$, in addition to the earlier requirements. The limiting operator in (D20) is then invertible. The finite inverses are uniformly bounded by [pulse §2](pulse.md), so they converge strongly to its inverse with the same step embedding. Indeed apply the finite inverse to the difference between the projected target and the finite matrix applied to the projected limit solution.

Order the leading coordinates by $1-b$ and the trailing ones by $a$, both $a,b\ge1$. Write $U=\mathcal C^*\mathcal S$. Then the weak limit of the bottom graph is
$$
 Z=-I+2\rho\mathcal C^*(I+\rho\mathcal S\mathcal C^*)^{-1}\mathcal S
                =(-I+\rho U)(I+\rho U)^{-1}.                       \tag{D21}
$$
For details, use the same two update vectors as in [pulse §3](pulse.md) for entry $(a,1-b)$, now with $\theta=\pi/2-(a-1/2)\pi/W$ in $\xi$ and $\theta=\pi/2-(b-1/2)\pi/W$ in $\eta$. Multiply each component indexed by $j\in I$ by $(-1)^j$ as in (D19). The step functions converge in $L^2$ to
$$
  \frac{4 B(\pi/2)}{\sqrt d}\cos((a-1/2)\pi x),\qquad
  \frac{1}{\sqrt d\, A(\pi/2)}\sin((b-1/2)\pi x)
$$
respectively. This follows directly by subtracting the half-integer multiples of $\pi$ in the two trigonometric factors and using $N/n\to1/d$. Pairing with the inverse from (D20) gives (D21), including the factor two from normalization of the two waves. The old graph contributes $-I$ in the limit.

## 3. Reading all the sine coefficients

A function on the unit circle with nonpositive coefficients $x_b$ at $1-b$ and positive coefficients $y_a$ at $a$ belongs to this graph exactly when
$$
             \mathcal C(y+x)=\rho\,\mathcal S(x-y).
$$
Indeed this is (D21) rearranged. Equivalently for $z$ on the upper semicircle its boundary values satisfy
$$
             h(z)=-z\exp(2i\arctan\rho)\,h(1/z).                 \tag{D22}
$$
To check the sign, divide $h(e^{i\theta})$ by $e^{i\theta/2}$ and multiply by $\sqrt2$. At $\theta=\pi t$ the result is $\mathcal C(y+x)(t)+i\mathcal S(y-x)(t)$. At $-\theta$ the second term changes sign. Their ratio in the resulting linear relation is $(\rho-i)/(\rho+i)$.

With $\alpha=\alpha_d$ the bounded analytic function
$$
                      f(z)=(1-z)^{1-\alpha}(1+z)^\alpha
$$
normalized by $f(0)=1$ satisfies (D22). In fact $(1+z)/(1-z)$ has positive imaginary argument $\pi/2$ on the upper semicircle. This identifies the graph vector with nonpositive part one. For $0<s<1$ the graph vector with nonpositive part $1/(1-s/z)$ is
$$
           \frac{f(z)}{f(s)}
              \left(\frac1{1-s/z}+\frac1{1-sz}-1\right).
$$
Indeed the parenthesis is symmetric in $z,1/z$, and the coefficients at $z^{-j}$ for $j\ge0$ are $s^j$ by Taylor expansion of $f$. After subtracting its nonpositive part the remaining analytic function can be evaluated at $z=s$, giving
$$
       \sum_{a,b\ge1} Z_{a,1-b} s^{a+b-1}
            = s\frac{f'(s)}{f(s)}+\frac{s^2}{1-s^2}
            =(2\alpha-1)\frac{s}{1-s^2}.
$$
The sums are absolutely convergent by boundedness of the graph. The coefficient of $s^k$ is twice the trace correction in [(D13)](currents.md). Hence $m_k(+)=\alpha$ for odd $k$ and zero otherwise. The bottom trace has precisely the sine averages of the constant $\alpha$. Its determinism, the zero values on the remaining sides, and the uncentered conclusion follow from [the current argument](currents.md) and [the decomposition](split.md).
