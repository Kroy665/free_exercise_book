# Mappings

## Maps, images and pre-images {#definitions}

A **mapping** (map, function) $f : A \to B$ is a rule that assigns to **every** $a \in A$ **exactly one** $f(a) \in B$. As a relation, $f$ is a subset of $A \times B$ in which every $a \in A$ occurs as a first coordinate exactly once.

- $A$ is the **domain**, $B$ the **codomain**.
- $f(a)$ is the **image** of $a$; any $a$ with $f(a) = b$ is a **pre-image** of $b$.
- The **range** is $f(A) = \{f(a) : a \in A\} \subseteq B$. It can be smaller than the codomain.
- Two maps are **equal** when they have the same domain, the same codomain and $f(a) = g(a)$ for every $a$. So $x \mapsto x^2$ from $\R$ to $\R$ and from $\R$ to $[0, \infty)$ are **different** maps.

For $S \subseteq A$ and $T \subseteq B$:

$$f(S) = \{f(a) : a \in S\}, \qquad f^{-1}(T) = \{a \in A : f(a) \in T\}.$$

The **pre-image** $f^{-1}(T)$ makes sense for every map; it does not need $f$ to have an inverse.

Example: $f : \R \to \R$, $f(x) = x^2$. Then $f([-1, 2]) = [0, 4]$, $f^{-1}(\{4\}) = \{-2, 2\}$, $f^{-1}([4, 9]) = [-3, -2] \cup [2, 3]$ and $f^{-1}(\{-1\}) = \varnothing$.

**How images and pre-images behave**

| Pre-images (always exact) | Images |
|:---|:---|
| $f^{-1}(T_1 \cup T_2) = f^{-1}(T_1) \cup f^{-1}(T_2)$ | $f(S_1 \cup S_2) = f(S_1) \cup f(S_2)$ |
| $f^{-1}(T_1 \cap T_2) = f^{-1}(T_1) \cap f^{-1}(T_2)$ | $f(S_1 \cap S_2) \subseteq f(S_1) \cap f(S_2)$; equality for all $S_1, S_2$ iff $f$ is injective |
| $f^{-1}(B \setminus T) = A \setminus f^{-1}(T)$ | no general rule for complements |
| $f(f^{-1}(T)) \subseteq T$; equality for all $T$ iff $f$ is surjective | $S \subseteq f^{-1}(f(S))$; equality for all $S$ iff $f$ is injective |

:::caution
$f(S_1 \cap S_2)$ can be strictly smaller than $f(S_1) \cap f(S_2)$. With $f(x) = x^2$, $S_1 = \{-1\}$, $S_2 = \{1\}$: $f(S_1 \cap S_2) = \varnothing$ but $f(S_1) \cap f(S_2) = \{1\}$.
:::

:::exam-tip
Pre-images commute with **every** set operation; images commute only with unions. When a statement question mixes the two, check the image-of-intersection line first.
:::

## Injective, surjective and bijective maps {#injective-surjective}

Let $f : A \to B$.

- **Injective (one-one):** $f(a_1) = f(a_2) \Rightarrow a_1 = a_2$. Distinct points have distinct images.
- **Surjective (onto):** $f(A) = B$. Every $b \in B$ has at least one pre-image.
- **Bijective:** both. Every $b \in B$ has **exactly one** pre-image.

**Tests in practice**

- To prove injectivity, start from $f(a_1) = f(a_2)$ and derive $a_1 = a_2$. To disprove it, exhibit two points with the same image.
- To prove surjectivity, take an arbitrary $b \in B$, solve $f(a) = b$ for $a$, and check that $a$ lies in $A$.
- A **strictly monotone** real function on an interval is injective. A continuous injective function on an interval is strictly monotone.
- For a real function: injective iff every horizontal line meets the graph at most once; surjective onto $B$ iff every horizontal line $y = b$, $b \in B$, meets it at least once.

Each property depends on the domain and codomain, not only on the formula:

