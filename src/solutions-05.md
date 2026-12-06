# Solutions: Averages

*Exercises for [Chapter 5: Averages](ch05-averages.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch05-averages.md#exercise-1)</small>

If the mean height of 8 people is 172 cm then their total combined height is

\\[8 \\times 172 = 1376 \\mbox{ cm}.\\]

If the mean height of the 7 people remaining is 171 cm then their total combined height is

\\[7 \\times 171 = 1197 \\mbox{ cm}.\\]

Thus the height of the person who left must be

\\[1376 – 1197 = 179 \\mbox{ cm}.\\]

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch05-averages.md#exercise-2)</small>

The mean height of the 26 females in the survey was 167.4 cm. The following table shows the squared deviations from this mean for the 26 heights:

|            |        |
|------------|--------|
| \\((174-167.4)^2\\) | 43.56  |
| \\((160-167.4)^2\\) | 54.76  |
| \\((169-167.4)^2\\) | 2.56   |
| \\((174-167.4)^2\\) | 43.56  |
| \\((166-167.4)^2\\) | 1.96   |
| \\((166-167.4)^2\\) | 1.96   |
| \\((166-167.4)^2\\) | 1.96   |
| \\((171-167.4)^2\\) | 12.96  |
| \\((166-167.4)^2\\) | 1.96   |
| \\((164-167.4)^2\\) | 11.56  |
| \\((169-167.4)^2\\) | 2.56   |
| \\((165-167.4)^2\\) | 5.76   |
| \\((177-167.4)^2\\) | 92.16  |
| \\((170-167.4)^2\\) | 6.76   |
| \\((178-167.4)^2\\) | 112.36 |
| \\((173-167.4)^2\\) | 31.36  |
| \\((175-167.4)^2\\) | 57.76  |
| \\((155-167.4)^2\\) | 153.76 |
| \\((171-167.4)^2\\) | 12.96  |
| \\((156-167.4)^2\\) | 129.96 |
| \\((165-167.4)^2\\) | 5.76   |
| \\((165-167.4)^2\\) | 5.76   |
| \\((165-167.4)^2\\) | 5.76   |
| \\((167-167.4)^2\\) | 0.16   |
| \\((159-167.4)^2\\) | 70.56  |
| \\((167-167.4)^2\\) | 0.16   |
| Total      | 870.36 |

The variance for female heights is thus

\\[\\frac{870.36}{26-1} = 34.81 \\mbox{ cm}^2,\\]

giving a standard deviation of \\(\\sqrt{34.81} = 5.90\\) cm. The calculation is similar for the 34 male heights.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch05-averages.md#exercise-3)</small>

The mean number of leaves for the control group is

\\[\\frac{8 + 6 + 6 + 4 + 5 + 6}{6} = \\frac{35}{6} = 5.83 \\mbox{ leaves}\\]

while for the fertilizer group the mean is

\\[\\frac{11 + 8 + 9 + 8 + 8 + 0}{6} = \\frac{44}{6} = 7.33 \\mbox{ leaves}.\\]

It seems the fertilizer group has done a bit better on average. However, if we ignored the plant that died the fertilizer mean would change to

\\[\\frac{11 + 8 + 9 + 8 + 8}{5} = \\frac{44}{5} = 8.80 \\mbox{ leaves}.\\]

This is a better result but at the price of discarding a plant where the fertilizer may have been harmful. It is thus a scientific question as to whether or not we should include this value, based on whether or not the fertilizer may have been related to the fungal infection.

In contrast the median number of leaves for the control group is 6 while for the fertilizer group it is 8. This median doesn’t change if we ignore the plant that died.

The corresponding standard deviations are

\\[\\sqrt{\\frac{8.33}{6-1}} = 1.33 \\mbox{ leaves}\\]

for the control group and

\\[\\sqrt{\\frac{71.33}{6-1}} = 3.78 \\mbox{ leaves}\\]

for the fertilizer group. The value for the fertilizer group is greatly inflated by the 0 value. Ignoring that value reduces the standard deviation to

\\[\\sqrt{\\frac{6.80}{5-1}} = 1.30 \\mbox{ leaves},\\]

very similar to the control group value.

Finally, the quartiles are \\(Q\_1 = 5\\) and \\(Q\_3 = 6\\) for the control group and \\(Q\_1 = 8\\) and \\(Q\_3 = 9\\) for the fertilizer group, giving interquartile ranges of 1 leaf for both groups. With such small numbers of observations the interquartile range can be very sensitive. Here removing the 0 value leaves \\(Q\_1 = 8\\) but increases \\(Q\_3\\) to \\(\\frac{9+11}{2} = 10\\).

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch05-averages.md#exercise-4)</small>

Let \\(f(b)\\) be the sum of the squared prediction errors for a particular estimate, \\(b\\), so that

\\[f(b) = \\sum\_{j=1}^n (x\_j – b)^2,\\]

as given on page 63. To find the minimum value of this sum we want to find where its first derivative is equal to 0. Here

\\[f'(b) = \\sum\_{j=1}^n -2(x\_j – b) = \\left( -2 \\sum\_{j=1}^n x\_j \\right) + \\left( 2 \\sum\_{j=1}^n b \\right).\\]

We have separated the sum into its two components. Note that in the second sum we are just adding up \\(b\\) a total of \\(n\\) times, so this is just \\(n b\\). Thus we want

\\[\\left(-2 \\sum\_{j=1}^n x\_j\\right) + 2 n b = 0 \\Rightarrow n b = \\sum\_{j=1}^n x\_j,\\]

so we have a minimum when

\\[b = \\frac{\\sum\_{j=1}^n x\_j}{n}.\\]

This is just the sample mean of the \\(x\_j\\) values, as required.
