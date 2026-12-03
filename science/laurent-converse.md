# A Laurent approximation bound for hidden cycles

Let $`S`$ be the unknown permutation matrix of a single cycle on a known number of labels. A query is the coherent selection of $`I`$, $`S`$, or $`S^\dagger`$ according to a direction register. Each separately controlled forward or inverse invocation is a special case. For a circuit $`U_S`$ with a designated ancilla initialized and projected onto zero, write

```math
B_S=(\langle 0|\otimes I)U_S(|0\rangle\otimes I).
```

The contract is $`\lVert B_S-f(S)\rVert \le\varepsilon`$ in operator norm for every allowed $`S`$, where $`f(S)`$ is defined on the eigenvalues of $`S`$ by the spectral theorem. The block $`B_S`$ is a contraction. Inter-query gates may act on all registers and may depend on the dimension and target function. Their dependence on the unknown permutation comes through the charged queries.

**Finite-cycle theorem.** Suppose $`q\lt L/2`$ queries suffice on every single cycle on $`2L`$ labels. There is a Laurent polynomial $`A(z)=\sum_{k=-q}^{q}a_kz^k`$ satisfying

```math
\max_{z^L=-1}|A(z)|\le 1,
\qquad
\max_{z^L=-1}|A(z)-f(z)|\le\varepsilon.
```

**Dimension-uniform theorem.** Let $`f`$ be continuous on the unit circle with $`\max_{|z|=1}|f(z)|\le1`$. Define $`D_\varepsilon(f)`$ as the smallest Laurent degree of a polynomial bounded by one on that circle and within uniform error $`\varepsilon`$ of $`f`$, with value $`+\infty`$ if no such polynomial exists. The dimension-uniform query cost is at least $`D_\varepsilon(f)`$. The [synthesis bound and one-query examples](query-separation.md) show what this lower bound permits.

## A family of single cycles

For the lower bound, label the vertices by $`(j,b)`$, with $`j\in\mathbb Z/L\mathbb Z`$ and $`b\in\{0,1\}`$. Choose signs $`\chi_j\in\{-1,1\}`$ conditioned on $`\prod_j\chi_j=-1`$, and set

```math
S_\chi|j,b\rangle=|j+1,b\oplus (1-\chi_j)/2\rangle.
```

After $`L`$ steps the position returns to its starting point and the sheet bit flips. After $`2L`$ steps both return. Each choice therefore gives one $`2L`$-cycle. The sheets describe the proof instances and impose no restriction on the circuit.

In the subspace spanned by $`|j,-\rangle=|j\rangle\otimes (|0\rangle-|1\rangle)/\sqrt2`$, the restriction $`T_\chi`$ of the shift sends $`|j\rangle`$ to $`\chi_j|j+1\rangle`$. Let $`\delta_j=1`$ for $`j\lt L-1`$ and $`\delta_{L-1}=-1`$, and use $`T=T_\delta`$ as a reference shift. Define $`D_\chi=\mathrm{diag}(d_j)`$ by $`d_0=1`$ and $`d_{j+1}=\delta_j\chi_jd_j`$. The recurrence closes because the two sign patterns have the same total product. Then $`T_\chi=D_\chi T D_\chi`$ and $`T^L=-I`$. The eigenvalues of $`T`$ are all $`L`$ distinct solutions to $`z^L=-1`$, since $`|0\rangle,T|0\rangle,\ldots,T^{L-1}|0\rangle`$ form a basis.

## Averaging the circuit block

Let $`B_\chi^-`$ be the compression of $`B_{S_\chi}`$ to the minus-sheet subspace. This compression is a contraction and satisfies $`\lVert B_\chi^- - f(T_\chi)\rVert \le\varepsilon`$. Every entry of a query matrix for this family has degree at most one in the signs. Indeed, the two possible sheet transitions have indicator amplitudes $`(1\pm\chi_j)/2`$ on edge $`j`$, with the same dependence on that sign for the inverse query. The identity branch has no sign dependence. Matrix multiplication through $`q`$ queries, followed by fixed projections, gives each entry of $`B_\chi^-`$ degree at most $`q`$. Reducing squares of signs to one makes these polynomials multilinear.