| Map | Injective | Surjective |
|:---|:---:|:---:|
| $x \mapsto x^2$, $\R \to \R$ | no | no |
| $x \mapsto x^2$, $\R \to [0, \infty)$ | no | yes |
| $x \mapsto x^2$, $[0, \infty) \to [0, \infty)$ | yes | yes |
| $x \mapsto e^x$, $\R \to \R$ | yes | no (range $(0, \infty)$) |
| $x \mapsto x^3$, $\R \to \R$ | yes | yes |
| $n \mapsto 2n + 1$, $\Z \to \Z$ | yes | no (only odd values) |
| $x \mapsto 2x + 1$, $\Q \to \Q$ | yes | yes |
| $\sin$, $[-\pi/2, \pi/2] \to [-1, 1]$ | yes | yes |

**Worked example.** $f : \R \setminus \{1\} \to \R$, $f(x) = \dfrac{2x + 3}{x - 1}$.

- Injective: $\dfrac{2a + 3}{a - 1} = \dfrac{2b + 3}{b - 1}$ cross-multiplies to $-5a = -5b$, so $a = b$.
- Range: solve $y = \dfrac{2x + 3}{x - 1}$ to get $x = \dfrac{y + 3}{y - 2}$. This works for every $y \ne 2$, and $y = 2$ would need $3 = -2$. So the range is $\R \setminus \{2\}$, and $f$ is a bijection $\R \setminus \{1\} \to \R \setminus \{2\}$.

In general $x \mapsto \dfrac{ax + b}{cx + d}$ with $c \ne 0$ and $ad - bc \ne 0$ is a bijection from $\R \setminus \{-d/c\}$ onto $\R \setminus \{a/c\}$.

:::caution
"$f(x) = x^2$ is not injective" is meaningless until the domain is fixed. On $\N$ it **is** injective. Always read the domain and codomain in the stem.
:::

## Composition and the identity map {#composition}

For $f : A \to B$ and $g : B \to C$, the **composite** $g \circ f : A \to C$ is

$$(g \circ f)(a) = g(f(a)).$$

$f$ acts **first**. The composite $g \circ f$ needs the range of $f$ to lie in the domain of $g$.

**Composition is associative.** For $f : A \to B$, $g : B \to C$, $h : C \to D$,

$$h \circ (g \circ f) = (h \circ g) \circ f,$$

because both sides send $a$ to $h(g(f(a)))$ and have domain $A$ and codomain $D$. So brackets can be dropped, and $f^n = f \circ f \circ \cdots \circ f$ ($n$ times) is well defined for $f : A \to A$.

**Composition is not commutative.** With $f(x) = x + 1$ and $g(x) = x^2$ on $\R$:

$$(g \circ f)(x) = (x + 1)^2, \qquad (f \circ g)(x) = x^2 + 1.$$

Often only one of $g \circ f$, $f \circ g$ is even defined.

The **identity map** $I_A : A \to A$, $I_A(a) = a$, is a bijection, and for every $f : A \to B$

$$f \circ I_A = f = I_B \circ f.$$

Note the two different identities when $A \ne B$.

**Worked example: periodic iterates.** On $A = \R \setminus \{0, 1\}$, let $f(x) = \dfrac{1}{1 - x}$. Then

$$f^2(x) = \frac{1}{1 - \frac{1}{1 - x}} = \frac{x - 1}{x}, \qquad f^3(x) = \frac{1}{1 - \frac{x - 1}{x}} = x.$$

So $f^3 = I_A$, and $f^n$ depends only on $n \bmod 3$: $f^{2026} = f^{1} = f$, since $2026 = 3 \cdot 675 + 1$.

:::exam-tip
For iterates of a Möbius-type map, compute $f^2$ and $f^3$; if one of them is the identity, reduce the exponent modulo that period.
:::

:::caution
Read $g \circ f$ right to left: apply $f$, then $g$. Swapping the order is the most common slip; it turns $(x+1)^2$ into $x^2 + 1$.
:::

