import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qlib import Topic, eq

T = Topic("math.modalg.mappings")

# ---------------------------------------------------------------- easy singles
# q1
T.single(1, ["counting"],
    r"If $\lvert A\rvert = 3$ and $\lvert B\rvert = 4$, the number of mappings from $A$ to $B$ is",
    [r"$64$", r"$81$", r"$12$", r"$24$"],
    r"""Each of the $3$ elements of $A$ independently chooses one of the $4$ elements of $B$:
$$4^3 = 64.$$
$81 = 3^4$ counts maps from $B$ to $A$ (base and exponent swapped); $24$ counts only the injective maps $A \to B$.""")

# q2
T.single(1, ["counting"],
    r"The number of one-one mappings from a set with $3$ elements to a set with $5$ elements is",
    [r"$60$", r"$125$", r"$10$", r"$243$"],
    r"""The images must be distinct, so choose them in order:
$$5 \cdot 4 \cdot 3 = \frac{5!}{2!} = 60.$$
$125 = 5^3$ counts all maps; $10 = \binom53$ counts only the possible image sets, forgetting which element goes where.""")

# q3
T.single(1, ["injective-surjective"],
    r"Which of the following maps $f : \R \to \R$ is a bijection?",
    [r"$f(x) = x^3 + 1$", r"$f(x) = x^2 + 1$", r"$f(x) = e^x$", r"$f(x) = x^3 - x$"],
    r"""$x^3 + 1$ is strictly increasing, so injective, and $y = x^3 + 1$ has the real solution $x = \sqrt[3]{y - 1}$ for every $y$, so it is onto.

- $x^2 + 1$: $f(1) = f(-1)$, and the range is $[1, \infty)$.
- $e^x$: injective, but the range is $(0, \infty)$, so $-1$ has no pre-image.
- $x^3 - x$: onto, but $f(0) = f(1) = f(-1) = 0$.""")

# q4
T.single(1, ["composition"],
    r"Let $f, g : \R \to \R$ be $f(x) = x + 1$ and $g(x) = x^2$. Then $(g \circ f)(x)$ equals",
    [r"$(x + 1)^2$", r"$x^2 + 1$", r"$x^2(x + 1)$", r"$2x + 1$"],
    r"""$(g \circ f)(x) = g(f(x))$: apply $f$ first, then $g$:
$$g(x + 1) = (x + 1)^2.$$
$x^2 + 1 = f(g(x))$ is $f \circ g$, the order slip. Composition is not commutative.""")

# q5
T.single(1, ["inverse"],
    r"The inverse of the bijection $f : \R \to \R$, $f(x) = 3x - 5$, is",
    [r"$f^{-1}(x) = \dfrac{x + 5}{3}$", r"$f^{-1}(x) = \dfrac{x - 5}{3}$", r"$f^{-1}(x) = \dfrac{1}{3x - 5}$", r"$f^{-1}(x) = 3x + 5$"],
    r"""Solve $y = 3x - 5$ for $x$: $x = \dfrac{y + 5}{3}$. Renaming,
$$f^{-1}(x) = \frac{x + 5}{3}.$$
Check: $f\!\left(\frac{x+5}{3}\right) = x + 5 - 5 = x$. The reciprocal $\frac{1}{3x - 5}$ confuses $f^{-1}$ with $1/f$.""")

# q6
T.single(1, ["injective-surjective", "finite-sets"],
    r"Let $\N = \{1, 2, 3, \dots\}$ and $f : \N \to \N$, $f(n) = n + 1$. Then $f$ is",
    [r"one-one but not onto", r"onto but not one-one", r"a bijection", r"neither one-one nor onto"],
    r"""One-one: $m + 1 = n + 1 \Rightarrow m = n$.

Not onto: $f(n) = 1$ needs $n = 0 \notin \N$.

So $f$ is an injective self-map of an infinite set that is not surjective, which is impossible for a finite set.""")

