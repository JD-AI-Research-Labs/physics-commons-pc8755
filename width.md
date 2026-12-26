# Quantitative estimates and response to forcing

This note gives bounds that need no pure limiting profile. Use the disk coordinates and boundary labels of [the arc comparison](arcs.md). Pass to any subsequence with the decomposition [S1–S2](split.md). Let $L(t)$ be the largest integer $j$ for which some open neighbourhood of $t$ has eventual lower bound $j$ on each compact subarc, and let $V(t)$ be the analogous smallest upper bound. These functions are measurable, respectively lower and upper semicontinuous. Every open interval contains labels for all sufficiently small meshes by §1 of the arc comparison, so both are finite with $-K\le L\le V\le K$. They may be computed on the original sequence for bounds valid on all its subsequences.

## 1. The error on tests and correlations

Let $\omega_x$ be harmonic measure in these coordinates, set $w=V-L$ and put
$$
 b(x)=\int w\,d\omega_x,\qquad
 b_\varphi=\int b(x)\,d|\varphi|(x).
$$
A countable basis of arcs and the arc comparison imply $L\le U\le V$ almost surely at almost every angle for the random trace $U$. Consequently the range of $H(x)$ has diameter at most $b(x)$. The range of $\langle H,\varphi\rangle$ has diameter at most $b_\varphi$, including for signed tests.

In particular the excess covariance of distinct points satisfies
$$
  0\le C(x,y)\le b(x)b(y)/4.                                     \tag{W1}
$$
Use [the variance criterion](zoom.md) for the sign and Cauchy–Schwarz with the elementary interval variance bound for the other inequality. On any test the excess variance is between zero and $b_\varphi^2/4$. The joint law of centred tests can be coupled to their Dirichlet Gaussian vector with **simultaneous** errors at most $b_\varphi$ in absolute value and at most $b_\varphi/2$ in root mean square, simply by using the same GFF in (S1). This bounds the respective Wasserstein distances, in particular the quadratic distance for Euclidean norm by $\tfrac12(\sum_i b_{\varphi_i}^2)^{1/2}$. These bounds apply to the limsup of the distances from the discrete laws by subsequence extraction and moment convergence for finite Wasserstein orders (use the root mean square bound for order two). The almost sure assertion concerns the limit coupling.

For distinct interior points, the absolute difference of the limiting centred moment from Wick's formula is at most
$$
 \frac14\sum_{\pi:\ |J(\pi)|\ge2}
     \prod_{\{i,j\}\in\pi}\sigma^2 G(x_i,x_j)
     \prod_{l\in J(\pi)}b(x_l),                                    \tag{W2}
$$
where $J$ lists unpaired indices. The terms with one such index vanish. Use Cauchy–Schwarz on two of the centred harmonic factors and absolute bounds on the rest. For example, if all the angles outside a closed set $F$ have constant neighbourhoods in the sense of the arc comparison, one can take $b(x)=2K\omega_x(F)$ in these bounds. In a compact interior set the two-point error is at most a constant times the **square** of the length of $F$.

## 2. Positive association under arbitrary linear tilts

For any finite list of compact signed tests $\nu_i$ and coefficients $\lambda_i\in\mathbb R$, bias the law of the uncentred height by the density proportional to
$$
                    \exp\big(\langle h_\delta,\nu\rangle\big),
           \qquad \nu=\sum_i\lambda_i\nu_i .
$$
On the same subsequence the new limit on compact tests is the sum of an independent GFF with its usual covariance and deterministic mean $\sigma^2G\nu$, and a random harmonic function with law
$$
             dP_\nu(H)=
    \frac{e^{\langle H,\nu\rangle}}{E e^{\langle H,\nu\rangle}}\,dP(H).
                                                                    \tag{W3}
$$
Here the mean is understood by testing, using finite cross energies.

For the passage to the limit one needs stronger tails than a single exponential estimate. The limiting test in (S1) has a bounded shift of Gaussian tails. In (S4) of [the decomposition](split.md) apply the proof with $Y=\langle h_\delta,\nu\rangle$ on the selected subsequence. At any sufficiently large $b$ one has $T(-b)\ge3/4$ and $T(b)\le\exp(-c_0 b^2)$ for all sufficiently small mesh depending on $b$, by weak convergence and the limiting tail bound for closed half-lines. Take $c_0>0$ depending only on the fixed test and parameters. The same recurrence gives
$$
 (4/3)T(r_j)\le\left[(4/3)e^{-c_0 b^2}\right]^{2^j},
 \qquad r_{j+1}\le(2b+2M)2^{j+1}.
$$
By increasing $b$ the exponential decay rate beyond $b$ is thus arbitrarily large, uniformly on the remaining tail of the sequence. Use both signs. This proves uniform integrability at every fixed exponential order and allows tilting and moment convergence, giving (W3) by Gaussian completion of the square and independence.

Under this tilt, any finite list of values of $H$ remains positively associated. Indeed the tilt on the discrete lattice is a product of single-site factors, even with arbitrary signs of the coefficients, so it preserves the lattice condition. Repeat the harmonic measure argument in [zoom §2](zoom.md). The added deterministic Gaussian mean on these tests tends to zero by the energy inequality. In particular
$$
 \frac{\partial^2}{\partial s\,\partial t}
 \log E\exp\{\langle H,\nu\rangle+sH(x)+tH(y)\}\ \ge\ 0
                                                                    \tag{W4}
$$
for every $s,t$ and every two points $x,y$. Indeed point evaluations can be represented by small interior circle means. If the original harmonic part is random then the inequality is strict everywhere, by equivalence of the tilted laws and the minimum principle in the variance criterion. The statement extends to tilting by finitely many trace values at angles with almost sure radial limits, and association of the trace at any finite list of such angles, by bounded convergence.