The bijections of a set onto itself, under composition, form the first example of a group (the symmetric group, next topics).

## Inverse maps; left and right inverses {#inverse}

A map $g : B \to A$ is an **inverse** of $f : A \to B$ if

$$g \circ f = I_A \quad\text{and}\quad f \circ g = I_B.$$

**Theorem.** $f$ has an inverse **if and only if** $f$ is bijective. The inverse is then unique and is written $f^{-1}$: $f^{-1}(b)$ is the unique pre-image of $b$.

*Proof idea.* If $g$ is an inverse, $f(a_1) = f(a_2)$ gives $a_1 = g(f(a_1)) = g(f(a_2)) = a_2$, and every $b = f(g(b))$ is hit. Conversely, for a bijection, sending $b$ to its unique pre-image works. If $g, h$ are both inverses, $g = g \circ (f \circ h) = (g \circ f) \circ h = h$.

**Rules** for bijections $f : A \to B$, $g : B \to C$:

- $f^{-1}$ is a bijection and $(f^{-1})^{-1} = f$.
- $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ (reverse order: "socks and shoes").
- If $f : A \to A$ satisfies $f \circ f = I_A$ (an **involution**), then $f$ is bijective and $f^{-1} = f$. Examples: $x \mapsto -x$; $x \mapsto \dfrac{x + 1}{x - 1}$ on $\R \setminus \{1\}$; complement $S \mapsto X \setminus S$ on the power set of $X$.

**Computing an inverse.** Solve $y = f(x)$ for $x$, then rename. For $f(x) = 3x - 5$ on $\R$: $x = \dfrac{y + 5}{3}$, so $f^{-1}(x) = \dfrac{x + 5}{3}$.

**One-sided inverses** (for $A \ne \varnothing$):

| $f : A \to B$ has | iff | Example on $\N = \{1, 2, 3, \dots\}$ |
|:---|:---|:---|
| a **left inverse** $g$, $g \circ f = I_A$ | $f$ is injective | $f(n) = 2n$; $g(m) = m/2$ for even $m$, $g(m) = 1$ for odd $m$ |
| a **right inverse** $h$, $f \circ h = I_B$ | $f$ is surjective | $f(n) = \lceil n/2 \rceil$; $h(m) = 2m$ |

- A left inverse is built by sending each $f(a)$ back to $a$ and the rest of $B$ anywhere. A right inverse **chooses** one pre-image of each $b$ (in general this uses the axiom of choice).
- One-sided inverses are usually **not unique**: in the left-inverse example, odd $m$ could go to any value.
- If $f$ has a left inverse $g$ and a right inverse $h$, then $g = h = f^{-1}$, by the same one-line argument as above.

:::caution
$f(n) = 2n$ on $\N$ (or $\Z$) has a left inverse but **no** right inverse, because it is not onto. "Has an inverse" in an exam always means a two-sided inverse.
:::

## Injectivity and surjectivity of composites {#composition-properties}

Let $f : A \to B$ and $g : B \to C$.

| If | then |
|:---|:---|
| $f$ and $g$ are injective | $g \circ f$ is injective |
| $f$ and $g$ are surjective | $g \circ f$ is surjective |
| $f$ and $g$ are bijective | $g \circ f$ is bijective |
| $g \circ f$ is injective | $f$ is injective (the **first** map) |
| $g \circ f$ is surjective | $g$ is surjective (the **last** map) |
| $g \circ f$ is injective and $f$ is surjective | $g$ is injective |
| $g \circ f$ is surjective and $g$ is injective | $f$ is surjective |

*Proof ideas.*

- $g \circ f$ injective: $f(a_1) = f(a_2) \Rightarrow g(f(a_1)) = g(f(a_2)) \Rightarrow a_1 = a_2$.
- $g \circ f$ surjective: every $c = g(f(a))$ is already a value of $g$.
- For the last two rows, use the surjectivity of $f$ to write points of $B$ as $f(a)$, or the injectivity of $g$ to cancel $g$.

