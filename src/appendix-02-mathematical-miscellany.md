# Appendix B: Mathematical Miscellany

This appendix gives a little background on some of the functions used in statistics, as well as “computing formulas” for some of the statistics we have used.

## Logarithms {#s-logs}

The **logarithm** of \\(x\\) to the base \\(b\\) is the number \\(y\\) such that \\(b^y = x\\), and is denoted by \\(\\log\_b (x)\\). For example, \\(\\log\_{10}(100) = 2\\) and \\(\\log\_{2}(0.25) = -2\\).

Logarithms obey some simple rules, all of which have been used several times in this book. The first rule,

\\[\\log\_b (xy) = \\log\_b (x) + \\log\_b (y),\\]

says that the logarithm of a product is the *sum* of the logarithms. That is, logarithms turn multiplication into addition. Similarly,

\\[\\log\_b (x/y) = \\log\_b (x) – \\log\_b (y),\\]

so the logarithm of a ratio is the difference of the logarithms. From these rules it is not hard to see that logarithms turn powers into multiplication, so that

\\[\\log\_b (x^y) = y \\log\_b (x).\\]

Sometimes you might want to a logarithm to the base \\(c\\) but your calculator can only give values for base \\(b\\). In this case, the change of base formula

\\[\\log\_c (x) = \\frac{\\log\_b(x)}{\\log\_b(c)}\\]

can be used. For example, \\(\\log\_2(16) = \\log\_{10}(16)/\\log\_{10}(2) = 1.204/0.301 = 4\\).

In many of our applications of logarithms, we work with these formulas to find a value \\(y\\) for \\(\\log\_{b}(x)\\). We are usually interested in the value \\(x\\), rather than its logarithm, and we can find it simply by calculating \\(x = b^y\\).

### Natural Logarithms

Two popular bases for logarithms are 10 and \\(e\\). Base 10 is useful since it is directly related to our decimal number system. For example, if someone tells you the \\(\\log\_{10}\\) of a number is 2.1 then you know the number is a bit more than 100. We’ll also see how to exploit this relationship below when using logarithm tables.

Base \\(e\\) logarithms, known as **natural** logarithms, are very important in mathematics because of a fundamental role they play in calculus. The natural logarithm of \\(x\\), written as \\(\\log\_{e}(x)\\) or \\(\\ln(x)\\), is defined as the area under the hyperbola \\(y = \\frac{1}{x}\\) between 1 and \\(x\\), and \\(e\\) is defined to be the number such that the area between 1 and \\(e\\) is 1. It is amazing that this definition of logarithms, involving the area under a curve, matches up with the notion of logarithms in terms of powers given above.

The inverse of the natural logarithm function, the function that gives the \\(x\\) value such that the area under the hyperbola between 1 and \\(x\\) is \\(y\\), is called the **exponential function**, written \\(\\exp(y)\\) or \\(e^y\\). There is a simple formula for \\(\\exp(y)\\),

\\[\\exp(y) = 1 + \\frac{y}{1!} + \\frac{y^2}{2!} + \\frac{y^3}{3!} + \\frac{y^4}{4!} + \\cdots,\\]

though you have to keep summing to infinity to get the exact answer. The exponential function has some remarkable properties, such as being its own derivative, which make it a fundamental part of mathematical modelling.

For this reason, the number \\(e\\) is a very important constant, second only to \\(\\pi\\) in fame. Like \\(\\pi\\), the area of the unit circle, \\(e\\) is **irrational** and **transcendental**. (An irrational number is one that cannot be written as a ratio of whole numbers while a transcendental number is one that cannot be expressed as the solution of an equation involving \\(x\\) and powers of \\(x\\) (Newman, 1997; Niven, Zuckerman, & Montgomery, 1991). For example, \\(\\sqrt{2}\\) is irrational but is not transcendental, since it is the solution of \\(x^2 = 2\\).) Using the above formula for \\(\\exp(y)\\) we have that

\\[e = \\exp(1) = 1 + 1 + \\frac{1}{2!} + \\frac{1}{3!}+ \\frac{1}{4!} + \\cdots.\\]

The table below gives the value of \\(e\\) obtained by adding up the first 739 terms of this infinite sum.

**1800 decimal places of \\(e\\)**

|         |       |       |       |       |       |       |       |       |       |       |       |
|---------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| 2.71828 | 18284 | 59045 | 23536 | 02874 | 71352 | 66249 | 77572 | 47093 | 69995 | 95749 | 66967 |
| 62772   | 40766 | 30353 | 54759 | 45713 | 82178 | 52516 | 64274 | 27466 | 39193 | 20030 | 59921 |
| 81741   | 35966 | 29043 | 57290 | 03342 | 95260 | 59563 | 07381 | 32328 | 62794 | 34907 | 63233 |
| 82988   | 07531 | 95251 | 01901 | 15738 | 34187 | 93070 | 21540 | 89149 | 93488 | 41675 | 09244 |
| 76146   | 06680 | 82264 | 80016 | 84774 | 11853 | 74234 | 54424 | 37107 | 53907 | 77449 | 92069 |
| 55170   | 27618 | 38606 | 26133 | 13845 | 83000 | 75204 | 49338 | 26560 | 29760 | 67371 | 13200 |
| 70932   | 87091 | 27443 | 74704 | 72306 | 96977 | 20931 | 01416 | 92836 | 81902 | 55151 | 08657 |
| 46377   | 21112 | 52389 | 78442 | 50569 | 53696 | 77078 | 54499 | 69967 | 94686 | 44549 | 05987 |
| 93163   | 68892 | 30098 | 79312 | 77361 | 78215 | 42499 | 92295 | 76351 | 48220 | 82698 | 95193 |
| 66803   | 31825 | 28869 | 39849 | 64651 | 05820 | 93923 | 98294 | 88793 | 32036 | 25094 | 43117 |
| 30123   | 81970 | 68416 | 14039 | 70198 | 37679 | 32068 | 32823 | 76464 | 80429 | 53118 | 02328 |
| 78250   | 98194 | 55815 | 30175 | 67173 | 61332 | 06981 | 12509 | 96181 | 88159 | 30416 | 90351 |
| 59888   | 85193 | 45807 | 27386 | 67385 | 89422 | 87922 | 84998 | 92086 | 80582 | 57492 | 79610 |
| 48419   | 84443 | 63463 | 24496 | 84875 | 60233 | 62482 | 70419 | 78623 | 20900 | 21609 | 90235 |
| 30436   | 99418 | 49146 | 31409 | 34317 | 38143 | 64054 | 62531 | 52096 | 18369 | 08887 | 07016 |
| 76839   | 64243 | 78140 | 59271 | 45635 | 49061 | 30310 | 72085 | 10383 | 75051 | 01157 | 47704 |
| 17189   | 86106 | 87396 | 96552 | 12671 | 54688 | 95703 | 50354 | 02123 | 40784 | 98193 | 34321 |
| 06817   | 01210 | 05627 | 88023 | 51930 | 33224 | 74501 | 58539 | 04730 | 41995 | 77770 | 93503 |
| 66041   | 69973 | 29725 | 08868 | 76966 | 40355 | 57071 | 62268 | 44716 | 25607 | 98826 | 51787 |
| 13419   | 51246 | 65201 | 03059 | 21236 | 67719 | 43252 | 78675 | 39855 | 89448 | 96970 | 96409 |
| 75459   | 18569 | 56380 | 23637 | 01621 | 12047 | 74272 | 28364 | 89613 | 42251 | 64450 | 78182 |
| 44235   | 29486 | 36372 | 14174 | 02388 | 93441 | 24796 | 35743 | 70263 | 75529 | 44483 | 37998 |
| 01612   | 54922 | 78509 | 25778 | 25620 | 92622 | 64832 | 62779 | 33386 | 56648 | 16277 | 25164 |
| 01910   | 59004 | 91644 | 99828 | 93150 | 56604 | 72580 | 27786 | 31864 | 15519 | 56532 | 44258 |
| 69829   | 46959 | 30801 | 91529 | 87211 | 72556 | 34754 | 63964 | 47910 | 14590 | 40905 | 86298 |
| 49679   | 12874 | 06870 | 50489 | 58586 | 71747 | 98546 | 67757 | 57320 | 56812 | 88459 | 20541 |
| 33405   | 39220 | 00113 | 78630 | 09455 | 60688 | 16674 | 00169 | 84205 | 58040 | 33637 | 95376 |
| 45203   | 04024 | 32256 | 61352 | 78369 | 51177 | 88386 | 38744 | 39662 | 53224 | 98506 | 54995 |
| 88623   | 42818 | 99707 | 73327 | 61717 | 83928 | 03494 | 65014 | 34558 | 89707 | 19425 | 86398 |
| 77275   | 47109 | 62953 | 74152 | 11151 | 36835 | 06275 | 26023 | 26484 | 72870 | 39207 | 64310 |

