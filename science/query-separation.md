# Synthesis and an exact one-query separation

Write $`Q_\varepsilon(f)`$ for the dimension-uniform query cost in the [hidden-cycle model](laurent-converse.md). For continuous $`f`$ bounded by one on the unit circle, the dimension-uniform bounds are

```math
D_\varepsilon(f)\le Q_\varepsilon(f)\le2D_\varepsilon(f).
```

The lower bound follows from [sign and translation averaging](laurent-converse.md#averaging-the-circuit-block). The upper bound uses established generalized quantum signal processing. The one-query problem admits a sharper converse that explains why the factor of two can be necessary.

## Two-way Laurent synthesis

Let $`A(z)=\sum_{k=-m}^{n}a_kz^k`$ with $`m,n\ge0`$ and $`|A(z)|\le1`$ on the unit circle. The analytic polynomial $`z^m A(z)`$ has degree at most $`m+n`$ and the same modulus on the circle. Generalized quantum signal processing realizes this analytic polynomial as a single-qubit block using $`m+n`$ positive controlled queries and fixed qubit rotations. In an eigenphase sector $`z`$, a positive query controlled on a rank-one subspace $`\Pi`$ of the signal qubit acts as $`I-\Pi+z\Pi`$. Replace any $`m`$ positive factors by

```math
\Pi+z^{-1}(I-\Pi)=z^{-1}(I-\Pi+z\Pi).
```

Each replacement uses one inverse query on the complementary control and multiplies the whole signal by $`z^{-1}`$ in that sector. The replacements yield the block $`A(S)`$ in $`m+n`$ calls. Taking $`m=n=D_\varepsilon(f)`$ proves the upper bound. This is a query guarantee with one signal qubit for separately controlled calls. Angle finding and finite-precision synthesis are separate costs.

The analytic synthesis is due to Motlagh and Wiebe, [*Generalized Quantum Signal Processing*](https://doi.org/10.1103/PRXQuantum.5.020368). The Laurent version with separate forward and inverse counts appears explicitly in Theorem 1 of [*Ground State Preparation via Dynamical Cooling*](https://arxiv.org/abs/2404.05810).

## The one-query coefficient bound

Consider the one-call model allowing a single ternary selection of identity, successor, and predecessor. On the sign family from the [converse](laurent-converse.md#a-family-of-single-cycles), let $`O_+`$ be the known selection using the untwisted position increment, with every edge sign equal to one. Factoring this reference from the actual oracle gives

```math
O_\chi=O_+\left(\Pi_\varnothing+\sum_{e\in\mathbb Z/L\mathbb Z}\chi_e\Pi_e\right).
```

The $`\Pi_e`$ are mutually orthogonal projectors. The projector $`\Pi_e`$ collects query states on the minus sheet whose selected direction crosses edge $`e`$. In the forward branch this is input position $`e`$, and in the reverse branch it is position $`e+1`$. The projector $`\Pi_\varnothing`$ covers the identity branch and the plus sheet, where there is no sign dependence. All projectors include the identity on spectator registers.

For a one-query circuit, let $`W,V`$ be the fixed isometries from the minus-sheet system to the full query space that incorporate the known gates, reference oracle, and the prescribed ancilla state. Then the circuit block restricted to that sheet is

```math
B_\chi^-=V^\dagger\left(\Pi_\varnothing+\sum_e\chi_e\Pi_e\right)W.
```

Take $`L\ge3`$. The constrained sign law has $`\mathbb E\chi_e=0`$ and $`\mathbb E\chi_e\chi_{e'}=\mathbf1_{e=e'}`$. For $`k\in\{-1,0,1\}`$, write $`e(j,k)`$ for the edge crossed from $`j`$ to $`j+k`$, with $`e(j,0)=\varnothing`$. In the gauge average, exactly the $`e(j,k)`$ projector survives in entry $`(j+k,j)`$, multiplied by the reference sign from $`T^k`$. The signed translation average removes that sign when extracting the Laurent coefficient:

```math
a_k=\frac1L\sum_j\langle V(j+k)|\Pi_{e(j,k)}|W(j)\rangle.
```

Here $`W(j)=W|j\rangle`$ and likewise for $`V`$. For a fixed input site $`j`$, the three projectors in this sum refer to its two incident edges and the constant branch. They are distinct. For a fixed output site $`i=j+k`$ the same property holds. Hence

```math
\begin{aligned}
\sum_{k=-1}^{1}|a_k|
&\le \frac1L\sum_{j,k}
    \lVert \Pi_{e(j,k)}V(j+k)\rVert \,
    \lVert \Pi_{e(j,k)}W(j)\rVert \\
&\le \frac1L
  \left(\sum_{j,k}\lVert \Pi_{e(j,k)}V(j+k)\rVert ^2\right)^{1/2}
  \left(\sum_{j,k}\lVert \Pi_{e(j,k)}W(j)\rVert ^2\right)^{1/2}\\
&\le1.
\end{aligned}
```

The last step groups the first sum by the output site and the second by the input site, then uses orthogonality and the isometry conditions. By the same coefficient compactness argument as in the [circle converse](laurent-converse.md#passing-to-the-unit-circle), the bound holds for a continuum approximant under a dimension-uniform budget of one.

## The one-query minimax error

The optimal dimension-uniform one-query error is exactly

```math
\min_{|a_{-1}|+|a_0|+|a_1|\le1}
\max_{|z|=1}\big|f(z)-(a_{-1}z^{-1}+a_0+a_1z)\big|.
```

The lower bound is the coefficient bound above. For the upper bound, prepare a label state with amplitudes $`e^{i\arg(a_k)}\sqrt{|a_k|}`$ on $`k=-1,0,1`$ and project onto a second label state with amplitudes $`\sqrt{|a_k|}`$ there. Complete both to unit vectors with their leftover weight on two distinct padding labels. A single direction query between preparation and projection contributes $`a_k S^k`$ on each retained label. Choose the identity direction on the padding labels. Their contribution vanishes because their supports are disjoint. Both state changes are fixed gates, and projection means taking the zero block after the adjoint of the second preparation.

## A degree-one filter requiring two calls

Take

```math
f_*(z)=\frac{1+z-z^{-1}}{\sqrt5}.
```

For $`z=e^{i\theta}`$ its modulus is $`\sqrt{1+4\sin^2\theta}/\sqrt5`$, so it is a degree-one contraction. Its coefficient norm is $`3/\sqrt5`$, above the one-query bound. The exact error threshold has a simple geometric form. Average any proposed approximant in the coefficient ball under coefficient conjugation and under $`z\mapsto-z^{-1}`$. Both symmetries preserve the coefficient ball and the uniform distance to $`f_*`$. Convexity of that distance allows a real approximant $`a+b(z-z^{-1})`$ with $`|a|+2|b|\le1`$. Its error is

```math
\sqrt{(a-1/\sqrt5)^2+(2b-2/\sqrt5)^2}.
```

The nearest point to $`(1,2)/\sqrt5`$ in the diamond $`|a|+|2b|\le1`$ is its orthogonal projection onto the positive edge $`a+2b=1`$. Thus the minimum one-query error is

```math
\varepsilon_{1,*}=\frac{3/\sqrt5-1}{\sqrt2}\approx0.24158.
```

Two calls implement $`f_*`$ exactly by Laurent synthesis. For every $`0\le\varepsilon\lt \varepsilon_{1,*}`$, the Laurent degree is one and the query cost is two. This establishes the factor-two gap for the dimension-uniform theorem, even with the ternary oracle available.
