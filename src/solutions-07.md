# Solutions: Linear Relationships

*Exercises for [Chapter 7: Linear Relationships](ch07-linear-relationships.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch07-linear-relationships.md#exercise-1)</small>

From the scatter plot below there seems to be a strong non-linear negative relationship between dissolving time and volume.

![](img/time-volume.svg)

This does not seem to be an exponential relationship since there is a vertical asymptote — plotting \\(\\log\_{10}(\\mbox{Time})\\) against Volume doesn’t make the pattern linear. Instead the relationship appears more like a hyperbola, or more generally a power relationship

\\[y = a x^b.\\]

Taking logarithms of both sides gives

\\[\\log\_{10}(y) = \\log\_{10}(a x^b) = \\log\_{10}(a) + \\log\_{10}(x^b) = \\log\_{10}(a) + b \\log\_{10}(x).\\]

This now has the form of a linear relationship between \\(\\log\_{10}(y)\\) and \\(\\log\_{10}(x)\\) where the intercept is \\(\\log\_{10}(a)\\) and the slope is \\(b\\). The figure below shows the scatter plot of \\(\\log\_{10}(\\mbox{Time})\\) against \\(\\log\_{10}(\\mbox{Volume})\\) with the fitted least-squares line:

![](img/logtime-logvolume.svg)

The fit seems quite good, with \\(\\log\_{10}(a) = 1.4481\\) and \\(b = -0.5864\\). Reversing the transformation then gives

\\[\\mbox{Time} = 10^{1.4481} \\times \\mbox{Volume}^{-0.5864} = 28.06 \\times \\mbox{Volume}^{-0.5864}.\\]

The final figure shows the original scatter plot with this curve added:

![](img/time-volume-fit.svg)

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch07-linear-relationships.md#exercise-2)</small>

On the Forearm axis the scale is roughly 6 mm on paper for each centimetre of forearm length. You can use this and a ruler to estimate the forearm length from the line for a height of 160 cm to be 24.2 cm. Similarly for a height of 180 cm we estimate the estimate to be 25.8 cm. This gives an increase in forearm length for 20 cm of height to be

\\[25.8 – 24.2 = 1.6 \\mbox{ cm}.\\]

Thus the estimated forearm length for a height of 100 cm would be

\\[24.2 – 3 \\times 1.6 = 19.4 \\mbox{ cm}.\\]

Note that this is just an exercise in reading a plot and working with lines and slopes. In practice it would not make sense to estimate a value so far out of the range of the data.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch07-linear-relationships.md#exercise-3)</small>

For \\(x = 3\\) we have

\\[\\log\_{10} y = 0.810 + 2.669 \\log\_{10} 3 = 0.810 + 2.669 \\times 0.4771 = 2.083,\\]

giving an estimated response (\\(y\\)) value of

\\[y = 10^{2.083} = 121.2.\\]

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch07-linear-relationships.md#exercise-4)</small>

The following scatterplot shows a relationship with a correlation of exactly 0. The line shown is the fitted least squares regression line, correspondingly with 0 slope.

![](img/r-zero.svg)

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch07-linear-relationships.md#exercise-5)</small>

The mean \\(x\\) value is

\\[\\overline{x} = \\frac{x\_1 + x\_2}{2},\\]

giving variance

\begin{eqnarray\*}

s_x^2 & = & \frac{\left(x_1 – \frac{x_1 + x_2}{2}\right)^2 + \left(x_2 – \frac{x_1 + x_2}{2}\right)^2}{2-1} \\\\

& = & \left( \frac{x_1 – x_2}{2} \right)^2 + \left( \frac{x_2 – x_1}{2} \right)^2 \\\\

& = & \frac{(x_1 – x_2)^2}{2}, \\\\

\end{eqnarray\*}

so that the standard deviation is

\\[s\_x = \\frac{\|x\_1 – x\_2\|}{\\sqrt{2}},\\]

with corresponding values for \\(y\\).

Proceeding to the correlation coefficient, we have terms such as\
\\[\\frac{x\_1 – \\overline{x}}{s\_x} = \\frac{1}{\\sqrt{2}} \\frac{x\_1 – x\_2}{\|x\_1 – x\_2\|}.\\]\
If \\(x\_1 \> x\_2\\) then this is \\(\\frac{1}{\\sqrt{2}}\\) while if \\(x\_1 \< x\_2\\) it is \\(-\\frac{1}{\\sqrt{2}}\\). Supposing \\(x\_1 \> x\_2\\) and \\(y\_1 \> y\_2\\), the value of\
\\[\\left( \\frac{x\_1 – \\overline{x}}{s\_x} \\right) \\left( \\frac{y\_1 – \\overline{y}}{s\_y} \\right) + \\left( \\frac{x\_2 – \\overline{x}}{s\_x} \\right) \\left( \\frac{y\_2 – \\overline{y}}{s\_y} \\right)\\]\
will be\
\\[\\left( \\frac{1}{\\sqrt{2}} \\right) \\left( \\frac{1}{\\sqrt{2}} \\right) + \\left( -\\frac{1}{\\sqrt{2}} \\right) \\left( -\\frac{1}{\\sqrt{2}} \\right) = 1,\\]\
whereas if \\(x\_1 \> x\_2\\) but \\(y\_1 \< y\_2\\), the value is \\[\\left( \\frac{1}{\\sqrt{2}} \\right) \\left( -\\frac{1}{\\sqrt{2}} \\right) + \\left( -\\frac{1}{\\sqrt{2}} \\right) \\left( \\frac{1}{\\sqrt{2}} \\right) = -1.\\] This is not surprising since with two points we will always have a perfect positive or negative linear relationship. Note that we could only get a value of 0 above if, for example, \\(x\_1 = x\_2\\). However, this would give \\(s\_x = 0\\) and so the correlation would be undefined.