# q7
T.single(1, ["finite-sets"],
    r"Let $A = \{1, 2, 3, 4, 5\}$ and let $f : A \to A$ be one-one. Then",
    [r"$f$ is onto", r"$f$ need not be onto", r"$f$ is the identity map", r"$f \circ f = I_A$"],
    r"""$f$ is injective, so $f(A)$ has $5$ distinct elements of $A$; hence $f(A) = A$ and $f$ is onto (a bijection).

$f$ need not be the identity, nor an involution: $1 \mapsto 2 \mapsto 3 \mapsto 1$ (fixing $4, 5$) has $f \circ f \ne I_A$.""")

# ---------------------------------------------------------------- medium singles
# q8
T.single(2, ["definitions"],
    r"For $f : \R \to \R$, $f(x) = x^2$, the pre-image $f^{-1}([4, 9])$ is",
    [r"$[-3, -2] \cup [2, 3]$", r"$[2, 3]$", r"$[16, 81]$", r"$[-3, 3]$"],
    r"""$f^{-1}([4, 9]) = \{x : 4 \le x^2 \le 9\} = \{x : 2 \le \lvert x\rvert \le 3\}$:
$$[-3, -2] \cup [2, 3].$$
$[2, 3]$ forgets the negative roots; $[16, 81] = f([4, 9])$ is the image, not the pre-image; $[-3, 3]$ wrongly includes $\lvert x\rvert < 2$. The pre-image exists even though $f$ has no inverse.""")

# q9
T.single(2, ["injective-surjective"],
    r"The range of $f : \R \setminus \{1\} \to \R$, $f(x) = \dfrac{2x + 3}{x - 1}$, is",
    [r"$\R \setminus \{2\}$", r"$\R \setminus \{1\}$", r"$\R \setminus \{-\frac32\}$", r"$\R$"],
    r"""Solve $y = \dfrac{2x + 3}{x - 1}$: $yx - y = 2x + 3$, so
$$x = \frac{y + 3}{y - 2}.$$
This is a valid $x \ne 1$ for every $y \ne 2$, and $y = 2$ would need $-2 = 3$. So the range is $\R \setminus \{2\}$ (ratio of the leading coefficients, $a/c$).

$\R \setminus \{1\}$ is the domain; $-\frac32$ is the zero of $f$, which is attained.""")

# q10
T.single(2, ["inverse"],
    r"Let $f : \R \setminus \{1\} \to \R \setminus \{1\}$, $f(x) = \dfrac{x + 1}{x - 1}$. Then $f^{-1}(x)$ is",
    [r"$\dfrac{x + 1}{x - 1}$", r"$\dfrac{x - 1}{x + 1}$", r"$\dfrac{1 - x}{1 + x}$", r"$\dfrac{x + 1}{1 - x}$"],
    r"""Compute $f \circ f$:
$$f(f(x)) = \frac{\frac{x+1}{x-1} + 1}{\frac{x+1}{x-1} - 1} = \frac{2x}{2} = x.$$
So $f \circ f = I$, $f$ is an involution and $f^{-1} = f$.

$\dfrac{x - 1}{x + 1}$ is $1/f(x)$, the reciprocal, not the inverse map.""")

# q11
T.single(2, ["injective-surjective"],
    r"For which choice of domain and codomain is $f(x) = \sin x$ a bijection?",
    [r"$[-\frac{\pi}{2}, \frac{\pi}{2}] \to [-1, 1]$", r"$[0, \pi] \to [0, 1]$", r"$[0, \pi] \to [-1, 1]$", r"$\R \to [-1, 1]$"],
    r"""On $[-\frac{\pi}{2}, \frac{\pi}{2}]$, $\sin$ is strictly increasing (injective) and takes every value from $-1$ to $1$ (onto). This is the branch inverted by $\sin^{-1}$.

- $[0, \pi] \to [0, 1]$: onto but not one-one, since $\sin\frac{\pi}{6} = \sin\frac{5\pi}{6}$.
- $[0, \pi] \to [-1, 1]$: also misses $-1$.
- $\R \to [-1, 1]$: onto but periodic, so not one-one.""")

# q12
T.single(2, ["injective-surjective"],
    r"The map $f : \Z \to \Z$, $f(n) = n + (-1)^n$, is",
    [r"a bijection", r"one-one but not onto", r"onto but not one-one", r"neither one-one nor onto"],
    r"""For even $n$, $f(n) = n + 1$ (odd); for odd $n$, $f(n) = n - 1$ (even). So $f$ swaps $2k \leftrightarrow 2k + 1$:
$$f(f(n)) = n \text{ for all } n.$$
An involution is a bijection with $f^{-1} = f$. Check: $f(0) = 1$, $f(1) = 0$, $f(2) = 3$, $f(3) = 2$, $f(-1) = -2$.""")

