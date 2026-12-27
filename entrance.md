# The entrance law and its generating function

Work on a subsequence as in [the slice theorem](bosons.md), for a fixed choice $e$ of the two comparison signs. Here we use **only** the modified comparison laws. The following trace is defined by the joint limiting law of the sine tests as the row tends to the bottom. We do not assume it agrees for the two signs.

Let $|P\rangle$ denote the formal vector with coefficients $p_{A,B}(P)$ in (Ferm9), without the exponential damping. Define its formal series
$$
          \tau_P(s)=\langle\Omega,\exp(\textstyle\sum_{k\ge1}s_kJ_k)
                                                        |P\rangle .
$$
Each coefficient uses one finite energy level. There is a probability law $\mu_P$ of real profiles $U$ on $(0,1)$, bounded in $L^\infty$ by a deterministic common bound, such that
$$
 \boxed{\displaystyle
 \tau_P(s)=
   \exp\left(-e\sum_{k\ {\rm odd}}s_k-\tfrac12\sum_k k s_k^2\right)
   E_{\mu_P}\exp\left(\sum_k s_k k\pi\int_0^1 U(x)\sin(k\pi x)\,dx\right).
 }                                                                \tag{Ferm12}
$$
In particular this series is entire on each finite set of coordinates. The assertion holds separately for each end. In the two-ended modified rectangle the limiting bottom trace has a density bounded above and away from zero relative to $\mu_P$ for fixed aspect ratio. In particular any deterministic entrance profile is unchanged. We prove these assertions below.

## 1. Starting the Gaussian evolution

For $t>0$ the one-ended law of $g=(g_k)$ is $\Psi_P(t)\nu$ by (Ferm10), using a flat distant end. The laws form an entrance law for the Ornstein–Uhlenbeck evolution with independent coordinates and rates $2\pi k$. In fact from time $t$ to $t+h$ the coefficients in the Hermite basis acquire precisely the factors of §4 of [the slice theorem](bosons.md), with damping $e^{-2\pi k h}$ per coordinate degree. The same operator acts on densities and observables by symmetry. Thus the transition, for independent standard Gaussians $g'_k$, is
$$
            g_k\ \longmapsto\
           e^{-2\pi k h}g_k+\sqrt{1-e^{-4\pi k h}}\,g'_k .
$$

Write
$$
      Y_k(t)=\frac{e{\bf1}_{k\ {\rm odd}}+\sqrt{k}\,g_k}{k\pi}.
$$
By summation by parts in [diagonal-modes §4](diagonal-modes.md) and (Ferm10) these are exactly the joint limits of the height sine averages. In particular we need no passage of a lattice test up to a corner in using these variables.

We first check the flat end $O$. In that case $Y_k(t)\to0$ in probability as $t\downarrow0$ for every $k$. Indeed the first two moments calculation (D4) applies with the upper graph set to zero in the limiting projection. More explicitly take finite rectangles with $(m-1/2-r)/W\to\infty$ and a flat upper end. The uniformly bounded upper graph after damping tends to zero in absolute entry sum by the exponential gap bound. All trace arguments for fixed $t>0$ in [diagonal-modes §§1–3](diagonal-modes.md) therefore hold with every $v_a=0$, and the calculation at $t\downarrow0$ gives vanishing second moment in the iterated limit. Weak convergence and the lower bound for limits of second moments suffice for the claim.

Take an even integer $M$ bounding the physical data in absolute value. Throughout the finite-volume comparison keep the same sign $e$. Between the models with all walls at $-M$ and $M$ the model with the actual bottom and a flat far end is stochastically ordered. Indeed the extra side factors are the same one-site fields up to constants: on the first site $X_1=(h_1-h_0+1)/2$, and on the last $X_W=(h_W-h_{W-1}+1)/2$, with the side heights fixed. Thus ordinary boundary comparison applies. The two comparison models are global shifts of the flat one. For every nonnegative finite sine polynomial $p=\sum c_k\sin(k\pi x)$ it follows that $\sum c_kY_k(t)$ lies in stochastic order between the corresponding flat variables shifted by $\pm M\int_0^1p(x)\,dx$.

Consequently as $t\downarrow0$ these vectors are tight in the countable product topology. Indeed $\sin(k\pi x)$ is a difference of nonnegative sine polynomials by $|\sin(k\pi x)|\le k\sin(\pi x)$. Every subsequential limit $(Y_k(0))$ satisfies
$$
                |\textstyle\sum c_k Y_k(0)|\le M\int_0^1 p(x)\,dx
                           \quad(p\ge0)
