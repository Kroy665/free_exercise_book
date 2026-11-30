import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qlib import Topic, eq

T = Topic("math.modalg.rings-fields")

# 1
T.single(1, ["fields", "integral-domains"],
    r"Under the usual addition and multiplication (mod $n$ where relevant), which of the following is **not** a field?",
    [r"$\Z_9$", r"$\Z_7$", r"$\Q$", r"$\C$"],
    r"""$\Z_n$ is a field exactly when $n$ is prime. Here $9 = 3 \cdot 3$, and
$$3 \cdot 3 = 9 \equiv 0 \pmod 9,$$
so $3$ is a zero divisor in $\Z_9$ and has no inverse. $\Z_7$ ($7$ prime), $\Q$ and $\C$ are fields.

Trap: $9$ is a prime **power**, but that is not enough; only prime $n$ works.""")

# 2
T.single(1, ["special-elements"],
    r"The number of units in the ring $\Z_{20}$ is",
    [r"$8$", r"$10$", r"$11$", r"$12$"],
    r"""The units of $\Z_n$ are the classes $a$ with $\gcd(a, n) = 1$, so there are $\varphi(n)$ of them:
$$\varphi(20) = 20\left(1 - \tfrac12\right)\left(1 - \tfrac15\right) = 8,$$
namely $1, 3, 7, 9, 11, 13, 17, 19$.

$10$ counts all odd residues, forgetting that $5$ and $15$ share the factor $5$ with $20$. $11$ is the number of non-zero zero divisors.""")

# 3
T.single(2, ["special-elements", "exam-tips"],
    r"The number of **non-zero** zero divisors in $\Z_{20}$ is",
    [r"$11$", r"$12$", r"$8$", r"$10$"],
    r"""In a finite commutative ring with unity, every non-zero element is either a unit or a zero divisor. $\Z_{20}$ has $\varphi(20) = 8$ units, so
$$20 - 1 - 8 = 11$$
non-zero zero divisors: $2, 4, 5, 6, 8, 10, 12, 14, 15, 16, 18$.

$12$ forgets to remove $0$ (which is not a zero divisor by definition); $8$ is the number of units.""")

# 4
T.single(2, ["special-elements"],
    r"The number of nilpotent elements (including $0$) in $\Z_{72}$ is",
    [r"$12$", r"$6$", r"$4$", r"$24$"],
    r"""$72 = 2^3 \cdot 3^2$. A class $a$ is nilpotent iff every prime factor of $72$ divides $a$, i.e. iff $6 \mid a$. So the nilpotents are $0, 6, 12, \dots, 66$:
$$\frac{72}{2 \cdot 3} = 12.$$
Check: $6^3 = 216 = 3 \cdot 72 \equiv 0$.

$6$ is the radical $2 \cdot 3$ itself, not the count; $4 = 2^2$ is the number of idempotents; $24 = \varphi(72)$ counts units.""")

# 5
T.single(2, ["special-elements"],
    r"The number of idempotent elements (including $0$ and $1$) in $\Z_{30}$ is",
    [r"$8$", r"$2$", r"$3$", r"$6$"],
    r"""$30 = 2 \cdot 3 \cdot 5$ has $k = 3$ distinct prime factors. An idempotent satisfies $a \equiv 0$ or $1$ modulo each prime-power factor, independently, so there are
$$2^3 = 8$$
idempotents: $0, 1, 6, 10, 15, 16, 21, 25$. Check: $6^2 = 36 \equiv 6$, $15^2 = 225 = 7 \cdot 30 + 15$.

$2$ (only $0$ and $1$) is right only when $n$ is a prime power. $3$ counts the primes instead of using $2^k$.""")

# 6
T.single(1, ["special-elements"],
    r"The set of all idempotent elements of $\Z_{10}$ is",
    [r"$\{0, 1, 5, 6\}$", r"$\{0, 1\}$", r"$\{0, 1, 5\}$", r"$\{0, 1, 4, 9\}$"],
    r"""Square each residue mod $10$ and keep those with $a^2 = a$:
$$5^2 = 25 \equiv 5, \qquad 6^2 = 36 \equiv 6,$$
while for example $4^2 = 16 \equiv 6 \ne 4$ and $9^2 = 81 \equiv 1 \ne 9$. So the idempotents are $\{0, 1, 5, 6\}$, which is $2^2 = 4$ elements, as $10 = 2 \cdot 5$.

$\{0, 1, 4, 9\}$ is the set of idempotents of $\Z_{12}$, not $\Z_{10}$. Note $5 + 6 = 11 \equiv 1$: non-trivial idempotents come in pairs $e, 1 - e$.""")