# q13
T.single(2, ["composition-properties"],
    r"Let $f : A \to B$ and $g : B \to C$ be maps such that $g \circ f$ is one-one. Which of the following must be true?",
    [r"$f$ is one-one", r"$g$ is one-one", r"$f$ is onto", r"$g$ is onto"],
    r"""If $f(a_1) = f(a_2)$, then $g(f(a_1)) = g(f(a_2))$, and $g \circ f$ one-one gives $a_1 = a_2$. So $f$ is one-one.

Nothing more is forced. With $A = C = \{1\}$, $B = \{1, 2\}$, $f(1) = 1$ and $g \equiv 1$: $g \circ f = I_A$ is one-one, but $g$ is not one-one and $f$ is not onto. (Onto-ness of $g$ holds in this example, but take $C = \{1, 2\}$ with $g \equiv 1$ and it fails.)""")

# q14
T.single(2, ["inverse"],
    r"Let $\N = \{1, 2, 3, \dots\}$ and $f : \N \to \N$, $f(n) = 2n$. Then $f$ has",
    [r"a left inverse but no right inverse", r"a right inverse but no left inverse", r"a two-sided inverse", r"neither a left nor a right inverse"],
    r"""$f$ is one-one but not onto (odd numbers are missed).

- Left inverse: $g(m) = m/2$ for even $m$, $g(m) = 1$ for odd $m$ gives $g(f(n)) = n$.
- Right inverse $h$ with $f \circ h = I$ would make $f$ onto: $m = f(h(m))$ for every $m$. Impossible for $m = 1$.

Left inverse $\iff$ injective; right inverse $\iff$ surjective.""")

# q15
T.single(2, ["counting"],
    r"The number of onto mappings from $\{1, 2, 3, 4\}$ to $\{a, b\}$ is",
    [r"$14$", r"$16$", r"$8$", r"$12$"],
    r"""Of the $2^4 = 16$ maps, only the two constant maps miss an element of $\{a, b\}$:
$$2^4 - 2 = 14 = 2!\,S(4, 2) = 2 \cdot 7.$$
$16$ counts all maps.""")

# q16
T.single(2, ["counting"],
    r"The number of onto mappings from a set with $5$ elements to a set with $3$ elements is",
    [r"$150$", r"$25$", r"$147$", r"$243$"],
    r"""Inclusion–exclusion over the images that are missed:
$$3^5 - \binom31 2^5 + \binom32 1^5 = 243 - 96 + 3 = 150.$$
Equivalently $3!\,S(5, 3) = 6 \cdot 25$. $25$ counts the partitions into $3$ blocks and forgets to assign them; $147$ stops after two terms.""")

# q17
T.single(2, ["counting", "finite-sets"],
    r"The number of mappings $f : \{1, 2, 3\} \to \{1, 2, 3\}$ that are **not** one-one is",
    [r"$21$", r"$6$", r"$27$", r"$20$"],
    r"""There are $3^3 = 27$ maps, of which $3! = 6$ are one-one (bijections). So
$$27 - 6 = 21.$$
For a finite set mapped to itself, these $21$ maps are also exactly the maps that are not onto.""")

# ---------------------------------------------------------------- hard singles
# q18
T.single(3, ["composition"],
    r"On $A = \R \setminus \{0, 1\}$ let $f(x) = \dfrac{1}{1 - x}$ and $f^n = f \circ f \circ \cdots \circ f$ ($n$ times). Then $f^{2026}(x)$ equals",
    [r"$\dfrac{1}{1 - x}$", r"$\dfrac{x - 1}{x}$", r"$x$", r"$1 - x$"],
    r"""Compute the first iterates:
$$f^2(x) = \frac{1}{1 - \frac{1}{1-x}} = \frac{x - 1}{x}, \qquad f^3(x) = \frac{1}{1 - \frac{x-1}{x}} = x.$$
So $f^3 = I_A$ and $f^n$ depends on $n \bmod 3$. Since $2026 = 3 \cdot 675 + 1$,
$$f^{2026} = f = \frac{1}{1 - x}.$$
$\frac{x-1}{x}$ is $f^2$ (an off-by-one in the remainder).""")

