# Biased walks on a hidden cycle

Let $`S`$ be the successor of a single cycle, presented through coherent successor and predecessor access. For a known forward probability $`p\in[0,1]`$ and integer time $`t`$, define

```math
P=pS+(1-p)S^\dagger,\qquad
d=|2p-1|t.
```

**Theorem.** For $`t\ge 4096`$ and $`0\lt \varepsilon\le \varepsilon_0=e^{-8}/24`$, the query cost of a normalization-one block encoding of $`P^t`$ with operator-norm error at most $`\varepsilon`$ is

```math
\Theta\!\left(\min\!\left\{t,\ d+\sqrt{t\log(1/\varepsilon)}\right\}\right).
```

The constants are uniform in $`p,t,\varepsilon`$. The upper bound works at every cycle length. The lower bound is worst case over hidden cycles of each size $`2L`$ with $`L\ge4t`$, even for a multiplexed successor, predecessor, and identity query. It concerns the unnormalized block and is independent of the probability of postselecting that block on a particular input.

## Positive Laurent expansion and its circuit

Let $`K_t`$ be the sum of $`t`$ independent random variables taking values $`+1`$ with probability $`p`$ and $`-1`$ with probability $`1-p`$. The two powers of $`S`$ commute, giving the exact Laurent expansion

```math
P^t=f(S),\qquad
f(z)=\bigl(pz+(1-p)z^{-1}\bigr)^t
    =\sum_{k=-t}^{t} w_k z^k,\qquad
w_k=\Pr(K_t=k).
```

For a radius $`R\le t`$, retain the terms with $`|k|\le R`$. The discarded weight and the resulting error obey

```math
\tau_R=\Pr(|K_t|\gt R),\qquad
\left\|P^t-\sum_{|k|\le R} w_k S^k\right\|=\tau_R.
```

The triangle inequality and unitarity give the upper bound. Equality holds on the uniform cycle state, on which every $`S^k`$ acts as the identity.

Use an index register with labels $`k`$ and a padding label $`*`$ to prepare the state

```math
\sum_{|k|\le R}\sqrt{w_k}\,|k\rangle+\sqrt{\tau_R}\,|*\rangle.
```

A separate flag starts at zero. For label $`k`$, apply $`S^k`$ and leave the flag at zero. For label $`*`$, flip the flag and leave the system untouched. Unprepare the index and take the joint index and flag zero block. Its system operator is precisely $`\sum_{|k|\le R}w_k S^k`$, with normalization one. Padding contributes zero to this block, so the retained coefficients keep their original probabilities.

To implement the selection, schedule $`R`$ rounds. In round $`j`$, select $`S`$ when $`k\ge j`$, select $`S^\dagger`$ when $`k\le-j`$, and select identity otherwise. This costs $`R`$ multiplexed queries, or at most $`2R`$ separate controlled forward and inverse queries. The index and round comparisons use $`O(\log(R+2))`$ qubits apart from the system. Comparisons with a known $`j`$ have $`O(\log(R+2))`$ reversible gate cost per round. Preparing the explicit distribution and its inverse is separate from the queries. For example, a binary tree of conditional rotations implements the known distribution using $`O(R+1)`$ rotations and reversible prefix controls.

[Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) for independent steps in $`[-1,1]`$ gives $`\Pr(|K_t-\mathbb{E}K_t|\ge a)\le2e^{-a^2/(2t)}`$. Thus a sufficient radius is

```math
R=\min\left\{t,\left\lceil d+\sqrt{2t\log(2/\varepsilon)}\right\rceil\right\}.
```

An implemented circuit can reserve half the error for truncation and half for known arithmetic and gates. A perturbation $`|p-\widetilde p|`$ changes $`P^t`$ by at most $`2t|p-\widetilde p|`$ by telescoping. Approximating the preparation unitary in operator norm to $`\eta`$ changes the resulting block by at most $`2\eta`$. Both claims follow because the other factors have norm at most one. These bounds allow finite-precision preparation with a charged error budget.

On a short cycle of known length $`n`$, one can also group the coefficients by powers modulo $`n`$ and represent each residue by a shortest signed shift. This yields an exact ideal block encoding in at most $`\lfloor n/2\rfloor`$ multiplexed queries. The long-cycle lower bound below uses a length large enough to exclude such wrapping.

## A finite-grid lower bound

The [Laurent converse](laurent-converse.md) implies that a $`q`$-query circuit with uniform error at most $`\varepsilon`$ on hidden $`2L`$-cycles gives a Laurent polynomial $`A`$ of degree at most $`q`$ such that

```math
\max_{z^L=-1}|f(z)-A(z)|\le\varepsilon
```

when $`L\gt 2q`$. We need only consider $`q\lt t`$ since larger $`q`$ already satisfies the lower bound. By exchanging the labels of forward and inverse, take $`p\ge1/2`$ and write $`\mu=(2p-1)t=d`$.

For a positive integer $`r`$, use the Fejér kernel

```math
F_r(z)=\frac1r\left|\sum_{j=0}^{r-1}z^j\right|^2
      =\sum_{|j|\lt r}(1-|j|/r)z^j,\qquad |z|=1.
```

