# Solutions: Categorical Data

*Exercises for [Chapter 22: Categorical Data](ch22-categorical-data.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-1)</small>

As in Table 22.2, with 900 digits we would expect to see each digit \\(\\frac{900}{10} = 90\\) times. The table below shows the observed counts:

|          |     |     |     |     |     |     |     |     |     |     |
|----------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Digit    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   |
| Observed | 87  | 117 | 67  | 40  | 170 | 94  | 101 | 113 | 61  | 50  |
| Expected | 90  | 90  | 90  | 90  | 90  | 90  | 90  | 90  | 90  | 90  |

The \\(\\chi^2\\) statistic is

\\[\\chi^2 = \\frac{(87 - 90)^2}{90} + \\frac{(117 - 90)^2}{90} + \\cdots + \\frac{(50 - 90)^2}{90} = 147.5.\\]

With 10 outcomes we have \\(10 - 1 = 9\\) degrees of freedom and so the \\(P\\)-value is \\(\\pr{\\chi\_9^2 \\ge 147.5}\\). From Table 22.4, this is less than 0.001, substantial evidence that the second batch of human random digits are not uniformly distributed either.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-2)</small>

With 1800 digits we would expect to see each digit \\(\\frac{1800}{10} = 180\\) times. The table below shows the observed counts:

|          |     |     |     |     |     |     |     |     |     |     |
|----------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Digit    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   |
| Observed | 176 | 165 | 185 | 184 | 184 | 170 | 184 | 184 | 180 | 188 |
| Expected | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |

The \\(\\chi^2\\) statistic is

\\[\\chi^2 = \\frac{(176 - 180)^2}{180} + \\frac{(165 - 180)^2}{180} + \\cdots + \\frac{(188 - 180)^2}{180} = 2.74.\\]

With 10 outcomes we have \\(10 - 1 = 9\\) degrees of freedom and so the \\(P\\)-value is \\(\\pr{\\chi\_9^2 \\ge 2.74}\\). From Table 22.4, this is greater than 0.95, no evidence to suggest that the digits of \\(e\\) are not uniformly distributed.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-3)</small>

With 1800 digits we would expect to see each digit \\(\\frac{1800}{10} = 180\\) times. The table below shows the observed counts:

|          |     |     |     |     |     |     |     |     |     |     |
|----------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Digit    | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   |
| Observed | 162 | 195 | 186 | 173 | 175 | 188 | 173 | 178 | 180 | 190 |
| Expected | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |

The \\(\\chi^2\\) statistic is

\\[\\chi^2 = \\frac{(162 - 180)^2}{180} + \\frac{(195 - 180)^2}{180} + \\cdots + \\frac{(190 - 180)^2}{180} = 4.87.\\]

With 10 outcomes we have \\(10 - 1 = 9\\) degrees of freedom and so the \\(P\\)-value is \\(\\pr{\\chi\_9^2 \\ge 4.87}\\). From Table 22.4, this is greater than 0.25, no evidence to suggest that the digits of \\(\\pi\\) are not uniformly distributed.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-4)</small>

With 120 rolls we would expect to see each die outcome \\(\\frac{120}{6} = 20\\) times. The table below shows the observed counts:

|          |     |     |     |     |     |     |
|----------|-----|-----|-----|-----|-----|-----|
| Outcome  | 1   | 2   | 3   | 4   | 5   | 6   |
| Observed | 16  | 22  | 18  | 12  | 32  | 20  |
| Expected | 20  | 20  | 20  | 20  | 20  | 20  |

The \\(\\chi^2\\)statistic is

\\[\\chi^2 = \\frac{(16 - 20)^2}{20} + \\frac{(22 - 20)^2}{20} + \\cdots + \\frac{(20 - 20)^2}{20} = 11.6.\\]

With 6 outcomes we have \\(6 - 1 = 5\\) degrees of freedom and so the \\(P\\)-value is \\(\\pr{\\chi\_5^2 \\ge 11.6}\\). From Table 22.4, this is somewhere between 0.05 and 0.025, some evidence that the dice outcomes at Mossgiel are unusual.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-5)</small>

The observed and expected counts from the solution to Exercise 11.9 are