# q19
T.single(3, ["counting"],
    r"The number of onto mappings from a set with $6$ elements to a set with $4$ elements is",
    [r"$1560$", r"$65$", r"$1564$", r"$4096$"],
    r"""$$4^6 - \binom41 3^6 + \binom42 2^6 - \binom43 1^6 = 4096 - 2916 + 384 - 4 = 1560.$$
Check: $4!\,S(6, 4) = 24 \cdot 65 = 1560$.

$65 = S(6,4)$ forgets the $4!$; $1564$ drops the last inclusion–exclusion term; $4096$ counts all maps.""")

# q20
T.single(3, ["counting"],
    r"The number of onto mappings $f : \{1, 2, 3, 4\} \to \{1, 2, 3\}$ with $f(1) = 1$ is",
    [r"$12$", r"$36$", r"$27$", r"$6$"],
    r"""There are $3^4 - 3 \cdot 2^4 + 3 = 36$ onto maps. Permuting the codomain shows that $f(1)$ takes each value equally often, so $36/3 = 12$ have $f(1) = 1$.

Direct check: $f(2), f(3), f(4)$ must cover $\{2, 3\}$: $3^3 - 2 \cdot 2^3 + 1 = 12$.

$27$ counts all maps with $f(1) = 1$, onto or not.""")

# q21
T.single(3, ["composition-properties", "inverse"],
    r"Let $f : A \to B$ and $g : B \to A$ be maps with $g \circ f = I_A$. Then necessarily",
    [r"$f$ is one-one and $g$ is onto", r"$f$ is onto and $g$ is one-one", r"$f$ and $g$ are both bijections", r"$f$ is a bijection and $g = f^{-1}$"],
    r"""$g \circ f = I_A$ is a bijection. The composite being one-one forces the **first** map $f$ to be one-one; being onto forces the **last** map $g$ to be onto.

They need not be bijections: $A = \{1\}$, $B = \{1, 2\}$, $f(1) = 1$, $g \equiv 1$ gives $g \circ f = I_A$, yet $f$ is not onto and $g$ is not one-one. So $g$ is only a **left inverse** of $f$.""")

# ---------------------------------------------------------------- statements
# q22
T.statements(2, ["definitions"],
    r"Let $f : X \to Y$ be a map, $S_1, S_2 \subseteq X$ and $T_1, T_2, T \subseteq Y$. Consider:",
    [r"$f^{-1}(T_1 \cap T_2) = f^{-1}(T_1) \cap f^{-1}(T_2)$ for every map $f$.",
     r"$f(S_1 \cap S_2) = f(S_1) \cap f(S_2)$ for every map $f$.",
     r"$f(f^{-1}(T)) = T$ for every $T \subseteq Y$ if and only if $f$ is onto."],
    [r"1 and 3 only", r"1, 2 and 3", r"1 only", r"2 and 3 only"],
    r"""1. True: $x \in f^{-1}(T_1 \cap T_2) \iff f(x) \in T_1$ and $f(x) \in T_2$.
2. False: only $\subseteq$ holds. With $f(x) = x^2$, $S_1 = \{-1\}$, $S_2 = \{1\}$: $f(S_1 \cap S_2) = \varnothing \ne \{1\} = f(S_1) \cap f(S_2)$. Equality for all sets needs $f$ one-one.
3. True: always $f(f^{-1}(T)) = T \cap f(X)$, which is $T$ for every $T$ iff $f(X) = Y$.""")

