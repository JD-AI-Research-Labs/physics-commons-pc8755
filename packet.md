# A local test for a change of the exterior

We strengthen [the signed comparison](rank.md) to intervals of any length, with constants **independent of the ratio of the width to the interval length**. In the notation of that comparison let $I$ be an interval of $R$ consecutive pairs at distance at least $R/10$ from each cut and each chain endpoint. Then
$$
          \sum_{j(y)\in I}\sum_{|x-y|\le M}|U_{yx}|
                               \le C_M .                          \tag{Ferm41}
$$
Neither a limit for the word nor a condition on its frequencies is assumed.

Use the plus transfer. Use $B=(4c^2-J^2)^{1/2}$ and $G$ the centered difference as in [Jensen §2](jensen.md), on the reflected extension. For clarity write $X_s=s-1/2$ and let $w$ be a smooth bump on this spatial coordinate, with $0\le w\le1$, equal to one on the sites in $I$ and a neighborhood of size $R/30$, and supported within distance $R/10$ of the sites in $I$. Take a fixed smooth shape rescaled by $R$, translated to the desired center. Extend oddly about both endpoints, with period $2W$.

The assertion follows from the uniform estimate
$$
 \left|\operatorname{Tr}\left(Q(P)D\,\frac{wGB+BGw}{2}\,D^{-1}\right)\right|
                                    \le C                         \tag{Ferm42}
$$
for **each** bounded wall $P$. Indeed the matrix after $Q(P)$ can be replaced by $w(2c+J)G$ up to bounded error in this trace. To see it commute $w$ to the left and use $DBG D^{-1}=(2c+J)G$. Exponential kernels and finite differences give a commutator cost bounded by a constant times the total variation of the bump. More explicitly, summing over the base point of a displacement $d$ on the extension costs at most $C|d|$ for the multiplier difference. Folding preserves the bound with each displacement weighted by any fixed polynomial, so use [the polynomial estimate](polynomial.md) on $Q$. Pairwise adjustment of the multiplier costs the same. Apply this to both projections, subtract and use the signs in (Ferm39) and the grouping in (Ferm40), reversing the overall sign on the two exterior intervals. This proves (Ferm41) for large $R$ and bounded lengths follow from the fixed-displacement estimate. Reflection gives the minus case as before.

## 1. Tests available at positive times

We compare $Q(P)$ with a reference whose graph vanishes. Take
$$
                 Q_* = D V\operatorname{diag}(I_n,0)V^tD^{-1}.
$$
For this reference the trace is bounded uniformly. In fact its trace against this operator is zero. The matrix $(wGB+BGw)/2$ is skew-symmetric on the extension and preserves the reflection sector. Its compression has zero diagonal in a real orthonormal basis. In the rest of the proof set $Q_1=Q(P)-Q_*$, which has the same polynomial bound since $Q_*$ has bounded norm.

For a real diagonal test $f$, the traces at times $t=0,1/2,1,\dots$ are
$$
 \operatorname{Tr}\big[Z(P)\,
     (\Lambda^{-t} V^t D^{-\sigma} f D^\sigma V\Lambda^t)_{01}\big],
      \qquad \sigma=(-1)^{2t}.                                  \tag{Ferm43}
$$
Here 01 denotes leading rows and trailing columns. Their absolute values are bounded by $C(\|f\|_\infty+\operatorname{Var} f)$ for all $t$, where the variation sums successive absolute differences. In fact (Ferm43) is the difference of expected occupation sums in the semi-infinite and doubly infinite strips. In [the row formula](diagonal.md) send the distant end to infinity at fixed width, giving the graph $Z(P)$ damped by $\Lambda^t$ and the vacuum row functional. For a half step apply the even update $cI+T=D^{-1}\mathcal L D^{-1}$ and its inverse on the two sides of the correlation kernel. This gives exactly the reversed conjugation in (Ferm43). Sending the starting end to infinity as well gives the zero graph. The expected heights are bounded uniformly in both cases by comparison with constants, including the side weights by conditioning on the adjacent odd sites as in [defect §1](defect.md). Since occupation is one half plus one half of a height increment, summation by parts proves the bound.

Write $g(\theta)=2\operatorname{arsinh}(\cos\theta)$ and $\zeta(\theta)=\tfrac12\operatorname{arctanh}(\sin\theta/c)$. The action of $D^\sigma$ on a cosine of frequency $\theta$ is
$$
 \cosh\zeta(\theta)\cos(\theta X)
       -\sigma\sinh\zeta(\theta)\cos((\pi-\theta)X).
$$
This follows by applying $J$ once and using $J^2$. Multiplication by $\cos(kX)$, for $k$ a small positive integer multiple of $\pi/W$, shifts a cosine by $\pm k$ with factors $1/2$. Reflections at frequencies zero and $\pi$ are understood. For a leading output $\theta_i$ and trailing input $\theta_j$ there are thus two types of terms:

