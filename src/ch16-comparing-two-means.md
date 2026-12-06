# Comparing Two Means

For the caffeinated cola study in Chapter 2 we can think of the two groups of subjects as coming from two different populations. As people they came from the same population but in terms of their pulse rate response one group came from a population where they drank caffeinated cola while the other group came from a population where they drank decaffeinated cola. We now want to determine whether those populations are different based on our samples.

## Standard Error

Suppose we take two independent samples from two populations. Suppose the first sample was of size \\(n\_1\\) and came from a population with mean \\(\\mu\_1\\) and standard deviation \\(\\sigma\_1\\), and that the second sample was of size \\(n\_2\\) and came from a population with mean \\(\\mu\_2\\) and standard deviation \\(\\sigma\_2\\). We estimate \\(\\mu\_1\\) with \\(\\overline{x}\_1\\), \\(\\mu\_2\\) with \\(\\overline{x}\_2\\), \\(\\sigma\_1\\) with \\(s\_1\\), and \\(\\sigma\_2\\) with \\(s\_2\\).

We would like to compare \\(\\mu\_1\\) and \\(\\mu\_2\\) to see if there is a difference in the mean responses for two treatments or between two groups. We can make this comparison by looking at \\(\\mu\_1 - \\mu\_2\\) and seeing how far away it is from 0. Of course, we don’t know what \\(\\mu\_1 - \\mu\_2\\) is but we can estimate it with the statistic \\(\\overline{x}\_1 - \\overline{x}\_2\\). This is the difference between two sample means but it is useful to think of it as one value, an outcome of the random variable \\(\\overline{X}\_1 - \\overline{X}\_2\\), the process of taking two random samples and returning the difference between their means.

To work out a confidence interval for \\(\\mu\_1 - \\mu\_2\\) we need to know the sampling distribution of \\(\\overline{X}\_1 - \\overline{X}\_2\\). Now

\\[\\mean{\\overline{X}\_1 – \\overline{X}\_2} = \\mean{\\overline{X}\_1} – \\mean{\\overline{X}\_2} = \\mu\_1 – \\mu\_2,\\]

as we would like, and

\\[\\var{\\overline{X}\_1 – \\overline{X}\_2} = \\var{\\overline{X}\_1} + \\var{\\overline{X}\_2} = \\frac{\\sigma\_1^2}{n\_1} + \\frac{\\sigma\_2^2}{n\_2},\\]

since we are assuming the samples are independent. This gives the standard deviation

\\[\\sd{\\overline{X}\_1 – \\overline{X}\_2} = \\sqrt{\\frac{\\sigma\_1^2}{n\_1} + \\frac{\\sigma\_2^2}{n\_2}}.\\]

As usual, we don’t know \\(\\sigma\_1\\) or \\(\\sigma\_2\\), but we can estimate them with the sample standard deviations. This gives the standard error

\\[\\se{\\overline{x}\_1 – \\overline{x}\_2} = \\sqrt{\\frac{s\_1^2}{n\_1} + \\frac{s\_2^2}{n\_2}}.\\]

The \\(t\\) distribution was introduced to cope with the extra variability from one sample standard deviation. Here we now have two and so unfortunately we cannot use the \\(t\\) distribution directly with this standard error. However, we can use the \\(t\\) distribution to give a conservative approximation to the real distribution by taking

\\[\\mbox{df } = \\min(n\_1 – 1, n\_2 -1),\\]

the smaller of the two degrees of freedom. By “conservative” we mean that a 95% confidence will probably be a bit wider than it has to be and hypothesis tests will give less significant \\(P\\)-values.

## Confidence Intervals {#s-two-ci}

We can use the above discussion to give a general formula for a confidence interval for the difference between two population means,

\\[(\\overline{x}\_1 – \\overline{x}\_2) \\pm t\_{\\small{\\mbox{df}}}^{\*} \\sqrt{\\frac{s\_1^2}{n\_1} + \\frac{s\_2^2}{n\_2}},\\]

where \\(\\mbox{df } = \\min(n\_1 - 1, n\_2 -1)\\).