# q23
T.statements(3, ["composition-properties"],
    r"Let $f : A \to B$ and $g : B \to C$ be maps. Consider:",
    [r"If $g \circ f$ is onto, then $g$ is onto.",
     r"If $g \circ f$ is one-one and $f$ is onto, then $g$ is one-one.",
     r"If $g \circ f$ is a bijection, then $f$ is a bijection."],
    [r"1 and 2 only", r"1, 2 and 3", r"1 only", r"2 and 3 only"],
    r"""1. True: each $c = g(f(a))$ is a value of $g$.
2. True: let $g(b_1) = g(b_2)$. As $f$ is onto, $b_i = f(a_i)$, so $(g \circ f)(a_1) = (g \circ f)(a_2)$, hence $a_1 = a_2$ and $b_1 = b_2$.
3. False: $A = C = \{1\}$, $B = \{1, 2\}$, $f(1) = 1$, $g \equiv 1$. Then $g \circ f = I_A$ is a bijection, but $f$ is not onto. Only "$f$ one-one, $g$ onto" follows.""")

# ---------------------------------------------------------------- match
# q24
T.match(2, ["counting"],
    r"Let $\lvert A\rvert = 3$ and $\lvert B\rvert = 4$. Match each set of maps in List I with its size in List II.",
    [r"all maps $A \to B$", r"one-one maps $A \to B$", r"onto maps $B \to A$", r"bijections $A \to A$"],
    [r"$6$", r"$24$", r"$36$", r"$64$"],
    [r"A-4, B-2, C-3, D-1", r"A-4, B-3, C-2, D-1", r"A-3, B-2, C-4, D-1", r"A-4, B-2, C-1, D-3"],
    r"""- A: $4^3 = 64$.
- B: $4 \cdot 3 \cdot 2 = 24$.
- C: $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 = 81 - 48 + 3 = 36$.
- D: $3! = 6$.""")

# q25
T.match(3, ["injective-surjective", "finite-sets"],
    r"Match each map in List I with its property in List II. Here $\N = \{1, 2, 3, \dots\}$.",
    [r"$f : \N \to \N$, $f(n) = \lceil n/2 \rceil$",
     r"$f : \Z \to \Z$, $f(n) = 2n + 1$",
     r"$f : \Q \to \Q$, $f(x) = 2x + 1$",
     r"$f : \R \to \R$, $f(x) = x^2 - 2x$"],
    [r"one-one but not onto", r"onto but not one-one", r"bijective", r"neither one-one nor onto"],
    [r"A-2, B-1, C-3, D-4", r"A-1, B-2, C-3, D-4", r"A-2, B-3, C-1, D-4", r"A-3, B-1, C-2, D-4"],
    r"""- A: $f(1) = f(2) = 1$, but $f(2m) = m$ hits every $m$: onto, not one-one.
- B: $2m + 1 = 2n + 1 \Rightarrow m = n$, but the values are all odd: one-one, not onto.
- C: the same formula on $\Q$ is onto, since $x = \frac{y - 1}{2} \in \Q$: bijective.
- D: $f(0) = f(2) = 0$, and $x^2 - 2x = (x - 1)^2 - 1 \ge -1$ misses $-2$: neither.

B and C differ only in the domain: the classic trap.""")

# ---------------------------------------------------------------- assertion-reason
# q26
T.assertion_reason(1, ["inverse"],
    r"The map $f : \R \to \R$, $f(x) = 2x + 3$, has an inverse map.",
    r"A map has an inverse if and only if it is a bijection.",
    0,
    r"""R is the standard theorem. A is true because $f$ is a bijection: $2a + 3 = 2b + 3 \Rightarrow a = b$, and $y = 2x + 3$ gives $x = \frac{y - 3}{2} \in \R$. So R explains A, and $f^{-1}(x) = \frac{x - 3}{2}$.""")

# q27
T.assertion_reason(2, ["inverse"],
    r"The map $f : \Z \to \Z$, $f(n) = 2n$, has a right inverse.",
    r"A map with non-empty domain has a left inverse if and only if it is one-one.",
    3,
    r"""A is false: a right inverse $h$ with $f \circ h = I_\Z$ would make $f$ onto, but $1 \ne 2h(1)$ for every $h(1)\in\Z$.

R is true (send each $f(a)$ back to $a$ and the rest anywhere). Here $f$ is one-one, so it has a **left** inverse; it has no right inverse.""")

