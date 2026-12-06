# Linear Relationships

A **linear relationship** is the simplest association to analyse between two quantitative variables. A straight line relationship between \\(y\\) and \\(x\\) can be written in a number of ways, such as \\(y = a + bx\\) or \\(y = mx + c\\). Here we will use the form

\\[y = b\_{0} + b\_{1}x,\\]

so that \\(b\_{1}\\) is the **slope** of the line and \\(b\_{0}\\) is the **intercept** (the value of \\(y\\) when \\(x = 0\\)). Using the subscripts will allow us to easily talk about more complicated relationships later.

## Pearson Correlation {#s-pcorr}

To summarise the strength of a linear relationship we can use a statistic called the **Pearson correlation coefficient**, \\(r\\). If the points in our scatter plot are \\((x\_1, y\_1)\\), \\((x\_2, y\_2)\\), \\(\\ldots\\), \\((x\_n, y\_n)\\) then the correlation is defined by

\\[r = \\frac{1}{n-1} \\sum \\left( \\frac{x\_j – \\overline{x}}{s\_x} \\right) \\left( \\frac{y\_j – \\overline{y}}{s\_y} \\right),\\]

where \\(s\_x\\) and \\(s\_y\\) are the sample standard deviations of the \\(x\\) and \\(y\\) values of the points. For each point this formula standardises the \\(x\\) and \\(y\\) values into how many standard deviations they are above or below their respective means. This is a terrible formula and you would never calculate it by hand in practice, though you may want to try it on a small data set to see how it works.

If you have a **positive association** the \\(x\\) values above the \\(x\\) mean will correspond to \\(y\\) values above the \\(y\\) mean, and \\(x\\) values below the \\(x\\) mean will correspond to \\(y\\) values below the \\(y\\) mean. The result is that \\(r\\) will add up a lot of **positive** terms and so it will be large and positive. The maximum value \\(r\\) can take is 1.

If you have a **negative association** the \\(x\\) values above the \\(x\\) mean will correspond to \\(y\\) values below the \\(y\\) mean, and \\(x\\) values below the \\(x\\) mean will correspond to \\(y\\) values above the \\(y\\) mean. The result is that \\(r\\) will add up a lot of **negative** terms and so it will be large and negative. The minimum value \\(r\\) can take is -1.

If there is no relationship then \\(r\\) will be adding up terms which are sometimes positive and sometimes negative, giving a value of around 0 for \\(r\\).

The following six figures give examples of some scatter plots of relationships which give certain values of \\(r\\). The plots for \\(r = 0\\) and \\(r = +0.20\\) are very similar but are not identical. This illustrates that 0.20 is not a very strong correlation.<a id="f-rs"></a>

![Example of correlation coefficient](img/r000.svg)

<span class="caption">Example of correlation coefficient \\(r=0.00\\)</span>

![Example of correlation coefficient](img/r020.svg)

<span class="caption">Example of correlation coefficient \\(r=0.20\\)</span>

![Example of correlation coefficient](img/r-070.svg)

<span class="caption">Example of correlation coefficient \\(r=-0.70\\)</span>

![Example of correlation coefficient](img/r080.svg)

<span class="caption">Example of correlation coefficient \\(r=0.80\\)</span>

![Example of correlation coefficient](img/r-090.svg)

<span class="caption">Example of correlation coefficient \\(r=-0.90\\)</span>

![Example of correlation coefficient](img/r099.svg)

<span class="caption">Example of correlation coefficient \\(r=0.99\\)</span>

Note that the correlation coefficient does not actually distinguish between a response and explanatory variable in its formula. If you reverse the roles of the variables you still get the same correlation value.

