# A diagonal rectangle with oscillating data

Here $a=b=1,c=\sqrt2$. On face centers $(x,y)$ use diagonal coordinates $i=x+y,\ t=x-y$, with $i\equiv t\bmod2$. Take
$$
          0\le i\le W,\qquad 0\le t\le 2m
$$
with $W$ even and $2m/W$ tending to a finite strictly positive number. After scaling by $W$ and a fixed similarity these domains converge to an ordinary rectangle. In this note the two lateral heights ($i=0,W$) are zero. On $t=0$ and $t=2m$ prescribe periodic profiles on the even indices. The two profiles can differ. For each profile $v$ require the following.

* The profile is indexed by even integers with $v_{-i}=-v_i$ and $|v_i-v_{i-2}|\le2$, all values even.
* A fixed period $p$, divisible by four, divides $W$. The two periods may differ.

Then the **uncentered** limit is the Dirichlet GFF of variance parameter $4/\pi$ in the senses of [the decomposition](split.md). For example take the period $+,+,-,-,-,-,+,+$, with even-site wall heights $0,2,0,-2,0$ per period. Arbitrarily large fixed excursions are allowed. Both period means are zero by the reflection condition. For all sufficiently large $m,W$ these are admissible data, by parity and the graph Lipschitz criterion. Along any single side the distance bound follows from unit change per coordinate step, across adjacent sides one endpoint has value zero and the bound follows from the distance to that side, and opposite sides are far apart. One can of course add a common constant. The proof does not cover arbitrary periods or all approximations of a diagonal side.

## 1. Zigzag rows

Take the zigzag at even time $2r$ to consist of the even sites at that time and the odd sites one step above it. At the top use the odd sites one step **below** the top row instead. Encode a zigzag by its set of upward increments from left to right, $n=W/2$ occupied sites among $1,\ldots,W$. Each end profile $v$ specifies a particle count
$$
                  b_j=1+(v_{2j}-v_{2j-2})/2
$$
on the pair $(2j-1,2j)$. For $b_j=0,2$ the intermediate height is forced. For $b_j=1$ the two possibilities, one particle in either position, have equal initial weight because the adjacent square outside the domain is absent. Thus the end vector of allowed occupation sets is the list of maximal minors of the $W$ by $n$ matrix $E(v)$ obtained by concatenating, in pair order, no column, the one column $e_{2j-1}+e_{2j}$, or both coordinate columns in order, as $b_j=0,1,2$. Every allowed minor is one. Here $e_i$ denotes a coordinate vector. Denote the two end matrices by $E_P,E_Q$ in bottom-to-top order.

Updating an interior zigzag vertex changes just the two steps around it. If both go the same way, the only transition has weight one. Otherwise, keeping that height has weight $c$ and changing it has weight one. These are exactly the minors (including sizes zero and two) of
$$
                     \begin{pmatrix}c&1\\1&c\end{pmatrix}
$$
since $c^2-1=1$. The vertices of one parity are updated simultaneously, with each complete square accounted for once. The two fixed lateral vertices have no interaction when they are updated.

Let $S$ exchange sites in the pairs $(1,2),(3,4),\ldots,(W-1,W)$ and let $T$ exchange them in $(2,3),(4,5),\ldots,(W-2,W-1)$. Choose $e=1$ or $-1$ and put $T_{11}=e,\ T_{WW}=-e$. We consider the two modified systems with one-particle matrices
$$
                  A=cI+S,\qquad B=cI+T .
$$
Here $A$ updates odd vertices and $B$ updates even vertices. In each even update the modified end weights are $(c+e)^{X_1}$ and $(c-e)^{X_W}$ for the current occupation indicators. The actual model has both factors one. Since the lateral heights are zero, $X_1$ is increasing in the first interior height and $X_W$ decreasing in the last one. Thus by FKG the $e=1$ model dominates the true law and the $e=-1$ model is dominated by it. No comparison among the two endpoint multipliers considered as particle fugacities is needed.

In the one-particle space the full transfer is $B(AB)^{m-1}$, with the modified many-particle weights given by its minors by Cauchy–Binet. In the following, products act from the rightmost factor first. Row $r$ in the convention above is reached just after $(AB)^r$, $0\le r<m$.

## 2. Diagonalization

Write
$$
       C=S+T,\qquad J=S-T,\qquad
       D=\exp\{\tfrac12\operatorname{arctanh}(J/(2c))\}.
$$
Both $S$ and $T$ are symmetric involutions. Hence $CJ=-JC$, $J^2+C^2=4I$. The power series for $D$ and its inverse converge with room to spare since $\|J\|\le2$. Put
$$
               \mathcal L=\sqrt{I+C^2/4}+C/2.
$$
We have
$$
            D B D=\mathcal L,\qquad D^{-1} A D^{-1}=\mathcal L,
        \qquad AB=D\mathcal L^2D^{-1}.                            \tag{D1}
$$
Indeed $DCD=C$ while $D^2(cI-J/2)=\sqrt{2I-J^2/4}$, and the second identity uses $-J$.

The eigenvectors of $C$ are the columns of $V$ given by
$$
     V_{jk}=\sqrt{2/W}
       \begin{cases}
           \cos((j-1/2)\theta_k),&e=1,\\
           \sin((j-1/2)\theta_k),&e=-1,
       \end{cases}
      \qquad \theta_k=(k-1/2)\pi/W,\quad 1\le k\le W .
$$
These statements follow from the three-term recurrence and even reflection at one end and odd reflection at the other. The columns have unit norm by the double-angle sum and are orthogonal by the distinct eigenvalues $2\cos\theta_k$. In this basis $\mathcal L^2$ has eigenvalues
$$
                 \lambda_k=\exp(2\operatorname{arsinh}(\cos\theta_k)).
$$

## 3. Planes at the two ends

In spectral coordinates consider the column span of $V^tD^{-1}E_P$, and separately the analogous one with $E_Q$. Split after its first $n$ rows. We prove in [the periodic interpolation lemma](period.md) that it is the graph of a matrix $Z$ from the first to the second block, for each end separately, with uniformly bounded norm and, for fixed $a,b\ge1$,
$$
            Z_{a,n+1-b}\longrightarrow -e\,{\bf1}_{a=b}.          \tag{D2}
$$
The row $a$ of $Z$ refers to spectral index $n+a$.

Set $\Lambda=\operatorname{diag}(\lambda_k)$, with leading and trailing blocks $\Lambda_0,\Lambda_1$, and $s=m-\tfrac12-r$. Use $Z_r=\Lambda_1^r Z(P)\Lambda_0^{-r}$ and $Z_s=\Lambda_1^s Z(Q)\Lambda_0^{-s}$ for the two ends respectively. As in [the row generating determinant](rows.md) and by (D1), the particle set has correlation kernel
$$
     D V \mathcal P_r V^t D^{-1},\qquad
     \mathcal P_r=\binom{I}{Z_r}(I+Z_s^t Z_r)^{-1}
                           (I,Z_s^t).                              \tag{D3}
$$
Indeed the span from the initial row is that of $DV\Lambda^r V^tD^{-1}E_P$. The transpose of the remaining transfer applied to the terminal columns has span $D^{-1}V\Lambda^s V^t D^{-1}E_Q$ since $B=D^{-1}\mathcal L D^{-1}$. These two different outside changes of coordinates are inverse transposes.

The [diagonal mode estimates](diagonal-modes.md) finish the proof.
