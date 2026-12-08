# Composite Simpson's 1/3 Rule

## Overview

This project implements **Simpson's 1/3 Rule** from scratch in Python to approximate definite integrals using equally spaced data points.

The implementation was developed using core Python, without relying on external numerical computation libraries such as NumPy or SciPy. It supports two calculations:

- **Composite Simpson's 1/3 Rule:** Approximates the integral over an entire interval using multiple parabolic segments.
- **Single-panel Simpson's 1/3 Rule:** Approximates the integral over a selected pair of consecutive subintervals using three data points.

The program takes function values at equally spaced points as input, rather than requiring an explicit function definition.

## Mathematical Background

Simpson's 1/3 Rule approximates a function over an interval by fitting a quadratic polynomial through three equally spaced points. The area under the resulting parabola is then used to estimate the integral.

For three points, \(x_0\), \(x_1\), and \(x_2\), with equal spacing \(h\), the single-panel formula is:

$$
\int_{x_0}^{x_2} f(x)\,dx
\approx
\frac{h}{3}(y_0+4y_1+y_2)
$$

where \(y_i=f(x_i)\).

### Composite Simpson's 1/3 Rule

For a larger interval divided into an even number of equally spaced subintervals, the formula is extended by combining multiple parabolic segments:

$$
\begin{aligned}
\int_{x_0}^{x_n} f(x)\,dx
\approx \frac{h}{3}\Bigg[
&y_0+y_n \\
&+4\sum_{\substack{i=1\\i\text{ odd}}}^{n-1}y_i \\
&+2\sum_{\substack{i=2\\i\text{ even}}}^{n-2}y_i
\Bigg]
\end{aligned}
$$

Here, \(h\) is the distance between consecutive points, and \(n\) is the number of subintervals.

The composite rule requires an **even number of subintervals**, meaning the input must contain an odd number of function values.

## Implementation

The program is implemented in Python and provides two main functions:

### 1. `simpson_general(Ypoints, h)`

Calculates the approximate integral over the entire interval using the composite Simpson's 1/3 Rule.

**Parameters:**
- `Ypoints`: A list of function values at equally spaced points.
- `h`: The spacing between consecutive points.

**Returns:** The approximate value of the definite integral.

### 2. `simpson_1part(Ypoints, i, h)`

Calculates the approximate integral over a single pair of consecutive subintervals, using three function values.

**Parameters:**
- `Ypoints`: A list of function values.
- `i`: The starting index of the selected three-point segment.
- `h`: The spacing between consecutive points.

**Returns:** The approximate integral over the selected segment.

The implementation also includes input validation to check the number of data points, spacing, and validity of the selected index.

## Example

Consider the function:

$$
f(x)=x^2
$$

We want to approximate its integral over the interval \([0,4]\), using equally spaced points with \(h=1\).

The corresponding function values are:

| \(x\) | \(f(x)\) |
|---|---:|
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |
| 3 | 9 |
| 4 | 16 |

Using the composite Simpson's 1/3 Rule:

$$
\begin{aligned}
I &\approx \frac{1}{3}[0+16+4(1+9)+2(4)]\\
&=\frac{64}{3}\\
&\approx 21.3333
\end{aligned}
$$

The exact integral is also:

$$
\int_0^4 x^2\,dx=\frac{64}{3}
$$

Since Simpson's 1/3 Rule is exact for polynomial functions of degree up to three, the approximation gives the exact result in this example.

The program also supports calculating the integral over a selected segment. For example, using the points corresponding to \([1,3]\), the result is:

$$
\int_1^3 x^2\,dx=\frac{26}{3}\approx 8.6667
$$

## What I Learned

Through this project, I gained practical experience translating a numerical integration method into a working Python implementation. Rather than relying on existing numerical libraries, I implemented the mathematical formulas and calculations myself using core Python.

This helped me develop a better understanding of how the composite Simpson's 1/3 Rule works, particularly how function values are weighted and combined across successive subintervals. Implementing both the composite and single-panel versions also helped me understand how the method can be applied to an entire interval or a selected part of it.

The project strengthened my ability to translate mathematical concepts into algorithms, work with numerical data, and structure a program into reusable functions with input validation.

## Requirements

- Python 3.x
- No external libraries are required.

## How to Run

1. Download the repository by clicking **Code → Download ZIP** on its GitHub page.
2. Extract the downloaded ZIP file.
3. Open a terminal in the extracted project folder.
4. Run the program:

```bash
python simpson_rule.py
```

The program will prompt you to enter the function values, the spacing between consecutive points, and the starting index for the single-panel calculation.

## Testing

The implementation includes tests using \(f(x)=x^2\), for which Simpson's 1/3 Rule produces the exact integral.

To run the tests, use:

```bash
python -c "from simpson_rule import test_simpson; test_simpson()"
```

The tests check both the composite Simpson's 1/3 Rule and the single-panel calculation against their expected results.
