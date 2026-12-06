# Solutions: Inferences for Proportions

*Exercises for [Chapter 17: Inferences for Proportions](ch17-inferences-for-proportions.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-1)</small>

We now want to look through Table 11.4 at the \\(p = 0.50\\) column to find the first \\(n\\)such that there is a two-sided probability less than 0.05. For \\(n=5\\) we have \\(\\pr{X \\ge 5} = 0.031\\) so this is not quite small enough. However for \\(n=6\\) we have \\(\\pr{X \\ge 6} = 0.016\\). Thus if we toss a coin 6 times and observe 6 heads or 6 tails then we could reject the null hypothesis that \\(p = 0.5\\).

The power of this procedure is then the probability of actually observing 6 heads or tails for the true value of \\(p\\). From the Binomial formula this is

\\[\\pr{X = 0} + \\pr{X = 6} = {6 \\choose 0} p^0 (1-p)^6 + {6 \\choose 6} p^6 (1-p)^0 = (1-p)^6 + p^6,\\]

and we want to find \\(p\\)such that this power is 0.80. One way to solve this is using *fixed-point iteration*. We can rearrange the equation we want to solve as

\\[p = \\sqrt[6]{0.8 - (1-p)^6}.\\]

Pick a starting value, such as \\(p = 0.5\\) and substitute into the right-hand side to get a new value of \\(p\\). Repeating this gives

\\[p = 0.5 \\rightarrow 0.96033 \\rightarrow 0.963492,\\]

after which the answer doesn't change to 6 decimal places, giving one solution for a power of 80% to be \\(p = 0.96\\).

Thus if the actually probability of heads (or tails) is 96% or higher then we will observe 6 or 0 heads at least 80% of the time. This essentially means that the only way we will detect bias with 80% power through 6 coin tosses is if the coin actually has heads (or tails) on both sides.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-2)</small>

The continuity correction uses

\\[\\pr{X = 10} = \\pr{9.5 \\le X \\le 10.5}\\]

which is a true identity for discrete \\(X\\). We have \\(\\mean{X} = 15 \\times 0.4 = 6\\) and \\(\\sd{X} = \\sqrt{15 \\times 0.4 \\times 0.6} = 1.897\\). The Normal approximation gives

\\[\\pr{X \\ge 10.5} \\approx \\prbig{Z \\ge \\frac{10.5 - 6}{1.897}} = \\pr{Z \\ge 2.37} = 0.009.\\]

Similarly

\\[\\pr{X \\ge 9.5} \\approx \\prbig{Z \\ge \\frac{9.5 - 6}{1.897}} = \\pr{Z \\ge 1.84} = 0.033,\\]

so \\(\\pr{9.5 \\le X \\le 10.5} \\approx 0.033 - 0.009 = 0.024\\). This is actually the same value as given in the Binomial distribution table (to three decimal places).

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-3)</small>

Assuming the sample size will be reasonably large, the Normal approximation gives a margin of error of

\\[m = 1.960 \\sqrt{\\frac{p(1-p)}{n}}.\\]

To solve this we need an estimate of \\(p\\). The most conservative value to choose is \\(p = 0.5\\) since this gives the largest value of \\(p(1-p)\\) and hence the worst case scenario for the resulting margin of error. We then have

\\[0.04 = 1.960 \\sqrt{\\frac{0.25}{n}} \\Rightarrow n = \\frac{1.960^2 \\times 0.25}{0.04^2} = 600.25.\\]

Thus we will need a sample size of around 600 (at most) to obtain a margin of error of 4%.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-4)</small>

This is similar to the previous exercise except that now we know we are particularly interested in values of \\(p\\) around 0.05. We can use this to estimate margin of error (instead of the conservative \\(p=0.5\\)). Thus

\\[0.005 = 1.960 \\sqrt{\\frac{0.05(0.95)}{n}} \\Rightarrow n = \\frac{1.960^2 \\times 0.0475}{0.005^2} = 7299.\\]

Thus we will need around 7300 randomizations to obtain a \\(P\\)-value around 5% correct to within a 95% margin of error of 0.5%.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-5)</small>

The proportion of Islanders in the sample who said Yes is 43/60 = 0.717. The margin of error for a 95% confidence interval is then

\\[1.96\\sqrt{\\frac{0.717 \\times (1 - 0.717)}{60}} = 0.114,\\]

so we are 95% confident that the proportion of Islanders who would say Yes is \\(0.717 \\pm 0.114\\), or between 60.3% and 83.1%.

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-6)</small>

Let \\(q\\) be the proportion of students who would say Yes to the question (the value estimated by the confidence interval in Exercise 5) and let \\(p\\) be the proportion of students who do actually approve of kissing on the first date. In Chapter 9 we saw that

\\[q \\approx 0.25 + 0.5p\\]

and we can rearrange this to get an estimate of \\(p\\) given an estimate of \\(q\\). From Exercise 5 we have an estimate for the upper limit of \\(q\\) of 0.831 which gives an estimate for the upper limit for \\(p\\) of \\(2(0.831 - 0.25) = 1.162\\). Similarly a lower limit for \\(p\\) is \\(2(0.603 - 0.25) = 0.706\\).

How can the upper limit be 1.162 when proportions have to be between 0 and 1? The reason is because we are using a Normal approximation to the proportions in our calculations and Normal distributions do not have bounds on their range and this will particularly be an issue for small sample sizes. Here we could just say that the upper limit for \\(p\\) is 1.

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch17-inferences-for-proportions.md#exercise-7)</small>

We can summarize the data in a two-way table:

|                 |         |         |
|-----------------|---------|---------|
|                 | Aspirin | Placebo |
| Cancer Death    | 75      | 47      |
| No Cancer Death | 3354    | 1663    |
| Total           | 3429    | 1710    |

The odds ratio of death due to cancer between the aspirin and control groups is

\\[\\mbox{OR } = \\frac{75/3354}{47/1663} = 0.7912.\\]

By taking logarithms, we can use the Normal distribution to calculate a \\(P\\)-value to determine whether this is significantly different from a null ratio of 1. Here

\\[\\ln(\\mbox{OR}) = \\ln(0.7912) = -0.2342\\]

with

\\[\\se{\\ln(\\mbox{OR})} = \\sqrt{\\frac{1}{75} + \\frac{1}{47} + \\frac{1}{3354} + \\frac{1}{1663}} = 0.1884.\\]

If the null hypothesis is true then we would expect \\(\\ln(\\mbox{OR}) = 0\\). We can test this using the \\(z\\) statistic

\\[z = \\frac{-0.2342 - 0}{0.1884} = -1.24.\\]

Since we are interested in the odds being lower for aspirin, the one-sided \\(P\\)-value is \\(\\pr{Z \\le -1.24} = 0.107\\). Thus there is no evidence that aspirin has lowered the odds of death due to cancer.
