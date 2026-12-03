# Hidden-cycle filters in 30 milestones

Twelve preliminaries establish the oracle interface, the spectral language, and the two counting tools. The remaining eighteen milestones assemble the lower bound, compare it with circuits, and use both to read the biased-walk result. The [Childs bridge](childs-bridge.md) gives the edition and explains how to use the anchor sections.

## Background and preliminaries

### M01 Follow one hidden successor

**Question** What information does a successor call provide about a label?

**Understanding** Follow a basis label under a permutation and predict its action on a superposition by linearity. A single cycle means repeated calls visit every label before returning. The labels may appear in any order. Childs §§1.1–1.2 · [Model](../science/model.md)

### M02 Read a query schedule

**Question** Which operations cost oracle calls when a circuit can move in both directions?

**Understanding** From M01, distinguish a call chosen coherently among identity, successor, and predecessor from the fixed gates between calls. Explain why a controlled path of length $`k`$ still requires $`k`$ successive steps in the stated oracle model. Childs §§21.1–21.2 · [Model](../science/model.md)

### M03 Diagonalize a cyclic shift

**Question** Why is a discrete Fourier character an eigenstate of the shift?

**Understanding** From M01, translate a Fourier sum by one label and identify the phase left outside the translated sum. Explain why cyclic Fourier states are valid for analysis even when their basis-label order is unavailable as a circuit input. Childs §§4.1, 4.4 · [Model](../science/model.md)

### M04 Read a function of a unitary

**Question** How does a scalar response on the unit circle become an operator?

**Understanding** From M03, apply $`f`$ to each eigenvalue of $`S`$. Identify the largest scalar error on the spectrum as the operator norm of the error between two spectral functions of $`S`$. Childs §§4.1, 29.2–29.3 · [Model](../science/model.md)

### M05 Use a norm-one block encoding

**Question** What does the all-zero ancilla block represent?

**Understanding** From M01 and M04, interpret an ancilla matrix element of a unitary as a linear map on the system. Infer that the block is a contraction and connect a uniform operator-norm approximation to a guarantee on every input vector. Childs §29.1 · [Model](../science/model.md)

### M06 Read a Laurent polynomial as a displacement rule

**Question** What do positive and negative exponents mean on the cycle?

**Understanding** From M02–M04, translate the terms $`z^k`$ and $`z^{-k}`$ into forward and backward powers of $`S`$. Read degree as the largest displacement magnitude in the polynomial and separate it from the number of retained terms. [Model](../science/model.md)

### M07 Count oracle dependence in an amplitude

**Question** How much sign dependence can one oracle call add?

**Understanding** From M02, track an amplitude through fixed linear gates and a query whose matrix entries are affine in edge signs. Explain why $`q`$ calls give sign degree at most $`q`$. Where signs repeat, use $`\chi_j^2=1`$ to reduce the monomial. Childs §§21.2–21.3 · [Laurent converse](../science/laurent-converse.md)

### M08 Average Boolean characters

**Question** Which products of signs survive averaging?

**Understanding** From M07, use a sign flip to cancel a nonconstant product under independent signs. Under a fixed product promise, identify the empty and full products as the constant characters, and identify complementary products up to the promised sign. Childs §§21.4–21.5 · [Laurent converse](../science/laurent-converse.md)

### M09 Interpret distance on a cycle

**Question** Which matrix entries can a bounded shift change?

**Understanding** From M03 and M06, determine the lengths of the two arcs between positions and identify the smaller length as cyclic distance. A polynomial with degree $`q`$ has support at distances at most $`q`$. [Laurent converse](../science/laurent-converse.md)

### M10 Construct a positive linear combination coherently

**Question** How do branch amplitudes become operator weights?

**Understanding** From M02 and M05, prepare a branch register with square-root probabilities, apply branch-dependent unitaries, and reverse preparation. The designated block has each branch unitary weighted by its probability. [Implementation](../science/implementation.md)

### M11 Connect steps, drift, and spread

**Question** What statistics describe the displacement of biased unit steps?

