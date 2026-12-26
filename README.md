# Multiplicative sum Zagreb index of trees with prescribed order and leaf count

[Paper](Zagreb.pdf) · [LaTeX](Zagreb.tex) · [Lean witnesses](Zagreb.lean) · [Exact dynamic program](check.py)

Research draft for independent review, 27 December 2026.

For a tree $T$, let $Z(T)=\prod_{uv\in E(T)}(d_u+d_v)$. We determine its minimum over trees with $n$ vertices and $\ell$ leaves when $13\ell\le9n+6$ and for stars. The paper characterizes the minimizing trees by edge counts between degree classes.

## First strict improvement at 68 vertices

A chemical tree has maximum degree at most four. Among feasible pairs of order and leaf count, the first strict decrease in the minimum after lifting this degree restriction occurs at **68 vertices and 46 leaves**.

| Class | Nonleaf degree counts | Minimum |
| --- | --- | --- |
| Maximum degree at most four | 22 vertices of degree 4 | $5^{46}8^{21}$ |
| Unrestricted | 4 of degree 3, 14 of degree 4, 4 of degree 5 | $4^8 5^{38}7^4 9^{14}10^3$ |

The decrease is about 0.088044%. The two quantities are compared exactly using integers.

The paper also gives a direct proof of the third-minimum conjecture in [Eliasi, Iranmanesh and Gutman, p. 228](https://match.pmf.kg.ac.rs/electronic_versions/Match68/n1/match68n1_217-230.pdf#page=12). The low values have close predecessors, including [Xu and Das, Theorem 3.5](https://match.pmf.kg.ac.rs/electronic_versions/Match68/n1/match68n1_257-272.pdf). See also [Du and Sun](https://doi.org/10.1016/j.amc.2023.128390) on chemical trees, and the discussion of earlier sum-connectivity results in the paper. We make no priority claim for the low-value conjecture.

## Reproduction and scope

Use Python 3.10 or later, elan and Lean 4.36.0. Only the standard libraries are needed.

```sh
python verify.py
```

The three Lean declarations check the explicit constructions at order 68, their degrees, leaf counts, products and strict comparison by kernel reduction. They use no axioms. The exact dynamic program independently computes both minima at (68,46) and compares the paper's formulas with solutions through order 32. General optimality, the proof that 68 is the first strict improvement and the four smallest values are written proofs. The general formula leaves larger leaf counts outside the stated range open, apart from stars.

OpenAI ChatGPT/Codex assisted with the mathematics, writing and code. This draft has not been peer reviewed. Priority has not been established.
