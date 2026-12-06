# Solutions: Quantiles

*Exercises for [Chapter 4: Quantiles](ch04-quantiles.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch04-quantiles.md#exercise-1)</small>

The 60 age observations in order are

|     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| 15  | 15  | 16  | 16  | 17  | 18  | 19  | 19  | 19  | 19  | 19  | 20  | 20  | 21  | 22  |
| 22  | 23  | 23  | 23  | 23  | 23  | 24  | 25  | 25  | 27  | 27  | 28  | 29  | 30  | 33  |
| 33  | 35  | 35  | 36  | 36  | 36  | 36  | 37  | 37  | 38  | 39  | 39  | 40  | 41  | 41  |
| 42  | 43  | 43  | 45  | 45  | 47  | 48  | 52  | 54  | 56  | 57  | 58  | 58  | 60  | 61  |

With an even number of observations, the median will be the average of the two numbers on each side of the median position. The 30th value is 33 years while the 31st value is also 33 years, making the median age 33 years.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch04-quantiles.md#exercise-2)</small>

To find the median we first need to know how many forearm observations were collected. The figure shows the count for each reported length (assuming that values were given to the nearest centimetre). Adding all these counts together gives

\\[1+1+4+3+3+2+2+5+5+11+9+3+1 = 50.\\]

Thus the median is the average of the 25th and 26th forearm observations when placed in order. Looking at the counts, observations 22-26 are all 24 cm. Thus the median forearm length is 24 cm.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch04-quantiles.md#exercise-3)</small>

The 60 weight observations in order are

|     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| 45  | 46  | 48  | 52  | 53  | 53  | 54  | 54  | 54  | 55  | 57  | 57  | 57  | 57  | 58  |
| 59  | 59  | 59  | 59  | 60  | 60  | 60  | 61  | 62  | 62  | 62  | 63  | 64  | 64  | 65  |
| 65  | 66  | 67  | 67  | 68  | 68  | 68  | 69  | 71  | 71  | 72  | 72  | 72  | 74  | 74  |
| 75  | 76  | 76  | 77  | 79  | 79  | 79  | 80  | 81  | 81  | 85  | 85  | 95  | 100 | 109 |

With an even number of observations, the median position is between the 30th and 31st values. Thus we can take the first quartile to be the median of the first 30 observations. Since this is an even number, the median of these is the average of the 15th and 16th values, \\(Q\_1 = 58.5\\) kg.

Similarly, the third quartile will be the average of the 45th and 46th values, \\(Q\_3 = 74.5\\) kg.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch04-quantiles.md#exercise-4)</small>

Side-by-side dot plots and box plots show no substantial differences between the male and female distributions for reaction times:

![](img/reflex-dots.svg)

![](img/reflex-box.svg)

A quantile-quantile plot could also be used here to show that the two distributions match quite closely:

![](img/reflex-qq.svg)

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch04-quantiles.md#exercise-5)</small>

The side-by-side box plots again show little difference between the two groups:

![](img/music-box.svg)

Note however that the box plots are not such good pictures of the distributions since they don’t show the plants that died as clearly as the dot plots and histograms in Exercise 3.2.