$$
almost surely. This holds simultaneously by separability in each finite degree. Every sine polynomial has the form $\sin(\pi x) q(\cos(\pi x))$ for a polynomial $q$. On polynomials of $\cos(\pi x)$ the resulting functional is bounded in the uniform norm by sandwiching between constants, using the positive functional for $M\,\sin(\pi x)\,dx$ plus or minus the given functional. Extend by uniform density to continuous functions. The two positive functionals bound the signed representing measure between $\pm M\sin(\pi x)\,dx$. Hence for a random profile $|U|\le M$,
$$
     Y_k(0)=\int_0^1 U(x)\sin(k\pi x)\,dx,\qquad
     a_k(U):=\pi\sqrt k\,Y_k(0)-e{\bf1}_{k\ {\rm odd}}/\sqrt k .
$$
Use the weak-* topology on the bounded ball of $L^\infty$. These countably many continuous tests separate profiles by completeness in $L^2$, hence give a measurable inverse on their compact image.

Taking the transition from times decreasing to zero to a fixed $t>0$ now identifies $\Psi_P(t)\nu$ as the Gaussian evolution from $a(U)$. The law of this initial vector is unique: in any finite dimension the transition multiplies its rescaled characteristic function by a nowhere-zero Gaussian factor. This proves existence and uniqueness of $\mu_P$. In particular $|a_k(U)|\le C\sqrt k$.

## 2. Formula for the series

By (Ferm8)–(Ferm9) and the Hermite generating function, coefficientwise on any finite set of coordinates,
$$
  \tau_P\big((s_ke^{-2\pi kt})_k\big)
       =\int \Psi_P(t)\exp\left(\sum_k\sqrt k\,s_k g_k
                                          -\tfrac12\sum_k k s_k^2\right)d\nu .
$$
For example the coefficient of $\prod s_k^{m_k}$ uses the normalized Hermite basis vector paired against $\Psi_P(t)$ with multiplier $\prod k^{m_k/2}/\sqrt{m_k!}$, by moving each annihilation operator to the vacuum as a creation operator. The right integral is entire in the indicated variables by Cauchy–Schwarz. Substituting the Gaussian law from §1 and undoing the nonzero rescalings gives
$$
          E_{\mu_P}\exp\left(\sum_k\sqrt k\,s_k a_k(U)
                                         -\tfrac12\sum_k k s_k^2\right),
$$
which is (Ferm12).

## 3. Restoring a finite opposite end

For $h>0$ write $\rho_k=e^{-2\pi k h}$. The density of the transition from $a$ to $x$ relative to $\nu$ is the product
$$
  K_h(a,x)=\prod_{k\ge1}\frac{1}{\sqrt{1-\rho_k^2}}
      \exp\left(\frac{2\rho_k a_k x_k-\rho_k^2(a_k^2+x_k^2)}
                       {2(1-\rho_k^2)}\right).
$$
For two arguments bounded by $C\sqrt k$ the product converges uniformly and is bounded above and away from zero, for $h$ bounded below by a positive constant. With just the first argument so bounded, the finite products converge in $L^2(\nu)$ in the second argument. Indeed they form a martingale of mean one and their squared norms are the finite products for $K_{2h}(a,a)$ by finite Gaussian convolution. This proves the density formula by checking marginals. More generally
$$
                   \int K_h(a,x)K_{h'}(b,x)\,d\nu(x)
                               =K_{h+h'}(a,b)
$$
by the same calculation and $L^2$ convergence. The formulas with any fixed finite-coordinate test inserted likewise reduce to the corresponding finite kernels and the tail factor, for bounded tests.

Thus in (Ferm10)–(Ferm11) the limiting law at time $0<t<t_*$ is a mixture of Gaussian bridges. First take independent $U,V$ with laws $\mu_P,\mu_Q$ and weight them by $K_{t_*}(a(U),a(V))$, then normalize. Given the two initial vectors the slice has density
$$
        \frac{K_t(a(U),x)K_{t_*-t}(a(V),x)}
                   {K_{t_*}(a(U),a(V))}
$$
relative to $\nu$. For each finite list of coordinates this tends in law to the prescribed initial vector $a(U)$ as $t\downarrow0$, by the elementary finite Gaussian bridge formula. The same holds at the other end with $V$. This proves the claimed equivalent law and identifies the entrance traces in terms of actual sine averages in the two-ended modified model.