* **Direct**, with $\theta_j-\theta_i=k$. The coefficient apart from time damping is $\tfrac12\cosh(\zeta_i-\zeta_j)$.
* **Reflected**, with one flipped frequency. Its coefficient is odd in $\sigma$, is smooth and bounded as a function of the two frequencies, and is supported at $|\theta_i+\theta_j-\pi|=k$, allowing also reflections at the ends of the frequency list.

Both types have damping $e^{-t\Delta}$ with $\Delta=g(\theta_i)-g(\theta_j)>0$. For any integer $h>0$ take the binomial average with weights $2^{-h}{h\choose s}$ over $t=t_0+s/2$, $0\le s\le h$, starting at an integer $t_0$. After extracting the initial damping, the direct coefficient gains the factor $((1+e^{-\Delta/2})/2)^h$ and the reflected coefficient gains $((1-e^{-\Delta/2})/2)^h$.

## 2. Localized Fourier bounds

Decompose $w$ into sine modes at $k\in(\pi/W)\mathbb N$, first as a continuous periodic function before sampling. Use a smooth dyadic partition for small positive frequencies with pieces supported on $1/2\le Lk\le2$, $L$ a power of two above a sufficiently large fixed threshold. Take differences of two smoothly scaled low-pass cutoffs equal to one near zero to achieve this. The remaining piece away from zero can be discarded at bounded trace cost. Indeed repeated integration by parts in the Fourier transform of the original bump gives for its high-frequency remainder an $\ell^1$ norm on sampled sites bounded by $C_N R^{1-N}$ for every fixed $N$. Equivalently subtract a smooth low-pass convolution, whose kernel on the line has mass one and all higher moments zero, use Taylor expansion and periodize. The other factors in (Ferm42) have exponential kernels. Apply the polynomial bound on $Q_1$.

At any one dyadic scale the sine coefficients $w_k$ are a fixed sum of translates in Fourier form
$$
          (L/W) e^{\pm ikx_0} a(Lk)
$$
where $x_0$ is the original bump center and the smooth amplitudes have derivatives of every fixed order bounded by constants times
$$
            b_L=(R/L)(1+R/L)^{-3}.
$$
This follows by scaling the Fourier transform of the fixed shape and using rapid decay also for its derivatives. Only $L\le C W$ contribute. These $b_L$ sum to a uniform constant. Replacing the sine by a cosine and multiplying by a further smooth function of $Lk$ with uniformly bounded derivatives gives a test of sup norm plus total variation $O(b_L)$. Indeed by Fourier inversion it is a periodized rapidly decreasing function of $(X\pm x_0)/L$ with the same bound on its first scaled derivative.

Here is a related kernel bound used below. In cosine coordinates consider a matrix supported near $(\pi/2,\pi/2)$ whose entries are a sum of a bounded number of terms
$$
       (L/W)\exp(i(\pm\theta_i\pm\theta_j)x_0)
       A\big(L(\theta_i-\pi/2),L(\theta_j-\pi/2)\big).
$$
Constant phases are immaterial. Suppose the scaled amplitudes are smooth and rapidly decreasing with all needed seminorms at most $b$. On returning to physical sites by $V,V^t$ the absolute sum of entries weighted by $(1+|x-y|)^m$ is at most $C_m b L^{m+1}$, for fixed $m\ge0$. Indeed expand both cosines. The two-dimensional Fourier sum, with grid spacing $\pi L/W$ in scaled coordinates, is bounded by
$$
  \frac{C_N b}{L}
    \prod_{s=x,y}
       (1+\operatorname{dist}(X_s,\{\pm x_0\}+2W\mathbb Z)/L)^{-N}
$$
for arbitrary fixed $N$, by periodizing the Fourier transform or by summation by parts. The half-grid shifts affect phases only. For $X_s,x_0\in[0,W]$ the distance is $|X_s-x_0|$. Summing proves the claim. The same weighted bound holds after the two physical $D$ factors by exponential decay. For applying this argument **we may freely extend the amplitudes outside the leading-to-trailing block**. Indeed in spectral coordinates $V^tD^{-1}Q_1 D V$ has only a trailing-to-leading block.

## 3. Matching the direct block

Fix $m$ as large as the exponent in (Poly1). Take a dyadic scale $L$ as above. Write $a(\theta)=\sin\theta\sqrt{4c^2-4\sin^2\theta}$. In the leading-to-trailing block the contribution of the sine with frequency $k$ to $(wGB+BGw)/2$ is
$$
             -\tfrac12 w_k\big(a(\theta_i)+a(\theta_j)\big)
                 \quad\text{at }\theta_j-\theta_i=k
$$
and zero otherwise, by the sine product formula. We will match this with a bounded number of tests (Ferm43) starting at integer times $t_0=L,2L,\ldots,NL$, with $N$ independent of $L,R,W$.

