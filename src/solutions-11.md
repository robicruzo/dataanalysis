# Solutions: Discrete Distributions

*Exercises for [Chapter 11: Discrete Distributions](ch11-discrete-distributions.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-1)</small>

For the first part we want \\(P(X \\ge 5)\\) when \\(\\Binomial{X}{10}{0.3}\\). From Table 11.4, with \\(n=10\\) and \\(p=0.30\\), we find \\(\\pr{X \\ge 5} = 0.150\\).

For the second part we want \\(\\pr{X \\ge 10}\\) when \\(\\Binomial{X}{20}{0.3}\\). From Table 11.4, now with \\(n=20\\) and \\(p=0.30\\), we find \\(\\pr{X \\ge 10} = 0.048\\). This second value is substantially less than the first one. A larger sample size means that the estimated proportion will be more precise and hence less likely to be as far away from the true value (0.3) as 0.5.

## Exercise 10 {#exercise-10}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-10)</small>

We want to solve the equation

\\[\\pr{X = 5} = \\frac{e^{-\\lambda} \\lambda^5}{5!} = 0.055\\]

for \\(\\lambda\\). Since \\(5! = 120\\) we can simplify it to

\\[e^{-\\lambda} \\lambda^5 = 6.6\\]

but there is no easy way to solve this kind of equation.

One option is to take (natural) logarithms of both sides to give

\\[\\ln(e^{-\\lambda}) + \\ln(\\lambda^5) = -\\lambda + 5 \\ln(\\lambda) = \\ln(6.6) .\\]

There is a trick we can use here called \emph{fixed-point iteration}. Rearrange this equation to give

\\[\\lambda = 5 \\ln(\\lambda) - \\ln(6.6)\\]

and pick a value of \\(\\lambda\\) to start with, such as \\(\\lambda = 10\\). Substitute this into the right-hand side to get a new value of \\(\\lambda\\),

\\[\\lambda = 5 \\ln(10) - \\ln(6.6) = 9.625856.\\]

Repeat this step again and again, using the new value of \\(\\lambda\\) each time. You will get the sequence of values

\\[10 \\rightarrow 9.625856 \\rightarrow 9.435194 \\rightarrow 9.335164 \\rightarrow 9.281872 \\rightarrow \\cdots .\\]

This converges very slowly but eventually you will find that a value around \\(\\lambda = 9.21958\\) no longer changes and is thus a solution to the equation.

Note that not all initial guesses for \\(\\lambda\\) will converge. There is in fact always a second solution for this question -- can you find it?

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-2)</small>

Consider the calculation of \\(\\pr{X = 8}\\) when \\(\\Binomial{X}{15}{0.40}\\). Table 11.3 gives the value of this to be 0.118. This is obtained using the formula

\\[\\pr{X = 8} = {15 \\choose 8} 0.40^8 (1 - 0.40)^{15-8}.\\]

Using a calculator we find \\({15 \\choose 8} = 6435\\), giving

\\[\\pr{X = 8} = 6435 \\times 0.40^8 \\times 0.60^7 = 0.1180558.\\]

If you were stranded on an island without a calculator then you could use Table A.4 to estimate \\({15 \\choose 8}\\). By definition

\\[{15 \\choose 8} = \\frac{15!}{8! \\times (15-8)!}\\]

and

\\[\\log\\left(\\frac{15!}{8! \\times 7!}\\right) = \\log(15!) - (\\log(8!) + \\log(7!)) = 12.116 - (4.606 + 3.702) = 3.808,\\]

from Table A.4. Thus

\\[{15 \\choose 8} \\approx 10^{3.808} = 10^3 \\times 10^{0.808} = 1000 \\times 6.425 = 6425,\\]

working backwards from Table A.2. You can also use Table A.2 to estimate \\(0.40^8 \\times 0.60^7\\) without a calculator.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-3)</small>

Consider \\(\\Binomial{X}{3}{0.25}\\). In Table 11.3 we have \\(\\pr{X=2} = 0.141\\) and \\(\\pr{X=3} = 0.016\\) so that

\\[\\pr{X \\ge 2} = 0.141 + 0.016 = 0.157.\\]

In Table 11.4 we get the value \\(\\pr{X \\ge 2} = 0.156.\\) The discrepancy arises because each value in Table 11.3 involves rounding to 3 decimal places and adding up multiple values effectively combines these rounding errors together. The value in Table 11.4 will be more accurate since its sum is calculated with more precision before being rounded once to the 3 decimal places.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-4)</small>

In Exercise 10.1 we already saw that the expected value is

\\[E(X) = 0.125 \\times 0 + 0.375 \\times 1 + 0.375 \\times 2 + 0.125 \\times 3 = 1.5,\\]