<a id="t-e"></a>

For most of the transformations in this book, it does not matter which logarithm base you use. Typically 10 is used, since it is easy to interpret, unless there is a mathematical reason for using base \\(e\\). Unless otherwise specified, \\(\\log(x)\\) will be used for \\(\\log\_{10}(x)\\) and \\(\\ln(x)\\) will be used for \\(\\log\_e(x)\\).

### Log Tables

In the days before calculators, logarithms and their properties were an important part of life through logarithm tables and slide rules. The reason for this is that it is fairly easy to add two numbers together but it is usually harder to multiply two numbers, particularly when they are large. Since logarithms turn multiplication into addition they can be used to convert the harder problem into the easier problem.

The [next table](#dt-log10) gives a small table of logarithms to the base 10. Suppose we want to multiply 69 times 242. The table only gives logs for numbers between 1 and 10, but using our rules we can find

\\[\\log\_{10} (69) = \\log\_{10}(10 \\times 6.9) = \\log\_{10}(10) + \\log\_{10}(6.9) = 1 + 0.839 = 1.839.\\]

In general, you simply move the decimal point to the left and add 1 to your log for each step (since these are base 10). Similarly, \\(\\log\_{10}(242) = 2.384\\) since the table gives \\(\\log\_{10}(2.42) = 0.384\\). Together we find that

\\[\\log\_{10}(69 \\times 242) = \\log\_{10}(69) + \\log\_{10}(242) = 1.839 + 2.384 = 4.223.\\]

We can use [the log table](#dt-log10) in reverse to find that \\(10^{0.223} = 1.67\\). Thus

\\[10^{4.223} = 10^4 \\times 10^{0.223} \\simeq 10000 \\times 1.67 = 16700.\\]

Hence our value for 69 times 242 is 16700. The real value is 16698, so this is not too bad, limited in accuracy by having tables with only 3 digits.

To calculate 69 divided by 242, we use

\\[\\log\_{10}(69/242) = \\log\_{10}(69) – \\log\_{10}(242) = 1.839 – 2.384 = -0.545.\\]

Now \\(-0.545 = -1 + 0.455\\). Using [the log table](#dt-log10) in reverse gives \\(10^{0.455} = 2.85\\), so

\\[\\frac{69}{240} = 10^{-1} \\times 10^{0.455} = 0.1 \\times 2.85 = 0.285.\\]

The correct answer is 0.2851.

As a final example, suppose you wanted to find \\(0.0365^5\\). [The log table](#dt-log10) gives \\(\\log\_{10}(3.65) = 0.562\\) so

\\[\\log\_{10}(0.0365^5) = 5 \\log\_{10}(0.0365) = 5(-2 + 0.562) = 5 \\times -1.438 = -7.190.\\]

This is \\(-8 + 0.810\\) and using the table below in reverse gives \\(10^{0.810} = 6.455\\) (averaging the two values, 6.45 and 6.46, that give 0.810 in the table). Thus

\\[0.0365^5 = 6.455 \\times 10^{-8} = 0.00000006455.\\]

**Logarithms**

| \\(x\\) | 0     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| 1.0        | 0.000 | 0.004 | 0.009 | 0.013 | 0.017 | 0.021 | 0.025 | 0.029 | 0.033 | 0.037 |
| 1.1        | 0.041 | 0.045 | 0.049 | 0.053 | 0.057 | 0.061 | 0.064 | 0.068 | 0.072 | 0.076 |
| 1.2        | 0.079 | 0.083 | 0.086 | 0.090 | 0.093 | 0.097 | 0.100 | 0.104 | 0.107 | 0.111 |
| 1.3        | 0.114 | 0.117 | 0.121 | 0.124 | 0.127 | 0.130 | 0.134 | 0.137 | 0.140 | 0.143 |
| 1.4        | 0.146 | 0.149 | 0.152 | 0.155 | 0.158 | 0.161 | 0.164 | 0.167 | 0.170 | 0.173 |
| 1.5        | 0.176 | 0.179 | 0.182 | 0.185 | 0.188 | 0.190 | 0.193 | 0.196 | 0.199 | 0.201 |
| 1.6        | 0.204 | 0.207 | 0.210 | 0.212 | 0.215 | 0.217 | 0.220 | 0.223 | 0.225 | 0.228 |
| 1.7        | 0.230 | 0.233 | 0.236 | 0.238 | 0.241 | 0.243 | 0.246 | 0.248 | 0.250 | 0.253 |
| 1.8        | 0.255 | 0.258 | 0.260 | 0.262 | 0.265 | 0.267 | 0.270 | 0.272 | 0.274 | 0.276 |
| 1.9        | 0.279 | 0.281 | 0.283 | 0.286 | 0.288 | 0.290 | 0.292 | 0.294 | 0.297 | 0.299 |
| 2.0        | 0.301 | 0.303 | 0.305 | 0.307 | 0.310 | 0.312 | 0.314 | 0.316 | 0.318 | 0.320 |
| 2.1        | 0.322 | 0.324 | 0.326 | 0.328 | 0.330 | 0.332 | 0.334 | 0.336 | 0.338 | 0.340 |
| 2.2        | 0.342 | 0.344 | 0.346 | 0.348 | 0.350 | 0.352 | 0.354 | 0.356 | 0.358 | 0.360 |
| 2.3        | 0.362 | 0.364 | 0.365 | 0.367 | 0.369 | 0.371 | 0.373 | 0.375 | 0.377 | 0.378 |
| 2.4        | 0.380 | 0.382 | 0.384 | 0.386 | 0.387 | 0.389 | 0.391 | 0.393 | 0.394 | 0.396 |
| 2.5        | 0.398 | 0.400 | 0.401 | 0.403 | 0.405 | 0.407 | 0.408 | 0.410 | 0.412 | 0.413 |
| 2.6        | 0.415 | 0.417 | 0.418 | 0.420 | 0.422 | 0.423 | 0.425 | 0.427 | 0.428 | 0.430 |
| 2.7        | 0.431 | 0.433 | 0.435 | 0.436 | 0.438 | 0.439 | 0.441 | 0.442 | 0.444 | 0.446 |
| 2.8        | 0.447 | 0.449 | 0.450 | 0.452 | 0.453 | 0.455 | 0.456 | 0.458 | 0.459 | 0.461 |
| 2.9        | 0.462 | 0.464 | 0.465 | 0.467 | 0.468 | 0.470 | 0.471 | 0.473 | 0.474 | 0.476 |
| 3.0        | 0.477 | 0.479 | 0.480 | 0.481 | 0.483 | 0.484 | 0.486 | 0.487 | 0.489 | 0.490 |
| 3.1        | 0.491 | 0.493 | 0.494 | 0.496 | 0.497 | 0.498 | 0.500 | 0.501 | 0.502 | 0.504 |
| 3.2        | 0.505 | 0.507 | 0.508 | 0.509 | 0.511 | 0.512 | 0.513 | 0.515 | 0.516 | 0.517 |
| 3.3        | 0.519 | 0.520 | 0.521 | 0.522 | 0.524 | 0.525 | 0.526 | 0.528 | 0.529 | 0.530 |
| 3.4        | 0.531 | 0.533 | 0.534 | 0.535 | 0.537 | 0.538 | 0.539 | 0.540 | 0.542 | 0.543 |
| 3.5        | 0.544 | 0.545 | 0.547 | 0.548 | 0.549 | 0.550 | 0.551 | 0.553 | 0.554 | 0.555 |
| 3.6        | 0.556 | 0.558 | 0.559 | 0.560 | 0.561 | 0.562 | 0.563 | 0.565 | 0.566 | 0.567 |
| 3.7        | 0.568 | 0.569 | 0.571 | 0.572 | 0.573 | 0.574 | 0.575 | 0.576 | 0.577 | 0.579 |
| 3.8        | 0.580 | 0.581 | 0.582 | 0.583 | 0.584 | 0.585 | 0.587 | 0.588 | 0.589 | 0.590 |
| 3.9        | 0.591 | 0.592 | 0.593 | 0.594 | 0.595 | 0.597 | 0.598 | 0.599 | 0.600 | 0.601 |
| 4.0        | 0.602 | 0.603 | 0.604 | 0.605 | 0.606 | 0.607 | 0.609 | 0.610 | 0.611 | 0.612 |
| 4.1        | 0.613 | 0.614 | 0.615 | 0.616 | 0.617 | 0.618 | 0.619 | 0.620 | 0.621 | 0.622 |
| 4.2        | 0.623 | 0.624 | 0.625 | 0.626 | 0.627 | 0.628 | 0.629 | 0.630 | 0.631 | 0.632 |
| 4.3        | 0.633 | 0.634 | 0.635 | 0.636 | 0.637 | 0.638 | 0.639 | 0.640 | 0.641 | 0.642 |
| 4.4        | 0.643 | 0.644 | 0.645 | 0.646 | 0.647 | 0.648 | 0.649 | 0.650 | 0.651 | 0.652 |
| 4.5        | 0.653 | 0.654 | 0.655 | 0.656 | 0.657 | 0.658 | 0.659 | 0.660 | 0.661 | 0.662 |
| 4.6        | 0.663 | 0.664 | 0.665 | 0.666 | 0.667 | 0.667 | 0.668 | 0.669 | 0.670 | 0.671 |
| 4.7        | 0.672 | 0.673 | 0.674 | 0.675 | 0.676 | 0.677 | 0.678 | 0.679 | 0.679 | 0.680 |
| 4.8        | 0.681 | 0.682 | 0.683 | 0.684 | 0.685 | 0.686 | 0.687 | 0.688 | 0.688 | 0.689 |
| 4.9        | 0.690 | 0.691 | 0.692 | 0.693 | 0.694 | 0.695 | 0.695 | 0.696 | 0.697 | 0.698 |
| 5.0        | 0.699 | 0.700 | 0.701 | 0.702 | 0.702 | 0.703 | 0.704 | 0.705 | 0.706 | 0.707 |
| 5.1        | 0.708 | 0.708 | 0.709 | 0.710 | 0.711 | 0.712 | 0.713 | 0.713 | 0.714 | 0.715 |
| 5.2        | 0.716 | 0.717 | 0.718 | 0.719 | 0.719 | 0.720 | 0.721 | 0.722 | 0.723 | 0.723 |
| 5.3        | 0.724 | 0.725 | 0.726 | 0.727 | 0.728 | 0.728 | 0.729 | 0.730 | 0.731 | 0.732 |
| 5.4        | 0.732 | 0.733 | 0.734 | 0.735 | 0.736 | 0.736 | 0.737 | 0.738 | 0.739 | 0.740 |
| 5.5        | 0.740 | 0.741 | 0.742 | 0.743 | 0.744 | 0.744 | 0.745 | 0.746 | 0.747 | 0.747 |
| 5.6        | 0.748 | 0.749 | 0.750 | 0.751 | 0.751 | 0.752 | 0.753 | 0.754 | 0.754 | 0.755 |
| 5.7        | 0.756 | 0.757 | 0.757 | 0.758 | 0.759 | 0.760 | 0.760 | 0.761 | 0.762 | 0.763 |
| 5.8        | 0.763 | 0.764 | 0.765 | 0.766 | 0.766 | 0.767 | 0.768 | 0.769 | 0.769 | 0.770 |
| 5.9        | 0.771 | 0.772 | 0.772 | 0.773 | 0.774 | 0.775 | 0.775 | 0.776 | 0.777 | 0.777 |
| 6.0        | 0.778 | 0.779 | 0.780 | 0.780 | 0.781 | 0.782 | 0.782 | 0.783 | 0.784 | 0.785 |
| 6.1        | 0.785 | 0.786 | 0.787 | 0.787 | 0.788 | 0.789 | 0.790 | 0.790 | 0.791 | 0.792 |
| 6.2        | 0.792 | 0.793 | 0.794 | 0.794 | 0.795 | 0.796 | 0.797 | 0.797 | 0.798 | 0.799 |
| 6.3        | 0.799 | 0.800 | 0.801 | 0.801 | 0.802 | 0.803 | 0.803 | 0.804 | 0.805 | 0.806 |
| 6.4        | 0.806 | 0.807 | 0.808 | 0.808 | 0.809 | 0.810 | 0.810 | 0.811 | 0.812 | 0.812 |
| 6.5        | 0.813 | 0.814 | 0.814 | 0.815 | 0.816 | 0.816 | 0.817 | 0.818 | 0.818 | 0.819 |
| 6.6        | 0.820 | 0.820 | 0.821 | 0.822 | 0.822 | 0.823 | 0.823 | 0.824 | 0.825 | 0.825 |
| 6.7        | 0.826 | 0.827 | 0.827 | 0.828 | 0.829 | 0.829 | 0.830 | 0.831 | 0.831 | 0.832 |
| 6.8        | 0.833 | 0.833 | 0.834 | 0.834 | 0.835 | 0.836 | 0.836 | 0.837 | 0.838 | 0.838 |
| 6.9        | 0.839 | 0.839 | 0.840 | 0.841 | 0.841 | 0.842 | 0.843 | 0.843 | 0.844 | 0.844 |
| 7.0        | 0.845 | 0.846 | 0.846 | 0.847 | 0.848 | 0.848 | 0.849 | 0.849 | 0.850 | 0.851 |
| 7.1        | 0.851 | 0.852 | 0.852 | 0.853 | 0.854 | 0.854 | 0.855 | 0.856 | 0.856 | 0.857 |
| 7.2        | 0.857 | 0.858 | 0.859 | 0.859 | 0.860 | 0.860 | 0.861 | 0.862 | 0.862 | 0.863 |
| 7.3        | 0.863 | 0.864 | 0.865 | 0.865 | 0.866 | 0.866 | 0.867 | 0.867 | 0.868 | 0.869 |
| 7.4        | 0.869 | 0.870 | 0.870 | 0.871 | 0.872 | 0.872 | 0.873 | 0.873 | 0.874 | 0.874 |
| 7.5        | 0.875 | 0.876 | 0.876 | 0.877 | 0.877 | 0.878 | 0.879 | 0.879 | 0.880 | 0.880 |
| 7.6        | 0.881 | 0.881 | 0.882 | 0.883 | 0.883 | 0.884 | 0.884 | 0.885 | 0.885 | 0.886 |
| 7.7        | 0.886 | 0.887 | 0.888 | 0.888 | 0.889 | 0.889 | 0.890 | 0.890 | 0.891 | 0.892 |
| 7.8        | 0.892 | 0.893 | 0.893 | 0.894 | 0.894 | 0.895 | 0.895 | 0.896 | 0.897 | 0.897 |
| 7.9        | 0.898 | 0.898 | 0.899 | 0.899 | 0.900 | 0.900 | 0.901 | 0.901 | 0.902 | 0.903 |
| 8.0        | 0.903 | 0.904 | 0.904 | 0.905 | 0.905 | 0.906 | 0.906 | 0.907 | 0.907 | 0.908 |
| 8.1        | 0.908 | 0.909 | 0.910 | 0.910 | 0.911 | 0.911 | 0.912 | 0.912 | 0.913 | 0.913 |
| 8.2        | 0.914 | 0.914 | 0.915 | 0.915 | 0.916 | 0.916 | 0.917 | 0.918 | 0.918 | 0.919 |
| 8.3        | 0.919 | 0.920 | 0.920 | 0.921 | 0.921 | 0.922 | 0.922 | 0.923 | 0.923 | 0.924 |
| 8.4        | 0.924 | 0.925 | 0.925 | 0.926 | 0.926 | 0.927 | 0.927 | 0.928 | 0.928 | 0.929 |
| 8.5        | 0.929 | 0.930 | 0.930 | 0.931 | 0.931 | 0.932 | 0.932 | 0.933 | 0.933 | 0.934 |
| 8.6        | 0.934 | 0.935 | 0.936 | 0.936 | 0.937 | 0.937 | 0.938 | 0.938 | 0.939 | 0.939 |
| 8.7        | 0.940 | 0.940 | 0.941 | 0.941 | 0.942 | 0.942 | 0.943 | 0.943 | 0.943 | 0.944 |
| 8.8        | 0.944 | 0.945 | 0.945 | 0.946 | 0.946 | 0.947 | 0.947 | 0.948 | 0.948 | 0.949 |
| 8.9        | 0.949 | 0.950 | 0.950 | 0.951 | 0.951 | 0.952 | 0.952 | 0.953 | 0.953 | 0.954 |
| 9.0        | 0.954 | 0.955 | 0.955 | 0.956 | 0.956 | 0.957 | 0.957 | 0.958 | 0.958 | 0.959 |
| 9.1        | 0.959 | 0.960 | 0.960 | 0.960 | 0.961 | 0.961 | 0.962 | 0.962 | 0.963 | 0.963 |
| 9.2        | 0.964 | 0.964 | 0.965 | 0.965 | 0.966 | 0.966 | 0.967 | 0.967 | 0.968 | 0.968 |
| 9.3        | 0.968 | 0.969 | 0.969 | 0.970 | 0.970 | 0.971 | 0.971 | 0.972 | 0.972 | 0.973 |
| 9.4        | 0.973 | 0.974 | 0.974 | 0.975 | 0.975 | 0.975 | 0.976 | 0.976 | 0.977 | 0.977 |
| 9.5        | 0.978 | 0.978 | 0.979 | 0.979 | 0.980 | 0.980 | 0.980 | 0.981 | 0.981 | 0.982 |
| 9.6        | 0.982 | 0.983 | 0.983 | 0.984 | 0.984 | 0.985 | 0.985 | 0.985 | 0.986 | 0.986 |
| 9.7        | 0.987 | 0.987 | 0.988 | 0.988 | 0.989 | 0.989 | 0.989 | 0.990 | 0.990 | 0.991 |
| 9.8        | 0.991 | 0.992 | 0.992 | 0.993 | 0.993 | 0.993 | 0.994 | 0.994 | 0.995 | 0.995 |
| 9.9        | 0.996 | 0.996 | 0.997 | 0.997 | 0.997 | 0.998 | 0.998 | 0.999 | 0.999 | 1.000 |

This table gives \\(\\log\_{10}(x)\\) for \\(1 \\leq x \\lt 10\\).

<a id="dt-log10"></a>

### Factorials {#s-factorials}

The factorial of \\(n\\), written \\(n!\\), is defined by

\\[n! = n \\times (n-1) \\times \\cdots \\times 2 \\times 1.\\]

In terms of counting, \\(n!\\) gives the number of ways that \\(n\\) objects can be arranged in order. If you have people numbered 1 to 10 then there are 10! = 3628800 different ways you can place them in a line. Factorials get very large as \\(n\\) increases and most calculators will decline to give you anything bigger than \\(69!\\).

The table below gives the value of \\(739!\\), a number with 1801 digits. Compare this to the [random digits given in Chapter 2](https://uq.pressbooks.pub/portablesandbox/chapter/designing-studies#t-random) or the 1800 digits of \\(e\\) shown in the [digits of \\(e\\)](#t-e).

**Digits of 739!**

|       |       |       |       |       |       |       |       |       |       |       |        |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|
| 65777 | 74393 | 87227 | 82976 | 77590 | 72639 | 47193 | 98743 | 92760 | 94504 | 84743 | 64308  |
| 73699 | 73298 | 10727 | 48216 | 64078 | 22537 | 39417 | 56481 | 22808 | 00936 | 43565 | 08067  |
| 64735 | 00062 | 27685 | 77794 | 83336 | 84682 | 23940 | 01890 | 23966 | 85231 | 08912 | 15161  |
| 49057 | 43094 | 55453 | 08258 | 47461 | 25323 | 06103 | 29184 | 57905 | 44808 | 67757 | 57569  |
| 76706 | 28099 | 02000 | 85074 | 80491 | 47433 | 91302 | 81886 | 39132 | 43597 | 07362 | 89668  |
| 41158 | 65621 | 69966 | 26353 | 28002 | 72375 | 76125 | 50461 | 47685 | 27169 | 34080 | 47075  |
| 87254 | 02486 | 23490 | 23082 | 89110 | 60643 | 64925 | 30899 | 90130 | 89274 | 03875 | 91422  |
| 78509 | 02954 | 90984 | 63963 | 64871 | 25836 | 04319 | 52328 | 87702 | 32602 | 75245 | 03865  |
| 51244 | 26241 | 50212 | 40475 | 60401 | 78440 | 93955 | 78829 | 25177 | 33611 | 56263 | 74980  |
| 44091 | 66667 | 06634 | 94137 | 42804 | 67737 | 64888 | 92090 | 71228 | 08194 | 12326 | 76596  |
| 82985 | 72392 | 11666 | 57048 | 07030 | 64589 | 29110 | 05555 | 38079 | 00007 | 43449 | 49296  |
| 15667 | 60971 | 05284 | 56944 | 92298 | 59859 | 12684 | 22186 | 94954 | 22183 | 75208 | 74082  |
| 67127 | 59912 | 72131 | 66808 | 59621 | 14393 | 25131 | 72127 | 88965 | 47410 | 42645 | 82315  |
| 88663 | 61616 | 47249 | 34668 | 82461 | 12366 | 87988 | 74228 | 16382 | 66467 | 99109 | 75705  |
| 11726 | 72920 | 37565 | 00061 | 72445 | 77521 | 88650 | 17229 | 90334 | 84793 | 90035 | 47342  |
| 38468 | 06538 | 67848 | 73491 | 76419 | 69887 | 23524 | 32100 | 33464 | 45914 | 50837 | 25186  |
| 27320 | 33480 | 11280 | 66846 | 41595 | 20597 | 71791 | 47152 | 83651 | 67201 | 69428 | 43337  |
| 88888 | 19759 | 70947 | 64558 | 69184 | 59498 | 23952 | 53032 | 33148 | 75478 | 93150 | 94171  |
| 07102 | 56869 | 48509 | 06656 | 83125 | 42705 | 19608 | 89941 | 21933 | 87455 | 03516 | 52536  |
| 16940 | 72997 | 00879 | 75990 | 21460 | 45613 | 05888 | 03137 | 21574 | 08620 | 28689 | 87718  |
| 53815 | 87059 | 77617 | 68564 | 85244 | 95272 | 73073 | 77777 | 08928 | 75826 | 03255 | 63678  |
| 79676 | 44580 | 59782 | 99618 | 07659 | 53358 | 98093 | 23290 | 45288 | 88975 | 07257 | 48732  |
| 29450 | 47003 | 26741 | 09254 | 70029 | 67187 | 08781 | 76365 | 15154 | 12984 | 77805 | 92189  |
| 11394 | 45092 | 38673 | 95013 | 82294 | 20659 | 10356 | 60404 | 86693 | 66763 | 49904 | 92147  |
| 80016 | 45757 | 83462 | 33527 | 77171 | 21596 | 20189 | 99232 | 14715 | 22829 | 08188 | 29723  |
| 00337 | 20179 | 14672 | 41706 | 98915 | 43968 | 36104 | 88825 | 81428 | 17655 | 34941 | 93829  |
| 84895 | 73300 | 35262 | 43289 | 34647 | 74506 | 51304 | 85495 | 51406 | 35380 | 81287 | 37280  |
| 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000  |
| 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000  |
| 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 00000 | 000000 |

[]()

Since logarithms are useful for dealing with large numbers they are an important tool for working with factorials. The following table gives the logarithms of factorials up to \\(169!\\), and we can use this table to estimate Binomial coefficients. For example, suppose we want to calculate \\(\\pr{X = 25}\\) when \\(\\Binomial{X}{80}{p}\\). The first step is to calculate the Binomial coefficient \\({80 \\choose 25}\\). Taking logarithms we have

\begin{eqnarray\*}

\log\left(\frac{80!}{25! \times 55!}\right) & = & \log(80!) – (\log(25!) + \log(55!)) \\\\

& = & 118.855 – (25.191 + 73.104) = 20.560.

\end{eqnarray\*}

Using [the log table](#dt-log10) in reverse, this gives

\\[{80 \\choose 25} = 10^{0.560} \\times 10^{20} = 3.63 \\times 10^{20},\\]

compared to the exact value of 363413731121503794368. This can then be used with the Binomial formula to calculate \\(\\pr{X = 25}\\), where logarithms can also be used to raise \\(p\\) and \\(1-p\\) to their respective powers.

**Logarithms of factorials**

<table>
<thead>
<tr>
<th> </th>
<th colspan="10">Second digit of \(n\)</th>
</tr>
</thead>
<tbody>
<tr>
<td>\(n\)</td>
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
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>1</td>
<td>2</td>
<td>2</td>
<td>3</td>
<td>4</td>
<td>5</td>
</tr>
<tr>
<td></td>
<td>.000</td>
<td>.000</td>
<td>.301</td>
<td>.778</td>
<td>.380</td>
<td>.079</td>
<td>.857</td>
<td>.702</td>
<td>.606</td>
<td>.560</td>
</tr>
<tr>
<td>1</td>
<td>6</td>
<td>7</td>
<td>8</td>
<td>9</td>
<td>10</td>
<td>12</td>
<td>13</td>
<td>14</td>
<td>15</td>
<td>17</td>
</tr>
<tr>
<td></td>
<td>.560</td>
<td>.601</td>
<td>.680</td>
<td>.794</td>
<td>.940</td>
<td>.116</td>
<td>.321</td>
<td>.551</td>
<td>.806</td>
<td>.085</td>
</tr>
<tr>
<td>2</td>
<td>18</td>
<td>19</td>
<td>21</td>
<td>22</td>
<td>23</td>
<td>25</td>
<td>26</td>
<td>28</td>
<td>29</td>
<td>30</td>
</tr>
<tr>
<td></td>
<td>.386</td>
<td>.708</td>
<td>.051</td>
<td>.412</td>
<td>.793</td>
<td>.191</td>
<td>.606</td>
<td>.037</td>
<td>.484</td>
<td>.947</td>
</tr>
<tr>
<td>3</td>
<td>32</td>
<td>33</td>
<td>35</td>
<td>36</td>
<td>38</td>
<td>40</td>
<td>41</td>
<td>43</td>
<td>44</td>
<td>46</td>
</tr>
<tr>
<td></td>
<td>.424</td>
<td>.915</td>
<td>.420</td>
<td>.939</td>
<td>.470</td>
<td>.014</td>
<td>.571</td>
<td>.139</td>
<td>.719</td>
<td>.310</td>
</tr>
<tr>
<td>4</td>
<td>47</td>
<td>49</td>
<td>51</td>
<td>52</td>
<td>54</td>
<td>56</td>
<td>57</td>
<td>59</td>
<td>61</td>
<td>62</td>
</tr>
<tr>
<td></td>
<td>.912</td>
<td>.524</td>
<td>.148</td>
<td>.781</td>
<td>.425</td>
<td>.078</td>
<td>.741</td>
<td>.413</td>
<td>.094</td>
<td>.784</td>
</tr>
<tr>
<td>5</td>
<td>64</td>
<td>66</td>
<td>67</td>
<td>69</td>
<td>71</td>
<td>73</td>
<td>74</td>
<td>76</td>
<td>78</td>
<td>80</td>
</tr>
<tr>
<td></td>
<td>.483</td>
<td>.191</td>
<td>.907</td>
<td>.631</td>
<td>.363</td>
<td>.104</td>
<td>.852</td>
<td>.608</td>
<td>.371</td>
<td>.142</td>
</tr>
<tr>
<td>6</td>
<td>81</td>
<td>83</td>
<td>85</td>
<td>87</td>
<td>89</td>
<td>90</td>
<td>92</td>
<td>94</td>
<td>96</td>
<td>98</td>
</tr>
<tr>
<td></td>
<td>.920</td>
<td>.706</td>
<td>.498</td>
<td>.297</td>
<td>.103</td>
<td>.916</td>
<td>.736</td>
<td>.562</td>
<td>.394</td>
<td>.233</td>
</tr>
<tr>
<td>7</td>
<td>100</td>
<td>101</td>
<td>103</td>
<td>105</td>
<td>107</td>
<td>109</td>
<td>111</td>
<td>113</td>
<td>115</td>
<td>116</td>
</tr>
<tr>
<td></td>
<td>.078</td>
<td>.930</td>
<td>.787</td>
<td>.650</td>
<td>.520</td>
<td>.395</td>
<td>.275</td>
<td>.162</td>
<td>.054</td>
<td>.952</td>
</tr>
<tr>
<td>8</td>
<td>118</td>
<td>120</td>
<td>122</td>
<td>124</td>
<td>126</td>
<td>128</td>
<td>130</td>
<td>132</td>
<td>134</td>
<td>136</td>
</tr>
<tr>
<td></td>
<td>.855</td>
<td>.763</td>
<td>.677</td>
<td>.596</td>
<td>.520</td>
<td>.450</td>
<td>.384</td>
<td>.324</td>
<td>.268</td>
<td>.218</td>
</tr>
<tr>
<td>9</td>
<td>138</td>
<td>140</td>
<td>142</td>
<td>144</td>
<td>146</td>
<td>148</td>
<td>149</td>
<td>151</td>
<td>153</td>
<td>155</td>
</tr>
<tr>
<td></td>
<td>.172</td>
<td>.131</td>
<td>.095</td>
<td>.063</td>
<td>.036</td>
<td>.014</td>
<td>.996</td>
<td>.983</td>
<td>.974</td>
<td>.970</td>
</tr>
<tr>
<td>10</td>
<td>157</td>
<td>159</td>
<td>161</td>
<td>163</td>
<td>166</td>
<td>168</td>
<td>170</td>
<td>172</td>
<td>174</td>
<td>176</td>
</tr>
<tr>
<td></td>
<td>.970</td>
<td>.974</td>
<td>.983</td>
<td>.996</td>
<td>.013</td>
<td>.034</td>
<td>.059</td>
<td>.089</td>
<td>.122</td>
<td>.160</td>
</tr>
<tr>
<td>11</td>
<td>178</td>
<td>180</td>
<td>182</td>
<td>184</td>
<td>186</td>
<td>188</td>
<td>190</td>
<td>192</td>
<td>194</td>
<td>196</td>
</tr>
<tr>
<td></td>
<td>.201</td>
<td>.246</td>
<td>.295</td>
<td>.349</td>
<td>.405</td>
<td>.466</td>
<td>.531</td>
<td>.599</td>
<td>.671</td>
<td>.746</td>
</tr>
<tr>
<td>12</td>
<td>198</td>
<td>200</td>
<td>202</td>
<td>205</td>
<td>207</td>
<td>209</td>
<td>211</td>
<td>213</td>
<td>215</td>
<td>217</td>
</tr>
<tr>
<td></td>
<td>.825</td>
<td>.908</td>
<td>.995</td>
<td>.084</td>
<td>.178</td>
<td>.275</td>
<td>.375</td>
<td>.479</td>
<td>.586</td>
<td>.697</td>
</tr>
<tr>
<td>13</td>
<td>219</td>
<td>221</td>
<td>224</td>
<td>226</td>
<td>228</td>
<td>230</td>
<td>232</td>
<td>234</td>
<td>236</td>
<td>238</td>
</tr>
<tr>
<td></td>
<td>.811</td>
<td>.928</td>
<td>.049</td>
<td>.172</td>
<td>.299</td>
<td>.430</td>
<td>.563</td>
<td>.700</td>
<td>.840</td>
<td>.983</td>
</tr>
<tr>
<td>14</td>
<td>241</td>
<td>243</td>
<td>245</td>
<td>247</td>
<td>249</td>
<td>251</td>
<td>254</td>
<td>256</td>
<td>258</td>
<td>260</td>
</tr>
<tr>
<td></td>
<td>.129</td>
<td>.278</td>
<td>.431</td>
<td>.586</td>
<td>.744</td>
<td>.906</td>
<td>.070</td>
<td>.237</td>
<td>.408</td>
<td>.581</td>
</tr>
<tr>
<td>15</td>
<td>262</td>
<td>264</td>
<td>267</td>
<td>269</td>
<td>271</td>
<td>273</td>
<td>275</td>
<td>278</td>
<td>280</td>
<td>282</td>
</tr>
<tr>
<td></td>
<td>.757</td>
<td>.936</td>
<td>.118</td>
<td>.302</td>
<td>.490</td>
<td>.680</td>
<td>.873</td>
<td>.069</td>
<td>.268</td>
<td>.469</td>
</tr>
<tr>
<td>16</td>
<td>284</td>
<td>286</td>
<td>289</td>
<td>291</td>
<td>293</td>
<td>295</td>
<td>297</td>
<td>300</td>
<td>302</td>
<td>304</td>
</tr>
<tr>
<td></td>
<td>.673</td>
<td>.880</td>
<td>.090</td>
<td>.302</td>
<td>.517</td>
<td>.734</td>
<td>.954</td>
<td>.177</td>
<td>.402</td>
<td>.630</td>
</tr>
</tbody>
</table>

[]()

### Stirling’s Formula

In addition to the values given in the table above, there is also a somewhat surprising *approximation* for \\(n!\\), particularly useful for large values of \\(n\\). This is known as **Stirling’s formula** (Newman, 1997) and is given by

\\[n! \\approx \\sqrt{2\\pi n}\\left(\\frac{n}{e}\\right)^n,\\]

where \\(\\pi\\) and \\(e\\) are as usual. In logarithms this is

\\[\\log(n!) \\approx \\frac{\\log(2) + \\log(\\pi) + \\log(n)}{2} + n(\\log(n) – \\log(e)).\\]

For example, this formula gives \\(\\log(69!) \\approx 98.2328\\), compared to the correct value of 98.2333. For \\(1000!\\), Stirling’s formula gives \\(\\log(1000!) \\approx 2567.60461\\), very close to the true value of 2567.60464.

## Arithmetic-Geometric Mean[]()

We have used two types of mean in this book. The first was the sample mean, also known as the **arithmetic mean** since it involves a simple sum of the numbers (see [Chapter 5](https://uq.pressbooks.pub/portablesandbox/chapter/averages#s-smean)). The second was the **geometric mean**, the square root of the product, which arose through calculating the sample (arithmetic) mean of log-transformed data (see [Chapter 14](https://uq.pressbooks.pub/portablesandbox/chapter/confidence-intervals#s-transformations)). The geometric mean is always less than or equal to the arithmetic mean.

There is an interesting combination of these two means, the **arithmetic-geometric mean** (AGM). It is only defined for the mean of two numbers, so it is not much use in data analysis, but we mention it here because of a surprising role it plays in calculating \\(\\pi\\).

The AGM of two numbers \\(a\\) and \\(b\\) is not calculated directly but is instead the result of a sequence of calculations. We start with two values, \\(a\_0 = a\\) and \\(b\_0 = b\\), and calculate their arithmetic mean, \\(a\_1\\), and their geometric mean, \\(b\_1\\). We then repeat this with \\(a\_1\\) and \\(b\_1\\) instead. In general, for any step \\(k\\), we calculate

\\[a\_{k+1} = \\frac{a\_k + b\_k}{2} \\mbox{ and } b\_{k+1} = \\sqrt{a\_k b\_k}.\\]

For example, to calculate the AGM of 3 and 8 we calculate the average \\(a\_1 = \\frac{3+8}{2} = 5.5\\) and the geometric mean \\(b\_1 = \\sqrt{3 \\times 8} = 4.89897949\\). Then we work out \\(a\_2 = \\frac{a\_1 + b\_1}{2}\\) and \\(b\_2 = \\sqrt{a\_1 b\_1}\\), giving

\\[a\_2 = 5.199489743, b\_2 = 5.190798317\\]

\\[a\_3 = 5.195144030, b\_3 = 5.195142212\\]

\\[a\_4 = 5.195143121, b\_4 = 5.195143121\\]

We now have \\(a\_4 = b\_4\\) to (at least) 9 decimal places, so the AGM of 3 and 8 is 5.195143121, in between the arithmetic and geometric means.

### The AGM and \\(\\pi\\)

At each step of the above calculation we can define \\(c\_k = a\_k^2 - b\_k^2\\). Starting with \\(a\_0 = 1\\) and \\(b\_0 = \\frac{1}{\\sqrt{2}}\\), a modified formula to one derived by Salamin (1976) and Brent (1976) gives

\\[\\pi \\simeq \\frac{4 a\_k^2}{1 – \\sum\_{j=1}^k 2^{j+1} c\_j},\\]

with the approximation getting better as \\(k\\) increases. The amazing thing about this formula is that it gives a lot more decimal places of \\(\\pi\\) for each step of \\(k\\). Notice that in the above example the \\(a\_k\\) and \\(b\_k\\) values get close to each other very quickly, with the number of matching decimal places doubling after each step. In the same way, this formula for \\(\\pi\\) roughly doubles the number of accurate decimal places after each step. For \\(k=1\\) it is correct to 1 decimal place; for \\(k=2\\) it is correct to 3 decimal places; for \\(k=3\\) it is correct to 9 places, almost enough for a standard calculator. After just 8 more steps (\\(k=11\\)) this simple process gives \\(\\pi\\) correct to 2792 decimal places. The following table shows the first 1800 decimal places from this number. In 1999, Kanada and Takahashi used a method based on this formula to calculate 206 *billion* digits of \\(\\pi\\), then the world record. (Yasumasa Kanada led many world records for computations of \\(\\pi\\) but his work was surpassed by a newer algorithm in the late 2000s. This algorithm was used by Google employee Emma Haruka Iwao in 2019 to calculate \\(\\pi\\) to a record 31.4159 (\\(10\\pi\\)) *trillion* decimal places.)

**1800 decimal places of \\(\\pi\\)**

|         |       |       |       |       |       |       |       |       |       |       |       |
|---------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| 3.14159 | 26535 | 89793 | 23846 | 26433 | 83279 | 50288 | 41971 | 69399 | 37510 | 58209 | 74944 |
| 59230   | 78164 | 06286 | 20899 | 86280 | 34825 | 34211 | 70679 | 82148 | 08651 | 32823 | 06647 |
| 09384   | 46095 | 50582 | 23172 | 53594 | 08128 | 48111 | 74502 | 84102 | 70193 | 85211 | 05559 |
| 64462   | 29489 | 54930 | 38196 | 44288 | 10975 | 66593 | 34461 | 28475 | 64823 | 37867 | 83165 |
| 27120   | 19091 | 45648 | 56692 | 34603 | 48610 | 45432 | 66482 | 13393 | 60726 | 02491 | 41273 |
| 72458   | 70066 | 06315 | 58817 | 48815 | 20920 | 96282 | 92540 | 91715 | 36436 | 78925 | 90360 |
| 01133   | 05305 | 48820 | 46652 | 13841 | 46951 | 94151 | 16094 | 33057 | 27036 | 57595 | 91953 |
| 09218   | 61173 | 81932 | 61179 | 31051 | 18548 | 07446 | 23799 | 62749 | 56735 | 18857 | 52724 |
| 89122   | 79381 | 83011 | 94912 | 98336 | 73362 | 44065 | 66430 | 86021 | 39494 | 63952 | 24737 |
| 19070   | 21798 | 60943 | 70277 | 05392 | 17176 | 29317 | 67523 | 84674 | 81846 | 76694 | 05132 |
| 00056   | 81271 | 45263 | 56082 | 77857 | 71342 | 75778 | 96091 | 73637 | 17872 | 14684 | 40901 |
| 22495   | 34301 | 46549 | 58537 | 10507 | 92279 | 68925 | 89235 | 42019 | 95611 | 21290 | 21960 |
| 86403   | 44181 | 59813 | 62977 | 47713 | 09960 | 51870 | 72113 | 49999 | 99837 | 29780 | 49951 |
| 05973   | 17328 | 16096 | 31859 | 50244 | 59455 | 34690 | 83026 | 42522 | 30825 | 33446 | 85035 |
| 26193   | 11881 | 71010 | 00313 | 78387 | 52886 | 58753 | 32083 | 81420 | 61717 | 76691 | 47303 |
| 59825   | 34904 | 28755 | 46873 | 11595 | 62863 | 88235 | 37875 | 93751 | 95778 | 18577 | 80532 |
| 17122   | 68066 | 13001 | 92787 | 66111 | 95909 | 21642 | 01989 | 38095 | 25720 | 10654 | 85863 |
| 27886   | 59361 | 53381 | 82796 | 82303 | 01952 | 03530 | 18529 | 68995 | 77362 | 25994 | 13891 |
| 24972   | 17752 | 83479 | 13151 | 55748 | 57242 | 45415 | 06959 | 50829 | 53311 | 68617 | 27855 |
| 88907   | 50983 | 81754 | 63746 | 49393 | 19255 | 06040 | 09277 | 01671 | 13900 | 98488 | 24012 |
| 85836   | 16035 | 63707 | 66010 | 47101 | 81942 | 95559 | 61989 | 46767 | 83744 | 94482 | 55379 |
| 77472   | 68471 | 04047 | 53464 | 62080 | 46684 | 25906 | 94912 | 93313 | 67702 | 89891 | 52104 |
| 75216   | 20569 | 66024 | 05803 | 81501 | 93511 | 25338 | 24300 | 35587 | 64024 | 74964 | 73263 |
| 91419   | 92726 | 04269 | 92279 | 67823 | 54781 | 63600 | 93417 | 21641 | 21992 | 45863 | 15030 |
| 28618   | 29745 | 55706 | 74983 | 85054 | 94588 | 58692 | 69956 | 90927 | 21079 | 75093 | 02955 |
| 32116   | 53449 | 87202 | 75596 | 02364 | 80665 | 49911 | 98818 | 34797 | 75356 | 63698 | 07426 |
| 54252   | 78625 | 51818 | 41757 | 46728 | 90977 | 77279 | 38000 | 81647 | 06001 | 61452 | 49192 |
| 17321   | 72147 | 72350 | 14144 | 19735 | 68548 | 16136 | 11573 | 52552 | 13347 | 57418 | 49468 |
| 43852   | 33239 | 07394 | 14333 | 45477 | 62416 | 86251 | 89835 | 69485 | 56209 | 92192 | 22184 |
| 27255   | 02542 | 56887 | 67179 | 04946 | 01653 | 46680 | 49886 | 27232 | 79178 | 60857 | 84383 |

<a id="t-pi"></a>

## Choosing Histogram Bins {#s-sturges}

Choosing the number of bins for a histogram is a rather subjective process and you should always vary their number to determine whether the pattern you see appears for a range of bin widths. However, Sturges (1926) proposed a simple rule for choosing the number of bins based on what happens with the Binomial distribution. For example, consider the distribution of \\(\\Binomial{X}{3}{0.5}\\) that we calculated in [Chapter 8](https://uq.pressbooks.pub/portablesandbox/chapter/probability#s-drv) from scratch. This arose from looking at the different samples of size 3 we could get involving males and females. There were \\(2^3 = 8\\) possible samples if we kept the outcomes in order, but there were only \\(3 + 1 = 4\\) possible counts of females, as shown in the [\\(\\Binomial{X}{3}{0.5}\\) distribution figure](https://uq.pressbooks.pub/portablesandbox/chapter/discrete-distributions#f-binomial3). Similarly, see the [Binomial(10,0.5) distribution figure](https://uq.pressbooks.pub/portablesandbox/chapter/inferences-for-proportions#f-bin-10-5). This comes from \\(2^{10} = 1024\\) samples which give \\(10 + 1 = 11\\) possible counts.

Since the Binomial distribution matches the Normal distribution quite closely, it would thus be reasonable to draw a histogram of data that is roughly Normal using the number of bins present in the corresponding Binomial distribution. That is, if we have \\(n\\) observations then we should choose \\(b\\) bins such that

\\[2^{b-1} \\approx n.\\]

For example, for the 42 observations plotted in the [histogram of islander heights](https://uq.pressbooks.pub/portablesandbox/chapter/visualising-distributions#f-heighthist7), we would use 6 bins since \\(2^{6-1} = 2^5 = 32 \\approx 42\\).

Scott (1992) gives a more comprehensive theory of how to select the bin width for different data sets. The important point is that Sturges’ rule could only ever make sense for symmetric data and so better rules will need to look at more aspects of the data than just the sample size. For example, Scott gives a rule for choosing bin width, \\(h\\), by

\\[h = \\frac{2 \\times \\IQR}{\\sqrt[3]{n}},\\]

which uses the interquartile range to take into consideration the spread of the data. For example, for the 42 observations plotted in the [histogram of islander heights](https://uq.pressbooks.pub/portablesandbox/chapter/visualising-distributions#f-heighthist7) the \\(\\IQR\\) was 20 cm, giving \\(h\\) =11.5 cm. Since the whole range was 53 cm, this suggests using \\(\\frac{53}{11.5} = 4.61\\) bins, a little less than Sturges’ rule.

## Desert Island Formulas

Computing formulas were once an important part of doing statistical calculations, giving equivalent expressions to the original definitions which are easier to do by hand with a simple calculator. However these are all now routinely calculated by software and many are also available on inexpensive scientific calculators. We include these formulas mainly for historical interest and just in case you find yourself stuck on a desert island with only a primitive calculator and this book. In fact with the logarithm tables [earlier in this chapter](#s-logs) you could probably survive without a calculator too!

### Sample Standard Deviation {#s-compsd}

The computing formula for a sum of squared deviations from a mean is

\\[\\sum (x\_j – \\overline{x})^2 = \\sum x\_j^2 – \\frac{1}{n} \\left( \\sum x\_j \\right)^2.\\]

This is the main idea behind many computing formulas, breaking the original expression into pieces which can be calculated easily, such as the sum of all the values or the sum of all the squared values.

The sample standard deviation can then be calculated using

\\[s = \\sqrt{\\frac{\\sum x\_j^2 – \\left( \\sum x\_j \\right)^2/n}{n-1}}.\\]

You can see similarities amongst the formulas based on squared deviations, such as this one for \\(s\\) and those for \\(r\\) and \\(b\_1\\) given below.

### Correlation[]()

The correlation coefficient can be calculated using

\\[r = \\frac{ \\sum x\_j y\_j – \\frac{1}{n} \\left( \\sum x\_j \\right) \\left( \\sum y\_j \\right)}{(n-1)s\_x s\_y},\\]

where \\(s\_x\\) and \\(s\_y\\) are the sample standard deviations of the \\(x\\) and \\(y\\) values, respectively.

### Least-Squares Line

The intercept and slope of the least-squares line can be computed using

\\[b\_1 = \\frac{\\sum x\_j y\_j – \\frac{1}{n} \\left( \\sum x\_j \\right) \\left( \\sum y\_j \\right)}{\\sum x\_j^2 – \\frac{1}{n} \\left( \\sum x\_j \\right)^2}\\]

for the slope and \\(b\_0 = \\overline{y} - b\_1 \\overline{x}\\) for the intercept.

Note that the formula for \\(b\_1\\) (and so \\(b\_0\\)) involves the sum of squared deviations of the \\(x\\) values from [a previous section](#s-compsd). We saw this term in the formulas for the standard deviations of these in [Chapter 18](https://uq.pressbooks.pub/portablesandbox/chapter/inferences-for-regression#s-cislr). Also note the similarities between the formulas for \\(b\_1\\) and \\(r\\). Comparing these, along with the formula for \\(s\_x\\), shows the useful relationship

\\[b\_1 = r \\frac{s\_y}{s\_x}.\\]

As discussed by Moore and McCabe (1999), this shows that a change of one standard deviation in \\(x\\) corresponds to a change of \\(r\\) standard deviations in \\(y\\).

To carry out a hypothesis test for the slope of a line you need the standard error of the least-squares estimate. Sedcole (2010) notes that

\\[\\se{b\_1} = \\frac{b\_1 \\tan(\\cos^{-1}(r))}{\\sqrt{n-2}},\\]

a useful shortcut if you have already calculated the slope and correlation coefficient. For example, for the data on basal plasma oxytocin and age in the [oxytocin example](https://uq.pressbooks.pub/portablesandbox/chapter/linear-relationships#dt-oxytocin) we found \\(b\_1 = -0.0097\\) and \\(r = -0.5165\\) from \\(n = 24\\) subjects. This gives

\\[\\se{b\_1} = \\frac{ -0.0097 \\times \\tan(\\cos^{-1}(-0.5165))}{\\sqrt{22}} = \\frac{-0.0097 \\times -1.6579}{\\sqrt{22}} = 0.0034,\\]

the same value given in the regression summary in this [table in Chapter 18](https://uq.pressbooks.pub/portablesandbox/chapter/inferences-for-regression#t-ostats-reg). It may seem strange to find trigonometric functions related to formulas for least-squares lines but in fact the theory of regression and analysis of variance can all be developed from a geometric foundation, in contrast to the algebraic approach we have used in this book. Saville and Wood (1996) and Kaplan (2009) give excellent introductions to this interesting perspective on statistical modelling.

## Other Distribution Functions

### F Distribution

The probability density function of the \\(F(n,d)\\) distribution with \\(n\\) and \\(d\\) degrees of freedom is given by

\\[f(x) = \\frac{\\Gamma\\!\\left(\\frac{n+d}{2}\\right) n^{\\frac{n}{2}} d^{\\frac{d}{2}} x^{\\frac{n-2}{2}}}{\\Gamma\\!\\left(\\frac{n}{2}\\right) \\Gamma\\!\\left(\\frac{d}{2}\\right) (d + nx)^{\\frac{n+d}{2}}}.\\]

This looks reminiscent of the density curve for the \\(t(n)\\) distribution, and indeed we saw that the \\(F\\) test for analysis of variance was a generalisation of the two-sample \\(t\\) test.

## Compound Interest and Student’s t Distribution[]()

The probability density function of Student’s \\(t(n)\\) distribution with \\(n\\) degrees of freedom is given by \\[f(x) = \\frac{\\Gamma\\!\\left(\\frac{n+1}{2}\\right) \\left(1+ \\frac{x^2}{n}\\right)^{-\\left(\\frac{n+1}{2}\\right)}}{\\sqrt{n\\pi}\\, \\Gamma\\!\\left(\\frac{n}{2}\\right)}.\\] This involves the Gamma function \\[\\Gamma(x) = \\int\_0^{\\infty} t^{x-1}e^{-t}dt,\\] the area under the curve \\(t^{x-1}e^{-t}\\) for \\(t\\) between \\(0\\) and \\(\\infty\\). This seems like a strange function, but when \\(x\\) is an integer it turns out that \\[\\Gamma(x) = (x-1)!,\\] the factorial function described [earlier in the Appendix](#s-factorials). Since \\(\\Gamma(x)\\) can be calculated for any number \\(x\\), it can be used as a generalization of factorials to fractions. However, it is unusual to find a ‘\\(\\Gamma\\)‘ button on calculators. What happens to the \\(t(n)\\) distribution as \\(n\\) gets larger and tends towards \\(\\infty\\)? The answer relates to the formula for compound interest. Suppose you invest \\\$100 at 10% interest for one year. If you just get paid interest at the end of the year then you will have \\[\\$100(1 + 0.1) = \\$110.\\] If, on the other hand, you were to receive interest every six months then after the first six months you would have \\[\\$100\\left(1 + \\frac{0.1}{2}\\right) = \\$105,\\] and then, if you reinvest that amount, after one year you will have \\[\\$100\\left(1 + \\frac{0.1}{2}\\right)\\left(1 + \\frac{0.1}{2}\\right) = \\$100\\left(1 + \\frac{0.1}{2}\\right)^2 = \\$110.25,\\] so you are slightly better off. If you receive interest quarterly then after a year you would have \\[\\$100\\left(1 + \\frac{0.1}{4}\\right)^4 = \\$110.381,\\] and if you could compound daily then you would have \\[\\$100\\left(1 + \\frac{0.1}{365}\\right)^{365} = \\$110.516.\\] Clearly you get better returns if you can compound more frequently. What is the best that you can do? How much would you have after a year if you could compound **continuously**? There is a simple answer to this question. As \\(n\\) tends towards \\(\\infty\\), written \\(n \\rightarrow \\infty\\), \\[\\left(1 + \\frac{x}{n}\\right)^n \\rightarrow e^x,\\] for any \\(x\\). So compounding continuously would leave you with \\[\\$100e^{0.1} = \\$110.517\\] after one year, the best you can ever do. Returning to the \\(t\\) distribution, we see that its density curve involves the expression \\[\\left(1+ \\frac{x^2}{n}\\right)^{-\\left(\\frac{n+1}{2}\\right)}.\\] When \\(n\\) heads towards \\(\\infty\\), \\(n\\) and \\(n+1\\) are essentially the same. This is then a similar formula to above, except for the \\(-\\frac{1}{2}\\), and we find that \\[\\left(1 + \\frac{x^2}{n}\\right)^{-\\left(\\frac{n+1}{2}\\right)} \\rightarrow e^{-\\frac{x^2}{2}}.\\] This is the key part of the Normal density curve, and it is why the \\(t\\) distribution starts looking so much like the Normal distribution as the degrees of freedom increase.

## Other Distribution Functions

### F Distribution

The probability density function of the \\(F(n,d)\\) distribution with \\(n\\) and \\(d\\) degrees of freedom is given by \\[f(x)=\\frac{\\Gamma\\!\\left(\\frac{n+d}{2}\\right)n^{\\frac{n}{2}} d^{\\frac{d}{2}} x^{\\frac{n-2}{2}}}{\\Gamma\\!\\left(\\frac{n}{2}\\right) \\Gamma\\!\\left(\\frac{d}{2}\\right) (d + nx)^{\\frac{n+d}{2}}}.\\] This looks reminiscent of the density curve for the \\(t(n)\\) distribution, and indeed we saw that the \\(F\\) test for analysis of variance was a generalization of the two-sample \\(t\\) test.

### Chi-Square Distribution

The probability density function of the \\(\\chi^2(n)\\) distribution with \\(n\\) degrees of freedom is given by \\[f(x) = \\frac{x^{\\frac{n}{2} – 1} e^{-\\frac{x}{2}}}{2^{\\frac{n}{2}} \\Gamma\\!\\left(\\frac{n}{2}\\right)}.\\] The \\(\\chi^2(n)\\) distribution arises from the sum of \\(n\\) squared independent random variables which each come from a standard Normal distribution. When there is only 1 degree of freedom, we can make use of this to calculate probabilities by \\[\\pr{X \\ge x} = \\pr{\|Z\| \\ge \\sqrt{x}} = 2 \\pr{Z \\ge \\sqrt{x}}.\\] When the degrees of freedom are 2, probabilities can also be calculated easily by \\[\\pr{X \\ge x} = e^{-\\frac{x}{2}},\\] where \\(X \\sim \\chi^2(2)\\).

### Studentized Range Distribution

The Studentized range distribution, described by Lund and Lund (1983), is the most complicated distribution used in this book. The cumulative probabilities given in the [Chapter 20 table](https://uq.pressbooks.pub/portablesandbox/chapter/multiple-comparisons#t-q) were calculated using the formula

\\[\\pr{Q\_{k,d} \\ge q}=C(d) \\int\_0^{\\infty} x^{d-1}e^{-\\frac{d x^2}{2}}\\left\\{ k \\int\_{-\\infty}^{\\infty} \\theta(y)[\\Theta(y) – \\Theta(y – qx)]^{k-1} dy \\right\\} dx\\]

where \\[C(d) = \\frac{d^{\\frac{d}{2}}}{\\Gamma\\!\\left(\\frac{d}{2}\\right) 2^{\\frac{d}{2}-1}},\\] and \\[\\theta(y) = \\frac{1}{\\sqrt{2\\pi}} e^{-\\frac{y^2}{2}},\\] the Normal probability density function, with \\[\\Theta(y) = \\int\_{-\\infty}^y \\theta(t) dt,\\] the area to the *left* of \\(y\\) under the Normal curve, the **cumulative probability function**. You may see this \\(\\Theta\\) notation used in other books when talking about the Normal distribution. It refers to the complement of the probabilities given in the [Normal distribution](https://uq.pressbooks.pub/portablesandbox/chapter/the-normal-distribution#t-z). That is, \\[\\Theta(z) = \\pr{Z \\le z} = 1 – \\pr{Z \\ge z}.\\] It is always good to make sure what probabilities a set of tables is giving you. Often tables give areas to the left, as with \\(\\Theta\\), rather than to the right.