Undo each sign gauge before forming the average.

```math
M=\mathbb E_\chi[D_\chi B_\chi^- D_\chi].
```

The triangle inequality gives $`\lVert M\rVert \le1`$ and $`\lVert M-f(T)\rVert \le\varepsilon`$. For positions $`j`$ and $`i`$, let $`A_{ji}`$ be the forward arc of edges from $`j`$ to $`i`$. The gauge factor in entry $`(i,j)`$ is

```math
d_i d_j=\prod_{e\in A_{ji}}\delta_e\chi_e.
```

On the constrained sign ensemble, a sign monomial has zero expectation unless its reduced edge set is empty or the full cycle. To see this, flip one sign inside that set and one outside it. This preserves the ensemble and changes the sign of the monomial. Applying this to the product of the gauge factor and a monomial of $`(B_\chi^-)_{ij}`$ shows that the monomial can survive only if its edges equal $`A_{ji}`$ or its complement. Both have more than $`q`$ edges when the cyclic distance between $`i`$ and $`j`$ exceeds $`q`$. Consequently $`M_{ij}=0`$ at all those distances.

Average over translated positions using the reference shift.

```math
\widetilde M=\frac1L\sum_{r=0}^{L-1}T^r M T^{-r}.
```

Translation preserves cyclic distance, contraction, and the error bound relative to $`f(T)`$. The identity $`T^L=-I`$ gives $`[T,\widetilde M]=0`$. Since $`q\lt L/2`$, the vectors $`T^k|0\rangle`$ for $`-q\le k\le q`$ span exactly the allowed support of the zeroth column. There are unique $`a_k`$ such that $`\widetilde M|0\rangle=\sum_{k=-q}^{q}a_k T^k|0\rangle`$. Commutation extends this identity to the basis obtained by shifting $`|0\rangle`$. Thus $`\widetilde M=A(T)`$, and diagonalization gives the two finite-grid bounds.

## Passing to the unit circle

Under a dimension-uniform query budget $`q`$, take an increasing sequence of $`L\gt 2q`$ and apply the finite theorem in each dimension. For the resulting polynomials $`A_L`$, discrete Fourier orthogonality gives

```math
a_{L,k}=\frac1L\sum_{z^L=-1} A_L(z)z^{-k}.
```

Thus $`|a_{L,k}|\le1`$ for all $`L`$ and $`k`$. With $`q`$ fixed, some subsequence converges coefficient by coefficient, hence uniformly on the circle, to a Laurent polynomial of degree at most $`q`$. For any point on the circle, take the nearest antiperiodic point along this subsequence. Density, continuity of $`f`$, and uniform convergence pass both bounds to the point. Applying this to every point proves $`D_\varepsilon(f)\le q`$.

The finite statement already applies to the antiperiodic grid of a single dimension. Its use for walk powers pairs a Fourier witness with that grid, so the walk lower bound can be proved at cycle sizes of order the walk horizon.

## Antecedents

The two-sheet parity construction has a predecessor in González, Trivedi, and Cirac, [*Quantum algorithms for powering stable Hermitian matrices*](https://arxiv.org/abs/2103.08329), Lemma 13 and Theorem 4. Their construction gives a scalar-powering obstruction for general sparse matrices and an irreducible stochastic perturbation. [*Quantum Group Escape*](https://github.com/GoGoKo699/Quantum-Group-Escape/blob/ed88fcb2c1e3457b1d3d9d374999f2f1a5218984/science/group-quantiles.md) uses sign degree in exact group representations to bound random-unitary channel error in diamond norm. Here the odd global twist fixes the single-cycle promise, and the two averages turn arbitrary coherent circuit blocks into Laurent polynomials.
