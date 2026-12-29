# Hypergraphs of Berge girth five in every fixed uniformity

A proposed proof by PythonProgrammer77 with Codex. [Read the manuscript](https://github.com/PythonProgrammer77/girth-five-hypergraphs/blob/main/girth.pdf) or see the [Markdown source](girth.md).

For every fixed $r\ge 2$ and every sufficiently large $N$, the construction gives an $r$-partite $r$-uniform hypergraph of Berge girth at least five on $N$ vertices with at least

$$N^{3/2}\exp(-C_r\sqrt{\log N})$$

edges. This gives the exponent in the general-uniformity claim discussed in [Haymaker, Tait and Timmons, Sections 1, 4 and 6](https://arxiv.org/abs/2404.01839). It also gives exponent $3/2-o(1)$ when $r^8\log(2r)=o(\log N)$.

The construction uses the parabola from that paper. To handle the square roots in equations (20) and (21), lift the digits to a real quadratic ring. The field norm prevents wraparound, and the sphere argument uses a real embedding. The argument works for all sufficiently large primes. The general problem of arbitrary coefficients in their Question 6.1 remains outside the proof, as does the constant-factor bound for all fixed uniformities.

Lemma 2 also gives sets of integers of size at least $\sqrt N\exp(-C\sqrt{\log N})$ in $[N]$ avoiding nontrivial solutions to any fixed finite list of invariant equations on at most four variables.

## Checks

The proof is mathematical and awaits independent review. It uses no computer verification as a premise. The accompanying `check_girth.py` tests the classification of normalized four-point solutions at four small primes, then checks the cycle equations on 1,559,040 tuples of arguments and part indices for an eight-part example. Reproduce with Python 3.9 or later.

~~~sh
python3 check_girth.py > run.txt
diff -u check_girth.log run.txt
~~~

Compile girth.tex twice with pdflatex to regenerate the paper. The Markdown and LaTeX files contain the same proof.
