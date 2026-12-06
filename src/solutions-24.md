# Solutions: Nonparametric Methods

*Exercises for [Chapter 24: Nonparametric Methods](ch24-nonparametric-methods.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-1)</small>

Let \\(p\\) be the probability that the right hopping speed is faster than the left hopping speed and let \\(X\\) be the count of this occurring. Our null hypothesis is that \\(\\Binomial{X}{11}{0.5}\\).

We observe \\(X = 6\\) so that the one-sided \\(P\\)-value is \\(\\pr{X \\ge 6} = 0.5\\), from the Binomial table. Thus there is no evidence of a difference from a sign test.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-2)</small>

The differences and the ranked absolute differences are shown in the following table.

|         |     |     |     |     |     |     |     |     |     |     |     |
|---------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Subject | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  |
| Left    | 124 | 86  | 98  | 112 | 104 | 190 | 135 | 110 | 78  | 82  | 94  |
| Right   | 110 | 98  | 110 | 110 | 108 | 195 | 125 | 120 | 70  | 80  | 98  |
| R - L   | -14 | 12  | 12  | -2  | 4   | 5   | -10 | 10  | -8  | -2  | 4   |
| Rank    | 11  | 9.5 | 9.5 | 1.5 | 3.5 | 5   | 7.5 | 7.5 | 6   | 1.5 | 3.5 |

The signed-rank statistic is the sum of the ranks of the positive differences,

\\[S = 9.5 + 9.5 + 3.5 + 5 + 7.5 + 3.5 = 38.5.\\]

Table 24.4 is based on ranks with no ties though we can still see that a score of 42 is required to obtain a one-sided \\(P\\)-value less than 0.25.

For the Normal approximation, the expected value of \\(S\\) is \\(\\mean{S} = \\frac{11(11+1)}{4} = 33\\) with estimated standard deviation

\\[\\sd{S} = \\sqrt{\\frac{11(11+1)(22+1)}{24}} = \\sqrt{126.5} = 11.25.\\]

(This standard deviation will be a slight over-estimate since several ranks were tied for this data.) The one-sided \\(P\\)-value is then

\\[\\pr{S \\ge 38.5} \\approx \\prbig{Z \\ge \\frac{38.5 - 33}{11.25}} = \\pr{Z \\ge 0.49} = 0.312,\\]

from the Normal Distribution table. Thus again there is no evidence of a difference in hopping speeds between the two legs.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-3)</small>

The weights and the ranked weights are shown in the following table.

|      |      |     |      |      |      |      |      |     |      |      |      |      |      |      |
|------|------|-----|------|------|------|------|------|-----|------|------|------|------|------|------|
| M    | F    | F   | F    | F    | F    | M    | F    | M   | F    | F    | M    | M    | F    | M    |
| 74   | 67   | 68  | 53   | 65   | 59   | 52   | 60   | 72  | 72   | 59   | 62   | 100  | 58   | 79   |
| 44.5 | 33.5 | 36  | 5.5  | 30.5 | 17.5 | 4    | 21   | 42  | 42   | 17.5 | 25   | 59   | 15   | 51   |
| M    | M    | F   | F    | M    | M    | M    | M    | M   | F    | M    | F    | M    | M    | F    |
| 81   | 55   | 45  | 72   | 64   | 59   | 65   | 71   | 60  | 57   | 62   | 77   | 68   | 81   | 54   |
| 54.5 | 10   | 1   | 42   | 28.5 | 17.5 | 30.5 | 39.5 | 21  | 12.5 | 25   | 49   | 36   | 54.5 | 8    |
| F    | M    | M   | F    | M    | F    | F    | M    | M   | F    | F    | M    | F    | M    | M    |
| 79   | 75   | 109 | 60   | 76   | 71   | 57   | 76   | 54  | 63   | 62   | 79   | 57   | 80   | 64   |
| 51   | 46   | 60  | 21   | 47.5 | 39.5 | 12.5 | 47.5 | 8   | 27   | 25   | 51   | 12.5 | 53   | 28.5 |
| M    | M    | M   | M    | F    | M    | F    | F    | M   | M    | M    | M    | F    | M    | F    |
| 85   | 95   | 66  | 59   | 46   | 57   | 54   | 53   | 68  | 69   | 67   | 85   | 48   | 74   | 61   |
| 56.5 | 58   | 32  | 17.5 | 2    | 12.5 | 8    | 5.5  | 36  | 38   | 33.5 | 56.5 | 3    | 44.5 | 23   |