**Understanding** From M06, interpret a forward step as $`+1`$ and a backward step as $`-1`$. For $`t`$ independent steps, read their binomial count as an integer displacement with mean $`(2p-1)t`$ and variance $`4p(1-p)t`$. [Biased walk](../science/biased-walk.md)

### M12 State the approximation problem

**Question** What properties must an upper bound and a lower bound preserve?

**Understanding** Combine M02, M04–M07, and M10–M11. State the oracle-call budget, worst-case operator-norm error, normalization-one block, and hidden single-cycle promise. Identify which features an approximation to a biased walk must carry through the final circuit. [Model](../science/model.md)

## Narrative and innovation

### M13 Build a single cycle on two sheets

**Question** How can edge signs vary while every oracle in the proof has one orbit?

**Understanding** From M01 and M08, follow a walker around the base positions and flip its sheet at each negative edge. With an odd number of flips, one lap switches sheets and two laps close the orbit. Every sign choice in the ensemble therefore obeys the single-cycle promise. [Laurent converse](../science/laurent-converse.md)

### M14 Find the twisted shift

**Question** Where do the signs appear when the two sheets interfere?

**Understanding** From M03 and M13, use the antisymmetric sheet vector to turn a sheet flip into a sign on the corresponding shift edge. Move the signs to one seam by a diagonal sign change and identify the twisted shift $`T`$ by $`T^L=-I`$. [Laurent converse](../science/laurent-converse.md)

### M15 Interpret the antiperiodic spectrum

**Question** What changes in Fourier analysis when a lap contributes a minus sign?

**Understanding** From M03, M04, and M14, obtain the $`L`$ roots of $`z^L=-1`$ and relate them to the ordinary evenly spaced cycle spectrum. Compressing the ideal target to the antisymmetric sheet gives the same filter on this shifted grid after the gauge change. [Laurent converse](../science/laurent-converse.md)

### M16 Eliminate distant entries by parity

**Question** Why does un-gauging each candidate circuit reveal a bandwidth constraint?

**Understanding** From M07–M09 and M14, track the gauge factor between two positions as an arc parity. Its product with any degree-$`q`$ amplitude term averages to zero unless that term equals the arc character or its complement. Both options are impossible when the two positions are farther than $`q`$ around the base. [Laurent converse](../science/laurent-converse.md)

### M17 Preserve the error through the averages

**Question** Why can the lower-bound proof symmetrize a completely arbitrary circuit?

**Understanding** From M04–M05 and M15–M16, follow the compression, gauge change, and averages. Each preserves or decreases the norm error to the common target. Averaging conjugation by powers of $`T`$ then forces the banded matrix to commute with $`T`$. [Laurent converse](../science/laurent-converse.md)

### M18 Recover the Laurent response

**Question** What form does a banded matrix commuting with the twisted shift take?

**Understanding** From M06, M09, and M17, recover the matrix as a sum of the distinct shifts $`T^k`$ for $`|k|\le q`$ when $`L\gt 2q`$. The banded commuting contraction becomes a scalar Laurent response bounded by one on the antiperiodic grid. [Laurent converse](../science/laurent-converse.md)

### M19 Pass from finite grids to the circle

**Question** Why does a dimension-uniform circuit family imply a uniform circle approximation?

**Understanding** From M15 and M18, use the grid Fourier coefficients to bound each Laurent coefficient and take a convergent subsequence at fixed $`q`$. As the grids grow dense, the limiting polynomial obeys the contraction and error bounds on the whole circle. [Laurent converse](../science/laurent-converse.md)

### M20 State the converse at the correct scale

**Question** When can an approximation lower bound be applied to any oracle circuit?

**Understanding** From M12–M19, explain why every $`q`$-query circuit gives a degree-$`q`$ approximation on the appropriate finite spectral grid, and why the continuous-circle statement requires a query budget valid across dimensions. The converse applies to arbitrary oracle-independent gates around the queries. [Laurent converse](../science/laurent-converse.md)

### M21 Synthesize a bounded Laurent filter

**Question** How does a bounded scalar polynomial turn into a coherent filter circuit?