# q28
T.assertion_reason(2, ["composition"],
    r"For maps $f : A \to B$, $g : B \to C$, $h : C \to D$, $h \circ (g \circ f) = (h \circ g) \circ f$.",
    r"Composition of maps is commutative.",
    2,
    r"""A is true: both sides map $A \to D$ and send $a$ to $h(g(f(a)))$, so composition is associative.

R is false: with $f(x) = x + 1$ and $g(x) = x^2$ on $\R$, $(g \circ f)(x) = (x+1)^2$ but $(f \circ g)(x) = x^2 + 1$.""")

# q29
T.assertion_reason(3, ["finite-sets"],
    r"Every one-one map from $\{1, 2, \dots, n\}$ to itself is onto.",
    r"There is a one-one map from $\N$ to itself that is not onto.",
    1,
    r"""A is true: an injective $f$ has $n$ distinct values in an $n$-element set, so it hits all of them.

R is true: $n \mapsto n + 1$ on $\N = \{1, 2, \dots\}$ misses $1$.

R does not explain A. It shows the opposite behaviour of infinite sets; the reason for A is counting (the pigeonhole principle).""")

# q30
T.assertion_reason(3, ["inverse", "finite-sets"],
    r"For a set $X$, the map $c : \mathcal{P}(X) \to \mathcal{P}(X)$, $c(S) = X \setminus S$, is a bijection.",
    r"$c \circ c$ is the identity map of $\mathcal{P}(X)$.",
    0,
    r"""R is true: $X \setminus (X \setminus S) = S$.

A map with $c \circ c = I$ has $c$ as a two-sided inverse of itself, so it is a bijection with $c^{-1} = c$. So A is true and R is exactly the reason.""")