There are 34 males and 26 females so to keep our sum (slightly) easier we can take the rank-sum statistic to be the sum of the ranks for the females,

\\[W = 33.5 + 36 + 5.5 + 30.5 + 17.5 + 21 + 42 + 17.5 + 15 + \\cdots + 23 = 561.\\]

These sample sizes are beyond exact values in Table 24.6 and so we have to use the Normal approximation. The expected value of \\(W\\) is \\(\\mean{W} = 26\\left(\\frac{26 + 34 + 1}{2}\\right) = 793\\)with estimated standard deviation

\\[\\sd{W} = \\sqrt{\\frac{26(34)(26+34+1)}{12}} = \\sqrt{1576.7} = 67.03.\\]

If we were looking to show that males were heavier than females then the one-sided \\(P\\)-value would be

\\[\\pr{W \\le 561} \\approx \\prbig{Z \\le \\frac{561 - 793}{67.03}} = \\pr{Z \\le -3.46} \< 0.001,\\]

from Table 12.1. This gives very strong evidence that male weights tend to be higher than female weights.

To carry out a t-test we need the means and standard deviations of the weights in each group. For the \\(n\_1 = 26\\) females we have \\(x\_1 = 60.65\\) kg and \\(s\_1 = 8.872\\) kg while for the \\(n\_2 = 34\\) males we have \\(x\_2 = 71.85\\) kg and \\(s\_2 = 13.018\\) kg. With minimum degrees of freedom, the test statistic is

\\[t\_{24} = \\frac{(60.65 - 71.85) - 0}{\\sqrt{\\frac{8.872^2}{26} + \\frac{13.018^2}{34}}} = \\frac{-11.2}{2.831} = -3.96.\\]

From Table 14.2 we see that the resulting \\(P\\)-value is between 0.0005 and 0.0001, giving a similar conclusion to before.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-4)</small>

The bend angles and the ranked bend angles are shown in the following table.

<table>
<tbody>
<tr>
<td>Method</td>
<td colspan="5">Bend Angle</td>
</tr>
<tr>
<td>Water</td>
<td>15</td>
<td>19</td>
<td>13</td>
<td>16</td>
<td>30</td>
</tr>
<tr>
<td>Rank</td>
<td>3</td>
<td>5</td>
<td>2</td>
<td>4</td>
<td>8</td>
</tr>
<tr>
<td>Bag</td>
<td>9</td>
<td>32</td>
<td>26</td>
<td>35</td>
<td>22</td>
</tr>
<tr>
<td>Rank</td>
<td>15</td>
<td>12</td>
<td>11</td>
<td>13</td>
<td>14</td>
</tr>
<tr>
<td>Fridge</td>
<td>80</td>
<td>47</td>
<td>44</td>
<td>53</td>
<td>61</td>
</tr>
<tr>
<td>Rank</td>
<td>15</td>
<td>12</td>
<td>11</td>
<td>13</td>
<td>14</td>
</tr>
</tbody>
</table>

From an ANOVA table for the ranks we find \\(\\mbox{SSG } = 199.6\\) and \\(\\mbox{MST } = 280/14 = 20\\), giving a Kruskal-Wallis statistic of

\\[H = \\frac{199.6}{20} = 9.98.\\]

