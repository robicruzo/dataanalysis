# Decisions

A confidence interval essentially gives a range of plausible values for a population parameter, based on the sample data, at some level of probability. A **hypothesis test** uses the same underlying ideas but instead looks to see if a particular value is plausible, based on the sample data.

## Means {#s-one-mean}

Consider Alice’s 10 subjects in [a Chapter 2 table](ch02-designing-studies.md#dt-cola-intro) who drank the decaffeinated cola. Based on this sample, is there any evidence that the cola without caffeine increases pulse rate?

The population parameter here is \\(\\mu\\), the mean increase in pulse rate experienced by people in the population these subjects were taken from 30 minutes after drinking 250 mL of the decaffeinated cola. The null hypothesis is that there is no increase, so we’d write \\(H\_0: \\mu = 0\\). We’re interested in seeing if there is actually an increase, so we have a one-sided alternative, \\(H\_1: \\mu \\gt 0\\).

The 10 observations have mean \\(\\overline{x}\\) = 5.10 bpm with standard deviation \\(s = 5.587\\) bpm. The \\(P\\)-value for this test is the probability of getting a mean increase of \\(\\overline{x}\\) = 5.10 bpm if the real population mean was \\(\\mu = 0\\). We calculate this by finding out how many standard errors 5.10 is above the expected value of 0. The standard error of the sample mean is

\\[\\se{\\overline{x}} = \\frac{5.587}{\\sqrt{10}} = 1.767 \\mbox{ bpm},\\]

with \\(10 - 1 = 9\\) degrees of freedom.

The \\(P\\)-value is thus

\\[\\pr{\\overline{X} \\ge 5.10} = \\prbig{T\_9 \\ge \\frac{5.10 – 0}{5.587/\\sqrt{10}}} = \\pr{T\_9 \\ge 2.89}.\\]

Using [Student’s T distribution table](ch14-confidence-intervals.md#t-t) we see that this probability is between 0.01 and 0.005, while with software we can calculate that

\\[\\pr{T\_9 \\ge 2.89} = 0.009,\\]

but either way we can conclude that there is strong evidence of an increase in pulse rate for people drinking 250 mL of decaffeinated cola.

The general method for a test of \\(H\_0: \\mu = \\mu\_0\\) uses the \\(t\\) statistic

\\[t\_{n-1} = \\frac{\\overline{x} – \\mu\_0}{s/\\sqrt{n}},\\]

the number of standard errors that \\(\\mu\_0\\) is from the estimate \\(\\overline{x}\\).

> **Example: Cavendish**
>
> [The Appendix](appendix-03-historical-data-sets.md#ds-cavendish) includes 23 measurements of the mean density of the Earth made by Cavendish after he changed the suspension wire. These have a mean of 5.4835 g/cm\\(^3\\) and a standard deviation of 0.1904 g/cm\\(^3\\). The currently accepted value of the mean density of the Earth is 5.517 g/cm\\(^3\\). Is there any evidence that Cavendish’s measurements were biased?
>
> Suppose \\(\\mu\\) is the mean of all measurements from Cavendish’s experimental apparatus. You can think of this as an infinite population since, in principle, you could repeat the experiment as many times as desired. Our null hypothesis is \\(H\_0 : \\mu = 5.517\\), that the equipment is giving the true mean density. The alternative hypothesis is **two-sided** since we are interested in any possible bias, either positive or negative. That is, \\(H\_1 : \\mu \\ne 5.517\\).
>
> We want to know how likely a sample mean of 5.4835 is if the real value was 5.517. Of course the probability of 5.4835 exactly is 0 (for continuous data). Instead we look at how likely it is to get a value as extreme or more extreme than the one observed. Any sample mean less than 5.4835 would be just as much evidence of bias, so we calculate \\(\\pr{\\overline{X} \\le 5.4835}\\). We can do this by standardising, noting that we use \\(T\\) instead of \\(Z\\) since our standard error involves a sample standard deviation:
>
> \\[\\pr{\\overline{X} \\le 5.4835} = \\prbig{T \\le \\frac{5.4835 – 5.517}{0.1904/\\sqrt{23}}} = \\pr{T \\le -0.84}.\\]
>
> Remember that we subtract the expected value \\(E(\\overline{X}) = \\mu\\) to standardise. Since we are assuming that \\(H\_0\\) is true we can substitute 5.517 for this in the formula.
>
> Thus 5.4835 is 0.84 standard errors below the true value and we can use software or the tables to find the \\(P\\)-value. However, if we had seen a value 0.84 standard errors **above** the true value then this would have been the same level of bias. For a two-sided test, we include both areas in calculating the \\(P\\)-value. Since the \\(t\\) distribution is symmetric, we can just find one side and then double it.
>
> [Student’s T distribution table](ch14-confidence-intervals.md#t-t) gives \\(\\pr{T \\le -0.84} \\simeq 0.20\\) so the two-sided \\(P\\)-value is about 0.40. This suggests that a value of 5.4835 is quite likely to happen due to sampling variability. Thus there is no evidence to suggest that Cavendish’s equipment was subject to measurement bias.

## Types of Errors {#s-terrors}

In [the previous section](#s-one-mean) we saw how to use hypothesis testing to find evidence of an effect. For example, in the caffeine experiment the 10 students who drank the caffeinated cola had a mean increase in pulse rate of \\(\\overline{x} = 15.80\\) bpm with standard deviation \\(s = 8.324\\) bpm. Testing the null hypothesis \\(H\_0: \\mu = 0\\), that there is no mean increase in pulse rate, uses the \\(t\\) statistic

\\[t\_{9} = \\frac{15.80 – 0}{8.324/\\sqrt{10}} = 6.00.\\]

With a one-sided alternative, \\(H\_1: \\mu \\gt 0\\), the \\(P\\)-value is then 0.0001, very strong evidence against the null hypothesis. Hence we conclude that there is evidence that drinking the caffeinated cola does increase pulse rate.

But what if our test result was not significant? Does this mean that \\(H\_0\\) is true and there really is no effect?

Consider a small study which tried to show that drinking lemonade increased pulse rate. Five subjects had their pulse rate measured beforehand and then 30 minutes after a 250 mL drink of lemonade. The following table shows the resulting measurements of pulse rate.

**Pulse rates (bpm) before and after lemonade**

|        |     |     |     |     |     |
|--------|-----|-----|-----|-----|-----|
| Before | 66  | 88  | 65  | 77  | 88  |
| After  | 66  | 91  | 69  | 75  | 100 |

Here the mean increase is \\(\\overline{x} = 3.40\\) bpm with standard deviation \\(s = 5.367\\) bpm. On average there has been an increase for these 5 subjects. However, with the same hypotheses as before, the \\(t\\) statistic

\\[t\_{4} = \\frac{3.40 – 0}{5.367/\\sqrt{5}} = 1.42\\]

gives a one-sided \\(P\\)-value of 0.115. Thus there is no evidence against \\(H\_0: \\mu = 0\\), so we retain our null hypothesis.

So does this mean that indeed \\(\\mu = 0\\), that on average drinking lemonade does not increase pulse rate?

Recall the role of the \\(P\\)-value in hypothesis testing. For the caffeinated cola example the \\(P\\)-value of 0.0001 means that there is a 1 in a 10000 chance that we could see a mean increase in pulse rate of 15.80 bpm from 10 subjects if in fact caffeinated cola had no effect on pulse rate. This seems pretty unlikely so we reject the assumption of no effect, concluding that there is evidence of an increase. But of course there is a 1 in a 10000 chance that we are wrong, that really there was no effect and we got the result by chance. If this was the case then we’d say we’ve made a **Type I error**. The \`Reject’ column of the table below shows these two possibilities.

**Four scenarios for significance testing**

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th> </th>
<th colspan="2">Decision</th>
</tr>
</thead>
<tbody>
<tr>
<td></td>
<td>Retain</td>
<td>Reject</td>
</tr>
<tr>
<td>\(H_0\) is true</td>
<td>Correct<br />
\((1-\alpha)\)</td>
<td>Type I Error<br />
\((\alpha)\)</td>
</tr>
<tr>
<td>\(H_0\) is false</td>
<td>Type II Error<br />
\((\beta)\)</td>
<td>Correct<br />
\((1-\beta)\)</td>
</tr>
</tbody>
</table>

The probability of making a Type I error is the probability of getting extreme data just by chance when there is really no effect present. If we reject the null hypothesis for any \\(P\\)-value below 0.05 then the upper limit on the probability of making a Type 1 error is also 0.05. This probability is usually denoted by \\(\\alpha\\), the significance level used for testing.

The other kind of error we can make is if the null hypothesis is actually false but we don’t find any evidence against it. For the lemonade example the \\(P\\)-value of 0.115 gave no significant evidence of an increase in pulse rate. However, the data for that example actually came from a population where lemonade *did* increase pulse rate, with mean \\(\\mu = 5\\) bpm and \\(\\sigma = 6\\) bpm, so our decision to retain the null hypothesis was wrong! In this case we say we’ve made a **Type II error**.

What then is the probability, \\(\\beta\\), of making a Type II error? Well, what is the probability of *not* making a Type II error, of actually rejecting \\(H\_0\\) when it’s false?

We can estimate this probability by randomly generating samples of size \\(n=5\\) from a distribution where \\(\\mu=5\\) bpm and \\(\\sigma=6\\) bpm and seeing how often we get a \\(P\\)-value less than 5%. For example, the table below shows the results from ten samples, each of size 5, taken from a \\(\\mbox{Normal}(5, 6)\\) distribution. The mean and standard error from each sample is given, along with the resulting \\(t\\) statistic and \\(P\\)-value for a test of \\(H\_0: \\mu=0\\) against \\(H\_1: \\mu \\gt 0\\).

**Tests of \\(H\_0: \\mu=0\\) from ten samples where \\(n=5, \\mu=5, \\sigma=6\\)**

<table>
<thead>
<tr>
<th colspan="5">Sample</th>
<th>\(\overline{x}\)</th>
<th>\(\mathrm{se}({\overline{x}})\)</th>
<th>\(t\)</th>
<th>\(p\)</th>
</tr>
</thead>
<tbody>
<tr>
<td>6.1</td>
<td>17.2</td>
<td>3.3</td>
<td>8.0</td>
<td>6.4</td>
<td>8.20</td>
<td>2.3738</td>
<td>3.45</td>
<td>0.013</td>
</tr>
<tr>
<td>20.6</td>
<td>0.6</td>
<td>12.1</td>
<td>-6.9</td>
<td>0.1</td>
<td>5.30</td>
<td>4.8903</td>
<td>1.08</td>
<td>0.170</td>
</tr>
<tr>
<td>6.4</td>
<td>-0.9</td>
<td>5.8</td>
<td>1.2</td>
<td>-2.6</td>
<td>1.98</td>
<td>1.7890</td>
<td>1.11</td>
<td>0.165</td>
</tr>
<tr>
<td>5.5</td>
<td>10.5</td>
<td>-5.4</td>
<td>8.6</td>
<td>-4.3</td>
<td>2.98</td>
<td>3.2993</td>
<td>0.90</td>
<td>0.209</td>
</tr>
<tr>
<td>0.5</td>
<td>15.2</td>
<td>1.4</td>
<td>10.7</td>
<td>1.7</td>
<td>5.90</td>
<td>2.9714</td>
<td>1.99</td>
<td>0.059</td>
</tr>
<tr>
<td>0.4</td>
<td>3.7</td>
<td>-2.3</td>
<td>15.2</td>
<td>3.4</td>
<td>4.08</td>
<td>2.9875</td>
<td>1.37</td>
<td>0.122</td>
</tr>
<tr>
<td>-1.2</td>
<td>0.5</td>
<td>5.4</td>
<td>3.2</td>
<td>14.7</td>
<td>4.52</td>
<td>2.7841</td>
<td>1.62</td>
<td>0.090</td>
</tr>
<tr>
<td>0.2</td>
<td>-3.0</td>
<td>-3.1</td>
<td>11.1</td>
<td>9.0</td>
<td>2.84</td>
<td>3.0210</td>
<td>0.94</td>
<td>0.200</td>
</tr>
<tr>
<td>5.6</td>
<td>9.2</td>
<td>-3.3</td>
<td>10.1</td>
<td>11.3</td>
<td>6.58</td>
<td>2.6468</td>
<td>2.49</td>
<td>0.034</td>
</tr>
<tr>
<td>9.8</td>
<td>-0.3</td>
<td>4.9</td>
<td>3.4</td>
<td>6.4</td>
<td>4.84</td>
<td>1.6663</td>
<td>2.90</td>
<td>0.022</td>
</tr>
</tbody>
</table>

In three of these ten samples the \\(P\\)-value was significant at the 5% level and for each of these we would reject the null hypothesis that there was no change in pulse rate. The null hypothesis is actually wrong here, since there is an underlying increase of \\(\\mu = 5\\) bpm, so these three decisions are correct. In the remaining seven samples the \\(P\\)-value was more than 0.05, giving no evidence against \\(H\_0\\). Those seven samples are each resulting in a Type II error.

So trying to detect a 5 bpm increase in pulse rate with a sample of size 5 does not seem very likely to be successful. Most of the time we fail to find evidence even though there is an effect. To get a more accurate estimate of the probability of success we could continue doing this simulation. The figure below shows the distribution of \\(P\\)-values from 10000 tests of \\(H\_0: \\mu=0\\) where the underlying mean increase was 5 bpm. The shaded area gives the proportion of tests that successfully found evidence of the increase, equal to 0.4649.

![Distribution of-values for tests of from 10000 samples of size where](img/lemonade-density.svg)

<span class="caption">Distribution of \\(P\\)-values for tests of \\(H\_0: \\mu=0\\) from 10000 samples of size \\(n=5\\) where \\(\\mu=5, \\sigma=6\\)</span>

We call this probability, 0.465, the **power** of the test. If we didn’t find evidence then we’d be wrong, since here \\(\\mu \\gt 0\\), so the probability of making a Type II error in this case is 1 – 0.465 = 0.535. Thus we estimate \\(\\beta = 0.535\\).

Software can be used to directly calculate power for various models. Assuming the data is coming from a Normal distribution with \\(\\mu=5\\) bpm and \\(\\sigma=6\\) bpm, the power of the (one-sided) \\(t\\) test is actually 0.460, very close to the value from our simulation, giving \\(\\beta = 0.540\\).

## Improving Power {#s-imp-power}

Having \\(\\beta = 0.540\\) is pretty depressing, since it means we have a less than even chance of detecting an effect that exists. Why waste the time and resources setting up this experiment to detect a 5 bpm increase in pulse rate when it only has a 46% chance of finding evidence? The obvious question then is how can we make our test more powerful.

There are two main limitations with the current situation. Firstly, the effect we are trying to detect (\\(\\mu = 5\\) bpm) is relatively small, particularly in comparison with the standard deviation (\\(\\sigma = 6\\) bpm). Secondly, we are trying to detect this small effect with only a small number of subjects (\\(n = 5\\)) in our study.

The following figure shows the relationship between power and the mean increase we are trying to detect. For example, the power is 46% when the effect size is 5 bpm, as before. However, if the true increase was actually 10 bpm then a study with 5 subjects would have a 92% chance of detecting the effect. So the power of the test is greater if the effect is greater.<a id="f-power-increase"></a>

![Power of tests for mean increase with and](img/power-increase.svg)

<span class="caption">Power of tests for mean increase with \\(n = 5\\) and \\(\\sigma = 6\\)</span>

This may seem a strange point to consider since in practice we don’t have any control over this parameter. However, we can usually decide what effect size we would be interested in detecting, and it should be clear from our discussion of power that this should be part of the study’s design. For example, perhaps an increase of 5 bpm in pulse rate would not be of any physiological concern and we would only be interested in detecting increases of at least 10 bpm. In that case 5 subjects may be sufficient, giving power of at least 92%.

The actual relationship between power and effect size will also depend on the variability, \\(\\sigma\\). If the effect size is \\(\\mu\\) then the standardised increase that will appear in the \\(t\\) test is

\\[\\frac{\\mu}{\\sigma/\\sqrt{n}} = \\frac{\\mu}{\\sigma} \\sqrt{n}.\\]

We call the ratio \\(\\phi = \\mu/\\sigma\\) the **signal-to-noise ratio**, or **noncentrality parameter**, a measure of the effect size relative to the variability. The figure below shows the same plot as the previous figure but with the horizontal scale transformed to the corresponding signal-to-noise ratio.

![Power of tests for signal-to-noise ratio with](img/power-snr.svg)

<span class="caption">Power of tests for signal-to-noise ratio with \\(n = 5\\)</span>

The signal-to-noise ratio, and hence power, can be improved by reducing the variability, \\(\\sigma\\). This could be done by improving measurement error, for example, but the most common way of reducing \\(\\sigma\\) is to incorporate **covariates** that help explain the variability.

![Power of tests for signal-to-noise ratio](img/power-n.svg)

<span class="caption">Power of tests for signal-to-noise ratio</span>

If we were still interested in detecting a smaller effect, such as an increase of 5 bpm, then power can be increased by increasing the sample size. The figure above also shows the power curve for \\(n = 10\\). For a 5 bpm increase the power is then 78%, substantially better than the 46% chance for \\(n = 5\\).

### Significance Level

While sample size is obviously something we can control in our study design, there is also a relationship between power and the significance level of the test. The previous two figures of signal-to-noise ratio both gave power curves assuming we were looking for significance at the 5% level. Suppose we wanted to make fewer Type I errors and decide to test at the 1% level instead. The following figure shows the effect on power. The curve for 1% is well below that for 5%. For our original example with \\(\\mu = 5\\) bpm (\\(\\sigma = 6\\) bpm) the power drops to just 7% if we demand significance at the 1% level.

![Power of tests for with (solid) and (dashed)](img/power-alpha.svg)

<span class="caption">Power of tests for \\(n = 5\\) with \\(\\alpha = 0.05\\) (solid) and \\(\\alpha = 0.01\\) (dashed)</span>

There is thus a clear trade-off between significance and power. Reducing \\(\\alpha\\) increases \\(\\beta\\), and vice versa. All things being equal, trying to make less Type I errors results in making more Type II errors.

Related to significance level is the issue of whether you are conducting a one-sided or two-sided test. In our discussion here we have used a one-sided \\(t\\) test as illustration since it is a little easier to think about the direction of significance. However, in practice, two-sided tests are standard and most statistical methods assume you want two-sided \\(P\\)-values.

The figure below shows the sample size required for a one-sample \\(t\\) test to obtain 80% power in detecting the desired signal-to-noise ratio. You should thus work with the solid line when choosing the sample size for your design — the savings of using a one-sided are small relative to the other factors affecting power.

![Sample size required for 80% power for signal-to-noise ratio with two-sided (solid) and one-sided (dashed) tests](img/power1-80.svg)

<span class="caption">Sample size required for 80% power for signal-to-noise ratio with two-sided (solid) and one-sided (dashed) tests</span>

We will look at many other hypothesis tests in the coming chapters and each has its corresponding power analysis. For example, [Chapter 17](ch17-inferences-for-proportions.md#s-binomialtests) includes the simple power calculations required for a Binomial test. However in general the power calculations required become more complicated and so we will not cover these in this book. There are many good references which include power curves for particular methods, as well as details on the calculations involved (Cohen, 1988). The paper by Muller and Benignus (1992) gives a good overview of the role of power analysis and further considerations when using it in practice.

> [!IMPORTANT]
>
> **Summary**
>
> - A test result showing significant evidence of an effect would be incorrect if the null hypothesis was actually true. This would be a Type I error. The probability of a Type I error is the significance level, \\(\\alpha\\), used in testing.
> - A test result showing no significant effect does not mean the null hypothesis is true. We may have made a Type II error.
> - A study design should include a statement of what effect size is of interest. This will allow determination of sample size needed for the desired power.
> - There is a trade-off between the rates of Type I errors (\\(\\alpha\\)) and Type II errors (\\(\\beta\\)).

## Exercises

### Exercise 1 {#exercise-1}

Based on the data in [the Appendix](appendix-03-historical-data-sets.md#ds-newcomb), is there any evidence that Newcomb’s apparatus was biased in estimating the passage time of light?

[Solution →](solutions-15.md#exercise-1)

### Exercise 2 {#exercise-2}

A person’s height is roughly 6 times the length of their forearm. Based on the data in [the survey data](ch01-variability.md#dt-survey), is there any evidence that the ratio of Islander height to forearm length is different to 6?

[Solution →](solutions-15.md#exercise-2)

### Exercise 3 {#exercise-3}

What is the intercept, the power when the mean increase is 0, in [this previous figure](#f-power-increase)?

[Solution →](solutions-15.md#exercise-3)

### Exercise 4 {#exercise-4}

Suppose that drinking two standard (alcoholic) drinks increases reaction time by \\(\\mu = 2\\) seconds with \\(\\sigma = 3\\) seconds. If we want to carry out a significance test with \\(\\alpha = 0.05\\) and \\(\\beta = 0.20\\) (so power is 80%) what sample size is needed to detect this increase?

[Solution →](solutions-15.md#exercise-4)

### Exercise 5 {#exercise-5}

Using the data in [the Appendix](appendix-03-historical-data-sets.md#ds-first-t), replicate the first ever \\(t\\) test to determine whether there is any evidence that substance 2 gives more additional hours of sleep on average than substance 1.

[Solution →](solutions-15.md#exercise-5)
