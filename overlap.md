# Two different end rows

Use the notation of [rows](rows.md) and [opposite](opposite.md). We give a uniform bound when the starting and ending sets are different. This also applies to a transfer band inside a longer domain. We work with a sequence of widths $W\to\infty$ and particle counts $n=W/2+O(1)$. In the opposite-phase case discard the fixed constant sector from all graph matrices. It contributes a separate unit to the overlap.

Assume $Z^A,Z^B$ are the starting and ending graphs before nonconstant-mode evolution, computed by interpolation as in the two notes. Assume both node polynomials $Q^A,Q^B$ and their reciprocals are uniformly bounded on each closed disk of radius less than one. This includes all bounded end profiles by [rows §3](rows.md). In the opposite-phase case the endpoint planes are first compressed by contraction with $u$ as there, and represent rows after at least one pair of steps.

Let $Z^A_r,Z^B_s$ denote the evolved graphs at distances $r,s$ measured in pairs of steps. These parameters may be real and need only satisfy $r,s\ge\epsilon W$ for fixed $\epsilon>0$. Then
$$
 L=I+(Z^B_s)^t Z^A_r,\qquad
 R=I+Z^A_r (Z^B_s)^t                                             \tag{F7}
$$
have uniformly bounded inverses for all sufficiently large $W$. Their inverse matrices minus the identity have uniformly bounded absolute entry sums. In particular (F4) holds at actual interior rows with these two endpoints. The statement about inverse bounds includes equal evolution times with distinct data.

## 1. Limiting graphs

Index both bases so leading modes have indices $k\le0$, and higher ones $k\ge1$. Thus use the old index minus $n$ in [rows](rows.md), and the old index minus $n-1$ in [opposite](opposite.md). Pad graphs by zeros on missing indices. Write $S_W(z)=(1+z)Q(z)$ in the former case and $S_W(z)=Q(z)$ in the latter. Along any subsequence extract a further one with the two $S_W$ converging locally uniformly in the disk to analytic nonvanishing functions $S_A,S_B$, each one at zero. This uses the same normal family bound on the reciprocals.

For $S$ either limit and $d\ge0$, let $R_d$ be the reciprocal-symmetric polynomial of order $2d$ determined through degree $d$ by $1/S$. Thus $z^{2d}R_d(1/z)=R_d(z)$. The limiting unevolved graph entries are
$$
              Z_{k,l}(S)=-[z^{k-l}] S(z)R_{k-1}(z),
                    \qquad k\ge1,\quad l\le0 .                    \tag{F8}
$$
This follows by coefficient convergence from the two interpolation formulas. The far endpoint monomial in those finite formulas never contributes to a fixed pair. For every $\eta>0$ these entries, and all their finite approximants, are bounded by $C_\eta e^{\eta(k-l)}$ as in (F3).

Extract further so $r/W,s/W$ have limits $\tau_A,\tau_B$ in $[\epsilon,\infty]$. At fixed indices the evolution multiplier converges to $q^{k-l}$ for the appropriate $q=e^{-2\pi\tau}$, by the logarithmic derivative at $\pi/2$. Consequently the two evolved graphs converge in absolute entry sum to the operators
$$
        T(S,q)_{k,l}=q^{k-l}Z_{k,l}(S)
$$
by the summable bound of [rows §3](rows.md). If either $q$ is zero, the limiting overlaps are the identity.

We will show that for $0<q_A,q_B<1$ the graph of $T_A=T(S_A,q_A)$ has trivial intersection with the orthogonal complement of the graph of $T_B=T(S_B,q_B)$ in $\ell^2(\mathbb Z)$. This suffices without any infinite determinant formula. Indeed an approximate unit null vector of $I+(Z^B_s)^t Z^A_r$ would have a norm-convergent subsequence because the product terms converge in norm to a compact operator. Its limit $v$ would give the nonzero vector $(v,T_Av)$ in that intersection. The entries are real, so transpose and adjoint agree.

## 2. Two reflection identities