The Kruskal-Wallis table has a row of critical values for \\(n\_1 = n\_2 = n\_3 = 5\\) and we find that the corresponding \\(P\\)-value is less than 0.01. Thus there is strong evidence of a difference in celery bend angle between the three treatments.

Alternatively, we can compare \\(H\\) to the \\(\\chi\_2^2\\) distribution to obtain the approximate \\(P\\)-value \\(\\pr{\\chi\_2^2 \\ge 9.98}\\). Table 22.4 shows this value is between 0.01 and 0.005, as above.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-5)</small>

The changes in oxytocin and the ranked changes are shown in the following table. (Here we have sorted them into the three group, rather than separating them by relationship status as in Table 7.1. You can use the names to match up cases between the tables if needed.)

|         |                 |        |      |
|---------|-----------------|--------|------|
| Group   | Name            | Change | Rank |
| Happy   | Katie Sato      | 0.00   | 9.5  |
|         | Jana Clausen    | 0.06   | 14   |
|         | Nanako Connolly | 0.04   | 12.5 |
|         | Abigail Jones   | 0.03   | 11   |
|         | Vanessa Solberg | -0.01  | 8    |
|         | Bronwyn Kimura  | 0.09   | 15   |
|         | Miyu Morris     | 0.04   | 12.5 |
|         | Berit Eklund    | 0.28   | 17   |
| Massage | Britt Solberg   | 0.76   | 24   |
|         | Jeneve Bager    | 0.33   | 19   |
|         | Gerda Jensen    | 0.19   | 16   |
|         | Kaya Solberg    | 0.44   | 20   |
|         | Yui Moore       | 0.62   | 23   |
|         | Ayaka Price     | 0.30   | 18   |
|         | Ursula Lund     | 0.48   | 21   |
|         | Miho Connolly   | 0.54   | 22   |
| Sad     | Kelly Brown     | -0.13  | 5    |
|         | Marie Sorensen  | -0.28  | 2.5  |
|         | Asuka McCarthy  | -0.10  | 7    |
|         | Tyra Carlsen    | -0.28  | 2.5  |
|         | Louise Murphy   | 0.00   | 9.5  |
|         | Kelly White     | -0.15  | 4    |
|         | Chloe Regan     | -0.11  | 6    |
|         | Ayano Collins   | -0.41  | 1    |

From an ANOVA table for the ranks we find \\(\\mbox{SSG } = 984.4\\) and \\(\\mbox{MST } = 1149/23 = 49.96\\), giving a Kruskal-Wallis statistic of

\\[H = \\frac{984.4}{49.96} = 19.7.\\]

Table 24.8 does not go as far as \\(n\_1 = n\_2 = n\_3 = 8\\) so we need to compare \\(H\\) to the \\(\\chi\_2^2\\)distribution to obtain the approximate \\(P\\)-value \\(\\pr{\\chi\_2^2 \\ge 19.7}\\). Table 22.4 shows this value is less than 0.001, very strong evidence that the changes in plasma oxytocin level differ between the three stimulus events.

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-6)</small>

The data from Exercise 2.4 was

|          |      |      |      |      |      |
|----------|------|------|------|------|------|
| Rested   | 1822 | 1568 | 1366 | 1460 | 1739 |
| Deprived | 1629 | 1045 | 1182 | 1051 | 1444 |

Replacing the 10 durations with their ranks gives

|          |     |     |     |     |     |
|----------|-----|-----|-----|-----|-----|
| Rested   | 10  | 7   | 4   | 6   | 9   |
| Deprived | 8   | 1   | 3   | 2   | 5   |

Summing the ranks in the rested group gives

\\[W = 10 + 7 + 4 + 6 + 9 = 36.\\]

If the alternative hypothesis were true then we would expect larger ranks in the rested group and so the \\(P\\)-value is \\(\\pr{W \\ge 36}\\). From Table 24.6, this value is between 0.05 and 0.01, giving some evidence that sleep-deprived durations are lower than rested durations.