|          |       |       |       |       |       |       |       |
|----------|-------|-------|-------|-------|-------|-------|-------|
| Count    | 0     | 1     | 2     | 3     | 4     | 5     | 6+    |
| Observed | 9     | 11    | 17    | 12    | 8     | 5     | 2     |
| Poisson  | 0.096 | 0.225 | 0.264 | 0.206 | 0.121 | 0.057 | 0.032 |
| Expected | 6.1   | 14.4  | 16.9  | 13.2  | 7.7   | 3.6   | 2.1   |

The \\(\\chi^2\\) statistic is

\\[\\chi^2 = \\frac{(9 - 6.1)^2}{6.1} + \\frac{(11 - 14.4)^2}{14.4} + \\cdots + \\frac{(2 - 2.1)^2}{2.1} = 2.85.\\]

With 7 groups and an unknown parameter (\\(\\lambda\\)) we have \\(7 - 1 - 1= 5\\) degrees of freedom and so the \\(P\\)-value is \\(\\pr{\\chi\_5^2 \\ge 2.85}\\). From Table 22.4, this is greater than 0.25, no evidence to suggest that the distribution is not Poisson.

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-6)</small>

The observed counts for pizza preference by region are given in the following table.

|            |          |           |        |         |         |       |
|------------|----------|-----------|--------|---------|---------|-------|
|            | Mushroom | Pineapple | Prawns | Sausage | Spinach | Total |
| Ironbard   | 28       | 49        | 30     | 49      | 44      | 200   |
| Providence | 43       | 41        | 28     | 44      | 44      | 200   |
| Total      | 71       | 90        | 58     | 93      | 88      | 400   |

The expected counts if the two variables were independent are

|       |          |           |        |         |         |       |
|-------|----------|-----------|--------|---------|---------|-------|
|       | Mushroom | Pineapple | Prawns | Sausage | Spinach | Total |
| South | 35.5     | 45.0      | 29.0   | 46.5    | 44.0    | 200   |
| North | 35.5     | 45.0      | 29.0   | 46.5    | 44.0    | 200   |
| Total | 71       | 90        | 58     | 93      | 88      | 400   |

The \\(\\chi^2\\) statistic is then

\\[\\chi^2 = \\frac{(28 - 35.5)^2}{35.5} + \\frac{(49 - 45.0)^2}{45.0} + \\cdots + \\frac{(44 - 44.0)^2}{44.0} = 4.22.\\]

With 2 rows and 5 columns we have \\((2 - 1) \\times (5-1) = 4\\) degrees of freedom and so the \\(P\\)-value is \\(\\pr{\\chi\_4^2 \\ge 4.22}\\). From Table 22.4, this is greater than 0.25, giving no evidence of a difference in pizza preference between the two islands.

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-7)</small>

The non-smokers have a large number of women in the 65+ age group. Mortality is naturally high in this group anyway and so overall the rate of death for non-smokers appears higher. That is, it is actually because smokers don't live so long that the overall mortality of smokers appears lower!

## Exercise 8 {#exercise-8}

<small>[← Back to exercise](ch22-categorical-data.md#exercise-8)</small>

Calculating the marginal totals gives

|                |          |       |       |         |       |
|----------------|----------|-------|-------|---------|-------|
| Age group      | Under 18 | 18-25 | 26-40 | Over 40 | Total |
| Interested     | 136      | 42    | 48    | 75      | 301   |
| Not interested | 83       | 18    | 31    | 17      | 149   |
| Total          | 219      | 60    | 79    | 92      | 450   |

Assuming age group and interest in green roof systems are independent, we can calculate expected values such as

\\[\\frac{301}{450} \\times \\frac{219}{450} \\times 450 = \\frac{301 \\times 219}{450} = 146.5\\]

for the number of under 18's interested in green roof systems. Calculating the other 7 values gives the table of expected values

|                |          |       |       |         |
|----------------|----------|-------|-------|---------|
| Age group      | Under 18 | 18-25 | 26-40 | Over 40 |
| Interested     | 146.5    | 40.1  | 52.8  | 61.5    |
| Not interested | 72.5     | 19.9  | 26.2  | 30.5    |

The \\(\\chi^2\\) statistic to compare the observed counts with these expected counts is

\\[\\frac{(136 - 146.5)^2}{146.5} + \\frac{(42 - 40.1)^2}{40.1} + \\cdots + \\frac{(17 - 30.5)^2}{30.5} = 12.764.\\]

The \\(P\\)-value is \\(\\pr{\\chi^2\_3 \\ge 12.764}\\), between 0.01 and 0.005 from Table 22.4. Thus there is strong evidence of an association between age group and interest in green roof systems.