# 7
T.single(2, ["special-elements"],
    r"The multiplicative inverse of $7$ in $\Z_{18}$ is",
    [r"$13$", r"$5$", r"$11$", r"$7$ has no inverse in $\Z_{18}$"],
    r"""$\gcd(7, 18) = 1$, so $7$ is a unit. Euclid: $18 = 2 \cdot 7 + 4$, $7 = 4 + 3$, $4 = 3 + 1$. Back-substituting,
$$1 = 4 - 3 = 2 \cdot 4 - 7 = 2(18 - 2 \cdot 7) - 7 = 2 \cdot 18 - 5 \cdot 7.$$
So $7^{-1} \equiv -5 \equiv 13$. Check: $7 \cdot 13 = 91 = 5 \cdot 18 + 1$.

$5$ is a sign slip: $7 \cdot 5 = 35 \equiv -1$. $11 = 18 - 7$ is the additive inverse of $7$.""")

# 8
T.single(1, ["fields"],
    r"In the field $\Z_7$, the solution of $3x + 4 = 2$ is",
    [r"$x = 4$", r"$x = 5$", r"$x = 3$", r"$x = 6$"],
    r"""$3x = 2 - 4 = -2 \equiv 5$. Since $3 \cdot 5 = 15 \equiv 1$, $3^{-1} = 5$, so
$$x = 5 \cdot 5 = 25 \equiv 4.$$
Check: $3 \cdot 4 + 4 = 16 \equiv 2 \pmod 7$.

$x = 5$ stops at $3x = 5$ and forgets to multiply by $3^{-1}$.""")

# 9
T.single(1, ["characteristic", "exam-tips"],
    r"The characteristic of the ring $\Z_4 \times \Z_6$ is",
    [r"$12$", r"$24$", r"$6$", r"$2$"],
    r"""The unity is $(1, 1)$, and $k(1, 1) = (k \bmod 4,\ k \bmod 6) = (0, 0)$ iff $4 \mid k$ and $6 \mid k$. The least such $k$ is
$$\operatorname{lcm}(4, 6) = 12.$$
$24$ is the number of elements (the product $4 \cdot 6$), not the characteristic; $2 = \gcd(4, 6)$ is the wrong combination.""")

# 10
T.single(2, ["properties"],
    r"In a ring $R$, the identity $(a + b)^2 = a^2 + 2ab + b^2$ holds for all $a, b \in R$ if and only if",
    [r"$R$ is commutative", r"$R$ has a unity", r"$R$ has no zero divisors", r"$R$ is a field"],
    r"""In any ring, distributivity gives
$$(a + b)^2 = a^2 + ab + ba + b^2.$$
This equals $a^2 + 2ab + b^2 = a^2 + ab + ab + b^2$ iff $ba = ab$. So the identity holds for all $a, b$ exactly when $R$ is commutative.

Unity and zero divisors play no part: $2\Z$ has no unity and the identity holds; $\Z_6$ has zero divisors and it holds. In $M_2(\R)$ (which has a unity) it fails.""")

# 11
T.single(2, ["special-elements"],
    r"The group of units of the ring of Gaussian integers $\Z[i] = \{a + bi : a, b \in \Z\}$ is",
    [r"$\{1, -1, i, -i\}$", r"$\{1, -1\}$", r"$\Z[i] \setminus \{0\}$", r"$\{\pm 1, \pm i, \pm 1 \pm i\}$"],
    r"""Use the norm $N(a + bi) = a^2 + b^2$, which is multiplicative. If $zw = 1$ then $N(z)N(w) = 1$, so $N(z) = 1$:
$$a^2 + b^2 = 1 \implies (a, b) = (\pm 1, 0) \text{ or } (0, \pm 1).$$
So $U(\Z[i]) = \{\pm 1, \pm i\}$; for example $i \cdot (-i) = 1$.

$1 + i$ has norm $2$; its inverse $\frac{1 - i}{2}$ is not in $\Z[i]$. $\{\pm 1\}$ is the unit group of $\Z$.""")

# 12
T.single(2, ["integral-domains"],
    r"The ring $C[0,1]$ of all continuous real-valued functions on $[0, 1]$, under pointwise addition and multiplication, is",
    [r"a commutative ring with unity that has zero divisors",
     r"an integral domain but not a field",
     r"a field",
     r"a non-commutative ring with unity"],
    r"""Pointwise operations inherit commutativity from $\R$, and the constant function $1$ is the unity. Zero divisors: take
$$f(x) = \max(0, \tfrac12 - x), \qquad g(x) = \max(0, x - \tfrac12).$$
Both are continuous and non-zero, but $f(x)g(x) = 0$ for every $x$ (at each point one factor is $0$).

So it is not an integral domain, hence not a field. The tempting "integral domain" answer confuses "$fg$ is the zero function" with "$f$ or $g$ is the zero function".""")