**What does not follow.** Take $A = C = \{1\}$, $B = \{1, 2\}$, $f(1) = 1$ and $g(1) = g(2) = 1$. Then $g \circ f = I_A$ is bijective, yet $f$ is not surjective and $g$ is not injective. So:

- $g \circ f$ injective does **not** force $g$ injective;
- $g \circ f$ surjective does **not** force $f$ surjective;
- $g \circ f$ bijective gives only "$f$ injective and $g$ surjective".

**Special case.** $g \circ f = I_A$ means $g$ is a left inverse of $f$. Since $I_A$ is bijective, $f$ is injective and $g$ is surjective. Example: $f : \N \to \N$, $f(n) = n + 1$, and $g(1) = 1$, $g(m) = m - 1$ for $m \ge 2$.

:::exam-tip
Memory aid: **injective sticks to the first map, surjective sticks to the last.** In $g \circ f$, $f$ is applied first, so "$g \circ f$ one-one $\Rightarrow$ $f$ one-one" and "$g \circ f$ onto $\Rightarrow$ $g$ onto".
:::

:::caution
When the sets are finite and $\lvert A\rvert = \lvert B\rvert = \lvert C\rvert$, every injective or surjective map between them is bijective, so a counterexample needs sets of different sizes (or infinite sets).
:::

## Counting maps between finite sets {#counting}

Let $\lvert A\rvert = m$ and $\lvert B\rvert = n$.

| Maps $A \to B$ | Number |
|:---|:---|
| all maps | $n^m$ |
| injective maps ($m \le n$) | $n(n-1)\cdots(n-m+1) = \dfrac{n!}{(n-m)!}$ |
| surjective maps ($m \ge n$) | $\displaystyle\sum_{k=0}^{n} (-1)^k \binom{n}{k} (n-k)^m = n!\,S(m, n)$ |
| bijective maps ($m = n$) | $n!$ |
| strictly increasing maps (ordered sets, $m \le n$) | $\binom{n}{m}$ |
| constant maps | $n$ |

- **All maps:** each of the $m$ elements independently picks one of $n$ images.
- **Injective:** the images are chosen in order without repetition. If $m > n$, there are none.
- **Surjective:** by inclusion–exclusion, remove the maps that miss at least one of the $n$ elements. $S(m, n)$, the **Stirling number of the second kind**, counts the partitions of an $m$-set into $n$ non-empty blocks; the $n!$ assigns the blocks to the elements of $B$.

**Small Stirling numbers** $S(m, n)$:

| $m \backslash n$ | 1 | 2 | 3 | 4 |
|:---:|:---:|:---:|:---:|:---:|
| 3 | 1 | 3 | 1 | – |
| 4 | 1 | 7 | 6 | 1 |
| 5 | 1 | 15 | 25 | 10 |
| 6 | 1 | 31 | 90 | 65 |

Useful special values: $S(m, 2) = 2^{m-1} - 1$, so onto maps to a 2-set number $2^m - 2$ (all maps minus the two constants); $S(m, m - 1) = \binom{m}{2}$.

**Worked example.** Onto maps from a 5-set to a 3-set:

$$3^5 - \binom31 2^5 + \binom32 1^5 - 0 = 243 - 96 + 3 = 150 = 3! \cdot 25.$$

**Worked example.** Maps $f : \{1, 2, 3\} \to \{1, 2, 3\}$ that are **not** one-one: $3^3 - 3! = 27 - 6 = 21$.

:::caution
Do not stop inclusion–exclusion early. For onto maps from a 6-set to a 4-set, $4^6 - 4 \cdot 3^6 + 6 \cdot 2^6 - 4 = 1560$; dropping the last term gives $1564$. And $S(6, 4) = 65$ is the number of partitions, not of maps.
:::

