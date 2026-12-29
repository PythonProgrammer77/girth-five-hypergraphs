# Hypergraphs of Berge girth five in every fixed uniformity

PythonProgrammer77 with Codex, December 2026  
Proposed proof for independent review

## 1. Result

For every fixed integer $r\ge 2$ and every sufficiently large $N$ there is an $r$-partite, $r$-uniform hypergraph on $N$ vertices, of Berge girth at least five, with at least
$$
N^{3/2}\exp(-C_r\sqrt{\log N})
$$
edges. In fact for every sufficiently large prime $p$ the construction on $rp^2$ vertices is regular of degree at least $p\exp(-C'_r\sqrt{\log p})$. A Berge cycle of length $k\ge2$ uses distinct edges $e_1,\ldots,e_k$ and distinct vertices $v_i\in e_i\cap e_{i+1}$, with cyclic indices.

The bound addresses the missing proof discussed by Haymaker, Tait and Timmons [1, Sections 1, 4 and 6]. They proved the lower exponent for $r=4,5,6$. The parabola construction below is theirs, building on Ruzsa's method. The new step proposed here concerns square roots in the coefficients, as in [1, equations (20) and (21)]. An integer representative of a root modulo $p$ can be very large. We lift a small box in **two** integer coordinates at once, using the norm to recover exact identities. A single real embedding then permits a Behrend sphere. The proof does not require the square products property in [1]. Question 6.1 there allows arbitrary field coefficients and is more general than the lemma used here.

We give quantitative estimates with absolute implicit constants. They also give the exponent $3/2-o(1)$ for growing $r$ when $r^8\log(2r)=o(\log N)$. The issue of a lower bound by a positive constant times $N^{3/2}$ for each fixed $r$ remains separate.

## 2. Avoiding three-term equations with real quadratic coefficients

Let $H\ge2$ and $\log p\ge C_0\log H$ for a sufficiently large absolute constant $C_0$. We use the following two types of constraints on a set $B\subset\mathbb F_p$.

* For nonzero fixed integer weights of one sign, of absolute value at most $H$, exclude a weighted mean of two or three elements equaling another element, except when all are equal. We clear the sum of the weights in the equation.
* For $\rho\in\mathbb F_p\setminus\{0,1\}$ exclude $x-z=\rho(y-z)$ except when $x=y=z$. We assume $\rho$ is a reduction of
$$
\alpha=(u+v\sqrt D)/w,\qquad
|u|,|v|,|w|\le H^4,\quad w\ne0,\quad 0<D\le H^4
$$
with integral data. In the irrational case $D$ is nonsquare and we fix either root of $D$ in $\mathbb F_p$ for the reduction. In the rational case we take $v=0$.

**Lemma 1.** For any one such constraint there is a set satisfying it with density at least
$$
\exp\big(-C\sqrt{(\log p)\log H}\big).
$$
For $m$ constraints simultaneously we may replace $C$ by $Cm$.

**Proof.** Use $R=\mathbb Z$ for weighted means or rational $\alpha$, and $R=\mathbb Z[\sqrt D]$ otherwise. Put $d=1$ or $2$ accordingly. Use the usual basis and write $\|q\|$ for the maximum absolute value of a basis coordinate. There is a ring map $\pi:R\to\mathbb F_p$ with the prescribed root. In dimension two take the real embedding with the positive square root, irrespective of which root was chosen modulo $p$.

After clearing denominators we have one linear relation in $R$ with coefficients of coordinate norm at most $H^6$. For the second type it is
$$
w(x-z)-(u+v\sqrt D)(y-z)=0.
$$
In this display and below we omit the radical term in dimension one. The expression on the left of either relation, or a difference of two inputs, has norm at most $H^{15}$ times the maximum input norm. Indeed there are at most four summands and multiplication costs a factor of at most $1+D$ in addition to the product of the coordinate norms.

Set
$$
L=\left\lfloor\sqrt{\log p/\log H}\right\rfloor,\qquad
b=\left\lfloor p^{1/(dL)}\right\rfloor,\qquad
K=H^{40},\qquad M=\lfloor b/K\rfloor.
$$
We may assume $b\ge2K$. Choose $L$ digits $q_j$ in $R$, each coordinate in $\{0,\ldots,M-1\}$, and set
$$
q=\sum_{j=0}^{L-1}b^j q_j.
$$
Thus $\|q\|\le 2b^L/K$. For a relation or difference $E$ as above we obtain $\|E\|\le2H^{15}b^L/K$.

If $\pi(E)=0$, then $E=0$ in $R$. In dimension one use $|E|<p$. In dimension two write $E=A+B\sqrt D$. Its norm to the rationals $A^2-DB^2$ is divisible by $p$ and has absolute value at most
$$
(1+H^4)(2H^{15}/K)^2 b^{2L}<p.
$$
The norm vanishes, which forces $E=0$ since $D$ is nonsquare. Consequently all digit strings have different images in the field, by applying this to differences and using ordinary uniqueness of base $b$ in each coordinate.

Moreover an equation holding in the field holds digit by digit in $R$. After lifting, the coordinate bounds on each digit of the linear expression are $H^{15}M<b$. Reduction modulo $b$ in each basis coordinate forces the first digit of the expression to vanish. Division by $b$ and repetition give the assertion.

Keep a largest class of strings on which the element
$$
\sum_{j=0}^{L-1}q_j^2\in R
$$
is fixed. Under the real embedding all the digit vectors in this class lie on a single Euclidean sphere in $\mathbb R^L$. A positive weighted mean of points of this sphere belongs to the sphere only when they coincide. In the second case the real number $\alpha$ is different from both zero and one since its reduction is. The three vectors are collinear, and if two coincide so does the third. Three distinct collinear points cannot all lie on the sphere. The real embedding is injective, as required.

There are at most $(1+4LH^4 b^2)^d$ possible values of the fixed sum, by bounding its coordinates. The class has size at least
$$
\frac{M^{dL}}{(1+4LH^4b^2)^d}.
$$
Here $M\ge b/(2K)$ and $b\ge p^{1/(dL)}/2$. The logarithmic loss relative to $p$ is at most $O(L\log H+\log L+\log H+\log p/L)$, giving the claimed density. Finally each constraint is translation invariant. Independently translating a set for each constraint and taking their intersection gives expected density the product of the densities. This proves Lemma 1.

## 3. Simultaneous avoidance on the parabola

Call a solution of $\sum_i a_i X_i=0$ trivial if for each distinct value of the variables the sum of coefficients attached to that value is zero. An equation is invariant if its coefficients sum to zero. We take the coefficients to be nonzero integers with $|a_i|\le H$ and continue to assume $\log p\ge C_0\log H$.

**Lemma 2.** Given $m$ invariant equations, each in at most four variables, there exists $B\subset\mathbb F_p$, of size at least
$$
p\exp\big(-C_1m\sqrt{(\log p)\log H}\big),
$$
such that the only solutions of any of the equations in
$$
\{P(x)=(x,x^2):x\in B\}\subset\mathbb F_p^2
$$
are trivial.

**Proof.** If at most three distinct arguments occur, collect the coefficients by argument. Their sums annihilate the rows $1,x,x^2$ by invariance and the two coordinates of the equation. The Vandermonde matrix has full column rank, so these sums vanish modulo $p$, hence over the integers as $p>4H$.

We must only prevent four distinct arguments for four coefficients $a,b,c,d$. If three coefficients have the same sign, use the first part of Lemma 1 on the first coordinate. In the remaining case $abcd>0$.

Write the four arguments as $x,y,z,t$. Subtract $z$ from them all and divide by $y-z$. This preserves both equations by invariance and the vanishing first moment. With $X=(x-z)/(y-z)$ and $Y=(t-z)/(y-z)$, the system becomes
$$
aX+b+dY=0,\qquad aX^2+b+dY^2=0.
$$
Elimination of $Y$ gives
$$
a(a+d)X^2+2abX+b(b+d)=0.
$$
The discriminant is $4abcd$, since $a+b+c+d=0$. If $a+d=0$ we have a linear equation with nonzero linear coefficient. Otherwise all possible roots have the form
$$
X=\frac{-ab\pm\sqrt{abcd}}{a(a+d)}.
$$
There are no roots when $abcd$ is a nonsquare modulo $p$. If $abcd$ is a square over the integers, use its ordinary integer square root. Otherwise the **positive integer** $D=abcd\le H^4$ provides exactly the real quadratic lift from Lemma 1 whenever a root exists in the field. All numerators and denominators in the rational cases have absolute value at most $2H^2$. The same bound holds coordinate by coordinate in the quadratic case.

Discard roots zero and one since the arguments were assumed distinct. Apply Lemma 1 to each remaining root to exclude $x-z=X(y-z)$. There are at most $2m$ constraints altogether, proving the lemma.

**Integer consequence.** For any fixed finite list of invariant equations in at most four variables there are subsets of $[N]$ of size at least $\sqrt{N}\exp(-O(\sqrt{\log N}))$ simultaneously having only trivial solutions. Take a prime $p$ between $\frac12\sqrt{N/(5H)}$ and $\sqrt{N/(5H)}$, using Bertrand's postulate for large $N$ with the usual integer rounding. Encode each parabola point with least nonnegative representatives $x,u$ by $1+x+4Hp\,u$ for integral $H$. Its value is at most $5Hp^2$. In a solution the first digit sum has absolute value below $4Hp$, so it and then the second digit sum vanish. Reduce modulo $p$ and use Lemma 2.

## 4. Hypergraph construction

We include the argument to make clear which coefficient patterns have to be eliminated. Take
$$
\lambda_i=2r^2i+i^2,\qquad 1\le i\le r .
$$
The pair sums, with repetitions allowed, determine the unordered pairs. Indeed, equality first gives equality of the sums of indices because the difference of two sums of squares has magnitude less than $2r^2$. Then the sums of squares are equal as well, determining the product of the indices.

Take $H=3r^3$ and a sufficiently large prime as above. For every cyclic list $i_1,\ldots,i_k$ of indices with $2\le k\le4$ and consecutive indices different, including across the end, use the coefficient list
$$
a_j=\lambda_{i_{j+1}}-\lambda_{i_j},\qquad 1\le j\le k.
$$
These are nonzero, of magnitude at most $H$, and sum to zero. There are at most $3r^4$ lists. Use $B$ from Lemma 2 simultaneously for them all.

Use one copy of $\mathbb F_p^2$ in each of $r$ parts. For $w\in\mathbb F_p^2$ and $x\in B$ take the edge
$$
e(w,x)=\{(i,w+\lambda_i P(x)):1\le i\le r\}.
$$
Two parts recover both parameters by subtraction, so there are $p^2|B|$ distinct edges. Each vertex has exactly $|B|$ incident edges, one for each argument.

Suppose there is a Berge cycle of length $k\le4$. Let its $j$th edge go between the cycle vertices in parts $i_j$ and $i_{j+1}$ and have argument $x_j$. The parts differ because an edge has only one vertex in each part. Distinct neighboring edges sharing a vertex have different arguments, as otherwise their $w$ parameters would also coincide. Summing the displacements around the cycle gives
$$
\sum_j(\lambda_{i_{j+1}}-\lambda_{i_j})P(x_j)=0.
$$
By Lemma 2 this is trivial. No argument occurs just once. Since adjacent arguments differ, only a four-cycle with $x_1=x_3$ and $x_2=x_4$ is possible. The first and third coefficients then sum to zero, giving
$$
\lambda_{i_1}+\lambda_{i_3}=\lambda_{i_2}+\lambda_{i_4}.
$$
The multisets of indices must agree, whereas $i_1$ differs from both $i_2$ and $i_4$. This contradiction proves the girth assertion.

For the $N$-vertex result, take $p$ between $\frac12\sqrt{N/r}$ and $\sqrt{N/r}$ and add isolated vertices. For an arbitrary large real upper endpoint $U$ in either application of Bertrand's postulate, apply it to $\lfloor U/2\rfloor$ to get a prime strictly above $U/2$ and at most $U$. We get at least
$$
\frac{1}{8}\left(\frac{N}{r}\right)^{3/2}
\exp\big(-C_2 r^4\sqrt{\log N\log(2r)}\big)
$$
edges, whenever $\log(N/r)\ge C_3\log(2r)$ for a sufficiently large absolute $C_3$. This yields both asserted lower bounds.

For completeness, take a random two-element subset from each edge, or simply any such choice. The resulting graph is simple by the exclusion of Berge two-cycles and has no four-cycle by the exclusion of Berge four-cycles. Thus the sum of $\binom{\deg(v)}2$ is at most $\binom N2$, as each pair has at most one common neighbor. Convexity gives $O(N^{3/2})$ edges. This proves matching exponents.

## References

1. K. Haymaker, M. Tait and C. Timmons, [Hypergraphs of girth 5 and 6 and coding theory](https://arxiv.org/abs/2404.01839), 2024. See especially Section 4.3, Remark 4.3 and Question 6.1.
2. F. Lazebnik and J. Verstraëte, [On hypergraphs of girth five](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1r25), Electronic Journal of Combinatorics 10 (2003), R25.
3. I. Z. Ruzsa, [Solving a linear equation in a set of integers I](https://doi.org/10.4064/aa-65-3-259-282), Acta Arithmetica 65 (1993), 259–282.
4. F. A. Behrend, On sets of integers which contain no three terms in arithmetical progression, Proceedings of the National Academy of Sciences 32 (1946), 331–332.