# 13
T.single(3, ["special-elements"],
    r"Which of the following is a nilpotent element of the ring $M_2(\R)$?",
    [r"$\begin{pmatrix}2&4\\-1&-2\end{pmatrix}$", r"$\begin{pmatrix}1&1\\0&1\end{pmatrix}$",
     r"$\begin{pmatrix}1&0\\0&0\end{pmatrix}$", r"$\begin{pmatrix}0&1\\1&0\end{pmatrix}$"],
    r"""A $2 \times 2$ matrix is nilpotent iff its trace and determinant are both $0$ (then $A^2 = (\operatorname{tr} A)A - (\det A)I = 0$ by Cayley–Hamilton). For the first matrix, trace $= 0$ and $\det = -4 + 4 = 0$; indeed
$$\begin{pmatrix}2&4\\-1&-2\end{pmatrix}^2 = \begin{pmatrix}4 - 4 & 8 - 8\\ -2 + 2 & -4 + 4\end{pmatrix} = 0.$$
The others: $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ is a unit (det $1$); $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ is idempotent, not nilpotent; $\begin{pmatrix}0&1\\1&0\end{pmatrix}^2 = I$.""")

# 14
T.single(2, ["subrings"],
    r"In the field $\Q(\sqrt2) = \{a + b\sqrt2 : a, b \in \Q\}$, the inverse of $3 + \sqrt2$ is",
    [r"$\frac37 - \frac17\sqrt2$", r"$\frac{3}{11} - \frac{1}{11}\sqrt2$", r"$\frac37 + \frac17\sqrt2$", r"$-\frac37 + \frac17\sqrt2$"],
    r"""Multiply by the conjugate:
$$\frac{1}{3 + \sqrt2} = \frac{3 - \sqrt2}{(3 + \sqrt2)(3 - \sqrt2)} = \frac{3 - \sqrt2}{9 - 2} = \frac37 - \frac17\sqrt2.$$
Check: $(3 + \sqrt2)(3 - \sqrt2) = 7$, so the product is $1$.

$\frac{3}{11} - \frac{1}{11}\sqrt2$ uses $a^2 + 2b^2 = 11$ instead of $a^2 - 2b^2 = 7$.""")

# 15
T.single(3, ["subrings"],
    r"Under the usual operations, which of the following subsets of $\R$ is a sub-field of $\R$?",
    [r"$\{a + b\sqrt3 : a, b \in \Q\}$", r"$\{a + b\sqrt2 : a, b \in \Z\}$",
     r"$\{a + b\sqrt[3]{2} : a, b \in \Q\}$", r"$\{a\sqrt2 : a \in \Q\}$"],
    r"""$\Q(\sqrt3)$: closed under subtraction and multiplication, since $(a + b\sqrt3)(c + d\sqrt3) = (ac + 3bd) + (ad + bc)\sqrt3$, and
$$\frac{1}{a + b\sqrt3} = \frac{a - b\sqrt3}{a^2 - 3b^2},$$
with $a^2 - 3b^2 \ne 0$ because $\sqrt3$ is irrational. So it is a sub-field.

- $\Z[\sqrt2]$ is a sub-ring, but $2$ has no inverse in it ($\frac12 \notin \Z[\sqrt2]$).
- $\{a + b\sqrt[3]2\}$ is not closed under multiplication: $\sqrt[3]2 \cdot \sqrt[3]2 = \sqrt[3]4$ is not of that form.
- $\{a\sqrt2\}$ is not closed under multiplication: $\sqrt2 \cdot \sqrt2 = 2$, and it does not contain $1$.""")

# 16
T.single(1, ["subrings"],
    r"Take the convention that a sub-ring need not contain $1$. Which of the following is **not** a sub-ring of $(\Z, +, \cdot)$?",
    [r"$\{0, 1, 2, 3, \dots\}$", r"$5\Z$", r"$\{0\}$", r"$\Z$"],
    r"""Sub-ring test: non-empty, closed under $a - b$ and under $ab$.

The non-negative integers fail the first condition: $0 - 1 = -1$ is not in the set (no additive inverses).

$5\Z$, $\{0\}$ $(= 0\Z)$ and $\Z$ $(= 1\Z)$ all pass; in fact the sub-rings of $\Z$ are exactly the sets $n\Z$, $n \ge 0$. (If sub-rings had to contain $1$, $5\Z$ and $\{0\}$ would also fail, which is why the convention is stated.)""")

