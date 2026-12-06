# Solutions: Logistic Regression

*Exercises for [Chapter 23: Logistic Regression](ch23-logistic-regression.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch23-logistic-regression.md#exercise-1)</small>

Logistic regression fits the model

\\[\\ln \\left( \\frac{p}{1-p} \\right) = b\_0 + b\_1 x.\\]

If \\(p = 0.5\\) then \\(\\frac{p}{1-p} = 1\\) and \\(\\ln(1) = 0\\). Thus we want \\(x\\) such that

\\[0 = b\_0 + b\_1 x \\; \\Rightarrow \\; x = -\\frac{b\_0}{b\_1}.\\]

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch23-logistic-regression.md#exercise-2)</small>

The logistic regression summary from software is

|          |           |         |        |        |
|----------|-----------|---------|--------|--------|
|          | Estimate  | SE      | Z      | P      |
| Constant | -11.39669 | 7.08158 | -1.609 | 0.1075 |
| Height   | 0.07165   | 0.04133 | 1.734  | 0.0829 |

The \\(P\\)-value of interest is \\(p = 0.0829\\), giving weak evidence of an association between responding Yes to the question about kissing on the first date and height. Note that we have found this weak evidence even though the Yes responses include a random component due to the outcome of the coin toss.

A plot showing the logistic fit is given below:

![](img/logistic-kiss.svg)

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch23-logistic-regression.md#exercise-3)</small>

Let \\(\\beta\_1\\)be the underlying slope in the logistic relationship

\\[\\ln\\left(\\frac{p}{1-p}\\right) = \\beta\_0 + \\beta\_1 x,\\]

where \\(x\\) is the average hours of television watched as a child and \\(p\\) is the probability of a criminal conviction by age 26. We want to test \\(H\_0: \\beta\_1 = 0\\) against \\(H\_1: \\beta\_1 \> 0\\).

We estimate \\(\\beta\_1\\) with \\(b\_1 = 0.4383\\). We can test \\(H\_0\\) using

\\[z = \\frac{0.4383 - 0}{0.1012} = 4.33.\\]

The \\(P\\)-value is \\(\\pr{Z \\ge 4.33} \\ll 0.001\\), very strong evidence of a positive association between the probability of a criminal conviction by age 26 and the average hours of television watched as a child.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch23-logistic-regression.md#exercise-4)</small>

The slope in logistic regression estimates the log of the odds ratio for a one-unit increase in the explanatory variable. Here a 95% confidence interval for the slope is

\\[0.4383 \\pm 1.960 \\times 0.1012 = 0.4383 \\pm 0.1984,\\]

or \\((0.2399,0.6367)\\). Thus we are 95% confident that a one-hour increase in average hours of television will increase odds by a factor of between \\(e^{0.2399} = 1.27\\) and \\(e^{0.6367} = 1.89\\).
