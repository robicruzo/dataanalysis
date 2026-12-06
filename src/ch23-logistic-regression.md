# Logistic Regression

## Logistic Curves {#s-logistic-reg}

We saw in [Chapter 3](ch03-visualising-distributions.md#s-sidebyside) that we could look for a relationship between height and sex by making a side-by-side plot of the height values split into two groups. We can use this to predict the height of a person based on knowing whether they are male or female, using the sample mean for the appropriate group as the prediction. In the language of [Chapter 6](ch06-visualising-relationships.md#s-scatter), height is the response variable and sex is the explanatory variable.

Suppose though we are interested in the case where the variables have opposite roles, so that sex is now the response with height as the predictor. One way to plot this relationship is to give two numerical values for sex, such as 0 for female and 1 for male, and then make a scatter plot as usual. The figure below shows the resulting plot for [the survey data](ch01-variability.md#dt-survey).

![Scatter plot of male probability by height](img/sexheightlinear.svg)

<span class="caption">Scatter plot of male probability by height</span>

It seems from the plot that for larger values of heights the values of sex seem to also be at the higher level, but there is clearly no rule that can predict sex exactly based on a height value. Instead we are interested in estimating the **probability** that a person is male, for example, given a known height. We could try estimating probabilities by fitting a least-squares line to the scatter plot, as shown in the figure above. This seems reasonable for most height values but above 185 cm the estimate is more than 100%, not a valid probability. Similarly, below around 155 cm the estimated probability is negative, which again is not valid.

The solution to this problem is to use **odds** instead of proportions since odds are not restricted to the range 0 to 1. In fact it is better to work with **log odds**, since these can also be negative, and try to fit them with a straight line. That is, we find estimates for \\(b\_0\\) and \\(b\_1\\) such that

\\[\\ln \\left( \\frac{p}{1-p} \\right) = b\_0 + b\_1 x,\\]

where \\(\\ln\\) is the natural logarithm. Unfortunately this cannot be done using the least-squares approach — we can make our predictions using the line but we can’t calculate the prediction errors because the left-hand side is undefined for observed \\(p=0\\) (female) or \\(p=1\\) (male).

Instead computer software can estimate \\(b\_0\\) and \\(b\_1\\) by what is known as the **maximum likelihood** method. This method chooses \\(b\_0\\) and \\(b\_1\\) to maximise the probability of observing the data that was observed, in a similar way to that discussed in [Chapter 11](ch11-discrete-distributions.md#s-mle) for proportions. Details of this approach for logistic regression are beyond the scope of this book but are given by Hosmer & Lemeshow (2000).

For sex by height, where \\(p\\) is the probability of being male, we find \\(b\_0 = -51.71\\) and \\(b\_1 = 0.3021\\). Once you have these values you can rearrange the above formula to find \\(p\\) in terms of \\(x\\), giving

\\[\\hat{p} = \\frac{e^{-51.71 + 0.3021x}}{1 + e^{-51.71 + 0.3021x}}\\]

where \\(x\\) is height and \\(\\hat{p}\\) is the estimated probability of being male. When you plot this function for \\(\\hat{p}\\) you get a curve known as a **logistic curve**. This type of curve was introduced by Verhulst (1838) and is an important tool in modelling population growth (Campbell & Reece, 2002).

The figure below shows the logistic curve fitted to the relationship between sex and height. From this plot you can see that for heights less than about 165 cm the person is most likely female while for heights greater than about 176 cm they are most likely male. It is an even bet for someone who is around 171 cm tall.

![Logistic relationship between sex and height](img/sexheightlogistic.svg)

<span class="caption">Logistic relationship between sex and height</span>

## Odds Ratios

To plot a logistic curve we rearranged the formula for log odds to get \\(p\\) in terms of \\(x\\), as in the previous figure. However, we can also use it directly to calculate odds and odds ratios. We have already seen odds ratios in [Chapter 17](ch17-inferences-for-proportions.md#s-oddsratios). One reason that odds ratios are often used instead of differences in proportions or relative risk is because of their link to logistic regression.

As an example, suppose we want to estimate how much more likely it is for a person to be male if they are 165 cm tall rather than 160 cm tall. We could estimate the individual odds by substituting 165 and 160 into the linear equation

\\[\\ln \\left( \\frac{p}{1-p} \\right) = -51.71 + 0.3021x,\\]

taking exponentials of each, and then finding the ratio of the odds. However, it is slightly easier to remember that the log of a ratio is the *difference* of the logs, and then use this to work out \\(\\ln(\\mbox{OR})\\) directly. Here we have

\begin{eqnarray\*}

\ln(\mbox{OR}) & = & (-51.71 + 0.3021 \times 165) – (-51.71 + 0.3021 \times 160) \\\\

& = & 0.3021 \times 5 = 1.5105.

\end{eqnarray\*}

Thus the odds ratio is \\(e^{1.5105}\\) = 4.53, so the odds of a person who is 165 cm tall being male are 4.53 times the odds of a person who is only 160 cm tall.

Note that the intercepts cancel out when doing this calculation so all that matters is the slope. This value, 0.3021, can thus be interpreted as the rate of increase in the log odds for each unit increase in the explanatory variable. This is analogous to the interpretation of slope for standard linear regression, as discussed in the [Chapter 18](ch18-inferences-for-regression.md#s-cislr).

Assuming that log odds can be described by a straight line means that the rate of increase is constant across all values of the explanatory variable. Thus the odds ratio of being male between 185 cm and 180 cm will be the same as the odds ratio between 165 cm and 160 cm, 4.53 from above. Of course, this may not always be a realistic assumption in practice.

## Inference for Logistic Regression

So is there evidence that sex is related to height? Our model for logistic regression will be that log odds of being male is given by

\\[\\ln \\left( \\frac{p}{1-p} \\right) = \\beta\_0 + \\beta\_1 x,\\]

where \\(\\beta\_0\\) and \\(\\beta\_1\\) are the underlying intercept and slope of the relationship, as in the usual linear regression. If \\(\\beta\_1 = 0\\) then the log odds never change with different values of \\(x\\). Thus our null hypothesis of no association will be \\(H\_0: \\beta\_1 = 0\\).

We already have an estimate for \\(\\beta\_1\\) from above with \\(b\_1 = 0.3021\\) so we just need a measure of the variability of this value in estimating \\(\\beta\_1\\) and its corresponding sample distribution. As with the log of odds ratio in [Chapter 17](ch17-inferences-for-proportions.md#s-oddsratios), the distribution here can also be approximated by a Normal distribution. The standard error of the estimate requires further maximum likelihood estimation — here we find \\(\\se{b\_1} = 0.07807\\). Combining these we have a \\(z\\) statistic of

\\[z = \\frac{0.3021 – 0}{0.07807} = 3.87.\\]

From [the Normal distribution table](ch12-the-normal-distribution.md#t-z), the two-sided \\(P\\)-value is 0.0001, very strong evidence that there is a relationship between sex and height. The table below gives the regression summary for this analysis.

**Logistic regression summary for sex by height (cm)**

|          | Estimate  | SE       | Z      | P        |
|----------|-----------|----------|--------|----------|
| Constant | -51.71276 | 13.41209 | -3.856 | 0.000115 |
| Height   | 0.30206   | 0.07807  | 3.869  | 0.000109 |

> **Example: Life-Changing Events and Smoking Risk**
>
> A researcher on the Islands, Jessica Kennedy, was interested in possible risk factors for smoking. One hypothesis was that major life-changing events could increase the incidence of smoking due to stress. Using a sample of 40 Islanders, Jessica counted the number of life-changing events each of them had experienced. These events were any of illnesses, marriages, child births, loss of spouses and migration between villages. She recorded their current smoking status along with other variables of possible interest, such as age and the number of children they had. The results are shown in the table below.
>
> **Life-changing events and smoking status**
>
> | Age | Sex | Married | Children | Events | Smoker |
> |-----|-----|---------|----------|--------|--------|
> | 42  | F   | Yes     | 0        | 3      | Yes    |
> | 42  | M   | No      | 0        | 1      | Yes    |
> | 30  | F   | No      | 0        | 5      | No     |
> | 43  | F   | Yes     | 5        | 5      | Yes    |
> | 30  | F   | Yes     | 0        | 3      | Yes    |
> | 20  | F   | No      | 0        | 7      | No     |
> | 38  | M   | Yes     | 0        | 2      | Yes    |
> | 30  | M   | Yes     | 2        | 3      | Yes    |
> | 43  | F   | Yes     | 4        | 5      | Yes    |
> | 110 | M   | Yes     | 6        | 10     | No     |
> | 36  | F   | Yes     | 6        | 9      | No     |
> | 52  | F   | Yes     | 2        | 3      | Yes    |
> | 55  | F   | Yes     | 0        | 2      | Yes    |
> | 36  | M   | Yes     | 6        | 9      | No     |
> | 70  | M   | Yes     | 6        | 10     | No     |
> | 44  | M   | Yes     | 6        | 11     | Yes    |
> | 65  | M   | Yes     | 6        | 6      | Yes    |
> | 29  | F   | Yes     | 0        | 3      | Yes    |
> | 69  | F   | Yes     | 4        | 5      | Yes    |
> | 36  | M   | No      | 0        | 1      | Yes    |
> | 67  | F   | Yes     | 2        | 2      | Yes    |
> | 47  | F   | Yes     | 3        | 5      | Yes    |
> | 32  | M   | Yes     | 0        | 1      | Yes    |
> | 83  | F   | Yes     | 3        | 2      | Yes    |
> | 44  | M   | Yes     | 6        | 9      | No     |
> | 33  | M   | Yes     | 4        | 4      | Yes    |
> | 27  | M   | Yes     | 2        | 5      | Yes    |
> | 51  | M   | Yes     | 3        | 8      | Yes    |
> | 25  | M   | Yes     | 4        | 6      | No     |
> | 26  | F   | Yes     | 0        | 3      | Yes    |
> | 44  | M   | Yes     | 4        | 11     | No     |
> | 33  | M   | Yes     | 5        | 5      | Yes    |
> | 39  | M   | Yes     | 5        | 11     | No     |
> | 31  | M   | Yes     | 2        | 5      | No     |
> | 40  | M   | Yes     | 5        | 7      | No     |
> | 105 | F   | Yes     | 0        | 2      | Yes    |
> | 37  | F   | Yes     | 5        | 8      | No     |
> | 116 | F   | Yes     | 0        | 7      | No     |
> | 84  | F   | Yes     | 4        | 9      | No     |
> | 126 | M   | Yes     | 4        | 1      | Yes    |
>
> Taking smoking status as the response variable, with the number of life changing events as the predictor, the logistic regression output is given in the following table.
>
> <table>
> <colgroup>
> <col style="width: 20%" />
> <col style="width: 20%" />
> <col style="width: 20%" />
> <col style="width: 20%" />
> <col style="width: 20%" />
> </colgroup>
> <thead>
> <tr>
> <th> </th>
> <th>Estimate</th>
> <th>SE</th>
> <th>Z</th>
> <th>P</th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td>Constant</td>
> <td>4.9676</td>
> <td>1.4450</td>
> <td>3.438</td>
> <td>0.00059</td>
> </tr>
> <tr>
> <td>Life Changing<br />
> Events</td>
> <td>-0.7630</td>
> <td>0.2263</td>
> <td>-3.371</td>
> <td>0.00075</td>
> </tr>
> </tbody>
> </table>
>
> The \\(P\\)-value of 0.00075 is strong evidence of an association between the two variables but it is actually negative! Increasing the number of life changing events *decreases* the log odds, and thus the probability, of smoking. The figure below shows the logistic fit to the data (where some vertical jitter has been added to the observations to make their distribution more apparent).
>
> ![Logistic model for smoking status by number of life changing events](img/logistic-life.svg)
>
> <span class="caption">Logistic model for smoking status by number of life changing events</span>
>
> So why is there a negative association between these variables? It may be very similar to the example of Simpson’s Paradox given in [Chapter 22](ch22-categorical-data.md#s-simpsons). It could be that life changing events do lead to smoking but that smokers then tend to die younger than nonsmokers, removing the opportunity to accumulate further life changing events. This effect is known as **survivor bias**. The possibility of such effects is always an issue with observational studies like this — further investigation is needed to explore any causal link.

## Odds Ratios

Logistic regression can also be used to compare odds between groups, just as we did with odds ratios directly in [Chapter 17](ch17-inferences-for-proportions.md#s-oddsratios). Consider the nicotine inhaler study again where there were two groups, the placebo inhaler and the nicotine inhaler. This will be the predictor variable in our logistic regression and we can represent it using an **indicator variable**, as we did in [Chapter 21](ch21-multiple-regression.md#s-indicator). Here we define a variable

\\[x = \\left\\{ \\begin{array}{ll} 1, \& \\mbox{ if in nicotine group} \\\\ 0, \& \\mbox{ if in placebo group} \\\\ \\end{array} \\right.\\]

We can then find a linear relationship of the form

\\[\\ln \\left( \\frac{p}{1-p} \\right) = b\_0 + b\_1 x\\]

using logistic regression to estimate the odds of sustaining a reduction in smoking.

Since the log of a ratio is the difference of the logs, this model gives the log of the odds ratio for a reduction in smoking between those in the nicotine group and those in the placebo group to be

\\[\\ln(\\mbox{OR}) = (b\_0 + b\_1 \\times 1) – (b\_0 + b\_1 \\times 0) = b\_1.\\]

Thus the odds ratio is simply \\(e^{b\_1}\\). The logistic regression summary for this data is given in the table below.

**Logistic regression summary for smoking reduction and inhaler group**

|          | Estimate | SE     | Z      | P       |
|----------|----------|--------|--------|---------|
| Constant | -2.3136  | 0.2471 | -9.364 | \<0.001 |
| Nicotine | 1.2677   | 0.2950 | 4.297  | \<0.001 |

The regression equation here is

\\[\\ln \\left( \\frac{p}{1-p} \\right) = -2.3136 + 1.2677 x.\\]

The coefficient of the nicotine indicator may look familiar — it is the value of \\(\\ln(\\mbox{OR})\\) we calculated by hand in [Chapter 17](ch17-inferences-for-proportions.md#s-oddsratios). As noted above, the odds ratio is

\\[\\mbox{OR} = e^{1.2677} = 3.55,\\]

again the value we obtained previously.

Note that the standard error of the nicotine coefficient in the regression summary, 0.2950, is also the same as value we calculated for the standard error of \\(\\ln(\\mbox{OR})\\) in [Chapter 17](ch17-inferences-for-proportions.md#s-oddsratios). We can use this to calculate confidence intervals for the regression parameters since we are assuming the estimates have approximate Normal distributions. For example, a 95% confidence interval for the log of the odds ratio is

\\[1.2677 \\pm 1.96 \\times 0.2950 = (0.6895, 1.8459).\\]

Taking exponentials gives a confidence interval for the odds ratio to be

\\[(e^{0.6895}, e^{1.8459}) = (1.99, 6.33),\\]

again what we found in [Chapter 17](ch17-inferences-for-proportions.md#s-oddsratios).

> [!IMPORTANT]
>
> **Summary**
>
> - Logistic regression is a method for estimating the probability or odds of an outcome based on a quantitative predictor variable.
> - As with multiple linear regression, logistic regression can be extended to involve multiple predictor variables, including indicator variables.
> - Logistic regression is based on maximum likelihood estimation and thus requires computer software for most applications.

## Exercises

### Exercise 1 {#exercise-1}

For logistic regression, what value of \\(x\\) gives an estimated equal chance for the response?

[Solution →](solutions-23.md#exercise-1)

### Exercise 2 {#exercise-2}

Based on [the survey data](ch01-variability.md#dt-survey), is there an association between whether a person said “Yes” to the question about kissing on the first date and their height? Use logistic regression to assess the evidence.

[Solution →](solutions-23.md#exercise-2)

### Exercise 3 {#exercise-3}

A study by Robertson et al. (2013) (see [Exercise 5 of Chapter 16](ch16-comparing-two-means.md#ex-criminal)) investigated the association between an individual having any criminal conviction by age 26 and the average hours of television they watched as children. The table below gives an (incomplete) summary of the logistic regression analysis. Calculate the appropriate \\(P\\)-value to determine whether there is any evidence that watching more television as a child increases the chance of a criminal conviction by age 26.

**Logistic regression summary for criminal convictions by childhood weekday hours of television**

|            | Estimate | SE     |
|------------|----------|--------|
| Constant   | -2.5956  | 0.0834 |
| Television | 0.4383   | 0.1012 |

[Solution →](solutions-23.md#exercise-3)

### Exercise 4 {#exercise-4}

Based on the previous table (in exercise 3), give a 95% confidence interval for the increase in odds of a criminal conviction by age 26 for a one-hour increase in mean weekday television viewing.

[Solution →](solutions-23.md#exercise-4)