# 17
T.single(3, ["characteristic", "fields"],
    r"An integral domain $D$ has exactly $25$ elements. Its characteristic is",
    [r"$5$", r"$25$", r"$0$", r"$2$"],
    r"""$D$ is finite, so $n \cdot 1 = 0$ for some $n > 0$ and $\operatorname{char} D \ne 0$. The characteristic of an integral domain is then a prime $p$. Also $p$ is the additive order of $1$, which divides $\lvert D\rvert = 25$ by Lagrange. So
$$p \mid 25,\ p \text{ prime} \implies p = 5.$$
(Such a $D$ is a field, by "finite integral domain $\Rightarrow$ field": the field of order $5^2$.)

$25$ is the order, not the characteristic, and is not prime. $0$ is impossible for a finite ring.""")

# 18
T.single(1, ["integral-domains", "fields"],
    r"For an integer $n \ge 2$, the ring $\Z_n$ is a field if and only if",
    [r"$n$ is prime", r"$n$ is odd", r"$n$ is a power of a prime", r"$n$ is square-free"],
    r"""If $n = rs$ with $1 < r, s < n$, then $r \cdot s = 0$ in $\Z_n$, a zero divisor, so $\Z_n$ is not even an integral domain. If $n = p$ is prime, every $a \ne 0$ has $\gcd(a, p) = 1$, so $a$ is a unit. Hence $\Z_n$ is a field $\iff$ $n$ is prime.

Counterexamples to the others: $9$ is odd and a prime power, and $6$ is square-free, but $\Z_9$ and $\Z_6$ have zero divisors.""")

# 19
T.single(3, ["special-elements", "integral-domains"],
    r"The number of solutions of $x^2 + 3x + 2 = 0$ in $\Z_6$ is",
    [r"$4$", r"$2$", r"$0$", r"$3$"],
    r"""Test all six residues:

| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|:---|:---|:---|:---|:---|:---|:---|
| $x^2 + 3x + 2$ | $2$ | $6$ | $12$ | $20$ | $30$ | $42$ |
| mod $6$ | $2$ | $0$ | $0$ | $2$ | $0$ | $0$ |

So $x = 1, 2, 4, 5$: four solutions. Factor: $(x + 1)(x + 2) = 0$, and in $\Z_6$ a product can vanish without either factor vanishing (e.g. $x = 1$: $2 \cdot 3 = 6 \equiv 0$).

The answer $2$ (just $x \equiv -1, -2$, i.e. $5, 4$) assumes no zero divisors; "at most $2$ roots" holds only over an integral domain.""")

# 20
T.single(3, ["properties"],
    r"Let $R$ be a ring in which $a^2 = a$ for every $a \in R$. Which of the following must hold?",
    [r"$a + a = 0$ for every $a \in R$", r"$R$ has no zero divisors", r"$R$ is a field", r"$R$ has exactly two elements"],
    r"""Apply $x^2 = x$ to $x = a + a$:
$$a + a = (a + a)^2 = a^2 + a^2 + a^2 + a^2 = 4a,$$
so $2a = 0$, i.e. $a + a = 0$. (A similar expansion of $(a + b)^2$ shows $R$ is commutative.)

The other options fail for the Boolean ring $\Z_2 \times \Z_2$: it has $4$ elements, and $(1, 0)(0, 1) = (0, 0)$ shows zero divisors, so it is not a field. ($\Z_2$ is an example with two elements, but this is not forced.)""")

# 21
T.single(3, ["special-elements", "exam-tips"],
    r"The number of **non-zero** zero divisors in the ring $\Z_2 \times \Z_4$ is",
    [r"$5$", r"$6$", r"$2$", r"$4$"],
    r"""$\Z_2 \times \Z_4$ is a finite commutative ring with unity $(1, 1)$ and $8$ elements, so each non-zero element is a unit or a zero divisor. Units:
$$U(\Z_2) \times U(\Z_4) = \{1\} \times \{1, 3\},$$
which has $2$ elements. So there are
$$8 - 1 - 2 = 5$$
non-zero zero divisors: $(1, 0), (0, 1), (0, 2), (0, 3), (1, 2)$. For example $(0, 1)(1, 0) = (0, 0)$ and $(1, 2)(0, 2) = (0, 0)$.

$6$ counts $0$ as well; $2$ is the number of units.""")