Set $p=(\theta_i+\theta_j)/2-\pi/2$, $\kappa=Lk$ and $z=\exp(-L\Delta)$. On this part of the block $|p|\le k/2$. As a function of $p,k$ the divided difference
$$
 d(p,k)=\frac{g(\pi/2+p-k/2)-g(\pi/2+p+k/2)}{k}
$$
is analytic and even in each variable near zero, with $d(p,0)=2\cos p/\sqrt{1+\sin^2p}=2-2p^2+O(p^4)$. Thus $z=\exp(-\kappa d(p,k))$ has nonzero derivative with respect to $p^2$ at $p=k=0$, uniformly for $1/2\le\kappa\le2$. The following function is analytic in $p^2,k$ near zero:
$$
 -\frac{a(\theta_i)+a(\theta_j)}{
     z \cosh(\zeta_i-\zeta_j)((1+e^{-kd(p,k)/2})/2)^h}.
$$
Indeed the two $a$ terms interchange under $p\mapsto-p$ and the difference of the two $\zeta$ terms changes sign. Express this function in $z,k,\kappa$ by local inversion, and Taylor expand in $z$ at $z_0=\exp(-\kappa d(0,k))$ through degree $N-1$. The polynomial has coefficients $c_\nu(k,\kappa)$ in ordinary powers $z^\nu$, smooth with uniformly bounded derivatives on these parameter sets. Its remainder is $(p^2)^N$ times a smooth bounded function with bounded derivatives, since $z-z_0$ has a factor $p^2$. Choose the fixed threshold for $L$ sufficiently large.

Use at time $(\nu+1)L$ the binomially averaged cosine test with coefficients $w_k c_\nu(k,Lk)$ in this band. Each resulting trace is $O(b_L)$ by (Ferm43) and §2. By construction their direct part matches the desired block up to an error having the kernel bound in §2 with $b=C b_L L^{-2N}$. Indeed after rescaling, $p^2=O(L^{-2})$ with the same bound on scaled derivatives. Extend the remainder formula with a smooth cutoff equal to one for $|Lp|\le1$ and supported on $|Lp|\le2$. The phases from $k=\theta_j-\theta_i$ have the required form. Taking $2N>m+1$ makes the error in the trace $O(b_L)$.

## 4. Suppressing the reflected block

Take $h>m+1$. Near the Fermi frequency $\pi/2$ the reflected terms of these same tests have
$$
       k=|\theta_i+\theta_j-\pi|,\qquad
       e^{-(\nu+1)L\Delta}
                 ((1-e^{-\Delta/2})/2)^h .                       \tag{Ferm44}
$$
Here the second expression is their time factor. On the block $\Delta\ge c_0(|\theta_i-\pi/2|+|\theta_j-\pi/2|)$ for a positive constant $c_0$. With a smooth cutoff near the central frequency in each variable, these entries have the kernel bound with $b=C b_L L^{-h}$. Indeed in scaled variables the initial exponential gives rapid decrease, and the vanishing factor and its scaled derivatives have the gain $L^{-h}$ up to polynomial factors of the scaled distances. For an extension multiply by smooth cutoffs allowing each scaled variable to cross its block endpoint by at most one unit. The estimates still hold there. The two signs of the frequency can be handled separately since the scaled band avoids zero.

For completeness the remaining reflected terms, including any endpoint reflections, have exponentially small cost uniformly in the width. Write the near cutoff as $\chi(\theta_i)\chi(\theta_j)$ with $\chi$ symmetric about $\pi/2$, equal to one on a small fixed neighborhood and zero outside a slightly larger one. A nonzero reflected coefficient requires $|\theta_i+\theta_j-\pi|\le2/L$, including at the list endpoints. Thus on the remaining support the leading and trailing variables are both a fixed distance from the center. Insert smooth cutoffs to the left and right respectively, equal to one there, supported a positive distance from the center and constant near the two outer endpoints. Split $1-\chi_i\chi_j=(1-\chi_i)+\chi_i(1-\chi_j)$. Use the individual half-time terms of (Ferm43). The direct part vanishes between these cutoffs since the frequency shift is small. The two damped spectral multipliers now have kernels with every fixed polynomially weighted row and column sum $O(e^{-c_1 L})$. Indeed their cosine symbols are smooth even extensions at zero and $\pi$, with every fixed derivative exponentially small from the damping. Use repeated integration by parts and reflection on the finite chain. The factors $D^{\pm1}$ have exponential kernels. The diagonal test has entrywise absolute sum $O(L b_L)$ by §2. Multiplying therefore costs $O(L b_L e^{-c_1 L})$ even with the polynomial weight, without a factor of $W$.

This controls all errors when paired with $Q_1$. Each band contributes at most $C b_L$, and summing gives (Ferm42), as claimed.