**Understanding** From M05–M06 and M20, shift the Laurent exponents by $`D`$ to obtain an analytic polynomial of degree at most $`2D`$. Explain the role of the controlled inverse signal in returning the desired Laurent response and account for the $`2D`$ query upper bound in the bidirectional model. Childs §§29.2–29.3 · [Laurent synthesis](../science/query-separation.md#two-way-laurent-synthesis)

### M22 See the extra restriction at one query

**Question** Does every circle-bounded filter of degree one fit into a single query?

**Understanding** From M10 and M18–M21, distinguish a bound on Laurent degree from the one-query bound on the sum of the absolute coefficients. Interpret the example $`(1+z-z^{-1})/\sqrt{5}`$ as a contraction whose best one-query approximation has error $`(3/\sqrt5-1)/\sqrt2`$. Below that error, the degree-one example requires two calls. [Query separation](../science/query-separation.md)

### M23 Express the walk as a binomial filter

**Question** Why does the walk have positive Laurent coefficients?

**Understanding** From M06 and M11, expand the $`t`$ powers of the single-step response $`pz+(1-p)z^{-1}`$. Group paths by total displacement and recover each coefficient as the corresponding probability. [Biased walk](../science/biased-walk.md)

### M24 Truncate while keeping normalization one

**Question** What happens to displacements outside the chosen query radius?

**Understanding** From M05, M10, and M23, route the removed probability through a flag whose accepted block is zero. Start with the original weights on retained branches. The selected block is the truncated sum, and its uniform circle error equals the discarded probability by positivity and evaluation at $`z=1`$. [Biased walk](../science/biased-walk.md) · [Implementation](../science/implementation.md)

### M25 Bound the query cost of the truncated circuit

**Question** Which radius controls both the binomial error and the longest coherent path?

**Understanding** From M02, M11, and M24, use concentration around the drift to bound discarded mass outside the query radius. Translate the resulting cutoff into the drift-plus-spread budget and recover the exact $`t`$-step option when the cutoff reaches full support. [Biased walk](../science/biased-walk.md)

### M26 Make an error witness from a Fourier window

**Question** How can a bounded-error test see frequencies beyond the query budget?

**Understanding** From M18 and M23, shift a Fejér kernel so its frequencies lie beyond degree $`q`$. Use grid orthogonality to kill the approximant while capturing a window of walk probabilities. Its normalized absolute mass lets a single pairing lower-bound the maximum error. [Biased walk](../science/biased-walk.md)

### M27 Lower-bound the probability in the window

**Question** Why does the required radius grow when the error tolerance tightens?

**Understanding** From M11 and M26, locate a window outside the mean displacement, wide enough to capture many accessible binomial outcomes. A local probability estimate makes its mass exponential in the squared offset divided by $`t`$. Rearrange the error requirement to recover the square-root logarithmic dependence. [Biased walk](../science/biased-walk.md)

### M28 Include strong drift and exact endpoints

**Question** Why does a drift that is a fixed fraction of $`t`$ force linear query cost?

**Understanding** From M11, M25, and M26, use mass near the mean to witness a farther frequency when the bias is strong. Relate $`p=0`$ and $`p=1`$ to deterministic displacements, and interpret why the precision term can never increase the required upper bound beyond $`t`$. [Biased walk](../science/biased-walk.md)

### M29 Audit which resources the theorem measures

**Question** How does the walk bound relate to executing the circuit and using its output?

**Understanding** From M05, M21, and M24–M28, distinguish query counts from weight preparation, controlled arithmetic, ancilla size, and rotation accuracy. For a particular input, relate the norm of the encoded response to the probability of seeing the designated ancilla outcome. [Implementation](../science/implementation.md)

### M30 Reconstruct the query law

**Question** How do the spectral lower bound and the physical circuit meet?

**Understanding** Combine M12–M29. On hidden cycles of size $`2L`$ with $`L\ge4t`$, relate the minimum query radius to $`\min\{t,|2p-1|t+\sqrt{t\log(1/\varepsilon)}\}`$ at small error and large $`t`$. Explain what makes the upper bound constructive, what makes the lower bound general, and why the mechanism changes between balanced and drifting walks. [Scientific overview](../science/README.md) · [Verification](../verification/README.md)