For an integer $`\ell`$, define the linear functional

```math
\mathcal L_{\ell,r}(g)=\frac1L\sum_{z^L=-1}z^{-\ell}F_r(z)g(z).
```

For $`r\lt L`$, the kernel is nonnegative and has mean one on this grid, so $`|\mathcal L_{\ell,r}(g)|\le\max_{z^L=-1}|g(z)|`$. Also $`\frac1L\sum_{z^L=-1} z^a=0`$ unless $`a`$ is a multiple of $`L`$. In the applications below, $`t+|\ell|+r\lt L`$, so only zero exponents survive in each product. Consequently

```math
\mathcal L_{\ell,r}(f)
 =\sum_{|k-\ell|\lt r} (1-|k-\ell|/r)w_k
 \ \ge\ \tfrac12\,\Pr(|K_t-\ell|\le r/2).
```

If $`q\lt \ell-r`$, the contributing frequencies all exceed $`q`$ and $`\mathcal L_{\ell,r}(A)=0`$. The displayed binomial mass then directly lower-bounds the worst-case operator-norm error.

### Moderate drift and arbitrary precision

Take $`1/2\le p\le3/4`$, a shift $`0\le u\le t/16`$, and set

```math
r=\lfloor\sqrt t\rfloor,\qquad \ell=\lceil\mu+u+\sqrt t\rceil.
```

Here $`\ell-r\ge\mu+u`$, and $`L\ge4t`$ ensures the required frequency range. For every parity-admissible integer $`k`$ in $`[\ell-r/2,\ell+r/2]`$, write $`j=(t+k)/2`$ and $`a=j/t`$. At the stated $`t`$, all such $`a`$ lie in $`[1/2,13/16]`$ and $`|k-\mu|\le u+2\sqrt t`$. Put

```math
D(a\Vert p)=a\log(a/p)+(1-a)\log((1-a)/(1-p)).
```

The second derivative of $`D(a\Vert p)`$ in its first argument is $`1/[a(1-a)]`$, at most $`256/39\lt 8`$ on the segment from $`p`$ to $`a`$. Both the value and first derivative vanish at $`a=p`$, so $`D(a\Vert p)\le4(a-p)^2`$. Applying the [factorial remainder bounds](https://doi.org/10.2307/2308012) to the binomial point mass yields

```math
w_k \ge \frac{e^{-1/6}}{\sqrt{2\pi t a(1-a)}}e^{-t D(a\Vert p)}
     \ge \frac{1}{2\sqrt t}
             \exp\!\left(-\frac{(k-\mu)^2}{t}\right).
```

The window contains at least $`\sqrt t/3`$ such parity sites. The witness value is therefore at least

```math
\frac1{12}\exp\!\left[-\left(u/\sqrt t+2\right)^2\right]
\ \ge\ \gamma e^{-2u^2/t},\qquad \gamma=e^{-8}/12.
```

Choose $`u=\min\{t/16,\tfrac12\sqrt{t\log(\gamma/\varepsilon)}\}`$. For $`\varepsilon\le\gamma/2`$ the witness is at least $`\sqrt{\gamma\varepsilon}\gt \varepsilon`$, so $`q\ge\mu+u`$. Over this accuracy range, $`\log(\gamma/\varepsilon)`$ is at least a positive constant times $`\log(1/\varepsilon)`$. The bound $`\mu+u`$ then dominates a universal constant times $`\min\{t,d+\sqrt{t\log(1/\varepsilon)}\}`$.

### Strong drift

For $`3/4\lt p\le1`$ use $`r=\lceil8\sqrt t\rceil`$ and let $`\ell`$ be a nearest integer to $`\mu`$. Now $`\ell-r\ge t/4`$ and still $`t+|\ell|+r\lt L`$. The deviation $`|K_t-\mu|\le3\sqrt t`$ implies $`|K_t-\ell|\le r/2`$. Since $`\mathrm{Var}(K_t)=4tp(1-p)\le t`$, Chebyshev's inequality gives probability at least $`8/9`$ for this window, including deterministic $`p=1`$. Thus any $`q\lt t/4`$ has error at least $`4/9`$, proving the remaining $`\Omega(t)`$ bound.

## What changes across the crossover

At fixed small error, diffusion controls the query count when $`|2p-1|\ll t^{-1/2}`$. Drift controls it when $`|2p-1|\gg t^{-1/2}`$. At higher precision the relevant diffusive scale is $`\sqrt{t\log(1/\varepsilon)}`$ until exact power implementation becomes competitive. The lower bound applies to arbitrary circuits in the hidden-cycle oracle model. The positive Laurent circuit works for the same coherent block target in that model. The [finite verifier](../verification/verify_hidden_cycles.py) exercises both the binomial expansion and the shifted Fejér pairing. The perturbed-cycle paper establishes a Chebyshev-based approximation result in the same walk family and identifies a barrier for that particular mechanism. [Banerjee, Sharma and Sooman](https://arxiv.org/abs/2606.26584)