> **Example: Height Relationships**
>
> The relationship between weight and height, shown in [a previous figure](ch06-visualising-relationships.md#f-weightheight), gives a correlation of \\(r = +0.6834\\). Compare the strength of association you see there with the examples in the six figures above to confirm that this is reasonable.
>
> ![Pulse rate by height](img/heightheart.svg)
>
> <span class="caption">Pulse rate by height</span>
>
> The figure above shows the relationship between pulse rate and height for the same sample of Islanders. What is the correlation likely to be here? From the previous six figures (examples of correlation coefficients) you can see it will be pretty close to 0, since there doesn’t seem to be any real trend in the data. You should never use the correlation coefficient without first plotting the data. It should be used to support the patterns you see. In this case we find \\(r = +0.0153\\).

## Least-Squares Lines {#s-bi-ls}

The correlation coefficient implicitly draws a straight line through the data and gives a measure of how close the data lie to this line. An obvious refinement is to actually draw the line that correlation is using so that we can see how well the line summarises the data and where any deviations might be. How then do we find this line?

Now suppose the points in our scatter plot are

\\[(x\_1, y\_1), (x\_2, y\_2), \\ldots, (x\_n, y\_n).\\]

For any \\(x\_j\\) we can use a line to predict what the \\(y\\) value would be by substituting it into the formula:

\\[\\hat{y}\_j = b\_{0} + b\_{1} x\_j.\\]

We will often use this “hat” (\\(\\; \\hat{ } \\;\\)) notation to describe an estimate or prediction; here \\(\\hat{y}\_j\\) is the estimated \\(y\\) value for the \\(j\\)th observation. Unless the data points lie perfectly along a straight line, we will make errors in our predictions given by

\\[e\_j = y\_j – \\hat{y}\_j.\\]

An obvious criterion for choosing a line (that is, choosing \\(b\_0\\) and \\(b\_1\\)) would be to minimise the total of these prediction errors for all the points. Unfortunately, this doesn’t work very well since the positive and negative errors tend to cancel out. Instead we minimise the sum of the **squared** errors. This is similar to the sum of squared deviations used to define the sample standard deviation. We will return to this idea in [Chapter 18](ch18-inferences-for-regression.md#s-cislr).

You can use calculus to show that the values of \\(b\_0\\) and \\(b\_1\\) that minimise the sum of the squared prediction errors are

\begin{eqnarray\*}

b_1 & = & \frac{\sum (x_j – \overline{x})(y_j – \overline{y})}{\sum (x_j – \overline{x})^2}, \\\\

b_0 & = & \overline{y} – b\_{1}\overline{x}.

\end{eqnarray\*}

These are called the **least-squares estimates** for the slope and intercept of the linear relationship. As with the formula for the correlation coefficient, you would never actually calculate these by hand.

> **Example: Oxytocin and Emotions**
>
> Inspired by the work of Turner et al. (1999), Hanne Blomgren from the University of Arcadia carried out a study of the effects of emotions on oxytocin levels in the blood. She recruited twenty-four women to participate in the study, twelve who were in a relationship and twelve who were single. At the start of the trial each subject had their plasma oxytocin level (pg/mL) measured and they were then randomly assigned to one of three stimulus events: reliving happy memories for one minute, reliving sad memories for one minute, or receiving a two-minute Swedish massage. After the intervention their plasma oxytocin level was measured again. The results of the experiment, along with the age and weight of the subjects, are shown in the following table.
>
> **Results from oxytocin and emotions study**
>
> <table>
> <thead>
> <tr>
> <th>Single</th>
> <th>Group</th>
> <th>Name</th>
> <th>Age</th>
> <th>Weight</th>
> <th>Basal</th>
> <th>After</th>
> </tr>
> </thead>
> <tbody>
> <tr>
> <td rowspan="12">Yes</td>
> <td rowspan="4">Happy</td>
> <td>Katie Sato</td>
> <td>64</td>
> <td>50</td>
> <td>4.40</td>
> <td>4.40</td>
> </tr>
> <tr>
> <td>Jana Clausen</td>
> <td>18</td>
> <td>62</td>
> <td>4.50</td>
> <td>4.56</td>
> </tr>
> <tr>
> <td>Nanako Connolly</td>
> <td>60</td>
> <td>46</td>
> <td>4.17</td>
> <td>4.21</td>
> </tr>
> <tr>
> <td>Abigail Jones</td>
> <td>21</td>
> <td>58</td>
> <td>4.67</td>
> <td>4.70</td>
> </tr>
> <tr>
> <td rowspan="4">Sad</td>
> <td>Kelly Brown</td>
> <td>31</td>
> <td>42</td>
> <td>4.88</td>
> <td>4.75</td>
> </tr>
> <tr>
> <td>Marie Sorensen</td>
> <td>55</td>
> <td>47</td>
> <td>4.41</td>
> <td>4.13</td>
> </tr>
> <tr>
> <td>Asuka McCarthy</td>
> <td>26</td>
> <td>64</td>
> <td>4.19</td>
> <td>4.09</td>
> </tr>
> <tr>
> <td>Tyra Carlsen</td>
> <td>20</td>
> <td>47</td>
> <td>4.69</td>
> <td>4.41</td>
> </tr>
> <tr>
> <td rowspan="4">Massage</td>
> <td>Britt Solberg</td>
> <td>33</td>
> <td>63</td>
> <td>4.62</td>
> <td>5.38</td>
> </tr>
> <tr>
> <td>Jeneve Bager</td>
> <td>79</td>
> <td>68</td>
> <td>3.92</td>
> <td>4.25</td>
> </tr>
> <tr>
> <td>Gerda Jensen</td>
> <td>25</td>
> <td>58</td>
> <td>4.44</td>
> <td>4.63</td>
> </tr>
> <tr>
> <td>Kaya Solberg</td>
> <td>41</td>
> <td>61</td>
> <td>4.26</td>
> <td>4.70</td>
> </tr>
> <tr>
> <td rowspan="12">No</td>
> <td rowspan="4">Happy</td>
> <td>Vanessa Solberg</td>
> <td>38</td>
> <td>58</td>
> <td>5.06</td>
> <td>5.05</td>
> </tr>
> <tr>
> <td>Bronwyn Kimura</td>
> <td>32</td>
> <td>45</td>
> <td>4.91</td>
> <td>5.00</td>
> </tr>
> <tr>
> <td>Miyu Morris</td>
> <td>42</td>
> <td>68</td>
> <td>4.42</td>
> <td>4.46</td>
> </tr>
> <tr>
> <td>Berit Eklund</td>
> <td>65</td>
> <td>60</td>
> <td>4.83</td>
> <td>5.11</td>
> </tr>
> <tr>
> <td rowspan="4">Sad</td>
> <td>Louise Murphy</td>
> <td>24</td>
> <td>85</td>
> <td>4.64</td>
> <td>4.64</td>
> </tr>
> <tr>
> <td>Kelly White</td>
> <td>49</td>
> <td>61</td>
> <td>4.44</td>
> <td>4.29</td>
> </tr>
> <tr>
> <td>Chloe Regan</td>
> <td>22</td>
> <td>57</td>
> <td>5.09</td>
> <td>4.98</td>
> </tr>
> <tr>
> <td>Ayano Collins</td>
> <td>19</td>
> <td>64</td>
> <td>5.38</td>
> <td>4.97</td>
> </tr>
> <tr>
> <td rowspan="4">Massage</td>
> <td>Yui Moore</td>
> <td>28</td>
> <td>48</td>
> <td>4.99</td>
> <td>5.61</td>
> </tr>
> <tr>
> <td>Ayaka Price</td>
> <td>23</td>
> <td>61</td>
> <td>4.86</td>
> <td>5.16</td>
> </tr>
> <tr>
> <td>Ursula Lund</td>
> <td>77</td>
> <td>54</td>
> <td>4.57</td>
> <td>5.05</td>
> </tr>
> <tr>
> <td>Miho Connolly</td>
> <td>51</td>
> <td>59</td>
> <td>4.06</td>
> <td>4.60</td>
> </tr>
> </tbody>
> </table>
>
> <a id="dt-oxytocin"></a>
>
> We will look at the analysis of the emotional effects on oxytocin in later chapters. However, an initial question of interest is whether basal plasma oxytocin levels are related to age. For example, if there was an association then it may be important to consider how the design and analysis of the study might be affected by the ages of the subjects involved.
>
> ![Basal plasma oxytocin by age with sample mean](img/oxy-age-mean.svg)
>
> <span class="caption">Basal plasma oxytocin by age with sample mean</span>
>
> The figure above shows a scatter plot of oxytocin levels against age. The horizontal line is at the mean basal level, \\(\\overline{x} = 4.6\\) pg/mL, ignoring the age variable. This is one possible line to describe the relationship between the two variables, one where the prediction value never changes. In fact in [Chapter 5](ch05-averages.md#s-mean-pred) we saw that the sample mean did give the minimum sum of squared prediction errors for a single variable. Here that sum of squared errors is 2.915 pg\\(^2\\)/mL\\(^2\\).
>
> However knowing the age of the subjects gives us more information and it appears from the plot that there is a negative association between oxytocin and age, with older women tending to have lower mean levels of plasma oxytocin. The least-squares calculations gives the line
>
> \\[\\mbox{Basal} = 4.98 – 0.0097 \\; \\mbox{Age},\\]
>
> as shown in the figure below. The slope of this line suggests that for every year older, the mean plasma oxytocin level of women is around 0.01 pg/mL less.
>
> ![Basal plasma oxytocin by age with least-squares fit](img/oxy-age-reg.svg)
>
> <span class="caption">Basal plasma oxytocin by age with least-squares fit</span>
>
> The sum of squared prediction errors from this line is now 2.138 pg\\(^2\\)/mL\\(^2\\). This is better than 2.915 pg\\(^2\\)/mL\\(^2\\), so a prediction of basal oxytocin level will be more accurate if we know the age of the subject. It is not a whole lot better though — there is still a lot of variability in oxytocin that we cannot account for by knowing the age. We call this unexplained variability the **residual** variability in our model of oxytocin level based on age. In Chapter 18 we will look at how to compare the size of the slope with this residual variability to decide whether age is a significant predictor of oxytocin level.

### Influential Points

Correlation and least-squares fitting are both based on means and standard deviations, and so both are susceptible to outliers. There are two types of outliers now for regression. A point may have an unusual response value which will tend to inflate the estimate of residual variability. More significant here is a point with an unusual value for the horizontal variable.

![Basal plasma oxytocin by age with influential point](img/oxy-age-reg-outlier.svg)

<span class="caption">Basal plasma oxytocin by age with influential point</span>

As an example, in the oxytocin study Jeneve Bager was the oldest subject at 79 years of age. Suppose her basal measurement had been 5.40 pg/mL instead of the observed 3.92 pg/mL. The above figure shows the resulting relationship. The revised least-squares line is now

\\[\\mbox{Basal} = 4.76 – 0.0026 \\; \\mbox{Age}.\\]

A change to one observation out of 24 has dramatically changed the slope. While the general relationship is still negative the least-squares line is now almost horizontal. We call points like this **influential points** because of this effect.

The correlation has similarly been affected. For the original data the Pearson correlation between oxytocin level and age was \\(r = -0.5165\\), reasonably strong in reference to the examples [earlier in this chapter](#f-rs). With the change the correlation drops in strength to \\(r = -0.1351\\), even though the bulk of the relationship is unchanged.

The general solution in this case is to examine any influential points carefully. Consider the analysis with the points and without them and if there is an important difference in conclusions then investigate further. Here we could repeat the measurement of Jeneve’s basal level, for example.

We will also describe a more robust method for summarising association in [Chapter 24](ch24-nonparametric-methods.md#s-spearmans).

## Transforming Nonlinear Relationships

The relationship between dissolving time and temperature in the previous chapter looks like an exponential decay, given by

\\[y = a 10^{bx}, \\; \\mbox{ or } \\; y = a e^{bx}.\\]

We could actually use iterative algorithms to find the values of \\(a\\) and \\(b\\) that minimise the sum of squared prediction errors. However, since routines for linear regression are more readily available (even on standard scientific calculators) it is common practice to try and **transform** the nonlinear relationship into one that is linear.

Suppose we want to model dissolving time with the base 10 relationship \\(y = a 10^{bx}\\). If we take base 10 logarithms of both sides of this equation we get

\\[\\log(y) = \\log(a) + bx \\log(10).\\]

(If you are rusty with logarithms then see [the Appendix](appendix-02-mathematical-miscellany.md#s-logs) for some background.) Since \\(\\log(10) = 1\\) this is just

\\[\\log(y) = \\log(a) + bx.\\]

This is a linear relationship between \\(\\log(y)\\) and \\(x\\), with intercept \\(\\log(a)\\) and slope \\(b\\). Thus if we plot the logarithm of dissolving time against temperature we would hope to have a relationship closer to a straight line. The following figure shows this plot together with the least-squares line and indeed it is a good fit.

![Logarithm of dissolving time against temperature (C)](img/logtimetemp.svg)

<span class="caption">Logarithm of dissolving time against temperature (\\(^{\\circ}\\)C)</span>

The least-squares line is

\\[\\log(y) = 3.22 – 0.015x,\\]

so we estimate \\(b\\) by \\(-0.015\\) and \\(\\log(a)\\) by 3.22. This gives \\(a = 10^{3.22} = 1660\\), so our exponential model of dissolving time is

\\[y = 1660 \\times 10^{-0.015x}.\\]

The figure below shows the original data with this exponential fit.

![Dissolving time (s) against temperature (C) with exponential fit](img/unlogtimetemp.svg)

<span class="caption">Dissolving time (s) against temperature (\\(^{\\circ}\\)C) with exponential fit</span>

Least-squares fitting can also be used to model data with the power relationship

\\[y = ax^b.\\]

This model is also known as an **allometric scaling relationship**, and has an important role to play in biology. It can be turned into a linear relationship by taking logarithms of both sides. This transformation gives

\\[\\log(y) = \\log(ax^b) = \\log(a) + b\\log(x).\\]

This is a linear relationship between \\(\\log(y)\\) and \\(\\log(x)\\), with intercept \\(\\log(a)\\) and slope \\(b\\). As above we can fit a least-squares line to the relationship between \\(\\log(y)\\) and \\(\\log(x)\\) and then work backwards to get estimates for \\(a\\) and \\(b\\).

> [!IMPORTANT]
>
> **Summary**
>
> - The Pearson correlation coefficient, \\(r\\), is a measure of the strength and direction of a linear relationship.
> - The least-squares line is the line that minimises the sum of the squared prediction errors.
> - Least-squares lines are badly affected by influential points.
> - Certain nonlinear relationships can be transformed into linear relationships.

## Exercises

### Exercise 1 {#exercise-1}

Another tablet experiment looked at the effect of volume on the time taken for tablets to dissolve. This table shows the results from dissolving one tablet in a range of different volumes.

**Dissolving times (min) by volume (mL)**

|        |      |     |     |     |     |     |     |     |     |
|--------|------|-----|-----|-----|-----|-----|-----|-----|-----|
| Volume | 2    | 8   | 10  | 15  | 25  | 50  | 65  | 100 | 200 |
| Time   | 19.1 | 8.5 | 7.5 | 5.5 | 4.8 | 2.5 | 2.0 | 1.9 | 1.5 |

Make a scatter plot of the logarithm of dissolving time against volume for the data. Describe the relationship. How could a least-squares line be used to model the original relationship?

[Solution →](solutions-07.md#exercise-1)

### Exercise 2 {#exercise-2}

The figure below shows the relationship between forearm length and height for the data in [the survey data](ch01-variability.md#dt-survey) (with the unusual forearm value corrected). Based on the least-squares line drawn in the plot, estimate the forearm length of somebody who was 100 cm tall.

![Forearm length by height with least-squares fit](img/forearm-height-ls.svg)

<span class="caption">Forearm length by height with least-squares fit</span>

[Solution →](solutions-07.md#exercise-2)

### Exercise 3 {#exercise-3}

Daniel wanted to fit the relationship between a response variable, \\(y\\), and a predictor variable, \\(x\\), using a power model with \\(y=a x^b\\). He log-transformed the \\(x\\) and \\(y\\) values and fitted the least squares line

\\[\\log\_{10} y = 0.810 + 2.669 \\log\_{10} x.\\]

Based on this fit, what is the predicted response for the power model when \\(x=3\\)?

[Solution →](solutions-07.md#exercise-3)

### Exercise 4 {#exercise-4}

The correlation coefficient, \\(r\\), measures the strength and direction of a **linear** association. Draw a scatterplot that shows a strong **nonlinear** association but which would have a correlation close to 0.

[Solution →](solutions-07.md#exercise-4)

### Exercise 5 {#exercise-5}

Suppose you have a data set with just two points, \\((x\_1,y\_1)\\) and \\((x\_2,y\_2)\\). What will be the correlation coefficient, \\(r\\), for this data? Is it possible to choose two points such that \\(r = 0\\)?

[Solution →](solutions-07.md#exercise-5)
