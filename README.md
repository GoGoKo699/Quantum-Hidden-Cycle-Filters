# Quantum Hidden Cycle Filters

**How quickly can a quantum circuit apply many steps of a random walk when it knows only how to move to the next or previous vertex?** A hidden permutation cycle gives a sharp answer. At constant small error, unbiased motion takes order $`\sqrt t`$ queries, while directed displacement costs order $`|2p-1|t`$ once it exceeds the diffusive spread.

Let $`S`$ be a supplied, coherently callable single-cycle permutation. This repository implements a normalization-one block encoding of $`P^t`$, where $`P=pS+(1-p)S^\dagger`$. At large enough cycle sizes, the worst-case number of queries for sufficiently small operator-norm error $`\varepsilon`$ is

```math
\Theta\!\left(\min\!\left\{t,\ |2p-1|t+\sqrt{t\log(1/\varepsilon)}\right\}\right).
```

The implementation coherently selects powers of the successor from the signed binomial displacement law and truncates its tails. It needs an explicit coefficient preparation from the known $`p,t,\varepsilon`$, one exponent register, and a flag for omitted mass. Its converse works against arbitrary coherent circuits with successor and predecessor access.

## Spectral filters of a hidden cycle

For any continuous contractive filter $`f`$ on the unit circle, the least degree $`D_\varepsilon(f)`$ of a contractive Laurent approximation lower-bounds the dimension-uniform query count. Generalized quantum signal processing gives $`2D_\varepsilon(f)`$ as an upper bound. One multiplexed query has an exact coefficient bound, and a degree-one filter reaches the factor-two gap. At late times, a separate finite-size result distinguishes odd cycles, whose uniform output block can be compiled without the oracle, from a family of even cycles where the hidden period-two mode still costs order $`N`$ queries.

| Question | Read |
|---|---|
| What access, errors and sizes enter the theorems? | [Model](science/model.md) |
| Why can an arbitrary circuit be reduced to a Laurent polynomial? | [Laurent converse](science/laurent-converse.md) |
| How do drift and precision control walk cost? | [Biased walk](science/biased-walk.md) |
| How do I implement the retained powers and account for costs? | [Implementation and finite-size behavior](science/implementation.md) |
| When are two queries necessary for degree one? | [Exact one-query bound](science/query-separation.md) |
| Which parts build on earlier work? | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

The [learning route](learning/README.md) has 30 milestones. It uses [Andrew M. Childs, *Lecture Notes on Quantum Algorithms*, 17 April 2025](https://www.cs.umd.edu/~amchilds/qa/qa.pdf) for the Fourier, query and circuit prerequisites. The [science index](science/README.md) and [LLM reading guide](llms.txt) give direct routes to the proofs.

Run the [finite verifier](verification/README.md) with Python 3.10 or later:

```bash
python3 verification/verify_hidden_cycles.py
```

The query model charges controlled successor access while counting ordinary gates and coefficient preparation separately. The guarantee concerns the returned coherent operator block. The success probability of extracting a normalized state from that block depends on the supplied input.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
