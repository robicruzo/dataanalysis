# Solutions: Expectation

*Exercises for [Chapter 10: Expectation](ch10-expectation.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch10-expectation.md#exercise-1)</small>

The expected value is

\\[E(X) = 0.125 \\times 0 + 0.375 \\times 1 + 0.375 \\times 2 + 0.125 \\times 3 = 1.5.\\]

The variance is then

\\[\\var{X} = 0.125(0-1.5)^2 + 0.375(1-1.5)^2 + 0.375(2-1.5)^2 + 0.125(3-1.5)^2 = 0.75,\\]

giving a standard deviation of

\\[\\sd{X} = \\sqrt{0.75} = 0.866.\\]

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch10-expectation.md#exercise-2)</small>

The expected value is

\begin{align\*}

E(Y) & = E(X_1 + X_2 + \cdots + X_n) \\\\

& = E(X_1) + E(X_2) + \cdots + E(X_n) \\\\

& = \mu + \mu + \cdots + \mu \\\\

& = n \mu.

\end{align\*}

Assuming independence, the variance is

\begin{align\*}

\var{Y} & = \var{X_1 + X_2 + \cdots + X_n} \\\\

& = \var{X_1} + \var{X_2} + \cdots + \var{X_n} \\\\

& = \sigma^2 + \sigma^2 + \cdots + \sigma^2 \\\\

& = n \sigma^2.

\end{align\*}

The standard deviation is then \\(\\sd{Y} = \\sqrt{n \\sigma^2} = \\sigma \\sqrt{n}\\).

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch10-expectation.md#exercise-3)</small>

The density curve in Figure 8.1 is the constant function

\\[f(x) = \\frac{1}{40}, 150 \\leq x \\leq 190.\\]

From the formulas in Section 10.3 we have

\\[\\mean{X} = \\int\_{150}^{190} \\frac{1}{40} x dx = \\left[ \\frac{x^2}{80} \\right]\_{150}^{190} = \\frac{190^2 - 150^2}{80} = 170 \\mbox{ cm}.\\]

This value is not surprising since the uniform distribution is symmetric about 170 cm.

The variance is

\\[\\var{X} = \\int\_{150}^{190} \\frac{1}{40} (x - 170)^2 dx.\\]

To evaluate this we could expand out the quadratic and add up the integrals of the three separate components. Alternatively we could substitute \\(u = x - 170\\) so we have

\\[\\var{X} = \\int\_{-20}^{20} \\frac{1}{40} u^2 du.\\]

This is easy to evaluate now with

\\[\\int\_{-20}^{20} \\frac{1}{40} u^2 du = \\left[ \\frac{u^3}{120} \\right]\_{-20}^{20} = \\frac{20^3 - (-20)^3}{120} = 133.3 \\mbox{ cm}^2.\\]

The standard deviation is then \\(\\sd{X} = \\sqrt{133.3} = 11.5\\) cm.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch10-expectation.md#exercise-4)</small>

1.  We can win 0, 1 or 2 games, giving outcomes \\\$0, \\\$3 or \\\$6. (This is different to the random variable \\(2X\\) which has the same expected value as \\(X\_1 + X\_2\\) but only two possible outcomes.)
2.  Assuming independence, the probability of winning both games is \\(\\frac{1}{4} \\times \\frac{1}{4} = \\frac{1}{16}\\) while the probability of losing both games is \\(\\frac{3}{4} \\times \\frac{3}{4} = \\frac{9}{16}\\). There are two ways we could win one game: win the first and lose the second, or lose the first and win the second. Each of these has probability \\(\\frac{1}{4} \\times \\frac{3}{4} = \\frac{3}{16}\\). The probability function can be summarised by the following table:\
    |            |            |            |            |
    |------------|------------|------------|------------|
    | \\(y\\) | 0          | 3          | 6          |
    | \\(\\pr{Y = y}\\) | \\(\\frac{9}{16}\\) | \\(\\frac{6}{16}\\) | \\(\\frac{1}{16}\\) |
3.  Using these probabilities we have\
    \\[\\mean{Y} = \\frac{9}{16} 0 + \\frac{6}{16} 3 + \\frac{1}{16} 6 = \\frac{24}{16} = \\$1.50\\]\
    and\
    \\[\\var{Y} = \\frac{9}{16} (0 - 1.5)^2 + \\frac{6}{16} (3 - 1.5)^2 + \\frac{1}{16} (6 - 1.5)^2 = \\$^2 3.375,\\]\
    so that\
    \\[\\sd{Y} = \\sqrt{3.375} = \\$1.84,\\]\
    as found using the formulas in Chapter 10.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch10-expectation.md#exercise-5)</small>

1.  We have\
    \\[\\mean{X} = 0.3 \\times 0 + 0.4 \\times 1 + 0.2 \\times 2 + 0.1 \\times 3 = 1.1 \\mbox{ coffees}\\]\
    and\
    \\[\\var{X} = 0.3 \\times (0 - 1.1)^2 + 0.4 \\times (1 - 1.1)^2 + 0.2 \\times (2 - 1.1)^2 + 0.1 \\times (3 - 1.1)^2 = 0.89 \\mbox{ coffees}^2,\\]\
    so that\
    \\[\\sd{X} = \\sqrt{0.89} = 0.9434 \\mbox{ coffees}.\\]
2.  Let \\(X\_j\\) be the number of coffees purchased by student \\(j\\). Then\
    \\[\\mean{X\_1 + \\cdots + X\_{100}} = \\mean{X\_1} + \\cdots + \\mean{X\_{100}} = 100 \\times 1.1 = 110 \\mbox{ coffees}.\\]\
    Assuming independence between students,\
    \\[\\var{X\_1 + \\cdots + X\_{100}} = \\var{X\_1} + \\cdots + \\var{X\_{100}} = 100 \\times 0.9434^2,\\]\
    so that\
    \\[\\sd{X\_1 + \\cdots + X\_{100}} = \\sqrt{100} \\times 0.9434 = 9.434 \\mbox{ coffees}.\\]\
    Thus the total number of coffees sold will have mean 110 and standard deviation 9.434.
