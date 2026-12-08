
import math


def _validate_inputs(y_points, h):
    """Validate the function values and step size."""
    if len(y_points) < 3:
        raise ValueError("At least three data points are required.")

    if len(y_points) % 2 == 0:
        raise ValueError(
            "Simpson's 1/3 rule requires an odd number of data points."
        )

    if not math.isfinite(h) or h <= 0:
        raise ValueError("The step size must be positive and finite.")

    if not all(math.isfinite(y) for y in y_points):
        raise ValueError("All function values must be finite.")


def simpson_general(y_points, h):
    """
    Approximate the integral over the complete interval
    using the composite Simpson's 1/3 rule.

    Parameters:
        y_points: Function values at equally spaced points.
        h: Distance between consecutive x-coordinates.

    Returns:
        Approximation of the definite integral.
    """
    _validate_inputs(y_points, h)

    n = len(y_points)
    total = y_points[0] + y_points[-1]

    for i in range(1, n - 1):
        if i % 2 == 1:
            total += 4 * y_points[i]
        else:
            total += 2 * y_points[i]

    return (h / 3) * total


def simpson_1part(y_points, i, h):
    """
    Approximate the integral over [x_i, x_(i+2)]
    using a single application of Simpson's 1/3 rule.

    Parameters:
        y_points: Function values at equally spaced points.
        i: Starting index of the selected interval.
        h: Distance between consecutive x-coordinates.

    Returns:
        Approximation of the integral over the selected interval.
    """
    if not isinstance(i, int) or isinstance(i, bool):
        raise TypeError("The starting index must be an integer.")

    if len(y_points) < 3:
        raise ValueError("At least three data points are required.")

    if i < 0 or i + 2 >= len(y_points):
        raise ValueError("The starting index is outside the valid range.")

    if not math.isfinite(h) or h <= 0:
        raise ValueError("The step size must be positive and finite.")

    selected_values = y_points[i:i + 3]

    if not all(math.isfinite(y) for y in selected_values):
        raise ValueError("Function values must be finite.")

    return (h / 3) * (
        y_points[i] + 4 * y_points[i + 1] + y_points[i + 2]
    )


def test_simpson():
    """Test Simpson's rule using the function f(x) = x^2."""
    y_points = [0, 1, 4, 9, 16]
    h = 1

    # Integral of x^2 over [0, 4] = 64/3
    assert math.isclose(
        simpson_general(y_points, h), 64 / 3
    )

    # Integral of x^2 over [1, 3] = 26/3
    assert math.isclose(
        simpson_1part(y_points, 1, h), 26 / 3
    )

    print("All Simpson's rule tests passed!")


def main():
    print("Numerical Integration Using Simpson's 1/3 Rule")

    try:
        y_points = [
            float(value)
            for value in input(
                "Enter function values separated by spaces: "
            ).split()
        ]

        h = float(input("Enter the step size (h): "))

        full_integral = simpson_general(y_points, h)
        print(f"Integral over the complete interval: {full_integral}")

        i = int(input("Enter the starting index for the partial interval: "))

        partial_integral = simpson_1part(y_points, i, h)
        print(f"Integral over [x_{i}, x_{i+2}]: {partial_integral}")

    except (ValueError, TypeError) as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
