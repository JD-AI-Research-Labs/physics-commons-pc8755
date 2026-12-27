# A uniform angle criterion for diagonal data

The following version of [the current argument](currents.md) has no periodicity assumption. Use the same diagonal rectangles, lateral heights zero, and **any** uniformly bounded admissible deterministic end heights. For each end and for both choices of sign require the smallest singular value of
$$
                          V_0^tD^{-1}E
$$
to be bounded below uniformly in the width. Here $E$ is the actual matrix of the end, and $V_0$ consists of the first $W/2$ columns of [the spectral basis](diagonal.md). This is equivalent to existence and uniform boundedness of the end graphs, since the singular values of $D^{-1}E$ are bounded above and away from zero.

Then the centered conclusion of [the separated changes theorem](defect.md) holds. Along a subsequence with convergent graph entries the limiting means of the boundary sine tests of [diagonal-modes §4](diagonal-modes.md) are given by $2m_k(e)/(k\pi)$ using (D13) for the corresponding end. The condition concerns four finite matrices at each size. It does not assert that every sequence of bounded profiles satisfies the singular value bound.

We need only replace the small perturbation proof of invertibility in [currents §2](currents.md). Indeed §1 there still proves (D11) for both weak limits. The rest of §§2–4 needs invertibility at any fixed $0<t<t_*$, and also at $t=0$ and $t=t_*$ for the end limits. The products in the inverses are norm continuous on the closed interval, as checked there, so pointwise invertibility suffices.

## 1. Two circle identities

Write $W$ here for either limiting graph space, and identify a square-summable sequence with its Fourier function on the unit circle, using $z^j$ for index $j$. For any $u\in W$, $v\in W^\perp$,
$$
       u(z)\overline{v(z)}+u(1/z)\overline{v(1/z)}=0
                       \quad\text{almost everywhere}.              \tag{D15}
$$
This follows by testing the integrable product against all cosines including the constant. Indeed cosine multiplication preserves $W$ by (D11), and uniqueness of Fourier coefficients proves (D15).

There is a unique $f\in W$ with nonpositive part $1$ and a unique $v_0\in W^\perp$ with positive part $z$, by the graph representations of these two spaces. Put $g(z)=zv_0(1/z)$. Then $f,g$ have real coefficients, no negative modes and constant coefficient one. We use the same letters for their analytic functions in the disk. Applying (D15) to $f,v_0$ yields
$$
                       (fg)(z)=-z^2(fg)(1/z).
$$
The product has no negative coefficients, by approximation in $L^2$ of the two factors, so the identity forces
$$
                             f(z)g(z)=1-z^2 .
$$
This also holds throughout the disk by equality of the Taylor coefficients. Both factors are zero-free there. The same test with just one of $f,v_0$ gives
$$
 \begin{aligned}
      u(z)g(z)&=-z^2 u(1/z)g(1/z), && u\in W,\\
      v(z)f(1/z)&=-v(1/z)f(z),     && v\in W^\perp .
 \end{aligned}                                                    \tag{D16}
$$

## 2. A null vector would satisfy both conditions

Use the notation of [currents §2](currents.md). Write $q=\exp(-2\pi t)$, $r=\exp(-2\pi(t_*-t))$, $Q=qr<1$. A null vector $x$ of $I+B_t^t A_t$ gives $y=(x,A_t x)$ with $x=-B_t^t y_{>0}$, using the real matrices on complex sequence spaces. The Laurent series
$$
                        Y(w)=\sum_j y_j w^j
$$
is analytic on $r<|w|<1/q$ with $L^2$ radial boundary values
$$
                 Y(z/q)\in W_P,\qquad Y(rz)\in W_Q^\perp ,
$$
where $W_P,W_Q$ are the end graphs. In fact multiplication of the outer coefficients by $q^{-j}$ removes the output damping from $A_t$ and puts $q^{-j}$ on the nonpositive input coefficients. The inner coefficients obey the transpose relation by the same calculation with $r^j$. The weighted sequences are square summable by boundedness of the graphs. These arguments include $q=1$ or $r=1$.

We now multiply $Y$ by an analytic function to implement both tests of (D16) at once. Let
$$
   \log g_P(z)=\sum_{j\ge1}a_j z^j,\qquad
   \log f_Q(z)=\sum_{j\ge1}b_j z^j
$$
use the analytic logarithms zero at the origin. Choose
$$
        U_j=Q^j(b_j+V_j),\qquad V_j=Q^j(a_j+U_j).
$$
These equations have a unique solution with exponentially decaying coefficients, since the $a_j,b_j$ grow at most subexponentially and $1-Q^{2j}\ge1-Q^2$. Form
$$
 F(w)=Y(w)g_P(qw)f_Q(r/w)
          \exp\left(\sum_{j\ge1} U_j(qw)^j+V_j(r/w)^j\right).
$$
At the outer circle the multiplier beyond $Y(z/q)g_P(z)$ is a smooth function invariant under $z\mapsto1/z$, since its logarithm has equal coefficients at opposite indices by the equation for $U_j$. Likewise at the inner circle the extra multiplier beyond $Y(rz)f_Q(1/z)$ is symmetric by the equation for $V_j$. The boundary products are radial limits in $L^1$, by the $L^2$ convergence for each of the two possibly nonsmooth factors. Thus
$$
      F(z/q)=-z^2 F(1/(qz)),\qquad F(rz)=-F(r/z).
$$
For the Laurent coefficients of $F$ these relations pair indices $j,2-j$ at the outer circle and $j,-j$ at the inner circle, with nonzero radial multipliers. In particular coefficients 1 and 0 vanish respectively. The two pairings propagate this to all odd and all even indices. Hence $F=0$, so $Y=0$ and $x=0$. Since at least one of the two damped matrices is trace class, the Fredholm alternative gives invertibility as required.
