# Polynomial bounds for changing one interval

Use either comparison sign in [flat-windows §2](flat-windows.md). Given a uniform bound on the end heights, choose the fixed even integer $A$ used there. For any admissible change by two, up or down, along $d$ consecutive interior even sites, we have
$$
     \frac{G(P\pm 2{\bf1}_I)}{G(P)}
          \le C_A(1+d)^{2A^2+A}, \qquad
     |Q_{ab}|\le C_A(1+|a-b|)^{2A^2+A}.                    \tag{Poly1}
$$
This strengthens (Flat2) and the first line of (Flat3). The amplitude estimate includes the version with bounded unequal lateral levels. The proof uses a relative determinant expansion at consecutive steps.

## 1. Expanding the flat kernel

Recall $h_k$ and $w_*$ from [plateaux §1](plateaux.md). Write $K_n(k)=1/(2n\sin(\pi k/(2n)))$, with derivatives in its real argument. For every fixed $M\ge1$ and integer $k$ at distance $D\ge1$ from $2n\mathbb Z$,
$$
  h_k=w_*K_n(k)+\sum_{s=1}^M c_s K_n^{(2s)}(k)+O_M(D^{-2M-3}),
  \qquad c_s=\frac{(-1)^s w_0^{(2s)}(0)}{(2s)!}.            \tag{Poly2}
$$
To verify this, subtract $w_*(1-y/\pi)$ from $w_0(y)$ on $[0,\pi]$. Its contribution before subtraction is $w_*K_n(k)$ by [exact §1](exact.md). The remainder vanishes at both ends and is smooth with all its even derivatives zero at $\pi$, since $w$ in [pulse §1](pulse.md) is odd at zero and $w_0(y)=w((\pi-y)/2)$. Integrate the sine coefficients with normalization $1/\pi$ by parts to get, at nonzero frequency $m$,
$$
 \sum_{s=1}^M\frac{(-1)^s w_0^{(2s)}(0)}{\pi m^{2s+1}}
       +O_M(|m|^{-2M-3}).
$$
The midpoint transform sums these coefficients at $m=k+2nl$ with signs $(-1)^l$ by absolute convergence. The remainder sums to the indicated error. The main terms follow by differentiating the partial fraction identity
$$
  K_n(k)=\frac1\pi\sum_{l\in\mathbb Z}\frac{(-1)^l}{k+2nl}
$$
in symmetric order, with absolute convergence after differentiation.

## 2. Two groups of jumps

Take $m$ full pairs at positions $a$ and $m$ empty pairs at positions $b$ with $m$ fixed. The $a$ form a group of bounded diameter, as do the $b$, and each cross distance is $d+O_m(1)$ as $d\to\infty$. The bounds may depend on the fixed group diameters. We allow groups alongside the ends of the strip. Put
$$
  \theta_j=\frac{(j-1/2)\pi}{2n},\qquad t_j=\sin^2\theta_j.
$$
After row and column signs, the reduced determinant of [flat-windows §1](flat-windows.md) has entries $R_{ba}=h_{b-a}\pm h_{b+a-1}$. Both indices have distance at least $d-O_m(1)$ from $2n\mathbb Z$. The leading matrix from (Poly2) is
$$
       L_{ba}=\frac{w_*}{n}\frac{X(\theta_b)Y(\theta_a)}{t_b-t_a},
 \quad (X,Y)=(\sin,\cos)\ \text{or}\ (\cos,\sin)
$$
respectively. We prove
$$
       \det R=(1+O_m(d^{-2}))\det L,\qquad
       |\det L|\ge c_m d^{-2m^2-m}.                            \tag{Poly3}
$$

Let $S$ and $C_0$ be the maxima of sine and cosine on the $2m$ angles. Use the normalization
$$
   B=(d/n)S C_0,\qquad u_j=(t_j-t_{\min})/B,
   \qquad t_{\min}=\min_j t_j .
$$
Here $SC_0\ge c d/n$, by the span. All $u_j$ are bounded, the two group intervals in $u$ have distance bounded below, and any distinct $u_i,u_j$ have distance at least $c_m d^{-2}$. Indeed
$$
 |t_i-t_j|=\sin|\theta_i-\theta_j|\,\sin(\theta_i+\theta_j).
