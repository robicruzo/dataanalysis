# Solutions: Comparing Two Means

*Exercises for [Chapter 16: Comparing Two Means](ch16-comparing-two-means.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-1)</small>

A box plot comparing the dye uptake shows that both distributions are reasonably symmetric and free of outliers so that we can use the \\(t\\) method for calculating the confidence interval.

![](img/celery-uptake.svg)

For the \\(n\_1 = 20\\) uncoated leaves we have \\(\\overline{x}\_1 = 143.80\\) and \\(s\_1 = 11.0244\\) while for the \\(n\_2 = 20\\) coated leaves we have \\(\\overline{x}\_2 = 103.55\\) and \\(s\_2 = 10.6449\\). With minimum degrees of freedom, the critical \\(t\\) value for 95% confidence is \\(t\_{19}^{\*} = 2.093\\). Thus the confidence interval is

\\[(143.80 - 103.55) \\pm 2.093 \\sqrt{ \\frac{11.0244^2}{20} + \\frac{10.6449^2}{20} } = 40.25 \\pm 7.17 \\mbox{ mm}.\\]

We are 95% confident that coating the leaves with petroleum jelly reduces the mean dye uptake by between 33.08 mm and 47.42 mm.

(Using the Welch degrees of freedom from software, \\(\\mbox{df } = 37.95\\), gives a slightly narrower interval.)

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-2)</small>

A box plot comparing the change in reaction time shows that both distributions are reasonably symmetric and free of outliers so that we can use the \\(t\\)method for calculating the confidence interval. However the variability seems quite different between the groups so that a pooled method would not be appropriate.

![](img/rum.svg)

For the \\(n\_1 = 8\\) males with caffeine we have \\(\\overline{x}\_1 = 6.601\\) and \\(s\_1 = 0.4083\\) while for the \\(n\_2 = 8\\) males with decaffeinated cola we have \\(\\overline{x}\_2 = 6.478\\) and \\(s\_2 = 1.0154\\). With minimum degrees of freedom, the critical \\(t\\) value for 95% confidence is \\(t\_{7}^{\*} = 2.365\\). Thus the confidence interval is

\\[(6.601 - 6.478) \\pm 2.365 \\sqrt{ \\frac{0.4083^2}{8} + \\frac{1.0154^2}{8} } = 0.123 \\pm 0.915 \\mbox{ cm}.\\]

We are 95% confident that the difference in change in reaction time between having caffeine or not is between -0.792 cm and 1.038 cm. That is, we are 95% confident that the effect is between caffeine increasing reaction time by an extra 1.038 cm and reducing reaction time by an extra 0.792 cm. Since 0 is well within the interval we conclude that caffeine does not appear to have an effect on the change in reaction time after drinking rum and cola.

(Note that the Welch degrees of freedom from software, \\(\\mbox{df } = 9.206\\), are very close to the minimum degrees of freedom here since the standard deviations are so different between the groups.)

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-3)</small>

A box plot comparing the reaction times shows that both distributions are reasonably symmetric. There is one female reaction time that is a little unusual but it may not have much effect since that group is quite large.

![](img/durand.svg)

For the \\(n\_1 = 28\\) females we have \\(\\overline{x}\_1 = 270.46\\) ms and \\(s\_1 = 19.5590\\) ms while for the \\(n\_2 = 16\\) males we have \\(\\overline{x}\_2 = 274.00\\) ms and \\(s\_2 = 22.3488\\) ms. With minimum degrees of freedom, the critical \\(t\\) value for 95% confidence is \\(t\_{15}^{\*} = 2.131\\). Thus the confidence interval is

\\[(270.46 - 274.00) \\pm 2.131 \\sqrt{ \\frac{19.5590^2}{28} + \\frac{22.3488^2}{16} } = -3.54 \\pm 14.28 \\mbox{ ms}.\\]

We are 95% confident that the mean reaction time for females is between 17.82 ms lower and 10.74 ms higher than the mean for males. Since 0 is well within the interval we conclude that there is inconclusive evidence of a difference in reaction times between males and females.

(Using the Welch degrees of freedom from software, \\(\\mbox{df } = 28.02\\), gives a slightly narrower interval.)

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-4)</small>

Let \\(\\mu\_1\\) and \\(\\mu\_2\\) be the mean creativity scores for healthy volunteers taking 200 mg of modafinil and placebo, respectively. We want to test \\(H\_0: \\mu\_1 = \\mu\_2\\) against \\(H\_1: \\mu\_1 \\ne \\mu\_2\\).

We could use a pooled two-sample \\(t\\) test here, with pooled standard deviation

