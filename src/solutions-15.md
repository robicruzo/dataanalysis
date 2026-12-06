# Solutions: Decisions

*Exercises for [Chapter 15: Decisions](ch15-decisions.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch15-decisions.md#exercise-1)</small>

Let \\(\\mu\\) be the mean passage time of light measured by Newcomb's apparatus. We want to test whether the apparatus is systematically giving a result different to the currently accepted value of 33.02. Thus we want to test \\(H\_0: \\mu = 33.02\\) against the alternative \\(H\_1: \\mu \\ne 33.02\\).

For all \\(n=66\\) observations we have \\(\\overline{x} = 26.21\\) and \\(s = 10.745\\). Our test statistic is then

\\[t\_{66-1} = \\frac{26.21 - 33.02}{10.745/\\sqrt{66}} = -5.15.\\]

The two-sided \\(P\\)-value is \\(2\\pr{T\_{65} \\ge 5.15}\\). From the table we see that this will be less than \\(2 \\times 0.0001 = 0.0002\\), substantial evidence that the apparatus was biased overall.

However, as discussed in Chapter 6, the initial observations in the data may not be as reliable as later measurements. It may be this that has resulted in the significant evidence of bias. To be fair to Newcomb we could drop the first 15 observations and work with the remaining \\(n = 51\\) observations. We now find a mean of \\(\\overline{x} = 27.98\\) so the estimate is closer to the true value. However the standard deviation is now \\(s = 4.798\\) and so the \\(t\\) statistic,

\\[t\_{51-1} = \\frac{27.98 - 33.02}{4.798/\\sqrt{51}} = -7.50,\\]

actually gives stronger evidence of bias than before! The extra variability of the unusual observations was really diluting our ability to detect the bias.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch15-decisions.md#exercise-2)</small>

Let \\(\\mu\\) be the mean ratio of height to forearm length for the Islanders. We want to test \\(H\_0: \\mu = 6\\) against the alternative \\(H\_1: \\mu \\ne 6\\).

A box plot for the \\(n = 60\\) ratios shows that a mean of 6 seems quite unlikely.

![](img/hf-ratio.svg)

For a t-test we find \\(\\overline{x} = 6.87\\) and \\(s = 0.2804\\). Our test statistic is then

\\[t\_{60-1} = \\frac{6.87 - 6}{0.2804/\\sqrt{60}} = 24.045.\\]

The corresponding two-sided \\(P\\)-value will be close to 0 giving very strong evidence that the height-to-forearm ratio for the Islanders is not 6.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch15-decisions.md#exercise-3)</small>

If the mean increase is 0 then the null hypothesis is actually true. The probability of detecting this "difference" is thus the probability of rejecting the null hypothesis when it is true. This is the significance level, \\(\\alpha\\), and here we have \\(\\alpha = 0.05\\).

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch15-decisions.md#exercise-4)</small>

To detect an increase of \\(\\mu = 2\\) when \\(\\sigma = 3\\) we have a signal-to-noise ratio of \\(\\frac{2}{3} = 0.67\\). We can use the figure to estimate the sample size using the dashed (one-sided test) line. The result is a sample size of \\(n=15\\). (The exact value from software is \\(n = 15.36\\).)

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch15-decisions.md#exercise-5)</small>

Let \\(\\mu\\) be the mean additional hours of sleep provided by substance 2 over substance 1. We want to test \\(H\_0: \\mu = 0\\) against \\(H\_1: \\mu \> 0\\).

For the \\(n = 10\\) subjects we find a mean of \\(\\overline{x} = 1.58\\) additional hours of sleep with standard deviation \\(s = 1.2300\\) hours. The \\(P\\)-value is

\\[\\pr{\\overline{X} \\ge 1.58} = \\prbig{T\_9 \\ge \\frac{1.58 - 0}{1.2300/\\sqrt{10}}} = \\pr{T\_9 \\ge 4.06}.\\]

From the table, we find this probability is between 0.005 and 0.001. This gives strong evidence against \\(H\_0\\), suggesting that substance 2 does tend to give more additional hours of sleep than substance 1.
