# Solutions: Inferences for Regression

*Exercises for [Chapter 18: Inferences for Regression](ch18-inferences-for-regression.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch18-inferences-for-regression.md#exercise-1)</small>

Software can be used to obtain the following regression summary:

|          |           |         |        |         |
|----------|-----------|---------|--------|---------|
|          | Estimate  | SE      | T      | P       |
| Constant | -181.7405 | 59.2889 | -3.065 | 0.00667 |
| Height   | 1.2774    | 0.3388  | 3.770  | 0.00140 |

The \\(P\\)-value associated with the test of a zero slope is 0.00140, very strong evidence to suggest an association between time breath can be held and the height of the subject. The relationship can be seen in the following scatter plot:

![](img/breath-all.svg)

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch18-inferences-for-regression.md#exercise-2)</small>

For males we find the following regression summary:

|          |          |           |       |       |
|----------|----------|-----------|-------|-------|
|          | Estimate | SE        | T     | P     |
| Constant | 42.58453 | 103.36221 | 0.412 | 0.691 |
| Height   | 0.07815  | 0.56826   | 0.138 | 0.894 |

The relationship still seems positive but now the \\(P\\)-value associated with the test of a zero slope is 0.894, no evidence of an association between time breath can be held and the height of the subject.

For females we obtain:

|          |          |         |        |       |
|----------|----------|---------|--------|-------|
|          | Estimate | SE      | T      | P     |
| Constant | 84.3331  | 71.5403 | 1.179  | 0.272 |
| Height   | -0.3468  | 0.4264  | -0.813 | 0.440 |

The relationship for females is actually negative though again we find no evidence of a slope different to 0.

So why do we find a strong association for all subjects but then no association for males or for females separately? The reason can be seen in an updated scatter plot where we have split the subjects according to sex.

![](img/breath-sex.svg)

There does appear to be no association overall. The spurious result in Exercise 1 arose because the best line to fit the data joined the group of female observation in the bottom left with the male observations in the top right, giving a significant positive slope to the line. This highlights why it is important to look for confounding variables when coming to conclusions.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch18-inferences-for-regression.md#exercise-3)</small>

From software we find that the correlation coefficient is \\(r = 0.5819\\) from the \\(n=60\\) subjects (where we have corrected the unusual forearm value). This suggests a strong positive association between height and forearm length.

To carry out a test of \\(H\_0: \\rho = 0\\) against \\(H\_1: \\rho \\ne 0\\) we use the \\(t\\) statistic

\\[t\_{58} = \\frac{0.5819 - 0}{\\sqrt{\\frac{1 - 0.5819^2}{58}}} = 5.45.\\]

The corresponding \\(P\\)-value will be close to 0, giving strong evidence of an association.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch18-inferences-for-regression.md#exercise-4)</small>

We can use Fisher's \\(Z\\) transformation to calculate a confidence interval for \\(\\rho\\) based on the observed \\(r = 0.5819\\). Firstly we use the inverse hyperbolic tangent function to obtain

\\[z = \\mbox{arctanh}(0.5819) = 0.6653.\\]

This value has standard error

\\[\\se{z} = \\sqrt{\\frac{1}{60 - 3}} = 0.1325,\\]

giving a 95% confidence interval for \\(z\\) of

\\[0.6653 \\pm 1.96 \\times 0.1325 = 0.6653 \\pm 0.2596,\\]

or \\((0.4057, 0.9249)\\).

To convert this into a confidence interval for \\(\\rho\\) we apply the hyperbolic tangent function to each end of this interval, finding \\(\\tanh(0.4057) = 0.3848\\) and \\(\\tanh(0.9249) = 0.7282\\). Thus we are 95% confident that the correlation between height and forearm length for the Islanders is between around 0.38 and 0.73.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch18-inferences-for-regression.md#exercise-5)</small>

Let \\(\\rho\\) be the underlying correlation between total plant species and years of organic management. We want to test \\(H\_0: \\rho = 0\\) against \\(H\_1: \\rho \> 0\\).

Based on the observed correlation, we can test \\(H\_0\\) using the \\(t\\) statistic

\\[t\_{9-2} = \\frac{0.7060 - 0}{\\sqrt{\\frac{1 - 0.7060^2}{9-2}}} = 2.64.\\]

From Table 14.2, the \\(P\\)-value, \\(\\pr{T\_7 \\ge 2.64}\\), is between 0.025 and 0.01. This gives moderate evidence that the total plant species tends to increase with years of organic management.