> **Example: Lighting and Plant Growth**
>
> The table below gives summary statistics for the seedling growth data in [the Chapter 4 example](ch04-quantiles.md).
>
> **Summary statistics for plant growth (mm) by lighting**
>
> | Lighting | \\(n\\) | \\(\\overline{x}\\) | \\(s\\) |
> |----------|------------|------------|------------|
> | High     | 15         | 79.9       | 7.039      |
> | Normal   | 15         | 41.0       | 6.024      |
>
> To have a break from 95% intervals, suppose we want a 90% confidence interval for the mean increase in plant growth resulting from the continuous fluorescent lighting. This estimated mean difference could be important in deciding whether the cost of the lighting is justified in terms of the benefit.
>
> For 90% confidence we require the two tail probabilities to each be 5% so we look at the 0.05 column in [Student’s T distribution](ch14-confidence-intervals.md#t-t). The smaller degrees of freedom here are 14 giving \\(t\_{14}^{\*}\\) = 1.761. The interval is thus
>
> \\[(79.9 – 41.0) \\pm 1.761 \\sqrt{\\frac{7.039^2}{15} + \\frac{6.024^2}{15}} = 38.9 \\pm 4.21 \\mbox{ mm}.\\]
>
> So we are 90% sure that the continuous lighting results in between 34.7 mm and 43.1 mm extra growth on average.

### The Welch Approximation {#s-welch}

The conservative degrees of freedom we have used is easy to calculate by hand but is almost always too conservative. We are underselling our confidence intervals. The above 90% confidence interval is probably close to a 93% confidence interval in reality. Computer packages use a more complicated calculation for the appropriate degrees of freedom to use. Remember the aim of this is to approximate the real distribution that arises from using two sample standard deviations by a \\(t\\) distribution. The better degrees of freedom gives the **Welch approximation** (Welch, 1936) and is calculated by

\\[\\mbox{df } = \\frac{\\left(\\frac{s\_1^2}{n\_1} + \\frac{s\_2^2}{n\_2}\\right)^2}{\\frac{1}{n\_1-1}\\left(\\frac{s\_1^2}{n\_1}\\right)^2 + \\frac{1}{n\_2-1} \\left(\\frac{s\_2^2}{n\_2}\\right)^2}.\\]

For example, with the above comparison of plant growth, the Welch degrees of freedom would be 27.35 instead of 14. This is still conservative but far less so. The margin of error becomes 4.07 mm instead of 4.21 mm, suggesting we know the difference a bit more precisely than we said before.

The best degrees of freedom we could hope to use would be to combine the two degrees of freedom from \\(s\_1\\) and \\(s\_2\\), in this case (15-1) + (15-1) = 28. It is justifiable to do this in some cases, as we will see [later in this chapter](#s-t-psd). However, when it is justifiable to do so the Welch approximation would give this as well. In practice you can let the software package take care of this issue.

> **Example: Treatment of Worms in Native Rats**
>
> A study carried out by Renee Sternberg and Hamish McCallum at the University of Queensland involved trapping and releasing a number of native rats near Mount Glorious. Two species of rat were involved: *Rattus fuscipes* and *Melomys cernvinipes*. Before releasing, half of the rats were given a treatment in an attempt to reduce their worm burden while the others were given distilled water instead, as a control group.
>
> The two tables below show the worm count data obtained at the end of this experiment. The following figure shows a dot plot comparing the number of worms found in the small intestine of each rat at the end of the study.<a id="dt-worms"></a>
>
> **Worm count data - Water Group**
>
> | Species | Sex | Liver/Heart/Lungs | Stomach | Small Intestine | Caecum | Large Intestine |
> |----|----|----|----|----|----|----|
> | Melomys | Male | 0 | 0 | 84 | 0 | 0 |
> | Melomys | Female | 0 | 0 | 8 | 4 | 4 |
> | Melomys | Female | 0 | 0 | 50 | 7 | 0 |
> | Melomys | Female | 0 | 0 | 20 | 1 | 0 |
> | Melomys | Male | 0 | 0 | 0 | 0 | 1 |
> | Rattus | Female | 0 | 7 | 71 | 0 | 1 |
> | Rattus | Female | 7 | 22 | 217 | 0 | 0 |
> | Rattus | Female | 2 | 16 | 145 | 2 | 0 |
> | Rattus | Male | 0 | 12 | 71 | 19 | 5 |
> | Rattus | Male | 0 | 2 | 30 | 7 | 4 |
> | Rattus | Male | 23 | 9 | 234 | 9 | 2 |
> | Rattus | Male | 10 | 9 | 246 | 16 | 2 |
> | Rattus | Male | 4 | 6 | 470 | 60 | 4 |
>
> **Worm count data - Treatment Group**
>
> | Species | Sex | Liver/Heart/Lungs | Stomach | Small Intestine | Caecum | Large Intestine |
> |----|----|----|----|----|----|----|
> | Melomys | Female | 0 | 0 | 28 | 1 | 0 |
> | Melomys | Male | 0 | 0 | 10 | 0 | 0 |
> | Melomys | Male | 0 | 0 | 3 | 0 | 0 |
> | Melomys | Male | 0 | 0 | 2 | 0 | 0 |
> | Melomys | Male | 0 | 0 | 4 | 0 | 0 |
> | Rattus | Female | 0 | 2 | 9 | 0 | 0 |
> | Rattus | Female | 0 | 1 | 5 | 0 | 0 |
> | Rattus | Female | 0 | 3 | 1 | 0 | 0 |
> | Rattus | Female | 0 | 11 | 8 | 28 | 0 |
> | Rattus | Female | 23 | 6 | 0 | 3 | 0 |
> | Rattus | Male | 0 | 9 | 0 | 9 | 0 |
> | Rattus | Male | 0 | 6 | 10 | 0 | 0 |
> | Rattus | Male | 0 | 2 | 1 | 2 | 0 |
>
> ![Worm count in small intestine by treatment group](img/small-rats.svg)
>
> <span class="caption">Worm count in small intestine by treatment group</span>
>
> The distributions of worm counts are highly skewed and so they need to be transformed if \\(t\\) methods are to be applied, as was done in [Chapter 14](ch14-confidence-intervals.md#s-transformations). Taking logarithms would be a first step, but this data contains many zero counts, where no worms were found, and \\(\\log(0)\\) is undefined. This can be overcome by adding 1 to all observations before taking logarithms, and the results of this transformation, using logarithms to the base 10, are shown in the figure below.
>
> ![Worm count in small intestine transformed using](img/small-rats-log.svg)
>
> <span class="caption">Worm count in small intestine transformed using \\(\\log(x+1)\\)</span>
>
> The transformed data is much more symmetric, though there is now a slightly unusual value in the Water group. We can proceed to calculate a 95% confidence interval for the difference between the groups using the summary data in the following table.
>
> **Summary statistics for transformed worm count data**
>
> | Group     | \\(n\\) | \\(\\overline{x}\\) | \\(s\\) |
> |-----------|------------|------------|------------|
> | Water     | 13         | 1.774      | 0.7167     |
> | Treatment | 13         | 0.666      | 0.4394     |
>
> The Welch approximation suggests using 19 degrees of freedom. This reflects some difference between the sample standard deviations, but is much higher than the 12 degrees of freedom suggested at the start of the [section on confidence intervals](#s-two-ci).
>
> The 95% confidence interval for the effect of the treatment over the placebo is
>
> \\[(0.666 – 1.774) \\pm 2.093 \\sqrt{\\frac{0.4394^2}{13} + \\frac{0.7167^2}{13}} = -1.108 \\pm 0.488,\\]
>
> giving a range of -1.596 to -0.620. As in the [section on confidence intervals](#s-two-ci), we then need to undo our transformation to get an interval we can interpret. We have found an interval for
>
> \\[\\log(\\mbox{Treatment}) – \\log(\\mbox{Water}) = \\log\\left(\\frac{\\mbox{Treatment}}{\\mbox{Water}}\\right),\\]
>
> so a 95% confidence interval for the ratio of worms in the treatment group to the control group is
>
> \\[\\left(10^{-1.596}, 10^{-0.620}\\right) = (0.025, 0.240).\\]
>
> Thus we are 95% sure that native rats undergoing the treatment will have between only 2.5% and 24% of the worms in their small intestines that a rat would otherwise have.

## Hypothesis Tests {#s-two-means-test}

Suppose we want to test the hypothesis \\(H\_0: \\mu\_1 = \\mu\_2\\). In this case, when calculating the \\(P\\)-value we would expect \\(\\mu\_1 - \\mu\_2\\) = 0. Combining this with the standard error formula gives the \\(t\\) statistic

\\[t\_{\\small{\\mbox{df}}} = \\frac{(\\overline{x}\_1 – \\overline{x}\_2) – 0}{\\sqrt{\\frac{s\_1^2}{n\_1} + \\frac{s\_2^2}{n\_2}}},\\]

where \\(\\mbox{df } = \\min(n\_1 - 1, n\_2 -1)\\) or the value from the Welch approximation. The expected value for the difference is 0 and we have left it there to emphasise that this is just the usual process of standardising.

> **Example: Caffeine and Cola**
>
> We can now use a \\(t\\) test to answer Alice’s question from Chapter 2 and see whether the caffeinated cola gives an increase in pulse rate that is significantly higher than the decaffeinated cola.
>
> We would like to see if there is a difference between the mean increase in pulse rate with caffeine, \\(\\mu\_Y\\), and the mean increase without caffeine, \\(\\mu\_N\\). We will test \\(H\_0: \\mu\_Y = \\mu\_N\\) against the one-sided alternative \\(H\_1: \\mu\_Y \\gt \\mu\_N\\). It is one-sided because Alice was trying to show that the presence of caffeine would give a higher mean increase.
>
> The figure below shows a side-by-side dot plot of the pulse rate increases for the 20 subjects in [the Chapter 2 example](ch02-designing-studies.md#dt-cola-changes), while the following table gives the summary statistics we need to calculate the \\(t\\) statistic.
>
> ![Increase in pulse rate after cola](img/cola-caffeine.svg)
>
> <span class="caption">Increase in pulse rate after cola</span>
>
> **Summary statistics for pulse rate increases (bpm)**
>
> | Caffeine | \\(n\\) | \\(\\overline{x}\\) | \\(s\\) |
> |----------|------------|------------|------------|
> | Yes      | 10         | 15.80      | 8.324      |
> | No       | 10         | 5.10       | 5.587      |
>
> From these summaries find
>
> \\[t\_9 = \\frac{(15.80 – 5.10) – 0}{\\sqrt{\\frac{8.324^2}{10} + \\frac{5.587^2}{10}}} = \\frac{10.7}{3.17} = 3.38,\\]
>
> where 9 degrees of freedom comes from the conservative approximation. Since we are expecting to find \\(\\mu\_Y \\gt \\mu\_N\\) the \\(P\\)-value is \\(\\pr{T\_9 \\ge 3.38}\\). From [Student’s T distribution](ch14-confidence-intervals.md#t-t) we find this \\(P\\)-value is between 0.005 and 0.001, very strong evidence to suggest that the mean increase is higher for the caffeinated cola than it is for the decaffeinated cola.

### The Alice Distribution

Note that this is the same level of evidence we found using the randomisation test in [Chapter 2](ch02-designing-studies.md#s-evidence). There we wanted to know how likely it was that we could obtain 10.7 through the random allocation of subjects to the two groups and we gave a fairly informal argument regarding this probability and the associated evidence it suggested.

We can now be more specific about this process using the language of random variables. Let \\(A\\) be the difference between group means when the 20 values in the table below are randomly split into two groups of equal size. This is an example of what is variously known as a **randomisation** distribution (Ernst, 2004), a **re-randomisation** distribution (Pfannkuch et al., 2011) or a **scrambling** distribution (Finzer, 2006).

**Changes in pulse rate**

|     |     |     |     |     |     |     |     |     |     |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| -2  | -9  | 4   | 4   | 5   | 5   | 6   | 6   | 7   | 7   |
| 10  | 12  | 15  | 16  | 16  | 17  | 20  | 21  | 22  | 27  |

Here we will give our distribution a name and say that the random variable \\(A\\) has the **Alice distribution**. This is a very special distribution, intimately tied to the 20 values. However we could still make an exact statistical table of this distribution by calculating all 184756 possible mean differences and using these to give cumulative probabilities, as shown in the table below.

**Alice distribution**

<table>
<thead>
<tr>
<th> </th>
<th colspan="10">First decimal place of \(a\)</th>
</tr>
</thead>
<tbody>
<tr>
<td>\(a\)</td>
<td>0</td>
<td>1</td>
<td>2</td>
<td>3</td>
<td>4</td>
<td>5</td>
<td>6</td>
<td>7</td>
<td>8</td>
<td>9</td>
</tr>
<tr>
<td>0</td>
<td>0.500</td>
<td>0.500</td>
<td>0.481</td>
<td>0.461</td>
<td>0.461</td>
<td>0.461</td>
<td>0.442</td>
<td>0.423</td>
<td>0.423</td>
<td>0.423</td>
</tr>
<tr>
<td>1</td>
<td>0.404</td>
<td>0.404</td>
<td>0.385</td>
<td>0.385</td>
<td>0.366</td>
<td>0.366</td>
<td>0.348</td>
<td>0.330</td>
<td>0.330</td>
<td>0.330</td>
</tr>
<tr>
<td>2</td>
<td>0.312</td>
<td>0.312</td>
<td>0.295</td>
<td>0.295</td>
<td>0.278</td>
<td>0.278</td>
<td>0.262</td>
<td>0.262</td>
<td>0.246</td>
<td>0.246</td>
</tr>
<tr>
<td>3</td>
<td>0.231</td>
<td>0.231</td>
<td>0.216</td>
<td>0.216</td>
<td>0.202</td>
<td>0.202</td>
<td>0.188</td>
<td>0.188</td>
<td>0.174</td>
<td>0.174</td>
</tr>
<tr>
<td>4</td>
<td>0.161</td>
<td>0.161</td>
<td>0.149</td>
<td>0.149</td>
<td>0.138</td>
<td>0.138</td>
<td>0.127</td>
<td>0.127</td>
<td>0.116</td>
<td>0.116</td>
</tr>
<tr>
<td>5</td>
<td>0.106</td>
<td>0.106</td>
<td>0.097</td>
<td>0.097</td>
<td>0.089</td>
<td>0.089</td>
<td>0.081</td>
<td>0.081</td>
<td>0.073</td>
<td>0.073</td>
</tr>
<tr>
<td>6</td>
<td>0.066</td>
<td>0.066</td>
<td>0.059</td>
<td>0.059</td>
<td>0.053</td>
<td>0.053</td>
<td>0.047</td>
<td>0.047</td>
<td>0.042</td>
<td>0.042</td>
</tr>
<tr>
<td>7</td>
<td>0.037</td>
<td>0.037</td>
<td>0.033</td>
<td>0.033</td>
<td>0.029</td>
<td>0.029</td>
<td>0.026</td>
<td>0.026</td>
<td>0.022</td>
<td>0.022</td>
</tr>
<tr>
<td>8</td>
<td>0.019</td>
<td>0.019</td>
<td>0.017</td>
<td>0.017</td>
<td>0.014</td>
<td>0.014</td>
<td>0.012</td>
<td>0.012</td>
<td>0.011</td>
<td>0.011</td>
</tr>
<tr>
<td>9</td>
<td>0.009</td>
<td>0.009</td>
<td>0.008</td>
<td>0.008</td>
<td>0.006</td>
<td>0.006</td>
<td>0.005</td>
<td>0.005</td>
<td>0.004</td>
<td>0.004</td>
</tr>
<tr>
<td>10</td>
<td>0.004</td>
<td>0.004</td>
<td>0.003</td>
<td>0.003</td>
<td>0.002</td>
<td>0.002</td>
<td>0.002</td>
<td>0.002</td>
<td>0.002</td>
<td>0.002</td>
</tr>
<tr>
<td>11</td>
<td>0.001</td>
<td>0.001</td>
<td>0.001</td>
<td>0.001</td>
<td>0.001</td>
<td>0.001</td>
<td>0.001</td>
<td>0.001</td>
<td>0.000</td>
<td>0.000</td>
</tr>
</tbody>
</table>

This table gives \\(P(A \\ge a\\) where the random variable \\(A\\) has the Alice distribution. Only values for \\(a \\ge 0\\) are given since the distribution is symmetric about 0.

The \\(P\\)-value for our test is then

\\[\\pr{A \\ge 10.7} = 0.002,\\]

from the table.

However this table is of very limited value. It could only be used by a future researcher who happened to obtain the same set of 20 values in their experiment! This explains the historical utility of the \\(t\\) tests. By using the standard error to transform our difference of 10.7 bpm to a standardised \\(t\\) statistic of 3.38 we can then obtain the \\(P\\)-value from a single set of \\(t\\) distribution tables, rather than having to determine the distribution of the original statistic. In this way the \\(t\\) distribution is a short cut in transforming our data into a \\(P\\)-value:

\\[\\mbox{Data} \\;\\; \\longrightarrow \\;\\; \\overline{X}\_1 – \\overline{X}\_2 \\;\\; \\longrightarrow \\;\\; T \\;\\; \\longrightarrow \\;\\; P\\]

The price we pay for this utility is the need to make the assumptions required by the \\(t\\) test for this short cut to be sufficiently accurate.

## Pooling Standard Deviations {#s-t-psd}

We have seen that the test statistic

\\[t = \\frac{(\\overline{x}\_1 – \\overline{x}\_2) – 0}{\\sqrt{\\frac{s\_1^2}{n\_1} + \\frac{s\_2^2}{n\_2}}}\\]

does not have an exact \\(t\\) distribution. This is essentially because there are now two sources of variability in the standard error, since we don’t know \\(\\sigma\_1\\) or \\(\\sigma\_2\\), and the \\(t\\) distribution was only intended to capture the extra variability from one. However if we were happy to assume that the two populations have the **same standard deviations**, that \\(\\sigma\_1\\) = \\(\\sigma\_2\\), then the denominator would only involve a single estimate of variability. We could then use the \\(t\\) distribution without having to approximate it using a conservative estimate of degrees of freedom.

To estimate the common standard deviation we **pool** together the squared deviations and the degrees of freedom from the two samples. This gives the **pooled variance**

\\[s\_p^2 = \\frac{\\sum (x\_{1j} – \\overline{x}\_1)^2 + \\sum (x\_{2j} – \\overline{x}\_2)^2}{(n\_1 – 1) + (n\_2 – 1)}\\]

and the pooled standard deviation \\(s\_p\\). Another way of writing this formula comes from the definition of the sample standard deviation

\\[s = \\sqrt{\\frac{\\sum (x\_{j} – \\overline{x})^2}{n – 1}}.\\]

This can be rearranged to give

\\[\\sum (x\_{j} – \\overline{x})^2 = (n – 1)s^2\\]

so that

\\[s\_p^2 = \\frac{(n\_1 – 1)s\_1^2 + (n\_2 – 1)s\_2^2}{(n\_1 – 1) + (n\_2 – 1)}.\\]

This shows \\(s\_p^2\\) is a weighted average of the two sample variances. It is also handy if you only have a calculator since you can usually get each \\(s\\) but not \\(\\sum (x\_{j} - \\overline{x})^2\\). A software package, of course, calculates this for you.

The degrees of freedom we can now use are \\(n\_1 + n\_2 - 2\\), higher than the very conservative \\(\\min(n\_1 - 1, n\_2-1)\\) and at least as high as the Welch approximation. A \\(t\\) distribution with higher degrees of freedom is less variable and so confidence intervals we calculate will be narrower and hypothesis tests will be more significant. This is great but the difficulty is in deciding whether the population standard deviations are equal or not. This is really another hypothesis test question, but unfortunately the methods available for handling this test are not very reliable. It is better to compare the sample distributions graphically instead and see whether the assumption is plausible.

As usual the \\(t\\) test will use the pooled standard deviation, rather than the pooled variance. However in [Chapter 19](ch19-analysis-of-variance.md#s-avmore) we will extend the idea of pooling to more than two samples. There we will focus on variance instead.

> **Example: Height and Sex**
>
> The following figure shows a side-by-side box plot of height by sex for the sample of 60 Islanders in [the survey data](ch01-variability.md#dt-survey). The spread of the two distributions seems similar from this plot and so it might be reasonable to assume that the populations have the same standard deviations.
>
> ![Box plot of height by sex](img/heightsexbox2.svg)
>
> <span class="caption">Box plot of height by sex</span>
>
> From the summary statistics in the following table we can calculate the pooled variance
>
> \\[s\_p^2 = \\frac{(34 – 1) 6.367^2 + (26- 1) 5.900^2}{(34 + 26 – 2)} = \\frac{2208}{58} = 38.07,\\]
>
> giving pooled standard deviation \\(s\_p = 6.17\\) cm. This will always be between the two sample standard deviations.
>
> **Summary statistics for height by sex**
>
> | Sex    | \\(n\\) | \\(\\overline{x}\\) | \\(s\\) |
> |--------|------------|------------|------------|
> | Male   | 34         | 177.06     | 6.367      |
> | Female | 26         | 167.42     | 5.900      |
>
> The \\(t\\) statistic for testing whether there is a difference between male and female heights is then
>
> \\[t\_{58} = \\frac{(177.06 – 167.42) – 0}{6.17\\sqrt{\\frac{1}{34} + \\frac{1}{26}}} = 6.00,\\]
>
> giving very strong evidence of a difference. This is not a very exciting result since it is well known that males are on average taller than females. Of more interest in this setting would be a confidence interval for how much taller males are. A 95% interval would be
>
> \\[9.64 \\pm 2.002 \\left(6.17 \\sqrt{\\frac{1}{34} + \\frac{1}{26}}\\right) = 9.64 \\pm 3.22,\\]
>
> so we are 95% confident that the mean height for males is between about 6.42 cm and 12.86 cm higher than for females. (Here 2.002 came from the \\(t(58)\\) distribution.)

### Power

The figure below shows the power of a two-sided two-sample \\(t\\) test for varying signal-to-noise ratio.

![Power of two-sample tests for signal-to-noise ratio](img/power2-n.svg)

<span class="caption">Power of two-sample tests for signal-to-noise ratio</span>

Here this is the ratio of the difference you want to detect between the groups to the pooled standard deviation. The sample sizes shown are within each group: “\\(n\\) = 40” indicates that you would need a sample of size 80 for comparing two groups.

The figure below gives a more useful plot for practice, showing the sample size required in each group to obtain 80% power in detecting the desired signal-to-noise ratio.

![Sample size required for 80% power for signal-to-noise ratio](img/power2-80.svg)

<span class="caption">Sample size required for 80% power for signal-to-noise ratio</span>

## Choosing Sample Sizes {#s-css2}

As in [Chapter 14](ch14-confidence-intervals.md#s-size1), we can find the sample sizes \\(n\_1\\) and \\(n\_2\\) that give a desired margin of error, \\(m\\), by rearranging the equation involving the standard deviation of the difference. Again we need some estimates of \\(\\sigma\_1\\) and \\(\\sigma\_2\\) to proceed. There is also the subtlety that the value of \\(t^\*\\) depends on \\(n\_1\\) and \\(n\_2\\), and in quite a complicated way when using the Welch method. However, this can all be managed by trial and error.

However, there is a more interesting question in this setting. Consider Alice’s experiment on the effects of caffeine on pulse rate. She had 20 friends available and chose to put 10 in each of her groups, giving equal sample sizes. This seems the intuitive thing to do, but is it the best use of the 20 subjects available?

The general formula for the margin of error when comparing the two groups is

\\[m = t^\* \\sqrt{\\frac{\\sigma\_1^2}{n\_1} + \\frac{\\sigma\_2^2}{n\_2}}.\\]

Based on the sample, discussed in the [section on confidence intervals](#s-two-ci), it seems plausible that the population standard deviations are the same, \\(\\sigma\_1 = \\sigma\_2 = \\sigma\\). Assuming that \\(n = n\_1 + n\_2\\) is fixed we can write

\\[m = t^\* \\sigma \\sqrt{\\frac{1}{n\_1} + \\frac{1}{n – n\_1}}.\\]

For a fixed confidence level, we have no control in this formula over \\(t^\*\\), \\(\\sigma\\), or \\(n\\). The only choice we have is in the value of \\(n\_1\\). Our aim should be to choose \\(n\_1\\), and hence \\(n\_2 = n - n\_1\\), so that we make \\(m\\) as small as possible, giving the best precision in our estimate of the difference in the mean growth levels.

![Effect of choice of on margin of error multiplier](img/twosample.svg)

<span class="caption">Effect of choice of \\(n\_1\\) on margin of error multiplier</span>

The figure above shows a plot of

\\[\\sqrt{\\frac{1}{n\_1} + \\frac{1}{20 – n\_1}},\\]

for choices of \\(n\_1\\) between 1 and 19. It should be clear that \\(n\_1 = 10\\) gives the lowest value, so that \\(n\_1 = n\_2 = 10\\) is the best choice for splitting the friends between the groups. Thus Alice was right in using equal sample sizes in her experiment. Note however that small differences in the sample sizes would not have had much effect on \\(m\\).

In general, when \\(\\sigma\_1 \\ne \\sigma\_2\\), it can be shown that the minimum margin of error comes from choosing \\(n\_1\\) and \\(n\_2\\) so that

\\[\\frac{n\_1}{n\_2} = \\frac{\\sigma\_1}{\\sigma\_2}.\\]

So when \\(\\sigma\_1 = \\sigma\_2\\), as above, we should choose \\(n\_1 = n\_2\\). If, for example, we suspect that \\(\\sigma\_1\\) was three times \\(\\sigma\_2\\) then we would choose \\(n\_1\\) to be three times \\(n\_2\\). If \\(n = 20\\) this would give \\(n\_1 = 15\\) and \\(n\_2 = 5\\).

However, even if the original data shows unequal standard deviations we will often use transformations to **stabilise** the variability, as illustrated in [Chapter 19](ch19-analysis-of-variance.md#s-anovat). The above arguments refer to the values you do the calculations with, and so equal sample sizes will still be appropriate if you transform your data in this way to have similar standard deviations.

> [!IMPORTANT]
>
> **Summary**
>
> - The sampling distribution of \\(\\overline{X}\_1 - \\overline{X}\_2\\) gives a basis for calculating confidence intervals and carrying out hypothesis tests for a comparison of two population means.
> - When population standard deviations are different the Welch degrees of freedom give a conservative approximation to this sampling distribution.
> - For common population standard deviations a pooled standard deviation allows the use of a \\(t\\) distribution with maximum degrees of freedom.
> - Confidence intervals calculated for a difference in logarithms give a range for a ratio in the original units.
> - For common population standard deviations it is optimal to split subjects evenly between the two treatment groups.

## Exercises

### Exercise 1 {#exercise-1}

Forty plastic cups were each filled with 20 mm of water stained with a blue food colouring. A celery stalk with leaves was placed in each cup with a toothpick through the centre for stabilisation. For twenty of the stalks the leaves were coated with petroleum jelly. All cups were placed in behind a glass shield in the sun and left for 5 hours. Each celery stalk was then cut from the bottom up and the distance to where the blue stain could no longer be seen in the vascular tissue was recorded. The results are given in the table below.

**Dye uptake (mm) with or without coated leaves**

|          |     |     |     |     |     |     |     |     |     |     |
|----------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Uncoated | 155 | 144 | 151 | 139 | 146 | 131 | 143 | 156 | 117 | 125 |
|          | 134 | 142 | 157 | 146 | 153 | 140 | 156 | 138 | 147 | 156 |
| Coated   | 92  | 110 | 119 | 104 | 93  | 86  | 96  | 107 | 114 | 96  |
|          | 118 | 111 | 95  | 106 | 115 | 108 | 119 | 89  | 92  | 101 |

<a id="dt-vaseline"></a>

Based on this data, calculate a 95% confidence interval for the difference in dye uptake between plants with leaves coated with vaseline and those without.

[Solution →](solutions-16.md#exercise-1)

### Exercise 2 {#exercise-2}

Alcoholic beverages are known to slow reaction times but can this effect be offset by adding caffeine to the drink? Two groups of 8 males were given five drinks of rum and coke over a two-hour period. One group had regular diet coke in their drinks while the other had decaffeinated diet coke. Reaction times were measured before drinking and then after the two hours they were measured again.

Reaction times came from a “ruler test” where a ruler was released at the 0 cm mark between a subject’s thumb and forefinger. The result was the distance the ruler travelled before it was caught. For each subject, the table below reports averages from three repetitions of the ruler test before drinking and three after drinking. Is there any evidence that the increase in reaction time is less for the group receiving regular diet coke?

**Average reaction times before and after alcohol (cm)**

<table>
<thead>
<tr>
<th colspan="2">Regular</th>
<th colspan="2">Decaffeinated</th>
</tr>
</thead>
<tbody>
<tr>
<td>Before</td>
<td>After</td>
<td>Before</td>
<td>After</td>
</tr>
<tr>
<td>11.83</td>
<td>18.30</td>
<td>12.02</td>
<td>19.79</td>
</tr>
<tr>
<td>11.16</td>
<td>17.80</td>
<td>11.14</td>
<td>17.40</td>
</tr>
<tr>
<td>11.94</td>
<td>19.00</td>
<td>11.10</td>
<td>17.90</td>
</tr>
<tr>
<td>12.04</td>
<td>19.01</td>
<td>11.89</td>
<td>16.60</td>
</tr>
<tr>
<td>12.14</td>
<td>19.20</td>
<td>12.09</td>
<td>17.50</td>
</tr>
<tr>
<td>12.61</td>
<td>18.70</td>
<td>11.93</td>
<td>19.00</td>
</tr>
<tr>
<td>12.07</td>
<td>18.55</td>
<td>12.16</td>
<td>18.60</td>
</tr>
<tr>
<td>12.16</td>
<td>18.20</td>
<td>12.64</td>
<td>20.00</td>
</tr>
</tbody>
</table>

[Solution →](solutions-16.md#exercise-2)

### Exercise 3 {#exercise-3}

Ingrid Ibsen, a student at Colmar University, was interested in whether reaction times differed between males and females. Using a sample of other people in the village, Ingrid had each subject press a button as quickly as possible after seeing a light flash. The results are shown in the table below. Is there any evidence of a difference in reaction times between males and females?

**Reaction times (ms) between sexes**

<table>
<tbody>
<tr>
<td rowspan="3">Female</td>
<td>293</td>
<td>214</td>
<td>297</td>
<td>275</td>
<td>285</td>
<td>279</td>
<td>245</td>
<td>290</td>
<td>244</td>
<td>257</td>
</tr>
<tr>
<td>279</td>
<td>262</td>
<td>254</td>
<td>262</td>
<td>276</td>
<td>254</td>
<td>267</td>
<td>293</td>
<td>289</td>
<td>280</td>
</tr>
<tr>
<td>262</td>
<td>274</td>
<td>238</td>
<td>275</td>
<td>269</td>
<td>283</td>
<td>289</td>
<td>288</td>
<td></td>
<td></td>
</tr>
<tr>
<td rowspan="2">Male</td>
<td>258</td>
<td>269</td>
<td>283</td>
<td>243</td>
<td>299</td>
<td>264</td>
<td>245</td>
<td>292</td>
<td>294</td>
<td>258</td>
</tr>
<tr>
<td>287</td>
<td>254</td>
<td>269</td>
<td>314</td>
<td>251</td>
<td>304</td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

[Solution →](solutions-16.md#exercise-3)

### Exercise 4 {#exercise-4}

Modafinil is a wake promoting agent that has been used in the treatment of daytime sleepiness associated with narcolepsy and shift-work. Müller et. al. (2013) conducted a double-blind study comparing the effect on creative thinking of 200 mg of modafinil (\\(n\_1 = 32\\)) or placebo (\\(n\_2 = 32\\)) in non-sleep deprived healthy volunteers. In one task the mean creativity score was 5.1 (\\(s\_1 = 3.4\\)) for the modafinil group compared to 6.5 (\\(s\_2 = 3.8\\)) for the placebo group. Does this give any evidence of an effect of modafinil on creative thinking?

[Solution →](solutions-16.md#exercise-4)

### Exercise 5<a id="ex-criminal"></a> {#exercise-5}

Robertson et al. (2013) followed a cohort of individuals from birth to age 26 years, conducting assessments at birth and then at ages 5, 7, 9, 11, 13, 15, 18, 21 and 26. At the assessments from ages 5 to 15 they asked parents the average amount of time these individuals spent watching television each weekday. For the 523 boys in the study the mean value was 2.42 hours with standard deviation 0.86 hours. For the 495 girls in the study the corresponding mean was 2.24 hours with standard deviation 0.88 hours. Does this give any evidence of a difference between boys and girls in the time spent watching television?

[Solution →](solutions-16.md#exercise-5)

### Exercise 6 {#exercise-6}

Carry out a two-sample \\(t\\) test for the sleep deprivation and internal clock study in Exercise 4. Compare your results with the exact \\(P\\)-value from the randomisation test.

[Solution →](solutions-16.md#exercise-6)

### Exercise 7 {#exercise-7}

Inspired by the work of Nascimbene et al. (2012), William Favreau conducted a study to compare the plant biodiversity between 11 conventional vineyards and 9 organic vineyards around Talu. Along with the area and the number of years it had been organic, William counted the number of annuals and perennials present in each vineyard. His results are shown in the table below.

**Plant biodiversity in vineyards**

<table>
<thead>
<tr>
<th>Management</th>
<th>Area (ha)</th>
<th>Years Organic</th>
<th>Annuals</th>
<th>Perennials</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="9">Organic</td>
<td>29</td>
<td>21</td>
<td>10</td>
<td>18</td>
</tr>
<tr>
<td>33</td>
<td>21</td>
<td>13</td>
<td>20</td>
</tr>
<tr>
<td>37</td>
<td>7</td>
<td>12</td>
<td>16</td>
</tr>
<tr>
<td>15</td>
<td>8</td>
<td>12</td>
<td>14</td>
</tr>
<tr>
<td>22</td>
<td>25</td>
<td>12</td>
<td>30</td>
</tr>
<tr>
<td>24</td>
<td>5</td>
<td>14</td>
<td>17</td>
</tr>
<tr>
<td>13</td>
<td>16</td>
<td>16</td>
<td>18</td>
</tr>
<tr>
<td>18</td>
<td>21</td>
<td>12</td>
<td>21</td>
</tr>
<tr>
<td>23</td>
<td>6</td>
<td>13</td>
<td>12</td>
</tr>
<tr>
<td rowspan="11">Conventional</td>
<td>45</td>
<td></td>
<td>10</td>
<td>17</td>
</tr>
<tr>
<td>55</td>
<td></td>
<td>15</td>
<td>13</td>
</tr>
<tr>
<td>35</td>
<td></td>
<td>7</td>
<td>17</td>
</tr>
<tr>
<td>33</td>
<td></td>
<td>12</td>
<td>13</td>
</tr>
<tr>
<td>26</td>
<td></td>
<td>13</td>
<td>13</td>
</tr>
<tr>
<td>52</td>
<td></td>
<td>17</td>
<td>12</td>
</tr>
<tr>
<td>32</td>
<td></td>
<td>13</td>
<td>11</td>
</tr>
<tr>
<td>28</td>
<td></td>
<td>15</td>
<td>13</td>
</tr>
<tr>
<td>51</td>
<td></td>
<td>12</td>
<td>14</td>
</tr>
<tr>
<td>58</td>
<td></td>
<td>16</td>
<td>14</td>
</tr>
<tr>
<td>63</td>
<td></td>
<td>14</td>
<td>12</td>
</tr>
</tbody>
</table>

<a id="dt-organic"></a>

The mean total number of plant species for the organic vineyards was 31.1 with standard deviation 5.21. For the conventional vineyards the mean was 26.6 with standard deviation 1.96. Does this give evidence that the organic management practices have resulted in higher plant biodiversity?

[Solution →](solutions-16.md#exercise-7)
