# Solutions: Conditional Probability

*Exercises for [Chapter 9: Conditional Probability](ch09-conditional-probability.md).*

## Exercise 1 {#exercise-1}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-1)</small>

Suppose \\(p\\) is the true proportion of students who have cheated on an exam. There are two ways a students could respond yes to the question, through being told to answer honestly or through being told to answer yes by the die. The total probability is

\\[\\pr{\\mbox{Yes}} = \\pr{\\mbox{1 or 2}} \\pr{\\mbox{Yes } \| \\mbox{ 1 or 2}} + \\pr{\\mbox{3 or 4}} \\pr{\\mbox{Yes } \| \\mbox{ 3 or 4}}.\\]

Now both of \\(\\pr{\\mbox{1 or 2}} = \\pr{\\mbox{3 or 4}} = \\frac{1}{3}\\). If they answer honestly then the probability they will say Yes is \\(p\\), so

\\[\\pr{\\mbox{Yes } \| \\mbox{ 1 or 2}} = p.\\]

If it comes up 3 or 4 then they always say yes, so

\\[\\pr{\\mbox{Yes } \| \\mbox{ 3 or 4}} = 1.\\]

Thus

\\[\\pr{\\mbox{Yes}} = \\frac{1}{3} \\times p + \\frac{1}{3} \\times 1 = \\frac{p + 1}{3}.\\]

We can estimate this probability using the sample proportion of students answering yes, \\(\\frac{33}{60} = 0.55\\). That is,

\\[\\frac{p + 1}{3} \\approx 0.55 \\Rightarrow p \\approx 3 \\times 0.55 - 1 = 0.65.\\]

Thus we estimate that the true proportion of students who have cheated on an exam is about 65%.

## Exercise 2 {#exercise-2}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-2)</small>

Consider the suggestion of using a deck of cards to establish anonymity. With a regular deck we could use red cards to indicate that they should answer truthfully and black cards to always answer yes. Following the structure from the previous exercise, we have

\\[\\pr{\\mbox{Yes}} = \\pr{\\mbox{Red}} \\pr{\\mbox{Yes } \| \\mbox{ Red}} + \\pr{\\mbox{Black}} \\pr{\\mbox{Yes } \| \\mbox{ Black}}.\\]

Suppose \\(p\\) is the true proportion of respondents who would say yes to the question of interest. Then

\\[\\pr{\\mbox{Yes}} = \\frac{1}{2} \\times p + \\frac{1}{2} \\times 1 = \\frac{p + 1}{2}.\\]

While this is a simple method to use it is of course the case that anyone who says no must be truthfully saying no. This may not be such an issue if only a yes response was considered sensitive.

## Exercise 3 {#exercise-3}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-3)</small>

The probability that someone tests positive for cervical cancer is made up of two groups, the people with cervical cancer and those without cervical cancer. That is,

\begin{align\*}

\pr{\mbox{Positive}} & = \pr{\mbox{Cancer}} \pr{\mbox{Positive } \| \mbox{ Cancer}} \\\\

& + \pr{\mbox{No Cancer}} \pr{\mbox{Positive } \| \mbox{ No Cancer}}.

\end{align\*}

From the information given we have

\\[\\pr{\\mbox{Cancer}} \\pr{\\mbox{Positive } \| \\mbox{ Cancer}} = 0.086 \\times 0.927 = 0.07972.\\]

That is, 7.972% of the population group will have cervical cancer \emph{and} will test positive.

Based on the specificity, the probability of a positive result for someone without cervical cancer is \\(1 - 0.854 = 0.146\\). The proportion of the population without the cancer is \\(1 - 0.086 = 0.914\\), so we have

\\[\\pr{\\mbox{No Cancer}} \\pr{\\mbox{Positive } \| \\mbox{ No Cancer}} = 0.914 \\times 0.146 = 0.13344.\\]

So 13.344% of the population group will not have cervical cancer \emph{and} will test positive.

The total proportion who would test positive is thus

\\[0.07972 + 0.13344 = 0.21316.\\]

The proportion of this total who actually have the cancer is

\\[\\frac{0.07972}{0.21316} = 0.37399.\\]

Thus if someone tests positive for cervical cancer there is only a 37% chance that they actually do have the disease.

## Exercise 5 {#exercise-5}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-5)</small>

This is an interesting question since the game between Alice and Victor could go on forever! Suppose \\(p\\) is the overall probability of Alice winning the game from the initial setup and consider the possible outcomes of the first turn. This is similar to the tree diagram in Figure 9.1 and we could write

\\[p = \\pr{\\mbox{Alice}} \\pr{\\mbox{Alice wins } \| \\mbox{ Alice}} + \\pr{\\mbox{Victor}} \\pr{\\mbox{Alice wins } \| \\mbox{ Victor}}.\\]

Alice goes first and there is a 0.65 probability that she will pick an Alice ball. If she does then the probability of winning is 1 since she wins straight away, so that

\\[\\pr{\\mbox{Alice}} \\pr{\\mbox{Alice wins } \| \\mbox{ Alice}} = 0.65 \\times 1 = 0.65.\\]

If Alice draws a Victor ball instead then Victor gets a turn, with \\(\\pr{\\mbox{Victor}} = 0.35\\). To complete the formula for \\(p\\) we just need the probability that Alice will win if Victor has a turn, but what is this value? Victor has similar options to Alice's turn. If Victor gets a Victor ball, with probability 0.35, then the game is over and Alice has lost, so the probability of winning is 0. With probability 0.65 however the game continues and it is Alice's turn again.

If Alice has a second turn, what is her probability of winning? Everything is the same as at the start of her first turn -- the balls have been returned each time and shaken again -- so this probability is just \\(p\\). Thus if Victor has his turn then the probability of Alice winning is