with variance

\\[\\var{X} = 0.125(0-1.5)^2 + 0.375(1-1.5)^2 + 0.375(2-1.5)^2 + 0.125(3-1.5)^2 = 0.75,\\]

giving a standard deviation of

\\[\\sd{X} = \\sqrt{0.75} = 0.866.\\]

The formulas from Section 11.2 give

\\[\\mean{X} = n p = 3 \\times 0.5 = 1.5,\\]

and

\\[\\sd{X} = \\sqrt{3 \\times 0.5 \\times (1 - 0.5)} = 0.866,\\]

as expected.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-5)</small>

The simple Keno game involves drawing a sample of 20 balls from 80 where there is 1 ball that is a success. In the notation of Section 11.4 we have \\(N\_1 = 1\\) and \\(N\_2 = 79\\) and we want \\(\\pr{X = 1}\\) from a sample of \\(n = 20\\) balls. The value of this is

\\[\\pr{X = 1} = \\frac{{1 \\choose 1} {79 \\choose 19}}{{80 \\choose 20}} = \\frac{1 \\times 883829035553043580}{3535316142212174320} = \\frac{1}{4}.\\]

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-6)</small>

Based on the formulas in Section 11.2 we have

\\[\\mean{X} = n p = 8 \\mbox{ and } \\var{X} = np(1-p) = 6.\\]

Substituting \\(np = 8\\) into the variance formula gives \\(8(1-p) = 6\\) so that \\(p = 1 - \\frac{6}{8} = \\frac{1}{4}\\). Thus we have

\\[n \\frac{1}{4} = 8\\]

so we must have \\(n = 32\\) trials.

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-7)</small>

The likelihood function from Section 11.3 is

\\[L(p) = 4845 p^{16}(1- p)^4\\]

and we want to find the value of \\(p\\) that maximizes \\(L(p)\\). The derivative of \\(L(p)\\) with respect to \\(p\\) is

\\[L'(p) = 4845 \\left( 16p^{15} (1-p)^4 - 4p^{16}(1-p)^3 \\right),\\]

using the product rule for derivatives. We can simplify this by taking out the common expression \\(4p^{15}(1-p)^3\\) from inside the brackets, giving

\\[L'(p) = 4845 \\times 4p^{15}(1-p)^3 \\left( 4(1-p) - p \\right).\\]

This can only be 0 when \\(4(1-p) - p = 4 - 5p = 0\\), so the maximum will occur when \\(p = \\frac{4}{5} = 0.8\\). Thus MLE estimate for the probability \\(p\\) is 0.8.

## Exercise 8 {#exercise-8}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-8)</small>

Following the notation in Section 11.4 and Exercise 11.5, we now have \\(N\_1 = 10\\) and \\(N\_2 = 70\\) and we want \\(\\pr{X = 10}\\) from a sample of \\(n = 20\\) balls. Now

\\[\\pr{X = 10} = \\frac{{10 \\choose 10} {70 \\choose 10}}{{80 \\choose 20}} = \\frac{1 \\times 396704524216}{3535316142212174320} = \\frac{17}{151499090},\\]

or about 1 in 9 million. (The jackpot is usually at least \\\$2 million to somewhat balance out these unlikely odds.)

Note that in both this example and Exercise 11.5 the first choice only had one possibility, with \\({1 \\choose 1} = {10 \\choose 10} = 1\\). This is because we had chosen 1 or 10 numbers, depending on the game, and required all of them to appear in order to win.

## Exercise 9 {#exercise-9}

<small>[← Back to exercise](ch11-discrete-distributions.md#exercise-9)</small>

The following figure shows the counts obtained in each square of an 8×8 grid overlaid on the area:

![](img/spatial2.png)

The 64 counts have mean 2.344 with standard deviation 1.5958. This gives a coefficient of determination of 1.08642, reasonably close to 1. The following table shows the expected frequencies based on a Poisson(2.344) distribution:

|          |       |       |       |       |       |       |       |
|----------|-------|-------|-------|-------|-------|-------|-------|
| Count    | 0     | 1     | 2     | 3     | 4     | 5     | 6+    |
| Observed | 9     | 11    | 17    | 12    | 8     | 5     | 2     |
| Poisson  | 0.096 | 0.225 | 0.264 | 0.206 | 0.121 | 0.057 | 0.032 |
| Expected | 6.1   | 14.4  | 16.9  | 13.2  | 7.7   | 3.6   | 2.1   |

There are some discrepancies between the observed and expected counts but overall they seem quite close. We can return to this example in Chapter 22 to see if the differences are statistically significant.