$$
The second factor is at most $2SC_0$, and for cross pairs at least $cSC_0$ since the larger angle has sine comparable to $S$ and the smaller cosine comparable to $C_0$. For arbitrary pairs each sine is at least $c_m S/d$ and each cosine at least $c_m C_0/d$, by the bounded span in units of $d$ and half-step distance to either endpoint. At least one of sine and cosine at any given angle is at least $1/\sqrt2$. Hence $\sin(\theta_i+\theta_j)\ge c_m SC_0/d$. These facts give all the stated bounds.

Factor $w_*X(\theta_b)/(nB)$ out of each row and $Y(\theta_a)$ out of each column. Each paired product is at least $c_m d^{-3}$. The normalized leading kernel is $1/(u_b-u_a)$. Its absolute determinant is bounded below by $c_m d^{-2m(m-1)}$ by the Cauchy formula and the lower bounds on the within-group differences. This proves the second assertion of (Poly3).

## 3. Keeping the Vandermonde factors

In the two terms defining $L_{ba}$ before combination, differentiation in the real index $b$ differentiates both arguments with coefficient one. After the same row and column factors, the $s$th correction in (Poly2) therefore becomes
$$
      \frac{c_s}{w_*}\mathcal D^s\left(\frac1{u_b-u_a}\right),
\quad
 \mathcal D=\left(\frac\pi{2n}\right)^2
 \left(\frac{4t(1-t)}{B^2}\partial_{u_b}^2
       +\frac{\lambda-8t}{B}\partial_{u_b}-1\right),           \tag{Poly4}
$$
where $t=t_{\min}+Bu_b$ and $\lambda=6$ for $X=\sin$, $2$ for $X=\cos$. This follows by conjugating $\partial_{\theta_b}^2$ by $X(\theta_b)$.

On the group interval of $u_b$ every coefficient, together with all derivatives of fixed orders, is $O_m(d^{-2})$. Indeed $t(1-t)\le S^2C_0^2$ and $B\ge c(d/n)^2$. Differentiating $t$ contributes $B$. The group intervals are separated. Thus every correction in (Poly4) and all its mixed derivatives of fixed orders on their product are $O_{m,M}(d^{-2})$.

Temporarily discard the raw remainders in (Poly2). Take successive Newton divided differences in rows and columns, using the first $j$ nodes at output index $j$ in increasing order for each group. This divides the determinant by the two within-group Vandermondes. Every resulting correction entry is $O_{m,M}(d^{-2})$, by the mixed derivative bound of orders at most $m-1$ in each variable and the divided difference mean value theorem applied in each variable. The leading entries are bounded by the same reasoning. By the Cauchy determinant formula the transformed leading determinant has absolute value $\prod_{b,a}|u_b-u_a|^{-1}$, bounded below uniformly. Hence the relative error for the truncated matrix is $O_{m,M}(d^{-2})$.

Finally take $M=2m^2+m$. In the original matrix before any factoring, each discarded error is $O_m(d^{-2M-3})$ and the remaining entries are bounded. The resulting determinant error is therefore $O_m(d^{-2M-3})$, sufficient by the second bound of (Poly3). This proves (Poly3) in full.

## 4. Application

Use the shortening, bounded repairs, exterior comparison and lowering of the common interior in [flat-windows §2](flat-windows.md) through the pair of plateaux. Keep all jumps at their original positions. The denominator relative to flat is the absolute reduced determinant divided by $2^A$, with two groups of $A$ consecutive jumps at distance $d+O_A(1)$. It is at least $c_A d^{-2A^2-A}$ by (Poly3). The numerator relative to flat is bounded above by a constant since its reduced matrix has fixed size and bounded entries. All earlier repairs cost only a bounded factor. The same applies with unequal lateral heights as the two bounding profiles have constant exterior and bounded lengths are covered by repair alone. This yields the amplitude bound in (Poly1). The single-column replacement argument of [plateaux §2](plateaux.md) then gives the projection bound.