# 22 statements
T.statements(1, ["fields", "integral-domains"],
    r"Consider the following statements:",
    [r"Every field is an integral domain.",
     r"Every integral domain is a field.",
     r"Every finite integral domain is a field."],
    [r"1 and 3 only", r"1 only", r"1, 2 and 3", r"3 only"],
    r"""1. **True.** If $ab = 0$ with $a \ne 0$ in a field, then $b = a^{-1}(ab) = 0$.
2. **False.** $\Z$ is an integral domain, but $2$ has no inverse in $\Z$.
3. **True.** For $a \ne 0$, $x \mapsto ax$ is one-one by cancellation, hence onto (the ring is finite), so $ax = 1$ is solvable.

So 1 and 3 only.""")

# 23 statements
T.statements(3, ["characteristic"],
    r"Consider the following statements about rings:",
    [r"For every $n \ge 2$, the characteristic of $\Z_n$ is $n$.",
     r"In a commutative ring of prime characteristic $p$, $(a + b)^p = a^p + b^p$ for all $a, b$.",
     r"A commutative ring with unity whose characteristic is a prime has no zero divisors."],
    [r"1 and 2 only", r"1, 2 and 3", r"2 and 3 only", r"1 only"],
    r"""1. **True.** The additive order of $1$ in $\Z_n$ is $n$.
2. **True.** By the binomial theorem (valid as the ring is commutative), the middle terms are $\binom pk a^k b^{p-k}$ with $p \mid \binom pk$ for $0 < k < p$, and $p x = 0$ for all $x$.
3. **False.** $\Z_3 \times \Z_3$ has characteristic $3$, yet $(1, 0)(0, 1) = (0, 0)$. Only the converse direction holds: an integral domain has characteristic $0$ or a prime.

So 1 and 2 only.""")

# 24 match
T.match(2, ["fields", "integral-domains", "rings"],
    r"Match each ring in List I with its description in List II.",
    [r"$\Z_5$", r"$\Z$", r"$\Z_6$", r"$M_2(\R)$"],
    [r"a non-commutative ring with unity", r"a field", r"a commutative ring with unity that has zero divisors", r"an integral domain that is not a field"],
    [r"A-2, B-4, C-3, D-1", r"A-4, B-2, C-3, D-1", r"A-2, B-3, C-4, D-1", r"A-2, B-4, C-1, D-3"],
    r"""- $\Z_5$: $5$ is prime, so a field (2).
- $\Z$: no zero divisors, but $2$ is not a unit; an integral domain that is not a field (4).
- $\Z_6$: commutative with unity, and $2 \cdot 3 = 0$ (3).
- $M_2(\R)$: unity $I$, but $AB \ne BA$ in general (1).

So A-2, B-4, C-3, D-1.""")

# 25 match
T.match(2, ["characteristic"],
    r"Match each ring in List I with its characteristic in List II.",
    [r"$\Z_4 \times \Z_6$", r"$M_2(\Z_3)$", r"$\Z \times \Z_5$", r"$\Z_3 \times \Z_5$"],
    [r"$0$", r"$3$", r"$15$", r"$12$"],
    [r"A-4, B-2, C-1, D-3", r"A-4, B-1, C-2, D-3", r"A-3, B-2, C-1, D-4", r"A-4, B-2, C-3, D-1"],
    r"""The characteristic of a ring with unity is the additive order of its unity.
- $\Z_4 \times \Z_6$: $\operatorname{lcm}(4, 6) = 12$ (4).
- $M_2(\Z_3)$: $kI = 0$ iff $3 \mid k$, so $3$ (2).
- $\Z \times \Z_5$: $k(1, 1) = (k, k \bmod 5)$ is never $(0, 0)$ for $k > 0$, so $0$ (1).
- $\Z_3 \times \Z_5$: $\operatorname{lcm}(3, 5) = 15$ (3).

So A-4, B-2, C-1, D-3. Note that a factor $\Z$ forces characteristic $0$.""")

# 26 AR
T.assertion_reason(2, ["fields", "integral-domains"],
    r"$\Z_7$ is a field.",
    r"For $n \ge 2$, $\Z_n$ is a field if and only if $n$ is prime.",
    0,
    r"""Both are true, and R explains A.

R is the standard theorem: composite $n$ gives zero divisors, while for prime $p$ every non-zero class is coprime to $p$ and hence a unit. Since $7$ is prime, A follows. Explicitly, the inverses mod $7$ are $1^{-1} = 1$, $2^{-1} = 4$, $3^{-1} = 5$, $6^{-1} = 6$.""")