Alternatively, we could use a Normal approximation to calculate the \\(P\\)-value with

\\[\\mean{W} = 5 \\times \\frac{5+5+1}{2} = 27.5 \\mbox{ and } \\sd{W} = \\sqrt{\\frac{5 \\times 5 \\times (5+5+1)}{12}} = 4.79.\\]

This gives the estimate

\\[\\pr{W \\ge 36} \\approx \\prbig{Z \\ge \\frac{36 - 27.5}{4.79}} = \\pr{Z \\ge 1.78} = 0.038.\\]

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch24-nonparametric-methods.md#exercise-7)</small>

We can assume that the \\(x\\) values are in order (ranks 1, 2, 3, 4) and will look at all of the possible permutations of the four \\(y\\) ranks paired with these. There are \\(4! = 24\\) permutations, listed in the table below. For each of these we can calculate the sum of the squared differences, given in the final column, since the Spearman correlation is simply a transformation of this value.

|     |     |     |     |            |
|-----|-----|-----|-----|------------|
| 1   | 2   | 3   | 4   | \\(D\\) |
| 1   | 2   | 3   | 4   | 0          |
| 1   | 2   | 4   | 3   | 2          |
| 1   | 3   | 2   | 4   | 2          |
| 1   | 3   | 4   | 2   | 6          |
| 1   | 4   | 2   | 3   | 6          |
| 1   | 4   | 3   | 2   | 8          |
| 2   | 1   | 3   | 4   | 2          |
| 2   | 1   | 4   | 3   | 4          |
| 2   | 3   | 1   | 4   | 6          |
| 2   | 3   | 4   | 1   | 12         |
| 2   | 4   | 1   | 3   | 10         |
| 2   | 4   | 3   | 1   | 14         |
| 3   | 1   | 2   | 4   | 6          |
| 3   | 1   | 4   | 2   | 10         |
| 3   | 2   | 1   | 4   | 8          |
| 3   | 2   | 4   | 1   | 14         |
| 3   | 4   | 1   | 2   | 16         |
| 3   | 4   | 2   | 1   | 18         |
| 4   | 1   | 2   | 3   | 12         |
| 4   | 1   | 3   | 2   | 14         |
| 4   | 2   | 1   | 3   | 14         |
| 4   | 2   | 3   | 1   | 18         |
| 4   | 3   | 1   | 2   | 18         |
| 4   | 3   | 2   | 1   | 20         |

The strongest positive correlation corresponds to \\(D = 0\\). With 24 equally likely outcomes, assuming the null hypothesis is true, we see that \\(\\pr{D \\le 0} = \\frac{1}{24} = 0.042\\). It is not possible to get \\(D = 1\\) (or any odd value) so the next strongest correlation has \\(P\\)-value \\(\\pr{D \\le 2} = \\frac{4}{24} = 0.167\\). We can continue in this way to make the following table of cumulative probabilities related to \\(D\\).

|            |       |       |       |       |       |       |       |       |       |       |       |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| \\(d\\) | 0     | 2     | 4     | 6     | 8     | 10    | 12    | 14    | 16    | 18    | 20    |
| \\(\\pr{D \\le d}\\) | 0.042 | 0.167 | 0.208 | 0.375 | 0.458 | 0.542 | 0.625 | 0.792 | 0.833 | 0.958 | 1.000 |

So the only way we can obtain significance at the 5% or 10% level is if we have the perfect \\(D = 0\\). This corresponds to a correlation of \\(r\_S = 1 - 0 = 1\\). We can get a probability less than 0.25 if \\(D \\le 4\\), corresponding to a correlation of

\\[r\_S = 1 - \\frac{6 \\times 4}{4(4^2 - 1)} = 1 - 0.4 = 0.6,\\]

in agreement with the \\(n = 4\\) row in Table 24.13.