\\[\\pr{\\mbox{Alice wins } \| \\mbox{ Victor}} = 0.35 \\times 0 + 0.65 \\times p.\\]

We can now complete the original expression for \\(p\\), finding

\\[p = 0.65 \\times 1 + 0.35 \\times (0.35 \\times 0 + 0.65 \\times p) = 0.65 + 0.2275p.\\]

This now has \\(p\\) on both sides so we have to solve to find

\\[(1 - 0.2275)p = 0.7725p = 0.65,\\]

so \\(p = \\frac{0.65}{0.7725} = 0.8414\\). Thus the probability that Alice wins is around 84%, reflecting the advantage she has in going first.

## Exercise 6 {#exercise-6}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-6)</small>

If the compound is not effective then the probability of \emph{not} finding evidence at the 5% level is 0.95. Assuming independence, the probability that none of the teams find evidence is

\\[0.95 \\times 0.95 \\times \\cdots \\times 0.95 = 0.95^{12} = 0.540,\\]

so there is a \\(1 - 0.540 = 0.460\\) probability that at least one team will find evidence at the 5% level.

This issue is discussed further in Chapter 20.

## Exercise 7 {#exercise-7}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-7)</small>

Suppose \\(p\\) is the true proportion of students who would answer yes to the question of interest. That is, \\(\\pr{\\mbox{Yes } \| \\mbox{ Truth}} = p\\). If asked to answer the opposite of the truth then the probability of answering yes is \\(1-p\\), the proportion of students who would say no to the question. That is, \\(\\pr{\\mbox{Yes } \| \\mbox{ Opposite}} = 1-p\\).

Based on the coin toss description, we have \\(\\pr{\\mbox{Truth}} = \\frac{1}{4}\\) and \\(\\pr{\\mbox{Opposite}} = \\frac{3}{4}\\). Combining these gives

\\[\\pr{\\mbox{Yes}} = \\frac{1}{4} p + \\frac{3}{4}(1-p) = \\frac{3}{4} - \\frac{1}{2}p.\\]

We can estimate this probability using the sample proportion of students answering yes, \\(\\frac{114}{200} = 0.57\\). That is,

\\[\\frac{3}{4} - \\frac{1}{2}p \\approx 0.57 \\; \\Rightarrow \\; p \\approx 2 \\times (0.75 - 0.57) = 0.36.\\]

Thus we estimate that the true proportion of students who would seriously consider an abortion is about 36%.

## Exercise 8 {#exercise-8}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-8)</small>

Replacing \\(\\frac{1}{4}\\) by \\(\\theta\\) in the previous exercise gives the equation for \\(p\\) as

\\[\\pr{\\mbox{Yes}} = \\theta p + (1 - \\theta)(1-p) = (2\\theta - 1)p + (1 - \\theta).\\]

If our sample proportion is \\(\\hat{q}\\) then we estimate \\(p\\) by solving

\\[(2\\theta - 1)p + (1 - \\theta) = \\hat{q}.\\]

This gives

\\[p = \\frac{\\hat{q} - 1 + \\theta}{2\\theta - 1},\\]

which has no solution if \\(\\theta = \\frac{1}{2}\\) since the denominator would be 0.

## Exercise 9 {#exercise-9}

<small>[← Back to exercise](ch09-conditional-probability.md#exercise-9)</small>

Although it is based on randomized response, this is really a question about diagnostic testing: if someone tests positive (says yes to the randomized response question), what is the probability they have the "disease" (has used marijuana)?

Suppose a subject has used marijuana. Half the time they would be asked to answer truthfully and so they would say yes. A quarter of the time they will say yes by the coin tosses, so together

\\[\\pr{\\mbox{Yes } \| \\mbox{ Marijuana}} = \\frac{1}{2} \\times 1 + \\frac{1}{2} \\times \\frac{1}{2} = \\frac{3}{4}.\\]

Similarly, suppose a subject has not used marijuana. Now half the time they would be asked to answer truthfully and so will not say yes, with a quarter saying yes again by chance, so we have

\\[\\pr{\\mbox{Yes } \| \\mbox{ No Marijuana}} = \\frac{1}{2} \\times 0 + \\frac{1}{2} \\times \\frac{1}{2} = \\frac{1}{4}.\\]

Now \\(\\pr{\\mbox{Marijuana}} = p\\) so

\\[\\pr{\\mbox{Yes and Marijuana}} = \\pr{\\mbox{Marijuana}} \\pr{\\mbox{Yes } \| \\mbox{ Marijuana}} = \\frac{3p}{4},\\]

while \\(\\pr{\\mbox{No Marijuana}} = 1-p\\) so

\\[\\pr{\\mbox{Yes and No Marijuana}} = \\pr{\\mbox{No Marijuana}} \\pr{\\mbox{Yes } \| \\mbox{ No Marijuana}} = \\frac{1-p}{4}.\\]

Together

\\[\\pr{\\mbox{Yes}} = \\frac{3p}{4} + \\frac{1-p}{4} = \\frac{2p+1}{4}.\\]

Finally, we want

\\[\\pr{\\mbox{Marijuana } \| \\mbox{ Yes}} = \\frac{\\pr{\\mbox{Yes and Marijuana}}}{\\pr{\\mbox{Yes}}} = \\frac{3p}{2p+1}.\\]

So if a person answers yes then the probability they have used marijuana is \\(\\frac{3p}{2p+1}\\).

Note that you can check this works by considering the extreme values for \\(p\\). If \\(p=0\\), so that nobody has used marijuana, then this probability is 0, as expected. If \\(p = 1\\), so that everybody has, then this probability is also 1.