Suppose $f=(f_k)_{k\in\mathbb Z}$ belongs to the intersection. Its positive tail is given by $T_A$ and its nonpositive tail by $-T_B^t$ acting on the positive tail. By (F8), for each sufficiently small $\eta>0$ these give
$$
        |f_k|\le C_\eta(q_A e^\eta)^k\ (k>0),\qquad
        |f_{-k}|\le C_\eta(q_B e^\eta)^k\ (k\ge0).
$$
Hence $f(z)=\sum_k f_k z^k$ is analytic on $q_B<|z|<1/q_A$.

The outer relation is that
$$
                    Y(z)=S_A(z) f(z/q_A)
$$
extends through the unit circle and has coefficients $Y_{1+d}=-Y_{1-d}$ for every $d\ge0$. Indeed the graph relation (F8) says
$$
                        [z^{d+1}]R_d(z)Y(z)=0 .
$$
Here $R_d$ uses $S_A$, and the convolution with the negative coefficients is absolutely convergent. The two outer coefficients of $R_d$ are one. Starting with $Y_1=0$, symmetry of $R_d$ cancels the inner terms inductively in pairs. Since $Y$ was analytic for $q_Aq_B<|z|<1$, its negative tail decays exponentially. The identity gives the same for its positive tail, proving the extension.

The inner relation is that
$$
                    X(z)=f(q_B z)/S_B(1/z)
$$
extends through the unit circle and has coefficients $X_{1+d}=X_{1-d}$. To check this, put $y_k=f_k q_B^k$. For $l\le0$ the orthogonality relation gives
$$
              y_l=-\sum_{k\ge1} Z_{k,l}(S_B)y_k .
$$
For each $k\ge1$ the Laurent series
$$
                 z^k S_B(1/z) R_{k-1}(1/z)
$$
has positive part exactly $z^k$, since $S_BR_{k-1}=1+O(z^k)$ at zero. Its nonpositive coefficients are $-Z_{k,l}(S_B)$. Thus $f(q_B z)$ is the sum of these series weighted by $y_k$. This equality holds, for example, on $1<|z|<1/(q_Aq_B)$ by the exponential decay of the positive tail of $y$ and the arbitrarily small exponential bound (F8). Dividing by $S_B(1/z)$ leaves a sum of $z^kR_{k-1}(1/z)$, each symmetric about exponent one. The sum converges uniformly on a neighbourhood of the unit circle. Indeed the coefficients of $R_{k-1}$ are bounded by $C_\eta e^{\eta k}$ and $|y_k|\le C_\eta(q_Aq_B e^\eta)^k$.

## 3. Removing the two scalar factors

Write $a_k,b_k$ for the Taylor coefficients of the analytic logarithms of $S_A,S_B$ vanishing at zero. For $k>0$ solve
$$
        g_k=q_A^k(-a_k+q_A^k g_{-k}),\qquad
        g_{-k}=q_B^k(b_k+q_B^k g_k).
$$
The denominator $1-(q_Aq_B)^{2k}$ is bounded away from zero. The logarithm coefficients have arbitrarily small exponential growth, so $g(z)=\sum_{k\ne0}g_k z^k$ is analytic on the same annulus as $f$.

By construction both
$$
          S_A(z)\exp g(z/q_A),\qquad
          \exp g(q_B z)/S_B(1/z)
$$
extend as analytic nonvanishing functions across the unit circle, invariant under $z\mapsto1/z$. Indeed their logarithms have equal coefficients at $k,-k$, given respectively by $q_A^k g_{-k}$ and $q_B^k g_k$ for $k>0$, which decay exponentially.

Now $F=f\exp(-g)$ has outer coefficients of $F(z/q_A)$ antisymmetric about exponent one and inner coefficients of $F(q_B z)$ symmetric about exponent one, by division in §2. For $d\ge0$ this gives
$$
             F_{1+d}=-q_A^{2d}F_{1-d}
                     =q_B^{-2d}F_{1-d}.
$$
Every coefficient vanishes, proving trivial intersection.

This proves the operator bound for $L^{-1}$. The absolute entry sum for $L^{-1}-I$ follows by $L^{-1}-I=-(L-I)+(L-I)L^{-1}(L-I)$, as in [rows §4](rows.md), and the bounds for $R^{-1}$ by $R^{-1}=I-Z^A_r L^{-1}(Z^B_s)^t$. This concludes (F7).