# 27 AR
T.assertion_reason(2, ["fields", "integral-domains"],
    r"$\Z_8$ is an integral domain.",
    r"Every finite integral domain is a field.",
    3,
    r"""A is false: $2 \cdot 4 = 8 \equiv 0$ in $\Z_8$, with $2, 4 \ne 0$. (Also $2^3 = 0$, so $2$ is nilpotent.)

R is true: for $a \ne 0$ in a finite integral domain, $x \mapsto ax$ is one-one, hence onto, so $a$ has an inverse. So A is false and R is true.""")

# 28 AR
T.assertion_reason(2, ["integral-domains", "special-elements"],
    r"$\Z_6$ is not an integral domain.",
    r"Every non-zero element of $\Z_6$ is a zero divisor.",
    2,
    r"""A is true: $2 \cdot 3 = 6 \equiv 0$ with $2, 3 \ne 0$.

R is false: $1$ and $5$ are units ($5 \cdot 5 = 25 \equiv 1$), and a unit is never a zero divisor. The zero divisors of $\Z_6$ are only $2, 3, 4$. So A is true and R is false.""")

# 29 AR
T.assertion_reason(3, ["integral-domains", "characteristic"],
    r"$\Z \times \Z$ is not an integral domain.",
    r"The characteristic of $\Z \times \Z$ is $0$.",
    1,
    r"""A is true: $(1, 0)(0, 1) = (0, 0)$ with both factors non-zero.

R is true: $k(1, 1) = (k, k) \ne (0, 0)$ for every $k > 0$.

But R does not explain A. Characteristic $0$ is consistent with being an integral domain ($\Z$ itself has characteristic $0$). The zero divisors come from the product structure, not from the characteristic.""")

# 30 AR
T.assertion_reason(2, ["fields"],
    r"A field has no zero divisors.",
    r"If $ab = 0$ and $a \ne 0$ in a field, then $b = a^{-1}(ab) = a^{-1} \cdot 0 = 0$.",
    0,
    r"""Both are true, and R explains A.

R is exactly the proof of A: a non-zero $a$ has an inverse in a field, and multiplying $ab = 0$ by $a^{-1}$ (using associativity and $x \cdot 0 = 0$) leaves $b = 0$. So a field is an integral domain.""")


