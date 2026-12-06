# Solutions: The Normal Distribution

*Exercises for [Chapter 12: The Normal Distribution](ch12-the-normal-distribution.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-1)</small>

We are assuming that the lymphocyte count, \\(X\\) , for a random person has the distribution \\(\\Normal{X}{2.5 \\times 10^9}{0.765 \\times 10^9}\\). To use the Normal distribution table we need to split the probability as

\\[\\pr{2.3 \\times 10^9 \\le X \\le 2.9 \\times 10^9} = \\pr{X \\ge 2.3 \\times 10^9} - \\pr{X \\ge 2.9 \\times 10^9}.\\]

Now

\\[\\pr{X \\ge 2.9 \\times 10^9} = \\prbig{Z \\ge \\frac{2.9 \\times 10^9 - 2.5 \\times 10^9}{0.765 \\times 10^9}} = \\pr{Z \\ge 0.52}.\\]

From Table 12.1 we have \\(\\pr{Z \\ge 0.52} = 0.302\\) . Similarly

\\[\\pr{X \\ge 2.3 \\times 10^9} = \\prbig{Z \\ge \\frac{2.3 \\times 10^9 - 2.5 \\times 10^9}{0.765 \\times 10^9}} = \\pr{Z \\ge -0.26}.\\]

Now \\(\\pr{Z \\ge -0.26} = 1 - \\pr{Z \\le -0.26} = 1 - \\pr{Z \\ge 0.26} = 1 - 0.397 = 0.603\\). Together we have

\\[\\pr{2.3 \\times 10^9 \\le X \\le 2.9 \\times 10^9} = 0.603 - 0.302 = 0.301.\\]

Note that it would have been okay to change our units to \\(10^9\\) cells/L to simplify some of these expressions.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-2)</small>

We are assuming that the copper level, \\(X\\), for a random person has the distribution \\(\\Normal{X}{18.5}{3.827}\\). Using Table 12.1 backwards we find we need to be around 2.325 standard errors above the mean to be in the highest 1%. Here this value is

\\[18.5 + 2.325 \\times 3.827 = 27.4 \\; \\mu\\mbox{mol/L}.\\]

Note that the exact number of standard errors can be found from the \\(\\infty\\) row of the t-distribution table. For a tail probability of 0.01 it gives the number of standard errors to be 2.326.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-3)</small>

The following table shows \\(\\pr{X \\ge x}\\) where \\(X\\) has the uniform distribution of female heights:

|            |       |       |       |       |       |       |       |       |       |       |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| \\(x\\) | 0     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     |
| 150        | 1.000 | 0.975 | 0.950 | 0.925 | 0.900 | 0.875 | 0.850 | 0.825 | 0.800 | 0.775 |
| 160        | 0.750 | 0.725 | 0.700 | 0.675 | 0.650 | 0.625 | 0.600 | 0.575 | 0.550 | 0.525 |
| 170        | 0.500 | 0.475 | 0.450 | 0.425 | 0.400 | 0.375 | 0.350 | 0.325 | 0.300 | 0.275 |
| 180        | 0.250 | 0.225 | 0.200 | 0.175 | 0.150 | 0.125 | 0.100 | 0.075 | 0.050 | 0.025 |

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-4)</small>

The following table shows \\(\\pr{X \\ge x}\\)where \\(X\\) has the triangular distribution of female height:

|            |       |       |       |       |       |       |       |       |       |       |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| \\(x\\) | 0     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     |
| 150        | 1.000 | 0.999 | 0.995 | 0.989 | 0.980 | 0.969 | 0.955 | 0.939 | 0.920 | 0.899 |
| 160        | 0.875 | 0.849 | 0.820 | 0.789 | 0.755 | 0.719 | 0.680 | 0.639 | 0.595 | 0.549 |
| 170        | 0.500 | 0.451 | 0.405 | 0.361 | 0.320 | 0.281 | 0.245 | 0.211 | 0.180 | 0.151 |
| 180        | 0.125 | 0.101 | 0.080 | 0.061 | 0.045 | 0.031 | 0.020 | 0.011 | 0.005 | 0.001 |

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-5)</small>

The following table shows \\(\\pr{X \\ge x}\\)where \\(X\\) has the Normal distribution of female heights (\\(\\mu = 167\\) and \\(\\sigma = 6.6\\)):

|            |       |       |       |       |       |       |       |       |       |       |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| \\(x\\) | 0     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     |
| 150        | 0.995 | 0.992 | 0.988 | 0.983 | 0.976 | 0.965 | 0.952 | 0.935 | 0.914 | 0.887 |
| 160        | 0.856 | 0.818 | 0.776 | 0.728 | 0.675 | 0.619 | 0.560 | 0.500 | 0.440 | 0.381 |
| 170        | 0.325 | 0.272 | 0.224 | 0.182 | 0.144 | 0.113 | 0.086 | 0.065 | 0.048 | 0.035 |
| 180        | 0.024 | 0.017 | 0.012 | 0.008 | 0.005 | 0.003 | 0.002 | 0.001 | 0.001 |       |

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-6)</small>

Box plots for each of the first three rows in Table 12.2 are shown below. The same range is used for the horizontal axis to emphasize the similarities and differences between the three plots.

![](img/rnorm1.svg)

![](img/rnorm2.svg)

![](img/rnorm3.svg)

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch12-the-normal-distribution.md#exercise-7)</small>

Let \\(X\_j\\) be the weight of the \\(j\\)th student, with \\(\\mean{X\_j} = 67.1\\) and \\(\\sd{X\_j} = 14.08\\), and let \\(X = X\_1 + \\cdots + X\_{20}\\) be the combined weight of 20 students. Then

\\[\\mean{X} = \\mean{X\_1} + \\cdots + \\mean{X\_{20}} = 20 \\times 67.1 = 1342 \\mbox{ kg}.\\]

Assuming independence,

\\[\\var{X} = \\var{X\_1} + \\cdots + \\var{X\_{20}} = 20 \\times 14.08^2,\\]

so \\(\\sd{X} = \\sqrt{20} \\times 14.08 = 62.97\\) kg.

We can use these values to standardize

\\[\\pr{X \\ge 1360} = \\prbig{Z \\ge \\frac{1360 - 1342}{62.97}} = \\pr{Z \\ge 0.29} = 0.386.\\]

Thus there is a 39% chance that the lift will be overloaded by 20 students.
