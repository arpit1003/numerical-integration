"""Run with: python -m unittest discover -v"""

import contextlib
import io
import math
import unittest

from integration import main, simpson, trapezoidal


class TestIntegration(unittest.TestCase):
    def test_simpson_is_exact_for_quadratic(self):
        self.assertAlmostEqual(simpson(lambda x: x**2, 0, 1, 10), 1 / 3)

    def test_trapezoidal_approximates_quadratic(self):
        self.assertAlmostEqual(trapezoidal(lambda x: x**2, 0, 1, 100), 1 / 3, delta=0.00002)

    def test_sine_integral(self):
        self.assertAlmostEqual(simpson(math.sin, 0, math.pi, 100), 2, delta=1e-7)

    def test_simpson_is_exact_for_cubic(self):
        self.assertAlmostEqual(simpson(lambda x: x**3, 0, 2, 2), 4)

    def test_convergence_orders(self):
        for method, order in ((trapezoidal, 2), (simpson, 4)):
            coarse, fine = (abs(method(math.sin, 0, math.pi, n) - 2) for n in (20, 40))
            self.assertAlmostEqual(math.log2(coarse / fine), order, delta=0.05)

    def test_reversed_limits(self):
        self.assertAlmostEqual(simpson(lambda x: x**2, 1, 0, 10), -1 / 3)

    def test_equal_limits(self):
        self.assertEqual(trapezoidal(math.exp, 2, 2, 10), 0)
        self.assertEqual(simpson(math.exp, 2, 2, 10), 0)

    def test_invalid_n(self):
        with self.assertRaises(ValueError):
            trapezoidal(math.sin, 0, 1, 0)
        with self.assertRaises(ValueError):
            simpson(math.sin, 0, 1, 3)

    def test_command_line_prints_both_methods(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main(["--function", "exp", "--n", "4"])
        self.assertIn("Exact integral: 1.7182818285", out.getvalue())
        self.assertIn("Trapezoidal", out.getvalue())
        self.assertIn("Simpson", out.getvalue())

    def test_command_line_rejects_odd_n(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            main(["--n", "3"])


if __name__ == "__main__":
    unittest.main()