def check():
    import sympy as sp
    from math import gcd, lcm
    from itertools import product

    def Zn(n):
        return range(n)

    def units(n):
        return [a for a in Zn(n) if any(a * b % n == 1 for b in Zn(n))]

    def zero_divs(n):
        return [a for a in Zn(n) if a and any(b and a * b % n == 0 for b in Zn(n))]

    def nilps(n):
        return [a for a in Zn(n) if any(pow(a, k, n) == 0 for k in range(1, n + 1))]

    def idems(n):
        return [a for a in Zn(n) if a * a % n == a]

    def is_field(n):
        return len(units(n)) == n - 1

    def is_domain(n):
        return not zero_divs(n)

    # general formulas used in the notes, brute-forced
    for n in range(2, 121):
        f = sp.factorint(n)
        rad = sp.prod(f.keys())
        assert len(units(n)) == sp.totient(n), n
        assert len(zero_divs(n)) == n - 1 - sp.totient(n), n
        assert len(nilps(n)) == n // rad, n
        assert len(idems(n)) == 2 ** len(f), n
        assert is_field(n) == is_domain(n) == sp.isprime(n), n
    # notes: Z12 worked example and Z72 idempotents
    assert units(12) == [1, 5, 7, 11] and zero_divs(12) == [2, 3, 4, 6, 8, 9, 10]
    assert nilps(12) == [0, 6] and idems(12) == [0, 1, 4, 9]
    assert idems(72) == [0, 1, 9, 64]
    assert 5 * 13 % 16 == 1 and (4 * 2 + 3) % 5 == 1
    assert sorted(x for x in Zn(8) if x * x % 8 == 1) == [1, 3, 5, 7]

    # q1
    assert not is_field(9) and is_field(7) and 3 * 3 % 9 == 0
    # q2, q3
    eq(len(units(20)), 8, "q2"); eq(sp.totient(20), 8, "q2")
    eq(len(zero_divs(20)), 11, "q3")
    assert zero_divs(20) == [2, 4, 5, 6, 8, 10, 12, 14, 15, 16, 18]
    # q4, q5, q6
    eq(len(nilps(72)), 12, "q4"); assert nilps(72) == list(range(0, 72, 6))
    eq(len(idems(30)), 8, "q5"); assert idems(30) == [0, 1, 6, 10, 15, 16, 21, 25]
    assert idems(10) == [0, 1, 5, 6], "q6"
    # q7
    eq(sp.mod_inverse(7, 18), 13, "q7"); assert 7 * 5 % 18 == 17
    # q8
    sol = [x for x in Zn(7) if (3 * x + 4) % 7 == 2]
    assert sol == [4], "q8"

    # characteristic of Z_m x Z_n by brute force: least k>0 with k*(a,b)=0 for all (a,b)
    def char_prod(ms):
        k = 1
        while True:
            if all(all(k * a % m == 0 for a in range(m)) for m in ms):
                return k
            k += 1
    eq(char_prod([4, 6]), 12, "q9"); eq(lcm(4, 6), 12, "q9")
    eq(char_prod([6, 10]), 30, "notes")
    for m in range(2, 13):
        for n in range(2, 13):
            assert char_prod([m, n]) == lcm(m, n)

    # q10: identity fails in M2(R), holds in commutative rings
    a, b = sp.symbols("a b")
    A = sp.Matrix([[1, 1], [0, 0]]); B = sp.Matrix([[0, 0], [1, 0]])
    assert (A + B) ** 2 != A ** 2 + 2 * A * B + B ** 2
    assert sp.expand((a + b) ** 2 - (a ** 2 + 2 * a * b + b ** 2)) == 0
    assert all(((x + y) ** 2 - x * x - 2 * x * y - y * y) % 6 == 0 for x in range(6) for y in range(6))

    # q11: units of Z[i] by norm, brute force over a box
    U = [(x, y) for x in range(-5, 6) for y in range(-5, 6)
         if any((x * u - y * v, x * v + y * u) == (1, 0) for u in range(-5, 6) for v in range(-5, 6))]
    assert sorted(U) == sorted([(1, 0), (-1, 0), (0, 1), (0, -1)]), "q11"

    # q12: zero divisors in C[0,1]
    x = sp.Symbol("x")
    f = sp.Max(0, sp.Rational(1, 2) - x); g = sp.Max(0, x - sp.Rational(1, 2))
    assert all((f * g).subs(x, sp.Rational(k, 100)) == 0 for k in range(101))
    assert f.subs(x, 0) != 0 and g.subs(x, 1) != 0

    # q13
    M = [sp.Matrix([[2, 4], [-1, -2]]), sp.Matrix([[1, 1], [0, 1]]),
         sp.Matrix([[1, 0], [0, 0]]), sp.Matrix([[0, 1], [1, 0]])]
    nil = [any((m ** k).is_zero_matrix for k in range(1, 4)) for m in M]
    assert nil == [True, False, False, False], "q13"
    assert M[2] ** 2 == M[2] and M[3] ** 2 == sp.eye(2) and M[1].det() == 1

    # q14
    s2 = sp.sqrt(2)
    eq((3 + s2) * (sp.Rational(3, 7) - s2 / 7), 1, "q14")
    for w in [sp.Rational(3, 11) - s2 / 11, sp.Rational(3, 7) + s2 / 7, -sp.Rational(3, 7) + s2 / 7]:
        assert sp.simplify((3 + s2) * w - 1) != 0
    eq((1 + s2) * (-1 + s2), 1, "notes")

    # q15
    s3 = sp.sqrt(3)
    eq((5 + 2 * s3) * (5 - 2 * s3) / (25 - 12), 1, "q15")   # sample inverse in Q(sqrt3)
    c = sp.root(2, 3)
    assert sp.degree(sp.minimal_polynomial(c, x), x) == 3   # so c^2 is not a + b c over Q
    assert sp.degree(sp.minimal_polynomial(s2, x), x) == 2  # 1/2 not in Z[sqrt2]: inverse of 2 is 1/2
    # {a sqrt2}: sqrt2*sqrt2 = 2 = a sqrt2 would need a = sqrt2, irrational
    assert not (2 / s2).is_rational

    # q16: subring test on samples of N0 and nZ
    N0 = range(0, 30)
    assert any((p - q) not in N0 for p in N0 for q in N0)
    for n in [0, 1, 5]:
        S = set(range(-60 * max(n, 1), 60 * max(n, 1) + 1, max(n, 1))) if n else {0}
        small = [s for s in S if abs(s) <= 20]
        assert all((p - q) % max(n, 1) == 0 and (p * q) % max(n, 1) == 0 for p in small for q in small)

    # q17: additive order of 1 divides 25 and is prime -> 5
    cands = [p for p in sp.divisors(25) if sp.isprime(p)]
    assert cands == [5], "q17"
    assert sp.Poly(x ** 2 - 2, x, modulus=5).is_irreducible

    # q18
    for n in range(2, 60):
        assert is_field(n) == sp.isprime(n)
    assert not is_field(9) and not is_field(6)

    # q19
    sol19 = [t for t in Zn(6) if (t * t + 3 * t + 2) % 6 == 0]
    assert sol19 == [1, 2, 4, 5], "q19"
    eq(len(sol19), 4, "q19")

    # q20: Boolean ring Z2 x Z2
    R = list(product(range(2), range(2)))
    mul = lambda u, v: (u[0] * v[0] % 2, u[1] * v[1] % 2)
    add = lambda u, v: ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)
    assert all(mul(r, r) == r for r in R) and all(add(r, r) == (0, 0) for r in R)
    assert mul((1, 0), (0, 1)) == (0, 0) and len(R) == 4

    # q21: Z2 x Z4 by brute force
    R = list(product(range(2), range(4)))
    m21 = lambda u, v: (u[0] * v[0] % 2, u[1] * v[1] % 4)
    U21 = [r for r in R if any(m21(r, s) == (1, 1) for s in R)]
    ZD21 = [r for r in R if r != (0, 0) and any(s != (0, 0) and m21(r, s) == (0, 0) for s in R)]
    eq(len(U21), 2, "q21"); eq(len(ZD21), 5, "q21")
    eq(len(U21), sp.totient(2) * sp.totient(4), "q21")
    assert sorted(ZD21) == sorted([(1, 0), (0, 1), (0, 2), (0, 3), (1, 2)])

    # q22: every Z_n field is domain; finite domain is field (brute force above); Z is domain not field
    for n in range(2, 60):
        if is_field(n):
            assert is_domain(n)
        if is_domain(n):
            assert is_field(n)

    # q23
    for n in range(2, 40):
        assert char_prod([n]) == n
    for p in [2, 3, 5, 7]:
        for n in [p, p * p, 2 * p]:
            if n % p == 0 and char_prod([n]) == p:
                assert all((pow(u + v, p, n) - pow(u, p, n) - pow(v, p, n)) % n == 0 for u in range(n) for v in range(n))
        assert all(sp.binomial(p, k) % p == 0 for k in range(1, p))
    assert char_prod([3, 3]) == 3
    assert ((1 * 0) % 3, (0 * 1) % 3) == (0, 0)

    # q24
    assert is_field(5) and is_domain(5)
    assert zero_divs(6) == [2, 3, 4] and units(6) == [1, 5]
    assert A * B != B * A
    # Z is a domain (spot check) but 2 is not a unit
    assert all(p * q != 0 for p in range(-20, 21) for q in range(-20, 21) if p and q)
    assert not any(2 * q == 1 for q in range(-50, 51))

    # q25
    eq(char_prod([4, 6]), 12, "q25A")
    k = next(k for k in range(1, 10) if (k * sp.eye(2)).applyfunc(lambda t: t % 3) == sp.zeros(2))
    eq(k, 3, "q25B")
    assert all((k_ != 0) for k_ in range(1, 200))   # k*(1,1) = (k, k mod 5) != (0,0): first coord k != 0
    eq(char_prod([3, 5]), 15, "q25D")
    right = [0, 3, 15, 12]
    vals = [12, 3, 0, 15]
    key = {"A": 4, "B": 2, "C": 1, "D": 3}
    for lab, v in zip("ABCD", vals):
        eq(right[key[lab] - 1], v, "q25" + lab)
    right24 = ["noncomm-unity", "field", "comm-unity-zd", "domain-not-field"]
    desc = {"A": "field" if is_field(5) else "", "B": "domain-not-field",
            "C": "comm-unity-zd" if zero_divs(6) else "", "D": "noncomm-unity"}
    key24 = {"A": 2, "B": 4, "C": 3, "D": 1}
    for lab in "ABCD":
        assert right24[key24[lab] - 1] == desc[lab], "q24" + lab

    # q26
    assert is_field(7) and units(7) == [1, 2, 3, 4, 5, 6]
    assert [sp.mod_inverse(t, 7) for t in (2, 3, 6)] == [4, 5, 6]
    # q27
    assert not is_domain(8) and 2 * 4 % 8 == 0 and pow(2, 3, 8) == 0
    # q28
    assert not is_domain(6) and 1 not in zero_divs(6) and 5 not in zero_divs(6)
    # q29: (1,0)(0,1)=(0,0) in Z x Z; k(1,1) != 0
    assert (1 * 0, 0 * 1) == (0, 0)
    assert all((k_, k_) != (0, 0) for k_ in range(1, 500))
    # q30: fields Z_p have no zero divisors
    for p in sp.primerange(2, 50):
        assert not zero_divs(p)


T.write(check)
