# Solutions: Multiple Regression

*Exercises for [Chapter 21: Multiple Regression](ch21-multiple-regression.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch21-multiple-regression.md#exercise-1)</small>

Software can be used to obtain the following regression summary:

|                 |          |         |        |          |
|-----------------|----------|---------|--------|----------|
|                 | Estimate | SE      | T      | P        |
| Constant        | 49.8795  | 17.9115 | 2.785  | 0.007    |
| Forearm         | 4.6446   | 0.7072  | 6.567  | \< 0.001 |
| SexMale         | 14.5428  | 22.2086 | 0.655  | 0.515    |
| Forearm:SexMale | -0.1550  | 0.8795  | -0.176 | 0.861    |

The seems to be no interaction between forearm length and sex on the height values (\\(p = 0.861\\)) and so we could drop this from our model. Looking for a parallel relationship between height and forearm length for males and females gives

|          |          |         |        |          |
|----------|----------|---------|--------|----------|
|          | Estimate | SE      | T      | P        |
| Constant | 52.4155  | 10.5712 | 4.958  | \< 0.001 |
| Forearm  | 4.5444   | 0.4168  | 10.903 | \< 0.001 |
| SexMale  | 10.6330  | 0.9277  | 11.462 | \< 0.001 |

There is now strong evidence of a difference between males and females, with males tending to be on average 10.63 cm taller than females for the same forearm length.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch21-multiple-regression.md#exercise-2)</small>

The regression summary is:

|               |          |          |       |         |
|---------------|----------|----------|-------|---------|
|               | Estimate | SE       | T     | P       |
| Constant      | 63.86929 | 20.61941 | 3.098 | 0.00452 |
| Weight        | 0.13886  | 0.07354  | 1.888 | 0.06979 |
| TreatmentNone | 7.02763  | 4.52686  | 1.552 | 0.13220 |

There is weak evidence of an association between the juice obtained and orange weight (\\(p = 0.06979\\)) but there is no evidence of a treatment effect.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch21-multiple-regression.md#exercise-3)</small>

The \\(R^2\\) value is

\\[R^2 = \\frac{0.0155}{2.0828} = 0.0074.\\]

The adjusted \\(R^2\\) value is then

\\[\\overline{R}^2 = 1 - (1 - 0.0074)\\frac{23}{22} = -0.0377.\\]

This is negative (since the \\(R^2\\) value was so small) and highlights that the adjusted \\(R^2\\) cannot be interpreted as a proportion.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch21-multiple-regression.md#exercise-4)</small>

With 36 plots, the total degrees of freedom are 35. There were 3 phosphate levels, giving 2 degrees of freedom for the phosphate factor. Similarly there were 2 nitrogen levels so there is 1 degree of freedom for nitrogen. The degrees of freedom for an interaction effect are thus \\(2 \\times 1 = 2\\), leaving 30 residual degrees of freedom. We can use these to complete the following table:

|             |     |        |       |      |          |
|-------------|-----|--------|-------|------|----------|
| Source      | df  | SS     | MS    | F    | P        |
| Phosphate   | 2   | 164872 | 82436 | 22.6 | \< 0.001 |
| Nitrogen    | 1   | 77191  | 77191 | 21.2 | \< 0.001 |
| Interaction | 2   | 6117   | 3059  | 0.84 | \> 0.1   |
| Residuals   | 30  | 109207 | 3640  |      |          |
| Total       | 35  | 357387 |       |      |          |

We thus have strong evidence of phosphate and nitrogen effects on potato yield but no evidence of an interaction between the two.
