# Solutions: Probability

*Exercises for [Chapter 8: Probability](ch08-probability.md).*

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch08-probability.md#exercise-2)</small>

The odds of the event are

\\[1.78 = \\frac{p}{1 - p},\\]

where \\(p\\) is the probability of that event. We can rearrange this to give

\\[1.78 - 1.78p = p,\\]

so that

\\[p = \\frac{1.78}{1 + 1.78} = 0.6403.\\]

In general, if the odds are \\(q\\) then

\\[p = \\frac{q}{1 + q}.\\]

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch08-probability.md#exercise-3)</small>

Calculating the log-odds uses *natural* logarithms so if the log-odds were -1.266 then the odds are

\\[e^{-1.266} = \\exp(-1.266) = 0.2820.\\]

We can then use the formula from the previous exercise to find

\\[p = \\frac{0.2820}{1 + 0.2820} = 0.2200.\\]

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch08-probability.md#exercise-4)</small>

The surprisal is

\\[2.5 = -\\log\_2(p),\\]

so that

\\[p = 2^{-2.5} = 0.1768.\\]

A surprisal of 2.5 is between getting all heads from 2 coins tosses and getting all heads from 3 coin tosses. These probabilities are 0.25 and 0.125, respectively, so the value we have found makes sense.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch08-probability.md#exercise-5)</small>

The probability is the area of the rectangle so that for a particular height, \\(x\\), we have

\\[p = P(X \\ge x) = (190 - x) \\times h = (190 - x) \\times \\frac{1}{40}.\\]

Rearranging this gives

\\[x = 190 - 40p.\\]

For example, the third quartile of this distribution, where \\(p = 0.25\\), is

\\[x = 190 - 40 \\times 0.25 = 180 \\mbox{ cm},\\]

as expected from the figure.

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch08-probability.md#exercise-6)</small>

The triangular density in makes this question a lot more messy than the previous exercise. It will be useful to consider the two halves of the triangle separately. For \\(x \\ge 170\\) the right tail is a triangle with

\\[p = P(X \\ge x) = \\frac{1}{2}(190 - x) \\left( \\frac{190 - x}{20} \\right) \\frac{1}{20}.\\]

Here \\(\\frac{190 - x}{20}\\) is the proportion of the overall height, \\(\\frac{1}{20}\\), obtained for a particular value of \\(x\\), with the maximum at \\(x = 170\\). This expression simplifies to

\\[p = \\frac{(190-x)^2}{800},\\]

so we have

\\[x = 190 - 20\\sqrt{2p}.\\]

From this expression the third quartile is where

\\[x = 190 - 20\\sqrt{2 \\times 0.25} = 190 - 20 \\times 0.7071 = 175.9 \\mbox{ cm}.\\]

For \\(x \\lt 170\\) we can write the area to the right as

\\[p = P(X \\ge x) = 1 - \\frac{1}{2}(x - 150) \\left( \\frac{x - 150}{20} \\right) \\frac{1}{20}.\\]

Here we are working out the area to the left and subtracting this value from 1 to obtain the area \\(P(X \\ge x)\\). This expression for \\(p\\) simplifies to

\\[p = 1 - \\frac{(x - 150)^2}{800},\\]

so now

\\[x = 150 + \\sqrt{800 - 800p} = 150 + 20\\sqrt{2(1-p)}.\\]

For example, the first quartile is where

\\[x = 150 + 20\\sqrt{2 \\times (1-0.75)} = 150 + 20 \\times 0.7071 = 164.1 \\mbox{ cm}.\\]

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch08-probability.md#exercise-7)</small>

Since the total area must be 1 we have

\\[\\frac{1}{2}(100 - 40)h = 1\\]

so \\(h = \\frac{1}{30}\\). Now 50 kg is half way between 40 kg and 60 kg so the height of the line at 50 kg is half way between 0 and \\(h\\), a value of \\(\\frac{1}{60}\\). Thus the area of the triangle below 50 kg is

\\[\\frac{1}{2}(50 - 40)\\frac{1}{60} = \\frac{1}{12},\\]

so the probability of being less than 50 kg is \\(\\frac{1}{12}\\).

More generally, for a weight \\(x\\) between 60 and 100, the height of the line is

\\[\\frac{100 - x}{100 - 60} h = \\frac{100 - x}{1200}.\\]

We thus want to solve

\\[\\mbox{Area } = \\frac{1}{2} (100 - x) \\frac{100 - x}{1200} = \\frac{(100 - x)^2}{2400} = 0.1.\\]

Rearranging gives

\\[100 - x = \\sqrt{240},\\]

so \\(x = 100 - \\sqrt{240} = 84.5\\) kg is the weight needed to be in the top 10% of weights.
