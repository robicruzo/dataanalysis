# Solutions: Multiple Comparisons

*Exercises for [Chapter 20: Multiple Comparisons](ch20-multiple-comparisons.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch20-multiple-comparisons.md#exercise-1)</small>

The ANOVA table from software is

|           |     |       |        |        |         |
|-----------|-----|-------|--------|--------|---------|
| Source    | df  | SS    | MS     | F      | P       |
| Wingspan  | 2   | 16093 | 8046.4 | 3.0959 | 0.06159 |
| Residuals | 27  | 70175 | 2599.1 |        |         |
| Total     | 29  | 86268 |        |        |         |

This F-test gives weak evidence (\\(p = 0.06\\)) of a difference in mean flight distance between the three wingspans.

The pooled standard deviation is \\(\\sqrt{\\mbox{MSE}} = \\sqrt{2599.1} = 50.98\\) cm. For 95% Bonferroni intervals based on the three comparisons we would use

\\[\\alpha = \\frac{0.05}{3} = 0.017.\\]

We thus calculate 98.3% confidence intervals based on the differences and using the pooled estimate of standard deviation.

The mean distances flown for the 6, 4 and 2 cm wingspans are 245.8, 256.5 and 299.4 cm, respectively.

The critical \\(t\_{27}\\) value required for 98.3% confidence is not available in the table and we don't have a table for the \\(t(27)\\) distribution. However, from software we find the critical value needed is \\(t\_{27}^{\*} = 2.552\\) since \\(\\pr{T\_{27} \\ge 2.552} = \\frac{0.017}{2}\\).

The interval for comparing the 6 cm wingspan with the 4 cm wingspan is thus

\begin{align\*}

(245.8 - 256.5) \pm 2.552 \sqrt{\frac{50.98^2}{10} + \frac{50.98^2}{10}} & = -10.7 \pm 2.552 \times 50.98 \sqrt{\frac{2}{10}} \\\\

& = -10.7 \pm 58.2.

\end{align\*}

The other two intervals have the same margins of error (since the samples all had the same size).

It is always important to visualize the data to check the assumptions underlying these methods. This scatter plot includes a line joining the three means together.

![](img/wings-aov.svg)

The distributions within each wingspan seem reasonably symmetric but there does seem to be differences in the variability between the groups. One consequence of this is that using a pooled standard deviation in our confidence interval will overestimate errors if the 2 cm planes are being compared and will underestimate errors if the 6 cm planes are being compared.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch20-multiple-comparisons.md#exercise-2)</small>

The ANOVA table for the regression analysis is

|           |     |       |         |        |         |
|-----------|-----|-------|---------|--------|---------|
| Source    | df  | SS    | MS      | F      | P       |
| Wingspan  | 1   | 14365 | 14364.8 | 5.5939 | 0.02519 |
| Residuals | 28  | 71903 | 2567.9  |        |         |
| Total     | 29  | 86268 |         |        |         |

We now find some moderate evidence of a wingspan effect, even though the residual error is similar to that in Exercise 20.1. The reason for this is that we are adding the extra information to the model that we have a linear relationship. With stronger assumptions we can make stronger inferences from the same amount of information. It is very important then to validate whether this assumption is appropriate. The scatter plot below now has the regression line included.

![](img/wings-lm.svg)

This does not seem a terribly plausible model for the data, especially in the presence of the variability in the 6 cm group. We should thus treat the results of this analysis with some caution.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch20-multiple-comparisons.md#exercise-3)</small>

The HSD was 105.9 lbs and looking through Table 20.3 we find the following pairwise differences to be larger than this value:

|       |            |
|-------|------------|
| Pair  | Difference |
| A - C | -132.8     |
| A - E | -175.2     |
| A - F | -256.8     |
| B - F | -175.3     |
| C - F | -124.0     |
| D - E | -115.0     |
| D - F | -196.7     |

These correspond exactly to the pairwise \\(P\\)-values that were less than 5% in Table 20.7.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch20-multiple-comparisons.md#exercise-4)</small>

From Table 19.8, the pairwise differences (mL) are

|             |            |
|-------------|------------|
| Pair        | Difference |
| Low - None  | 2.7        |
| High - None | 4.6        |
| High - Low  | 1.9        |

From Table 19.9, the pooled standard deviation is \\(\\sqrt{1.042} = 1.0208\\) with 12 degrees of freedom. The critical \\(t\\) value is 2.179, giving the LSD

\\[2.179 \\times 1.0208 \\sqrt{\\frac{1}{5} + \\frac{1}{5}} = 1.41 \\mbox{ mL}.\\]

Thus all three pairwise comparisons are found to be significant by the LSD.

The critical value for the HSD is \\(q^{\*}\_{3,12} = 3.77\\), from Table 20.8. This gives the HSD

\\[3.77 \\frac{1.0208}{\\sqrt{5}} = 1.72 \\mbox{ mL}.\\]

This is higher than the LSD, as expected, but all three pairwise comparisons are still found to be significant.