\\[s\_p = \\sqrt{\\frac{31 \\times 3.4^2 + 31 \\times 3.8^2}{31 + 31}} = 3.6056.\\]

We can use this to calculate the \\(t\\) statistic

\\[t\_{62} = \\frac{(5.1 - 6.5) - 0}{3.6056 \\sqrt{\\frac{1}{32} + \\frac{1}{32}}} = -1.55.\\]

From the table we find \\(\\pr{T\_{62} \\le -1.55}\\) is between 0.10 and 0.05, giving a two-sided \\(P\\)-value between 0.2 and 0.1. Thus there is no evidence that modafinil has an effect on mean creativity score.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-5)</small>

Let \\(\\mu\_b\\) and \\(\\mu\_g\\) be the mean hours of weekday television watched by boys and girls, respectively. We want to test \\(H\_0: \\mu\_b = \\mu\_g\\) against \\(H\_1: \\mu\_b \\ne \\mu\_g\\).

We can again use a pooled two-sample \\(t\\) test here, with pooled standard deviation

\\[s\_p = \\sqrt{\\frac{522 \\times 0.86^2 + 494 \\times 0.88^2}{522 + 494}} = \\sqrt{0.7565} = 0.8698\\]

We can use this to calculate the \\(t\\) statistic

\\[t\_{1016} = \\frac{(2.42 - 2.24) - 0}{0.8698 \\sqrt{\\frac{1}{523} + \\frac{1}{495}}} = 3.30.\\]

From Table 14.2 we find \\(\\pr{T\_{1016} \\ge 3.30}\\) is roughly 0.0005, giving a two-sided \\(P\\)-value of around 0.001. Thus there is strong evidence that the mean hours of weekday television watched is different between boys and girls.

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-6)</small>

Let \\(\\mu\_r\\) and \\(\\mu\_d\\) be the mean durations produced by rested and sleep deprived subjects, respectively. We want to test \\(H\_0: \\mu\_r = \\mu\_d\\) against \\(H\_1: \\mu\_r \\ge \\mu\_d\\).

From the \\(n\_r = 5\\) rested observations we find \\(\\overline{x}\_r = 1591\\) ms (\\(s\_r = 189.5\\) ms) while for the \\(n\_d = 5\\) sleep deprived observations we find \\(\\overline{x}\_d = 1270\\) ms (\\(s\_d = 257.6\\) ms). We can use these to calculate the \\(t\\) statistic

\\[t\_4 = \\frac{(1591 - 1270) - 0}{\\sqrt{\\frac{189.5^2}{5} + \\frac{257.6^2}{5}}} = 2.24,\\]

where we have use the conservative degrees of freedom \\(\\mbox{df } = \\min(n\_r - 1, n\_d -1) = 4\\).

From the table we find that the \\(P\\)-value \\(\\pr{T\_4 \\ge 2.24}\\) is between 0.05 and 0.025, giving some evidence that the mean duration produced is lower for sleep deprived subjects.

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch16-comparing-two-means.md#exercise-7)</small>

Let \\(\\mu\_1\\) and \\(\\mu\_2\\) be the mean total number of plant species present in organic and conventional vineyards, respectively. We want to test \\(H\_0: \\mu\_1 = \\mu\_2\\) against \\(H\_1: \\mu\_1 \\ge \\mu\_2\\).

We can use the given summary values to calculate the \\(t\\) statistic

\\[t\_8 = \\frac{(31.1 - 26.6) - 0}{\\sqrt{\\frac{5.21^2}{9} + \\frac{1.96^2}{11}}} = 2.45,\\]

where we have use the conservative degrees of freedom \\(\\mbox{df } = \\min(n\_1 - 1, n\_2 -1) = 8\\).

From the table we find that the \pv-value \\(\\pr{T\_8 \\ge 2.45}\\) is between 0.025 and 0.01, giving moderate evidence that the mean total number of plant species is higher in organic vineyards.

Note that this result should be taken with some caution since the fifth vineyard has a very high species count, as seen in the following box plot:

![](img/vineyards.svg)

Should we be concerned? Dropping that value reduces the mean total species for organic vineyards from 31.1 to 29.75, though it also reduces the standard deviation from 5.21 to 3.45. The revised \\(t\\) statistic would be

\\[t\_7 = \\frac{(29.75 - 26.6) - 0}{\\sqrt{\\frac{3.45^2}{8} + \\frac{1.96^2}{11}}} = 2.32,\\]

with the \\(P\\)-value \\(\\pr{T\_7 \\ge 2.32}\\) now slightly above 0.025, but with a similar conclusion as before.
