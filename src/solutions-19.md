# Solutions: Analysis of Variance

*Exercises for [Chapter 19: Analysis of Variance](ch19-analysis-of-variance.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch19-analysis-of-variance.md#exercise-1)</small>

When \\(n=1\\) the \\(F(n,d)\\) distribution is the distribution of the square of a \\(t\_d\\) statistic. For example, one critical value in Table 19.3 is

\\[\\pr{F\_{1,12} \\ge 4.75} = 0.05.\\]

Since the squaring removes the sign, this will correspond to a two-sided probability in the \\(t(12)\\) distribution. We find

\\[\\pr{t\_{12} \\ge 2.179} = 0.025,\\]

and indeed \\(2.179^2 = 4.748\\).

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch19-analysis-of-variance.md#exercise-2)</small>

A side-by-side dot plot shows that the three distributions are free of outliers and have similar variability:

![](img/celery-angle.svg)

The ANOVA table from software is

|           |     |        |         |        |           |
|-----------|-----|--------|---------|--------|-----------|
| Source    | df  | SS     | MS      | F      | P         |
| Storage   | 2   | 4249.7 | 2124.87 | 17.881 | 0.0002515 |
| Residuals | 12  | 1426.0 | 118.83  |        |           |
| Total     | 14  | 5675.7 |         |        |           |

The F-test thus gives strong evidence of a difference between the three means.

Note that the test does not say anything about the nature of the difference. From the plot it appears that the Water and Bag storage methods gave similar results. The question of how to make these subsequent comparisons is addressed in Chapter 20.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch19-analysis-of-variance.md#exercise-3)</small>

With 537 subjects the total degrees of freedom are 536, while with 3 consumption groups the Green Tea degrees of freedom are 2, leaving 534 for residuals. The mean sums of squares are then \\(\\frac{64.42}{2} = 32.21\\) and \\(\\frac{5809.64}{534} = 10.879\\), giving the \\(F\\) statistic

\\[F\_{2,534} = \\frac{32.21}{10.879} = 2.961.\\]

The completed ANOVA table is shown below. The \\(P\\)-value is \\(\\pr{F\_{2,534} \\ge 2.961}\\) and from the table we find this is just above 0.05, inconclusive evidence of a difference in mean BMI between the three groups.

|           |     |         |        |       |         |
|-----------|-----|---------|--------|-------|---------|
| Source    | df  | SS      | MS     | F     | P       |
| Green Tea | 2   | 64.42   | 32.21  | 2.961 | \> 0.05 |
| Residuals | 534 | 5809.64 | 10.879 |       |         |
| Total     | 536 | 5873.83 |        |       |         |

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch19-analysis-of-variance.md#exercise-4)</small>

1.  The pooled residual sum of squares is\
    \\[(207-1) \\times 11.8^2 + (114-1) \\times 11.2^2 + (216-1) \\times 10.0^2 = 64358\\]\
    with degrees of freedom \\((207-1) + (114-1) + (216-1) = 534\\).

2.  The three totals are \\(T\_1 = 207 \\times 42.0 = 8694\\), \\(T\_2 = 114 \\times 43.7 = 4982\\)and \\(T\_3 = 216 \\times 46.2 = 9979\\), giving grand total \\(T = 23655\\).

3.  This gives\
    \\[\\mbox{SSG } = \\frac{8694^2}{207} + \\frac{4982^2}{114} + \\frac{9979^2}{216} - \\frac{23655^2}{537} = 1881.\\]

4.  We can use these values to construct the following ANOVA table:\

    |           |     |       |       |       |         |
    |-----------|-----|-------|-------|-------|---------|
    | Source    | df  | SS    | MS    | F     | P       |
    | Coffee    | 2   | 1881  | 940.5 | 7.804 | ≈ 0.001 |
    | Residuals | 534 | 64358 | 120.5 |       |         |
    | Total     | 536 | 66239 |       |       |         |

    From the tables, the \\(P\\)-value is approximately 0.001, giving strong evidence of a difference in mean age between the three coffee consumption groups.