:::exam-tip
Check a surjection count by symmetry or by a small case: onto maps from a 4-set to a 3-set are $36 = 3! \cdot 6$; by symmetry exactly one third of them, $12$, send a given element to a given image.
:::

## Self-maps of finite sets {#finite-sets}

**Pigeonhole principle.** If $A, B$ are finite and $\lvert A\rvert > \lvert B\rvert$, no map $A \to B$ is injective: two elements share an image. Equivalently, an injection $A \to B$ forces $\lvert A\rvert \le \lvert B\rvert$, and a surjection forces $\lvert A\rvert \ge \lvert B\rvert$.

**Theorem.** Let $A$ and $B$ be finite with $\lvert A\rvert = \lvert B\rvert$, and $f : A \to B$. Then

$$f \text{ injective} \iff f \text{ surjective} \iff f \text{ bijective}.$$

In particular, a map from a finite set **to itself** is one-one if and only if it is onto.

*Proof idea.* If $f$ is injective, $f(A)$ has exactly $\lvert A\rvert = \lvert B\rvert$ elements, so $f(A) = B$. If $f$ is surjective but $f(a_1) = f(a_2)$ with $a_1 \ne a_2$, then $f(A)$ has at most $\lvert A\rvert - 1$ elements, which is too few.

**This fails for infinite sets.** On $\N = \{1, 2, 3, \dots\}$:

- $n \mapsto n + 1$ and $n \mapsto 2n$ are injective but not surjective;
- $n \mapsto \lceil n/2 \rceil$ is surjective but not injective.

A set is infinite exactly when it is in bijection with a proper subset of itself (Dedekind), as $\N \to \{2, 4, 6, \dots\}$, $n \mapsto 2n$, shows.

**Uses.**

- A finite integral domain is a field: multiplication by $a \ne 0$ is an injective self-map, hence onto, so $ax = 1$ is solvable (rings topic).
- An injective linear map from a finite-dimensional space to itself is onto: the same idea with dimension in place of counting.

**Counting equal-size maps.** For $\lvert A\rvert = n$, of the $n^n$ self-maps exactly $n!$ are bijections, and every other one is neither injective nor surjective. For $n = 3$: $6$ bijections and $21$ maps that are neither.

:::exam-tip
Any question "$f : A \to A$, $A$ finite, $f$ one-one; then …" has the answer "$f$ is onto, hence bijective". It does **not** follow that $f$ is the identity or that $f \circ f = I_A$: the 3-cycle $1 \mapsto 2 \mapsto 3 \mapsto 1$ is neither.
:::

## Quick checks and traps {#exam-tips}

- **Domain and codomain first.** The same formula can be injective, surjective, both or neither depending on them: compare $2x + 1$ on $\Z$ (injective only) and on $\Q$ (bijective).
- **Inverse exists $\iff$ bijective.** A one-sided inverse needs only injectivity (left) or surjectivity (right), and is usually not unique.
- **Order of composition:** $(g \circ f)(x) = g(f(x))$; $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
- **Composite facts:** $g \circ f$ one-one $\Rightarrow$ $f$ one-one; $g \circ f$ onto $\Rightarrow$ $g$ onto. Nothing is forced about the other map.
- **Counts with $\lvert A\rvert = m$, $\lvert B\rvert = n$:** $n^m$ maps; $\frac{n!}{(n-m)!}$ injections; $n!\,S(m,n)$ surjections; $n!$ bijections when $m = n$. Quick values: onto maps $4 \to 3$: $36$; $5 \to 3$: $150$; $m \to 2$: $2^m - 2$.
- **Finite self-maps:** one-one $\iff$ onto. On $\N$ this fails ($n \mapsto n + 1$).
- **Images vs pre-images:** $f^{-1}$ of a set always exists and respects $\cap$, $\cup$ and complements; $f(S_1 \cap S_2) \subseteq f(S_1) \cap f(S_2)$ only.
- **Involutions** ($f \circ f = I$) are bijections with $f^{-1} = f$, for example $\frac{x+1}{x-1}$.
