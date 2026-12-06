# Solutions: Designing Studies

*Exercises for [Chapter 2: Designing Studies](ch02-designing-studies.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch02-designing-studies.md#exercise-1)</small>

Suppose the groups are A, B and C. There are many ways we could assign the 20 subjects randomly to these groups using Table 2.2. For example, suppose we want to have roughly equal groups, so perhaps 7 in A and B and 6 in C. Assign the digits 0-2 to A, 3-5 to B and 6-8 to C (and if 9 comes up we ignore it).

The first digit is 8 so we assign the first subject to C. The second digit is 7 so we assign the second to C, as we then also do with the third. The fourth digit is 2 and so we assign the fourth subject to A. Continuing on in this way we obtain the allocation:

<table>
<tbody>
<tr>
<td>Group</td>
<td colspan="7">Subject</td>
</tr>
<tr>
<td><strong>A</strong></td>
<td>4</td>
<td>8</td>
<td>15</td>
<td>16</td>
<td>18</td>
<td>19</td>
<td>20</td>
</tr>
<tr>
<td><strong>B</strong></td>
<td>6</td>
<td>7</td>
<td>10</td>
<td>11</td>
<td>13</td>
<td>14</td>
<td>17</td>
</tr>
<tr>
<td><strong>C</strong></td>
<td>1</td>
<td>2</td>
<td>3</td>
<td>5</td>
<td>9</td>
<td>12</td>
<td></td>
</tr>
</tbody>
</table>

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch02-designing-studies.md#exercise-2)</small>

The largest difference in means would occur if the 10 highest increases were allocated to the caffeine group, as in the following table:

|               |     |     |     |     |     |     |     |     |     |     |
|---------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Caffeine      | 10  | 12  | 15  | 16  | 16  | 17  | 20  | 21  | 22  | 27  |
| Caffeine-free | -9  | -2  | 4   | 4   | 5   | 5   | 6   | 6   | 7   | 7   |

This gives a mean increase of 17.6 bpm for the caffeine group and 3.3 bpm for the caffeine-free group, a difference of 14.3 bpm.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch02-designing-studies.md#exercise-3)</small>

1.  Let \\(\\mu\_M\\) and \\(\\mu\_F\\) be the mean weight of males and females, respectively, around this height. Alice is interested in testing\
    \\[H\_0: \\mu\_M = \\mu\_F \\mbox{ versus } H\_1: \\mu\_M \> \\mu\_F.\\]
2.  The observed means are\
    \\[\\overline{x}\_M = \\frac{226}{3} = 75.33,\\]\
    \\[\\overline{x}\_F = \\frac{215}{4} = 53.75,\\]\
    giving a mean difference of \\(\\overline{x}\_M - \\overline{x}\_F = 21.58\\) kg.
3.  If \\(H\_0\\) is true then there is no difference between males and females. The \\(P\\)-value is the probability of obtaining a difference as large as 21.58 simply by randomly allocating the male and female labels to the 7 observations. There are only\
    \\[{7 \\choose 4} = {7 \\choose 3} = 35\\]\
    ways of doing this allocation so we could calculate the exact \\(P\\)-value by working out the mean difference for each of these and seeing whether it is as large as 21.58 kg.Alternatively, we can look at the data and think about how many ways we could obtain a larger difference. In fact there is only one: if the 68 was female and the 70 was male we would obtain a larger mean difference, and no other allocation would give a larger difference. Thus, of the 35 possibilities, there are 2 ways of obtaining a difference as large as 21.58, the one we observed and this other one. The probability of obtaining a difference as large as 21.58 by chance is then\
    \\[\\frac{2}{35} = 0.057.\\]\
    This is fairly inconclusive evidence of a difference in mean weights.

## Exercise 4 {#exercise-4}

<small>[← Back to exercise](ch02-designing-studies.md#exercise-4)</small>

As with the previous exercise, we want to know how many of the

\\[{10 \\choose 5} = 252\\]

allocations of values to groups would give a mean difference as large as the one observed. The following table shows the original data but here we have put the values in order and indicated group membership below each value.

|      |      |      |      |      |      |      |      |      |      |
|------|------|------|------|------|------|------|------|------|------|
| 1045 | 1051 | 1182 | 1366 | 1444 | 1460 | 1568 | 1629 | 1739 | 1822 |
| D    | D    | D    | R    | D    | R    | R    | D    | R    | R    |

The sum of the values labelled R is 7955. Note that we will obtain a larger difference if sum in the Rested group is larger than this sum (since the total of all the values is fixed). The sum will be larger if some of the R labels were placed on higher values. We can extend the table by systematically working through all the ways of doing this:

|      |      |      |      |      |      |      |      |      |      |          |
|------|------|------|------|------|------|------|------|------|------|----------|
| 1045 | 1051 | 1182 | 1366 | 1444 | 1460 | 1568 | 1629 | 1739 | 1822 | **Sum**  |
| D    | D    | D    | R    | D    | R    | R    | D    | R    | R    | **7955** |
| D    | D    | D    | D    | R    | R    | R    | D    | R    | R    | **8033** |
| D    | D    | D    | R    | D    | R    | D    | R    | R    | R    | **8016** |
| D    | D    | D    | D    | R    | R    | D    | R    | R    | R    | **8094** |
| D    | D    | D    | R    | D    | D    | R    | R    | R    | R    | **8124** |
| D    | D    | D    | D    | R    | D    | R    | R    | R    | R    | **8202** |
| D    | D    | D    | D    | D    | R    | R    | R    | R    | R    | **8218** |
| D    | D    | D    | R    | R    | D    | D    | R    | R    | R    | **8000** |

So we have found 8 possible ways of obtaining a sum of 7955 or larger in the Rested group. If the group labels were allocated at random then the probability of obtaining a difference as large as observed is

\\[\\frac{8}{252} = 0.032.\\]

Although both groups seem to overestimate the duration, this \\(P\\)-value gives some evidence that the sleep-deprived subjects tend to give a lower estimate than the rested subjects.