# ---------------------------------------------------------------- checks
def check():
    import sympy as sp
    from itertools import product, combinations
    from math import comb, factorial as fact

    x, y = sp.symbols("x y", real=True)

    def maps(m, n):                     # all maps {0..m-1} -> {0..n-1}, as tuples
        return list(product(range(n), repeat=m))
    inj = lambda f: len(set(f)) == len(f)
    surj = lambda f, n: set(f) == set(range(n))

    def n_onto(m, n):
        return sum((-1) ** k * comb(n, k) * (n - k) ** m for k in range(n + 1))

    # stirling table in the notes, by brute force (partitions via onto maps / n!)
    for (m, n), s in {(3, 2): 3, (4, 2): 7, (4, 3): 6, (5, 2): 15, (5, 3): 25, (5, 4): 10,
                      (6, 2): 31, (6, 3): 90, (6, 4): 65}.items():
        brute = sum(surj(f, n) for f in maps(m, n))
        eq(brute, fact(n) * s, f"S({m},{n})")
        eq(sp.functions.combinatorial.numbers.stirling(m, n), s, f"S({m},{n}) sympy")
        eq(n_onto(m, n), brute, f"incl-excl {m},{n}")

    # q1, q2
    eq(len(maps(3, 4)), 64, "q1")
    eq(sum(inj(f) for f in maps(3, 5)), 60, "q2")
    eq(comb(5, 3), 10, "q2 d")

    # q3
    eq(sp.solve(sp.Eq(x ** 3 + 1, y), x)[0].subs(y, 9), 2, "q3 solve")
    assert sp.solveset(sp.diff(x ** 3 + 1, x) < 0, x, sp.S.Reals) == sp.S.EmptySet, "q3 monotone"
    eq((x ** 2 + 1).subs(x, 1) - (x ** 2 + 1).subs(x, -1), 0, "q3 d1")
    assert sp.solveset(sp.exp(x) + 1, x, sp.S.Reals) == sp.S.EmptySet, "q3 d2"
    assert set(sp.solveset(x ** 3 - x, x, sp.S.Reals)) == {-1, 0, 1}, "q3 d3"

    # q4
    f = lambda t: t + 1; g = lambda t: t ** 2
    eq(g(f(x)), (x + 1) ** 2, "q4")
    assert sp.expand(f(g(x)) - (x + 1) ** 2) != 0

    # q5
    inv = sp.solve(sp.Eq(3 * x - 5, y), x)[0]
    eq(inv.subs(y, x), (x + 5) / 3, "q5")

    # q6: n+1 on N (checked on 1..200)
    N = range(1, 201)
    vals = [n + 1 for n in N]
    assert len(set(vals)) == len(vals) and 1 not in vals, "q6"

    # q7: injective self-maps of a 5-set are onto; a 3-cycle is not identity/involution
    for fm in maps(5, 5):
        if inj(fm):
            assert surj(fm, 5), "q7"
    c3 = (1, 2, 0, 3, 4)
    assert c3 != tuple(range(5)) and tuple(c3[c3[i]] for i in range(5)) != tuple(range(5)), "q7 d"

    # q8
    pre = sp.solve_univariate_inequality(x ** 2 >= 4, x, relational=False).intersect(
            sp.solve_univariate_inequality(x ** 2 <= 9, x, relational=False))
    assert pre == sp.Union(sp.Interval(-3, -2), sp.Interval(2, 3)), "q8"

    # q9
    fx = (2 * x + 3) / (x - 1)
    sol = sp.solve(sp.Eq(fx, y), x)[0]
    eq(sol, (y + 3) / (y - 2), "q9")
    assert sp.solve(sp.Eq(fx, 2), x) == [], "q9 y=2 not attained"
    eq(fx.subs(x, sp.Rational(-3, 2)), 0, "q9 d")

    # q10
    h = lambda t: (t + 1) / (t - 1)
    eq(h(h(x)), x, "q10")
    assert sp.solve(sp.Eq(h(x), 1), x) == [], "q10 codomain"

    # q11
    eq(sp.sin(sp.pi / 6) - sp.sin(5 * sp.pi / 6), 0, "q11 d")
    assert sp.solveset(sp.cos(x) < 0, x, sp.Interval.open(-sp.pi / 2, sp.pi / 2)) == sp.S.EmptySet, "q11 monotone"
    assert sp.solveset(sp.sin(x) + 1, x, sp.Interval(0, sp.pi)) == sp.S.EmptySet, "q11 d2"

    # q12
    F = lambda n: n + (-1) ** n
    Z = range(-50, 51)
    assert all(F(F(n)) == n for n in Z), "q12"

    # q13, q21, q23: brute force over all f: A->B, g: B->C with |A|,|B|,|C| <= 3
    found = {"q13_g_inj": False, "q13_f_onto": False, "q13_g_onto": False,
             "q23_3": False, "q21_f_onto": False, "q21_g_inj": False}
    for a, b, c in product(range(1, 4), repeat=3):
        for fm in maps(a, b):
            for gm in maps(b, c):
                gf = tuple(gm[fm[i]] for i in range(a))
                if inj(gf):
                    assert inj(fm), "q13"
                    found["q13_g_inj"] |= not inj(gm)
                    found["q13_f_onto"] |= not surj(fm, b)
                    found["q13_g_onto"] |= not surj(gm, c)
                    if surj(fm, b):
                        assert inj(gm), "q23 s2"
                if surj(gf, c):
                    assert surj(gm, c), "q23 s1"
                if inj(gf) and surj(gf, c):
                    found["q23_3"] |= not surj(fm, b)
                if c == a and gf == tuple(range(a)):          # g o f = I_A
                    assert inj(fm) and surj(gm, a), "q21"
                    found["q21_f_onto"] |= not surj(fm, b)
                    found["q21_g_inj"] |= not inj(gm)
    assert all(found.values()), found

    # q14: f(n)=2n injective, not surjective; the stated left inverse works
    G = lambda m: m // 2 if m % 2 == 0 else 1
    assert all(G(2 * n) == n for n in N) and 1 not in [2 * n for n in N], "q14"

    # q15, q16, q17, q19, q20
    eq(sum(surj(fm, 2) for fm in maps(4, 2)), 14, "q15")
    eq(sum(surj(fm, 3) for fm in maps(5, 3)), 150, "q16")
    eq(243 - 96, 147, "q16 d")
    eq(sum(not inj(fm) for fm in maps(3, 3)), 21, "q17")
    eq(sum(not surj(fm, 3) for fm in maps(3, 3)), 21, "q17 note")
    eq(sum(surj(fm, 4) for fm in maps(6, 4)), 1560, "q19")
    eq(4 ** 6 - 4 * 3 ** 6 + 6 * 2 ** 6, 1564, "q19 d")
    eq(sum(surj(fm, 3) and fm[0] == 0 for fm in maps(4, 3)), 12, "q20")

    # q18
    k = lambda t: 1 / (1 - t)
    eq(k(k(x)), (x - 1) / x, "q18 f2")
    eq(k(k(k(x))), x, "q18 f3")
    eq(2026 % 3, 1, "q18")

    # q22: brute force over all maps {0,1,2} -> {0,1,2}
    subsets = lambda n: [set(s) for r in range(n + 1) for s in combinations(range(n), r)]
    S3 = subsets(3)
    st2_fails = False
    for fm in maps(3, 3):
        img = lambda S: {fm[i] for i in S}
        pim = lambda T: {i for i in range(3) if fm[i] in T}
        for T1 in S3:
            for T2 in S3:
                assert pim(T1 & T2) == pim(T1) & pim(T2), "q22 s1"
        for S1 in S3:
            for S2 in S3:
                st2_fails |= img(S1 & S2) != img(S1) & img(S2)
        all_eq = all(img(pim(T)) == T for T in S3)
        assert all_eq == surj(fm, 3), "q22 s3"
    assert st2_fails, "q22 s2"
    # also for unequal sizes (maps 2 -> 3 and 3 -> 2) for statement 3
    for m, n in ((2, 3), (3, 2)):
        for fm in maps(m, n):
            pim = lambda T: {i for i in range(m) if fm[i] in T}
            all_eq = all({fm[i] for i in pim(T)} == T for T in subsets(n))
            assert all_eq == surj(fm, n), "q22 s3 b"

    # q24
    eq(len(maps(3, 4)), 64, "q24 A"); eq(sum(inj(fm) for fm in maps(3, 4)), 24, "q24 B")
    eq(sum(surj(fm, 3) for fm in maps(4, 3)), 36, "q24 C"); eq(sum(inj(fm) for fm in maps(3, 3)), 6, "q24 D")

    # q25
    ceil_half = lambda n: -(-n // 2)
    assert ceil_half(1) == ceil_half(2) == 1 and set(range(1, 101)) <= {ceil_half(n) for n in range(1, 202)}, "q25 A"
    assert all(2 * n + 1 != 0 for n in range(-100, 101)), "q25 B not onto (0 missed)"
    assert sp.solve(sp.Eq(2 * x + 1, y), x)[0].subs(y, sp.Rational(3, 7)).is_rational, "q25 C"
    q = x ** 2 - 2 * x
    eq(q.subs(x, 0) - q.subs(x, 2), 0, "q25 D inj")
    assert sp.solveset(q + 2, x, sp.S.Reals) == sp.S.EmptySet, "q25 D onto"

    # q26
    eq(sp.solve(sp.Eq(2 * x + 3, y), x)[0].subs(y, x), (x - 3) / 2, "q26")

    # q27: 2n never equals 1 over the integers
    assert sp.solve(sp.Eq(2 * sp.Symbol("n", integer=True), 1)) == [], "q27"

    # q28: associativity on random small maps; non-commutativity
    import random
    rnd = random.Random(1)
    for _ in range(200):
        fm, gm, hm = (tuple(rnd.randrange(4) for _ in range(4)) for _ in range(3))
        lhs = tuple(hm[gm[fm[i]]] for i in range(4))
        gf = tuple(gm[fm[i]] for i in range(4)); hg = tuple(hm[gm[i]] for i in range(4))
        assert lhs == tuple(hm[gf[i]] for i in range(4)) == tuple(hg[fm[i]] for i in range(4)), "q28"
    assert sp.expand((x + 1) ** 2 - (x ** 2 + 1)) != 0, "q28 R"

    # q29: injective self-maps of {0..n-1} are onto, n <= 5 (q7 covers 5)
    for n in range(1, 5):
        assert all(surj(fm, n) for fm in maps(n, n) if inj(fm)), "q29"

    # q30: complement on P({0,1,2}) is an involution and a bijection
    X = {0, 1, 2}
    PX = [frozenset(s) for s in subsets(3)]
    cimg = [frozenset(X - s) for s in PX]
    assert all(frozenset(X - (X - s)) == s for s in PX) and len(set(cimg)) == len(PX) == 8, "q30"


T.write(check)
